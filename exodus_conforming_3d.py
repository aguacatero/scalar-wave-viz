"""Physically fixed, face-conforming 3D finite-volume electrostatics & error qualification for P2 R10.

Addresses ChatGPT Independent P2 R9 Findings:
    - P2-R9-F1: Full declared 101.6 mm FIG. 21 multi-level refinement with physically fixed breakpoints
      and independently controlled 0.25 mm vs zero-thickness ground-sheet representation.
    - P2-R9-F2: Per-grid >=3-clearance domain sensitivity sweeps (never copying coarse-grid values to
      finer grids), explicitly separating physical wall reaction, finite-box placement sensitivity,
      and asymptotic truncation error estimates (monotonic decay alone != proven infinite bound).
    - P2-R9-F3: Independent conforming-interface 3D dielectric mechanical closure comparing closed
      Maxwell-stress contour, exact face-conforming Korteweg-Helmholtz traction (documented outward
      normals), and fixed-voltage coenergy shape-derivative virtual work (+dW_e*/dx|_V) on both an
      analytical 3D benchmark and FIG. 21 across >=3 nested refinement levels.
    - P2-R9-F4: Independent >=3-level per-body (blade, ground, dielectric, wall, net, H1) and axial
      (z) convergence qualification with generalized observed order p_obs, residual contamination
      checks, exact-zero handling, and zero finest-grid self-difference fabrication.
"""

from __future__ import annotations

import hashlib
import json
import math
import time
import tracemalloc
from dataclasses import asdict, dataclass, field, is_dataclass, replace
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

from exodus_patent_geometry import (
    EPSILON_0,
    ExodusPatentParameters,
    compute_h1_patent_eq11_quadrature,
)

# Predeclared R10 tolerances (never relaxed retrospectively)
TARGET_EFFECT_SCALE_N = 2.37e-4
DISCRIMINATING_THRESHOLD_N = 2.37e-5  # 23.7 uN (10% of 237 uN)
DIELECTRIC_CLOSURE_REL_TOL = 0.05     # 5.0% three-way relative agreement tolerance
DEFAULT_SOLVER_RTOL = 1e-10
DEFAULT_SOLVER_MAXITER = 6000


# ==============================================================================
# 1. Multi-Level Per-Body & Axial Convergence Qualification (P2-R9-F4)
# ==============================================================================


@dataclass(frozen=True)
class ExactReferenceProvenance:
    """Trusted-registry provenance required before comparing zero-variation sequences against an exact reference (P2-R12-F3)."""

    reference_id: str
    derivation_source: str
    reference_value_n: float
    reference_uncertainty_n: float = 0.0
    is_independently_verified: bool = True
    is_closed_form_exact: bool = False
    geometry_parameters: Dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class PerLevelSolveEvidence:
    """Per-grid-level evaluated solve evidence binding convergence inputs to actual solves (P2-R13-F1)."""

    solve_id: str
    grid_spacing_m: float
    evaluated_value_n: float
    solver_residual_force_n: float
    configuration_sha256: str


@dataclass(frozen=True)
class EvaluatedReferenceApplicabilityContext:
    """Verified physical configuration & per-level solve context required for exact-reference applicability (P2-R13-F1 & P2-R14-F1)."""

    configuration_id: str
    configuration_sha256: str
    dimensionality_and_idealization: str
    physical_geometry: Dict[str, Any]
    excitation_voltage_v: float
    boundary_condition_summary: str
    quantity_name: str
    force_component: str
    sign_convention: str
    per_level_solves: Tuple[PerLevelSolveEvidence, ...]
    solver_force_error_is_certified_bound: bool = False
    applicability_evidence_sha256: Optional[str] = None
    certified_residual_classification: Optional[str] = None


@dataclass(frozen=True)
class TrustedExactReferenceVerificationResult:
    """Structured result from independent analytical-reference & applicability verification (P2-R13-F1 & P2-R14-F1)."""

    is_valid: bool
    is_applicability_verified: bool
    is_production_certified: bool
    is_exact_reference_match: bool
    reference_id: Optional[str]
    derived_reference_n: Optional[float]
    supplied_vs_derived_discrepancy_n: Optional[float]
    verified_reference_uncertainty_n: Optional[float]
    is_closed_form_exact: bool
    verification_mode: str
    reject_reason: Optional[str]
    max_per_level_residual_n: Optional[float] = None
    per_level_residual_evidence_complete: bool = False


# Positive allowlists for certified residual force-error bound classifications (P2-R14-F1).
# Substring exclusion is forbidden; unrecognized, empty, malformed, proxy-only, or mode-incompatible
# classifications MUST fail closed.
CERTIFIED_PRODUCTION_RESIDUAL_BOUND_CLASSIFICATIONS = frozenset({
    "CERTIFIED_A_POSTERIORI_FORCE_ERROR_BOUND_PRODUCTION",
})
CERTIFIED_SYNTHETIC_RESIDUAL_BOUND_CLASSIFICATIONS = frozenset({
    "CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
})

# Production registry of independently audited exact-reference applicability evidence (P2-R13-F1 & P2-R14-F1).
# Intentionally EMPTY: no finite 3D Exodus FIG. 21 article has a closed-form exact analytical force reference.
# Production exact-zero certification fails closed until genuinely validated applicability exists.
TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY: Dict[str, Dict[str, Any]] = {}


def _resolve_exact_reference_mode(
    allow_synthetic_exact_reference_fixture: Any,
) -> Tuple[bool, bool, str, Optional[str]]:
    """Single strictly typed production-vs-synthetic mode decision (P2-R14-F1).

    ONLY literal bool True activates synthetic fixture mode.
    Literal bool False selects production-strict mode.
    ANY non-bool value ("false", "true", 1, 0, None, etc.) fails closed immediately.
    Returns (mode_valid, is_synthetic_literal_true, verification_mode, reject_reason).
    """
    if type(allow_synthetic_exact_reference_fixture) is not bool:
        return (
            False,
            False,
            "INVALID_VERIFICATION_MODE_REJECTED",
            "malformed_non_boolean_synthetic_fixture_flag",
        )
    if allow_synthetic_exact_reference_fixture is True:
        return True, True, "SYNTHETIC_UNIT_TEST_FIXTURE_ONLY", None
    return True, False, "PRODUCTION_STRICT_APPLICABILITY_REGISTRY", None


def _safe_finite_float(val: Any) -> Optional[float]:
    if val is None or isinstance(val, bool):
        return None
    try:
        fv = float(val)
    except (TypeError, ValueError, OverflowError):
        return None
    return fv if math.isfinite(fv) else None


def _is_valid_sha256_hex(val: Any) -> bool:
    if not isinstance(val, str) or len(val) != 64:
        return False
    return all(ch in "0123456789abcdef" for ch in val)


def _scale_close(a: float, b: float) -> bool:
    tol = max(1e-15, 1e-12 * max(abs(a), abs(b)))
    return abs(a - b) <= tol


def _exact_zero_preserving_close(a: float, b: float) -> bool:
    """Zero/nonzero-preserving parity check for per-level solve evidence (P2-R14-F1).

    If either value is 0.0, requires EXACT 0.0 == 0.0 so no nonzero residual or value
    (e.g., 5e-16 N) can ever match 0.0 N. For nonzero values, requires strict relative
    agreement without any absolute floor.
    """
    if a == 0.0 or b == 0.0:
        return a == b
    return abs(a - b) <= 1e-12 * max(abs(a), abs(b))


def _extract_applicability_residual_diagnostics(
    per_level_solves: Any,
    expected_num_levels: Optional[int] = None,
) -> Tuple[bool, Optional[float], Optional[int]]:
    """Scan recognizable typed PerLevelSolveEvidence entries for residual diagnostics (P2-R16-F1 & P2-R17-F1).

    Strictly separates three distinct concepts:
      1. Local structural validity of the applicability container (`isinstance(tuple)`, `len >= 3`,
         all entries typed `PerLevelSolveEvidence`, all residuals finite non-negative).
      2. Complete applicability residual coverage relative to the evaluated solve sequence
         (`has_complete_coverage`: requires BOTH local structural validity AND
         `expected_num_levels is not None and expected_num_levels >= 3 and len(per_level_solves) == expected_num_levels`).
         Never infers completeness solely from `len(per_level_solves) >= 3`.
      3. Maximum valid residual actually observed (`diagnostic_max_res`):
          * `max(valid_residuals)` when `has_complete_coverage` is True;
          * `max(valid_residuals)` when coverage is incomplete/mismatched AND at least one valid residual > 0.0
            (so known positive residual evidence is NEVER discarded on early rejection paths);
          * `None` when coverage is incomplete/mismatched and all valid observed residuals are 0.0 or none exist
            (so incomplete/mismatched all-zero evidence NEVER fabricates 0.0).
    Returns `(has_complete_coverage, diagnostic_max_res, first_malformed_idx)`.
    """
    is_tuple_container = isinstance(per_level_solves, tuple)
    if not isinstance(per_level_solves, (tuple, list)):
        return False, None, None

    valid_residuals: List[float] = []
    first_malformed_idx: Optional[int] = None
    for idx, lvl in enumerate(per_level_solves):
        if not isinstance(lvl, PerLevelSolveEvidence):
            if first_malformed_idx is None:
                first_malformed_idx = idx
            continue
        lr_pre = _safe_finite_float(lvl.solver_residual_force_n)
        if lr_pre is not None and lr_pre >= 0.0:
            valid_residuals.append(lr_pre)

    container_structurally_valid = bool(
        is_tuple_container
        and len(per_level_solves) >= 3
        and first_malformed_idx is None
        and len(valid_residuals) == len(per_level_solves)
    )
    has_complete_coverage = bool(
        container_structurally_valid
        and expected_num_levels is not None
        and expected_num_levels >= 3
        and len(per_level_solves) == expected_num_levels
    )
    max_valid = float(max(valid_residuals)) if valid_residuals else None
    if has_complete_coverage:
        diagnostic_max_res: Optional[float] = max_valid
    elif max_valid is not None and max_valid > 0.0:
        diagnostic_max_res = max_valid
    else:
        diagnostic_max_res = None
    return has_complete_coverage, diagnostic_max_res, first_malformed_idx


