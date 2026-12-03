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

import math
import time
import tracemalloc
from dataclasses import asdict, dataclass, field, replace
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

from exodus_patent_geometry import EPSILON_0, ExodusPatentParameters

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
    qualification_status: str
    error_estimate_classification: str
    notes: str


@dataclass(frozen=True)
class AxialStudyProvenance:
    """Auditable provenance record for a >=3-level axial (z) convergence study."""

    study_type: str
    num_levels: int
    dz_levels_m: Tuple[float, ...]
    refinement_ratios: Tuple[float, ...]
    fixed_lateral_dx_m: float
    fixed_lateral_dy_m: float
    blade_length_m: float
    per_body_records: Dict[str, Dict[str, Any]]
    max_qualified_body_error_n: Optional[float]
    max_diagnostic_envelope_n: float
    is_qualified: bool
    qualification_status: str


@dataclass(frozen=True)
class DomainClearanceQualificationResult:
    """Per-grid >=3-clearance domain sensitivity & truncation qualification (P2-R9-F2)."""

    grid_label: str
    refinement_level: int
    clearance_multipliers: Tuple[float, ...]
    blade_forces_n: Tuple[float, ...]
    ground_forces_n: Tuple[float, ...]
    dielectric_forces_n: Tuple[float, ...]
    physical_wall_reactions_n: Tuple[float, ...]
    net_system_forces_n: Tuple[float, ...]
    step_differences_blade_n: Tuple[float, ...]
    step_differences_ground_n: Tuple[float, ...]
    step_differences_dielectric_n: Tuple[float, ...]
    step_differences_net_n: Tuple[float, ...]
    step_differences_max_body_n: Tuple[float, ...]
    is_monotonically_decaying: bool
    finite_box_placement_sensitivity_n: float
    asymptotic_decay_exponent_q: Optional[float]
    asymptotic_truncation_estimate_n: Optional[float]
    domain_truncation_bound_is_qualified: bool
    domain_truncation_bound_status: str
    provenance_note: str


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
) -> MultilevelBodyConvergenceRecord:
    """Compute independently qualified multi-level convergence metrics on >=3 matched grids.

    Rules (P2-R9-F4):
        1. Requires >= 3 strictly refining grids (h_0 > h_1 > ... > h_{m-1} > 0).
        2. Never computes finest-grid error as |F_finest - F_finest| = 0.0.
        3. Does NOT manufacture positive error when exact zero variation is justified
           (e.g., analytical symmetry or exact null solution with machine-clean residuals).
        4. Rejects oscillatory, diverging, out-of-range p_obs, or solver-residual-contaminated
           convergence sequences (setting is_asymptotic_qualified=False).
        5. Explicitly tags GCI estimates as RICHARDSON_GCI_ESTIMATE_NOT_MATHEMATICAL_GUARANTEED_BOUND.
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
    res_arr = (
        [float(r) for r in solver_residual_forces_n]
        if solver_residual_forces_n is not None
        else [0.0] * len(v_arr)
    )
    if len(res_arr) != len(v_arr):
        raise ValueError("solver_residual_forces_n must match values_n length")

    # Use finest 3 levels for asymptotic triplet analysis
    f0, f1, f2 = v_arr[-3], v_arr[-2], v_arr[-1]
    r32, r21 = ratios[-2], ratios[-1]
    e32 = f1 - f0
    e21 = f2 - f1
    abs_e32 = abs(e32)
    abs_e21 = abs(e21)
    max_res_triplet = max(abs(res_arr[-3]), abs(res_arr[-2]), abs(res_arr[-1]))
    scale = max(abs(f0), abs(f1), abs(f2), 1.0)
    zero_tol = 1e-13 * scale

    # Exact-zero variation check (do not manufacture fake positive error when zero is exact)
    if abs_e32 <= zero_tol and abs_e21 <= zero_tol and max_res_triplet <= max(1e-12, zero_tol * 10.0):
        return MultilevelBodyConvergenceRecord(
            quantity_name=quantity_name,
            num_levels=len(v_arr),
            grid_spacings_m=tuple(h_arr),
            values_n=tuple(v_arr),
            refinement_ratios=tuple(ratios),
            step_differences_n=tuple(step_diffs),
            observed_order_p=None,
            extrapolated_value_n=float(f2),
            gci_error_estimate_n=0.0,
            diagnostic_finest_envelope_n=0.0,
            is_monotonic=True,
            is_contracting=True,
            is_residual_contaminated=False,
            is_asymptotic_qualified=True,
            qualification_status="EXACT_OR_ZERO_VARIATION",
            error_estimate_classification="EXACT_ZERO_VARIATION_VERIFIED",
            notes="All three finest grids agree to machine tolerance with clean solver residuals; zero error is justified.",
        )

    is_monotonic = bool(e32 * e21 > 0.0)
    is_contracting = bool(abs_e21 < abs_e32)
    is_residual_contaminated = bool(
        max_res_triplet > 0.05 * max(abs_e21, 1e-30) and max_res_triplet > 1e-12
    )
    # Conservative non-zero diagnostic envelope on finest grid (NEVER 0.0 when steps vary)
    diag_envelope = float(max(abs_e21, abs_e32))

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
            qualification_status="UNQUALIFIED_SOLVER_RESIDUAL_CONTAMINATED",
            error_estimate_classification="UNQUALIFIED_DIAGNOSTIC_ENVELOPE_ONLY",
            notes=(
                f"Linear-algebra residual ({max_res_triplet:.3e} N) exceeds 5% of finest step delta "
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
            qualification_status="UNQUALIFIED_OUT_OF_RANGE_OBSERVED_ORDER",
            error_estimate_classification="UNQUALIFIED_DIAGNOSTIC_ENVELOPE_ONLY",
            notes=(
                f"Observed order p_obs={p_obs} lies outside predeclared asymptotic window "
                f"[{min_valid_order_p}, {max_valid_order_p}]; rejected for gate qualification."
            ),
        )

    denom = (r21 ** p_obs) - 1.0
    f_extrap = float(f2 + (f2 - f1) / denom)
    gci_est = float(gci_safety_factor * abs_e21 / denom)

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
        qualification_status="QUALIFIED_ASYMPTOTIC_RICHARDSON_GCI_ESTIMATE",
        error_estimate_classification="RICHARDSON_GCI_ESTIMATE_NOT_MATHEMATICAL_GUARANTEED_BOUND",
        notes=(
            f"Monotonic contracting 3-level convergence with p_obs={p_obs:.3f} (Fs={gci_safety_factor}). "
            "Roache GCI is an asymptotic error estimate, not a mathematically guaranteed upper bound."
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
) -> DomainClearanceQualificationResult:
    """Qualify a >=3-clearance domain sweep on a single fixed grid (P2-R9-F2).

    Explicitly separates:
        1. Physical grounded-wall reaction force (part of momentum ledger)
        2. Finite-box placement sensitivity (max inter-clearance step difference)
        3. Asymptotic power-law truncation estimate (never claiming monotonic decay alone proves
           an infinite-domain upper bound).
    """
    mults = [float(m) for m in clearance_multipliers]
    if len(mults) < 3:
        raise ValueError(f"Domain clearance qualification requires >= 3 clearances, got {len(mults)}")
    for idx in range(len(mults) - 1):
        if mults[idx + 1] <= mults[idx]:
            raise ValueError(f"clearance_multipliers must be strictly increasing, got {mults}")

    n = len(mults)
    for name, seq in [
        ("blade", blade_forces_n),
        ("ground", ground_forces_n),
        ("dielectric", dielectric_forces_n),
        ("wall", physical_wall_reactions_n),
        ("net", net_system_forces_n),
    ]:
        if len(seq) != n:
            raise ValueError(f"{name} force sequence length {len(seq)} != {n}")

    d_blade = tuple(float(abs(blade_forces_n[i + 1] - blade_forces_n[i])) for i in range(n - 1))
    d_ground = tuple(float(abs(ground_forces_n[i + 1] - ground_forces_n[i])) for i in range(n - 1))
    d_diel = tuple(float(abs(dielectric_forces_n[i + 1] - dielectric_forces_n[i])) for i in range(n - 1))
    d_net = tuple(float(abs(net_system_forces_n[i + 1] - net_system_forces_n[i])) for i in range(n - 1))
    d_max = tuple(
        float(max(d_blade[i], d_ground[i], d_diel[i])) for i in range(n - 1)
    )

    is_mono_decay = all(d_max[i + 1] < d_max[i] for i in range(len(d_max) - 1))
    placement_sens = float(d_max[-1])  # Finest-pair placement sensitivity at largest clearances

    # Attempt power-law asymptotic decay fit F(m) = F_inf + C * m^(-q) on worst body across finest 3 clearances
    # Never treat monotonic decay alone as a mathematically proven infinite-domain upper bound!
    m0, m1, m2 = mults[-3], mults[-2], mults[-1]
    # Check each body's power-law asymptotic remainder and take conservative maximum
    body_series = [blade_forces_n[-3:], ground_forces_n[-3:], dielectric_forces_n[-3:]]
    q_candidates: List[float] = []
    asymp_estimates: List[float] = []
    all_bodies_power_law_consistent = True

    for series in body_series:
        f0, f1, f2 = float(series[0]), float(series[1]), float(series[2])
        e10 = f1 - f0
        e21 = f2 - f1
        if abs(e10) <= 1e-13 and abs(e21) <= 1e-13:
            asymp_estimates.append(0.0)
            continue
        if e10 * e21 <= 0.0 or abs(e21) >= abs(e10):
            all_bodies_power_law_consistent = False
            continue
        # Solve (m0^(-q) - m1^(-q)) / (m1^(-q) - m2^(-q)) = |e10 / e21|
        # Note this is equivalent to generalized order with inverse spacings h_k = 1/m_k!
        q_val = _solve_generalized_order_p(f0, f1, f2, r32=m1 / m0, r21=m2 / m1)
        if q_val is None or q_val < 1.0 or q_val > 6.0:
            all_bodies_power_law_consistent = False
            continue
        q_candidates.append(q_val)
        # Asymptotic remainder |F_inf - F(m2)| = |e21| / ((m2/m1)^q - 1) with safety factor 1.5
        rem = float(1.5 * abs(e21) / ((m2 / m1) ** q_val - 1.0))
        asymp_estimates.append(rem)

    if is_mono_decay and all_bodies_power_law_consistent and q_candidates:
        min_q = float(min(q_candidates))
        asymp_est = float(max(asymp_estimates))
        return DomainClearanceQualificationResult(
            grid_label=grid_label,
            refinement_level=refinement_level,
            clearance_multipliers=tuple(mults),
            blade_forces_n=tuple(float(x) for x in blade_forces_n),
            ground_forces_n=tuple(float(x) for x in ground_forces_n),
            dielectric_forces_n=tuple(float(x) for x in dielectric_forces_n),
            physical_wall_reactions_n=tuple(float(x) for x in physical_wall_reactions_n),
            net_system_forces_n=tuple(float(x) for x in net_system_forces_n),
            step_differences_blade_n=d_blade,
            step_differences_ground_n=d_ground,
            step_differences_dielectric_n=d_diel,
            step_differences_net_n=d_net,
            step_differences_max_body_n=d_max,
            is_monotonically_decaying=True,
            finite_box_placement_sensitivity_n=placement_sens,
            asymptotic_decay_exponent_q=min_q,
            asymptotic_truncation_estimate_n=asymp_est,
            domain_truncation_bound_is_qualified=True,
            domain_truncation_bound_status="ASYMPTOTIC_POWER_LAW_ESTIMATE_NOT_PROVEN_INFINITE_BOUND",
            provenance_note=(
                f"Computed directly on grid '{grid_label}' across {len(mults)} clearances {tuple(mults)} "
                f"(never copied from coarser grid). Monotonic power-law decay observed (min q={min_q:.2f}); "
                "asymptotic estimate (Fs=1.5) is an extrapolation estimate, not a mathematically proven upper bound."
            ),
        )

    return DomainClearanceQualificationResult(
        grid_label=grid_label,
        refinement_level=refinement_level,
        clearance_multipliers=tuple(mults),
        blade_forces_n=tuple(float(x) for x in blade_forces_n),
        ground_forces_n=tuple(float(x) for x in ground_forces_n),
        dielectric_forces_n=tuple(float(x) for x in dielectric_forces_n),
        physical_wall_reactions_n=tuple(float(x) for x in physical_wall_reactions_n),
        net_system_forces_n=tuple(float(x) for x in net_system_forces_n),
        step_differences_blade_n=d_blade,
        step_differences_ground_n=d_ground,
        step_differences_dielectric_n=d_diel,
        step_differences_net_n=d_net,
        step_differences_max_body_n=d_max,
        is_monotonically_decaying=is_mono_decay,
        finite_box_placement_sensitivity_n=placement_sens,
        asymptotic_decay_exponent_q=float(min(q_candidates)) if q_candidates else None,
        asymptotic_truncation_estimate_n=None,
        domain_truncation_bound_is_qualified=False,
        domain_truncation_bound_status="UNQUALIFIED_FINITE_BOX_SENSITIVITY_ONLY_NOT_PROVEN_INFINITE_BOUND",
        provenance_note=(
            f"Computed directly on grid '{grid_label}' across {len(mults)} clearances {tuple(mults)}. "
            "Monotonic decay alone does not prove an infinite-domain bound; power-law asymptotic decay "
            "was not uniformly qualified across all bodies (physical wall reaction tracked separately)."
        ),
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
) -> Conforming3DGrid:
    """Build a physically fixed, face-conforming 3D finite-volume grid for Exodus embodiments.

    Every physical feature boundary (ground sheet faces, blade tips, base plate, dielectric faces,
    outer enclosure walls) is pinned to exact SI coordinates in meters across all refinement levels.
    Nested integer refinement (refinement_level=1, 2, 3...) guarantees exact uniform refinement
    ratios r = k_fine / k_coarse everywhere in the domain with ZERO geometry drift.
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

    # Build X face segments
    x_segs: List[np.ndarray] = []
    if has_diel and pad_x > 0.0:
        if x_diel_l >= x_gnd_l - 1e-12 or x_diel_r <= x_base_r + 1e-12:
            raise ValueError("dielectric_x_shift_m crossed conductor boundary")
        x_segs.append(_subdivide_interval_graded(x_min, x_diel_l, n_margin_base_x, k, margin_growth, toward_end=True))
        x_segs.append(_subdivide_interval_uniform(x_diel_l, x_gnd_l, max(1, k)))
    else:
        x_segs.append(_subdivide_interval_graded(x_min, x_gnd_l, n_margin_base_x, k, margin_growth, toward_end=True))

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
        x_segs.append(_subdivide_interval_uniform(x_base_r, x_diel_r, max(1, k)))
        x_segs.append(_subdivide_interval_graded(x_diel_r, x_max, n_margin_base_x, k, margin_growth, toward_end=False))
    else:
        x_segs.append(_subdivide_interval_graded(x_base_r, x_max, n_margin_base_x, k, margin_growth, toward_end=False))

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
    # Deduplicate near-identical coordinates within 1e-12 m
    y_int_clean = [sorted_y_int[0]]
    for yc in sorted_y_int[1:]:
        if yc - y_int_clean[-1] > 1e-9:
            y_int_clean.append(yc)

    y_segs: List[np.ndarray] = [
        _subdivide_interval_graded(y_min, y_int_clean[0], n_margin_base_y, k, margin_growth, toward_end=True)
    ]
    for idx in range(len(y_int_clean) - 1):
        a_y, b_y = y_int_clean[idx], y_int_clean[idx + 1]
        span = b_y - a_y
        # Base cells proportional to physical width (~1 cell per ~3.2 mm, min 1 cell per blade/gap)
        n_sub_base = max(1, int(round(span / 0.0032)))
        y_segs.append(_subdivide_interval_uniform(a_y, b_y, n_sub_base * k))
    y_segs.append(
        _subdivide_interval_graded(y_int_clean[-1], y_max, n_margin_base_y, k, margin_growth, toward_end=False)
    )
    y_faces = _concat_face_segments(y_segs)

    # Exact physical Z breakpoints (m), centered at z = 0.0
    half_lz = 0.5 * float(params.blade_length_m)
    z_min = -half_lz - float(params.enclosure_margin_z_m)
    z_max = half_lz + float(params.enclosure_margin_z_m)
    z_segs = [
        _subdivide_interval_graded(z_min, -half_lz, n_margin_base_z, kz, margin_growth, toward_end=True),
        _subdivide_interval_uniform(-half_lz, half_lz, n_lz_base * kz),
        _subdivide_interval_graded(half_lz, z_max, n_margin_base_z, kz, margin_growth, toward_end=False),
    ]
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

    # Dielectric potting (strictly face-conforming cell region)
    eps_r = np.ones((nz, ny, nx), dtype=float)
    if has_diel:
        iy_d_min = min(iy_gnd_min, iy_base_min)
        iy_d_max = max(iy_gnd_max, iy_base_max)
        mask_dielectric[iz_min:iz_max, iy_d_min:iy_d_max, ix_diel_l:ix_diel_r] = True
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

    Uses exact one-sided half-cell differences adjacent to conductor faces and outer V=0 walls,
    and zeros fields inside equipotential conductor cells.
    """
    xc, yc, zc = grid.x_centers, grid.y_centers, grid.z_centers
    dx, dy, dz = grid.dx, grid.dy, grid.dz
    fixed = grid.mask_blade | grid.mask_ground

    # Face-normal gradients (exact at every interior & boundary face):
    # Right/left half-cell distances take 0 inside conductors (exact face-Dirichlet placement)
    def _axis_grad(pot, coords, widths, axis):
        # Compute cell-centered gradient as average of left-face and right-face normal gradients
        # where each face gradient uses exact distance (0.5*d_free to conductor/outer boundary).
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
) -> float:
    """Integrate the 6-face closed Maxwell stress box force along X on exact grid faces.

    Box spans cells [iz_l:iz_r, iy_l:iy_r, ix_l:ix_r], so faces are:
        - Left X face:  x_faces[ix_l]  (between cell ix_l-1 and ix_l, outward normal -x)
        - Right X face: x_faces[ix_r]  (between cell ix_r-1 and ix_r, outward normal +x)
        - Bottom Y face: y_faces[iy_l] (between cell iy_l-1 and iy_l, outward normal -y)
        - Top Y face:    y_faces[iy_r] (between cell iy_r-1 and iy_r, outward normal +y)
        - Front Z face:  z_faces[iz_l] (between cell iz_l-1 and iz_l, outward normal -z)
        - Back Z face:   z_faces[iz_r] (between cell iz_r-1 and iz_r, outward normal +z)
    """
    xc, yc, zc = grid.x_centers, grid.y_centers, grid.z_centers
    dx, dy, dz = grid.dx, grid.dy, grid.dz
    eps = grid.eps_r

    def _x_face_integral(fx_idx: int, sign: float) -> float:
        # Face between cell i_l = fx_idx - 1 and i_r = fx_idx
        il, ir = fx_idx - 1, fx_idx
        w_l = 0.5 * dx[il]
        w_r = 0.5 * dx[ir]
        dist = xc[ir] - xc[il]
        eps_l = eps[iz_l:iz_r, iy_l:iy_r, il]
        eps_r = eps[iz_l:iz_r, iy_l:iy_r, ir]
        eps_f = (w_l + w_r) / (w_l / eps_l + w_r / eps_r)
        ex_f = -(pot_3d[iz_l:iz_r, iy_l:iy_r, ir] - pot_3d[iz_l:iz_r, iy_l:iy_r, il]) / dist
        # Linear interpolation of tangential fields to face
        alpha = w_r / (w_l + w_r)
        ey_f = alpha * ey[iz_l:iz_r, iy_l:iy_r, il] + (1.0 - alpha) * ey[iz_l:iz_r, iy_l:iy_r, ir]
        ez_f = alpha * ez[iz_l:iz_r, iy_l:iy_r, il] + (1.0 - alpha) * ez[iz_l:iz_r, iy_l:iy_r, ir]
        area = dz[iz_l:iz_r, None] * dy[None, iy_l:iy_r]
        txx = 0.5 * EPSILON_0 * eps_f * (ex_f**2 - ey_f**2 - ez_f**2)
        return float(sign * np.sum(txx * area))

    def _y_face_integral(fy_idx: int, sign: float) -> float:
        jl, jr = fy_idx - 1, fy_idx
        w_l = 0.5 * dy[jl]
        w_r = 0.5 * dy[jr]
        dist = yc[jr] - yc[jl]
        eps_l = eps[iz_l:iz_r, jl, ix_l:ix_r]
        eps_r = eps[iz_l:iz_r, jr, ix_l:ix_r]
        eps_f = (w_l + w_r) / (w_l / eps_l + w_r / eps_r)
        ey_f = -(pot_3d[iz_l:iz_r, jr, ix_l:ix_r] - pot_3d[iz_l:iz_r, jl, ix_l:ix_r]) / dist
        alpha = w_r / (w_l + w_r)
        ex_f = alpha * ex[iz_l:iz_r, jl, ix_l:ix_r] + (1.0 - alpha) * ex[iz_l:iz_r, jr, ix_l:ix_r]
        area = dz[iz_l:iz_r, None] * dx[None, ix_l:ix_r]
        txy = EPSILON_0 * eps_f * ex_f * ey_f
        return float(sign * np.sum(txy * area))

    def _z_face_integral(fz_idx: int, sign: float) -> float:
        kl, kr = fz_idx - 1, fz_idx
        w_l = 0.5 * dz[kl]
        w_r = 0.5 * dz[kr]
        dist = zc[kr] - zc[kl]
        eps_l = eps[kl, iy_l:iy_r, ix_l:ix_r]
        eps_r = eps[kr, iy_l:iy_r, ix_l:ix_r]
        eps_f = (w_l + w_r) / (w_l / eps_l + w_r / eps_r)
        ez_f = -(pot_3d[kr, iy_l:iy_r, ix_l:ix_r] - pot_3d[kl, iy_l:iy_r, ix_l:ix_r]) / dist
        alpha = w_r / (w_l + w_r)
        ex_f = alpha * ex[kl, iy_l:iy_r, ix_l:ix_r] + (1.0 - alpha) * ex[kr, iy_l:iy_r, ix_l:ix_r]
        area = dy[iy_l:iy_r, None] * dx[None, ix_l:ix_r]
        txz = EPSILON_0 * eps_f * ex_f * ez_f
        return float(sign * np.sum(txz * area))

    return (
        _x_face_integral(ix_r, +1.0)
        + _x_face_integral(ix_l, -1.0)
        + _y_face_integral(iy_r, +1.0)
        + _y_face_integral(iy_l, -1.0)
        + _z_face_integral(iz_r, +1.0)
        + _z_face_integral(iz_l, -1.0)
    )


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


# ==============================================================================
# 4. Conforming 3D FIG. 21 Full-Article Evaluator & Studies (P2-R9-F1, F2, F3, F4)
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
    article_outer_box_force_x_n: float
    dielectric_contour_diff_x_n: float
    dielectric_interface_kh_x_n: float
    dielectric_virtual_work_x_n: Optional[float]
    dielectric_three_way_rel_discrepancy: Optional[float]
    dielectric_three_way_abs_discrepancy_n: Optional[float]
    dielectric_closure_status: str
    dielectric_interface_metadata: Dict[str, Any]
    physical_wall_reaction_x_n: float
    net_system_force_x_n: float
    relative_closure_residual: float
    h1_3d_literal_eq11_force_n: float
    h1_3d_half_factor_force_n: float
    runtime_s: float
    peak_memory_mb: float
    feature_coords_m: Dict[str, float]


def solve_conforming_fig21_3d(
    params: Optional[ExodusPatentParameters] = None,
    refinement_level: int = 1,
    z_refinement_level: Optional[int] = None,
    ground_sheet_mode: str = "finite_thickness_0p25mm",
    compute_dielectric_virtual_work: bool = False,
    dielectric_pad_x_m: float = 0.001,
    rtol: float = DEFAULT_SOLVER_RTOL,
    maxiter: int = DEFAULT_SOLVER_MAXITER,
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

    # For blade & ground inside dielectric potting, keep boxes strictly INSIDE the dielectric
    # region (when has_diel) so blade+ground boxes measure electrode forces in dielectric medium
    # while article box sits strictly in vacuum OUTSIDE the dielectric!
    if has_diel and pad_x > 0.0:
        bx_l = gap_mid_ix
        bx_r = min(nx - 1, grid.ix_base_r)  # Inside dielectric pad or at interface? Use midpoint of right pad!
        ix_diel_r = _find_exact_face_index(grid.x_faces, grid.feature_coords_m["x_diel_r"])
        ix_diel_l = _find_exact_face_index(grid.x_faces, grid.feature_coords_m["x_diel_l"])
        # Place blade right face inside dielectric if pad has >=2 cells, else at ix_base_r
        bx_r = (grid.ix_base_r + ix_diel_r) // 2 if (ix_diel_r - grid.ix_base_r) >= 2 else grid.ix_base_r
        gx_l = (ix_diel_l + grid.ix_gnd_l) // 2 if (grid.ix_gnd_l - ix_diel_l) >= 2 else grid.ix_gnd_l
        gx_r = gap_mid_ix

        # Article outer box strictly in VACUUM surrounding entire dielectric + electrodes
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

    # Note: when has_diel, blade/ground boxes must not cross y/z dielectric-vacuum boundaries if we
    # want F_article_vac - (F_blade_in_diel + F_ground_in_diel) to equal the X-face dielectric force!
    # Keep y/z faces of blade/ground boxes aligned with dielectric/electrode extent when has_diel:
    if has_diel:
        iy_d_min = min(grid.iy_gnd_min, grid.iy_base_min)
        iy_d_max = max(grid.iy_gnd_max, grid.iy_base_max)
        f_blade = integrate_conforming_maxwell_stress_box_x(
            grid, pot, ex, ey, ez, bx_l, bx_r, iy_d_min, iy_d_max, grid.iz_min, grid.iz_max
        )
        f_ground = integrate_conforming_maxwell_stress_box_x(
            grid, pot, ex, ey, ez, gx_l, gx_r, iy_d_min, iy_d_max, grid.iz_min, grid.iz_max
        )
    else:
        f_blade = integrate_conforming_maxwell_stress_box_x(
            grid, pot, ex, ey, ez, bx_l, bx_r, by_l, by_r, bz_l, bz_r
        )
        f_ground = integrate_conforming_maxwell_stress_box_x(
            grid, pot, ex, ey, ez, gx_l, gx_r, gy_l, gy_r, bz_l, bz_r
        )

    f_article = integrate_conforming_maxwell_stress_box_x(
        grid, pot, ex, ey, ez, ax_l, ax_r, ay_l, ay_r, az_l, az_r
    )
    f_wall = compute_conforming_direct_wall_force_x(grid, pot)

    # Dielectric forces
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
        # Smooth conforming perturbation of dielectric-vacuum X faces (+-delta_x) at fixed electrode voltage
        delta_x = min(2e-5, 0.1 * pad_x / refinement_level)
        grid_p = build_conforming_3d_grid(
            params,
            refinement_level=refinement_level,
            z_refinement_level=z_refinement_level,
            ground_sheet_mode=ground_sheet_mode,
            dielectric_x_shift_m=+delta_x,
            dielectric_pad_x_m=pad_x,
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
    elif has_diel:
        diel_abs_disc = float(abs(f_diel_kh - f_diel_contour))
        diel_rel_disc = float(diel_abs_disc / max(abs(f_diel_kh), abs(f_diel_contour), 1e-12))
        diel_status = "CONFORMING_INTERFACE_AND_CONTOUR_ONLY_VW_NOT_RUN"
    else:
        diel_status = "VACUUM_NO_DIELECTRIC"

    # Whole-system net force: F_article (which = F_blade + F_ground + F_diel_contour) + F_wall,
    # OR explicitly using independent Korteweg-Helmholtz dielectric force so net residual tests closure!
    f_diel_used = f_diel_kh if has_diel else 0.0
    f_net = float(f_blade + f_ground + f_diel_used + f_wall)
    char_f = max(abs(f_blade), abs(f_ground), abs(f_article), 1e-12)
    rel_closure = float(abs(f_net) / char_f)

    # Exact 3D H1 near-face quadrature on conforming proximal tips and distal base rear
    e_sq = ex**2 + ey**2 + ez**2
    e2_prox = 0.0
    ix_prox_sample = max(0, grid.ix_tip - 1)
    for b_lo, b_hi in grid.blade_tip_spans:
        area_sub = grid.dz[grid.iz_min:grid.iz_max, None] * grid.dy[None, b_lo:b_hi + 1]
        e2_prox += float(np.sum(e_sq[grid.iz_min:grid.iz_max, b_lo:b_hi + 1, ix_prox_sample] * area_sub))
    ix_dist_sample = min(nx - 1, grid.ix_base_r)
    area_dist = grid.dz[grid.iz_min:grid.iz_max, None] * grid.dy[None, grid.iy_base_min:grid.iy_base_max]
    e2_dist = float(np.sum(e_sq[grid.iz_min:grid.iz_max, grid.iy_base_min:grid.iy_base_max, ix_dist_sample] * area_dist))
    h1_literal = float(EPSILON_0 * (e2_prox - e2_dist))
    h1_half = float(0.5 * h1_literal)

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
        article_outer_box_force_x_n=float(f_article),
        dielectric_contour_diff_x_n=float(f_diel_contour),
        dielectric_interface_kh_x_n=float(f_diel_kh),
        dielectric_virtual_work_x_n=f_diel_vw,
        dielectric_three_way_rel_discrepancy=diel_rel_disc,
        dielectric_three_way_abs_discrepancy_n=diel_abs_disc,
        dielectric_closure_status=diel_status,
        dielectric_interface_metadata=kh_meta,
        physical_wall_reaction_x_n=float(f_wall),
        net_system_force_x_n=float(f_net),
        relative_closure_residual=rel_closure,
        h1_3d_literal_eq11_force_n=h1_literal,
        h1_3d_half_factor_force_n=h1_half,
        runtime_s=runtime_s,
        peak_memory_mb=float(peak_bytes / (1024.0 * 1024.0)),
        feature_coords_m=dict(grid.feature_coords_m),
    )


def run_conforming_fig21_full_article_convergence_study(
    levels: Tuple[int, ...] = (1, 2, 3),
    params: Optional[ExodusPatentParameters] = None,
    ground_sheet_mode: str = "finite_thickness_0p25mm",
    compute_dielectric_virtual_work: bool = True,
    per_grid_clearance_multipliers: Optional[Tuple[float, ...]] = (1.0, 1.5, 2.0),
) -> Dict[str, Any]:
    """Run full declared 101.6 mm FIG. 21 >=3-level physically matched conforming study.

    Addresses P2-R9-F1, P2-R9-F2, P2-R9-F3, and P2-R9-F4 together on the declared 101.6 mm geometry!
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

    solves: List[ConformingFig21SolveResult] = []
    domain_studies: List[Dict[str, Any]] = []

    for k in levels:
        res_k = solve_conforming_fig21_3d(
            params=params,
            refinement_level=k,
            ground_sheet_mode=ground_sheet_mode,
            compute_dielectric_virtual_work=compute_dielectric_virtual_work,
        )
        solves.append(res_k)

        if per_grid_clearance_multipliers is not None:
            # Evaluate >=3 domain clearances DIRECTLY on this exact grid level k (NEVER copied!)
            c_blade, c_gnd, c_diel, c_wall, c_net = [], [], [], [], []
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
                    r_m = solve_conforming_fig21_3d(
                        params=p_m,
                        refinement_level=k,
                        ground_sheet_mode=ground_sheet_mode,
                        compute_dielectric_virtual_work=False,
                    )
                c_blade.append(r_m.blade_force_x_n)
                c_gnd.append(r_m.ground_force_x_n)
                c_diel.append(r_m.dielectric_interface_kh_x_n)
                c_wall.append(r_m.physical_wall_reaction_x_n)
                c_net.append(r_m.net_system_force_x_n)

            dom_q = qualify_domain_clearance_sweep(
                clearance_multipliers=per_grid_clearance_multipliers,
                blade_forces_n=c_blade,
                ground_forces_n=c_gnd,
                dielectric_forces_n=c_diel,
                physical_wall_reactions_n=c_wall,
                net_system_forces_n=c_net,
                grid_label=f"conforming_fig21_101p6mm_level_{k}",
                refinement_level=k,
            )
            domain_studies.append(asdict(dom_q))

    spacings = [s.effective_lateral_h_m for s in solves]
    solver_res_forces = [abs(s.blade_force_x_n) * s.solver_residual for s in solves]

    per_body_series = {
        "blade": [s.blade_force_x_n for s in solves],
        "ground": [s.ground_force_x_n for s in solves],
        "dielectric_kh": [s.dielectric_interface_kh_x_n for s in solves],
        "dielectric_contour": [s.dielectric_contour_diff_x_n for s in solves],
        "wall": [s.physical_wall_reaction_x_n for s in solves],
        "net": [s.net_system_force_x_n for s in solves],
        "h1_half_factor": [s.h1_3d_half_factor_force_n for s in solves],
    }
    if all(s.dielectric_virtual_work_x_n is not None for s in solves):
        per_body_series["dielectric_virtual_work"] = [float(s.dielectric_virtual_work_x_n) for s in solves]

    per_body_conv = {
        name: asdict(
            compute_multilevel_convergence_metrics(
                grid_spacings_m=spacings,
                values_n=vals,
                solver_residual_forces_n=solver_res_forces,
                quantity_name=name,
            )
        )
        for name, vals in per_body_series.items()
    }

    # Verify exact physical geometry invariance across all levels
    ref_coords = solves[0].feature_coords_m
    max_coord_drift_m = 0.0
    for s in solves[1:]:
        for key, val in ref_coords.items():
            max_coord_drift_m = max(max_coord_drift_m, abs(s.feature_coords_m[key] - val))

    core_bodies = ("blade", "ground", "dielectric_kh", "wall", "net")
    all_core_qualified = all(per_body_conv[b]["is_asymptotic_qualified"] for b in core_bodies)
    max_qualified_mesh_err = (
        float(max(per_body_conv[b]["gci_error_estimate_n"] for b in core_bodies))
        if all_core_qualified
        else None
    )
    max_diag_envelope = float(max(per_body_conv[b]["diagnostic_finest_envelope_n"] for b in core_bodies))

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
        "max_qualified_core_mesh_error_n": max_qualified_mesh_err,
        "max_core_diagnostic_envelope_n": max_diag_envelope,
        "per_grid_domain_studies": domain_studies,
        "dielectric_three_way_contracts": diel_contracts,
        "finest_dielectric_three_way_rel_discrepancy": finest.dielectric_three_way_rel_discrepancy,
        "finest_net_system_force_x_n": finest.net_system_force_x_n,
        "discriminating_threshold_n": DISCRIMINATING_THRESHOLD_N,
        "finest_exceeds_23p7_uN_target": bool(
            max_diag_envelope >= DISCRIMINATING_THRESHOLD_N
            or abs(finest.net_system_force_x_n) >= DISCRIMINATING_THRESHOLD_N
            or (
                domain_studies
                and domain_studies[-1]["finite_box_placement_sensitivity_n"] >= DISCRIMINATING_THRESHOLD_N
            )
        ),
    }