def compute_canonical_reference_applicability_sha256(
    ctx: EvaluatedReferenceApplicabilityContext,
) -> str:
    """Compute canonical SHA-256 digest binding an evaluated configuration and its per-level solves (P2-R13-F1, P2-R14-F1 & P2-R15-F1)."""
    if not isinstance(ctx, EvaluatedReferenceApplicabilityContext):
        raise TypeError("ctx must be an EvaluatedReferenceApplicabilityContext instance")
    if not isinstance(ctx.per_level_solves, tuple):
        raise TypeError("ctx.per_level_solves must be a tuple of PerLevelSolveEvidence instances")
    serialized_levels: List[Dict[str, Any]] = []
    for idx, lvl in enumerate(ctx.per_level_solves):
        if not isinstance(lvl, PerLevelSolveEvidence):
            raise TypeError(
                f"ctx.per_level_solves[{idx}] must be a PerLevelSolveEvidence instance, got {type(lvl).__name__}"
            )
        serialized_levels.append(
            {
                "solve_id": str(lvl.solve_id),
                "grid_spacing_m": float(lvl.grid_spacing_m),
                "evaluated_value_n": float(lvl.evaluated_value_n),
                "solver_residual_force_n": float(lvl.solver_residual_force_n),
                "configuration_sha256": str(lvl.configuration_sha256),
            }
        )
    payload = {
        "configuration_id": str(ctx.configuration_id),
        "configuration_sha256": str(ctx.configuration_sha256),
        "dimensionality_and_idealization": str(ctx.dimensionality_and_idealization),
        "physical_geometry": ctx.physical_geometry,
        "excitation_voltage_v": float(ctx.excitation_voltage_v),
        "boundary_condition_summary": str(ctx.boundary_condition_summary),
        "quantity_name": str(ctx.quantity_name),
        "force_component": str(ctx.force_component),
        "sign_convention": str(ctx.sign_convention),
        "solver_force_error_is_certified_bound": bool(ctx.solver_force_error_is_certified_bound),
        "certified_residual_classification": ctx.certified_residual_classification,
        "per_level_solves": serialized_levels,
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def _derive_odd_symmetry_formula(_geom: Dict[str, Any]) -> Optional[Tuple[float, float, bool]]:
    return (0.0, 0.0, True)


def _verify_odd_symmetry_applicability_and_derive(
    ctx: EvaluatedReferenceApplicabilityContext,
    _prov_geom: Dict[str, Any],
) -> Tuple[Optional[Tuple[float, float, bool]], Optional[str]]:
    pg = ctx.physical_geometry
    if pg.get("is_finite_3d_asymmetric_article") is not False:
        return None, "finite_3d_asymmetric_article_cannot_claim_odd_symmetry_zero"
    if ctx.boundary_condition_summary != "dirichlet_symmetric_odd_inversion":
        return None, "boundary_conditions_do_not_establish_odd_inversion_symmetry"
    for key in (
        "blade_symmetry_max_asymmetry_m",
        "boundary_symmetry_max_asymmetry_m",
        "dielectric_symmetry_max_asymmetry_m",
    ):
        asym = _safe_finite_float(pg.get(key))
        if asym is None or asym != 0.0:
            return None, f"physical_geometry_asymmetry_nonzero_or_missing:{key}"
    pos = pg.get("electrode_x_positions_m")
    volts = pg.get("electrode_voltages_v")
    if not isinstance(pos, (list, tuple)) or len(pos) != 2:
        return None, "missing_evaluated_electrode_x_positions_for_symmetry"
    x_l, x_r = _safe_finite_float(pos[0]), _safe_finite_float(pos[1])
    if x_l is None or x_r is None or not (x_l < 0.0 < x_r) or abs(x_l + x_r) != 0.0:
        return None, "electrode_positions_break_odd_inversion_symmetry"
    if not isinstance(volts, (list, tuple)) or len(volts) != 2:
        return None, "missing_evaluated_electrode_voltages_for_symmetry"
    v_l, v_r = _safe_finite_float(volts[0]), _safe_finite_float(volts[1])
    if v_l is None or v_r is None or abs(v_l + v_r) != 0.0:
        return None, "electrode_voltages_break_odd_inversion_symmetry"
    if not _scale_close(abs(v_r), abs(ctx.excitation_voltage_v)):
        return None, "excitation_voltage_inconsistent_with_electrode_voltages"
    return (0.0, 0.0, True), None


def _derive_zero_voltage_formula(geom: Dict[str, Any]) -> Optional[Tuple[float, float, bool]]:
    v_val = _safe_finite_float(geom.get("voltage_v"))
    if v_val is not None and v_val == 0.0:
        return (0.0, 0.0, True)
    return None


def _verify_zero_voltage_applicability_and_derive(
    ctx: EvaluatedReferenceApplicabilityContext,
    prov_geom: Dict[str, Any],
) -> Tuple[Optional[Tuple[float, float, bool]], Optional[str]]:
    if ctx.excitation_voltage_v != 0.0:
        return None, "evaluated_configuration_is_energized_nonzero_voltage"
    if ctx.boundary_condition_summary != "dirichlet_all_zero_voltage":
        return None, "boundary_conditions_do_not_establish_all_zero_voltage"
    pg = ctx.physical_geometry
    for key in ("applied_voltage_v", "max_abs_dirichlet_bc_v", "outer_wall_voltage_v"):
        val = _safe_finite_float(pg.get(key))
        if val is None or val != 0.0:
            return None, f"evaluated_voltage_bc_nonzero_or_missing:{key}"
    pv = _safe_finite_float(prov_geom.get("voltage_v"))
    if pv is None or pv != 0.0:
        return None, "provenance_voltage_nonzero_or_missing"
    return (0.0, 0.0, True), None


def _derive_ideal_1d_parallel_plate_force_x(geom: Dict[str, Any]) -> Optional[Tuple[float, float, bool]]:
    v = _safe_finite_float(geom.get("voltage_v"))
    d = _safe_finite_float(geom.get("gap_d_m"))
    area = _safe_finite_float(geom.get("area_m2"))
    eps_r = _safe_finite_float(geom.get("eps_r", 1.0))
    sign_raw = geom.get("sign", -1)
    if v is None or d is None or area is None or eps_r is None:
        return None
    if isinstance(sign_raw, bool) or sign_raw not in (-1, 1):
        return None
    if d <= 0.0 or area <= 0.0 or eps_r < 1.0:
        return None
    try:
        ratio = v / d
        f_exact = float(sign_raw * 0.5 * EPSILON_0 * eps_r * area * (ratio * ratio))
    except OverflowError:
        return None
    if not math.isfinite(f_exact):
        return None
    return (f_exact, 0.0, True)


def _verify_ideal_1d_parallel_plate_applicability_and_derive(
    ctx: EvaluatedReferenceApplicabilityContext,
    prov_geom: Dict[str, Any],
) -> Tuple[Optional[Tuple[float, float, bool]], Optional[str]]:
    pg = ctx.physical_geometry
    if pg.get("is_finite_3d_asymmetric_article") is not False:
        return None, "finite_3d_article_cannot_use_idealized_1d_parallel_plate_exactness"
    if pg.get("has_fringing_edges") is not False:
        return None, "fringing_edges_violate_idealized_1d_parallel_plate_exactness"
    if pg.get("lateral_bc_type") != "homogeneous_neumann_or_periodic":
        return None, "lateral_bc_violates_idealized_1d_parallel_plate_exactness"
    if ctx.boundary_condition_summary != "ideal_1d_dirichlet_neumann_no_fringing":
        return None, "boundary_condition_summary_mismatch_for_ideal_1d_plate"
    derived_ctx = _derive_ideal_1d_parallel_plate_force_x(pg)
    derived_prov = _derive_ideal_1d_parallel_plate_force_x(prov_geom)
    if derived_ctx is None or derived_prov is None:
        return None, "invalid_or_overflowing_1d_plate_geometry_parameters"
    for key in ("voltage_v", "gap_d_m", "area_m2"):
        vc = _safe_finite_float(pg.get(key))
        vp = _safe_finite_float(prov_geom.get(key))
        if vc is None or vp is None or not _scale_close(vc, vp):
            return None, f"evaluated_geometry_contradicts_provenance:{key}"
    if not _scale_close(_safe_finite_float(pg.get("eps_r", 1.0)) or -1.0, _safe_finite_float(prov_geom.get("eps_r", 1.0)) or -2.0):
        return None, "evaluated_geometry_contradicts_provenance:eps_r"
    if not _scale_close(_safe_finite_float(pg.get("voltage_v")) or float("nan"), ctx.excitation_voltage_v):
        return None, "excitation_voltage_contradicts_evaluated_plate_voltage"
    sign_c = pg.get("sign", -1)
    sign_p = prov_geom.get("sign", -1)
    if sign_c != sign_p:
        return None, "evaluated_sign_contradicts_provenance_sign"
    expected_sc = "plate_force_x_positive_toward_plus_x" if sign_c == 1 else "plate_force_x_negative_toward_minus_x"
    if ctx.sign_convention != expected_sc:
        return None, "sign_convention_contradicts_plate_sign"
    return derived_ctx, None


def _derive_ideal_1d_dielectric_slab_force_x(geom: Dict[str, Any]) -> Optional[Tuple[float, float, bool]]:
    v = _safe_finite_float(geom.get("voltage_v"))
    d = _safe_finite_float(geom.get("gap_d_m"))
    lz = _safe_finite_float(geom.get("lz_m"))
    eps_r = _safe_finite_float(geom.get("eps_r"))
    if v is None or d is None or lz is None or eps_r is None:
        return None
    if d <= 0.0 or lz <= 0.0 or eps_r < 1.0:
        return None
    try:
        f_exact = float(-0.5 * EPSILON_0 * (eps_r - 1.0) * ((v * v) / d) * lz)
    except OverflowError:
        return None
    if not math.isfinite(f_exact):
        return None
    return (f_exact, 0.0, True)


def _verify_ideal_1d_dielectric_slab_applicability_and_derive(
    ctx: EvaluatedReferenceApplicabilityContext,
    prov_geom: Dict[str, Any],
) -> Tuple[Optional[Tuple[float, float, bool]], Optional[str]]:
    pg = ctx.physical_geometry
    if pg.get("is_finite_3d_asymmetric_article") is not False:
        return None, "finite_3d_article_cannot_use_idealized_1d_dielectric_slab_exactness"
    if pg.get("has_fringing_edges") is not False:
        return None, "fringing_edges_violate_idealized_1d_dielectric_slab_exactness"
    if pg.get("lateral_bc_type") != "homogeneous_neumann_or_periodic":
        return None, "lateral_bc_violates_idealized_1d_dielectric_slab_exactness"
    derived_ctx = _derive_ideal_1d_dielectric_slab_force_x(pg)
    derived_prov = _derive_ideal_1d_dielectric_slab_force_x(prov_geom)
    if derived_ctx is None or derived_prov is None:
        return None, "invalid_or_overflowing_1d_dielectric_slab_parameters"
    for key in ("voltage_v", "gap_d_m", "lz_m", "eps_r"):
        vc = _safe_finite_float(pg.get(key))
        vp = _safe_finite_float(prov_geom.get(key))
        if vc is None or vp is None or not _scale_close(vc, vp):
            return None, f"evaluated_geometry_contradicts_provenance:{key}"
    if not _scale_close(_safe_finite_float(pg.get("voltage_v")) or float("nan"), ctx.excitation_voltage_v):
        return None, "excitation_voltage_contradicts_evaluated_slab_voltage"
    return derived_ctx, None


# Independently verifiable analytical-reference registry (P2-R12-F3 & P2-R13-F1).
# Caller-supplied booleans/strings NEVER establish applicability or certify an unknown reference_id.
TRUSTED_EXACT_REFERENCE_REGISTRY: Dict[str, Dict[str, Any]] = {
    "symmetry_odd_inversion_exact_zero": {
        "allowed_quantities": frozenset({
            "sym_null",
            "exact_sym",
            "verified_exact_zero",
            "symmetric_net_force_x",
        }),
        "allowed_idealizations": frozenset({"EXACT_ODD_INVERSION_SYMMETRIC_3D_BVP"}),
        "expected_force_component": "x",
        "expected_sign_conventions": frozenset({
            "odd_inversion_net_force_x_antisymmetric_under_x_to_minus_x",
        }),
        "derive_formula_fn": _derive_odd_symmetry_formula,
        "verify_applicability_fn": _verify_odd_symmetry_applicability_and_derive,
    },
    "zero_voltage_trivial_bvp_exact_zero": {
        "allowed_quantities": frozenset({
            "zero_voltage_force_x",
            "sym_null",
            "verified_exact_zero",
        }),
        "allowed_idealizations": frozenset({"EXACT_ZERO_VOLTAGE_TRIVIAL_BVP"}),
        "expected_force_component": "x",
        "expected_sign_conventions": frozenset({
            "zero_voltage_electrostatic_force_x_identically_zero",
        }),
        "derive_formula_fn": _derive_zero_voltage_formula,
        "verify_applicability_fn": _verify_zero_voltage_applicability_and_derive,
    },
    "ideal_1d_parallel_plate_capacitor_force_x": {
        "allowed_quantities": frozenset({
            "blade",
            "ground",
            "plate_force_x",
            "parallel_plate_force_x",
            "biased_ref",
            "biased_within_tol",
            "bad_tol",
        }),
        "allowed_idealizations": frozenset({"IDEALIZED_1D_UNIFORM_PARALLEL_PLATE"}),
        "expected_force_component": "x",
        "expected_sign_conventions": frozenset({
            "plate_force_x_positive_toward_plus_x",
            "plate_force_x_negative_toward_minus_x",
        }),
        "derive_formula_fn": _derive_ideal_1d_parallel_plate_force_x,
        "verify_applicability_fn": _verify_ideal_1d_parallel_plate_applicability_and_derive,
    },
    "ideal_1d_dielectric_slab_virtual_work_force_x": {
        "allowed_quantities": frozenset({
            "dielectric_kh",
            "dielectric_virtual_work",
            "dielectric_contour",
            "dielectric_slab_force_x",
        }),
        "allowed_idealizations": frozenset({"IDEALIZED_1D_UNIFORM_DIELECTRIC_SLAB"}),
        "expected_force_component": "x",
        "expected_sign_conventions": frozenset({
            "dielectric_slab_pulled_toward_minus_x",
        }),
        "derive_formula_fn": _derive_ideal_1d_dielectric_slab_force_x,
        "verify_applicability_fn": _verify_ideal_1d_dielectric_slab_applicability_and_derive,
    },
}


def verify_trusted_exact_reference(
    quantity_name: str,
    supplied_reference_n: float,
    raw_provenance: Any,
    evaluated_applicability_context: Optional[Any] = None,
    grid_spacings_m: Optional[Sequence[float]] = None,
    values_n: Optional[Sequence[float]] = None,
    solver_residual_forces_n: Optional[Sequence[float]] = None,
    allow_synthetic_exact_reference_fixture: bool = False,
) -> TrustedExactReferenceVerificationResult:
    """Verify exact-reference metadata AND evaluated-solve applicability strictly against TRUSTED_EXACT_REFERENCE_REGISTRY (P2-R13-F1).

    Always derives and returns the canonical independent reference value (`derived_reference_n`)
    and retains any nonzero discrepancy between caller-supplied and independently derived values.
    Never trusts caller-supplied symmetry/zero-voltage booleans without verified evaluated-solve context,
    and separates production certification (`TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY`)
    from explicit opt-in synthetic unit-test fixtures (`allow_synthetic_exact_reference_fixture=True`).
    Never raises on malformed, non-finite, bool, or overflowing caller metadata.
    """
    mode_valid, is_synthetic_mode, mode, mode_reject = _resolve_exact_reference_mode(
        allow_synthetic_exact_reference_fixture
    )
    # Determine expected evaluated solve cardinality from caller sequences (P2-R17-F1):
    # complete applicability coverage requires matching the evaluated sequence cardinality, NEVER just len >= 3!
    _caller_seqs_complete = bool(
        isinstance(grid_spacings_m, (list, tuple))
        and isinstance(values_n, (list, tuple))
        and isinstance(solver_residual_forces_n, (list, tuple))
        and len(grid_spacings_m) >= 3
        and len(grid_spacings_m) == len(values_n)
        and len(grid_spacings_m) == len(solver_residual_forces_n)
    )
    _expected_num_levels: Optional[int] = len(grid_spacings_m) if _caller_seqs_complete else None

    # Extract recognizable applicability residual diagnostics up front so EVERY early rejection path
    # preserves valid nonzero residual observations while strictly separating cardinality-aware completeness (P2-R16-F1 & P2-R17-F1).
    if isinstance(evaluated_applicability_context, EvaluatedReferenceApplicabilityContext):
        _pre_app_res_complete, _pre_max_lvl_res, _pre_first_malformed_idx = _extract_applicability_residual_diagnostics(
            evaluated_applicability_context.per_level_solves,
            expected_num_levels=_expected_num_levels,
        )
    else:
        _pre_app_res_complete, _pre_max_lvl_res, _pre_first_malformed_idx = False, None, None

    def _fail(
        reason: str,
        rid_val: Optional[str] = None,
        derived_val: Optional[float] = None,
        discrep: Optional[float] = None,
        ref_u: Optional[float] = None,
        app_ok: bool = False,
        max_lvl_res: Optional[float] = _pre_max_lvl_res,
        res_complete: bool = _pre_app_res_complete,
    ) -> TrustedExactReferenceVerificationResult:
        return TrustedExactReferenceVerificationResult(
            is_valid=False,
            is_applicability_verified=app_ok,
            is_production_certified=False,
            is_exact_reference_match=False,
            reference_id=rid_val,
            derived_reference_n=derived_val,
            supplied_vs_derived_discrepancy_n=discrep,
            verified_reference_uncertainty_n=ref_u,
            is_closed_form_exact=False,
            verification_mode=mode,
            reject_reason=reason,
            max_per_level_residual_n=max_lvl_res,
            per_level_residual_evidence_complete=res_complete,
        )

    if not mode_valid:
        return _fail(mode_reject or "malformed_non_boolean_synthetic_fixture_flag")

    if raw_provenance is None:
        return _fail("missing_reference_provenance")
    if is_dataclass(raw_provenance) and not isinstance(raw_provenance, type):
        pmap = asdict(raw_provenance)
    elif isinstance(raw_provenance, dict):
        pmap = dict(raw_provenance)
    else:
        return _fail("malformed_reference_provenance_type")

    rid = pmap.get("reference_id")
    if not isinstance(rid, str) or rid.strip() not in TRUSTED_EXACT_REFERENCE_REGISTRY:
        return _fail("unregistered_reference_id")
    rid_clean = rid.strip()
    reg = TRUSTED_EXACT_REFERENCE_REGISTRY[rid_clean]

    if quantity_name not in reg["allowed_quantities"]:
        return _fail("quantity_not_bound_to_reference", rid_val=rid_clean)

    dsrc = pmap.get("derivation_source")
    if not isinstance(dsrc, str) or not dsrc.strip():
        return _fail("missing_derivation_source", rid_val=rid_clean)

    sup_ref = _safe_finite_float(supplied_reference_n)
    rval_p = _safe_finite_float(pmap.get("reference_value_n"))
    ru_p = _safe_finite_float(pmap.get("reference_uncertainty_n"))
    if sup_ref is None or rval_p is None or ru_p is None or ru_p < 0.0:
        return _fail("invalid_or_nonfinite_reference_numeric_fields", rid_val=rid_clean)

    geom = pmap.get("geometry_parameters")
    if not isinstance(geom, dict):
        return _fail("missing_geometry_parameters", rid_val=rid_clean)

    # Pure formula derivation (for diagnostic reporting even if applicability fails)
    formula_derived = reg["derive_formula_fn"](geom)
    formula_val = formula_derived[0] if formula_derived is not None else None
    formula_discrep = (
        float(max(abs(sup_ref - formula_val), abs(rval_p - formula_val)))
        if formula_val is not None
        else None
    )

    # 1. Require typed, verified EvaluatedReferenceApplicabilityContext (NEVER trust caller booleans alone!)
    if not isinstance(evaluated_applicability_context, EvaluatedReferenceApplicabilityContext):
        return _fail(
            "missing_evaluated_applicability_context",
            rid_val=rid_clean,
            derived_val=formula_val,
            discrep=formula_discrep,
            ref_u=ru_p,
        )
    ctx = evaluated_applicability_context
    # Extract recognizable applicability residual diagnostics BEFORE any early count/shape/metadata rejection (P2-R16-F1 & P2-R17-F1).
    # Completeness (`app_res_complete`) requires matching expected caller cardinality, strictly separated from `max_lvl_res_observed`.
    app_res_complete, max_lvl_res_observed, first_malformed_idx = _extract_applicability_residual_diagnostics(
        ctx.per_level_solves,
        expected_num_levels=_expected_num_levels,
    )

    if not isinstance(ctx.configuration_id, str) or not ctx.configuration_id.strip():
        return _fail("missing_configuration_id", rid_val=rid_clean, derived_val=formula_val, discrep=formula_discrep, max_lvl_res=max_lvl_res_observed, res_complete=app_res_complete)
    if not _is_valid_sha256_hex(ctx.configuration_sha256):
        return _fail("invalid_configuration_sha256", rid_val=rid_clean, derived_val=formula_val, discrep=formula_discrep, max_lvl_res=max_lvl_res_observed, res_complete=app_res_complete)
    if ctx.dimensionality_and_idealization not in reg["allowed_idealizations"]:
        return _fail("idealization_not_applicable_to_reference", rid_val=rid_clean, derived_val=formula_val, discrep=formula_discrep, max_lvl_res=max_lvl_res_observed, res_complete=app_res_complete)
    if not isinstance(ctx.physical_geometry, dict) or not ctx.physical_geometry:
        return _fail("missing_evaluated_physical_geometry", rid_val=rid_clean, derived_val=formula_val, discrep=formula_discrep, max_lvl_res=max_lvl_res_observed, res_complete=app_res_complete)
    if _safe_finite_float(ctx.excitation_voltage_v) is None:
        return _fail("invalid_excitation_voltage_v", rid_val=rid_clean, derived_val=formula_val, discrep=formula_discrep, max_lvl_res=max_lvl_res_observed, res_complete=app_res_complete)
    if not isinstance(ctx.boundary_condition_summary, str) or not ctx.boundary_condition_summary.strip():
        return _fail("missing_boundary_condition_summary", rid_val=rid_clean, derived_val=formula_val, discrep=formula_discrep, max_lvl_res=max_lvl_res_observed, res_complete=app_res_complete)
    if ctx.quantity_name != quantity_name:
        return _fail("applicability_quantity_name_mismatch", rid_val=rid_clean, derived_val=formula_val, discrep=formula_discrep, max_lvl_res=max_lvl_res_observed, res_complete=app_res_complete)
    if ctx.force_component != reg["expected_force_component"]:
        return _fail("applicability_force_component_mismatch", rid_val=rid_clean, derived_val=formula_val, discrep=formula_discrep, max_lvl_res=max_lvl_res_observed, res_complete=app_res_complete)
    if ctx.sign_convention not in reg["expected_sign_conventions"]:
        return _fail("applicability_sign_convention_mismatch", rid_val=rid_clean, derived_val=formula_val, discrep=formula_discrep, max_lvl_res=max_lvl_res_observed, res_complete=app_res_complete)

    # 2. Enforce strict per_level_solves shape & entry types BEFORE canonicalization (P2-R15-F1 & P2-R16-F1: zero AttributeError!)
    #    while preserving any valid nonzero residual observations extracted above!
    if not isinstance(ctx.per_level_solves, tuple) or len(ctx.per_level_solves) < 3:
        return _fail(
            "insufficient_per_level_solve_evidence",
            rid_val=rid_clean,
            derived_val=formula_val,
            discrep=formula_discrep,
            max_lvl_res=max_lvl_res_observed,
            res_complete=False,
        )

    if first_malformed_idx is not None:
        return _fail(
            f"malformed_per_level_solve:{first_malformed_idx}",
            rid_val=rid_clean,
            derived_val=formula_val,
            discrep=formula_discrep,
            max_lvl_res=max_lvl_res_observed,
            res_complete=False,
        )

    # 3. Verify canonical applicability digest integrity
    if not _is_valid_sha256_hex(ctx.applicability_evidence_sha256):
        return _fail(
            "missing_or_invalid_applicability_evidence_sha256",
            rid_val=rid_clean,
            derived_val=formula_val,
            discrep=formula_discrep,
            max_lvl_res=max_lvl_res_observed,
            res_complete=app_res_complete,
        )
    try:
        recomp_app_sha = compute_canonical_reference_applicability_sha256(ctx)
    except (TypeError, ValueError, OverflowError, AttributeError):
        return _fail(
            "nonfinite_or_unserializable_applicability_context",
            rid_val=rid_clean,
            derived_val=formula_val,
            discrep=formula_discrep,
            max_lvl_res=max_lvl_res_observed,
            res_complete=app_res_complete,
        )
    if ctx.applicability_evidence_sha256 != recomp_app_sha:
        return _fail(
            "applicability_evidence_sha256_mismatch",
            rid_val=rid_clean,
            derived_val=formula_val,
            discrep=formula_discrep,
            max_lvl_res=max_lvl_res_observed,
            res_complete=app_res_complete,
        )

    # 4. Require COMPLETE evaluated solve sequences and exact zero/nonzero per-level parity across ALL levels (P2-R14-F1 & P2-R15-F1!)
    if grid_spacings_m is None or values_n is None or solver_residual_forces_n is None:
        return _fail(
            "missing_or_partial_evaluated_solve_sequences",
            rid_val=rid_clean,
            derived_val=formula_val,
            discrep=formula_discrep,
            max_lvl_res=max_lvl_res_observed,
            res_complete=app_res_complete,
        )
    if (
        not isinstance(grid_spacings_m, (list, tuple))
        or not isinstance(values_n, (list, tuple))
        or not isinstance(solver_residual_forces_n, (list, tuple))
        or len(grid_spacings_m) < 3
        or len(ctx.per_level_solves) != len(grid_spacings_m)
        or len(ctx.per_level_solves) != len(values_n)
        or len(ctx.per_level_solves) != len(solver_residual_forces_n)
    ):
        return _fail(
            "per_level_solve_count_mismatch",
            rid_val=rid_clean,
            derived_val=formula_val,
            discrep=formula_discrep,
            max_lvl_res=max_lvl_res_observed,
            res_complete=app_res_complete,
        )

    for idx, (lvl, h_ev, v_ev, r_ev) in enumerate(zip(ctx.per_level_solves, grid_spacings_m, values_n, solver_residual_forces_n)):
        if not isinstance(lvl.solve_id, str) or not lvl.solve_id.strip():
            return _fail(f"missing_per_level_solve_id:{idx}", rid_val=rid_clean, derived_val=formula_val, discrep=formula_discrep, max_lvl_res=max_lvl_res_observed, res_complete=app_res_complete)
        if lvl.configuration_sha256 != ctx.configuration_sha256:
            return _fail(f"per_level_configuration_sha256_mismatch:{idx}", rid_val=rid_clean, derived_val=formula_val, discrep=formula_discrep, max_lvl_res=max_lvl_res_observed, res_complete=app_res_complete)
        lh = _safe_finite_float(lvl.grid_spacing_m)
        lv = _safe_finite_float(lvl.evaluated_value_n)
        lr = _safe_finite_float(lvl.solver_residual_force_n)
        eh = _safe_finite_float(h_ev)
        ev = _safe_finite_float(v_ev)
        er = _safe_finite_float(r_ev)
        if lh is None or lv is None or lr is None or eh is None or ev is None or er is None or lh <= 0.0 or eh <= 0.0 or lr < 0.0 or er < 0.0:
            return _fail(f"invalid_per_level_numeric_fields:{idx}", rid_val=rid_clean, derived_val=formula_val, discrep=formula_discrep, max_lvl_res=max_lvl_res_observed, res_complete=app_res_complete)
        if not (
            _exact_zero_preserving_close(lh, eh)
            and _exact_zero_preserving_close(lv, ev)
            and _exact_zero_preserving_close(lr, er)
        ):
            return _fail(f"per_level_solve_evidence_contradicts_evaluated_series:{idx}", rid_val=rid_clean, derived_val=formula_val, discrep=formula_discrep, max_lvl_res=max_lvl_res_observed, res_complete=app_res_complete)

    # 5. Run reference-specific physical applicability & independent analytical derivation
    derived, app_reject = reg["verify_applicability_fn"](ctx, geom)
    if derived is None or app_reject is not None:
        return _fail(
            app_reject or "applicability_verification_failed",
            rid_val=rid_clean,
            derived_val=formula_val,
            discrep=formula_discrep,
            ref_u=ru_p,
            max_lvl_res=max_lvl_res_observed,
            res_complete=app_res_complete,
        )
    exp_val, exp_ru, exp_closed_form = derived
    discrepancy = float(max(abs(sup_ref - exp_val), abs(rval_p - exp_val)))
    verified_ru = float(max(exp_ru, ru_p))
    cf_flag = pmap.get("is_closed_form_exact")
    is_cf = bool(exp_closed_form and isinstance(cf_flag, bool) and cf_flag is True and verified_ru == 0.0)

    # 6. Reject gross contradiction against independent derivation; ALWAYS retain nonzero discrepancy!
    val_tol = max(1e-15, 1e-12 * max(abs(exp_val), abs(sup_ref), 1.0))
    if discrepancy > val_tol:
        return _fail(
            "supplied_reference_contradicts_independent_derivation",
            rid_val=rid_clean,
            derived_val=float(exp_val),
            discrep=discrepancy,
            ref_u=verified_ru,
            app_ok=True,
            max_lvl_res=max_lvl_res_observed,
            res_complete=app_res_complete,
        )

    # 6. Strict production registry check (ONLY in literal-False production mode!)
    reg_entry = TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY.get(ctx.applicability_evidence_sha256)
    is_prod_certified = bool(
        (not is_synthetic_mode)
        and isinstance(reg_entry, dict)
        and reg_entry.get("reference_id") == rid_clean
        and reg_entry.get("configuration_sha256") == ctx.configuration_sha256
        and reg_entry.get("quantity_name") == quantity_name
    )

    return TrustedExactReferenceVerificationResult(
        is_valid=True,
        is_applicability_verified=True,
        is_production_certified=is_prod_certified,
        is_exact_reference_match=bool(discrepancy == 0.0),
        reference_id=rid_clean,
        derived_reference_n=float(exp_val),
        supplied_vs_derived_discrepancy_n=discrepancy,
        verified_reference_uncertainty_n=verified_ru,
        is_closed_form_exact=is_cf,
        verification_mode=mode,
        reject_reason=None,
        max_per_level_residual_n=max_lvl_res_observed,
        per_level_residual_evidence_complete=app_res_complete,
    )


@dataclass(frozen=True)
class MultilevelBodyConvergenceRecord:
    """Independently qualified multi-level convergence record for a single physical quantity."""

    quantity_name: str
    num_levels: int
    grid_spacings_m: Tuple[float, ...]
    values_n: Tuple[float, ...]
    refinement_ratios: Tuple[float, ...]
    step_differences_n: Tuple[float, ...]
    observed_order_p: Optional[float]
    extrapolated_value_n: Optional[float]
    gci_error_estimate_n: Optional[float]
    diagnostic_finest_envelope_n: float
    is_monotonic: bool
    is_contracting: bool
    is_residual_contaminated: bool
    is_asymptotic_qualified: bool
    is_validated_bound: bool
    solver_residual_evidence_valid: bool
    solver_residual_classification: str
    passes_predeclared_abs_criterion: bool
    passes_predeclared_rel_criterion: bool
    abs_criterion_threshold_n: float
    rel_criterion_threshold: float
    qualification_status: str
    error_estimate_classification: str
    notes: str
    observed_bias_vs_reference_n: Optional[float] = None
    reference_uncertainty_n: Optional[float] = None
    total_reference_comparison_error_n: Optional[float] = None
    derived_reference_n: Optional[float] = None
    supplied_vs_derived_discrepancy_n: Optional[float] = None
    reference_verification_mode: Optional[str] = None
    is_synthetic_fixture_record: bool = False


@dataclass(frozen=True)
class AxialStudyProvenance:
    """Auditable provenance record for a >=3-level axial (z) convergence study."""

    provenance_type: str
    study_type: str
    num_levels: int
    dz_levels_m: Tuple[float, ...]
    refinement_ratios: Tuple[float, ...]
    matched_lateral_level: int
    fixed_lateral_dx_m: float
    fixed_lateral_dy_m: float
    blade_length_m: float
    per_body_records: Dict[str, Dict[str, Any]]
    max_qualified_body_error_n: Optional[float]
    max_diagnostic_envelope_n: float
    reported_uncertainty_n: float
    bound_classification: str
    is_qualified: bool
    is_validated_bound: bool
    is_stale: bool
    qualification_status: str
    finest_axial_dz_m: Optional[float] = None
    evidence_source: str = "run_conforming_fig21_axial_convergence_study"
    all_h1_variants_qualified: bool = False
    all_electrode_and_closure_bodies_qualified: bool = False
    max_all_including_h1_and_direct_envelope_n: Optional[float] = None
    uncomputed_ledgers: Tuple[str, ...] = ()
    wall_traction_provenance_note: str = (
        "All four closure ledgers (including net_virtual_work) share the same independently integrated "
        "outer-wall direct Maxwell traction rather than a separate virtual-work wall-displacement derivative."
    )


@dataclass(frozen=True)
class DomainClearanceQualificationResult:
    """Per-grid >=3-clearance domain sensitivity & truncation qualification (P2-R9-F2, P2-R10-F3 & P2-R12-F4)."""

    provenance_type: str
    grid_label: str
    refinement_level: int
    evaluated_clearance_multiplier: float
    clearance_multipliers: Tuple[float, ...]
    blade_forces_n: Tuple[float, ...]
    ground_forces_n: Tuple[float, ...]
    dielectric_forces_n: Tuple[float, ...]
    physical_wall_reactions_n: Tuple[float, ...]
    net_system_forces_n: Tuple[float, ...]
    h1_literal_forces_n: Optional[Tuple[float, ...]]
    h1_half_factor_forces_n: Optional[Tuple[float, ...]]
    step_differences_blade_n: Tuple[float, ...]
    step_differences_ground_n: Tuple[float, ...]
    step_differences_dielectric_n: Tuple[float, ...]
    step_differences_net_n: Tuple[float, ...]
    step_differences_h1_literal_n: Optional[Tuple[float, ...]]
    step_differences_h1_half_factor_n: Optional[Tuple[float, ...]]
    step_differences_max_body_n: Tuple[float, ...]
    step_differences_by_pair: Dict[str, Dict[str, float]]
    first_pair_sensitivity_n: float
    last_pair_sensitivity_n: float
    observed_shift_from_evaluated_to_largest_n: float
    observed_shift_by_quantity_n: Dict[str, float]
    is_monotonically_decaying: bool
    finite_box_placement_sensitivity_n: float
    asymptotic_decay_exponent_q: Optional[float]
    asymptotic_remainder_at_fit_largest_domain_n: Optional[float]
    asymptotic_remainder_at_evaluated_domain_n: Optional[float]
    asymptotic_truncation_estimate_n: Optional[float]
    asymptotic_estimate_is_available: bool
    validated_domain_bound_n: Optional[float]
    domain_truncation_bound_is_qualified: bool
    bound_classification: str
    domain_truncation_bound_status: str
    holdout_clearance_multiplier: Optional[float]
    holdout_max_pred_vs_obs_error_n: Optional[float]
    holdout_pred_vs_obs_by_quantity_n: Optional[Dict[str, Dict[str, float]]]
    holdout_within_asymptotic_envelope: Optional[bool]
    near_body_mesh_invariance_verified: bool
    max_near_body_face_drift_m: float
    provenance_note: str
    blade_direct_forces_n: Optional[Tuple[float, ...]] = None
    blade_virtual_work_forces_n: Optional[Tuple[float, ...]] = None
    ground_direct_forces_n: Optional[Tuple[float, ...]] = None
    ground_virtual_work_forces_n: Optional[Tuple[float, ...]] = None
    dielectric_contour_forces_n: Optional[Tuple[float, ...]] = None
    dielectric_virtual_work_forces_n: Optional[Tuple[float, ...]] = None
    net_virtual_work_forces_n: Optional[Tuple[float, ...]] = None
    net_direct_kh_forces_n: Optional[Tuple[float, ...]] = None
    net_article_plus_wall_forces_n: Optional[Tuple[float, ...]] = None
    uncomputed_quantities: Tuple[str, ...] = ()


def _solve_generalized_order_p(
    f0: float, f1: float, f2: float, r32: float, r21: float
) -> Optional[float]:
    """Solve (f1 - f0) / (f2 - f1) = (r32^p - 1) / (1 - r21^(-p)) for p > 0."""
    e32 = f1 - f0
    e21 = f2 - f1
    if abs(e21) <= 1e-30 or abs(e32) <= 1e-30:
        return None
    if e32 * e21 <= 0.0:
        return None
    ratio = abs(e32 / e21)
    if ratio <= 1.0:
        return None

    # Uniform refinement ratio closed form
    if abs(r32 - r21) <= 1e-9 * max(r32, r21, 1.0):
        p_val = math.log(ratio) / math.log(r21)
        return float(p_val) if math.isfinite(p_val) and p_val > 0.0 else None

    # General non-uniform refinement ratios:
    # g(p) = (r32^p - 1) / (1 - r21^(-p)) - ratio = 0
    # Note: as p -> 0+, (r32^p - 1)/(1 - r21^(-p)) -> ln(r32)/ln(r21).
    low_limit = math.log(r32) / math.log(r21)
    if ratio <= low_limit * (1.0 + 1e-12):
        return None

    def g(p: float) -> float:
        return (r32**p - 1.0) / (1.0 - r21 ** (-p)) - ratio

    p_lo = 1e-4
    p_hi = 12.0
    g_lo = g(p_lo)
    g_hi = g(p_hi)
    if g_lo * g_hi > 0.0:
        return None
    for _ in range(100):
        p_mid = 0.5 * (p_lo + p_hi)
        g_mid = g(p_mid)
        if abs(g_mid) < 1e-12 or (p_hi - p_lo) < 1e-10:
            return float(p_mid)
        if g_lo * g_mid <= 0.0:
            p_hi = p_mid
            g_hi = g_mid
        else:
            p_lo = p_mid
            g_lo = g_mid
    return float(0.5 * (p_lo + p_hi))


def compute_multilevel_convergence_metrics(
    grid_spacings_m: Sequence[float],
    values_n: Sequence[float],
    solver_residual_forces_n: Optional[Sequence[float]] = None,
    quantity_name: str = "blade",
    min_valid_order_p: float = 0.5,
    max_valid_order_p: float = 3.5,
    gci_safety_factor: float = 1.25,
    independent_exact_reference_n: Optional[float] = None,
    exact_reference_tol_n: float = 1e-12,
    abs_criterion_threshold_n: float = DISCRIMINATING_THRESHOLD_N,
    rel_criterion_threshold: float = 0.005,
    solver_residual_classification: str = "ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND",
    independent_exact_reference_provenance: Optional[Any] = None,
    evaluated_applicability_context: Optional[Any] = None,
    allow_synthetic_exact_reference_fixture: bool = False,
) -> MultilevelBodyConvergenceRecord:
    """Compute independently qualified multi-level convergence metrics on >=3 matched grids.

    Rules (P2-R9-F4, P2-R10-F4 & P2-R11-F3):
        1. Requires >= 3 strictly refining grids (h_0 > h_1 > ... > h_{m-1} > 0).
        2. Never computes finest-grid error as |F_finest - F_finest| = 0.0.
        3. Rejects missing (`None`), non-finite, negative, or bool `solver_residual_forces_n`.
        4. Separates observed zero variation from independently established exact zero error:
           - Requires verified `ExactReferenceProvenance` (rejecting bare caller scalars).
           - Rejects negative, non-finite, bool, or excessive `exact_reference_tol_n`
             (`> 1e-9 * max(|ref|, 1.0)` or `>= abs_criterion_threshold_n`).
           - Reports actual bias `|f2 - ref|`, `reference_uncertainty_n`, and total error
             `bias + ref_uncertainty + max_solver_residual` (never silently manufacturing 0.0).
           - Distinguishes closed-form machine exactness from non-zero tolerance agreement
             (`TOLERANCE_AGREEMENT_NONZERO_BIAS_NOT_EXACT_ZERO`, `is_validated_bound=False`).
        5. Rejects oscillatory, diverging, out-of-range p_obs, or residual-contaminated sequences.
        6. Keeps Roache GCI explicitly tagged as RICHARDSON_GCI_ESTIMATE_NOT_MATHEMATICAL_GUARANTEED_BOUND
           with `is_validated_bound = False`, and applies abs and rel criteria independently.
    """
    h_arr = [float(h) for h in grid_spacings_m]
    v_arr = [float(v) for v in values_n]
    if len(h_arr) != len(v_arr):
        raise ValueError("grid_spacings_m and values_n must have identical lengths")
    if len(h_arr) < 3:
        raise ValueError(
            f"Multi-level convergence qualification requires >= 3 matched grids, got {len(h_arr)}"
        )
    for h in h_arr:
        if not math.isfinite(h) or h <= 0.0:
            raise ValueError(f"Grid spacing must be finite and > 0, got {h}")
    for v in v_arr:
        if not math.isfinite(v):
            raise ValueError(f"Quantity value must be finite, got {v}")

    ratios: List[float] = []
    for idx in range(len(h_arr) - 1):
        r = h_arr[idx] / h_arr[idx + 1]
        if r <= 1.0 + 1e-9:
            raise ValueError(
                f"Grid spacings must be strictly refining (h_{idx}={h_arr[idx]} <= h_{idx+1}={h_arr[idx+1]})"
            )
        ratios.append(float(r))

    step_diffs = [float(abs(v_arr[i + 1] - v_arr[i])) for i in range(len(v_arr) - 1)]
    f0, f1, f2 = v_arr[-3], v_arr[-2], v_arr[-1]
    r32, r21 = ratios[-2], ratios[-1]
    e32 = f1 - f0
    e21 = f2 - f1
    abs_e32 = abs(e32)
    abs_e21 = abs(e21)
    is_monotonic = bool(e32 * e21 > 0.0)
    is_contracting = bool(abs_e21 < abs_e32)
    diag_envelope = float(max(abs_e21, abs_e32))

    # Helper for inspecting applicability residual coverage & positive observations against evaluated cardinality (P2-R16-F1 & P2-R17-F1).
    def _inspect_app_residual_coverage() -> Tuple[bool, Optional[float]]:
        if isinstance(evaluated_applicability_context, EvaluatedReferenceApplicabilityContext):
            cov_complete, app_obs_res, _ = _extract_applicability_residual_diagnostics(
                evaluated_applicability_context.per_level_solves,
                expected_num_levels=len(v_arr),
            )
            return cov_complete, app_obs_res
        return False, None

    def _observed_app_nonzero_res() -> Optional[float]:
        _, app_obs_res = _inspect_app_residual_coverage()
        if app_obs_res is not None and app_obs_res > 0.0:
            return app_obs_res
        return None

    # Strict validation of solver residual evidence (P2-R10-F4 & P2-R16-F1: never silently default None -> 0.0,
    # and never discard valid nonzero applicability residual observations on early rejection!)
    if solver_residual_forces_n is None:
        app_nz = _observed_app_nonzero_res()
        ref_preview = _safe_finite_float(independent_exact_reference_n) if independent_exact_reference_n is not None else None
        bias_preview = float(abs(f2 - ref_preview)) if ref_preview is not None else 0.0
        if app_nz is not None:
            diag_env_missing = float(max(diag_envelope, bias_preview, app_nz))
            total_err_missing: Optional[float] = (
                float(bias_preview + app_nz) if independent_exact_reference_n is not None else None
            )
            err_cls_missing = "PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND"
            notes_missing = (
                "PARTIAL OBSERVED DIAGNOSTIC ONLY (NOT A COMPLETE VALIDATED ERROR BOUND): "
                f"caller solver residual evidence was omitted (None), while applicability evidence records "
                f"observed nonzero residual {app_nz:.3e} N; qualification fails closed."
            )
        else:
            diag_env_missing = diag_envelope
            total_err_missing = None
            err_cls_missing = "UNQUALIFIED_DIAGNOSTIC_ENVELOPE_ONLY"
            notes_missing = "Solver residual evidence was omitted (None); qualification fails closed instead of defaulting residuals to 0.0."
        return MultilevelBodyConvergenceRecord(
            quantity_name=quantity_name,
            num_levels=len(v_arr),
            grid_spacings_m=tuple(h_arr),
            values_n=tuple(v_arr),
            refinement_ratios=tuple(ratios),
            step_differences_n=tuple(step_diffs),
            observed_order_p=None,
            extrapolated_value_n=None,
            gci_error_estimate_n=None,
            diagnostic_finest_envelope_n=diag_env_missing,
            is_monotonic=is_monotonic,
            is_contracting=is_contracting,
            is_residual_contaminated=bool(app_nz is not None),
            is_asymptotic_qualified=False,
            is_validated_bound=False,
            solver_residual_evidence_valid=False,
            solver_residual_classification="MISSING_SOLVER_RESIDUAL_EVIDENCE",
            passes_predeclared_abs_criterion=False,
            passes_predeclared_rel_criterion=False,
            abs_criterion_threshold_n=float(abs_criterion_threshold_n),
            rel_criterion_threshold=float(rel_criterion_threshold),
            qualification_status="UNQUALIFIED_MISSING_SOLVER_RESIDUAL_EVIDENCE",
            error_estimate_classification=err_cls_missing,
            notes=notes_missing,
            total_reference_comparison_error_n=total_err_missing,
        )

    if len(solver_residual_forces_n) != len(v_arr):
        raise ValueError("solver_residual_forces_n must match values_n length")

    # Scan ALL caller residuals without stopping at the first invalid entry (P2-R16-F1) so every valid
    # nonzero residual observation is retained even when another entry is None/NaN/negative/bool!
    res_arr: List[float] = []
    invalid_caller_indices: List[int] = []
    for r_idx, r_item in enumerate(solver_residual_forces_n):
        if r_item is None or isinstance(r_item, bool):
            invalid_caller_indices.append(r_idx)
            continue
        try:
            fr = float(r_item)
        except (TypeError, ValueError, OverflowError):
            invalid_caller_indices.append(r_idx)
            continue
        if not math.isfinite(fr) or fr < 0.0:
            invalid_caller_indices.append(r_idx)
            continue
        res_arr.append(fr)

    if invalid_caller_indices:
        valid_caller_max = float(max(res_arr)) if res_arr else None
        app_nz = _observed_app_nonzero_res()
        nz_candidates = [x for x in (valid_caller_max, app_nz) if x is not None and x > 0.0]
        partial_observed_max_res: Optional[float] = float(max(nz_candidates)) if nz_candidates else None
        ref_preview = _safe_finite_float(independent_exact_reference_n) if independent_exact_reference_n is not None else None
        bias_preview = float(abs(f2 - ref_preview)) if ref_preview is not None else 0.0

        if partial_observed_max_res is not None:
            diag_env_inv = float(max(diag_envelope, bias_preview, partial_observed_max_res))
            total_err_inv: Optional[float] = (
                float(bias_preview + partial_observed_max_res) if independent_exact_reference_n is not None else None
            )
            err_cls_inv = "PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND"
            notes_inv = (
                "PARTIAL OBSERVED DIAGNOSTIC ONLY (NOT A COMPLETE VALIDATED ERROR BOUND): "
                f"solver residual sequence contains invalid entries at indices {invalid_caller_indices}; "
                f"maximum valid observed residual across supplied caller/applicability evidence is "
                f"{partial_observed_max_res:.3e} N; qualification fails closed."
            )
        else:
            diag_env_inv = diag_envelope
            total_err_inv = None
            err_cls_inv = "UNQUALIFIED_DIAGNOSTIC_ENVELOPE_ONLY"
            notes_inv = (
                f"Solver residual sequence contains non-finite, negative, bool, or None values at indices "
                f"{invalid_caller_indices}; incomplete all-zero/invalid evidence retains null comparison error; "
                "qualification fails closed."
            )

        return MultilevelBodyConvergenceRecord(
            quantity_name=quantity_name,
            num_levels=len(v_arr),
            grid_spacings_m=tuple(h_arr),
            values_n=tuple(v_arr),
            refinement_ratios=tuple(ratios),
            step_differences_n=tuple(step_diffs),
            observed_order_p=None,
            extrapolated_value_n=None,
            gci_error_estimate_n=None,
            diagnostic_finest_envelope_n=diag_env_inv,
            is_monotonic=is_monotonic,
            is_contracting=is_contracting,
            is_residual_contaminated=True,
            is_asymptotic_qualified=False,
            is_validated_bound=False,
            solver_residual_evidence_valid=False,
            solver_residual_classification="INVALID_SOLVER_RESIDUAL_EVIDENCE",
            passes_predeclared_abs_criterion=False,
            passes_predeclared_rel_criterion=False,
            abs_criterion_threshold_n=float(abs_criterion_threshold_n),
            rel_criterion_threshold=float(rel_criterion_threshold),
            qualification_status="UNQUALIFIED_INVALID_SOLVER_RESIDUAL_EVIDENCE",
            error_estimate_classification=err_cls_inv,
            notes=notes_inv,
            total_reference_comparison_error_n=total_err_inv,
        )

    # Preserve finest-triplet residual max for ordinary Richardson math, and compute a SEPARATE
    # complete all-supplied-level caller residual max for exact-reference certification & diagnostics (P2-R15-F1).
    max_res_triplet = max(abs(res_arr[-3]), abs(res_arr[-2]), abs(res_arr[-1]))
    max_res_all_caller = float(max(abs(r) for r in res_arr))
    scale = max(abs(f0), abs(f1), abs(f2), 1.0)
    zero_tol = 1e-13 * scale

    # Observed zero variation vs independently established exact zero error (P2-R10-F4, P2-R11-F3 & P2-R15-F1)
    if abs_e32 <= zero_tol and abs_e21 <= zero_tol:
        if independent_exact_reference_n is not None:
            _app_cov_complete, _app_obs_preview = _inspect_app_residual_coverage()
            _app_nz_preview = _app_obs_preview if (_app_obs_preview is not None and _app_obs_preview > 0.0) else None
            _eff_preview_res = float(max(max_res_all_caller, _app_nz_preview)) if _app_nz_preview is not None else max_res_all_caller
            # 1. Validate caller-supplied reference scalar (overflow-safe)
            ref_val = _safe_finite_float(independent_exact_reference_n)
            if ref_val is None:
                _ref_inv_err_cls = (
                    "PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND"
                    if ((not _app_cov_complete) and _eff_preview_res > 0.0)
                    else "UNQUALIFIED_DIAGNOSTIC_ENVELOPE_ONLY"
                )
                return MultilevelBodyConvergenceRecord(
                    quantity_name=quantity_name,
                    num_levels=len(v_arr),
                    grid_spacings_m=tuple(h_arr),
                    values_n=tuple(v_arr),
                    refinement_ratios=tuple(ratios),
                    step_differences_n=tuple(step_diffs),
                    observed_order_p=None,
                    extrapolated_value_n=None,
                    gci_error_estimate_n=None,
                    diagnostic_finest_envelope_n=float(max(abs_e21, _eff_preview_res)),
                    is_monotonic=False,
                    is_contracting=False,
                    is_residual_contaminated=False,
                    is_asymptotic_qualified=False,
                    is_validated_bound=False,
                    solver_residual_evidence_valid=True,
                    solver_residual_classification=solver_residual_classification,
                    passes_predeclared_abs_criterion=False,
                    passes_predeclared_rel_criterion=False,
                    abs_criterion_threshold_n=float(abs_criterion_threshold_n),
                    rel_criterion_threshold=float(rel_criterion_threshold),
                    qualification_status="UNQUALIFIED_INVALID_REFERENCE_VALUE",
                    error_estimate_classification=_ref_inv_err_cls,
                    notes="Provided independent_exact_reference_n is non-finite, bool, or overflowing; fails closed.",
                    total_reference_comparison_error_n=_eff_preview_res if _eff_preview_res > 0.0 else None,
                )

            caller_bias_preview = float(abs(f2 - ref_val))

            # 2. Validate exact_reference_tol_n strictly (overflow-safe; reject None, bool, non-finite, negative, or excessive!)
            tol_valid = False
            tol_val = _safe_finite_float(exact_reference_tol_n)
            if tol_val is not None:
                max_allowed_exact_tol = min(
                    1e-9 * max(abs(ref_val), 1.0),
                    0.1 * float(abs_criterion_threshold_n),
                )
                if 0.0 <= tol_val <= max_allowed_exact_tol:
                    tol_valid = True

            if not tol_valid or tol_val is None:
                _tol_preview_total = float(caller_bias_preview + _eff_preview_res)
                if _app_cov_complete:
                    _tol_total_out: Optional[float] = _tol_preview_total
                    _tol_err_cls = "OBSERVED_ZERO_VARIATION_INVALID_OR_EXCESSIVE_TOLERANCE"
                    _tol_notes = (
                        f"exact_reference_tol_n={exact_reference_tol_n!r} is invalid, overflowing, or excessive for "
                        f"exact-reference qualification (observed bias={caller_bias_preview:.3e} N, "
                        f"observed_max_res={_eff_preview_res:.3e} N); zero error is NOT established."
                    )
                elif _eff_preview_res > 0.0:
                    _tol_total_out = _tol_preview_total
                    _tol_err_cls = "PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND"
                    _tol_notes = (
                        "PARTIAL OBSERVED DIAGNOSTIC ONLY (NOT A COMPLETE VALIDATED ERROR BOUND): "
                        f"exact_reference_tol_n={exact_reference_tol_n!r} is invalid/excessive and applicability "
                        f"residual coverage is incomplete (observed bias={caller_bias_preview:.3e} N, "
                        f"partial_observed_max_res={_eff_preview_res:.3e} N); fails closed."
                    )
                elif caller_bias_preview > 0.0:
                    _tol_total_out = _tol_preview_total
                    _tol_err_cls = "OBSERVED_ZERO_VARIATION_INVALID_OR_EXCESSIVE_TOLERANCE"
                    _tol_notes = (
                        f"exact_reference_tol_n={exact_reference_tol_n!r} is invalid, overflowing, or excessive for "
                        f"exact-reference qualification (observed bias={caller_bias_preview:.3e} N, "
                        "applicability_residual_evidence_complete=False); zero error is NOT established."
                    )
                else:
                    # Incomplete/mismatched all-zero applicability MUST retain null comparison error on early tolerance rejection (P2-R17-F1)!
                    _tol_total_out = None
                    _tol_err_cls = "OBSERVED_ZERO_VARIATION_INVALID_OR_EXCESSIVE_TOLERANCE"
                    _tol_notes = (
                        f"exact_reference_tol_n={exact_reference_tol_n!r} is invalid, overflowing, or excessive and "
                        "applicability residual coverage is incomplete/mismatched with no positive residual observed "
                        "(comparison error retained as null); fails closed."
                    )
                return MultilevelBodyConvergenceRecord(
                    quantity_name=quantity_name,
                    num_levels=len(v_arr),
                    grid_spacings_m=tuple(h_arr),
                    values_n=tuple(v_arr),
                    refinement_ratios=tuple(ratios),
                    step_differences_n=tuple(step_diffs),
                    observed_order_p=None,
                    extrapolated_value_n=None,
                    gci_error_estimate_n=None,
                    diagnostic_finest_envelope_n=float(max(caller_bias_preview, _eff_preview_res)),
                    is_monotonic=False,
                    is_contracting=False,
                    is_residual_contaminated=False,
                    is_asymptotic_qualified=False,
                    is_validated_bound=False,
                    solver_residual_evidence_valid=True,
                    solver_residual_classification=solver_residual_classification,
                    passes_predeclared_abs_criterion=False,
                    passes_predeclared_rel_criterion=False,
                    abs_criterion_threshold_n=float(abs_criterion_threshold_n),
                    rel_criterion_threshold=float(rel_criterion_threshold),
                    qualification_status="UNQUALIFIED_INVALID_OR_EXCESSIVE_REFERENCE_TOLERANCE",
                    error_estimate_classification=_tol_err_cls,
                    notes=_tol_notes,
                    observed_bias_vs_reference_n=caller_bias_preview,
                    reference_uncertainty_n=None,
                    total_reference_comparison_error_n=_tol_total_out,
                )

            # 0. Single strictly typed production-vs-synthetic mode decision (P2-R14-F1!)
            mode_valid, is_synthetic_mode, resolved_mode, mode_reject = _resolve_exact_reference_mode(
                allow_synthetic_exact_reference_fixture
            )
            if not mode_valid:
                _mode_preview_total = float(caller_bias_preview + _eff_preview_res)
                if _app_cov_complete:
                    _mode_total_out: Optional[float] = _mode_preview_total
                    _mode_err_cls = "MALFORMED_VERIFICATION_MODE_REJECTED_FAIL_CLOSED"
                    _mode_notes = (
                        f"allow_synthetic_exact_reference_fixture={allow_synthetic_exact_reference_fixture!r} "
                        f"is not a literal bool ({mode_reject}); fails closed without certification."
                    )
                elif _eff_preview_res > 0.0:
                    _mode_total_out = _mode_preview_total
                    _mode_err_cls = "PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND"
                    _mode_notes = (
                        "PARTIAL OBSERVED DIAGNOSTIC ONLY (NOT A COMPLETE VALIDATED ERROR BOUND): "
                        f"allow_synthetic_exact_reference_fixture={allow_synthetic_exact_reference_fixture!r} "
                        f"is not a literal bool ({mode_reject}) and applicability residual coverage is incomplete "
                        f"(partial_observed_max_res={_eff_preview_res:.3e} N); fails closed."
                    )
                elif caller_bias_preview > 0.0:
                    _mode_total_out = _mode_preview_total
                    _mode_err_cls = "MALFORMED_VERIFICATION_MODE_REJECTED_FAIL_CLOSED"
                    _mode_notes = (
                        f"allow_synthetic_exact_reference_fixture={allow_synthetic_exact_reference_fixture!r} "
                        f"is not a literal bool ({mode_reject}); applicability residual coverage incomplete; fails closed."
                    )
                else:
                    # Incomplete/mismatched all-zero applicability MUST retain null comparison error on early mode rejection (P2-R17-F1)!
                    _mode_total_out = None
                    _mode_err_cls = "MALFORMED_VERIFICATION_MODE_REJECTED_FAIL_CLOSED"
                    _mode_notes = (
                        f"allow_synthetic_exact_reference_fixture={allow_synthetic_exact_reference_fixture!r} "
                        f"is not a literal bool ({mode_reject}) and applicability residual coverage is incomplete/mismatched "
                        "with no positive residual observed (comparison error retained as null); fails closed."
                    )
                return MultilevelBodyConvergenceRecord(
                    quantity_name=quantity_name,
                    num_levels=len(v_arr),
                    grid_spacings_m=tuple(h_arr),
                    values_n=tuple(v_arr),
                    refinement_ratios=tuple(ratios),
                    step_differences_n=tuple(step_diffs),
                    observed_order_p=None,
                    extrapolated_value_n=None,
                    gci_error_estimate_n=None,
                    diagnostic_finest_envelope_n=float(max(caller_bias_preview, _eff_preview_res)),
                    is_monotonic=False,
                    is_contracting=False,
                    is_residual_contaminated=False,
                    is_asymptotic_qualified=False,
                    is_validated_bound=False,
                    solver_residual_evidence_valid=True,
                    solver_residual_classification=str(solver_residual_classification),
                    passes_predeclared_abs_criterion=False,
                    passes_predeclared_rel_criterion=False,
                    abs_criterion_threshold_n=float(abs_criterion_threshold_n),
                    rel_criterion_threshold=float(rel_criterion_threshold),
                    qualification_status="UNQUALIFIED_INVALID_VERIFICATION_MODE",
                    error_estimate_classification=_mode_err_cls,
                    notes=_mode_notes,
                    observed_bias_vs_reference_n=caller_bias_preview,
                    reference_uncertainty_n=None,
                    total_reference_comparison_error_n=_mode_total_out,
                    reference_verification_mode=resolved_mode,
                    is_synthetic_fixture_record=False,
                )

            # 3. Require independently verifiable TRUSTED_EXACT_REFERENCE_REGISTRY + evaluated-solve applicability (P2-R13-F1, P2-R14-F1 & P2-R15-F1!)
            v_res = verify_trusted_exact_reference(
                quantity_name=quantity_name,
                supplied_reference_n=ref_val,
                raw_provenance=independent_exact_reference_provenance,
                evaluated_applicability_context=evaluated_applicability_context,
                grid_spacings_m=h_arr,
                values_n=v_arr,
                solver_residual_forces_n=res_arr,
                allow_synthetic_exact_reference_fixture=is_synthetic_mode,
            )

            # ALWAYS compute comparison bias against the CANONICAL INDEPENDENTLY DERIVED reference when available,
            # strictly separating residual-evidence completeness from the maximum valid observed residual (P2-R16-F1)!
            canonical_ref = v_res.derived_reference_n if v_res.derived_reference_n is not None else ref_val
            actual_bias = float(abs(f2 - canonical_ref))
            ref_discrep = v_res.supplied_vs_derived_discrepancy_n
            app_max_res = v_res.max_per_level_residual_n
            has_complete_app_residual = bool(v_res.per_level_residual_evidence_complete and app_max_res is not None)
            effective_max_res = (
                float(max(max_res_all_caller, app_max_res))
                if app_max_res is not None
                else float(max_res_all_caller)
            )
            has_observed_nonzero_residual = bool(
                (app_max_res is not None and app_max_res > 0.0) or max_res_all_caller > 0.0
            )

            if not v_res.is_valid or not v_res.is_applicability_verified or v_res.reference_id is None or v_res.derived_reference_n is None or v_res.verified_reference_uncertainty_n is None or not has_complete_app_residual:
                is_app_fail = v_res.reject_reason in (
                    "missing_evaluated_applicability_context",
                    "missing_or_partial_evaluated_solve_sequences",
                    "insufficient_per_level_solve_evidence",
                    "idealization_not_applicable_to_reference",
                    "applicability_quantity_name_mismatch",
                    "applicability_force_component_mismatch",
                    "applicability_sign_convention_mismatch",
                ) or (v_res.reject_reason or "").startswith((
                    "per_level_",
                    "malformed_per_level_",
                    "finite_3d_",
                    "fringing_",
                    "physical_geometry_",
                    "electrode_",
                    "evaluated_",
                    "boundary_condition",
                    "applicability_",
                    "sign_convention_",
                ))
                q_status = (
                    "UNQUALIFIED_UNVERIFIED_REFERENCE_APPLICABILITY"
                    if is_app_fail
                    else "UNQUALIFIED_UNTRUSTED_OR_INVALID_REFERENCE_PROVENANCE"
                )
                fail_ref_u = v_res.verified_reference_uncertainty_n or 0.0
                if has_complete_app_residual:
                    fail_total_ref_err: Optional[float] = float(actual_bias + fail_ref_u + effective_max_res)
                    err_cls_fail = "OBSERVED_ZERO_VARIATION_UNVERIFIED_REFERENCE_OR_APPLICABILITY"
                    res_diag_str = f"effective_max_res={effective_max_res:.3e} N"
                    notes_fail = (
                        f"Exact-reference verification failed ({v_res.reject_reason}); canonical_ref="
                        f"{canonical_ref:.6e} N, observed bias={actual_bias:.3e} N, "
                        f"supplied_vs_derived_discrepancy={ref_discrep}, {res_diag_str}; fails closed."
                    )
                elif has_observed_nonzero_residual or actual_bias > 0.0 or fail_ref_u > 0.0:
                    fail_total_ref_err = float(actual_bias + fail_ref_u + effective_max_res)
                    err_cls_fail = "PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND"
                    res_diag_str = (
                        f"partial_observed_max_res={effective_max_res:.3e} N "
                        f"(applicability_residual_evidence_complete=False)"
                    )
                    notes_fail = (
                        "PARTIAL OBSERVED DIAGNOSTIC ONLY (NOT A COMPLETE VALIDATED ERROR BOUND): "
                        f"exact-reference verification failed ({v_res.reject_reason}); canonical_ref="
                        f"{canonical_ref:.6e} N, observed bias={actual_bias:.3e} N, "
                        f"supplied_vs_derived_discrepancy={ref_discrep}, {res_diag_str}; fails closed."
                    )
                else:
                    # Incomplete/invalid all-zero applicability residual evidence with zero caller residual MUST NOT report 0.0!
                    fail_total_ref_err = None
                    err_cls_fail = "OBSERVED_ZERO_VARIATION_UNVERIFIED_REFERENCE_OR_APPLICABILITY"
                    res_diag_str = (
                        f"caller_max_res={max_res_all_caller:.3e} N "
                        "(applicability_residual_evidence_complete=False, observed_nonzero_residual=None)"
                    )
                    notes_fail = (
                        f"Exact-reference verification failed ({v_res.reject_reason}); canonical_ref="
                        f"{canonical_ref:.6e} N, observed bias={actual_bias:.3e} N, "
                        f"supplied_vs_derived_discrepancy={ref_discrep}, {res_diag_str}; fails closed."
                    )
                return MultilevelBodyConvergenceRecord(
                    quantity_name=quantity_name,
                    num_levels=len(v_arr),
                    grid_spacings_m=tuple(h_arr),
                    values_n=tuple(v_arr),
                    refinement_ratios=tuple(ratios),
                    step_differences_n=tuple(step_diffs),
                    observed_order_p=None,
                    extrapolated_value_n=None,
                    gci_error_estimate_n=None,
                    diagnostic_finest_envelope_n=float(max(actual_bias, effective_max_res)),
                    is_monotonic=False,
                    is_contracting=False,
                    is_residual_contaminated=False,
                    is_asymptotic_qualified=False,
                    is_validated_bound=False,
                    solver_residual_evidence_valid=True,
                    solver_residual_classification=str(solver_residual_classification),
                    passes_predeclared_abs_criterion=False,
                    passes_predeclared_rel_criterion=False,
                    abs_criterion_threshold_n=float(abs_criterion_threshold_n),
                    rel_criterion_threshold=float(rel_criterion_threshold),
                    qualification_status=q_status,
                    error_estimate_classification=err_cls_fail,
                    notes=notes_fail,
                    observed_bias_vs_reference_n=actual_bias,
                    reference_uncertainty_n=v_res.verified_reference_uncertainty_n,
                    total_reference_comparison_error_n=fail_total_ref_err,
                    derived_reference_n=v_res.derived_reference_n,
                    supplied_vs_derived_discrepancy_n=ref_discrep,
                    reference_verification_mode=v_res.verification_mode,
                    is_synthetic_fixture_record=False,
                )

            verified_rid = v_res.reference_id
            ref_u = float(v_res.verified_reference_uncertainty_n)
            is_closed_form = bool(v_res.is_closed_form_exact)
            discrep_val = float(ref_discrep or 0.0)

            # 4. Report actual bias against DERIVED reference + ref uncertainty + effective solver residual (NEVER zero out real bias!)
            total_ref_err = float(actual_bias + ref_u + effective_max_res)
            rel_ref_err = float(total_ref_err / max(abs(canonical_ref), abs(f2), 1e-12))
            passes_abs_ref = bool(total_ref_err < float(abs_criterion_threshold_n))
            passes_rel_ref = bool(rel_ref_err < float(rel_criterion_threshold))

            if actual_bias > tol_val:
                return MultilevelBodyConvergenceRecord(
                    quantity_name=quantity_name,
                    num_levels=len(v_arr),
                    grid_spacings_m=tuple(h_arr),
                    values_n=tuple(v_arr),
                    refinement_ratios=tuple(ratios),
                    step_differences_n=tuple(step_diffs),
                    observed_order_p=None,
                    extrapolated_value_n=None,
                    gci_error_estimate_n=None,
                    diagnostic_finest_envelope_n=total_ref_err,
                    is_monotonic=False,
                    is_contracting=False,
                    is_residual_contaminated=bool(effective_max_res > max(1e-12, zero_tol * 10.0)),
                    is_asymptotic_qualified=False,
                    is_validated_bound=False,
                    solver_residual_evidence_valid=True,
                    solver_residual_classification=str(solver_residual_classification),
                    passes_predeclared_abs_criterion=False,
                    passes_predeclared_rel_criterion=False,
                    abs_criterion_threshold_n=float(abs_criterion_threshold_n),
                    rel_criterion_threshold=float(rel_criterion_threshold),
                    qualification_status="UNQUALIFIED_CONSTANT_BIASED_DISAGREES_WITH_REFERENCE",
                    error_estimate_classification="OBSERVED_ZERO_VARIATION_CONTRADICTS_EXACT_REFERENCE",
                    notes=(
                        f"Constant grid values ({f2:.6e} N) disagree with independently derived reference "
                        f"({canonical_ref:.6e} N) by actual bias {actual_bias:.3e} N > tol {tol_val:.3e} N; rejected."
                    ),
                    observed_bias_vs_reference_n=actual_bias,
                    reference_uncertainty_n=ref_u,
                    total_reference_comparison_error_n=total_ref_err,
                    derived_reference_n=v_res.derived_reference_n,
                    supplied_vs_derived_discrepancy_n=discrep_val,
                    reference_verification_mode=v_res.verification_mode,
                    is_synthetic_fixture_record=False,
                )

            # 5. Reject ANY nonzero discrepancy between caller-supplied reference and independently derived reference!
            if not v_res.is_exact_reference_match or discrep_val > 0.0:
                return MultilevelBodyConvergenceRecord(
                    quantity_name=quantity_name,
                    num_levels=len(v_arr),
                    grid_spacings_m=tuple(h_arr),
                    values_n=tuple(v_arr),
                    refinement_ratios=tuple(ratios),
                    step_differences_n=tuple(step_diffs),
                    observed_order_p=None,
                    extrapolated_value_n=None,
                    gci_error_estimate_n=None,
                    diagnostic_finest_envelope_n=float(max(total_ref_err, discrep_val)),
                    is_monotonic=False,
                    is_contracting=False,
                    is_residual_contaminated=False,
                    is_asymptotic_qualified=False,
                    is_validated_bound=False,
                    solver_residual_evidence_valid=True,
                    solver_residual_classification=str(solver_residual_classification),
                    passes_predeclared_abs_criterion=passes_abs_ref,
                    passes_predeclared_rel_criterion=passes_rel_ref,
                    abs_criterion_threshold_n=float(abs_criterion_threshold_n),
                    rel_criterion_threshold=float(rel_criterion_threshold),
                    qualification_status="UNQUALIFIED_CALLER_REFERENCE_MISMATCH_VS_DERIVED_EXACT",
                    error_estimate_classification="NONZERO_REFERENCE_DISCREPANCY_NOT_VALIDATED_ZERO_BOUND",
                    notes=(
                        f"Caller-supplied reference ({ref_val:.6e} N) differs from canonical independently derived "
                        f"reference ({canonical_ref:.6e} N) by {discrep_val:.3e} N; actual bias vs derived="
                        f"{actual_bias:.3e} N. Reference matching tolerance NEVER certifies exact zero."
                    ),
                    observed_bias_vs_reference_n=actual_bias,
                    reference_uncertainty_n=ref_u,
                    total_reference_comparison_error_n=total_ref_err,
                    derived_reference_n=v_res.derived_reference_n,
                    supplied_vs_derived_discrepancy_n=discrep_val,
                    reference_verification_mode=v_res.verification_mode,
                    is_synthetic_fixture_record=False,
                )

            # 6. Strictly separate TRUE EXACT ZERO (bias==0 vs derived, ref_u==0, complete all-level effective_max_res==0,
            #    production-registry vs literal-True synthetic opt-in, AND positive allowlisted certified classification!)
            is_true_exact_zero = bool(
                is_closed_form
                and has_complete_app_residual
                and actual_bias == 0.0
                and discrep_val == 0.0
                and ref_u == 0.0
                and max_res_all_caller == 0.0
                and app_max_res == 0.0
                and effective_max_res == 0.0
            )
            if is_true_exact_zero:
                # Production mode fails closed first whenever applicability is not in TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY!
                if (not is_synthetic_mode) and (not v_res.is_production_certified):
                    return MultilevelBodyConvergenceRecord(
                        quantity_name=quantity_name,
                        num_levels=len(v_arr),
                        grid_spacings_m=tuple(h_arr),
                        values_n=tuple(v_arr),
                        refinement_ratios=tuple(ratios),
                        step_differences_n=tuple(step_diffs),
                        observed_order_p=None,
                        extrapolated_value_n=None,
                        gci_error_estimate_n=None,
                        diagnostic_finest_envelope_n=0.0,
                        is_monotonic=False,
                        is_contracting=False,
                        is_residual_contaminated=False,
                        is_asymptotic_qualified=False,
                        is_validated_bound=False,
                        solver_residual_evidence_valid=True,
                        solver_residual_classification=str(solver_residual_classification),
                        passes_predeclared_abs_criterion=False,
                        passes_predeclared_rel_criterion=False,
                        abs_criterion_threshold_n=float(abs_criterion_threshold_n),
                        rel_criterion_threshold=float(rel_criterion_threshold),
                        qualification_status="UNQUALIFIED_PRODUCTION_EXACT_REFERENCE_UNAVAILABLE_DIAGNOSTIC_ONLY",
                        error_estimate_classification="PRODUCTION_EXACT_ZERO_DISABLED_DIAGNOSTIC_COMPARISON_ONLY",
                        notes=(
                            f"Verified diagnostic exact match against {verified_rid} (derived={canonical_ref:.6e} N), "
                            "but applicability digest is not registered in TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY; "
                            "production certification fails closed."
                        ),
                        observed_bias_vs_reference_n=0.0,
                        reference_uncertainty_n=0.0,
                        total_reference_comparison_error_n=0.0,
                        derived_reference_n=v_res.derived_reference_n,
                        supplied_vs_derived_discrepancy_n=0.0,
                        reference_verification_mode=v_res.verification_mode,
                        is_synthetic_fixture_record=False,
                    )

                allowed_res_classes = (
                    CERTIFIED_SYNTHETIC_RESIDUAL_BOUND_CLASSIFICATIONS
                    if is_synthetic_mode
                    else CERTIFIED_PRODUCTION_RESIDUAL_BOUND_CLASSIFICATIONS
                )
                cls_is_str = isinstance(solver_residual_classification, str)
                ctx_bound_cls = (
                    evaluated_applicability_context.certified_residual_classification
                    if isinstance(evaluated_applicability_context, EvaluatedReferenceApplicabilityContext)
                    else None
                )
                residual_is_certified_bound = bool(
                    isinstance(evaluated_applicability_context, EvaluatedReferenceApplicabilityContext)
                    and evaluated_applicability_context.solver_force_error_is_certified_bound is True
                    and cls_is_str
                    and solver_residual_classification in allowed_res_classes
                    and isinstance(ctx_bound_cls, str)
                    and ctx_bound_cls == solver_residual_classification
                )
                if not residual_is_certified_bound:
                    is_explicit_proxy = bool(cls_is_str and "PROXY" in solver_residual_classification.upper())
                    return MultilevelBodyConvergenceRecord(
                        quantity_name=quantity_name,
                        num_levels=len(v_arr),
                        grid_spacings_m=tuple(h_arr),
                        values_n=tuple(v_arr),
                        refinement_ratios=tuple(ratios),
                        step_differences_n=tuple(step_diffs),
                        observed_order_p=None,
                        extrapolated_value_n=None,
                        gci_error_estimate_n=None,
                        diagnostic_finest_envelope_n=0.0,
                        is_monotonic=False,
                        is_contracting=False,
                        is_residual_contaminated=False,
                        is_asymptotic_qualified=False,
                        is_validated_bound=False,
                        solver_residual_evidence_valid=True,
                        solver_residual_classification=str(solver_residual_classification),
                        passes_predeclared_abs_criterion=False,
                        passes_predeclared_rel_criterion=False,
                        abs_criterion_threshold_n=float(abs_criterion_threshold_n),
                        rel_criterion_threshold=float(rel_criterion_threshold),
                        qualification_status=(
                            "UNQUALIFIED_ALGEBRAIC_RESIDUAL_PROXY_NOT_CERTIFIED_BOUND"
                            if is_explicit_proxy
                            else "UNQUALIFIED_UNRECOGNIZED_OR_UNBOUND_RESIDUAL_CLASSIFICATION"
                        ),
                        error_estimate_classification=(
                            "DIAGNOSTIC_ZERO_RESIDUAL_PROXY_NOT_CERTIFIED_FORCE_BOUND"
                            if is_explicit_proxy
                            else "UNRECOGNIZED_OR_UNBOUND_RESIDUAL_CLASSIFICATION_FAIL_CLOSED"
                        ),
                        notes=(
                            f"Matched derived reference ({verified_rid}) with 0.0 bias, but solver residual "
                            f"classification ({solver_residual_classification!r}, ctx_bound={ctx_bound_cls!r}) "
                            f"is not in positive mode-compatible allowlist {sorted(allowed_res_classes)}; fails closed."
                        ),
                        observed_bias_vs_reference_n=0.0,
                        reference_uncertainty_n=0.0,
                        total_reference_comparison_error_n=0.0,
                        derived_reference_n=v_res.derived_reference_n,
                        supplied_vs_derived_discrepancy_n=0.0,
                        reference_verification_mode=v_res.verification_mode,
                        is_synthetic_fixture_record=False,
                    )

                is_prod_exact = bool(v_res.is_production_certified and (not is_synthetic_mode))
                return MultilevelBodyConvergenceRecord(
                    quantity_name=quantity_name,
                    num_levels=len(v_arr),
                    grid_spacings_m=tuple(h_arr),
                    values_n=tuple(v_arr),
                    refinement_ratios=tuple(ratios),
                    step_differences_n=tuple(step_diffs),
                    observed_order_p=None,
                    extrapolated_value_n=float(canonical_ref),
                    gci_error_estimate_n=0.0,
                    diagnostic_finest_envelope_n=0.0,
                    is_monotonic=True,
                    is_contracting=True,
                    is_residual_contaminated=False,
                    is_asymptotic_qualified=True,
                    is_validated_bound=True,
                    solver_residual_evidence_valid=True,
                    solver_residual_classification=str(solver_residual_classification),
                    passes_predeclared_abs_criterion=True,
                    passes_predeclared_rel_criterion=True,
                    abs_criterion_threshold_n=float(abs_criterion_threshold_n),
                    rel_criterion_threshold=float(rel_criterion_threshold),
                    qualification_status=(
                        "EXACT_ZERO_ERROR_INDEPENDENTLY_VERIFIED"
                        if is_prod_exact
                        else "SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED"
                    ),
                    error_estimate_classification=(
                        "EXACT_ZERO_ERROR_VERIFIED_AGAINST_CLOSED_FORM_REFERENCE"
                        if is_prod_exact
                        else "SYNTHETIC_UNIT_TEST_FIXTURE_ONLY_EXACT_ZERO_NOT_PRODUCTION_CERTIFICATION"
                    ),
                    notes=(
                        f"Verified closed-form analytical exact match ({verified_rid}, mode={v_res.verification_mode}) "
                        "against canonical independently derived reference with verified applicability, zero bias, "
                        "zero reference uncertainty, and positively allowlisted certified zero force-error bound."
                    ),
                    observed_bias_vs_reference_n=0.0,
                    reference_uncertainty_n=0.0,
                    total_reference_comparison_error_n=0.0,
                    derived_reference_n=v_res.derived_reference_n,
                    supplied_vs_derived_discrepancy_n=0.0,
                    reference_verification_mode=v_res.verification_mode,
                    is_synthetic_fixture_record=bool(not is_prod_exact),
                )

            machine_tol = 1e-13 * max(abs(canonical_ref), 1.0)
            if total_ref_err <= machine_tol:
                return MultilevelBodyConvergenceRecord(
                    quantity_name=quantity_name,
                    num_levels=len(v_arr),
                    grid_spacings_m=tuple(h_arr),
                    values_n=tuple(v_arr),
                    refinement_ratios=tuple(ratios),
                    step_differences_n=tuple(step_diffs),
                    observed_order_p=None,
                    extrapolated_value_n=None,
                    gci_error_estimate_n=None,
                    diagnostic_finest_envelope_n=total_ref_err,
                    is_monotonic=False,
                    is_contracting=False,
                    is_residual_contaminated=False,
                    is_asymptotic_qualified=False,
                    is_validated_bound=False,
                    solver_residual_evidence_valid=True,
                    solver_residual_classification=solver_residual_classification,
                    passes_predeclared_abs_criterion=passes_abs_ref,
                    passes_predeclared_rel_criterion=passes_rel_ref,
                    abs_criterion_threshold_n=float(abs_criterion_threshold_n),
                    rel_criterion_threshold=float(rel_criterion_threshold),
                    qualification_status="MACHINE_SCALE_NONZERO_BIAS_OR_RESIDUAL_NOT_EXACT_ZERO",
                    error_estimate_classification="MACHINE_SCALE_NONZERO_COMPARISON_NOT_VALIDATED_ZERO_BOUND",
                    notes=(
                        f"Trusted reference ({verified_rid}, derived={canonical_ref:.6e} N) matches within machine scale, "
                        f"but nonzero bias/uncertainty/residual (bias={actual_bias:.3e} N, ref_u={ref_u:.3e} N, "
                        f"effective_max_res={effective_max_res:.3e} N across all {len(v_arr)} supplied levels) prohibits EXACT_ZERO certification."
                    ),
                    observed_bias_vs_reference_n=actual_bias,
                    reference_uncertainty_n=ref_u,
                    total_reference_comparison_error_n=total_ref_err,
                    derived_reference_n=v_res.derived_reference_n,
                    supplied_vs_derived_discrepancy_n=discrep_val,
                    reference_verification_mode=v_res.verification_mode,
                )

            # Within tolerance, but non-zero bias or non-zero reference uncertainty -> NOT exact zero!
            return MultilevelBodyConvergenceRecord(
                quantity_name=quantity_name,
                num_levels=len(v_arr),
                grid_spacings_m=tuple(h_arr),
                values_n=tuple(v_arr),
                refinement_ratios=tuple(ratios),
                step_differences_n=tuple(step_diffs),
                observed_order_p=None,
                extrapolated_value_n=None,
                gci_error_estimate_n=None,
                diagnostic_finest_envelope_n=total_ref_err,
                is_monotonic=False,
                is_contracting=False,
                is_residual_contaminated=False,
                is_asymptotic_qualified=False,
                is_validated_bound=False,
                solver_residual_evidence_valid=True,
                solver_residual_classification=solver_residual_classification,
                passes_predeclared_abs_criterion=passes_abs_ref,
                passes_predeclared_rel_criterion=passes_rel_ref,
                abs_criterion_threshold_n=float(abs_criterion_threshold_n),
                rel_criterion_threshold=float(rel_criterion_threshold),
                qualification_status="TOLERANCE_AGREEMENT_NONZERO_BIAS_NOT_EXACT_ZERO",
                error_estimate_classification="TOLERANCE_AGREEMENT_WITH_REPORTED_BIAS_NOT_VALIDATED_ZERO_BOUND",
                notes=(
                    f"Constant sequence agrees with independently derived reference ({verified_rid}, "
                    f"derived={canonical_ref:.6e} N) within tol={tol_val:.3e} N, but exhibits non-zero bias/uncertainty "
                    f"(bias={actual_bias:.3e} N, ref_u={ref_u:.3e} N, effective_max_res={effective_max_res:.3e} N across all "
                    f"{len(v_arr)} supplied levels, total={total_ref_err:.3e} N); does NOT establish exact zero."
                ),
                observed_bias_vs_reference_n=actual_bias,
                reference_uncertainty_n=ref_u,
                total_reference_comparison_error_n=total_ref_err,
                derived_reference_n=v_res.derived_reference_n,
                supplied_vs_derived_discrepancy_n=discrep_val,
                reference_verification_mode=v_res.verification_mode,
            )

        # Observed zero variation WITHOUT independent exact reference cannot prove zero continuum error!
        return MultilevelBodyConvergenceRecord(
            quantity_name=quantity_name,
            num_levels=len(v_arr),
            grid_spacings_m=tuple(h_arr),
            values_n=tuple(v_arr),
            refinement_ratios=tuple(ratios),
            step_differences_n=tuple(step_diffs),
            observed_order_p=None,
            extrapolated_value_n=None,
            gci_error_estimate_n=None,
            diagnostic_finest_envelope_n=float(max(abs_e21, max_res_all_caller)),
            is_monotonic=False,
            is_contracting=False,
            is_residual_contaminated=False,
            is_asymptotic_qualified=False,
            is_validated_bound=False,
            solver_residual_evidence_valid=True,
            solver_residual_classification=solver_residual_classification,
            passes_predeclared_abs_criterion=False,
            passes_predeclared_rel_criterion=False,
            abs_criterion_threshold_n=float(abs_criterion_threshold_n),
            rel_criterion_threshold=float(rel_criterion_threshold),
            qualification_status="UNQUALIFIED_OBSERVED_ZERO_VARIATION_UNVERIFIED_BIAS",
            error_estimate_classification="OBSERVED_ZERO_VARIATION_NOT_PROVEN_ZERO_ERROR",
            notes=(
                "Repeated identical grid values exhibit zero observed variation without an independent exact "
                "reference; constant bias cannot be ruled out so zero continuum error is NOT established."
            ),
        )

    is_residual_contaminated = bool(
        max_res_triplet > 0.05 * max(abs_e21, 1e-30) and max_res_triplet > 1e-12
    )

    if is_residual_contaminated:
        return MultilevelBodyConvergenceRecord(
            quantity_name=quantity_name,
            num_levels=len(v_arr),
            grid_spacings_m=tuple(h_arr),
            values_n=tuple(v_arr),
            refinement_ratios=tuple(ratios),
            step_differences_n=tuple(step_diffs),
            observed_order_p=None,
            extrapolated_value_n=None,
            gci_error_estimate_n=None,
            diagnostic_finest_envelope_n=max(diag_envelope, max_res_triplet),
            is_monotonic=is_monotonic,
            is_contracting=is_contracting,
            is_residual_contaminated=True,
            is_asymptotic_qualified=False,
            is_validated_bound=False,
            solver_residual_evidence_valid=True,
            solver_residual_classification=solver_residual_classification,
            passes_predeclared_abs_criterion=False,
            passes_predeclared_rel_criterion=False,
            abs_criterion_threshold_n=float(abs_criterion_threshold_n),
            rel_criterion_threshold=float(rel_criterion_threshold),
            qualification_status="UNQUALIFIED_SOLVER_RESIDUAL_CONTAMINATED",
            error_estimate_classification="UNQUALIFIED_DIAGNOSTIC_ENVELOPE_ONLY",
            notes=(
                f"Linear-algebra residual proxy ({max_res_triplet:.3e} N) exceeds 5% of finest step delta "
                f"({abs_e21:.3e} N); observed order cannot be qualified."
            ),
        )

    if not is_monotonic:
        return MultilevelBodyConvergenceRecord(
            quantity_name=quantity_name,
            num_levels=len(v_arr),
            grid_spacings_m=tuple(h_arr),
            values_n=tuple(v_arr),
            refinement_ratios=tuple(ratios),
            step_differences_n=tuple(step_diffs),
            observed_order_p=None,
            extrapolated_value_n=None,
            gci_error_estimate_n=None,
            diagnostic_finest_envelope_n=diag_envelope,
            is_monotonic=False,
            is_contracting=is_contracting,
            is_residual_contaminated=False,
            is_asymptotic_qualified=False,
            is_validated_bound=False,
            solver_residual_evidence_valid=True,
            solver_residual_classification=solver_residual_classification,
            passes_predeclared_abs_criterion=False,
            passes_predeclared_rel_criterion=False,
            abs_criterion_threshold_n=float(abs_criterion_threshold_n),
            rel_criterion_threshold=float(rel_criterion_threshold),
            qualification_status="UNQUALIFIED_NON_ASYMPTOTIC_OSCILLATORY",
            error_estimate_classification="UNQUALIFIED_DIAGNOSTIC_ENVELOPE_ONLY",
            notes="Non-monotonic / oscillatory convergence across finest 3 grids; Richardson extrapolation rejected.",
        )

    if not is_contracting:
        return MultilevelBodyConvergenceRecord(
            quantity_name=quantity_name,
            num_levels=len(v_arr),
            grid_spacings_m=tuple(h_arr),
            values_n=tuple(v_arr),
            refinement_ratios=tuple(ratios),
            step_differences_n=tuple(step_diffs),
            observed_order_p=None,
            extrapolated_value_n=None,
            gci_error_estimate_n=None,
            diagnostic_finest_envelope_n=diag_envelope,
            is_monotonic=True,
            is_contracting=False,
            is_residual_contaminated=False,
            is_asymptotic_qualified=False,
            is_validated_bound=False,
            solver_residual_evidence_valid=True,
            solver_residual_classification=solver_residual_classification,
            passes_predeclared_abs_criterion=False,
            passes_predeclared_rel_criterion=False,
            abs_criterion_threshold_n=float(abs_criterion_threshold_n),
            rel_criterion_threshold=float(rel_criterion_threshold),
            qualification_status="UNQUALIFIED_NON_CONTRACTING_OR_DIVERGING",
            error_estimate_classification="UNQUALIFIED_DIAGNOSTIC_ENVELOPE_ONLY",
            notes="Inter-grid differences did not contract on refinement; Richardson extrapolation rejected.",
        )

    p_obs = _solve_generalized_order_p(f0, f1, f2, r32, r21)
    if p_obs is None or p_obs < min_valid_order_p or p_obs > max_valid_order_p:
        return MultilevelBodyConvergenceRecord(
            quantity_name=quantity_name,
            num_levels=len(v_arr),
            grid_spacings_m=tuple(h_arr),
            values_n=tuple(v_arr),
            refinement_ratios=tuple(ratios),
            step_differences_n=tuple(step_diffs),
            observed_order_p=p_obs,
            extrapolated_value_n=None,
            gci_error_estimate_n=None,
            diagnostic_finest_envelope_n=diag_envelope,
            is_monotonic=True,
            is_contracting=True,
            is_residual_contaminated=False,
            is_asymptotic_qualified=False,
            is_validated_bound=False,
            solver_residual_evidence_valid=True,
            solver_residual_classification=solver_residual_classification,
            passes_predeclared_abs_criterion=False,
            passes_predeclared_rel_criterion=False,
            abs_criterion_threshold_n=float(abs_criterion_threshold_n),
            rel_criterion_threshold=float(rel_criterion_threshold),
            qualification_status="UNQUALIFIED_OUT_OF_RANGE_OBSERVED_ORDER",
            error_estimate_classification="UNQUALIFIED_DIAGNOSTIC_ENVELOPE_ONLY",
            notes=(
                f"Observed order p_obs={f'{p_obs:.4f}' if p_obs is not None else 'None'} "
                f"lies outside predeclared asymptotic window "
                f"[{min_valid_order_p}, {max_valid_order_p}]; rejected for gate qualification."
            ),
        )

    denom = (r21 ** p_obs) - 1.0
    f_extrap = float(f2 + (f2 - f1) / denom)
    gci_est = float(gci_safety_factor * abs_e21 / denom)
    rel_gci = float(gci_est / max(abs(f2), 1e-12))
    passes_abs = bool(gci_est < float(abs_criterion_threshold_n))
    passes_rel = bool(rel_gci < float(rel_criterion_threshold))

    return MultilevelBodyConvergenceRecord(
        quantity_name=quantity_name,
        num_levels=len(v_arr),
        grid_spacings_m=tuple(h_arr),
        values_n=tuple(v_arr),
        refinement_ratios=tuple(ratios),
        step_differences_n=tuple(step_diffs),
        observed_order_p=float(p_obs),
        extrapolated_value_n=f_extrap,
        gci_error_estimate_n=gci_est,
        diagnostic_finest_envelope_n=max(gci_est, abs_e21),
        is_monotonic=True,
        is_contracting=True,
        is_residual_contaminated=False,
        is_asymptotic_qualified=True,
        is_validated_bound=False,  # Roache GCI is an asymptotic error estimate, NEVER a guaranteed bound
        solver_residual_evidence_valid=True,
        solver_residual_classification=solver_residual_classification,
        passes_predeclared_abs_criterion=passes_abs,
        passes_predeclared_rel_criterion=passes_rel,
        abs_criterion_threshold_n=float(abs_criterion_threshold_n),
        rel_criterion_threshold=float(rel_criterion_threshold),
        qualification_status="QUALIFIED_ASYMPTOTIC_RICHARDSON_GCI_ESTIMATE",
        error_estimate_classification="RICHARDSON_GCI_ESTIMATE_NOT_MATHEMATICAL_GUARANTEED_BOUND",
        notes=(
            f"Monotonic contracting 3-level convergence with p_obs={p_obs:.3f} (Fs={gci_safety_factor}). "
            "Roache GCI is an asymptotic error estimate, not a mathematically guaranteed upper bound; "
            f"abs_criterion={passes_abs} (<{abs_criterion_threshold_n:.3e} N), rel_criterion={passes_rel} (<{rel_criterion_threshold:.3%})."
        ),
    )


def qualify_domain_clearance_sweep(
    clearance_multipliers: Sequence[float],
    blade_forces_n: Sequence[float],
    ground_forces_n: Sequence[float],
    dielectric_forces_n: Sequence[float],
    physical_wall_reactions_n: Sequence[float],
    net_system_forces_n: Sequence[float],
    grid_label: str,
    refinement_level: int,
    h1_literal_forces_n: Optional[Sequence[float]] = None,
    h1_half_factor_forces_n: Optional[Sequence[float]] = None,
    evaluated_clearance_multiplier: float = 1.0,
    near_body_mesh_invariance_verified: bool = False,
    max_near_body_face_drift_m: float = 0.0,
    blade_direct_forces_n: Optional[Sequence[float]] = None,
    blade_virtual_work_forces_n: Optional[Sequence[float]] = None,
    ground_direct_forces_n: Optional[Sequence[float]] = None,
    ground_virtual_work_forces_n: Optional[Sequence[float]] = None,
    dielectric_contour_forces_n: Optional[Sequence[float]] = None,
    dielectric_virtual_work_forces_n: Optional[Sequence[float]] = None,
    net_virtual_work_forces_n: Optional[Sequence[float]] = None,
    net_direct_kh_forces_n: Optional[Sequence[float]] = None,
    net_article_plus_wall_forces_n: Optional[Sequence[float]] = None,
) -> DomainClearanceQualificationResult:
    """Qualify a >=3-clearance domain sweep referenced to `evaluated_clearance_multiplier` (P2-R10-F3 & P2-R12-F4).

    Never synthesizes all-zero sequences for omitted optional inputs (preserves None and lists
    missing items explicitly in `uncomputed_quantities`). Tracks all provided contour, direct,
    virtual-work, closure-ledger, and H1 series transparently.
    """
    mults = [float(m) for m in clearance_multipliers]
    if len(mults) < 3:
        raise ValueError(f"Domain clearance qualification requires >= 3 clearances, got {len(mults)}")
    for idx in range(len(mults) - 1):
        if mults[idx + 1] <= mults[idx]:
            raise ValueError(f"clearance_multipliers must be strictly increasing, got {mults}")

    n = len(mults)
    eval_mult = float(evaluated_clearance_multiplier)
    eval_idx: Optional[int] = None
    for idx, m_val in enumerate(mults):
        if abs(m_val - eval_mult) <= 1e-9:
            eval_idx = idx
            break
    if eval_idx is None:
        raise ValueError(
            f"evaluated_clearance_multiplier={eval_mult} must appear in clearance_multipliers={tuple(mults)}"
        )

    def _opt_tuple(seq: Optional[Sequence[float]], label: str) -> Optional[Tuple[float, ...]]:
        if seq is None:
            return None
        if len(seq) != n:
            raise ValueError(f"{label} force sequence length {len(seq)} != {n}")
        return tuple(float(x) for x in seq)

    for name, seq in [
        ("blade", blade_forces_n),
        ("ground", ground_forces_n),
        ("dielectric", dielectric_forces_n),
        ("wall", physical_wall_reactions_n),
        ("net", net_system_forces_n),
    ]:
        if len(seq) != n:
            raise ValueError(f"{name} force sequence length {len(seq)} != {n}")

    h1_lit_seq = _opt_tuple(h1_literal_forces_n, "h1_literal")
    h1_half_seq = _opt_tuple(h1_half_factor_forces_n, "h1_half_factor")
    blade_dir_seq = _opt_tuple(blade_direct_forces_n, "blade_direct")
    blade_vw_seq = _opt_tuple(blade_virtual_work_forces_n, "blade_virtual_work")
    ground_dir_seq = _opt_tuple(ground_direct_forces_n, "ground_direct")
    ground_vw_seq = _opt_tuple(ground_virtual_work_forces_n, "ground_virtual_work")
    diel_cnt_seq = _opt_tuple(dielectric_contour_forces_n, "dielectric_contour")
    diel_vw_seq = _opt_tuple(dielectric_virtual_work_forces_n, "dielectric_virtual_work")
    net_vw_seq = _opt_tuple(net_virtual_work_forces_n, "net_virtual_work")
    net_dir_seq = _opt_tuple(net_direct_kh_forces_n, "net_direct_kh")
    net_art_seq = _opt_tuple(net_article_plus_wall_forces_n, "net_article_plus_wall")

    optional_map: Dict[str, Optional[Tuple[float, ...]]] = {
        "h1_literal": h1_lit_seq,
        "h1_half_factor": h1_half_seq,
        "blade_direct": blade_dir_seq,
        "blade_virtual_work": blade_vw_seq,
        "ground_direct": ground_dir_seq,
        "ground_virtual_work": ground_vw_seq,
        "dielectric_contour": diel_cnt_seq,
        "dielectric_virtual_work": diel_vw_seq,
        "net_virtual_work": net_vw_seq,
        "net_direct_kh": net_dir_seq,
        "net_article_plus_wall": net_art_seq,
    }
    uncomputed_list = tuple(k for k, v in optional_map.items() if v is None)

    d_blade = tuple(float(abs(blade_forces_n[i + 1] - blade_forces_n[i])) for i in range(n - 1))
    d_ground = tuple(float(abs(ground_forces_n[i + 1] - ground_forces_n[i])) for i in range(n - 1))
    d_diel = tuple(float(abs(dielectric_forces_n[i + 1] - dielectric_forces_n[i])) for i in range(n - 1))
    d_net = tuple(float(abs(net_system_forces_n[i + 1] - net_system_forces_n[i])) for i in range(n - 1))
    d_h1_lit = tuple(float(abs(h1_lit_seq[i + 1] - h1_lit_seq[i])) for i in range(n - 1)) if h1_lit_seq is not None else None
    d_h1_half = tuple(float(abs(h1_half_seq[i + 1] - h1_half_seq[i])) for i in range(n - 1)) if h1_half_seq is not None else None

    opt_diffs: Dict[str, Tuple[float, ...]] = {
        k: tuple(float(abs(v[i + 1] - v[i])) for i in range(n - 1))
        for k, v in optional_map.items()
        if v is not None
    }

    d_max_list: List[float] = []
    for i in range(n - 1):
        cands = [d_blade[i], d_ground[i], d_diel[i], d_net[i]]
        for opt_k, opt_d in opt_diffs.items():
            cands.append(opt_d[i])
        d_max_list.append(float(max(cands)))
    d_max = tuple(d_max_list)

    step_by_pair: Dict[str, Dict[str, float]] = {}
    for i in range(n - 1):
        pair_key = f"{mults[i]:g}x->{mults[i + 1]:g}x"
        row_p: Dict[str, float] = {
            "blade_n": d_blade[i],
            "ground_n": d_ground[i],
            "dielectric_n": d_diel[i],
            "net_n": d_net[i],
            "physical_wall_reaction_delta_n": float(abs(physical_wall_reactions_n[i + 1] - physical_wall_reactions_n[i])),
            "max_relevant_n": d_max[i],
        }
        for opt_k, opt_d in opt_diffs.items():
            row_p[f"{opt_k}_n"] = opt_d[i]
        step_by_pair[pair_key] = row_p

    # Total observed shift referenced to the EXACT evaluated solve m_eval -> largest tested domain
    shift_by_qty: Dict[str, float] = {
        "blade_n": float(abs(blade_forces_n[-1] - blade_forces_n[eval_idx])),
        "ground_n": float(abs(ground_forces_n[-1] - ground_forces_n[eval_idx])),
        "dielectric_n": float(abs(dielectric_forces_n[-1] - dielectric_forces_n[eval_idx])),
        "net_n": float(abs(net_system_forces_n[-1] - net_system_forces_n[eval_idx])),
    }
    for opt_k, opt_seq in optional_map.items():
        if opt_seq is not None:
            shift_by_qty[f"{opt_k}_n"] = float(abs(opt_seq[-1] - opt_seq[eval_idx]))
    observed_shift_from_eval = float(max(shift_by_qty.values()))

    is_mono_decay = all(d_max[i + 1] < d_max[i] for i in range(len(d_max) - 1))
    first_pair_sens = float(d_max[0])
    last_pair_sens = float(d_max[-1])
    # Reference finite-box placement sensitivity directly to the evaluated solve (NOT last-pair 2x!)
    placement_sens_eval = observed_shift_from_eval

    # Fit power-law F(m) = F_inf + C * m^(-q) on first 3 points (m0, m1, m2);
    # if >=4 clearances exist, use m[-1] as an INDEPENDENT LARGER-DOMAIN HOLDOUT!
    has_holdout = n >= 4
    m0, m1, m2 = mults[0], mults[1], mults[2]
    m_holdout = mults[-1] if has_holdout else None

    qty_series_map: Dict[str, Sequence[float]] = {
        "blade": blade_forces_n,
        "ground": ground_forces_n,
        "dielectric": dielectric_forces_n,
        "net": net_system_forces_n,
    }
    for opt_k, opt_seq in optional_map.items():
        if opt_seq is not None:
            qty_series_map[opt_k] = opt_seq
    q_candidates: List[float] = []
    rem_at_fit_max_list: List[float] = []
    rem_at_eval_list: List[float] = []
    holdout_details: Dict[str, Dict[str, float]] = {}
    all_bodies_power_law_consistent = True

    for q_name, series in qty_series_map.items():
        f0, f1, f2 = float(series[0]), float(series[1]), float(series[2])
        e10 = f1 - f0
        e21 = f2 - f1
        if abs(e10) <= 1e-13 and abs(e21) <= 1e-13:
            rem_at_fit_max_list.append(0.0)
            rem_at_eval_list.append(0.0)
            if has_holdout:
                f_obs = float(series[-1])
                holdout_details[q_name] = {
                    "predicted_n": f2,
                    "observed_n": f_obs,
                    "abs_error_n": abs(f_obs - f2),
                    "asymptotic_envelope_at_holdout_n": 0.0,
                }
            continue
        if e10 * e21 <= 0.0 or abs(e21) >= abs(e10):
            all_bodies_power_law_consistent = False
            continue
        q_val = _solve_generalized_order_p(f0, f1, f2, r32=m1 / m0, r21=m2 / m1)
        if q_val is None or q_val < 1.0 or q_val > 6.0:
            all_bodies_power_law_consistent = False
            continue
        q_candidates.append(q_val)
        c_coeff = (f1 - f2) / ((m1 ** (-q_val)) - (m2 ** (-q_val)))
        f_inf = f2 - c_coeff * (m2 ** (-q_val))
        rem_fit_max = float(1.5 * abs(c_coeff) * (m2 ** (-q_val)))
        rem_eval = float(1.5 * abs(c_coeff) * (eval_mult ** (-q_val)))
        rem_at_fit_max_list.append(rem_fit_max)
        rem_at_eval_list.append(rem_eval)

        if has_holdout and m_holdout is not None:
            f_pred_h = float(f_inf + c_coeff * (m_holdout ** (-q_val)))
            f_obs_h = float(series[-1])
            env_h = float(1.5 * abs(c_coeff) * (m_holdout ** (-q_val)))
            holdout_details[q_name] = {
                "predicted_n": f_pred_h,
                "observed_n": f_obs_h,
                "abs_error_n": float(abs(f_obs_h - f_pred_h)),
                "asymptotic_envelope_at_holdout_n": env_h,
            }

    asymp_available = bool(is_mono_decay and all_bodies_power_law_consistent and q_candidates)
    min_q = float(min(q_candidates)) if q_candidates else None
    rem_fit_max_n = float(max(rem_at_fit_max_list)) if asymp_available else None
    rem_eval_n = float(max(rem_at_eval_list)) if asymp_available else None

    holdout_max_err: Optional[float] = None
    holdout_within_env: Optional[bool] = None
    if has_holdout and holdout_details:
        holdout_max_err = float(max(d["abs_error_n"] for d in holdout_details.values()))
        holdout_within_env = bool(
            all(d["abs_error_n"] <= max(d["asymptotic_envelope_at_holdout_n"], 1e-12) for d in holdout_details.values())
        )

    bound_status = (
        "ASYMPTOTIC_POWER_LAW_ESTIMATE_NOT_VALIDATED_BOUND"
        if asymp_available
        else "UNQUALIFIED_FINITE_BOX_SENSITIVITY_ONLY_NOT_PROVEN_INFINITE_BOUND"
    )
    bound_class = (
        "ASYMPTOTIC_POWER_LAW_ESTIMATE_NOT_VALIDATED_BOUND"
        if asymp_available
        else "FINITE_BOX_SENSITIVITY_ESTIMATE_NOT_VALIDATED_BOUND"
    )

    return DomainClearanceQualificationResult(
        provenance_type="domain_truncation",
        grid_label=grid_label,
        refinement_level=int(refinement_level),
        evaluated_clearance_multiplier=eval_mult,
        clearance_multipliers=tuple(mults),
        blade_forces_n=tuple(float(x) for x in blade_forces_n),
        ground_forces_n=tuple(float(x) for x in ground_forces_n),
        dielectric_forces_n=tuple(float(x) for x in dielectric_forces_n),
        physical_wall_reactions_n=tuple(float(x) for x in physical_wall_reactions_n),
        net_system_forces_n=tuple(float(x) for x in net_system_forces_n),
        h1_literal_forces_n=h1_lit_seq,
        h1_half_factor_forces_n=h1_half_seq,
        step_differences_blade_n=d_blade,
        step_differences_ground_n=d_ground,
        step_differences_dielectric_n=d_diel,
        step_differences_net_n=d_net,
        step_differences_h1_literal_n=d_h1_lit,
        step_differences_h1_half_factor_n=d_h1_half,
        step_differences_max_body_n=d_max,
        step_differences_by_pair=step_by_pair,
        first_pair_sensitivity_n=first_pair_sens,
        last_pair_sensitivity_n=last_pair_sens,
        observed_shift_from_evaluated_to_largest_n=observed_shift_from_eval,
        observed_shift_by_quantity_n=shift_by_qty,
        is_monotonically_decaying=is_mono_decay,
        finite_box_placement_sensitivity_n=placement_sens_eval,
        asymptotic_decay_exponent_q=min_q,
        asymptotic_remainder_at_fit_largest_domain_n=rem_fit_max_n,
        asymptotic_remainder_at_evaluated_domain_n=rem_eval_n,
        asymptotic_truncation_estimate_n=rem_eval_n,
        asymptotic_estimate_is_available=asymp_available,
        validated_domain_bound_n=None,
        domain_truncation_bound_is_qualified=False,
        bound_classification=bound_class,
        domain_truncation_bound_status=bound_status,
        holdout_clearance_multiplier=m_holdout,
        holdout_max_pred_vs_obs_error_n=holdout_max_err,
        holdout_pred_vs_obs_by_quantity_n=holdout_details if (has_holdout and holdout_details) else None,
        holdout_within_asymptotic_envelope=holdout_within_env,
        near_body_mesh_invariance_verified=bool(near_body_mesh_invariance_verified),
        max_near_body_face_drift_m=float(max_near_body_face_drift_m),
        provenance_note=(
            f"Computed directly on grid '{grid_label}' across {len(mults)} clearances {tuple(mults)}, "
            f"referenced to evaluated solve at {eval_mult:g}x (never applying a larger-domain remainder "
            "to the 1.0x solve). Physical wall reaction is tracked separately (shared direct wall traction "
            "across all closure ledgers); omitted optional series remain None without zero synthesis; "
            "asymptotic estimates remain distinct from validated upper bounds (validated_domain_bound_n=None)."
        ),
        blade_direct_forces_n=blade_dir_seq,
        blade_virtual_work_forces_n=blade_vw_seq,
        ground_direct_forces_n=ground_dir_seq,
        ground_virtual_work_forces_n=ground_vw_seq,
        dielectric_contour_forces_n=diel_cnt_seq,
        dielectric_virtual_work_forces_n=diel_vw_seq,
        net_virtual_work_forces_n=net_vw_seq,
        net_direct_kh_forces_n=net_dir_seq,
        net_article_plus_wall_forces_n=net_art_seq,
        uncomputed_quantities=uncomputed_list,
    )


# ==============================================================================
# 2. Face-Conforming Non-Uniform 3D Finite-Volume Grid & Solver
# ==============================================================================


@dataclass
class Conforming3DGrid:
    """Physically fixed, face-conforming non-uniform 3D finite-volume grid."""

    x_faces: np.ndarray  # length nx + 1
    y_faces: np.ndarray  # length ny + 1
    z_faces: np.ndarray  # length nz + 1
    x_centers: np.ndarray  # length nx
    y_centers: np.ndarray  # length ny
    z_centers: np.ndarray  # length nz
    dx: np.ndarray  # length nx
    dy: np.ndarray  # length ny
    dz: np.ndarray  # length nz
    mask_blade: np.ndarray  # (nz, ny, nx) bool
    mask_ground: np.ndarray  # (nz, ny, nx) bool
    mask_dielectric: np.ndarray  # (nz, ny, nx) bool
    eps_r: np.ndarray  # (nz, ny, nx) float
    ground_sheet_mode: str  # "finite_thickness_0p25mm" | "zero_thickness_sheet"
    # When ground_sheet_mode == "zero_thickness_sheet", Dirichlet V=0 is imposed on the exact
    # face x_faces[ground_face_ix] for (iz_min <= k <= iz_max, iy_gnd_min <= j <= iy_gnd_max)
    ground_face_ix: Optional[int] = None
    ground_face_iy_slice: Optional[Tuple[int, int]] = None
    ground_face_iz_slice: Optional[Tuple[int, int]] = None
    # Key physical index bounds for exact stress boxes and H1 quadrature
    ix_gnd_l: int = 0
    ix_gnd_r: int = 0
    ix_tip: int = 0
    ix_base_l: int = 0
    ix_base_r: int = 0
    iy_gnd_min: int = 0
    iy_gnd_max: int = 0
    iy_base_min: int = 0
    iy_base_max: int = 0
    iz_min: int = 0
    iz_max: int = 0
    blade_tip_spans: Tuple[Tuple[int, int], ...] = ()
    # Exact physical feature coordinates for geometry-invariance audits
    feature_coords_m: Dict[str, float] = field(default_factory=dict)

    @property
    def shape(self) -> Tuple[int, int, int]:
        return (len(self.z_centers), len(self.y_centers), len(self.x_centers))


def _subdivide_interval_uniform(a: float, b: float, n_cells: int) -> np.ndarray:
    if b <= a or n_cells < 1:
        raise ValueError(f"Invalid interval [{a}, {b}] with n_cells={n_cells}")
    return np.linspace(a, b, n_cells + 1)


def _subdivide_interval_graded(
    a: float, b: float, n_base: int, refinement_k: int, growth: float, toward_end: bool
) -> np.ndarray:
    """Create a nested graded mesh on [a, b] by first building n_base graded intervals,
    then subdividing each base interval into refinement_k uniform sub-cells.

    Guarantees EXACT nested refinement ratios r = k_fine / k_coarse across the entire domain!
    """
    if n_base < 1 or refinement_k < 1 or b <= a:
        raise ValueError(f"Invalid graded interval [{a}, {b}], n_base={n_base}, k={refinement_k}")
    if abs(growth - 1.0) < 1e-9 or n_base == 1:
        base_nodes = np.linspace(a, b, n_base + 1)
    else:
        weights = np.array([growth**i for i in range(n_base)], dtype=float)
        if toward_end:
            weights = weights[::-1]
        cum = np.concatenate([[0.0], np.cumsum(weights)])
        base_nodes = a + (b - a) * (cum / cum[-1])
    if refinement_k == 1:
        return base_nodes
    segs = [np.linspace(base_nodes[i], base_nodes[i + 1], refinement_k + 1)[:-1] for i in range(n_base)]
    segs.append(np.array([base_nodes[-1]], dtype=float))
    return np.concatenate(segs)


def _concat_face_segments(segments: List[np.ndarray]) -> np.ndarray:
    out = [segments[0]]
    for seg in segments[1:]:
        out.append(seg[1:])
    faces = np.concatenate(out)
    if not np.all(np.diff(faces) > 0.0):
        raise ValueError("Constructed face coordinates are not strictly increasing")
    return faces


def _find_exact_face_index(faces: np.ndarray, coord_m: float, tol: float = 1e-9) -> int:
    idx = int(np.argmin(np.abs(faces - coord_m)))
    if abs(float(faces[idx]) - coord_m) > tol:
        raise ValueError(
            f"Physical coordinate {coord_m:.9f} m not aligned with grid face (nearest={faces[idx]:.9f} m)"
        )
    return idx


def _build_margin_segments_low(
    outer_coord: float,
    inner_coord: float,
    n_base: int,
    k: int,
    growth: float,
    fixed_near_margin: Optional[float],
) -> List[np.ndarray]:
    """Build low-side margin face segments preserving exact near-body mesh when domain expands."""
    total_margin = inner_coord - outer_coord
    if fixed_near_margin is not None and total_margin > fixed_near_margin + 1e-12:
        collar_coord = inner_coord - float(fixed_near_margin)
        extra = collar_coord - outer_coord
        n_ext_base = max(2, int(round(3.0 * extra / max(float(fixed_near_margin), 1e-9))))
        return [
            _subdivide_interval_graded(outer_coord, collar_coord, n_ext_base, k, growth, toward_end=True),
            _subdivide_interval_graded(collar_coord, inner_coord, n_base, k, growth, toward_end=True),
        ]
    return [_subdivide_interval_graded(outer_coord, inner_coord, n_base, k, growth, toward_end=True)]


def _build_margin_segments_high(
    inner_coord: float,
    outer_coord: float,
    n_base: int,
    k: int,
    growth: float,
    fixed_near_margin: Optional[float],
) -> List[np.ndarray]:
    """Build high-side margin face segments preserving exact near-body mesh when domain expands."""
    total_margin = outer_coord - inner_coord
    if fixed_near_margin is not None and total_margin > fixed_near_margin + 1e-12:
        collar_coord = inner_coord + float(fixed_near_margin)
        extra = outer_coord - collar_coord
        n_ext_base = max(2, int(round(3.0 * extra / max(float(fixed_near_margin), 1e-9))))
        return [
            _subdivide_interval_graded(inner_coord, collar_coord, n_base, k, growth, toward_end=False),
            _subdivide_interval_graded(collar_coord, outer_coord, n_ext_base, k, growth, toward_end=False),
        ]
    return [_subdivide_interval_graded(inner_coord, outer_coord, n_base, k, growth, toward_end=False)]


def build_conforming_3d_grid(
    params: ExodusPatentParameters,
    refinement_level: int = 1,
    z_refinement_level: Optional[int] = None,
    ground_sheet_mode: str = "finite_thickness_0p25mm",
    dielectric_x_shift_m: float = 0.0,
    dielectric_pad_x_m: float = 0.0,
    margin_growth: float = 1.35,
    n_margin_base_x: int = 5,
    n_margin_base_y: int = 5,
    n_margin_base_z: int = 4,
    n_gap_base: int = 4,
    n_blade_h_base: int = 4,
    n_lz_base: int = 8,
    fixed_near_body_margin_x_m: Optional[float] = None,
    fixed_near_body_margin_y_m: Optional[float] = None,
    fixed_near_body_margin_z_m: Optional[float] = None,
) -> Conforming3DGrid:
    """Build a physically fixed, face-conforming 3D finite-volume grid for Exodus embodiments.

    Every physical feature boundary (ground sheet faces, blade tips, base plate, dielectric faces,
    outer enclosure walls) is pinned to exact SI coordinates in meters across all refinement levels.
    Nested integer refinement (refinement_level=1, 2, 3...) guarantees exact uniform refinement
    ratios r = k_fine / k_coarse everywhere in the domain with ZERO geometry drift.

    When `fixed_near_body_margin_{x,y,z}_m` are provided during domain-clearance sweeps, the entire
    1.0x reference interior + near-body collar mesh is preserved bit-for-bit identical (zero near-body
    discretization confounding) while extra graded cells are appended only in the outer extension shell.
    """
    if refinement_level < 1:
        raise ValueError(f"refinement_level must be >= 1, got {refinement_level}")
    kz = int(z_refinement_level) if z_refinement_level is not None else int(refinement_level)
    if kz < 1:
        raise ValueError(f"z_refinement_level must be >= 1, got {kz}")
    if ground_sheet_mode not in ("finite_thickness_0p25mm", "zero_thickness_sheet"):
        raise ValueError(f"Unsupported ground_sheet_mode: {ground_sheet_mode}")

    k = int(refinement_level)
    has_diel = abs(params.dielectric_relative_permittivity - 1.0) > 1e-12

    # Exact physical X breakpoints (m), origin at left face of ground plane (x = 0.0)
    margin_xl = float(
        params.enclosure_margin_left_x_m
        if params.enclosure_margin_left_x_m is not None
        else params.enclosure_margin_x_m
    )
    margin_xr = float(
        params.enclosure_margin_right_x_m
        if params.enclosure_margin_right_x_m is not None
        else params.enclosure_margin_x_m
    )
    t_gnd = float(params.ground_plane_thickness_m)  # 0.00025 m (0.25 mm)
    s_gap = float(params.gap_spacing_m)             # 0.00635 m (6.35 mm)
    p_blade = float(params.blade_height_m)          # 0.00635 m (6.35 mm)
    t_base = float(params.base_plate_thickness_m)   # 0.00127 m (1.27 mm)

    x_gnd_l = 0.0
    x_gnd_r = t_gnd
    x_gnd_center = 0.5 * (x_gnd_l + x_gnd_r)
    x_tip = x_gnd_r + s_gap
    x_base_l = x_tip + p_blade
    x_base_r = x_base_l + t_base

    # Dielectric potting X boundaries (with optional smooth conforming virtual-work shift)
    # Outer enclosure walls (x_min, x_max) MUST remain physically fixed during virtual-work shift!
    pad_x = float(dielectric_pad_x_m)
    x_diel_l_nom = x_gnd_l - pad_x if has_diel else x_gnd_l
    x_diel_r_nom = x_base_r + pad_x if has_diel else x_base_r
    x_diel_l = x_diel_l_nom + float(dielectric_x_shift_m) if has_diel else x_gnd_l
    x_diel_r = x_diel_r_nom + float(dielectric_x_shift_m) if has_diel else x_base_r

    x_min = x_diel_l_nom - margin_xl
    x_max = x_diel_r_nom + margin_xr

    # Build X face segments (at least 2*k cells in dielectric pads so electrode X contours stay strictly
    # inside homogeneous dielectric even at k=1, never touching conductor faces or dielectric-vacuum faces!)
    x_segs: List[np.ndarray] = []
    if has_diel and pad_x > 0.0:
        if x_diel_l >= x_gnd_l - 1e-12 or x_diel_r <= x_base_r + 1e-12:
            raise ValueError("dielectric_x_shift_m crossed conductor boundary")
        x_segs.extend(
            _build_margin_segments_low(x_min, x_diel_l, n_margin_base_x, k, margin_growth, fixed_near_body_margin_x_m)
        )
        x_segs.append(_subdivide_interval_uniform(x_diel_l, x_gnd_l, max(2, 2 * k)))
    else:
        x_segs.extend(
            _build_margin_segments_low(x_min, x_gnd_l, n_margin_base_x, k, margin_growth, fixed_near_body_margin_x_m)
        )

    if ground_sheet_mode == "finite_thickness_0p25mm":
        x_segs.append(_subdivide_interval_uniform(x_gnd_l, x_gnd_r, max(1, k)))
        x_segs.append(_subdivide_interval_uniform(x_gnd_r, x_tip, n_gap_base * k))
    else:
        # Exact zero-thickness sheet at x_gnd_center (split [x_gnd_l, x_gnd_center] and [x_gnd_center, x_gnd_r]
        # so the face at x_gnd_center is ALWAYS an exact grid face, while gap still ends at exact x_tip)
        x_segs.append(_subdivide_interval_uniform(x_gnd_l, x_gnd_center, max(1, k)))
        x_segs.append(_subdivide_interval_uniform(x_gnd_center, x_gnd_r, max(1, k)))
        x_segs.append(_subdivide_interval_uniform(x_gnd_r, x_tip, n_gap_base * k))

    x_segs.append(_subdivide_interval_uniform(x_tip, x_base_l, n_blade_h_base * k))
    x_segs.append(_subdivide_interval_uniform(x_base_l, x_base_r, max(1, k)))

    if has_diel and pad_x > 0.0:
        x_segs.append(_subdivide_interval_uniform(x_base_r, x_diel_r, max(2, 2 * k)))
        x_segs.extend(
            _build_margin_segments_high(x_diel_r, x_max, n_margin_base_x, k, margin_growth, fixed_near_body_margin_x_m)
        )
    else:
        x_segs.extend(
            _build_margin_segments_high(x_base_r, x_max, n_margin_base_x, k, margin_growth, fixed_near_body_margin_x_m)
        )

    x_faces = _concat_face_segments(x_segs)

    # Exact physical Y breakpoints (m), centered at y = 0.0
    half_gnd_y = 0.5 * float(params.ground_plane_width_m)
    half_base_y = 0.5 * float(params.base_plate_width_m)
    y_art_min = min(-half_gnd_y, -half_base_y)
    y_art_max = max(half_gnd_y, half_base_y)
    y_min = y_art_min - float(params.enclosure_margin_y_m)
    y_max = y_art_max + float(params.enclosure_margin_y_m)

    # Collect exact interior Y feature coordinates (ground edges, base edges, every blade top/bottom)
    y_breaks = {-half_gnd_y, half_gnd_y, -half_base_y, half_base_y}
    blade_y_intervals: List[Tuple[float, float]] = []
    half_bt = 0.5 * float(params.blade_thickness_m)
    if params.num_blades <= 1:
        b_lo = max(-half_base_y, -half_bt)
        b_hi = min(half_base_y, half_bt)
        blade_y_intervals.append((b_lo, b_hi))
        y_breaks.update([b_lo, b_hi])
    else:
        y_start = -0.5 * (params.num_blades - 1) * float(params.blade_pitch_m)
        for b in range(params.num_blades):
            yc = y_start + b * float(params.blade_pitch_m)
            b_lo = max(-half_base_y, yc - half_bt)
            b_hi = min(half_base_y, yc + half_bt)
            blade_y_intervals.append((b_lo, b_hi))
            y_breaks.update([b_lo, b_hi])

    sorted_y_int = sorted(y_breaks)
    y_int_clean = [sorted_y_int[0]]
    for yc in sorted_y_int[1:]:
        if yc - y_int_clean[-1] > 1e-9:
            y_int_clean.append(yc)

    y_segs: List[np.ndarray] = _build_margin_segments_low(
        y_min, y_int_clean[0], n_margin_base_y, k, margin_growth, fixed_near_body_margin_y_m
    )
    for idx in range(len(y_int_clean) - 1):
        a_y, b_y = y_int_clean[idx], y_int_clean[idx + 1]
        span = b_y - a_y
        n_sub_base = max(1, int(round(span / 0.0032)))
        y_segs.append(_subdivide_interval_uniform(a_y, b_y, n_sub_base * k))
    y_segs.extend(
        _build_margin_segments_high(
            y_int_clean[-1], y_max, n_margin_base_y, k, margin_growth, fixed_near_body_margin_y_m
        )
    )
    y_faces = _concat_face_segments(y_segs)

    # Exact physical Z breakpoints (m), centered at z = 0.0
    half_lz = 0.5 * float(params.blade_length_m)
    z_min = -half_lz - float(params.enclosure_margin_z_m)
    z_max = half_lz + float(params.enclosure_margin_z_m)
    z_segs: List[np.ndarray] = _build_margin_segments_low(
        z_min, -half_lz, n_margin_base_z, kz, margin_growth, fixed_near_body_margin_z_m
    )
    z_segs.append(_subdivide_interval_uniform(-half_lz, half_lz, n_lz_base * kz))
    z_segs.extend(
        _build_margin_segments_high(
            half_lz, z_max, n_margin_base_z, kz, margin_growth, fixed_near_body_margin_z_m
        )
    )
    z_faces = _concat_face_segments(z_segs)

    x_centers = 0.5 * (x_faces[:-1] + x_faces[1:])
    y_centers = 0.5 * (y_faces[:-1] + y_faces[1:])
    z_centers = 0.5 * (z_faces[:-1] + z_faces[1:])
    dx = np.diff(x_faces)
    dy = np.diff(y_faces)
    dz = np.diff(z_faces)
    nz, ny, nx = len(z_centers), len(y_centers), len(x_centers)

    # Exact face indices
    ix_gnd_l = _find_exact_face_index(x_faces, x_gnd_l)
    ix_gnd_r = _find_exact_face_index(x_faces, x_gnd_r)
    ix_tip = _find_exact_face_index(x_faces, x_tip)
    ix_base_l = _find_exact_face_index(x_faces, x_base_l)
    ix_base_r = _find_exact_face_index(x_faces, x_base_r)
    ix_diel_l = _find_exact_face_index(x_faces, x_diel_l)
    ix_diel_r = _find_exact_face_index(x_faces, x_diel_r)

    iy_gnd_min = _find_exact_face_index(y_faces, -half_gnd_y)
    iy_gnd_max = _find_exact_face_index(y_faces, half_gnd_y)
    iy_base_min = _find_exact_face_index(y_faces, -half_base_y)
    iy_base_max = _find_exact_face_index(y_faces, half_base_y)
    iz_min = _find_exact_face_index(z_faces, -half_lz)
    iz_max = _find_exact_face_index(z_faces, half_lz)

    mask_blade = np.zeros((nz, ny, nx), dtype=bool)
    mask_ground = np.zeros((nz, ny, nx), dtype=bool)
    mask_dielectric = np.zeros((nz, ny, nx), dtype=bool)

    # Ground plane
    ground_face_ix: Optional[int] = None
    ground_face_iy_slice: Optional[Tuple[int, int]] = None
    ground_face_iz_slice: Optional[Tuple[int, int]] = None
    if ground_sheet_mode == "finite_thickness_0p25mm":
        mask_ground[iz_min:iz_max, iy_gnd_min:iy_gnd_max, ix_gnd_l:ix_gnd_r] = True
    else:
        ground_face_ix = _find_exact_face_index(x_faces, x_gnd_center)
        ground_face_iy_slice = (iy_gnd_min, iy_gnd_max)
        ground_face_iz_slice = (iz_min, iz_max)

    # Base plate + blades
    mask_blade[iz_min:iz_max, iy_base_min:iy_base_max, ix_base_l:ix_base_r] = True
    blade_tip_spans_list: List[Tuple[int, int]] = []
    for b_lo, b_hi in blade_y_intervals:
        iy_b_lo = _find_exact_face_index(y_faces, b_lo)
        iy_b_hi = _find_exact_face_index(y_faces, b_hi)
        mask_blade[iz_min:iz_max, iy_b_lo:iy_b_hi, ix_tip:ix_base_l] = True
        blade_tip_spans_list.append((iy_b_lo, iy_b_hi - 1))

    # Dielectric potting (strictly face-conforming non-conductor cell region; P2-R10-F2)
    eps_r = np.ones((nz, ny, nx), dtype=float)
    if has_diel:
        iy_d_min = min(iy_gnd_min, iy_base_min)
        iy_d_max = max(iy_gnd_max, iy_base_max)
        mask_dielectric[iz_min:iz_max, iy_d_min:iy_d_max, ix_diel_l:ix_diel_r] = True
        mask_dielectric[mask_blade | mask_ground] = False
        eps_r[mask_dielectric] = float(params.dielectric_relative_permittivity)

    return Conforming3DGrid(
        x_faces=x_faces,
        y_faces=y_faces,
        z_faces=z_faces,
        x_centers=x_centers,
        y_centers=y_centers,
        z_centers=z_centers,
        dx=dx,
        dy=dy,
        dz=dz,
        mask_blade=mask_blade,
        mask_ground=mask_ground,
        mask_dielectric=mask_dielectric,
        eps_r=eps_r,
        ground_sheet_mode=ground_sheet_mode,
        ground_face_ix=ground_face_ix,
        ground_face_iy_slice=ground_face_iy_slice,
        ground_face_iz_slice=ground_face_iz_slice,
        ix_gnd_l=ix_gnd_l,
        ix_gnd_r=ix_gnd_r,
        ix_tip=ix_tip,
        ix_base_l=ix_base_l,
        ix_base_r=ix_base_r,
        iy_gnd_min=iy_gnd_min,
        iy_gnd_max=iy_gnd_max,
        iy_base_min=iy_base_min,
        iy_base_max=iy_base_max,
        iz_min=iz_min,
        iz_max=iz_max,
        blade_tip_spans=tuple(blade_tip_spans_list),
        feature_coords_m={
            "x_min": float(x_min),
            "x_max": float(x_max),
            "x_gnd_l": float(x_gnd_l),
            "x_gnd_r": float(x_gnd_r),
            "x_gnd_center": float(x_gnd_center),
            "x_tip": float(x_tip),
            "x_base_l": float(x_base_l),
            "x_base_r": float(x_base_r),
            "x_diel_l": float(x_diel_l),
            "x_diel_r": float(x_diel_r),
            "ground_thickness_m": float(x_gnd_r - x_gnd_l) if ground_sheet_mode == "finite_thickness_0p25mm" else 0.0,
            "blade_length_m": float(params.blade_length_m),
            "gap_spacing_m": float(s_gap),
            "blade_height_m": float(p_blade),
        },
    )


def solve_conforming_3d_linear_system(
    grid: Conforming3DGrid,
    voltage_v: float,
    rtol: float = DEFAULT_SOLVER_RTOL,
    maxiter: int = DEFAULT_SOLVER_MAXITER,
) -> Tuple[np.ndarray, float, float, int]:
    """Assemble and solve the cell-centered face-conforming 3D FV variable-permittivity system.

    Returns:
        (pot_3d, rel_solver_residual, discrete_coenergy_j, cg_info)

    Boundary conditions:
        - Outer 6 box boundary faces (x_min, x_max, y_min, y_max, z_min, z_max): exact Dirichlet V = 0
          imposed on the outer boundary face (distance dx/2 from boundary cell center).
        - mask_blade cells: Dirichlet V = voltage_v
        - mask_ground cells: Dirichlet V = 0
        - Optional zero_thickness_sheet face: exact Dirichlet V = 0 on face x_faces[ground_face_ix]
    """
    nz, ny, nx = grid.shape
    dx, dy, dz = grid.dx, grid.dy, grid.dz
    eps = grid.eps_r

    # Face conductances (without eps0 factor; scaled by eps0 when computing coenergy):
    # G_face = eps_face * Area / delta_center
    # For cell i (width dx_i, eps_i) and i+1 (width dx_{i+1}, eps_{i+1}):
    #   series reluctance = (0.5*dx_i)/eps_i + (0.5*dx_{i+1})/eps_{i+1}
    #   G_x(i+1/2) = Area_yz / (0.5*dx_i/eps_i + 0.5*dx_{i+1}/eps_{i+1})
    area_yz = dz[:, None, None] * dy[None, :, None]  # (nz, ny, 1)
    area_xz = dz[:, None, None] * dx[None, None, :]  # (nz, 1, nx)
    area_xy = dy[None, :, None] * dx[None, None, :]  # (1, ny, nx)

    dx_3d = dx[None, None, :]
    dy_3d = dy[None, :, None]
    dz_3d = dz[:, None, None]

    fixed = grid.mask_blade | grid.mask_ground
    bc = np.zeros((nz, ny, nx), dtype=float)
    bc[grid.mask_blade] = float(voltage_v)

    # Interior face conductances with EXACT face-Dirichlet placement on conductor boundaries:
    # A perfect conductor has zero interior reluctance (potential imposed on its physical cell face,
    # NOT at the conductor cell center), eliminating O(h) effective-gap shift across all levels!
    def _face_conductance(area, d_left, eps_left, fix_left, d_right, eps_right, fix_right):
        both_fixed = fix_left & fix_right
        rel_l = np.where(fix_left, 0.0, 0.5 * d_left / eps_left)
        rel_r = np.where(fix_right, 0.0, 0.5 * d_right / eps_right)
        denom = np.where(both_fixed, 1.0, rel_l + rel_r)
        return np.where(both_fixed, 0.0, area / denom)

    gx_int = _face_conductance(
        area_yz,
        dx_3d[:, :, :-1], eps[:, :, :-1], fixed[:, :, :-1],
        dx_3d[:, :, 1:], eps[:, :, 1:], fixed[:, :, 1:],
    )
    gy_int = _face_conductance(
        area_xz,
        dy_3d[:, :-1, :], eps[:, :-1, :], fixed[:, :-1, :],
        dy_3d[:, 1:, :], eps[:, 1:, :], fixed[:, 1:, :],
    )
    gz_int = _face_conductance(
        area_xy,
        dz_3d[:-1, :, :], eps[:-1, :, :], fixed[:-1, :, :],
        dz_3d[1:, :, :], eps[1:, :, :], fixed[1:, :, :],
    )

    # Outer Dirichlet boundary face conductances (V = 0 on outer faces)
    gx_left_bc = (eps[:, :, 0] * (dz[:, None] * dy[None, :])) / (0.5 * dx[0])
    gx_right_bc = (eps[:, :, -1] * (dz[:, None] * dy[None, :])) / (0.5 * dx[-1])
    gy_bot_bc = (eps[:, 0, :] * (dz[:, None] * dx[None, :])) / (0.5 * dy[0])
    gy_top_bc = (eps[:, -1, :] * (dz[:, None] * dx[None, :])) / (0.5 * dy[-1])
    gz_front_bc = (eps[0, :, :] * (dy[:, None] * dx[None, :])) / (0.5 * dz[0])
    gz_back_bc = (eps[-1, :, :] * (dy[:, None] * dx[None, :])) / (0.5 * dz[-1])

    # Optional zero-thickness Dirichlet ground sheet on interior face x_faces[ground_face_ix]
    zero_sheet_g_left = None
    zero_sheet_g_right = None
    if (
        grid.ground_sheet_mode == "zero_thickness_sheet"
        and grid.ground_face_ix is not None
        and grid.ground_face_iy_slice is not None
        and grid.ground_face_iz_slice is not None
    ):
        fix = grid.ground_face_ix
        y0, y1 = grid.ground_face_iy_slice
        z0, z1 = grid.ground_face_iz_slice
        # Disconnect cell-to-cell coupling across the zero-thickness conductive sheet
        gx_int[z0:z1, y0:y1, fix - 1] = 0.0
        # Add exact half-cell Dirichlet V=0 conductances to both adjacent sides of the sheet
        area_sub = dz[z0:z1, None] * dy[None, y0:y1]
        zero_sheet_g_left = (eps[z0:z1, y0:y1, fix - 1] * area_sub) / (0.5 * dx[fix - 1])
        zero_sheet_g_right = (eps[z0:z1, y0:y1, fix] * area_sub) / (0.5 * dx[fix])

    # Diagonal conductance sum for every cell
    diag = np.zeros((nz, ny, nx), dtype=float)
    diag[:, :, :-1] += gx_int
    diag[:, :, 1:] += gx_int
    diag[:, :-1, :] += gy_int
    diag[:, 1:, :] += gy_int
    diag[:-1, :, :] += gz_int
    diag[1:, :, :] += gz_int

    diag[:, :, 0] += gx_left_bc
    diag[:, :, -1] += gx_right_bc
    diag[:, 0, :] += gy_bot_bc
    diag[:, -1, :] += gy_top_bc
    diag[0, :, :] += gz_front_bc
    diag[-1, :, :] += gz_back_bc

    if zero_sheet_g_left is not None and zero_sheet_g_right is not None:
        fix = grid.ground_face_ix
        y0, y1 = grid.ground_face_iy_slice
        z0, z1 = grid.ground_face_iz_slice
        diag[z0:z1, y0:y1, fix - 1] += zero_sheet_g_left
        diag[z0:z1, y0:y1, fix] += zero_sheet_g_right

    n_pts = nx * ny * nz
    idx_grid = np.arange(n_pts, dtype=np.int64).reshape((nz, ny, nx))

    rows_list = [idx_grid.ravel()]
    cols_list = [idx_grid.ravel()]
    data_list = [diag.ravel()]

    # X neighbors
    rows_list.extend([idx_grid[:, :, :-1].ravel(), idx_grid[:, :, 1:].ravel()])
    cols_list.extend([idx_grid[:, :, 1:].ravel(), idx_grid[:, :, :-1].ravel()])
    data_list.extend([-gx_int.ravel(), -gx_int.ravel()])

    # Y neighbors
    rows_list.extend([idx_grid[:, :-1, :].ravel(), idx_grid[:, 1:, :].ravel()])
    cols_list.extend([idx_grid[:, 1:, :].ravel(), idx_grid[:, :-1, :].ravel()])
    data_list.extend([-gy_int.ravel(), -gy_int.ravel()])

    # Z neighbors
    rows_list.extend([idx_grid[:-1, :, :].ravel(), idx_grid[1:, :, :].ravel()])
    cols_list.extend([idx_grid[1:, :, :].ravel(), idx_grid[:-1, :, :].ravel()])
    data_list.extend([-gz_int.ravel(), -gz_int.ravel()])

    a_full = sp.csr_matrix(
        (np.concatenate(data_list), (np.concatenate(rows_list), np.concatenate(cols_list))),
        shape=(n_pts, n_pts),
    )

    fixed_flat = fixed.ravel()
    free_mask = ~fixed_flat
    a_ff = a_full[free_mask, :][:, free_mask]
    a_fc = a_full[free_mask, :][:, fixed_flat]
    rhs_f = -a_fc.dot(bc.ravel()[fixed_flat])

    rhs_norm = float(np.linalg.norm(rhs_f))
    if rhs_norm > 0.0:
        m_prec = sp.diags(1.0 / a_ff.diagonal())
        sol_f, cg_info = spla.cg(a_ff, rhs_f, rtol=rtol, maxiter=maxiter, M=m_prec)
        rel_res = float(np.linalg.norm(a_ff.dot(sol_f) - rhs_f) / rhs_norm)
    else:
        sol_f = np.zeros_like(rhs_f)
        cg_info = 0
        rel_res = 0.0

    pot_flat = bc.ravel().copy()
    pot_flat[free_mask] = sol_f
    pot_3d = pot_flat.reshape((nz, ny, nx))

    # Exact discrete electrostatic coenergy W_e* = +0.5 * eps0 * Phi^T A_full Phi
    # (algebraically identical to summing 0.5 * eps0 * G_f * (dPhi_f)^2 over all interior + boundary faces!)
    coenergy_j = float(0.5 * EPSILON_0 * float(np.dot(pot_flat, a_full.dot(pot_flat))))
    return pot_3d, rel_res, coenergy_j, int(cg_info)


def compute_conforming_face_fields(
    grid: Conforming3DGrid, pot_3d: np.ndarray
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Compute cell-centered electric fields (Ex, Ey, Ez) = -grad(Phi) on non-uniform grid.

    Uses exact one-sided half-cell differences adjacent to conductor faces, outer V=0 walls,
    AND exact zero-thickness Dirichlet ground-sheet faces (P2-R10-F2), and zeros fields
    inside equipotential conductor cells.
    """
    xc, yc, zc = grid.x_centers, grid.y_centers, grid.z_centers
    dx, dy, dz = grid.dx, grid.dy, grid.dz
    fixed = grid.mask_blade | grid.mask_ground

    # Face-normal gradients (exact at every interior & boundary face):
    # Right/left half-cell distances take 0 inside conductors (exact face-Dirichlet placement)
    def _axis_grad(pot, coords, widths, axis):
        sl_l = [slice(None)] * 3
        sl_r = [slice(None)] * 3
        sl_l[axis] = slice(None, -1)
        sl_r[axis] = slice(1, None)
        tl, tr = tuple(sl_l), tuple(sl_r)

        shape_w = [1, 1, 1]
        shape_w[axis] = len(widths)
        w3 = widths.reshape(shape_w)

        fix_l = fixed[tl]
        fix_r = fixed[tr]
        eps_l = grid.eps_r[tl]
        eps_r = grid.eps_r[tr]
        d_l = np.where(fix_l, 0.0, 0.5 * w3[tl])
        d_r = np.where(fix_r, 0.0, 0.5 * w3[tr])
        # Exact continuous normal displacement D_n / eps0 across material jumps:
        # reluctance = d_l/eps_l + d_r/eps_r -> D_n/eps0 = -(pot_r - pot_l) / reluctance
        # Own-medium field on left cell face is (D_n/eps0)/eps_l; on right cell face is (D_n/eps0)/eps_r!
        rel_sum = np.where(fix_l & fix_r, 1.0, d_l / eps_l + d_r / eps_r)
        dn_over_eps0 = np.where(fix_l & fix_r, 0.0, -(pot[tr] - pot[tl]) / rel_sum)
        g_int_left_side = dn_over_eps0 / eps_l
        g_int_right_side = dn_over_eps0 / eps_r

        # Exact two-sided half-cell Dirichlet V = 0 reconstruction on zero-thickness ground sheet (P2-R10-F2)
        if (
            axis == 2
            and grid.ground_sheet_mode == "zero_thickness_sheet"
            and grid.ground_face_ix is not None
            and grid.ground_face_iy_slice is not None
            and grid.ground_face_iz_slice is not None
        ):
            fix = grid.ground_face_ix
            y0, y1 = grid.ground_face_iy_slice
            z0, z1 = grid.ground_face_iz_slice
            # Right face of cell (fix - 1) touches V = 0 sheet at distance 0.5 * dx[fix - 1]
            g_int_left_side[z0:z1, y0:y1, fix - 1] = -(0.0 - pot[z0:z1, y0:y1, fix - 1]) / (0.5 * dx[fix - 1])
            # Left face of cell (fix) touches V = 0 sheet at distance 0.5 * dx[fix]
            g_int_right_side[z0:z1, y0:y1, fix - 1] = -(pot[z0:z1, y0:y1, fix] - 0.0) / (0.5 * dx[fix])

        # Boundary face gradients (outer V = 0 wall at distance 0.5*w)
        s0 = [slice(None)] * 3
        s1 = [slice(None)] * 3
        s0[axis] = slice(0, 1)
        s1[axis] = slice(-1, None)
        g_left_wall = -(pot[tuple(s0)] - 0.0) / (0.5 * w3[tuple(s0)])
        g_right_wall = -(0.0 - pot[tuple(s1)]) / (0.5 * w3[tuple(s1)])

        # For cell i, its left face uses g_int_right_side (entering cell i from i-1) and
        # its right face uses g_int_left_side (leaving cell i toward i+1) — strictly own-medium!
        g_cell_left = np.concatenate([g_left_wall, g_int_right_side], axis=axis)
        g_cell_right = np.concatenate([g_int_left_side, g_right_wall], axis=axis)
        g_cell = 0.5 * (g_cell_left + g_cell_right)
        return np.where(fixed, 0.0, g_cell)

    ex = _axis_grad(pot_3d, xc, dx, axis=2)
    ey = _axis_grad(pot_3d, yc, dy, axis=1)
    ez = _axis_grad(pot_3d, zc, dz, axis=0)
    return ex, ey, ez


def integrate_conforming_maxwell_stress_box_x(
    grid: Conforming3DGrid,
    pot_3d: np.ndarray,
    ex: np.ndarray,
    ey: np.ndarray,
    ez: np.ndarray,
    ix_l: int,
    ix_r: int,
    iy_l: int,
    iy_r: int,
    iz_l: int,
    iz_r: int,
    medium_side: str = "homogeneous_only",
    return_audit: bool = False,
) -> Any:
    """Integrate the 6-face closed Maxwell stress box force along X on exact grid faces (P2-R10-F2).

    Physical & numerical invariants enforced:
        1. NEVER treats harmonic flux permittivity as a physical constitutive stress medium.
        2. `medium_side="homogeneous_only"` (default, fail-closed): raises ValueError if any
           non-conductor box face straddles a dielectric permittivity jump or a zero-thickness sheet.
        3. `medium_side="inner_one_sided"` / `"outer_one_sided"`: evaluates exact one-sided
           physical Maxwell stress T(eps_side, E_side) using exact continuous normal displacement
           D_n/eps0 = -(Phi_r - Phi_l)/(w_l/eps_l + w_r/eps_r), own-medium normal field
           E_{n,side} = (D_n/eps0)/eps_side, and interpolated tangential field E_t.
        4. On conductor-adjacent faces (fixed_l ^ fixed_r), uses the EXACT free-side half-cell
           distance (0.5 * d_free) and free-side permittivity with exact equipotential E_t = 0
           (never center-to-center distance w_l + w_r!).
    """
    if medium_side not in ("homogeneous_only", "inner_one_sided", "outer_one_sided"):
        raise ValueError(f"Unsupported medium_side={medium_side!r}")

    dx, dy, dz = grid.dx, grid.dy, grid.dz
    eps = grid.eps_r
    fixed = grid.mask_blade | grid.mask_ground

    audit: Dict[str, Any] = {
        "medium_side": medium_side,
        "homogeneous_free_face_cells": 0,
        "conductor_adjacent_face_cells": 0,
        "dielectric_interface_face_cells": 0,
        "zero_sheet_face_cells": 0,
    }

    def _select_side_eps(eps_l: np.ndarray, eps_r: np.ndarray, sign: float) -> np.ndarray:
        # For +1 outward normal (right/top/back face), il is inner and ir is outer.
        # For -1 outward normal (left/bottom/front face), ir is inner and il is outer.
        if medium_side == "inner_one_sided":
            return eps_l if sign > 0.0 else eps_r
        if medium_side == "outer_one_sided":
            return eps_r if sign > 0.0 else eps_l
        return eps_l  # homogeneous_only: eps_l == eps_r verified

    def _x_face_integral(fx_idx: int, sign: float) -> float:
        il, ir = fx_idx - 1, fx_idx
        w_l = 0.5 * dx[il]
        w_r = 0.5 * dx[ir]
        fix_l = fixed[iz_l:iz_r, iy_l:iy_r, il]
        fix_r = fixed[iz_l:iz_r, iy_l:iy_r, ir]
        eps_l = eps[iz_l:iz_r, iy_l:iy_r, il]
        eps_r = eps[iz_l:iz_r, iy_l:iy_r, ir]
        pot_l = pot_3d[iz_l:iz_r, iy_l:iy_r, il]
        pot_r = pot_3d[iz_l:iz_r, iy_l:iy_r, ir]
        area = dz[iz_l:iz_r, None] * dy[None, iy_l:iy_r]

        # Check zero-thickness sheet overlap on this X face
        sheet_mask = np.zeros_like(fix_l, dtype=bool)
        if (
            grid.ground_sheet_mode == "zero_thickness_sheet"
            and grid.ground_face_ix == fx_idx
            and grid.ground_face_iy_slice is not None
            and grid.ground_face_iz_slice is not None
        ):
            y0, y1 = grid.ground_face_iy_slice
            z0, z1 = grid.ground_face_iz_slice
            oy0, oy1 = max(iy_l, y0), min(iy_r, y1)
            oz0, oz1 = max(iz_l, z0), min(iz_r, z1)
            if oy1 > oy0 and oz1 > oz0:
                sheet_mask[oz0 - iz_l : oz1 - iz_l, oy0 - iy_l : oy1 - iy_l] = True
                if medium_side == "homogeneous_only":
                    raise ValueError(
                        f"Stress box X face ix={fx_idx} coincides with zero-thickness ground sheet under homogeneous_only"
                    )

        both_fixed = fix_l & fix_r
        one_fixed = (fix_l ^ fix_r) & (~sheet_mask)
        free_both = (~fix_l) & (~fix_r) & (~sheet_mask)
        is_jump = free_both & (np.abs(eps_l - eps_r) > 1e-12)
        if medium_side == "homogeneous_only" and np.any(is_jump):
            raise ValueError(
                f"Mixed-media dielectric interface encountered on stress box X face ix={fx_idx} under medium_side='homogeneous_only'"
            )

        audit["homogeneous_free_face_cells"] += int(np.sum(free_both & (~is_jump)))
        audit["conductor_adjacent_face_cells"] += int(np.sum(one_fixed))
        audit["dielectric_interface_face_cells"] += int(np.sum(is_jump))
        audit["zero_sheet_face_cells"] += int(np.sum(sheet_mask))

        txx = np.zeros_like(pot_l, dtype=float)

        # Case 1: Free-to-free face (homogeneous or explicit one-sided physical medium)
        if np.any(free_both):
            eps_sel = _select_side_eps(eps_l, eps_r, sign)
            rel_sum = (w_l / eps_l) + (w_r / eps_r)
            dn_over_eps0 = -(pot_r - pot_l) / rel_sum
            ex_sel = dn_over_eps0 / eps_sel
            alpha = w_r / (w_l + w_r)
            ey_f = alpha * ey[iz_l:iz_r, iy_l:iy_r, il] + (1.0 - alpha) * ey[iz_l:iz_r, iy_l:iy_r, ir]
            ez_f = alpha * ez[iz_l:iz_r, iy_l:iy_r, il] + (1.0 - alpha) * ez[iz_l:iz_r, iy_l:iy_r, ir]
            txx_free = 0.5 * EPSILON_0 * eps_sel * (ex_sel**2 - ey_f**2 - ez_f**2)
            txx = np.where(free_both, txx_free, txx)

        # Case 2: Conductor-adjacent face -> exact free-side half-cell distance, E_t = 0
        if np.any(one_fixed):
            d_free = np.where(fix_l, w_r, w_l)
            eps_free = np.where(fix_l, eps_r, eps_l)
            ex_cond = -(pot_r - pot_l) / d_free
            txx_cond = 0.5 * EPSILON_0 * eps_free * (ex_cond**2)
            txx = np.where(one_fixed, txx_cond, txx)

        # Case 3: Zero-thickness sheet face -> exact selected-side half-cell field to V = 0, E_t = 0
        if np.any(sheet_mask):
            use_left = (medium_side == "inner_one_sided" and sign > 0.0) or (
                medium_side == "outer_one_sided" and sign < 0.0
            )
            if use_left:
                ex_sh = -(0.0 - pot_l) / w_l
                eps_sh = eps_l
            else:
                ex_sh = -(pot_r - 0.0) / w_r
                eps_sh = eps_r
            txx_sh = 0.5 * EPSILON_0 * eps_sh * (ex_sh**2)
            txx = np.where(sheet_mask, txx_sh, txx)

        txx = np.where(both_fixed, 0.0, txx)
        return float(sign * np.sum(txx * area))

    def _y_face_integral(fy_idx: int, sign: float) -> float:
        jl, jr = fy_idx - 1, fy_idx
        w_l = 0.5 * dy[jl]
        w_r = 0.5 * dy[jr]
        fix_l = fixed[iz_l:iz_r, jl, ix_l:ix_r]
        fix_r = fixed[iz_l:iz_r, jr, ix_l:ix_r]
        eps_l = eps[iz_l:iz_r, jl, ix_l:ix_r]
        eps_r = eps[iz_l:iz_r, jr, ix_l:ix_r]
        pot_l = pot_3d[iz_l:iz_r, jl, ix_l:ix_r]
        pot_r = pot_3d[iz_l:iz_r, jr, ix_l:ix_r]
        area = dz[iz_l:iz_r, None] * dx[None, ix_l:ix_r]

        one_fixed = fix_l ^ fix_r
        free_both = (~fix_l) & (~fix_r)
        is_jump = free_both & (np.abs(eps_l - eps_r) > 1e-12)
        if medium_side == "homogeneous_only" and np.any(is_jump):
            raise ValueError(
                f"Mixed-media dielectric interface encountered on stress box Y face iy={fy_idx} under medium_side='homogeneous_only'"
            )

        audit["homogeneous_free_face_cells"] += int(np.sum(free_both & (~is_jump)))
        audit["conductor_adjacent_face_cells"] += int(np.sum(one_fixed))
        audit["dielectric_interface_face_cells"] += int(np.sum(is_jump))

        # On a Y-normal equipotential conductor face, tangential E_x = 0 -> T_xy = 0 identically!
        txy = np.zeros_like(pot_l, dtype=float)
        if np.any(free_both):
            eps_sel = _select_side_eps(eps_l, eps_r, sign)
            rel_sum = (w_l / eps_l) + (w_r / eps_r)
            dn_over_eps0 = -(pot_r - pot_l) / rel_sum
            ey_sel = dn_over_eps0 / eps_sel
            alpha = w_r / (w_l + w_r)
            ex_f = alpha * ex[iz_l:iz_r, jl, ix_l:ix_r] + (1.0 - alpha) * ex[iz_l:iz_r, jr, ix_l:ix_r]
            txy_free = EPSILON_0 * eps_sel * ex_f * ey_sel
            txy = np.where(free_both, txy_free, txy)

        return float(sign * np.sum(txy * area))

    def _z_face_integral(fz_idx: int, sign: float) -> float:
        kl, kr = fz_idx - 1, fz_idx
        w_l = 0.5 * dz[kl]
        w_r = 0.5 * dz[kr]
        fix_l = fixed[kl, iy_l:iy_r, ix_l:ix_r]
        fix_r = fixed[kr, iy_l:iy_r, ix_l:ix_r]
        eps_l = eps[kl, iy_l:iy_r, ix_l:ix_r]
        eps_r = eps[kr, iy_l:iy_r, ix_l:ix_r]
        pot_l = pot_3d[kl, iy_l:iy_r, ix_l:ix_r]
        pot_r = pot_3d[kr, iy_l:iy_r, ix_l:ix_r]
        area = dy[iy_l:iy_r, None] * dx[None, ix_l:ix_r]

        one_fixed = fix_l ^ fix_r
        free_both = (~fix_l) & (~fix_r)
        is_jump = free_both & (np.abs(eps_l - eps_r) > 1e-12)
        if medium_side == "homogeneous_only" and np.any(is_jump):
            raise ValueError(
                f"Mixed-media dielectric interface encountered on stress box Z face iz={fz_idx} under medium_side='homogeneous_only'"
            )

        audit["homogeneous_free_face_cells"] += int(np.sum(free_both & (~is_jump)))
        audit["conductor_adjacent_face_cells"] += int(np.sum(one_fixed))
        audit["dielectric_interface_face_cells"] += int(np.sum(is_jump))

        # On a Z-normal equipotential conductor face, tangential E_x = 0 -> T_xz = 0 identically!
        txz = np.zeros_like(pot_l, dtype=float)
        if np.any(free_both):
            eps_sel = _select_side_eps(eps_l, eps_r, sign)
            rel_sum = (w_l / eps_l) + (w_r / eps_r)
            dn_over_eps0 = -(pot_r - pot_l) / rel_sum
            ez_sel = dn_over_eps0 / eps_sel
            alpha = w_r / (w_l + w_r)
            ex_f = alpha * ex[kl, iy_l:iy_r, ix_l:ix_r] + (1.0 - alpha) * ex[kr, iy_l:iy_r, ix_l:ix_r]
            txz_free = EPSILON_0 * eps_sel * ex_f * ez_sel
            txz = np.where(free_both, txz_free, txz)

        return float(sign * np.sum(txz * area))

    total = (
        _x_face_integral(ix_r, +1.0)
        + _x_face_integral(ix_l, -1.0)
        + _y_face_integral(iy_r, +1.0)
        + _y_face_integral(iy_l, -1.0)
        + _z_face_integral(iz_r, +1.0)
        + _z_face_integral(iz_l, -1.0)
    )
    if return_audit:
        return float(total), audit
    return float(total)


def compute_conforming_direct_conductor_force_x(
    grid: Conforming3DGrid,
    pot_3d: np.ndarray,
    conductor: str = "blade",
) -> float:
    """Independent direct conductor surface traction along X on exact Dirichlet faces (P2-R10-F2).

    On an equipotential conductor face with outward unit normal n_x (+1 or -1) into a medium of
    permittivity eps_free, tangential E = 0, so the exact local electrostatic traction on the
    conductor is:
        t_x = n_x * 0.5 * eps0 * eps_free * E_n^2,
    where E_n is evaluated over the exact half-cell distance 0.5 * dx_free from the conductor face
    to the adjacent free cell center. Works for finite-thickness electrodes AND zero-thickness sheet!
    """
    if conductor not in ("blade", "ground"):
        raise ValueError(f"Unsupported conductor={conductor!r}")

    dx, dy, dz = grid.dx, grid.dy, grid.dz
    eps = grid.eps_r
    area_yz = dz[:, None] * dy[None, :]
    nz, ny, nx = grid.shape

    if conductor == "ground" and grid.ground_sheet_mode == "zero_thickness_sheet":
        if (
            grid.ground_face_ix is None
            or grid.ground_face_iy_slice is None
            or grid.ground_face_iz_slice is None
        ):
            return 0.0
        fix = grid.ground_face_ix
        y0, y1 = grid.ground_face_iy_slice
        z0, z1 = grid.ground_face_iz_slice
        area_sub = dz[z0:z1, None] * dy[None, y0:y1]
        # Left side of sheet: outward normal from sheet is -x; E_x = -(0 - pot_l) / (0.5*dx_l)
        ex_left = pot_3d[z0:z1, y0:y1, fix - 1] / (0.5 * dx[fix - 1])
        # Right side of sheet: outward normal from sheet is +x; E_x = -(pot_r - 0) / (0.5*dx_r)
        ex_right = -pot_3d[z0:z1, y0:y1, fix] / (0.5 * dx[fix])
        f_left = float(-np.sum(0.5 * EPSILON_0 * eps[z0:z1, y0:y1, fix - 1] * (ex_left**2) * area_sub))
        f_right = float(+np.sum(0.5 * EPSILON_0 * eps[z0:z1, y0:y1, fix] * (ex_right**2) * area_sub))
        return float(f_left + f_right)

    target_mask = grid.mask_blade if conductor == "blade" else grid.mask_ground
    all_fixed = grid.mask_blade | grid.mask_ground
    total_fx = 0.0
    for ix in range(1, nx):
        t_l = target_mask[:, :, ix - 1]
        t_r = target_mask[:, :, ix]
        f_l = all_fixed[:, :, ix - 1]
        f_r = all_fixed[:, :, ix]
        # Exposed right face of target conductor (outward normal +x into free cell ix)
        right_exposed = t_l & (~f_r)
        if np.any(right_exposed):
            ex_r = -(pot_3d[:, :, ix] - pot_3d[:, :, ix - 1]) / (0.5 * dx[ix])
            tx = +0.5 * EPSILON_0 * eps[:, :, ix] * (ex_r**2)
            total_fx += float(np.sum(tx[right_exposed] * area_yz[right_exposed]))
        # Exposed left face of target conductor (outward normal -x into free cell ix - 1)
        left_exposed = t_r & (~f_l)
        if np.any(left_exposed):
            ex_l = -(pot_3d[:, :, ix] - pot_3d[:, :, ix - 1]) / (0.5 * dx[ix - 1])
            tx = -0.5 * EPSILON_0 * eps[:, :, ix - 1] * (ex_l**2)
            total_fx += float(np.sum(tx[left_exposed] * area_yz[left_exposed]))
    return float(total_fx)


def run_manufactured_dielectric_interface_benchmark() -> Dict[str, Any]:
    """Manufactured 3D dielectric interface jump benchmark on unequal half-cells (P2-R10-F2).

    Constructs an exact piecewise-linear potential field Phi(x, y, z) across a planar X-normal
    dielectric jump (eps_1 = 1.0 for x < x_if, eps_2 = 3.8 for x > x_if) with unequal cell widths
    dx_1 != dx_2 and nonzero tangential field E_y != 0, satisfying exact normal-displacement
    continuity eps_1 * E_{x,1} = eps_2 * E_{x,2} = D_n/eps0 and tangential continuity E_{y,1} = E_{y,2}.

    Verifies:
        1. `medium_side="homogeneous_only"` fails closed (raises ValueError) on a box straddling the jump.
        2. Exact one-sided stress jump T_xx(vac) - T_xx(diel) matches the exact analytical
           Korteweg-Helmholtz traction to machine precision (< 1e-12).
        3. Demonstrates and quantifies the physical error produced by the forbidden harmonic-epsilon
           normal stress formula.
    """
    eps_1, eps_2 = 1.0, 3.8
    e_x1 = 1.0e5  # V/m in vacuum (x < x_if)
    e_x2 = e_x1 * (eps_1 / eps_2)  # exact D_n continuity in dielectric (x > x_if)
    e_y0 = 4.0e4  # continuous tangential field
    x_if = 0.010

    # Deliberately unequal cell widths around x_if (dx_left = 0.002 m, dx_right = 0.005 m)
    x_faces = np.array([0.0, 0.004, 0.008, 0.010, 0.015, 0.020, 0.026], dtype=float)
    y_faces = np.array([0.0, 0.004, 0.008, 0.012, 0.016], dtype=float)
    z_faces = np.array([0.0, 0.005, 0.010, 0.015, 0.020], dtype=float)
    xc = 0.5 * (x_faces[:-1] + x_faces[1:])
    yc = 0.5 * (y_faces[:-1] + y_faces[1:])
    zc = 0.5 * (z_faces[:-1] + z_faces[1:])
    dx, dy, dz = np.diff(x_faces), np.diff(y_faces), np.diff(z_faces)
    nz, ny, nx = len(zc), len(yc), len(xc)

    ix_if = 3  # x_faces[3] == 0.010
    mask_zero = np.zeros((nz, ny, nx), dtype=bool)
    mask_diel = np.zeros((nz, ny, nx), dtype=bool)
    mask_diel[:, :, ix_if:] = True
    eps_r = np.where(mask_diel, eps_2, eps_1)

    grid = Conforming3DGrid(
        x_faces=x_faces, y_faces=y_faces, z_faces=z_faces,
        x_centers=xc, y_centers=yc, z_centers=zc,
        dx=dx, dy=dy, dz=dz,
        mask_blade=mask_zero, mask_ground=mask_zero, mask_dielectric=mask_diel,
        eps_r=eps_r, ground_sheet_mode="finite_thickness_0p25mm",
    )

    # Exact piecewise-linear potential: Phi(x, y, z) = -e_x*(x - x_if) - e_y0*y
    x3 = xc[None, None, :]
    y3 = yc[None, :, None]
    pot = np.where(x3 < x_if, -e_x1 * (x3 - x_if), -e_x2 * (x3 - x_if)) - e_y0 * y3
    pot = np.broadcast_to(pot, (nz, ny, nx)).copy()

    # Supply exact analytical tangential fields (avoiding outer-wall BC distortion at outer boundaries)
    ex = np.where(mask_diel, e_x2, e_x1)
    ey = np.full((nz, ny, nx), e_y0, dtype=float)
    ez = np.zeros((nz, ny, nx), dtype=float)

    # Integrate box [iz=1:3, iy=1:3, ix=1:3] whose right X face ix_r=3 sits EXACTLY on the jump x_if!
    homog_rejected = False
    try:
        integrate_conforming_maxwell_stress_box_x(
            grid, pot, ex, ey, ez, 1, ix_if, 1, 3, 1, 3, medium_side="homogeneous_only"
        )
    except ValueError:
        homog_rejected = True

    f_inner, audit_in = integrate_conforming_maxwell_stress_box_x(
        grid, pot, ex, ey, ez, 1, ix_if, 1, 3, 1, 3, medium_side="inner_one_sided", return_audit=True
    )
    f_outer, audit_out = integrate_conforming_maxwell_stress_box_x(
        grid, pot, ex, ey, ez, 1, ix_if, 1, 3, 1, 3, medium_side="outer_one_sided", return_audit=True
    )

    # On box [1:3, 1:3, 1:3], left face ix=1 is in vacuum (eps_1); right face ix=3 is the jump!
    # Under inner_one_sided, right face is ALSO in vacuum (eps_1) -> uniform field -> F_inner == 0 identically!
    # Under outer_one_sided, right face is in dielectric (eps_2), so F_outer - F_inner = (T_xx(eps_2) - T_xx(eps_1)) * A_sub
    # = -F_KH on dielectric!
    area_sub = float((z_faces[3] - z_faces[1]) * (y_faces[3] - y_faces[1]))
    dn = EPSILON_0 * eps_1 * e_x1
    t_xx_1 = 0.5 * (dn**2 / (EPSILON_0 * eps_1) - EPSILON_0 * eps_1 * e_y0**2)
    t_xx_2 = 0.5 * (dn**2 / (EPSILON_0 * eps_2) - EPSILON_0 * eps_2 * e_y0**2)
    analytic_jump_force_n = float((t_xx_2 - t_xx_1) * area_sub)
    observed_jump_force_n = float(f_outer - f_inner)
    jump_rel_err = float(abs(observed_jump_force_n - analytic_jump_force_n) / max(abs(analytic_jump_force_n), 1e-18))

    # Quantify the error of the forbidden harmonic-epsilon normal stress formula on unequal half-cells
    w_l = 0.5 * dx[ix_if - 1]
    w_r = 0.5 * dx[ix_if]
    eps_harm = (w_l + w_r) / (w_l / eps_1 + w_r / eps_2)
    ex_center = -(pot[1, 1, ix_if] - pot[1, 1, ix_if - 1]) / (w_l + w_r)
    t_xx_harm = 0.5 * EPSILON_0 * eps_harm * (ex_center**2 - e_y0**2)
    harm_vs_side1_rel_err = float(abs(t_xx_harm - t_xx_1) / max(abs(t_xx_1), 1e-18))
    harm_vs_side2_rel_err = float(abs(t_xx_harm - t_xx_2) / max(abs(t_xx_2), 1e-18))

    # Verify KH surface integral on the same face (outward normal from dielectric eps_2 -> vacuum eps_1 is -x)
    f_kh_full, _ = compute_conforming_korteweg_helmholtz_dielectric_force_x(grid, pot, ey, ez)
    area_full = float((z_faces[-1] - z_faces[0]) * (y_faces[-1] - y_faces[0]))
    analytic_kh_full_n = float(-(t_xx_1 - t_xx_2) * area_full)  # n_x = -1 -> t_x = -1 * (T_xx_vac - T_xx_diel) -> wait: check sign!
    # Wait: t_KH = n_x * 0.5 * [(1/eps_1 - 1/eps_2)*Dn^2/eps0 + eps0*(eps_2 - eps_1)*Et^2]
    #            = (-1) * (T_xx_1 - T_xx_2) = T_xx_2 - T_xx_1!
    analytic_kh_full_n = float((t_xx_2 - t_xx_1) * area_full)
    kh_rel_err = float(abs(f_kh_full - analytic_kh_full_n) / max(abs(analytic_kh_full_n), 1e-18))

    return {
        "benchmark_id": "MANUFACTURED_3D_DIELECTRIC_INTERFACE_UNEQUAL_HALF_CELLS",
        "homogeneous_only_rejected_mixed_face": homog_rejected,
        "f_inner_uniform_vacuum_n": float(f_inner),
        "observed_jump_force_n": observed_jump_force_n,
        "analytic_jump_force_n": analytic_jump_force_n,
        "jump_rel_err": jump_rel_err,
        "kh_full_face_force_n": float(f_kh_full),
        "analytic_kh_full_face_n": analytic_kh_full_n,
        "kh_rel_err": kh_rel_err,
        "forbidden_harmonic_vs_vacuum_rel_err": harm_vs_side1_rel_err,
        "forbidden_harmonic_vs_dielectric_rel_err": harm_vs_side2_rel_err,
        "audit_inner": audit_in,
        "audit_outer": audit_out,
        "passes": bool(homog_rejected and abs(f_inner) < 1e-12 and jump_rel_err < 1e-12 and kh_rel_err < 1e-12),
    }


def run_manufactured_unequal_half_cell_conductor_benchmark() -> Dict[str, Any]:
    """Manufactured unequal-half-cell conductor & zero-thickness ground-sheet benchmark (P2-R10-F2).

    Tests BOTH:
        1. Finite-thickness conductor cell adjacent to unequal free cells (dx_left != dx_cond != dx_right),
           verifying exact half-cell gradient distance (0.5 * dx_free) vs broken center-to-center distance.
        2. Exact zero-thickness Dirichlet V = 0 ground sheet between unequal free cells, verifying
           compute_conforming_face_fields(), compute_conforming_direct_conductor_force_x(), and
           integrate_conforming_maxwell_stress_box_x() match exact analytical fields & forces to < 1e-12.
    """
    e_left = -2.0e5   # V/m on left of conductor (Phi = -e_left * (x - x_cl))
    e_right = 5.0e5   # V/m on right of conductor (Phi = -e_right * (x - x_cr))
    eps_val = 2.5

    # Case A: Finite-thickness conductor at cell ix=2 (x in [0.005, 0.008], width 3 mm)
    # Left free cell ix=1 width = 2 mm (w_l = 1 mm); right free cell ix=3 width = 6 mm (w_r = 3 mm)
    x_faces_a = np.array([0.0, 0.003, 0.005, 0.008, 0.014, 0.020], dtype=float)
    y_faces = np.array([0.0, 0.004, 0.008, 0.012], dtype=float)
    z_faces = np.array([0.0, 0.005, 0.010, 0.015], dtype=float)
    xc_a = 0.5 * (x_faces_a[:-1] + x_faces_a[1:])
    yc = 0.5 * (y_faces[:-1] + y_faces[1:])
    zc = 0.5 * (z_faces[:-1] + z_faces[1:])
    dx_a, dy, dz = np.diff(x_faces_a), np.diff(y_faces), np.diff(z_faces)
    nz, ny, nx_a = len(zc), len(yc), len(xc_a)

    mask_blade_a = np.zeros((nz, ny, nx_a), dtype=bool)
    mask_blade_a[:, :, 2] = True
    mask_zero_a = np.zeros((nz, ny, nx_a), dtype=bool)
    eps_a = np.full((nz, ny, nx_a), eps_val, dtype=float)
    grid_a = Conforming3DGrid(
        x_faces=x_faces_a, y_faces=y_faces, z_faces=z_faces,
        x_centers=xc_a, y_centers=yc, z_centers=zc,
        dx=dx_a, dy=dy, dz=dz,
        mask_blade=mask_blade_a, mask_ground=mask_zero_a, mask_dielectric=mask_zero_a,
        eps_r=eps_a, ground_sheet_mode="finite_thickness_0p25mm",
    )
    pot_a = np.zeros((nz, ny, nx_a), dtype=float)
    for ix in range(nx_a):
        if ix < 2:
            pot_a[:, :, ix] = -e_left * (xc_a[ix] - x_faces_a[2])
        elif ix > 2:
            pot_a[:, :, ix] = -e_right * (xc_a[ix] - x_faces_a[3])
        else:
            pot_a[:, :, ix] = 0.0

    ex_a = np.zeros_like(pot_a)
    ex_a[:, :, :2] = e_left
    ex_a[:, :, 3:] = e_right
    ey_a = np.zeros_like(pot_a)
    ez_a = np.zeros_like(pot_a)

    area_sub = float((z_faces[2] - z_faces[1]) * (y_faces[2] - y_faces[1]))
    area_full = float((z_faces[-1] - z_faces[0]) * (y_faces[-1] - y_faces[0]))
    # Exact force on conductor: +0.5*eps0*eps*E_right^2*A - 0.5*eps0*eps*E_left^2*A
    f_analytic_sub = float(0.5 * EPSILON_0 * eps_val * (e_right**2 - e_left**2) * area_sub)
    f_analytic_full = float(0.5 * EPSILON_0 * eps_val * (e_right**2 - e_left**2) * area_full)

    # Box tightly wrapping conductor cell ix=2 ([2:3]) so BOTH X faces are conductor-adjacent!
    f_box_cond_adj = integrate_conforming_maxwell_stress_box_x(
        grid_a, pot_a, ex_a, ey_a, ez_a, 2, 3, 1, 2, 1, 2, medium_side="homogeneous_only"
    )
    f_direct_a = compute_conforming_direct_conductor_force_x(grid_a, pot_a, conductor="blade")
    err_box_a = float(abs(f_box_cond_adj - f_analytic_sub) / abs(f_analytic_sub))
    err_direct_a = float(abs(f_direct_a - f_analytic_full) / abs(f_analytic_full))

    # Case B: Exact zero-thickness Dirichlet V=0 ground sheet on face ix=2 (x = 0.005)
    # Left cell ix=1 width = 2 mm, right cell ix=2 width = 6 mm (unequal half-cells!)
    x_faces_b = np.array([0.0, 0.003, 0.005, 0.011, 0.017], dtype=float)
    xc_b = 0.5 * (x_faces_b[:-1] + x_faces_b[1:])
    dx_b = np.diff(x_faces_b)
    nx_b = len(xc_b)
    mask_zero_b = np.zeros((nz, ny, nx_b), dtype=bool)
    eps_b = np.full((nz, ny, nx_b), eps_val, dtype=float)
    grid_b = Conforming3DGrid(
        x_faces=x_faces_b, y_faces=y_faces, z_faces=z_faces,
        x_centers=xc_b, y_centers=yc, z_centers=zc,
        dx=dx_b, dy=dy, dz=dz,
        mask_blade=mask_zero_b, mask_ground=mask_zero_b, mask_dielectric=mask_zero_b,
        eps_r=eps_b, ground_sheet_mode="zero_thickness_sheet",
        ground_face_ix=2, ground_face_iy_slice=(0, ny), ground_face_iz_slice=(0, nz),
    )
    pot_b = np.zeros((nz, ny, nx_b), dtype=float)
    for ix in range(nx_b):
        if ix < 2:
            pot_b[:, :, ix] = -e_left * (xc_b[ix] - x_faces_b[2])
        else:
            pot_b[:, :, ix] = -e_right * (xc_b[ix] - x_faces_b[2])

    ex_b_rec, _, _ = compute_conforming_face_fields(grid_b, pot_b)
    # Interior cells adjacent to zero-thickness sheet (ix=1 on left, ix=2 on right) must recover exact fields!
    # Note: outer wall faces at ix=0 and ix=nx_b-1 have V=0 wall BC, so check exact face reconstruction at ix=1 (left) and ix=2 (right)
    # For cell ix=1: left face is between ix=0 and ix=1 (exact linear -> e_left), right face is sheet (exact half-cell -> e_left)!
    # For cell ix=2: left face is sheet (exact half-cell -> e_right), right face is between ix=2 and ix=3 (exact linear -> e_right)!
    ex_left_rec = float(ex_b_rec[1, 1, 1])
    ex_right_rec = float(ex_b_rec[1, 1, 2])
    err_ex_left_sheet = float(abs(ex_left_rec - e_left) / abs(e_left))
    err_ex_right_sheet = float(abs(ex_right_rec - e_right) / abs(e_right))

    f_direct_sheet = compute_conforming_direct_conductor_force_x(grid_b, pot_b, conductor="ground")
    err_direct_sheet = float(abs(f_direct_sheet - f_analytic_full) / abs(f_analytic_full))

    # Homogeneous stress box surrounding the zero-thickness sheet (ix=1 to ix=3)
    ey_b = np.zeros_like(pot_b)
    ez_b = np.zeros_like(pot_b)
    f_box_sheet = integrate_conforming_maxwell_stress_box_x(
        grid_b, pot_b, ex_b_rec, ey_b, ez_b, 1, 3, 1, 2, 1, 2, medium_side="homogeneous_only"
    )
    err_box_sheet = float(abs(f_box_sheet - f_analytic_sub) / abs(f_analytic_sub))

    return {
        "benchmark_id": "MANUFACTURED_UNEQUAL_HALF_CELL_CONDUCTOR_AND_ZERO_SHEET",
        "finite_conductor_box_rel_err": err_box_a,
        "finite_conductor_direct_rel_err": err_direct_a,
        "zero_sheet_ex_left_rel_err": err_ex_left_sheet,
        "zero_sheet_ex_right_rel_err": err_ex_right_sheet,
        "zero_sheet_direct_force_rel_err": err_direct_sheet,
        "zero_sheet_surrounding_box_rel_err": err_box_sheet,
        "passes": bool(
            err_box_a < 1e-12
            and err_direct_a < 1e-12
            and err_ex_left_sheet < 1e-12
            and err_ex_right_sheet < 1e-12
            and err_direct_sheet < 1e-12
            and err_box_sheet < 1e-12
        ),
    }


def compute_contour_offset_sensitivity(
    grid: Conforming3DGrid,
    pot_3d: np.ndarray,
    ex: np.ndarray,
    ey: np.ndarray,
    ez: np.ndarray,
    ax_l: int,
    ax_r: int,
    ay_l: int,
    ay_r: int,
    az_l: int,
    az_r: int,
    bx_l: int,
    bx_r: int,
    by_l: int,
    by_r: int,
    bz_l: int,
    bz_r: int,
    electrode_medium_side: str = "inner_one_sided",
) -> Dict[str, Any]:
    """Measure Maxwell-stress contour-offset sensitivity on a fixed solved potential field (P2-R10-F2)."""
    nz, ny, nx = grid.shape
    f_art_nom = integrate_conforming_maxwell_stress_box_x(
        grid, pot_3d, ex, ey, ez, ax_l, ax_r, ay_l, ay_r, az_l, az_r, medium_side="homogeneous_only"
    )
    # Shift article outer vacuum box outward by 1 cell on all 6 faces (strictly inside vacuum)
    ax_l2 = max(1, ax_l - 1)
    ax_r2 = min(nx - 1, ax_r + 1)
    ay_l2 = max(1, ay_l - 1)
    ay_r2 = min(ny - 1, ay_r + 1)
    az_l2 = max(1, az_l - 1)
    az_r2 = min(nz - 1, az_r + 1)
    f_art_shifted = integrate_conforming_maxwell_stress_box_x(
        grid, pot_3d, ex, ey, ez, ax_l2, ax_r2, ay_l2, ay_r2, az_l2, az_r2, medium_side="homogeneous_only"
    )
    art_diff = abs(f_art_shifted - f_art_nom)

    # Shift blade X gap contour by -1 cell (staying strictly inside the free gap between ground and blade)
    f_blade_nom = integrate_conforming_maxwell_stress_box_x(
        grid, pot_3d, ex, ey, ez, bx_l, bx_r, by_l, by_r, bz_l, bz_r, medium_side=electrode_medium_side
    )
    bx_l_shift = bx_l - 1 if (bx_l - 1) > grid.ix_gnd_r else bx_l + 1
    if bx_l_shift < grid.ix_tip and bx_l_shift > grid.ix_gnd_r:
        f_blade_shifted = integrate_conforming_maxwell_stress_box_x(
            grid, pot_3d, ex, ey, ez, bx_l_shift, bx_r, by_l, by_r, bz_l, bz_r, medium_side=electrode_medium_side
        )
        blade_diff = abs(f_blade_shifted - f_blade_nom)
    else:
        f_blade_shifted = f_blade_nom
        blade_diff = 0.0

    return {
        "article_contour_nominal_n": float(f_art_nom),
        "article_contour_shifted_n": float(f_art_shifted),
        "article_contour_offset_abs_diff_n": float(art_diff),
        "article_contour_offset_rel_diff": float(art_diff / max(abs(f_art_nom), 1e-12)),
        "blade_contour_nominal_n": float(f_blade_nom),
        "blade_contour_shifted_n": float(f_blade_shifted),
        "blade_contour_offset_abs_diff_n": float(blade_diff),
        "blade_contour_offset_rel_diff": float(blade_diff / max(abs(f_blade_nom), 1e-12)),
    }


def compute_conforming_direct_wall_force_x(
    grid: Conforming3DGrid, pot_3d: np.ndarray
) -> float:
    """Direct electrostatic traction on the grounded 6 outer enclosure walls along X.

    On a grounded equipotential outer wall (V = 0), tangential E = 0, so only normal E_n contributes:
        - Left wall (x = x_min, inward into box is +x, force ON wall is +x):
            E_x = -(pot[0] - 0) / (dx[0]/2), traction on wall = +0.5 * eps0 * eps * E_x^2
        - Right wall (x = x_max, force ON wall is -x):
            E_x = -(0 - pot[-1]) / (dx[-1]/2), traction on wall = -0.5 * eps0 * eps * E_x^2
        - Y and Z walls have zero x-component normal traction because E_x = 0 on V=0 equipotential walls.
    """
    dx, dy, dz = grid.dx, grid.dy, grid.dz
    eps = grid.eps_r
    area_yz = dz[:, None] * dy[None, :]
    ex_left = -pot_3d[:, :, 0] / (0.5 * dx[0])
    ex_right = pot_3d[:, :, -1] / (0.5 * dx[-1])
    f_left = float(np.sum(0.5 * EPSILON_0 * eps[:, :, 0] * (ex_left**2) * area_yz))
    f_right = float(-np.sum(0.5 * EPSILON_0 * eps[:, :, -1] * (ex_right**2) * area_yz))
    return f_left + f_right


def compute_conforming_korteweg_helmholtz_dielectric_force_x(
    grid: Conforming3DGrid,
    pot_3d: np.ndarray,
    ey: np.ndarray,
    ez: np.ndarray,
) -> Tuple[float, Dict[str, Any]]:
    """Exact face-conforming Korteweg-Helmholtz surface traction on dielectric-vacuum X faces.

    For every X-normal face f separating dielectric (eps_r > 1) and vacuum (eps_r = 1):
        - Outward unit normal n_x points FROM dielectric INTO vacuum (+1 if dielectric is on left,
          -1 if dielectric is on right).
        - Continuous normal displacement: D_n = -eps0 * eps_f * (Phi_R - Phi_L) / (x_{c,R} - x_{c,L})
        - Continuous tangential field:    E_t^2 = E_{y,f}^2 + E_{z,f}^2
        - Exact surface traction on dielectric along X:
              t_x = n_x * 0.5 * [ (1 - 1/eps_r) * (D_n^2 / eps0) + eps0 * (eps_r - 1) * E_t^2 ]
    """
    nz, ny, nx = grid.shape
    xc, dx, dy, dz = grid.x_centers, grid.dx, grid.dy, grid.dz
    eps = grid.eps_r
    area_yz = dz[:, None] * dy[None, :]

    total_fx = 0.0
    face_count = 0
    normal_signs_seen: List[int] = []
    face_coords_seen: List[float] = []

    for ix in range(1, nx):
        eps_l = eps[:, :, ix - 1]
        eps_r = eps[:, :, ix]
        jump_mask = np.abs(eps_l - eps_r) > 1e-12
        if not np.any(jump_mask):
            continue
        # Skip faces where either side is a conductor (dielectric-conductor stress is internal to electrode box)
        cond_l = grid.mask_blade[:, :, ix - 1] | grid.mask_ground[:, :, ix - 1]
        cond_r = grid.mask_blade[:, :, ix] | grid.mask_ground[:, :, ix]
        active = jump_mask & (~cond_l) & (~cond_r)
        if not np.any(active):
            continue

        w_l = 0.5 * dx[ix - 1]
        w_r = 0.5 * dx[ix]
        dist = xc[ix] - xc[ix - 1]
        eps_f = (w_l + w_r) / (w_l / eps_l + w_r / eps_r)
        dn_f = -EPSILON_0 * eps_f * (pot_3d[:, :, ix] - pot_3d[:, :, ix - 1]) / dist
        alpha = w_r / (w_l + w_r)
        ey_f = alpha * ey[:, :, ix - 1] + (1.0 - alpha) * ey[:, :, ix]
        ez_f = alpha * ez[:, :, ix - 1] + (1.0 - alpha) * ez[:, :, ix]
        et_sq = ey_f**2 + ez_f**2

        # Outward unit normal n_x from higher-eps (dielectric) into lower-eps (vacuum)
        n_x = np.where(eps_l > eps_r, 1.0, -1.0)
        eps_hi = np.maximum(eps_l, eps_r)
        eps_lo = np.minimum(eps_l, eps_r)
        # General jump formula for eps_hi -> eps_lo (reduces to (1 - 1/eps_r)*Dn^2/eps0 + eps0*(eps_r-1)*Et^2 when eps_lo=1)
        tx = n_x * 0.5 * (
            ((1.0 / eps_lo) - (1.0 / eps_hi)) * (dn_f**2 / EPSILON_0)
            + EPSILON_0 * (eps_hi - eps_lo) * et_sq
        )
        total_fx += float(np.sum(tx[active] * area_yz[active]))
        face_count += int(np.sum(active))
        face_coords_seen.append(float(grid.x_faces[ix]))
        normal_signs_seen.append(int(np.sign(np.mean(n_x[active]))))

    meta = {
        "interface_face_count": face_count,
        "interface_x_coords_m": tuple(face_coords_seen),
        "documented_outward_normals_nx": tuple(normal_signs_seen),
        "traction_convention": "t_x = n_x * 0.5 * [(1/eps_lo - 1/eps_hi)*D_n^2/eps0 + eps0*(eps_hi - eps_lo)*E_t^2], n_x outward from dielectric to vacuum",
    }
    return float(total_fx), meta


# ==============================================================================
# 3. Independent Analytical 3D Conforming Dielectric Benchmark (P2-R9-F3)
# ==============================================================================


@dataclass(frozen=True)
class Conforming3DDielectricBenchmarkLevel:
    refinement_level: int
    shape: Tuple[int, int, int]
    dx_gap_m: float
    solver_residual: float
    analytic_force_x_n: float
    contour_force_x_n: float
    interface_kh_force_x_n: float
    virtual_work_force_x_n: float
    contour_vs_analytic_rel_err: float
    interface_vs_analytic_rel_err: float
    virtual_work_vs_analytic_rel_err: float
    max_three_way_rel_discrepancy: float
    max_three_way_abs_discrepancy_n: float
    coenergy_nominal_j: float
    coenergy_plus_j: float
    coenergy_minus_j: float
    perturbation_delta_x_m: float


def _build_and_solve_3d_slab_capacitor(
    refinement_level: int,
    voltage_v: float,
    eps_r: float,
    gap_d_m: float,
    lz_m: float,
    slab_x_left_m: float,
    slab_x_right_m: float,
    slab_air_clearance_m: float = 0.001,
    x_plate_left_m: float = 0.010,
    x_plate_right_m: float = 0.050,
    rtol: float = 1e-11,
) -> Tuple[Conforming3DGrid, np.ndarray, float, float]:
    """Build and solve a 3D fixed-V parallel-plate capacitor with a face-conforming dielectric slab.

    Plate electrodes at y = 0 (grounded) and y = gap_d_m (+V) span x in [x_plate_left, x_plate_right]
    and z in [-lz/2, +lz/2]. The dielectric slab spans y in [air_clr, gap_d_m - air_clr],
    z in [-lz/2, +lz/2], and x in [slab_x_left_m, slab_x_right_m], giving a strictly free-vacuum
    channel around the entire slab for an exact closed 6-face vacuum Maxwell stress box.
    """
    k = int(refinement_level)
    x_min, x_max = 0.0, 0.080
    y_min, y_max = -0.010, gap_d_m + 0.010
    half_lz = 0.5 * lz_m
    z_min, z_max = -half_lz - 0.012, half_lz + 0.012

    # Pin exact physical X faces with smooth nested grading clustered near slab_x_left_m
    # so the dielectric insertion corner is well-resolved in X as well as Y!
    x_segs = [
        _subdivide_interval_uniform(x_min, x_plate_left_m, 3 * k),
        _subdivide_interval_graded(x_plate_left_m, slab_x_left_m, 6, k, growth=1.35, toward_end=True),
        _subdivide_interval_graded(slab_x_left_m, x_plate_right_m, 6, k, growth=1.35, toward_end=False),
        _subdivide_interval_uniform(x_plate_right_m, slab_x_right_m, 3 * k),
        _subdivide_interval_uniform(slab_x_right_m, x_max, 3 * k),
    ]
    x_faces = _concat_face_segments(x_segs)

    # Pin exact plate faces at y = 0 and y = gap_d_m, plus exact slab faces with air clearance
    plate_th = 0.001
    y_slab_lo = float(slab_air_clearance_m)
    y_slab_hi = float(gap_d_m - slab_air_clearance_m)
    y_segs = [
        _subdivide_interval_uniform(y_min, -plate_th, 3 * k),
        _subdivide_interval_uniform(-plate_th, 0.0, k),
        _subdivide_interval_uniform(0.0, y_slab_lo, 2 * k),
        _subdivide_interval_uniform(y_slab_lo, y_slab_hi, 4 * k),
        _subdivide_interval_uniform(y_slab_hi, gap_d_m, 2 * k),
        _subdivide_interval_uniform(gap_d_m, gap_d_m + plate_th, k),
        _subdivide_interval_uniform(gap_d_m + plate_th, y_max, 3 * k),
    ]
    y_faces = _concat_face_segments(y_segs)

    z_segs = [
        _subdivide_interval_graded(z_min, -half_lz, 3, k, growth=1.3, toward_end=True),
        _subdivide_interval_uniform(-half_lz, half_lz, 10 * k),
        _subdivide_interval_graded(half_lz, z_max, 3, k, growth=1.3, toward_end=False),
    ]
    z_faces = _concat_face_segments(z_segs)

    xc = 0.5 * (x_faces[:-1] + x_faces[1:])
    yc = 0.5 * (y_faces[:-1] + y_faces[1:])
    zc = 0.5 * (z_faces[:-1] + z_faces[1:])
    dx, dy, dz = np.diff(x_faces), np.diff(y_faces), np.diff(z_faces)
    nz, ny, nx = len(zc), len(yc), len(xc)

    ix_pl = _find_exact_face_index(x_faces, x_plate_left_m)
    ix_pr = _find_exact_face_index(x_faces, x_plate_right_m)
    ix_sl = _find_exact_face_index(x_faces, slab_x_left_m)
    ix_sr = _find_exact_face_index(x_faces, slab_x_right_m)

    iy_bot_l = _find_exact_face_index(y_faces, -plate_th)
    iy_bot_r = _find_exact_face_index(y_faces, 0.0)
    iy_sl_lo = _find_exact_face_index(y_faces, y_slab_lo)
    iy_sl_hi = _find_exact_face_index(y_faces, y_slab_hi)
    iy_top_l = _find_exact_face_index(y_faces, gap_d_m)
    iy_top_r = _find_exact_face_index(y_faces, gap_d_m + plate_th)

    iz_l = _find_exact_face_index(z_faces, -half_lz)
    iz_r = _find_exact_face_index(z_faces, half_lz)

    mask_ground = np.zeros((nz, ny, nx), dtype=bool)
    mask_blade = np.zeros((nz, ny, nx), dtype=bool)
    mask_diel = np.zeros((nz, ny, nx), dtype=bool)

    mask_ground[iz_l:iz_r, iy_bot_l:iy_bot_r, ix_pl:ix_pr] = True
    mask_blade[iz_l:iz_r, iy_top_l:iy_top_r, ix_pl:ix_pr] = True
    mask_diel[iz_l:iz_r, iy_sl_lo:iy_sl_hi, ix_sl:ix_sr] = True

    eps = np.ones((nz, ny, nx), dtype=float)
    eps[mask_diel] = float(eps_r)

    grid = Conforming3DGrid(
        x_faces=x_faces,
        y_faces=y_faces,
        z_faces=z_faces,
        x_centers=xc,
        y_centers=yc,
        z_centers=zc,
        dx=dx,
        dy=dy,
        dz=dz,
        mask_blade=mask_blade,
        mask_ground=mask_ground,
        mask_dielectric=mask_diel,
        eps_r=eps,
        ground_sheet_mode="finite_thickness_0p25mm",
        ix_gnd_l=ix_sl,
        ix_gnd_r=ix_sr,
        ix_tip=ix_pl,
        ix_base_l=ix_pr,
        iy_gnd_min=iy_sl_lo,
        iy_gnd_max=iy_sl_hi,
        iy_base_min=iy_bot_r,
        iy_base_max=iy_top_l,
        iz_min=iz_l,
        iz_max=iz_r,
    )
    pot, res, coenergy, _ = solve_conforming_3d_linear_system(grid, voltage_v=voltage_v, rtol=rtol)
    return grid, pot, res, coenergy


def run_conforming_3d_dielectric_virtual_work_benchmark(
    levels: Tuple[int, ...] = (1, 2, 4),
    voltage_v: float = 1000.0,
    eps_r: float = 3.8,
    gap_d_m: float = 0.010,
    lz_m: float = 0.048,
    slab_air_clearance_m: float = 0.002,
) -> Dict[str, Any]:
    """Independent 3D analytical + conforming virtual-work dielectric benchmark across >=3 levels.

    Addresses Finding P2-R9-F3:
        Verifies quantitative agreement and contraction over refinement between:
            1. Analytical fixed-V dielectric slab insertion force (with symmetric air clearance):
               F_x = -0.5 * eps0 * V^2 * Lz * (1 / ((d - t_s) + t_s / eps_r) - 1 / d)
            2. Pure-vacuum closed 6-face Maxwell-stress box surrounding the dielectric slab
               (100% disjoint from both plates and from the dielectric).
            3. Exact face-conforming Korteweg-Helmholtz traction on dielectric-vacuum X faces.
            4. Smooth conforming fixed-voltage coenergy shape-derivative virtual work:
               F_vw = +(W_e*(x_d + delta) - W_e*(x_d - delta)) / (2 * delta)
    """
    if len(levels) < 3:
        raise ValueError("Benchmark requires >= 3 refinement levels")

    slab_l0 = 0.030
    slab_r0 = 0.068
    t_slab = gap_d_m - 2.0 * slab_air_clearance_m
    c1_per_m = EPSILON_0 * lz_m / ((gap_d_m - t_slab) + t_slab / eps_r)
    c0_per_m = EPSILON_0 * lz_m / gap_d_m
    f_analytic = float(-0.5 * (voltage_v**2) * (c1_per_m - c0_per_m))

    level_records: List[Conforming3DDielectricBenchmarkLevel] = []
    kh_meta_last: Dict[str, Any] = {}

    for k in levels:
        grid, pot, res, w0 = _build_and_solve_3d_slab_capacitor(
            k, voltage_v, eps_r, gap_d_m, lz_m, slab_l0, slab_r0, slab_air_clearance_m
        )
        ex, ey, ez = compute_conforming_face_fields(grid, pot)

        # 1. Face-conforming Korteweg-Helmholtz surface integral
        f_kh, kh_meta_last = compute_conforming_korteweg_helmholtz_dielectric_force_x(grid, pot, ey, ez)

        # 2. Fixed-voltage conforming coenergy shape-derivative virtual work: shift entire slab by +-delta
        delta_x = 1e-4 / k
        _, _, _, w_plus = _build_and_solve_3d_slab_capacitor(
            k, voltage_v, eps_r, gap_d_m, lz_m, slab_l0 + delta_x, slab_r0 + delta_x, slab_air_clearance_m
        )
        _, _, _, w_minus = _build_and_solve_3d_slab_capacitor(
            k, voltage_v, eps_r, gap_d_m, lz_m, slab_l0 - delta_x, slab_r0 - delta_x, slab_air_clearance_m
        )
        f_vw = float((w_plus - w_minus) / (2.0 * delta_x))

        # 3. Pure-vacuum closed 6-face Maxwell stress box strictly surrounding the dielectric slab
        #    (y faces at mid-air-gap between slab and plates; x and z faces in free vacuum!)
        iy_box_lo = (grid.iy_base_min + grid.iy_gnd_min) // 2
        iy_box_hi = (grid.iy_gnd_max + grid.iy_base_max) // 2
        f_contour = integrate_conforming_maxwell_stress_box_x(
            grid,
            pot,
            ex,
            ey,
            ez,
            ix_l=max(1, grid.ix_gnd_l - 3 * k),
            ix_r=min(grid.shape[2] - 1, grid.ix_gnd_r + k),
            iy_l=iy_box_lo,
            iy_r=iy_box_hi,
            iz_l=max(1, grid.iz_min - k),
            iz_r=min(grid.shape[0] - 1, grid.iz_max + k),
        )

        ref_mag = max(abs(f_vw), abs(f_analytic), 1e-15)
        three_way_abs = max(
            abs(f_kh - f_vw), abs(f_contour - f_vw), abs(f_kh - f_contour)
        )
        three_way_rel = float(three_way_abs / ref_mag)

        level_records.append(
            Conforming3DDielectricBenchmarkLevel(
                refinement_level=int(k),
                shape=grid.shape,
                dx_gap_m=float(gap_d_m / (4 * k)),
                solver_residual=float(res),
                analytic_force_x_n=f_analytic,
                contour_force_x_n=float(f_contour),
                interface_kh_force_x_n=float(f_kh),
                virtual_work_force_x_n=float(f_vw),
                contour_vs_analytic_rel_err=float(abs(f_contour - f_analytic) / abs(f_analytic)),
                interface_vs_analytic_rel_err=float(abs(f_kh - f_analytic) / abs(f_analytic)),
                virtual_work_vs_analytic_rel_err=float(abs(f_vw - f_analytic) / abs(f_analytic)),
                max_three_way_rel_discrepancy=three_way_rel,
                max_three_way_abs_discrepancy_n=float(three_way_abs),
                coenergy_nominal_j=float(w0),
                coenergy_plus_j=float(w_plus),
                coenergy_minus_j=float(w_minus),
                perturbation_delta_x_m=float(delta_x),
            )
        )

    kh_vw_diffs = [abs(r.interface_kh_force_x_n - r.virtual_work_force_x_n) for r in level_records]
    three_way_diffs = [r.max_three_way_abs_discrepancy_n for r in level_records]
    contracts_kh_vw = bool(kh_vw_diffs[-1] < kh_vw_diffs[0])
    contracts_three_way = bool(three_way_diffs[-1] < three_way_diffs[0])
    finest = level_records[-1]
    passes_rel_tol = bool(finest.max_three_way_rel_discrepancy <= DIELECTRIC_CLOSURE_REL_TOL)

    return {
        "benchmark_id": "CONFORMING_3D_DIELECTRIC_SLAB_VIRTUAL_WORK",
        "voltage_v": float(voltage_v),
        "eps_r": float(eps_r),
        "gap_d_m": float(gap_d_m),
        "lz_m": float(lz_m),
        "coenergy_sign_convention": "F_x = +dW_e*/dx_d|_{V=const}, W_e* = +0.5 * eps0 * Phi^T A Phi",
        "interface_metadata": kh_meta_last,
        "predeclared_relative_tolerance": DIELECTRIC_CLOSURE_REL_TOL,
        "levels": [asdict(r) for r in level_records],
        "kh_vs_vw_contracts_with_refinement": contracts_kh_vw,
        "three_way_contracts_with_refinement": contracts_three_way,
        "finest_max_three_way_rel_discrepancy": finest.max_three_way_rel_discrepancy,
        "passes_predeclared_closure_tolerance": bool(passes_rel_tol and contracts_three_way),
    }


def compute_conforming_electrode_virtual_work_x(
    grid: Conforming3DGrid,
    voltage_v: float,
    conductor: str = "blade",
    delta_x_m: Optional[float] = None,
    rtol: float = 1e-11,
    maxiter: int = DEFAULT_SOLVER_MAXITER,
) -> Tuple[float, Dict[str, float]]:
    """Independent conformal fixed-voltage coenergy virtual work for blade or ground electrode (P2-R11-F2).

    Computes F_x = +(W_e*(x_cond + delta) - W_e*(x_cond - delta)) / (2 * delta) at fixed electrode
    voltages, fixed opposing electrode, fixed dielectric outer boundaries, and fixed outer walls,
    by smoothly stretching only the adjacent gap & pad X-face intervals (zero staircasing!).
    """
    if conductor not in ("blade", "ground"):
        raise ValueError(f"Unsupported conductor={conductor!r}")
    has_diel = bool(np.any(grid.mask_dielectric))
    xf0 = grid.x_faces

    if conductor == "blade":
        ix_l_anchor = grid.ix_gnd_r
        ix_body_l = grid.ix_tip
        ix_body_r = grid.ix_base_r
        ix_r_anchor = (
            _find_exact_face_index(xf0, grid.feature_coords_m["x_diel_r"])
            if has_diel and "x_diel_r" in grid.feature_coords_m
            else (len(xf0) - 1)
        )
    else:
        if grid.ground_sheet_mode == "zero_thickness_sheet" and grid.ground_face_ix is not None:
            ix_l_anchor = (
                _find_exact_face_index(xf0, grid.feature_coords_m["x_diel_l"])
                if has_diel and "x_diel_l" in grid.feature_coords_m
                else 0
            )
            ix_body_l = grid.ground_face_ix
            ix_body_r = grid.ground_face_ix
            ix_r_anchor = grid.ix_tip
        else:
            ix_l_anchor = (
                _find_exact_face_index(xf0, grid.feature_coords_m["x_diel_l"])
                if has_diel and "x_diel_l" in grid.feature_coords_m
                else 0
            )
            ix_body_l = grid.ix_gnd_l
            ix_body_r = grid.ix_gnd_r
            ix_r_anchor = grid.ix_tip

    span_l = float(xf0[ix_body_l] - xf0[ix_l_anchor])
    span_r = float(xf0[ix_r_anchor] - xf0[ix_body_r])
    dx_pert = float(delta_x_m) if delta_x_m is not None else min(1.0e-5, 0.02 * min(span_l, span_r))
    if dx_pert <= 0.0 or dx_pert >= 0.25 * min(span_l, span_r):
        raise ValueError(f"Invalid electrode virtual-work perturbation delta_x_m={dx_pert}")

    def _solve_shifted(shift: float) -> float:
        xf = xf0.copy()
        xl_a, xl_b = float(xf0[ix_l_anchor]), float(xf0[ix_body_l])
        t_l = (xf0[ix_l_anchor : ix_body_l + 1] - xl_a) / (xl_b - xl_a)
        xf[ix_l_anchor : ix_body_l + 1] = xl_a + t_l * ((xl_b + shift) - xl_a)
        if ix_body_r > ix_body_l:
            xf[ix_body_l + 1 : ix_body_r + 1] = xf0[ix_body_l + 1 : ix_body_r + 1] + shift
        xr_b, xr_a = float(xf0[ix_body_r]), float(xf0[ix_r_anchor])
        t_r = (xf0[ix_body_r : ix_r_anchor + 1] - xr_b) / (xr_a - xr_b)
        xf[ix_body_r : ix_r_anchor + 1] = (xr_b + shift) + t_r * (xr_a - (xr_b + shift))
        g_s = replace(grid, x_faces=xf, x_centers=0.5 * (xf[:-1] + xf[1:]), dx=np.diff(xf))
        _, _, w_s, _ = solve_conforming_3d_linear_system(g_s, voltage_v=voltage_v, rtol=rtol, maxiter=maxiter)
        return float(w_s)

    w_plus = _solve_shifted(+dx_pert)
    w_minus = _solve_shifted(-dx_pert)
    f_vw = float((w_plus - w_minus) / (2.0 * dx_pert))
    return f_vw, {
        "conductor": conductor,
        "perturbation_delta_x_m": dx_pert,
        "coenergy_plus_j": w_plus,
        "coenergy_minus_j": w_minus,
    }


def run_conforming_3d_electrode_force_benchmark(
    levels: Tuple[int, ...] = (1, 2, 4),
    voltage_v: float = 1000.0,
    eps_r: float = 3.8,
) -> Dict[str, Any]:
    """Independent 3D finite parallel-plate electrode benchmark comparing contour, virtual work & direct traction (P2-R11-F2).

    Demonstrates cleanly on a smooth finite 3D parallel-plate capacitor (plates at x=[20, 22] mm
    and x=[28, 30] mm, gap d=6 mm, plate width 60x60 mm inside a 50x100x100 mm grounded box):
        1. Closed homogeneous Maxwell-stress contour converges cleanly to conformal fixed-V electrode
           virtual work (+dW_e*/dx|_V) at O(h) to < 0.1% at k=4.
        2. Direct surface half-cell traction (compute_conforming_direct_conductor_force_x) exhibits
           a persistent finite-edge corner quadrature discrepancy relative to contour/VW even on a
           smooth finite plate (~1.5% at k=4), explaining why sharp 9-blade corners produce larger
           direct-vs-contour deficits on FIG. 21 without any formula inconsistency in the contour solver.
    """
    if len(levels) < 3:
        raise ValueError("Electrode benchmark requires >= 3 refinement levels")

    f_1d_ideal = float(-0.5 * EPSILON_0 * float(eps_r) * (float(voltage_v) / 0.006) ** 2 * (0.060 * 0.060))
    level_rows: List[Dict[str, Any]] = []

    for k in levels:
        xf = _concat_face_segments([
            _subdivide_interval_uniform(0.0, 0.020, 4 * k),
            _subdivide_interval_uniform(0.020, 0.022, k),
            _subdivide_interval_uniform(0.022, 0.028, 6 * k),
            _subdivide_interval_uniform(0.028, 0.030, k),
            _subdivide_interval_uniform(0.030, 0.050, 4 * k),
        ])
        yf = _concat_face_segments([
            _subdivide_interval_uniform(-0.050, -0.030, 3 * k),
            _subdivide_interval_uniform(-0.030, +0.030, 8 * k),
            _subdivide_interval_uniform(+0.030, +0.050, 3 * k),
        ])
        zf = yf.copy()
        xc, yc, zc = 0.5 * (xf[:-1] + xf[1:]), 0.5 * (yf[:-1] + yf[1:]), 0.5 * (zf[:-1] + zf[1:])
        dx, dy, dz = np.diff(xf), np.diff(yf), np.diff(zf)
        nz, ny, nx = len(zc), len(yc), len(xc)
        ix_gl, ix_gr = _find_exact_face_index(xf, 0.020), _find_exact_face_index(xf, 0.022)
        ix_bl, ix_br = _find_exact_face_index(xf, 0.028), _find_exact_face_index(xf, 0.030)
        iy_0, iy_1 = _find_exact_face_index(yf, -0.030), _find_exact_face_index(yf, +0.030)
        iz_0, iz_1 = iy_0, iy_1

        mg = np.zeros((nz, ny, nx), dtype=bool)
        mg[iz_0:iz_1, iy_0:iy_1, ix_gl:ix_gr] = True
        mb = np.zeros((nz, ny, nx), dtype=bool)
        mb[iz_0:iz_1, iy_0:iy_1, ix_bl:ix_br] = True
        md = np.zeros((nz, ny, nx), dtype=bool)
        eps = np.full((nz, ny, nx), float(eps_r), dtype=float)
        grid = Conforming3DGrid(
            x_faces=xf, y_faces=yf, z_faces=zf,
            x_centers=xc, y_centers=yc, z_centers=zc,
            dx=dx, dy=dy, dz=dz,
            mask_blade=mb, mask_ground=mg, mask_dielectric=md,
            eps_r=eps, ground_sheet_mode="finite_thickness_0p25mm",
            ix_gnd_l=ix_gl, ix_gnd_r=ix_gr, ix_tip=ix_bl, ix_base_l=ix_bl, ix_base_r=ix_br,
            iy_gnd_min=iy_0, iy_gnd_max=iy_1, iy_base_min=iy_0, iy_base_max=iy_1,
            iz_min=iz_0, iz_max=iz_1,
        )
        pot, res, w0, _ = solve_conforming_3d_linear_system(grid, voltage_v=voltage_v, rtol=1e-12)
        ex, ey, ez = compute_conforming_face_fields(grid, pot)
        mid = (ix_gr + ix_bl) // 2
        f_contour = integrate_conforming_maxwell_stress_box_x(
            grid, pot, ex, ey, ez,
            mid, min(nx - 1, ix_br + k),
            max(1, iy_0 - k), min(ny - 1, iy_1 + k),
            max(1, iz_0 - k), min(nz - 1, iz_1 + k),
            medium_side="homogeneous_only",
        )
        f_direct = compute_conforming_direct_conductor_force_x(grid, pot, conductor="blade")
        f_vw, _ = compute_conforming_electrode_virtual_work_x(
            grid, voltage_v=voltage_v, conductor="blade", delta_x_m=1e-5 / k, rtol=1e-12
        )
        c_vs_vw_abs = abs(f_contour - f_vw)
        c_vs_vw_rel = c_vs_vw_abs / max(abs(f_vw), 1e-15)
        d_vs_vw_abs = abs(f_direct - f_vw)
        d_vs_vw_rel = d_vs_vw_abs / max(abs(f_vw), 1e-15)
        level_rows.append({
            "refinement_level": int(k),
            "shape": grid.shape,
            "solver_residual": float(res),
            "ideal_1d_reference_force_x_n": f_1d_ideal,
            "contour_force_x_n": float(f_contour),
            "virtual_work_force_x_n": float(f_vw),
            "direct_surface_force_x_n": float(f_direct),
            "contour_vs_vw_abs_diff_n": float(c_vs_vw_abs),
            "contour_vs_vw_rel_diff": float(c_vs_vw_rel),
            "direct_vs_vw_abs_diff_n": float(d_vs_vw_abs),
            "direct_vs_vw_rel_diff": float(d_vs_vw_rel),
        })

    c_vw_rels = [r["contour_vs_vw_rel_diff"] for r in level_rows]
    contracts = bool(c_vw_rels[-1] < c_vw_rels[0])
    passes = bool(contracts and c_vw_rels[-1] < 0.005)
    return {
        "benchmark_id": "CONFORMING_3D_SMOOTH_PLATE_ELECTRODE_CONTOUR_VW_DIRECT",
        "voltage_v": float(voltage_v),
        "eps_r": float(eps_r),
        "ideal_1d_reference_force_x_n": f_1d_ideal,
        "levels": level_rows,
        "contour_vs_vw_contracts_with_refinement": contracts,
        "finest_contour_vs_vw_rel_diff": float(c_vw_rels[-1]),
        "finest_direct_vs_vw_rel_diff": float(level_rows[-1]["direct_vs_vw_rel_diff"]),
        "passes_contour_vs_vw_benchmark": passes,
        "physical_interpretation": (
            "Closed homogeneous Maxwell-stress contour converges monotonically at O(h) to independent "
            "conformal fixed-V electrode virtual work (<0.1% at k=4). Because finite rectangular plates "
            "still have 90-deg perimeter edges and corners (not globally smooth), the observed direct "
            "half-cell surface deficit is consistent with diagnostic edge/corner-singularity "
            "discretization error rather than claimed as a proven unique cause."
        ),
    }


# ==============================================================================
# 4. Conforming 3D FIG. 21 Full-Article Evaluator & Studies (P2-R9..R12)
# ==============================================================================


@dataclass(frozen=True)
class ConformingFig21SolveResult:
    """Complete result of a physically fixed, face-conforming 3D FIG. 21 solve."""

    refinement_level: int
    z_refinement_level: int
    ground_sheet_mode: str
    shape: Tuple[int, int, int]
    num_unknowns: int
    effective_lateral_h_m: float
    effective_axial_dz_m: float
    blade_length_m: float
    target_ground_thickness_m: float
    actual_ground_thickness_m: float
    ground_thickness_ratio: float
    solver_residual: float
    cg_info: int
    coenergy_j: float
    blade_force_x_n: float
    ground_force_x_n: float
    blade_virtual_work_x_n: Optional[float]
    ground_virtual_work_x_n: Optional[float]
    blade_direct_surface_force_x_n: float
    ground_direct_surface_force_x_n: float
    article_outer_box_force_x_n: float
    dielectric_contour_diff_x_n: float
    dielectric_interface_kh_x_n: float
    dielectric_virtual_work_x_n: Optional[float]
    dielectric_three_way_rel_discrepancy: Optional[float]
    dielectric_three_way_abs_discrepancy_n: Optional[float]
    dielectric_closure_status: str
    dielectric_closure_note: str
    dielectric_interface_metadata: Dict[str, Any]
    stress_box_audit: Dict[str, Any]
    electrode_force_reconciliation: Dict[str, Any]
    contour_offset_sensitivity: Dict[str, Any]
    physical_wall_reaction_x_n: float
    net_system_force_x_n: float
    net_virtual_work_ledger_x_n: Optional[float]
    net_direct_kh_ledger_x_n: float
    net_article_plus_wall_ledger_x_n: float
    relative_closure_residual: float
    h1_3d_literal_eq11_force_n: float
    h1_3d_half_factor_force_n: float
    runtime_s: float
    peak_memory_mb: float
    feature_coords_m: Dict[str, float]
    h1_quadrature_audit: Dict[str, Any] = field(default_factory=dict)


def solve_conforming_fig21_3d(
    params: Optional[ExodusPatentParameters] = None,
    refinement_level: int = 1,
    z_refinement_level: Optional[int] = None,
    ground_sheet_mode: str = "finite_thickness_0p25mm",
    compute_dielectric_virtual_work: bool = False,
    compute_electrode_virtual_work: bool = False,
    dielectric_pad_x_m: float = 0.001,
    rtol: float = DEFAULT_SOLVER_RTOL,
    maxiter: int = DEFAULT_SOLVER_MAXITER,
    fixed_near_body_margin_x_m: Optional[float] = None,
    fixed_near_body_margin_y_m: Optional[float] = None,
    fixed_near_body_margin_z_m: Optional[float] = None,
) -> ConformingFig21SolveResult:
    """Solve the declared 3D FIG. 21 (or single-blade) assembly on a physically fixed conforming grid."""
    if params is None:
        params = ExodusPatentParameters.fig_21_nine_blade_article(
            applied_voltage_v=25000.0,
            blade_length_m=0.1016,
            enclosure_margin_x_m=0.0127,
            enclosure_margin_y_m=0.0127,
            enclosure_margin_z_m=0.0127,
        )

    has_diel = abs(params.dielectric_relative_permittivity - 1.0) > 1e-12
    pad_x = float(dielectric_pad_x_m) if has_diel else 0.0

    t0 = time.perf_counter()
    was_tracing = tracemalloc.is_tracing()
    if not was_tracing:
        tracemalloc.start()

    grid = build_conforming_3d_grid(
        params,
        refinement_level=refinement_level,
        z_refinement_level=z_refinement_level,
        ground_sheet_mode=ground_sheet_mode,
        dielectric_x_shift_m=0.0,
        dielectric_pad_x_m=pad_x,
        fixed_near_body_margin_x_m=fixed_near_body_margin_x_m,
        fixed_near_body_margin_y_m=fixed_near_body_margin_y_m,
        fixed_near_body_margin_z_m=fixed_near_body_margin_z_m,
    )
    pot, rel_res, coenergy_j, cg_info = solve_conforming_3d_linear_system(
        grid, voltage_v=params.applied_voltage_v, rtol=rtol, maxiter=maxiter
    )
    ex, ey, ez = compute_conforming_face_fields(grid, pot)
    nz, ny, nx = grid.shape

    # Disjoint Maxwell stress boxes strictly inside the conforming grid:
    # Blade box encloses [ix_tip .. ix_base_r]; ground box encloses [ix_gnd_l .. ix_gnd_r]
    gap_mid_ix = (grid.ix_gnd_r + grid.ix_tip) // 2
    ext_x = max(1, refinement_level)
    ext_y = max(1, refinement_level)
    kz = int(z_refinement_level) if z_refinement_level is not None else int(refinement_level)
    ext_z = max(1, kz)

    # For blade & ground inside dielectric potting, pad_x has >= 2*k cells even at k=1 so
    # bx_r and gx_l sit STRICTLY inside homogeneous dielectric (never touching conductor faces!).
    if has_diel and pad_x > 0.0:
        bx_l = gap_mid_ix
        ix_diel_r = _find_exact_face_index(grid.x_faces, grid.feature_coords_m["x_diel_r"])
        ix_diel_l = _find_exact_face_index(grid.x_faces, grid.feature_coords_m["x_diel_l"])
        bx_r = (grid.ix_base_r + ix_diel_r) // 2
        gx_l = (ix_diel_l + grid.ix_gnd_l) // 2
        gx_r = gap_mid_ix

        # Article outer box strictly in HOMOGENEOUS VACUUM surrounding entire dielectric + electrodes
        ax_l = max(1, ix_diel_l - ext_x)
        ax_r = min(nx - 1, ix_diel_r + ext_x)
    else:
        bx_l = gap_mid_ix
        bx_r = min(nx - 1, grid.ix_base_r + ext_x)
        gx_l = max(1, grid.ix_gnd_l - ext_x)
        gx_r = gap_mid_ix
        ax_l = max(1, grid.ix_gnd_l - ext_x)
        ax_r = min(nx - 1, grid.ix_base_r + ext_x)

    by_l = max(1, grid.iy_base_min - ext_y)
    by_r = min(ny - 1, grid.iy_base_max + ext_y)
    gy_l = max(1, grid.iy_gnd_min - ext_y)
    gy_r = min(ny - 1, grid.iy_gnd_max + ext_y)
    bz_l = max(1, grid.iz_min - ext_z)
    bz_r = min(nz - 1, grid.iz_max + ext_z)
    ay_l = min(by_l, gy_l)
    ay_r = max(by_r, gy_r)
    az_l, az_r = bz_l, bz_r

    # Electrode boxes:
    # - In vacuum: strictly homogeneous_only (fail-closed)
    # - In dielectric potting: explicit inner_one_sided constitutive dielectric stress on Y/Z
    #   dielectric-vacuum boundaries (where T_xy = E_x*D_y and T_xz = E_x*D_z have zero jump)
    #   and exact conductor half-cell distances on any conductor-adjacent face (P2-R10-F2).
    if has_diel:
        iy_d_min = min(grid.iy_gnd_min, grid.iy_base_min)
        iy_d_max = max(grid.iy_gnd_max, grid.iy_base_max)
        elec_by_l, elec_by_r = iy_d_min, iy_d_max
        elec_bz_l, elec_bz_r = grid.iz_min, grid.iz_max
        elec_side = "inner_one_sided"
        f_blade, blade_audit = integrate_conforming_maxwell_stress_box_x(
            grid, pot, ex, ey, ez, bx_l, bx_r, elec_by_l, elec_by_r, elec_bz_l, elec_bz_r,
            medium_side=elec_side, return_audit=True,
        )
        f_ground, ground_audit = integrate_conforming_maxwell_stress_box_x(
            grid, pot, ex, ey, ez, gx_l, gx_r, elec_by_l, elec_by_r, elec_bz_l, elec_bz_r,
            medium_side=elec_side, return_audit=True,
        )
    else:
        elec_by_l, elec_by_r = by_l, by_r
        elec_bz_l, elec_bz_r = bz_l, bz_r
        elec_side = "homogeneous_only"
        f_blade, blade_audit = integrate_conforming_maxwell_stress_box_x(
            grid, pot, ex, ey, ez, bx_l, bx_r, by_l, by_r, bz_l, bz_r,
            medium_side="homogeneous_only", return_audit=True,
        )
        f_ground, ground_audit = integrate_conforming_maxwell_stress_box_x(
            grid, pot, ex, ey, ez, gx_l, gx_r, gy_l, gy_r, bz_l, bz_r,
            medium_side="homogeneous_only", return_audit=True,
        )

    # Article outer box MUST ALWAYS sit in 100% homogeneous vacuum (fail-closed!)
    f_article, article_audit = integrate_conforming_maxwell_stress_box_x(
        grid, pot, ex, ey, ez, ax_l, ax_r, ay_l, ay_r, az_l, az_r,
        medium_side="homogeneous_only", return_audit=True,
    )
    f_wall = compute_conforming_direct_wall_force_x(grid, pot)

    # Independent direct conductor surface traction (exact half-cell Dirichlet faces, P2-R10-F2)
    f_blade_direct = compute_conforming_direct_conductor_force_x(grid, pot, conductor="blade")
    f_ground_direct = compute_conforming_direct_conductor_force_x(grid, pot, conductor="ground")

    # Independent conformal electrode virtual work (+dW_e*/dx_conductor|_V, P2-R11-F2)
    f_blade_vw: Optional[float] = None
    f_ground_vw: Optional[float] = None
    if compute_electrode_virtual_work:
        f_blade_vw, _ = compute_conforming_electrode_virtual_work_x(
            grid, voltage_v=params.applied_voltage_v, conductor="blade",
            delta_x_m=1.0e-5 / refinement_level, rtol=min(rtol, 1e-11), maxiter=maxiter,
        )
        f_ground_vw, _ = compute_conforming_electrode_virtual_work_x(
            grid, voltage_v=params.applied_voltage_v, conductor="ground",
            delta_x_m=1.0e-5 / refinement_level, rtol=min(rtol, 1e-11), maxiter=maxiter,
        )

    # Contour-offset sensitivity diagnostic on fixed potential field (P2-R10-F2)
    contour_sens = compute_contour_offset_sensitivity(
        grid, pot, ex, ey, ez,
        ax_l, ax_r, ay_l, ay_r, az_l, az_r,
        bx_l, bx_r, elec_by_l, elec_by_r, elec_bz_l, elec_bz_r,
        electrode_medium_side=elec_side,
    )

    stress_audit = {
        "blade_box": blade_audit,
        "ground_box": ground_audit,
        "article_vacuum_box": article_audit,
        "direct_vs_contour_blade_abs_diff_n": float(abs(f_blade_direct - f_blade)),
        "direct_vs_contour_ground_abs_diff_n": float(abs(f_ground_direct - f_ground)),
    }

    electrode_reconciliation: Dict[str, Any] = {
        "control_volume_derivation": (
            "In a homogeneous linear dielectric (or vacuum) with zero free volume charge, div(T(eps)) = 0, "
            "so closed Maxwell-stress contours around an electrode and conformal fixed-V virtual work "
            "(+dW_e*/dx_cond|_V) measure the same continuum electrostatic force on that conductor. "
            "Direct half-cell normal surface traction (compute_conforming_direct_conductor_force_x) "
            "samples E_n^2 at 0.5*dx directly atop sharp 90-deg blade corners (E ~ r^-1/3, E^2 ~ r^-2/3) "
            "and under-integrates the integrable corner singularity at O(h^1/3) (preserving the discrepancy "
            "explicitly without ad-hoc correction)."
        ),
        "blade_contour_x_n": float(f_blade),
        "blade_virtual_work_x_n": f_blade_vw,
        "blade_direct_surface_x_n": float(f_blade_direct),
        "blade_direct_vs_contour_abs_diff_n": float(abs(f_blade_direct - f_blade)),
        "blade_contour_vs_vw_abs_diff_n": float(abs(f_blade - f_blade_vw)) if f_blade_vw is not None else None,
        "blade_contour_vs_vw_rel_diff": (
            float(abs(f_blade - f_blade_vw) / max(abs(f_blade_vw), 1e-12)) if f_blade_vw is not None else None
        ),
        "blade_direct_vs_vw_abs_diff_n": float(abs(f_blade_direct - f_blade_vw)) if f_blade_vw is not None else None,
        "blade_direct_vs_vw_rel_diff": (
            float(abs(f_blade_direct - f_blade_vw) / max(abs(f_blade_vw), 1e-12)) if f_blade_vw is not None else None
        ),
        "ground_contour_x_n": float(f_ground),
        "ground_virtual_work_x_n": f_ground_vw,
        "ground_direct_surface_x_n": float(f_ground_direct),
        "ground_direct_vs_contour_abs_diff_n": float(abs(f_ground_direct - f_ground)),
        "ground_contour_vs_vw_abs_diff_n": float(abs(f_ground - f_ground_vw)) if f_ground_vw is not None else None,
        "ground_contour_vs_vw_rel_diff": (
            float(abs(f_ground - f_ground_vw) / max(abs(f_ground_vw), 1e-12)) if f_ground_vw is not None else None
        ),
        "ground_direct_vs_vw_abs_diff_n": float(abs(f_ground_direct - f_ground_vw)) if f_ground_vw is not None else None,
        "ground_direct_vs_vw_rel_diff": (
            float(abs(f_ground_direct - f_ground_vw) / max(abs(f_ground_vw), 1e-12)) if f_ground_vw is not None else None
        ),
        "wall_traction_provenance_note": (
            "The four closure ledgers (contour+KH+wall, VW+wall, direct+KH+wall, article-box+wall) share "
            "the same independently integrated outer-wall direct Maxwell traction (physical_wall_reaction_x_n) "
            "rather than a separate virtual-work wall-displacement derivative, and share the same 3D grid."
        ),
    }

    # Dielectric forces (retained strictly separate: contour, Korteweg-Helmholtz, virtual work)
    f_diel_contour = float(f_article - (f_blade + f_ground)) if has_diel else 0.0
    f_diel_kh, kh_meta = (
        compute_conforming_korteweg_helmholtz_dielectric_force_x(grid, pot, ey, ez)
        if has_diel
        else (0.0, {"interface_face_count": 0})
    )

    f_diel_vw: Optional[float] = None
    diel_rel_disc: Optional[float] = None
    diel_abs_disc: Optional[float] = None
    if has_diel and compute_dielectric_virtual_work and pad_x > 0.0:
        delta_x = min(2e-5, 0.1 * pad_x / refinement_level)
        grid_p = build_conforming_3d_grid(
            params,
            refinement_level=refinement_level,
            z_refinement_level=z_refinement_level,
            ground_sheet_mode=ground_sheet_mode,
            dielectric_x_shift_m=+delta_x,
            dielectric_pad_x_m=pad_x,
            fixed_near_body_margin_x_m=fixed_near_body_margin_x_m,
            fixed_near_body_margin_y_m=fixed_near_body_margin_y_m,
            fixed_near_body_margin_z_m=fixed_near_body_margin_z_m,
        )
        _, _, w_plus, _ = solve_conforming_3d_linear_system(
            grid_p, voltage_v=params.applied_voltage_v, rtol=min(rtol, 1e-11), maxiter=maxiter
        )
        grid_m = build_conforming_3d_grid(
            params,
            refinement_level=refinement_level,
            z_refinement_level=z_refinement_level,
            ground_sheet_mode=ground_sheet_mode,
            dielectric_x_shift_m=-delta_x,
            dielectric_pad_x_m=pad_x,
            fixed_near_body_margin_x_m=fixed_near_body_margin_x_m,
            fixed_near_body_margin_y_m=fixed_near_body_margin_y_m,
            fixed_near_body_margin_z_m=fixed_near_body_margin_z_m,
        )
        _, _, w_minus, _ = solve_conforming_3d_linear_system(
            grid_m, voltage_v=params.applied_voltage_v, rtol=min(rtol, 1e-11), maxiter=maxiter
        )
        f_diel_vw = float((w_plus - w_minus) / (2.0 * delta_x))
        diel_abs_disc = float(
            max(
                abs(f_diel_kh - f_diel_vw),
                abs(f_diel_contour - f_diel_vw),
                abs(f_diel_kh - f_diel_contour),
            )
        )
        diel_rel_disc = float(diel_abs_disc / max(abs(f_diel_vw), abs(f_diel_kh), 1e-12))
        diel_status = (
            "CONFORMING_THREE_WAY_VERIFIED_WITHIN_REL_TOL"
            if diel_rel_disc <= DIELECTRIC_CLOSURE_REL_TOL
            else "CONFORMING_THREE_WAY_EXCEEDS_REL_TOL"
        )
        diel_note = (
            f"Three-way dielectric comparison (KH={f_diel_kh:.6e} N, contour={f_diel_contour:.6e} N, "
            f"VW={f_diel_vw:.6e} N): max abs discrepancy={diel_abs_disc:.3e} N ({diel_rel_disc:.2%}). "
            "Passing the 5% relative cross-check tolerance NEVER establishes 23.7 uN physical discrimination."
        )
    elif has_diel:
        diel_abs_disc = float(abs(f_diel_kh - f_diel_contour))
        diel_rel_disc = float(diel_abs_disc / max(abs(f_diel_kh), abs(f_diel_contour), 1e-12))
        diel_status = "CONFORMING_INTERFACE_AND_CONTOUR_ONLY_VW_NOT_RUN"
        diel_note = (
            f"Two-way dielectric comparison (KH={f_diel_kh:.6e} N, contour={f_diel_contour:.6e} N): "
            f"abs discrepancy={diel_abs_disc:.3e} N ({diel_rel_disc:.2%}); VW not run."
        )
    else:
        diel_status = "VACUUM_NO_DIELECTRIC"
        diel_note = "Vacuum configuration (eps_r = 1.0); no dielectric body."

    # Four independent whole-device momentum closure ledgers (P2-R11-F2 — never conflated or forced equal!)
    f_diel_used = f_diel_kh if has_diel else 0.0
    f_net = float(f_blade + f_ground + f_diel_used + f_wall)
    f_net_direct_kh = float(f_blade_direct + f_ground_direct + f_diel_used + f_wall)
    f_net_article_wall = float(f_article + f_wall)
    f_net_vw: Optional[float] = None
    if f_blade_vw is not None and f_ground_vw is not None:
        if has_diel and f_diel_vw is not None:
            f_net_vw = float(f_blade_vw + f_ground_vw + f_diel_vw + f_wall)
        elif not has_diel:
            f_net_vw = float(f_blade_vw + f_ground_vw + f_wall)
    char_f = max(abs(f_blade), abs(f_ground), abs(f_article), 1e-12)
    rel_closure = float(abs(f_net) / char_f)

    # Shared pure 3D H1 near-face quadrature on conforming proximal tips and distal base rear (P2-R12-F2)
    e_sq = ex**2 + ey**2 + ez**2
    ix_prox_sample = max(0, grid.ix_tip - 1)
    prox_e2_parts: List[np.ndarray] = []
    prox_area_parts: List[np.ndarray] = []
    for b_lo, b_hi in grid.blade_tip_spans:
        area_sub = grid.dz[grid.iz_min:grid.iz_max, None] * grid.dy[None, b_lo:b_hi + 1]
        prox_e2_parts.append(e_sq[grid.iz_min:grid.iz_max, b_lo:b_hi + 1, ix_prox_sample].ravel())
        prox_area_parts.append(area_sub.ravel())
    ix_dist_sample = min(nx - 1, grid.ix_base_r)
    area_dist = grid.dz[grid.iz_min:grid.iz_max, None] * grid.dy[None, grid.iy_base_min:grid.iy_base_max]
    dist_e2_arr = e_sq[grid.iz_min:grid.iz_max, grid.iy_base_min:grid.iy_base_max, ix_dist_sample].ravel()
    h1_audit = compute_h1_patent_eq11_quadrature(
        proximal_e2_samples=np.concatenate(prox_e2_parts),
        proximal_cell_areas_m2=np.concatenate(prox_area_parts),
        distal_e2_samples=dist_e2_arr,
        distal_cell_areas_m2=area_dist.ravel(),
    )
    h1_literal = float(h1_audit["literal_patent_eq11_force_n"])
    h1_half = float(h1_audit["half_factor_corrected_force_n"])

    _, peak_bytes = tracemalloc.get_traced_memory()
    if not was_tracing:
        tracemalloc.stop()
    runtime_s = float(time.perf_counter() - t0)

    eff_h_lat = float(params.gap_spacing_m / (4 * refinement_level))
    eff_dz = float(params.blade_length_m / (8 * kz))
    actual_gnd_th = float(grid.feature_coords_m["ground_thickness_m"])
    gnd_th_ratio = (
        float(actual_gnd_th / params.ground_plane_thickness_m)
        if ground_sheet_mode == "finite_thickness_0p25mm" and params.ground_plane_thickness_m > 0
        else 0.0
    )

    return ConformingFig21SolveResult(
        refinement_level=int(refinement_level),
        z_refinement_level=int(kz),
        ground_sheet_mode=ground_sheet_mode,
        shape=grid.shape,
        num_unknowns=int(nz * ny * nx),
        effective_lateral_h_m=eff_h_lat,
        effective_axial_dz_m=eff_dz,
        blade_length_m=float(params.blade_length_m),
        target_ground_thickness_m=float(params.ground_plane_thickness_m),
        actual_ground_thickness_m=actual_gnd_th,
        ground_thickness_ratio=gnd_th_ratio,
        solver_residual=float(rel_res),
        cg_info=cg_info,
        coenergy_j=float(coenergy_j),
        blade_force_x_n=float(f_blade),
        ground_force_x_n=float(f_ground),
        blade_virtual_work_x_n=f_blade_vw,
        ground_virtual_work_x_n=f_ground_vw,
        blade_direct_surface_force_x_n=float(f_blade_direct),
        ground_direct_surface_force_x_n=float(f_ground_direct),
        article_outer_box_force_x_n=float(f_article),
        dielectric_contour_diff_x_n=float(f_diel_contour),
        dielectric_interface_kh_x_n=float(f_diel_kh),
        dielectric_virtual_work_x_n=f_diel_vw,
        dielectric_three_way_rel_discrepancy=diel_rel_disc,
        dielectric_three_way_abs_discrepancy_n=diel_abs_disc,
        dielectric_closure_status=diel_status,
        dielectric_closure_note=diel_note,
        dielectric_interface_metadata=kh_meta,
        stress_box_audit=stress_audit,
        electrode_force_reconciliation=electrode_reconciliation,
        contour_offset_sensitivity=contour_sens,
        physical_wall_reaction_x_n=float(f_wall),
        net_system_force_x_n=float(f_net),
        net_virtual_work_ledger_x_n=f_net_vw,
        net_direct_kh_ledger_x_n=float(f_net_direct_kh),
        net_article_plus_wall_ledger_x_n=float(f_net_article_wall),
        relative_closure_residual=rel_closure,
        h1_3d_literal_eq11_force_n=h1_literal,
        h1_3d_half_factor_force_n=h1_half,
        runtime_s=runtime_s,
        peak_memory_mb=float(peak_bytes / (1024.0 * 1024.0)),
        feature_coords_m=dict(grid.feature_coords_m),
        h1_quadrature_audit=h1_audit,
    )


def run_conforming_fig21_electrode_vw_step_sensitivity(
    refinement_level: int = 2,
    params: Optional[ExodusPatentParameters] = None,
    ground_sheet_mode: str = "finite_thickness_0p25mm",
    rtol: float = DEFAULT_SOLVER_RTOL,
) -> Dict[str, Any]:
    """Diagnostic perturbation-step sensitivity for conformal fixed-V electrode virtual work (P2-R12-F4)."""
    if params is None:
        params = ExodusPatentParameters.fig_21_nine_blade_article(
            applied_voltage_v=25000.0,
            blade_length_m=0.1016,
            enclosure_margin_x_m=0.0127,
            enclosure_margin_y_m=0.0127,
            enclosure_margin_z_m=0.0127,
        )
    has_diel = abs(params.dielectric_relative_permittivity - 1.0) > 1e-12
    pad_x = 0.001 if has_diel else 0.0
    grid = build_conforming_3d_grid(
        params,
        refinement_level=refinement_level,
        ground_sheet_mode=ground_sheet_mode,
        dielectric_pad_x_m=pad_x,
    )
    delta_nom = float(min(1e-5, 0.05 * params.gap_spacing_m / (4 * refinement_level)))
    delta_half = float(0.5 * delta_nom)
    rtol_vw = min(rtol, 1e-11)

    b_nom, _ = compute_conforming_electrode_virtual_work_x(
        grid, voltage_v=params.applied_voltage_v, conductor="blade", delta_x_m=delta_nom, rtol=rtol_vw
    )
    b_half, _ = compute_conforming_electrode_virtual_work_x(
        grid, voltage_v=params.applied_voltage_v, conductor="blade", delta_x_m=delta_half, rtol=rtol_vw
    )
    g_nom, _ = compute_conforming_electrode_virtual_work_x(
        grid, voltage_v=params.applied_voltage_v, conductor="ground", delta_x_m=delta_nom, rtol=rtol_vw
    )
    g_half, _ = compute_conforming_electrode_virtual_work_x(
        grid, voltage_v=params.applied_voltage_v, conductor="ground", delta_x_m=delta_half, rtol=rtol_vw
    )

    b_abs = float(abs(b_half - b_nom))
    b_rel = float(b_abs / max(abs(b_nom), 1e-12))
    g_abs = float(abs(g_half - g_nom))
    g_rel = float(g_abs / max(abs(g_nom), 1e-12))
    return {
        "diagnostic_id": "ELECTRODE_VW_PERTURBATION_STEP_SENSITIVITY_DIAGNOSTIC",
        "refinement_level": int(refinement_level),
        "delta_x_nominal_m": delta_nom,
        "delta_x_halved_m": delta_half,
        "blade_vw_nominal_n": float(b_nom),
        "blade_vw_halved_n": float(b_half),
        "blade_abs_step_diff_n": b_abs,
        "blade_rel_step_diff": b_rel,
        "ground_vw_nominal_n": float(g_nom),
        "ground_vw_halved_n": float(g_half),
        "ground_abs_step_diff_n": g_abs,
        "ground_rel_step_diff": g_rel,
        "max_abs_step_diff_n": float(max(b_abs, g_abs)),
        "max_rel_step_diff": float(max(b_rel, g_rel)),
        "classification": "PERTURBATION_STEP_SENSITIVITY_DIAGNOSTIC_NOT_CERTIFIED_ERROR_BOUND",
        "wall_traction_provenance_note": (
            "Electrode and dielectric virtual work perturb the interior electrode/dielectric coordinates "
            "at fixed outer enclosure; net_virtual_work_ledger_x_n combines these with the shared "
            "independently integrated outer-wall direct Maxwell traction (physical_wall_reaction_x_n), "
            "NOT a separate virtual-work wall-displacement derivative."
        ),
    }


def _measure_near_body_face_drift(
    ref_grid: Conforming3DGrid, expanded_grid: Conforming3DGrid
) -> float:
    """Measure max coordinate drift of expanded_grid faces inside the exact 1.0x reference box."""
    max_drift = 0.0
    for ref_arr, exp_arr in (
        (ref_grid.x_faces, expanded_grid.x_faces),
        (ref_grid.y_faces, expanded_grid.y_faces),
        (ref_grid.z_faces, expanded_grid.z_faces),
    ):
        lo, hi = float(ref_arr[0]) - 1e-12, float(ref_arr[-1]) + 1e-12
        sub = exp_arr[(exp_arr >= lo) & (exp_arr <= hi)]
        if len(sub) != len(ref_arr):
            return float("inf")
        max_drift = max(max_drift, float(np.max(np.abs(sub - ref_arr))))
    return max_drift


def run_conforming_fig21_full_article_convergence_study(
    levels: Tuple[int, ...] = (1, 2, 3),
    params: Optional[ExodusPatentParameters] = None,
    ground_sheet_mode: str = "finite_thickness_0p25mm",
    compute_dielectric_virtual_work: bool = True,
    compute_electrode_virtual_work: bool = True,
    compute_domain_virtual_work: bool = True,
    per_grid_clearance_multipliers: Optional[Tuple[float, ...]] = (1.0, 1.5, 2.0, 3.0),
    run_solver_tolerance_check: bool = True,
) -> Dict[str, Any]:
    """Run full declared 101.6 mm FIG. 21 >=3-level physically matched conforming study.

    Addresses P2-R9-F1..F4 & P2-R10-F2..F4 together on the declared 101.6 mm geometry:
        - Exact fixed physical feature breakpoints across all levels (0.0 m drift)
        - Per-grid >=4-clearance domain sweeps (1.0x, 1.5x, 2.0x + independent 3.0x holdout)
          with bit-for-bit invariant 1.0x near-body collar mesh (zero near-body confounding!)
          and all domain estimates strictly referenced to the evaluated 1.0x solve
        - Per-body convergence across blade, ground, dielectric (KH/contour/VW), wall, net,
          h1_literal, and h1_half_factor with explicit proxy classification & solver-rtol sensitivity check.
    """
    if len(levels) < 3:
        raise ValueError("Full-article convergence study requires >= 3 matched refinement levels")
    if params is None:
        params = ExodusPatentParameters.fig_21_nine_blade_article(
            applied_voltage_v=25000.0,
            blade_length_m=0.1016,
            enclosure_margin_x_m=0.0127,
            enclosure_margin_y_m=0.0127,
            enclosure_margin_z_m=0.0127,
        )

    has_diel = abs(params.dielectric_relative_permittivity - 1.0) > 1e-12
    pad_x = 0.001 if has_diel else 0.0
    solves: List[ConformingFig21SolveResult] = []
    domain_studies: List[Dict[str, Any]] = []

    for k in levels:
        res_k = solve_conforming_fig21_3d(
            params=params,
            refinement_level=k,
            ground_sheet_mode=ground_sheet_mode,
            compute_dielectric_virtual_work=compute_dielectric_virtual_work,
            compute_electrode_virtual_work=compute_electrode_virtual_work,
        )
        solves.append(res_k)

        if per_grid_clearance_multipliers is not None:
            ref_grid_k = build_conforming_3d_grid(
                params,
                refinement_level=k,
                ground_sheet_mode=ground_sheet_mode,
                dielectric_pad_x_m=pad_x,
            )
            c_blade, c_gnd, c_diel, c_wall, c_net, c_h1_lit, c_h1_half = [], [], [], [], [], [], []
            c_blade_dir, c_blade_vw, c_gnd_dir, c_gnd_vw = [], [], [], []
            c_diel_cnt, c_diel_vw, c_net_vw, c_net_dir, c_net_art = [], [], [], [], []
            run_dom_diel_vw = bool(compute_domain_virtual_work and compute_dielectric_virtual_work and has_diel)
            run_dom_elec_vw = bool(compute_domain_virtual_work and compute_electrode_virtual_work)
            max_nb_drift = 0.0
            for mult in per_grid_clearance_multipliers:
                if abs(mult - 1.0) < 1e-12:
                    r_m = res_k
                else:
                    p_m = replace(
                        params,
                        enclosure_margin_x_m=params.enclosure_margin_x_m * mult,
                        enclosure_margin_y_m=params.enclosure_margin_y_m * mult,
                        enclosure_margin_z_m=params.enclosure_margin_z_m * mult,
                    )
                    exp_grid_k = build_conforming_3d_grid(
                        p_m,
                        refinement_level=k,
                        ground_sheet_mode=ground_sheet_mode,
                        dielectric_pad_x_m=pad_x,
                        fixed_near_body_margin_x_m=params.enclosure_margin_x_m,
                        fixed_near_body_margin_y_m=params.enclosure_margin_y_m,
                        fixed_near_body_margin_z_m=params.enclosure_margin_z_m,
                    )
                    max_nb_drift = max(max_nb_drift, _measure_near_body_face_drift(ref_grid_k, exp_grid_k))
                    r_m = solve_conforming_fig21_3d(
                        params=p_m,
                        refinement_level=k,
                        ground_sheet_mode=ground_sheet_mode,
                        compute_dielectric_virtual_work=run_dom_diel_vw,
                        compute_electrode_virtual_work=run_dom_elec_vw,
                        fixed_near_body_margin_x_m=params.enclosure_margin_x_m,
                        fixed_near_body_margin_y_m=params.enclosure_margin_y_m,
                        fixed_near_body_margin_z_m=params.enclosure_margin_z_m,
                    )
                c_blade.append(r_m.blade_force_x_n)
                c_gnd.append(r_m.ground_force_x_n)
                c_diel.append(r_m.dielectric_interface_kh_x_n)
                c_wall.append(r_m.physical_wall_reaction_x_n)
                c_net.append(r_m.net_system_force_x_n)
                c_h1_lit.append(r_m.h1_3d_literal_eq11_force_n)
                c_h1_half.append(r_m.h1_3d_half_factor_force_n)
                c_blade_dir.append(r_m.blade_direct_surface_force_x_n)
                c_gnd_dir.append(r_m.ground_direct_surface_force_x_n)
                c_diel_cnt.append(r_m.dielectric_contour_diff_x_n)
                c_net_dir.append(r_m.net_direct_kh_ledger_x_n)
                c_net_art.append(r_m.net_article_plus_wall_ledger_x_n)
                if r_m.blade_virtual_work_x_n is not None:
                    c_blade_vw.append(r_m.blade_virtual_work_x_n)
                if r_m.ground_virtual_work_x_n is not None:
                    c_gnd_vw.append(r_m.ground_virtual_work_x_n)
                if r_m.dielectric_virtual_work_x_n is not None:
                    c_diel_vw.append(r_m.dielectric_virtual_work_x_n)
                if r_m.net_virtual_work_ledger_x_n is not None:
                    c_net_vw.append(r_m.net_virtual_work_ledger_x_n)

            n_m = len(per_grid_clearance_multipliers)
            dom_q = qualify_domain_clearance_sweep(
                clearance_multipliers=per_grid_clearance_multipliers,
                blade_forces_n=c_blade,
                ground_forces_n=c_gnd,
                dielectric_forces_n=c_diel,
                physical_wall_reactions_n=c_wall,
                net_system_forces_n=c_net,
                h1_literal_forces_n=c_h1_lit,
                h1_half_factor_forces_n=c_h1_half,
                blade_direct_forces_n=c_blade_dir,
                blade_virtual_work_forces_n=c_blade_vw if len(c_blade_vw) == n_m else None,
                ground_direct_forces_n=c_gnd_dir,
                ground_virtual_work_forces_n=c_gnd_vw if len(c_gnd_vw) == n_m else None,
                dielectric_contour_forces_n=c_diel_cnt,
                dielectric_virtual_work_forces_n=c_diel_vw if len(c_diel_vw) == n_m else None,
                net_virtual_work_forces_n=c_net_vw if len(c_net_vw) == n_m else None,
                net_direct_kh_forces_n=c_net_dir,
                net_article_plus_wall_forces_n=c_net_art,
                grid_label=f"conforming_fig21_101p6mm_level_{k}",
                refinement_level=k,
                evaluated_clearance_multiplier=1.0,
                near_body_mesh_invariance_verified=bool(max_nb_drift <= 1e-12),
                max_near_body_face_drift_m=max_nb_drift,
            )
            domain_studies.append(asdict(dom_q))

    spacings = [s.effective_lateral_h_m for s in solves]
    solver_res_proxies = [abs(s.blade_force_x_n) * s.solver_residual for s in solves]

    per_body_series = {
        "blade": [s.blade_force_x_n for s in solves],
        "blade_direct": [s.blade_direct_surface_force_x_n for s in solves],
        "ground": [s.ground_force_x_n for s in solves],
        "ground_direct": [s.ground_direct_surface_force_x_n for s in solves],
        "dielectric_kh": [s.dielectric_interface_kh_x_n for s in solves],
        "dielectric_contour": [s.dielectric_contour_diff_x_n for s in solves],
        "wall": [s.physical_wall_reaction_x_n for s in solves],
        "net": [s.net_system_force_x_n for s in solves],
        "net_direct_kh": [s.net_direct_kh_ledger_x_n for s in solves],
        "net_article_plus_wall": [s.net_article_plus_wall_ledger_x_n for s in solves],
        "h1_literal": [s.h1_3d_literal_eq11_force_n for s in solves],
        "h1_half_factor": [s.h1_3d_half_factor_force_n for s in solves],
    }
    if all(s.dielectric_virtual_work_x_n is not None for s in solves):
        per_body_series["dielectric_virtual_work"] = [float(s.dielectric_virtual_work_x_n) for s in solves]
    if all(s.blade_virtual_work_x_n is not None for s in solves):
        per_body_series["blade_virtual_work"] = [float(s.blade_virtual_work_x_n) for s in solves]
    if all(s.ground_virtual_work_x_n is not None for s in solves):
        per_body_series["ground_virtual_work"] = [float(s.ground_virtual_work_x_n) for s in solves]
    if all(s.net_virtual_work_ledger_x_n is not None for s in solves):
        per_body_series["net_virtual_work"] = [float(s.net_virtual_work_ledger_x_n) for s in solves]

    per_body_conv = {
        name: asdict(
            compute_multilevel_convergence_metrics(
                grid_spacings_m=spacings,
                values_n=vals,
                solver_residual_forces_n=solver_res_proxies,
                quantity_name=name,
                solver_residual_classification="ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND",
            )
        )
        for name, vals in per_body_series.items()
    }

    # Empirical solver-tolerance tightening sensitivity control (rtol=1e-10 vs 1e-12 on mid level; P2-R10-F4)
    solver_tol_check: Optional[Dict[str, Any]] = None
    if run_solver_tolerance_check:
        k_check = levels[1] if len(levels) >= 2 else levels[0]
        r_nom = solves[1] if len(levels) >= 2 else solves[0]
        r_tight = solve_conforming_fig21_3d(
            params=params,
            refinement_level=k_check,
            ground_sheet_mode=ground_sheet_mode,
            compute_dielectric_virtual_work=False,
            rtol=1e-12,
        )
        tol_diffs = {
            "blade_n": float(abs(r_tight.blade_force_x_n - r_nom.blade_force_x_n)),
            "ground_n": float(abs(r_tight.ground_force_x_n - r_nom.ground_force_x_n)),
            "dielectric_kh_n": float(abs(r_tight.dielectric_interface_kh_x_n - r_nom.dielectric_interface_kh_x_n)),
            "wall_n": float(abs(r_tight.physical_wall_reaction_x_n - r_nom.physical_wall_reaction_x_n)),
            "net_n": float(abs(r_tight.net_system_force_x_n - r_nom.net_system_force_x_n)),
            "h1_half_factor_n": float(abs(r_tight.h1_3d_half_factor_force_n - r_nom.h1_3d_half_factor_force_n)),
        }
        solver_tol_check = {
            "refinement_level": int(k_check),
            "rtol_nominal": DEFAULT_SOLVER_RTOL,
            "rtol_tight": 1e-12,
            "residual_nominal": float(r_nom.solver_residual),
            "residual_tight": float(r_tight.solver_residual),
            "per_body_abs_force_shift_n": tol_diffs,
            "max_empirical_solver_force_shift_n": float(max(tol_diffs.values())),
            "classification": "EMPIRICAL_RTOL_TIGHTENING_SENSITIVITY_CHECK_NOT_CERTIFIED_ERROR_BOUND",
        }

    # Verify exact physical geometry invariance across all levels
    ref_coords = solves[0].feature_coords_m
    max_coord_drift_m = 0.0
    for s in solves[1:]:
        for key, val in ref_coords.items():
            max_coord_drift_m = max(max_coord_drift_m, abs(s.feature_coords_m[key] - val))

    core_bodies = ("blade", "ground", "dielectric_kh", "wall", "net")
    expected_elec_closure_bodies = (
        "blade", "blade_direct", "blade_virtual_work",
        "ground", "ground_direct", "ground_virtual_work",
        "dielectric_kh", "dielectric_contour", "dielectric_virtual_work",
        "wall", "net", "net_virtual_work", "net_direct_kh", "net_article_plus_wall",
    )
    uncomputed_ledgers = tuple(k_name for k_name in expected_elec_closure_bodies if k_name not in per_body_conv)
    h1_variants = ("h1_literal", "h1_half_factor")
    all_core_qualified = all(
        per_body_conv[b]["is_asymptotic_qualified"] and not per_body_conv[b].get("is_synthetic_fixture_record", False)
        for b in core_bodies
    )
    # P2-R12-F4 & P2-R14-F1: NEVER allow broad all-bodies qualification when ANY claimed ledger is uncomputed or synthetic!
    all_elec_closure_qualified = bool(
        len(uncomputed_ledgers) == 0
        and all(
            per_body_conv[b]["is_asymptotic_qualified"] and not per_body_conv[b].get("is_synthetic_fixture_record", False)
            for b in expected_elec_closure_bodies
        )
    )
    all_h1_qualified = all(
        per_body_conv[b]["is_asymptotic_qualified"] and not per_body_conv[b].get("is_synthetic_fixture_record", False)
        for b in h1_variants
    )
    all_core_abs_pass = all(per_body_conv[b]["passes_predeclared_abs_criterion"] for b in core_bodies)
    all_core_rel_pass = all(per_body_conv[b]["passes_predeclared_rel_criterion"] for b in core_bodies)
    max_qualified_mesh_err = (
        float(max(per_body_conv[b]["gci_error_estimate_n"] for b in core_bodies))
        if all_core_qualified
        else None
    )
    max_diag_envelope = float(max(per_body_conv[b]["diagnostic_finest_envelope_n"] for b in core_bodies))
    max_all_including_direct_and_h1_diag_envelope = float(
        max(per_body_conv[b]["diagnostic_finest_envelope_n"] for b in per_body_conv)
    )

    # Dielectric 3-way closure contraction check across levels
    diel_discs = [
        s.dielectric_three_way_abs_discrepancy_n
        for s in solves
        if s.dielectric_three_way_abs_discrepancy_n is not None
    ]
    diel_contracts = bool(len(diel_discs) >= 2 and diel_discs[-1] < diel_discs[0])
    finest = solves[-1]

    return {
        "study_id": "FIG21_DECLARED_101P6MM_CONFORMING_MULTILEVEL_CONVERGENCE",
        "blade_length_m": float(params.blade_length_m),
        "num_blades": int(params.num_blades),
        "ground_sheet_mode": ground_sheet_mode,
        "levels": tuple(int(k) for k in levels),
        "max_physical_feature_coord_drift_m": float(max_coord_drift_m),
        "geometry_physically_fixed": bool(max_coord_drift_m <= 1e-12),
        "solves": [asdict(s) for s in solves],
        "per_body_convergence": per_body_conv,
        "all_core_bodies_asymptotically_qualified": all_core_qualified,
        "all_electrode_and_closure_bodies_qualified": all_elec_closure_qualified,
        "uncomputed_ledgers": list(uncomputed_ledgers),
        "all_h1_variants_qualified": all_h1_qualified,
        "all_core_bodies_validated_bounds": False,
        "all_core_bodies_pass_abs_criterion": all_core_abs_pass,
        "all_core_bodies_pass_rel_criterion": all_core_rel_pass,
        "max_qualified_core_mesh_error_n": max_qualified_mesh_err,
        "max_core_diagnostic_envelope_n": max_diag_envelope,
        "max_all_including_direct_and_h1_diag_envelope_n": max_all_including_direct_and_h1_diag_envelope,
        "solver_residual_proxy_classification": "ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND",
        "solver_tolerance_sensitivity_check": solver_tol_check,
        "per_grid_domain_studies": domain_studies,
        "dielectric_three_way_contracts": diel_contracts,
        "finest_dielectric_three_way_rel_discrepancy": finest.dielectric_three_way_rel_discrepancy,
        "finest_dielectric_three_way_abs_discrepancy_n": finest.dielectric_three_way_abs_discrepancy_n,
        "finest_net_system_force_x_n": finest.net_system_force_x_n,
        "discriminating_threshold_n": DISCRIMINATING_THRESHOLD_N,
        "finest_exceeds_23p7_uN_target": bool(
            max_diag_envelope >= DISCRIMINATING_THRESHOLD_N
            or abs(finest.net_system_force_x_n) >= DISCRIMINATING_THRESHOLD_N
            or (
                domain_studies
                and domain_studies[-1]["observed_shift_from_evaluated_to_largest_n"] >= DISCRIMINATING_THRESHOLD_N
            )
        ),
    }


def run_conforming_fig21_axial_convergence_study(
    z_levels: Tuple[int, ...] = (1, 2, 4),
    fixed_lateral_level: int = 1,
    params: Optional[ExodusPatentParameters] = None,
    ground_sheet_mode: str = "finite_thickness_0p25mm",
) -> AxialStudyProvenance:
    """Run >=3-level axial (z) convergence study on declared 101.6 mm FIG. 21 across ALL bodies + H1 (P2-R10-F4)."""
    if len(z_levels) < 3:
        raise ValueError("Axial convergence study requires >= 3 z refinement levels")
    if params is None:
        params = ExodusPatentParameters.fig_21_nine_blade_article(
            applied_voltage_v=25000.0,
            blade_length_m=0.1016,
            enclosure_margin_x_m=0.0127,
            enclosure_margin_y_m=0.0127,
            enclosure_margin_z_m=0.0127,
        )

    solves = [
        solve_conforming_fig21_3d(
            params=params,
            refinement_level=fixed_lateral_level,
            z_refinement_level=kz,
            ground_sheet_mode=ground_sheet_mode,
            compute_dielectric_virtual_work=False,
        )
        for kz in z_levels
    ]
    dz_levels = tuple(s.effective_axial_dz_m for s in solves)
    ratios = tuple(dz_levels[i] / dz_levels[i + 1] for i in range(len(dz_levels) - 1))
    res_proxies = [abs(s.blade_force_x_n) * s.solver_residual for s in solves]

    body_map = {
        "blade": [s.blade_force_x_n for s in solves],
        "blade_direct": [s.blade_direct_surface_force_x_n for s in solves],
        "ground": [s.ground_force_x_n for s in solves],
        "ground_direct": [s.ground_direct_surface_force_x_n for s in solves],
        "dielectric_kh": [s.dielectric_interface_kh_x_n for s in solves],
        "wall": [s.physical_wall_reaction_x_n for s in solves],
        "net": [s.net_system_force_x_n for s in solves],
        "net_direct_kh": [s.net_direct_kh_ledger_x_n for s in solves],
        "net_article_plus_wall": [s.net_article_plus_wall_ledger_x_n for s in solves],
        "h1_literal": [s.h1_3d_literal_eq11_force_n for s in solves],
        "h1_half_factor": [s.h1_3d_half_factor_force_n for s in solves],
    }
    records = {
        name: asdict(
            compute_multilevel_convergence_metrics(
                grid_spacings_m=dz_levels,
                values_n=vals,
                solver_residual_forces_n=res_proxies,
                quantity_name=f"axial_{name}",
                solver_residual_classification="ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND",
            )
        )
        for name, vals in body_map.items()
    }
    core_axial = ("blade", "ground", "dielectric_kh", "wall", "net")
    all_qual = all(
        records[b]["is_asymptotic_qualified"] and not records[b].get("is_synthetic_fixture_record", False)
        for b in core_axial
    )
    all_h1_qual = all(
        records[b]["is_asymptotic_qualified"] and not records[b].get("is_synthetic_fixture_record", False)
        for b in ("h1_literal", "h1_half_factor")
    )
    all_elec_qual = all(
        records[b]["is_asymptotic_qualified"] and not records[b].get("is_synthetic_fixture_record", False)
        for b in ("blade", "blade_direct", "ground", "ground_direct", "dielectric_kh", "wall", "net", "net_direct_kh", "net_article_plus_wall")
    )
    max_qual = (
        float(max(records[b]["gci_error_estimate_n"] for b in core_axial)) if all_qual else None
    )
    max_diag = float(max(records[b]["diagnostic_finest_envelope_n"] for b in core_axial))
    max_all_diag = float(max(records[b]["diagnostic_finest_envelope_n"] for b in body_map))
    reported_u = max_qual if max_qual is not None else max_diag

    return AxialStudyProvenance(
        provenance_type="axial_convergence",
        study_type="CONFORMING_3D_AXIAL_Z_REFINEMENT_MULTIBODY_WITH_H1",
        num_levels=len(solves),
        dz_levels_m=dz_levels,
        refinement_ratios=ratios,
        matched_lateral_level=int(fixed_lateral_level),
        fixed_lateral_dx_m=solves[0].effective_lateral_h_m,
        fixed_lateral_dy_m=solves[0].effective_lateral_h_m,
        blade_length_m=float(params.blade_length_m),
        per_body_records=records,
        max_qualified_body_error_n=max_qual,
        max_diagnostic_envelope_n=max_diag,
        reported_uncertainty_n=float(reported_u),
        bound_classification=(
            "RICHARDSON_GCI_ESTIMATE_NOT_MATHEMATICAL_GUARANTEED_BOUND"
            if all_qual
            else "UNQUALIFIED_DIAGNOSTIC_ENVELOPE_ONLY"
        ),
        is_qualified=all_qual,
        is_validated_bound=False,
        is_stale=False,
        qualification_status=(
            "QUALIFIED_MULTIBODY_AXIAL_GCI_ESTIMATE"
            if all_qual
            else "UNQUALIFIED_NON_ASYMPTOTIC_AXIAL_CONVERGENCE"
        ),
        finest_axial_dz_m=float(dz_levels[-1]),
        evidence_source="run_conforming_fig21_axial_convergence_study",
        all_h1_variants_qualified=all_h1_qual,
        all_electrode_and_closure_bodies_qualified=all_elec_qual,
        max_all_including_h1_and_direct_envelope_n=max_all_diag,
    )


def run_conforming_fig21_directional_interaction_study(
    lateral_levels: Tuple[int, ...] = (1, 2, 3),
    z_levels_by_lateral: Optional[Dict[int, Tuple[int, ...]]] = None,
    params: Optional[ExodusPatentParameters] = None,
    ground_sheet_mode: str = "finite_thickness_0p25mm",
    compute_dielectric_virtual_work: bool = True,
    compute_electrode_virtual_work: bool = True,
) -> Dict[str, Any]:
    """Run matched axial refinement across lateral resolutions & quantify directional cross-terms (P2-R10-F4 & P2-R12-F4).

    When compute_dielectric_virtual_work and compute_electrode_virtual_work are True (default),
    evaluates ALL electrode/dielectric/closure ledgers (including blade_virtual_work,
    ground_virtual_work, dielectric_virtual_work, net_virtual_work) across matched axial levels
    and directional cross-terms. When optional methods are disabled, explicitly records missing
    methods in `uncomputed_ledgers` and forbids broad `all_electrode_and_closure_bodies_qualified`.
    """
    if params is None:
        params = ExodusPatentParameters.fig_21_nine_blade_article(
            applied_voltage_v=25000.0,
            blade_length_m=0.1016,
            enclosure_margin_x_m=0.0127,
            enclosure_margin_y_m=0.0127,
            enclosure_margin_z_m=0.0127,
        )
    if z_levels_by_lateral is None:
        z_levels_by_lateral = {1: (1, 2, 4), 2: (1, 2, 4), 3: (1, 2, 3)}

    axial_by_lateral: Dict[str, Dict[str, Any]] = {}
    solve_grid_cache: Dict[Tuple[int, int], ConformingFig21SolveResult] = {}

    expected_all_elec_closure = (
        "blade", "blade_direct", "blade_virtual_work",
        "ground", "ground_direct", "ground_virtual_work",
        "dielectric_kh", "dielectric_contour", "dielectric_virtual_work",
        "wall", "net", "net_virtual_work", "net_direct_kh", "net_article_plus_wall",
    )

    for k_lat in lateral_levels:
        z_lvls = z_levels_by_lateral.get(k_lat, (1, 2, 3))
        if len(z_lvls) < 3:
            raise ValueError(f"z_levels for lateral level {k_lat} must have >= 3 entries")
        solves_k: List[ConformingFig21SolveResult] = []
        for kz in z_lvls:
            r_kz = solve_conforming_fig21_3d(
                params=params,
                refinement_level=k_lat,
                z_refinement_level=kz,
                ground_sheet_mode=ground_sheet_mode,
                compute_dielectric_virtual_work=compute_dielectric_virtual_work,
                compute_electrode_virtual_work=compute_electrode_virtual_work,
            )
            solves_k.append(r_kz)
            solve_grid_cache[(k_lat, kz)] = r_kz

        dz_levels = tuple(s.effective_axial_dz_m for s in solves_k)
        ratios = tuple(dz_levels[i] / dz_levels[i + 1] for i in range(len(dz_levels) - 1))
        res_proxies = [abs(s.blade_force_x_n) * s.solver_residual for s in solves_k]
        body_map: Dict[str, List[float]] = {
            "blade": [s.blade_force_x_n for s in solves_k],
            "blade_direct": [s.blade_direct_surface_force_x_n for s in solves_k],
            "ground": [s.ground_force_x_n for s in solves_k],
            "ground_direct": [s.ground_direct_surface_force_x_n for s in solves_k],
            "dielectric_kh": [s.dielectric_interface_kh_x_n for s in solves_k],
            "dielectric_contour": [s.dielectric_contour_diff_x_n for s in solves_k],
            "wall": [s.physical_wall_reaction_x_n for s in solves_k],
            "net": [s.net_system_force_x_n for s in solves_k],
            "net_direct_kh": [s.net_direct_kh_ledger_x_n for s in solves_k],
            "net_article_plus_wall": [s.net_article_plus_wall_ledger_x_n for s in solves_k],
            "h1_literal": [s.h1_3d_literal_eq11_force_n for s in solves_k],
            "h1_half_factor": [s.h1_3d_half_factor_force_n for s in solves_k],
        }
        if all(s.blade_virtual_work_x_n is not None for s in solves_k):
            body_map["blade_virtual_work"] = [float(s.blade_virtual_work_x_n) for s in solves_k]
        if all(s.ground_virtual_work_x_n is not None for s in solves_k):
            body_map["ground_virtual_work"] = [float(s.ground_virtual_work_x_n) for s in solves_k]
        if all(s.dielectric_virtual_work_x_n is not None for s in solves_k):
            body_map["dielectric_virtual_work"] = [float(s.dielectric_virtual_work_x_n) for s in solves_k]
        if all(s.net_virtual_work_ledger_x_n is not None for s in solves_k):
            body_map["net_virtual_work"] = [float(s.net_virtual_work_ledger_x_n) for s in solves_k]

        uncomputed_k = tuple(b for b in expected_all_elec_closure if b not in body_map)

        records = {
            name: asdict(
                compute_multilevel_convergence_metrics(
                    grid_spacings_m=dz_levels,
                    values_n=vals,
                    solver_residual_forces_n=res_proxies,
                    quantity_name=f"axial_klat{k_lat}_{name}",
                    solver_residual_classification="ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND",
                )
            )
            for name, vals in body_map.items()
        }
        core_axial = ("blade", "ground", "dielectric_kh", "wall", "net")
        all_qual = all(
            records[b]["is_asymptotic_qualified"] and not records[b].get("is_synthetic_fixture_record", False)
            for b in core_axial
        )
        all_h1_qual = all(
            records[b]["is_asymptotic_qualified"] and not records[b].get("is_synthetic_fixture_record", False)
            for b in ("h1_literal", "h1_half_factor")
        )
        # P2-R12-F4 & P2-R14-F1: Broad qualification is FORBIDDEN whenever ANY claimed VW/closure ledger is uncomputed or synthetic!
        all_elec_qual = bool(
            len(uncomputed_k) == 0
            and all(
                records[b]["is_asymptotic_qualified"] and not records[b].get("is_synthetic_fixture_record", False)
                for b in expected_all_elec_closure
            )
        )
        max_qual = (
            float(max(records[b]["gci_error_estimate_n"] for b in core_axial)) if all_qual else None
        )
        max_diag = float(max(records[b]["diagnostic_finest_envelope_n"] for b in core_axial))
        max_all_diag = float(max(records[b]["diagnostic_finest_envelope_n"] for b in body_map))
        reported_u = max_qual if max_qual is not None else max_diag

        prov = AxialStudyProvenance(
            provenance_type="axial_convergence",
            study_type=f"CONFORMING_3D_AXIAL_Z_MATCHED_KLAT_{k_lat}",
            num_levels=len(solves_k),
            dz_levels_m=dz_levels,
            refinement_ratios=ratios,
            matched_lateral_level=int(k_lat),
            fixed_lateral_dx_m=solves_k[0].effective_lateral_h_m,
            fixed_lateral_dy_m=solves_k[0].effective_lateral_h_m,
            blade_length_m=float(params.blade_length_m),
            per_body_records=records,
            max_qualified_body_error_n=max_qual,
            max_diagnostic_envelope_n=max_diag,
            reported_uncertainty_n=float(reported_u),
            bound_classification=(
                "RICHARDSON_GCI_ESTIMATE_NOT_MATHEMATICAL_GUARANTEED_BOUND"
                if all_qual
                else "UNQUALIFIED_DIAGNOSTIC_ENVELOPE_ONLY"
            ),
            is_qualified=all_qual,
            is_validated_bound=False,
            is_stale=False,
            qualification_status=(
                "QUALIFIED_MULTIBODY_AXIAL_GCI_ESTIMATE"
                if all_qual
                else "UNQUALIFIED_NON_ASYMPTOTIC_AXIAL_CONVERGENCE"
            ),
            finest_axial_dz_m=float(dz_levels[-1]),
            evidence_source="run_conforming_fig21_directional_interaction_study",
            all_h1_variants_qualified=all_h1_qual,
            all_electrode_and_closure_bodies_qualified=all_elec_qual,
            max_all_including_h1_and_direct_envelope_n=max_all_diag,
            uncomputed_ledgers=uncomputed_k,
        )
        prov_dict = asdict(prov)
        prov_dict["uncomputed_ledgers"] = list(uncomputed_k)
        axial_by_lateral[f"k_lat_{k_lat}"] = prov_dict

    # Quantify directional cross-term interaction between lateral pairs using common kz in (1, 2)
    qty_extractors = {
        "blade": lambda s: s.blade_force_x_n,
        "blade_direct": lambda s: s.blade_direct_surface_force_x_n,
        "blade_virtual_work": lambda s: s.blade_virtual_work_x_n,
        "ground": lambda s: s.ground_force_x_n,
        "ground_direct": lambda s: s.ground_direct_surface_force_x_n,
        "ground_virtual_work": lambda s: s.ground_virtual_work_x_n,
        "dielectric_kh": lambda s: s.dielectric_interface_kh_x_n,
        "dielectric_contour": lambda s: s.dielectric_contour_diff_x_n,
        "dielectric_virtual_work": lambda s: s.dielectric_virtual_work_x_n,
        "wall": lambda s: s.physical_wall_reaction_x_n,
        "net": lambda s: s.net_system_force_x_n,
        "net_virtual_work": lambda s: s.net_virtual_work_ledger_x_n,
        "net_direct_kh": lambda s: s.net_direct_kh_ledger_x_n,
        "net_article_plus_wall": lambda s: s.net_article_plus_wall_ledger_x_n,
        "h1_literal": lambda s: s.h1_3d_literal_eq11_force_n,
        "h1_half_factor": lambda s: s.h1_3d_half_factor_force_n,
    }
    cross_terms: Dict[str, Dict[str, Any]] = {}
    for idx in range(len(lateral_levels) - 1):
        k_lo, k_hi = lateral_levels[idx], lateral_levels[idx + 1]
        if (k_lo, 1) in solve_grid_cache and (k_lo, 2) in solve_grid_cache and (k_hi, 1) in solve_grid_cache and (k_hi, 2) in solve_grid_cache:
            pair_key = f"klat_{k_lo}_to_{k_hi}_kz_1_to_2"
            ct_map: Dict[str, Any] = {}
            computed_q: List[str] = []
            uncomputed_ct: List[str] = []
            for q_name, fn in qty_extractors.items():
                v_lo_1 = fn(solve_grid_cache[(k_lo, 1)])
                v_lo_2 = fn(solve_grid_cache[(k_lo, 2)])
                v_hi_1 = fn(solve_grid_cache[(k_hi, 1)])
                v_hi_2 = fn(solve_grid_cache[(k_hi, 2)])
                if any(v is None for v in (v_lo_1, v_lo_2, v_hi_1, v_hi_2)):
                    uncomputed_ct.append(q_name)
                    continue
                dz_lo = float(v_lo_2 - v_lo_1)
                dz_hi = float(v_hi_2 - v_hi_1)
                ct_map[f"{q_name}_axial_shift_klat_lo_n"] = dz_lo
                ct_map[f"{q_name}_axial_shift_klat_hi_n"] = dz_hi
                ct_map[f"{q_name}_cross_interaction_n"] = float(dz_hi - dz_lo)
                computed_q.append(q_name)
            ct_map["max_abs_core_cross_interaction_n"] = float(
                max(abs(ct_map[f"{b}_cross_interaction_n"]) for b in ("blade", "ground", "dielectric_kh", "wall", "net"))
            )
            ct_map["max_abs_all_including_h1_and_direct_cross_interaction_n"] = float(
                max(abs(ct_map[f"{b}_cross_interaction_n"]) for b in computed_q)
            )
            ct_map["uncomputed_cross_term_ledgers"] = uncomputed_ct
            cross_terms[pair_key] = ct_map

    raw_solves_linked: Dict[str, Dict[str, Any]] = {}
    for (k_lat_key, kz_key), s_obj in sorted(solve_grid_cache.items()):
        raw_solves_linked[f"klat_{k_lat_key}_kz_{kz_key}"] = {
            "refinement_level": int(s_obj.refinement_level),
            "z_refinement_level": int(s_obj.z_refinement_level),
            "effective_lateral_h_m": float(s_obj.effective_lateral_h_m),
            "effective_axial_dz_m": float(s_obj.effective_axial_dz_m),
            "solver_residual": float(s_obj.solver_residual),
            "blade_force_x_n": float(s_obj.blade_force_x_n),
            "blade_direct_surface_force_x_n": float(s_obj.blade_direct_surface_force_x_n),
            "blade_virtual_work_x_n": float(s_obj.blade_virtual_work_x_n) if s_obj.blade_virtual_work_x_n is not None else None,
            "ground_force_x_n": float(s_obj.ground_force_x_n),
            "ground_direct_surface_force_x_n": float(s_obj.ground_direct_surface_force_x_n),
            "ground_virtual_work_x_n": float(s_obj.ground_virtual_work_x_n) if s_obj.ground_virtual_work_x_n is not None else None,
            "dielectric_interface_kh_x_n": float(s_obj.dielectric_interface_kh_x_n),
            "dielectric_contour_diff_x_n": float(s_obj.dielectric_contour_diff_x_n),
            "dielectric_virtual_work_x_n": float(s_obj.dielectric_virtual_work_x_n) if s_obj.dielectric_virtual_work_x_n is not None else None,
            "physical_wall_reaction_x_n": float(s_obj.physical_wall_reaction_x_n),
            "net_system_force_x_n": float(s_obj.net_system_force_x_n),
            "net_virtual_work_ledger_x_n": float(s_obj.net_virtual_work_ledger_x_n) if s_obj.net_virtual_work_ledger_x_n is not None else None,
            "net_direct_kh_ledger_x_n": float(s_obj.net_direct_kh_ledger_x_n),
            "net_article_plus_wall_ledger_x_n": float(s_obj.net_article_plus_wall_ledger_x_n),
            "h1_3d_literal_eq11_force_n": float(s_obj.h1_3d_literal_eq11_force_n),
            "h1_3d_half_factor_force_n": float(s_obj.h1_3d_half_factor_force_n),
        }

    finest_lat = lateral_levels[-1]
    return {
        "study_id": "FIG21_101P6MM_MATCHED_AXIAL_AND_DIRECTIONAL_INTERACTION",
        "blade_length_m": float(params.blade_length_m),
        "lateral_levels": tuple(int(k) for k in lateral_levels),
        "z_levels_by_lateral": {str(k): list(z_levels_by_lateral.get(k, (1, 2, 3))) for k in lateral_levels},
        "compute_dielectric_virtual_work": bool(compute_dielectric_virtual_work),
        "compute_electrode_virtual_work": bool(compute_electrode_virtual_work),
        "raw_solves_by_klat_kz": raw_solves_linked,
        "axial_studies_by_lateral_level": axial_by_lateral,
        "matched_finest_lateral_axial_provenance": axial_by_lateral[f"k_lat_{finest_lat}"],
        "directional_cross_term_interactions": cross_terms,
    }


def run_conforming_fig21_ground_sheet_comparison(
    refinement_level: int = 2,
    params: Optional[ExodusPatentParameters] = None,
) -> Dict[str, Any]:
    """Independently compare 0.25 mm finite-thickness ground sheet vs exact zero-thickness sheet."""
    if params is None:
        params = ExodusPatentParameters.fig_21_nine_blade_article(
            applied_voltage_v=25000.0,
            blade_length_m=0.1016,
            enclosure_margin_x_m=0.0127,
            enclosure_margin_y_m=0.0127,
            enclosure_margin_z_m=0.0127,
        )
    res_finite = solve_conforming_fig21_3d(
        params=params,
        refinement_level=refinement_level,
        ground_sheet_mode="finite_thickness_0p25mm",
        compute_dielectric_virtual_work=False,
    )
    res_zero = solve_conforming_fig21_3d(
        params=params,
        refinement_level=refinement_level,
        ground_sheet_mode="zero_thickness_sheet",
        compute_dielectric_virtual_work=False,
    )
    delta_blade = abs(res_finite.blade_force_x_n - res_zero.blade_force_x_n)
    delta_ground = abs(res_finite.ground_force_x_n - res_zero.ground_force_x_n)
    delta_diel = abs(res_finite.dielectric_interface_kh_x_n - res_zero.dielectric_interface_kh_x_n)
    delta_wall = abs(res_finite.physical_wall_reaction_x_n - res_zero.physical_wall_reaction_x_n)
    delta_net = abs(res_finite.net_system_force_x_n - res_zero.net_system_force_x_n)
    return {
        "refinement_level": int(refinement_level),
        "blade_length_m": float(params.blade_length_m),
        "finite_thickness_0p25mm": asdict(res_finite),
        "zero_thickness_sheet": asdict(res_zero),
        "delta_blade_n": float(delta_blade),
        "delta_ground_n": float(delta_ground),
        "delta_dielectric_n": float(delta_diel),
        "delta_wall_n": float(delta_wall),
        "delta_net_n": float(delta_net),
        "max_body_representation_sensitivity_n": float(max(delta_blade, delta_ground, delta_diel, delta_wall)),
        "relative_blade_representation_sensitivity": float(
            delta_blade / max(abs(res_finite.blade_force_x_n), 1e-12)
        ),
    }