def run_conforming_fig21_axial_convergence_study(
    z_levels: Tuple[int, ...] = (1, 2, 4),
    fixed_lateral_level: int = 1,
    params: Optional[ExodusPatentParameters] = None,
    ground_sheet_mode: str = "finite_thickness_0p25mm",
) -> AxialStudyProvenance:
    """Run >=3-level axial (z) convergence study on declared 101.6 mm FIG. 21 across ALL bodies."""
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
    res_forces = [abs(s.blade_force_x_n) * s.solver_residual for s in solves]

    body_map = {
        "blade": [s.blade_force_x_n for s in solves],
        "ground": [s.ground_force_x_n for s in solves],
        "dielectric_kh": [s.dielectric_interface_kh_x_n for s in solves],
        "wall": [s.physical_wall_reaction_x_n for s in solves],
        "net": [s.net_system_force_x_n for s in solves],
    }
    records = {
        name: asdict(
            compute_multilevel_convergence_metrics(
                grid_spacings_m=dz_levels,
                values_n=vals,
                solver_residual_forces_n=res_forces,
                quantity_name=f"axial_{name}",
            )
        )
        for name, vals in body_map.items()
    }
    all_qual = all(records[b]["is_asymptotic_qualified"] for b in body_map)
    max_qual = (
        float(max(records[b]["gci_error_estimate_n"] for b in body_map)) if all_qual else None
    )
    max_diag = float(max(records[b]["diagnostic_finest_envelope_n"] for b in body_map))

    return AxialStudyProvenance(
        study_type="CONFORMING_3D_AXIAL_Z_REFINEMENT_MULTIBODY",
        num_levels=len(solves),
        dz_levels_m=dz_levels,
        refinement_ratios=ratios,
        fixed_lateral_dx_m=solves[0].effective_lateral_h_m,
        fixed_lateral_dy_m=solves[0].effective_lateral_h_m,
        blade_length_m=float(params.blade_length_m),
        per_body_records=records,
        max_qualified_body_error_n=max_qual,
        max_diagnostic_envelope_n=max_diag,
        is_qualified=all_qual,
        qualification_status=(
            "QUALIFIED_MULTIBODY_AXIAL_GCI_ESTIMATE"
            if all_qual
            else "UNQUALIFIED_NON_ASYMPTOTIC_AXIAL_CONVERGENCE"
        ),
    )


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
