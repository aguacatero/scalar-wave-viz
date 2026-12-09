#!/usr/bin/env python3
"""Reproducible P2 R18 Full-Article 101.6 mm FIG. 21 Conforming Evidence Generator & Verifier.

Generates strict JSON (`allow_nan=False`) scientific evidence at:
    docs/evidence/p2_r18_full_article_evidence.json
while preserving immutable historical R10, R11, R12, R13, R14, R15, R16, and R17 evidence artifacts untouched at:
    docs/evidence/p2_r10_full_article_evidence.json
    docs/evidence/p2_r11_full_article_evidence.json
    docs/evidence/p2_r12_full_article_evidence.json
    docs/evidence/p2_r13_full_article_evidence.json
    docs/evidence/p2_r14_full_article_evidence.json
    docs/evidence/p2_r15_full_article_evidence.json
    docs/evidence/p2_r16_full_article_evidence.json
    docs/evidence/p2_r17_full_article_evidence.json

Remediates ChatGPT Independent P2 R17 Finding P2-R17-F1 (MEDIUM / BLOCKING):
    - Strictly distinguishes local applicability container structural validity from complete residual
      coverage relative to the evaluated solve sequence cardinality (`expected_num_levels`), never
      inferring completeness from `len(per_level_solves) >= 3` alone.
    - Enforces `per_level_residual_evidence_complete = False` on every cardinality mismatch
      (`2 vs 4`, `3 vs 4`, `4 vs 5`, `4 vs 3`, `5 vs 3`, or missing/partial caller sequences) and
      on early mode/tolerance/invalid-reference rejection paths.
    - Preserves exact valid positive residual observations (`5e-16`, `1e-17`, `1e-30 N`) across caller,
      applicability, or both sides while retaining null (`None`) comparison error for incomplete/mismatched
      all-zero evidence, explicitly labeling partial nonzero observations with
      `PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND`.
    - Verifies 51 live exact-reference adversarial cases at strict `rtol=0.0, atol=0.0` precision.
    - Preserves all closed R12–R17 protections, ordinary finest-triplet Richardson math, 4 frozen blobs,
      R10–R17 historical artifacts, and unchanged FIG. 21 physics (`Δ = 0.0`).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
import tempfile
import time
import tracemalloc
from dataclasses import asdict, replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from exodus_conforming_3d import (
    DEFAULT_SOLVER_RTOL,
    DIELECTRIC_CLOSURE_REL_TOL,
    DISCRIMINATING_THRESHOLD_N,
    TARGET_EFFECT_SCALE_N,
    EvaluatedReferenceApplicabilityContext,
    ExactReferenceProvenance,
    PerLevelSolveEvidence,
    compute_canonical_reference_applicability_sha256,
    compute_multilevel_convergence_metrics,
    qualify_domain_clearance_sweep,
    run_conforming_3d_dielectric_virtual_work_benchmark,
    run_conforming_3d_electrode_force_benchmark,
    run_conforming_fig21_directional_interaction_study,
    run_conforming_fig21_electrode_vw_step_sensitivity,
    run_conforming_fig21_full_article_convergence_study,
    run_conforming_fig21_ground_sheet_comparison,
    run_manufactured_dielectric_interface_benchmark,
    run_manufactured_unequal_half_cell_conductor_benchmark,
    solve_conforming_fig21_3d,
    verify_trusted_exact_reference,
)
from exodus_hypothesis_evaluator import (
    EvaluatedSolveContext,
    NumericalQualificationProvenance,
    discover_governing_review_round,
    evaluate_physical_scale_discrimination_gate,
)
from exodus_patent_geometry import (
    EPSILON_0,
    H1_COORDINATE_CONVENTION,
    ExodusPatentParameters,
    get_patent_parameter_ledger,
)

EXPECTED_FROZEN_BLOBS: Dict[str, str] = {
    "electrostatics_baseline.py": "97f65dfa25db7730323edd5e52c98b17371fdeaa",
    "electrostatics_numerics.py": "a29f1f3a55946f33760179677dd3dbeb6a2ebde2",
    "docs/V1_SOLVER_INTEGRATION_SPEC.md": "3ccf8ae0e8caa4d367d93eddd173dda98a13f00a",
    "docs/V2_FORCE_STORY_SPEC.md": "7d4b66be574b937f3750d135f351d3b1e6e3f142",
}

HISTORICAL_ARTIFACTS: Dict[str, Dict[str, str]] = {
    "r10": {
        "path": "docs/evidence/p2_r10_full_article_evidence.json",
        "expected_file_sha256": "a266a603fa5da0adbd88c6fa419048674bfb029653e78e1281f8e5e24bcfa46a",
        "expected_payload_sha256": "62c31ffcb12fb4e7b1dac70dd4cf3cd930cf982c130a0e53073848af791ac23b",
    },
    "r11": {
        "path": "docs/evidence/p2_r11_full_article_evidence.json",
        "expected_file_sha256": "cd9b965ff09098a778a5ab58081fd768691d084f505257d58df9cf8098d8408f",
        "expected_payload_sha256": "813b0f38569958d1013bc3273c91111adfd235dbbcef201c639e49ca4760b709",
    },
    "r12": {
        "path": "docs/evidence/p2_r12_full_article_evidence.json",
        "expected_file_sha256": "0a73ed14532d7858f4f661306683aed0786445d4dbadb1a970c5e33e8f5e9093",
        "expected_payload_sha256": "e21ebd761910458651f5bafb9cf4603352eff8143beba52d1772016398d5ce09",
    },
    "r13": {
        "path": "docs/evidence/p2_r13_full_article_evidence.json",
        "expected_file_sha256": "936336d2e38211d6951b056086772030690022f0afa15a1e84dec6d5627337fb",
        "expected_payload_sha256": "3331a975084ad659e29b698597a9cd950e6b07939b44dd5d54250f72636bf2f1",
    },
    "r14": {
        "path": "docs/evidence/p2_r14_full_article_evidence.json",
        "expected_file_sha256": "74e41913b93f4a4457719ac4db29de76d3d7a6d1b3c739f56a4398f591fef30f",
        "expected_payload_sha256": "373e868dc8064539ffc70fb1bb3124e88326a2de89028c0e6e2d4f2e984a409e",
    },
    "r15": {
        "path": "docs/evidence/p2_r15_full_article_evidence.json",
        "expected_file_sha256": "16e9d4749a64170c9bee4303f274ad82d26b11f9eb9c000167fa28e109b259f5",
        "expected_payload_sha256": "609375cdbd889d36616274b5b9b5ca73c21ed715332121e5aed549ff38ddad8c",
    },
    "r16": {
        "path": "docs/evidence/p2_r16_full_article_evidence.json",
        "expected_file_sha256": "0d0edc2648dc42268a9e0a27b1e23e6f4210370187b33affb086121aa908b5cd",
        "expected_payload_sha256": "ea176a281bed643b456a75527c592e5a220c65a239e732da0b4751c447437431",
    },
    "r17": {
        "path": "docs/evidence/p2_r17_full_article_evidence.json",
        "expected_file_sha256": "26c3f2227be3795e25048843912da7f114a21fae01c08b5218173d0d1d235bd3",
        "expected_payload_sha256": "c7f957c561095ac287c1d353804c1d9bcc3cfa8b743c7ea625e80d7fc21cd6bc",
    },
}

TRACKED_SCIENTIFIC_FILES: Tuple[str, ...] = (
    "exodus_conforming_3d.py",
    "exodus_hypothesis_evaluator.py",
    "exodus_patent_geometry.py",
    "scripts/run_p2_r18_full_article_study.py",
)

R17_HISTORICAL_EVIDENCE_PATH = REPO_ROOT / HISTORICAL_ARTIFACTS["r17"]["path"]
R18_EVIDENCE_PATH = REPO_ROOT / "docs" / "evidence" / "p2_r18_full_article_evidence.json"

NONDETERMINISTIC_KEYS = frozenset({
    "generated_at_utc",
    "tested_checkout_sha",
    "total_runtime_s",
    "peak_traced_memory_mb",
    "runtime_s",
    "peak_memory_mb",
    "benchmark_runtime_s",
    "study_runtime_s",
    "comparison_runtime_s",
    "directional_runtime_s",
    "step_sensitivity_runtime_s",
})

REGEN_RTOL = 1e-7
REGEN_ATOL = 1e-10
# Cross-platform full-regeneration conditioning bound for derived observed_order_p ONLY:
# Force/energy/residual values MUST still satisfy strict REGEN_RTOL=1e-7, REGEN_ATOL=1e-10,
# and semantic recalculation from committed raw solves remains exact to 1e-12.
# For small-step cancellation residuals (e.g. net_virtual_work axial d23 ~ 2.34 uN formed
# from cancelling ~1.15 N electrode virtual works), an irreducible ~1e-11 N IEEE-754/CG
# cross-architecture rounding floor amplifies via d(ln|d12/d23|)/df into ~1e-6 on p_obs.
OBSERVED_ORDER_P_SOLVER_DF_FLOOR_N = 1e-11
OBSERVED_ORDER_P_PROPAGATED_MAX_ATOL = 1e-4

TRUSTED_PREDECLARED_CRITERIA: Dict[str, float] = {
    "target_effect_scale_n": float(TARGET_EFFECT_SCALE_N),
    "discriminating_threshold_n": float(DISCRIMINATING_THRESHOLD_N),
    "relative_closure_threshold": 0.005,
    "dielectric_three_way_rel_tolerance": float(DIELECTRIC_CLOSURE_REL_TOL),
    "solver_rtol": float(DEFAULT_SOLVER_RTOL),
    "deterministic_regen_rtol": float(REGEN_RTOL),
    "deterministic_regen_atol": float(REGEN_ATOL),
}

TRUSTED_STUDY_INPUT_SPEC: Dict[str, Any] = {
    "levels": [1, 2, 3],
    "clearance_multipliers": [1.0, 1.5, 2.0, 3.0],
    "directional_axial_z_levels": {"1": [1, 2, 4], "2": [1, 2, 4], "3": [1, 2, 3]},
    "ground_sheet_mode": "finite_thickness_0p25mm",
    "compute_dielectric_virtual_work": True,
    "compute_electrode_virtual_work": True,
    "compute_domain_virtual_work": True,
    "compute_axial_virtual_work": True,
    "electrode_vw_step_sensitivity_level": 2,
    "electrode_smooth_benchmark_levels": [1, 2, 4],
    "dielectric_analytical_benchmark_levels": [1, 2, 4],
}


def _git_output(args: List[str]) -> str:
    return subprocess.check_output(["git", *args], cwd=str(REPO_ROOT), text=True, stderr=subprocess.PIPE).strip()


def _git_bytes(args: List[str]) -> bytes:
    return subprocess.check_output(["git", *args], cwd=str(REPO_ROOT), stderr=subprocess.PIPE)


def _is_valid_40_hex(sha: Any) -> bool:
    if not isinstance(sha, str) or len(sha) != 40:
        return False
    return all(ch in "0123456789abcdef" for ch in sha.lower())


def _is_git_ancestor(older_sha: str, newer_ref: str = "HEAD") -> bool:
    rc = subprocess.run(
        ["git", "merge-base", "--is-ancestor", older_sha, newer_ref],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
    ).returncode
    return rc == 0


def _check_recursive_finiteness(obj: Any, path: str = "root") -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            _check_recursive_finiteness(v, f"{path}.{k}")
    elif isinstance(obj, (list, tuple)):
        for idx, v in enumerate(obj):
            _check_recursive_finiteness(v, f"{path}[{idx}]")
    elif isinstance(obj, float):
        if not math.isfinite(obj):
            raise ValueError(f"Non-finite float at {path}: {obj}")


def _canonical_sha256(payload: Any) -> str:
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def _compute_scientific_code_hashes() -> Dict[str, Dict[str, str]]:
    out: Dict[str, Dict[str, str]] = {}
    for rel in TRACKED_SCIENTIFIC_FILES:
        abs_p = REPO_ROOT / rel
        raw_bytes = abs_p.read_bytes()
        out[rel] = {
            "git_blob_sha1": _git_output(["hash-object", rel]),
            "content_sha256": hashlib.sha256(raw_bytes).hexdigest(),
        }
    return out


def _compute_scientific_code_hashes_at_commit(commit_sha: str) -> Dict[str, Dict[str, str]]:
    out: Dict[str, Dict[str, str]] = {}
    for rel in TRACKED_SCIENTIFIC_FILES:
        try:
            blob_sha = _git_output(["rev-parse", f"{commit_sha}:{rel}"])
            raw_bytes = _git_bytes(["show", f"{commit_sha}:{rel}"])
        except subprocess.CalledProcessError as exc:
            raise AssertionError(
                f"Tracked scientific file {rel!r} missing or unreadable in Git tree at commit={commit_sha}"
            ) from exc
        out[rel] = {
            "git_blob_sha1": blob_sha,
            "content_sha256": hashlib.sha256(raw_bytes).hexdigest(),
        }
    return out


def _compute_frozen_blobs() -> Dict[str, str]:
    return {rel: _git_output(["hash-object", rel]) for rel in EXPECTED_FROZEN_BLOBS}


def _trusted_fig21_params() -> ExodusPatentParameters:
    return ExodusPatentParameters.fig_21_nine_blade_article(
        applied_voltage_v=25000.0,
        blade_length_m=0.1016,
        enclosure_margin_x_m=0.0127,
        enclosure_margin_y_m=0.0127,
        enclosure_margin_z_m=0.0127,
    )


def _compute_trusted_input_parameters_sha256(params: Optional[ExodusPatentParameters] = None) -> str:
    if params is None:
        params = _trusted_fig21_params()
    return _canonical_sha256({
        "params": asdict(params),
        "predeclared_criteria": TRUSTED_PREDECLARED_CRITERIA,
        **TRUSTED_STUDY_INPUT_SPEC,
    })


def strip_nondeterministic_metadata(obj: Any) -> Any:
    if isinstance(obj, dict):
        return {
            k: strip_nondeterministic_metadata(v)
            for k, v in obj.items()
            if k not in NONDETERMINISTIC_KEYS
        }
    if isinstance(obj, list):
        return [strip_nondeterministic_metadata(v) for v in obj]
    return obj


def _propagated_observed_order_p_atol(
    expected_record: Dict[str, Any],
    actual_record: Dict[str, Any],
    rtol: float,
    base_atol: float,
) -> float:
    """Compute first-order propagated conditioning tolerance for observed_order_p.

    Active ONLY during cross-platform full-regeneration comparison when:
      1) Both records have valid 3-level values_n and refinement_ratios, AND
      2) Every force value in values_n ALREADY passes strict (rtol, base_atol).
    Strictly hard-capped at OBSERVED_ORDER_P_PROPAGATED_MAX_ATOL (1e-4).
    """
    v_exp = expected_record.get("values_n")
    v_act = actual_record.get("values_n")
    r_exp = expected_record.get("refinement_ratios")
    if (
        not isinstance(v_exp, (list, tuple))
        or not isinstance(v_act, (list, tuple))
        or not isinstance(r_exp, (list, tuple))
        or len(v_exp) < 3
        or len(v_act) != len(v_exp)
        or len(r_exp) < 2
    ):
        return base_atol
    try:
        fe3 = [float(x) for x in v_exp[-3:]]
        fa3 = [float(x) for x in v_act[-3:]]
        re2 = [float(x) for x in r_exp[-2:]]
    except (TypeError, ValueError):
        return base_atol
    if not all(math.isfinite(x) for x in fe3 + fa3 + re2):
        return base_atol
    if not all(math.isclose(e, a, rel_tol=rtol, abs_tol=base_atol) for e, a in zip(fe3, fa3)):
        return base_atol
    d12 = abs(fe3[1] - fe3[0])
    d23 = abs(fe3[2] - fe3[1])
    r_eff = min(re2)
    if d12 <= 0.0 or d23 <= 0.0 or r_eff <= 1.0:
        return base_atol
    max_df = max(abs(e - a) for e, a in zip(fe3, fa3))
    eff_df = max(max_df, OBSERVED_ORDER_P_SOLVER_DF_FLOOR_N)
    dp_prop = (2.0 * eff_df) * (1.0 / d12 + 1.0 / d23) / abs(math.log(r_eff))
    return min(OBSERVED_ORDER_P_PROPAGATED_MAX_ATOL, max(base_atol, 5.0 * dp_prop))


def compare_stripped_payloads(
    expected: Any,
    actual: Any,
    path: str = "root",
    rtol: float = REGEN_RTOL,
    atol: float = REGEN_ATOL,
    allow_propagated_order_p_tol: bool = False,
) -> List[str]:
    diffs: List[str] = []
    if isinstance(expected, dict) and isinstance(actual, dict):
        exp_keys = set(expected.keys())
        act_keys = set(actual.keys())
        for k in sorted(exp_keys - act_keys):
            diffs.append(f"{path}.{k}: missing in actual")
        for k in sorted(act_keys - exp_keys):
            diffs.append(f"{path}.{k}: unexpected in actual")
        for k in sorted(exp_keys & act_keys):
            child_atol = atol
            if (
                allow_propagated_order_p_tol
                and k == "observed_order_p"
                and isinstance(expected[k], (int, float))
                and isinstance(actual[k], (int, float))
                and not isinstance(expected[k], bool)
                and not isinstance(actual[k], bool)
            ):
                child_atol = _propagated_observed_order_p_atol(expected, actual, rtol, atol)
            diffs.extend(
                compare_stripped_payloads(
                    expected[k],
                    actual[k],
                    f"{path}.{k}",
                    rtol=rtol,
                    atol=child_atol,
                    allow_propagated_order_p_tol=allow_propagated_order_p_tol,
                )
            )
        return diffs
    if isinstance(expected, (list, tuple)) and isinstance(actual, (list, tuple)):
        if len(expected) != len(actual):
            diffs.append(f"{path}: length mismatch {len(expected)} != {len(actual)}")
            return diffs
        for idx, (e_item, a_item) in enumerate(zip(expected, actual)):
            diffs.extend(
                compare_stripped_payloads(
                    e_item,
                    a_item,
                    f"{path}[{idx}]",
                    rtol=rtol,
                    atol=atol,
                    allow_propagated_order_p_tol=allow_propagated_order_p_tol,
                )
            )
        return diffs
    if isinstance(expected, bool) or isinstance(actual, bool):
        if expected is not actual:
            diffs.append(f"{path}: bool mismatch {expected!r} != {actual!r}")
        return diffs
    if isinstance(expected, (int, float)) and isinstance(actual, (int, float)):
        fe, fa = float(expected), float(actual)
        if not math.isclose(fe, fa, rel_tol=rtol, abs_tol=atol):
            diffs.append(f"{path}: numeric mismatch {fe:.12e} != {fa:.12e} (diff={abs(fe - fa):.3e})")
        return diffs
    if expected != actual:
        diffs.append(f"{path}: value mismatch {expected!r} != {actual!r}")
    return diffs


def verify_historical_artifacts_immutability() -> Dict[str, Dict[str, str]]:
    """Verify preserved historical R10, R11, and R12 evidence artifacts remain untouched and valid."""
    verified: Dict[str, Dict[str, str]] = {}
    for label, spec in HISTORICAL_ARTIFACTS.items():
        p = REPO_ROOT / spec["path"]
        if not p.exists():
            raise AssertionError(f"Historical {label.upper()} artifact missing: {p}")
        raw_bytes = p.read_bytes()
        file_sha = hashlib.sha256(raw_bytes).hexdigest()
        if file_sha != spec["expected_file_sha256"]:
            raise AssertionError(
                f"Historical {label.upper()} artifact modified! "
                f"file_sha256={file_sha} != expected={spec['expected_file_sha256']}"
            )
        parsed = json.loads(raw_bytes.decode("utf-8"))
        if not isinstance(parsed, dict) or "artifact_sha256" not in parsed or "payload" not in parsed:
            raise AssertionError(f"Historical {label.upper()} artifact top-level schema invalid")
        _check_recursive_finiteness(parsed["payload"])
        computed_payload_sha = _canonical_sha256(parsed["payload"])
        if parsed["artifact_sha256"] != spec["expected_payload_sha256"] or computed_payload_sha != spec["expected_payload_sha256"]:
            raise AssertionError(
                f"Historical {label.upper()} payload digest mismatch! "
                f"recorded={parsed['artifact_sha256']}, computed={computed_payload_sha}, "
                f"expected={spec['expected_payload_sha256']}"
            )
        verified[label] = {
            "path": spec["path"],
            "file_sha256": file_sha,
            "payload_sha256": computed_payload_sha,
            "status": "IMMUTABLE_HISTORICAL_VERIFIED",
        }
    return verified


def _build_exact_reference_adversarial_regression_evidence() -> Dict[str, Any]:
    """Deterministically execute key P2-R13-F1 through P2-R17-F1 exact-reference adversarial regressions for R18 evidence."""
    hs = (0.004, 0.002, 0.001)
    zeros = (0.0, 0.0, 0.0)
    vals_5e13 = (5e-13, 5e-13, 5e-13)
    res_5e16 = (5e-16, 5e-16, 5e-16)
    hs4 = (0.008, 0.004, 0.002, 0.001)
    v4 = (0.0, 0.0, 0.0, 0.0)
    r4_z = (0.0, 0.0, 0.0, 0.0)
    r4_nz = (5e-16, 0.0, 0.0, 0.0)
    r4_subfn = (1e-17, 0.0, 0.0, 0.0)
    hs5 = (0.016, 0.008, 0.004, 0.002, 0.001)
    v5 = (0.0, 0.0, 0.0, 0.0, 0.0)
    r5_z = (0.0, 0.0, 0.0, 0.0, 0.0)
    r5_nz = (1e-17, 5e-16, 0.0, 0.0, 0.0)
    cfg_sha = hashlib.sha256(b"p2_r18_evidence_synthetic_sym_cfg").hexdigest()

    def _summarize(rec) -> Dict[str, Any]:
        return {
            "qualification_status": rec.qualification_status,
            "error_estimate_classification": rec.error_estimate_classification,
            "is_validated_bound": bool(rec.is_validated_bound),
            "is_asymptotic_qualified": bool(rec.is_asymptotic_qualified),
            "is_synthetic_fixture_record": bool(rec.is_synthetic_fixture_record),
            "gci_error_estimate_n": rec.gci_error_estimate_n,
            "derived_reference_n": rec.derived_reference_n,
            "observed_bias_vs_reference_n": rec.observed_bias_vs_reference_n,
            "supplied_vs_derived_discrepancy_n": rec.supplied_vs_derived_discrepancy_n,
            "total_reference_comparison_error_n": rec.total_reference_comparison_error_n,
            "reference_verification_mode": rec.reference_verification_mode,
        }

    def _summarize_direct(vr) -> Dict[str, Any]:
        return {
            "is_valid": bool(vr.is_valid),
            "is_applicability_verified": bool(vr.is_applicability_verified),
            "is_production_certified": bool(vr.is_production_certified),
            "is_exact_reference_match": bool(vr.is_exact_reference_match),
            "verification_mode": vr.verification_mode,
            "reject_reason": vr.reject_reason,
            "derived_reference_n": vr.derived_reference_n,
            "max_per_level_residual_n": vr.max_per_level_residual_n,
            "per_level_residual_evidence_complete": bool(vr.per_level_residual_evidence_complete),
        }

    def _make_sym_ctx(vals, res, hs_use=hs, geom_override=None, cert_cls="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE"):
        geom = geom_override or {
            "electrode_x_positions_m": (-0.01, 0.01),
            "electrode_voltages_v": (-25000.0, 25000.0),
            "blade_symmetry_max_asymmetry_m": 0.0,
            "boundary_symmetry_max_asymmetry_m": 0.0,
            "dielectric_symmetry_max_asymmetry_m": 0.0,
            "is_finite_3d_asymmetric_article": False,
        }
        levels = tuple(
            PerLevelSolveEvidence(f"r16_ev_lvl_{i+1}", float(h), float(v), float(r), cfg_sha)
            for i, (h, v, r) in enumerate(zip(hs_use, vals, res))
        )
        base = EvaluatedReferenceApplicabilityContext(
            configuration_id="r16_evidence_synthetic_sym_bvp",
            configuration_sha256=cfg_sha,
            dimensionality_and_idealization="EXACT_ODD_INVERSION_SYMMETRIC_3D_BVP",
            physical_geometry=geom,
            excitation_voltage_v=25000.0,
            boundary_condition_summary="dirichlet_symmetric_odd_inversion",
            quantity_name="symmetric_net_force_x",
            force_component="x",
            sign_convention="odd_inversion_net_force_x_antisymmetric_under_x_to_minus_x",
            per_level_solves=levels,
            solver_force_error_is_certified_bound=True,
            certified_residual_classification=cert_cls,
        )
        return EvaluatedReferenceApplicabilityContext(
            **{**base.__dict__, "applicability_evidence_sha256": compute_canonical_reference_applicability_sha256(base)}
        )

    prov_5e13 = {
        "reference_id": "symmetry_odd_inversion_exact_zero",
        "derivation_source": "symmetry",
        "reference_value_n": 5e-13,
        "reference_uncertainty_n": 0.0,
        "is_independently_verified": True,
        "is_closed_form_exact": True,
        "geometry_parameters": {"symmetric_geometry": True},
    }
    prov_zero = ExactReferenceProvenance(
        reference_id="symmetry_odd_inversion_exact_zero",
        derivation_source="odd_symmetry_inversion",
        reference_value_n=0.0,
        reference_uncertainty_n=0.0,
        is_independently_verified=True,
        is_closed_form_exact=True,
        geometry_parameters={"symmetric_geometry": True},
    )
    good_ctx = _make_sym_ctx(zeros, zeros)
    ctx4_z = _make_sym_ctx(v4, r4_z, hs_use=hs4)
    ctx4_nz = _make_sym_ctx(v4, r4_nz, hs_use=hs4)
    ctx4_subfn = _make_sym_ctx(v4, r4_subfn, hs_use=hs4)
    ctx5_z = _make_sym_ctx(v5, r5_z, hs_use=hs5)
    ctx5_nz = _make_sym_ctx(v5, r5_nz, hs_use=hs5)
    malformed_ctx = replace(ctx4_z, per_level_solves=("bad0", "bad1", "bad2", "bad3"))
    ctx4_short_5e16 = replace(ctx4_nz, per_level_solves=ctx4_nz.per_level_solves[:2])
    ctx4_1e30 = _make_sym_ctx(v4, (1e-30, 0.0, 0.0, 0.0), hs_use=hs4)
    ctx4_short_1e30 = replace(ctx4_1e30, per_level_solves=ctx4_1e30.per_level_solves[:2])
    ctx4_short_1e17 = replace(ctx4_subfn, per_level_solves=ctx4_subfn.per_level_solves[:2])
    ctx4_short_zero = replace(ctx4_z, per_level_solves=ctx4_z.per_level_solves[:2])
    ctx3_z = _make_sym_ctx(zeros, zeros, hs_use=hs)
    ctx3_5e16 = _make_sym_ctx(zeros, (5e-16, 0.0, 0.0), hs_use=hs)
    ctx3_1e17 = _make_sym_ctx(zeros, (1e-17, 0.0, 0.0), hs_use=hs)
    ctx3_1e30 = _make_sym_ctx(zeros, (1e-30, 0.0, 0.0), hs_use=hs)

    return {
        "counterexample_5e13_raw": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs, values_n=vals_5e13, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=5e-13,
            independent_exact_reference_provenance=prov_5e13,
        )),
        "counterexample_5e13_with_context": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs, values_n=vals_5e13, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=5e-13,
            independent_exact_reference_provenance=prov_5e13,
            evaluated_applicability_context=_make_sym_ctx(vals_5e13, zeros),
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "malformed_flag_string_false": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs, values_n=zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=good_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture="false",
        )),
        "malformed_flag_int_1": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs, values_n=zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=good_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=1,
        )),
        "per_level_residual_5e16_vs_caller_zero": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs, values_n=zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=_make_sym_ctx(zeros, res_5e16),
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "caller_residual_5e16_vs_per_level_zero": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs, values_n=zeros, solver_residual_forces_n=res_5e16,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=good_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "unrecognized_classification_unknown": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs, values_n=zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=good_ctx,
            solver_residual_classification="UNKNOWN",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "unrecognized_classification_empty": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs, values_n=zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=good_ctx,
            solver_residual_classification="",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "direct_verifier_missing_sequences": _summarize_direct(verify_trusted_exact_reference(
            quantity_name="symmetric_net_force_x", supplied_reference_n=0.0,
            raw_provenance=prov_zero, evaluated_applicability_context=good_ctx,
            allow_synthetic_exact_reference_fixture=True,
        )),
        "direct_verifier_partial_sequences": _summarize_direct(verify_trusted_exact_reference(
            quantity_name="symmetric_net_force_x", supplied_reference_n=0.0,
            raw_provenance=prov_zero, evaluated_applicability_context=good_ctx,
            grid_spacings_m=hs, values_n=zeros, solver_residual_forces_n=None,
            allow_synthetic_exact_reference_fixture=True,
        )),
        "forged_symmetry_on_asymmetric_geometry": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs, values_n=zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=_make_sym_ctx(
                zeros, zeros,
                geom_override={
                    "electrode_x_positions_m": (-0.01, 0.015),
                    "electrode_voltages_v": (-25000.0, 25000.0),
                    "blade_symmetry_max_asymmetry_m": 0.005,
                    "boundary_symmetry_max_asymmetry_m": 0.0,
                    "dielectric_symmetry_max_asymmetry_m": 0.0,
                    "is_finite_3d_asymmetric_article": True,
                },
            ),
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "algebraic_residual_proxy_alone": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs, values_n=zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=good_ctx,
            solver_residual_classification="ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "production_default_mode_on_genuine_context": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs, values_n=zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=good_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=False,
        )),
        "synthetic_fixture_opt_in_on_genuine_context": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs, values_n=zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=good_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "original_1_1_1_ref_2_tol_1_preserved": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs, values_n=(1.0, 1.0, 1.0), solver_residual_forces_n=zeros,
            quantity_name="blade", independent_exact_reference_n=2.0, exact_reference_tol_n=1.0,
            independent_exact_reference_provenance=prov_zero,
        )),
        "four_level_coarsest_residual_5e16_matching": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_nz,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_nz,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "five_level_earlier_residuals_1e17_5e16_matching": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs5, values_n=v5, solver_residual_forces_n=r5_nz,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx5_nz,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "four_level_sub_femtonewton_1e17_matching": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_subfn,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_subfn,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "four_level_app_5e16_vs_caller_zero_mismatch": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_nz,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "four_level_caller_5e16_vs_app_zero_mismatch": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_nz,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "four_level_all_zero_synthetic_positive_control": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "five_level_all_zero_synthetic_positive_control": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs5, values_n=v5, solver_residual_forces_n=r5_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx5_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "four_level_all_zero_production_default_rejected": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=False,
        )),
        "malformed_per_level_solves_string_entries_no_attribute_error": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=malformed_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r17_short_applicability_tuple_5e16_preserved": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_short_5e16,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r17_short_applicability_tuple_1e30_preserved": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_short_1e30,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r17_short_applicability_tuple_all_zero_null": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_short_zero,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r17_caller_none_before_5e16_preserved": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=(None, 5e-16, 0.0, 0.0),
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r17_caller_5e16_before_none_preserved": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=(5e-16, None, 0.0, 0.0),
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r17_caller_none_before_1e30_preserved": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=(None, 1e-30, 0.0, 0.0),
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r17_caller_1e17_before_none_preserved": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=(1e-17, None, 0.0, 0.0),
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r17_caller_none_all_zero_null": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=(None, 0.0, 0.0, 0.0),
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r17_both_sides_invalid_caller_1e17_vs_app_5e16_max_preserved": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=(None, 1e-17, 0.0, 0.0),
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_nz,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r17_both_sides_invalid_caller_5e16_vs_short_app_1e17_max_preserved": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=(5e-16, None, 0.0, 0.0),
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_short_1e17,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r18_direct_verifier_3vs4_all_zero": _summarize_direct(verify_trusted_exact_reference(
            quantity_name="symmetric_net_force_x", supplied_reference_n=0.0,
            raw_provenance=prov_zero, evaluated_applicability_context=ctx3_z,
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r18_direct_verifier_3vs4_5e16": _summarize_direct(verify_trusted_exact_reference(
            quantity_name="symmetric_net_force_x", supplied_reference_n=0.0,
            raw_provenance=prov_zero, evaluated_applicability_context=ctx3_5e16,
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r18_3vs4_all_zero_null": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx3_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r18_3vs4_app_5e16_partial_diagnostic": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx3_5e16,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r18_3vs4_app_1e17_partial_diagnostic": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx3_1e17,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r18_3vs4_app_1e30_partial_diagnostic": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx3_1e30,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r18_3vs4_caller_5e16_partial_diagnostic": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_nz,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx3_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r18_3vs4_both_sides_app_5e16_vs_caller_1e17": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_subfn,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx3_5e16,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r18_3vs4_both_sides_caller_5e16_vs_app_1e17": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_nz,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx3_1e17,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r18_4vs5_all_zero_null": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs5, values_n=v5, solver_residual_forces_n=r5_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r18_4vs5_app_5e16_partial_diagnostic": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs5, values_n=v5, solver_residual_forces_n=r5_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_nz,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r18_4vs3_extra_app_all_zero_null": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs, values_n=zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r18_4vs3_extra_app_5e16_partial_diagnostic": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs, values_n=zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx4_nz,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r18_early_mode_3vs4_all_zero_null": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx3_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture="false",
        )),
        "r18_early_mode_3vs4_app_5e16_partial_diagnostic": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx3_5e16,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture="false",
        )),
        "r18_early_tol_3vs4_all_zero_null": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            exact_reference_tol_n=1.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx3_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
        "r18_early_tol_3vs4_app_5e16_partial_diagnostic": _summarize(compute_multilevel_convergence_metrics(
            grid_spacings_m=hs4, values_n=v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x", independent_exact_reference_n=0.0,
            exact_reference_tol_n=1.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx3_5e16,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )),
    }


def _build_r17_to_r18_comparison(
    r17_path: Path,
    fig21_full: Dict[str, Any],
    directional_axial: Dict[str, Any],
    step_sens: Dict[str, Any],
    gate_eval: Dict[str, Any],
) -> Dict[str, Any]:
    r17_raw = json.loads(r17_path.read_text(encoding="utf-8"))
    r17_p = r17_raw["payload"]
    r17_f21 = r17_p["fig21_101p6mm_full_article_convergence"]
    r17_s3 = r17_f21["solves"][-1]
    r17_d3 = r17_f21["per_grid_domain_studies"][-1]
    r17_ax3 = r17_p["fig21_101p6mm_directional_axial_study"]["matched_finest_lateral_axial_provenance"]
    r17_ct = r17_p["fig21_101p6mm_directional_axial_study"]["directional_cross_term_interactions"]
    r17_step = r17_p["fig21_electrode_vw_step_sensitivity_k2"]
    r17_gate = r17_p["central_discrimination_gate_evaluation"]

    r18_s3 = fig21_full["solves"][-1]
    r18_d3 = fig21_full["per_grid_domain_studies"][-1]
    r18_ax3 = directional_axial["matched_finest_lateral_axial_provenance"]
    r18_ct = directional_axial["directional_cross_term_interactions"]

    def _delta(a: float, b: float) -> Dict[str, float]:
        return {
            "r17": float(a),
            "r18": float(b),
            "delta_r18_minus_r17": float(b - a),
        }

    return {
        "historical_r17_evidence_path": "docs/evidence/p2_r17_full_article_evidence.json",
        "historical_r17_canonical_sha256": str(r17_raw["artifact_sha256"]),
        "historical_r17_raw_file_sha256": hashlib.sha256(r17_path.read_bytes()).hexdigest(),
        "physics_delta_explanation": (
            "P2 R18 strictly scopes changes to P2-R17-F1 (distinguishing local applicability container "
            "structural validity from complete residual coverage relative to evaluated solve sequence "
            "cardinality, enforcing per_level_residual_evidence_complete=False on every cardinality mismatch "
            "and early mode/tolerance rejection path, retaining null comparison error for incomplete/mismatched "
            "all-zero evidence while preserving valid positive residual observations as explicitly labeled "
            "partial diagnostics) without altering any 3D finite-volume PDE solver, boundary condition, "
            "quadrature, virtual-work, or ordinary finest-triplet Richardson convergence formulation; "
            "therefore all FIG. 21 physical solver observables reproduce R17 with zero delta."
        ),
        "finest_k3_h1_and_electrode_ledgers_n": {
            "h1_3d_literal_eq11_force_n": _delta(r17_s3["h1_3d_literal_eq11_force_n"], r18_s3["h1_3d_literal_eq11_force_n"]),
            "h1_3d_half_factor_force_n": _delta(r17_s3["h1_3d_half_factor_force_n"], r18_s3["h1_3d_half_factor_force_n"]),
            "blade_contour_x_n": _delta(r17_s3["blade_force_x_n"], r18_s3["blade_force_x_n"]),
            "blade_virtual_work_x_n": _delta(r17_s3["blade_virtual_work_x_n"], r18_s3["blade_virtual_work_x_n"]),
            "blade_direct_x_n": _delta(r17_s3["blade_direct_surface_force_x_n"], r18_s3["blade_direct_surface_force_x_n"]),
            "ground_contour_x_n": _delta(r17_s3["ground_force_x_n"], r18_s3["ground_force_x_n"]),
            "ground_virtual_work_x_n": _delta(r17_s3["ground_virtual_work_x_n"], r18_s3["ground_virtual_work_x_n"]),
            "ground_direct_x_n": _delta(r17_s3["ground_direct_surface_force_x_n"], r18_s3["ground_direct_surface_force_x_n"]),
            "ledger_1_contour_plus_kh_plus_wall_n": _delta(r17_s3["net_system_force_x_n"], r18_s3["net_system_force_x_n"]),
            "ledger_2_vw_plus_shared_wall_n": _delta(r17_s3["net_virtual_work_ledger_x_n"], r18_s3["net_virtual_work_ledger_x_n"]),
            "ledger_3_direct_plus_kh_plus_wall_n": _delta(r17_s3["net_direct_kh_ledger_x_n"], r18_s3["net_direct_kh_ledger_x_n"]),
            "ledger_4_article_box_plus_wall_n": _delta(r17_s3["net_article_plus_wall_ledger_x_n"], r18_s3["net_article_plus_wall_ledger_x_n"]),
        },
        "vw_and_domain_invariance": {
            "r18_axial_k3_uncomputed_ledgers": list(r18_ax3["uncomputed_ledgers"]),
            "r18_domain_k3_uncomputed_quantities": list(r18_d3["uncomputed_quantities"]),
            "domain_k3_observed_shift_n": _delta(r17_d3["observed_shift_from_evaluated_to_largest_n"], r18_d3["observed_shift_from_evaluated_to_largest_n"]),
            "cross_term_k2_to_k3_net_vw_n": _delta(
                r17_ct["klat_2_to_3_kz_1_to_2"]["net_virtual_work_cross_interaction_n"],
                r18_ct["klat_2_to_3_kz_1_to_2"]["net_virtual_work_cross_interaction_n"],
            ),
            "electrode_vw_step_sens_k2_max_abs_n": _delta(r17_step["max_abs_step_diff_n"], step_sens["max_abs_step_diff_n"]),
        },
        "discrimination_gate_and_budget": {
            "r17_is_resolved": bool(r17_gate["is_resolved"]),
            "r18_is_resolved": bool(gate_eval["is_resolved"]),
            "r18_qualification_mode": str(gate_eval["uncertainty_budget_summary"]["qualification_mode"]),
            "r18_combined_rss_n": gate_eval["combined_uncertainty_rss_n"],
            "r18_conservative_linear_n": gate_eval["conservative_uncertainty_linear_n"],
            "r18_covariance_exception_enabled": bool(gate_eval["uncertainty_budget_summary"]["covariance_exception_enabled"]),
            "known_partial_rss_n": _delta(
                r17_gate["uncertainty_budget_summary"]["known_components_partial_rss_n"],
                gate_eval["uncertainty_budget_summary"]["known_components_partial_rss_n"],
            ),
            "known_partial_linear_n": _delta(
                r17_gate["uncertainty_budget_summary"]["known_components_partial_linear_n"],
                gate_eval["uncertainty_budget_summary"]["known_components_partial_linear_n"],
            ),
        },
    }


def _evaluate_gate_from_study_data(
    params: ExodusPatentParameters,
    input_params_sha256: str,
    diel_bench: Dict[str, Any],
    fig21_full: Dict[str, Any],
    directional_axial: Dict[str, Any],
) -> Dict[str, Any]:
    """Deterministic centralized PRODUCTION gate evaluation directly from raw study outputs (P2-R12-F1)."""
    finest_solve = fig21_full["solves"][-1]
    finest_domain = fig21_full["per_grid_domain_studies"][-1]
    matched_axial = directional_axial["matched_finest_lateral_axial_provenance"]

    solve_id = f"fig21_101p6mm_k{finest_solve['refinement_level']}_kz{finest_solve['z_refinement_level']}_1p0x"

    lin_alg_proxy_n = float(abs(finest_solve["blade_force_x_n"]) * finest_solve["solver_residual"])
    closure_res_n = float(abs(finest_solve["net_system_force_x_n"]))
    mesh_err_n = float(
        fig21_full["max_qualified_core_mesh_error_n"]
        if fig21_full["max_qualified_core_mesh_error_n"] is not None
        else fig21_full["max_core_diagnostic_envelope_n"]
    )
    axial_err_n = float(matched_axial["reported_uncertainty_n"])
    domain_err_n = float(
        finest_domain["validated_domain_bound_n"]
        if finest_domain["validated_domain_bound_n"] is not None
        else finest_domain["observed_shift_from_evaluated_to_largest_n"]
    )

    diel_three_way_ok = bool(
        diel_bench["passes_predeclared_closure_tolerance"]
        and fig21_full["dielectric_three_way_contracts"]
        and finest_solve["dielectric_three_way_rel_discrepancy"] is not None
        and finest_solve["dielectric_three_way_rel_discrepancy"] <= DIELECTRIC_CLOSURE_REL_TOL
    )
    whole_body_status = (
        "CONFORMING_THREE_WAY_DIELECTRIC_AND_ELECTRODE_VW_AUDITED_MODEL_PARAMS_UNBOUNDED"
        if diel_three_way_ok
        else "UNVERIFIED_DIELECTRIC_CLOSURE_EXCEEDS_TOLERANCE"
    )

    solve_ctx = EvaluatedSolveContext(
        blade_length_m=float(params.blade_length_m),
        refinement_level=int(finest_solve["refinement_level"]),
        clearance_multiplier=1.0,
        lateral_dx_m=float(finest_solve["effective_lateral_h_m"]),
        lateral_dy_m=float(finest_solve["effective_lateral_h_m"]),
        axial_dz_m=float(finest_solve["effective_axial_dz_m"]),
        solve_id=solve_id,
        z_refinement_level=int(finest_solve["z_refinement_level"]),
        input_parameters_sha256=input_params_sha256,
    )

    mesh_prov = NumericalQualificationProvenance(
        provenance_type="mesh_convergence",
        num_levels=len(fig21_full["solves"]),
        is_qualified=bool(fig21_full["all_core_bodies_asymptotically_qualified"]),
        bound_classification=(
            "RICHARDSON_GCI_ESTIMATE_NOT_MATHEMATICAL_GUARANTEED_BOUND"
            if fig21_full["all_core_bodies_asymptotically_qualified"]
            else "UNQUALIFIED_DIAGNOSTIC_ENVELOPE_ONLY"
        ),
        reported_uncertainty_n=mesh_err_n,
        blade_length_m=float(params.blade_length_m),
        matched_lateral_level=int(finest_solve["refinement_level"]),
        z_refinement_level=int(finest_solve["z_refinement_level"]),
        referenced_clearance_multiplier=1.0,
        fixed_lateral_dx_m=float(finest_solve["effective_lateral_h_m"]),
        fixed_lateral_dy_m=float(finest_solve["effective_lateral_h_m"]),
        fixed_axial_dz_m=float(finest_solve["effective_axial_dz_m"]),
        solve_id=solve_id,
        input_parameters_sha256=input_params_sha256,
        evidence_source="run_conforming_fig21_full_article_convergence_study",
        evidence_artifact_sha256=input_params_sha256,
        qualification_scope="production",
    )

    domain_prov = NumericalQualificationProvenance(
        provenance_type="domain_truncation",
        num_levels=len(finest_domain["clearance_multipliers"]),
        is_qualified=bool(finest_domain["domain_truncation_bound_is_qualified"]),
        bound_classification=str(finest_domain["bound_classification"]),
        reported_uncertainty_n=domain_err_n,
        blade_length_m=float(params.blade_length_m),
        matched_lateral_level=int(finest_solve["refinement_level"]),
        z_refinement_level=int(finest_solve["z_refinement_level"]),
        referenced_clearance_multiplier=float(finest_domain["evaluated_clearance_multiplier"]),
        fixed_lateral_dx_m=float(finest_solve["effective_lateral_h_m"]),
        fixed_lateral_dy_m=float(finest_solve["effective_lateral_h_m"]),
        fixed_axial_dz_m=float(finest_solve["effective_axial_dz_m"]),
        solve_id=solve_id,
        input_parameters_sha256=input_params_sha256,
        evidence_source="qualify_domain_clearance_sweep",
        evidence_artifact_sha256=input_params_sha256,
        qualification_scope="production",
    )

    axial_prov_bound = dict(matched_axial)
    axial_prov_bound["solve_id"] = solve_id
    axial_prov_bound["input_parameters_sha256"] = input_params_sha256
    axial_prov_bound["z_refinement_level"] = int(finest_solve["z_refinement_level"])
    axial_prov_bound["referenced_clearance_multiplier"] = 1.0
    axial_prov_bound["evidence_artifact_sha256"] = input_params_sha256
    axial_prov_bound["qualification_scope"] = "production"

    (
        is_resolved,
        phys_status,
        is_conserved,
        cons_status,
        rss_n,
        lin_n,
        budget_summary,
    ) = evaluate_physical_scale_discrimination_gate(
        linear_algebra_solver_residual_n=lin_alg_proxy_n,
        discrete_momentum_closure_residual_n=closure_res_n,
        mesh_force_discretization_uncertainty_n=mesh_err_n,
        domain_boundary_clearance_uncertainty_n=domain_err_n,
        missing_parameter_model_uncertainty_n=None,
        relative_residual=finest_solve["relative_closure_residual"],
        whole_body_status=whole_body_status,
        discriminating_threshold_n=DISCRIMINATING_THRESHOLD_N,
        missing_parameter_model_is_bounded=False,
        z_mesh_discretization_uncertainty_n=axial_err_n,
        mesh_error_is_qualified=False,
        axial_error_is_qualified=False,
        domain_bound_is_qualified=bool(finest_domain["domain_truncation_bound_is_qualified"]),
        axial_study_provenance=axial_prov_bound,
        mesh_qualification_provenance=mesh_prov,
        domain_qualification_provenance=domain_prov,
        evaluated_solve_context=solve_ctx,
        allow_synthetic_test_fixture=False,  # Production strict registry mode!
    )

    return {
        "is_resolved": is_resolved,
        "physical_scale_discrimination_status": phys_status,
        "is_conserved_to_discriminating_threshold": is_conserved,
        "conservation_status": cons_status,
        "whole_body_status": whole_body_status,
        "combined_uncertainty_rss_n": rss_n,
        "conservative_uncertainty_linear_n": lin_n,
        "uncertainty_budget_summary": budget_summary,
    }


def _reconstruct_and_verify_directional_axial(directional_axial: Dict[str, Any]) -> None:
    """Reconstruct ALL per-lateral axial records AND all 16 directional cross-terms from raw_solves_by_klat_kz."""
    raw_solves = directional_axial.get("raw_solves_by_klat_kz")
    if not isinstance(raw_solves, dict) or not raw_solves:
        raise AssertionError("directional_axial missing raw_solves_by_klat_kz linked solves")

    lateral_levels = directional_axial["lateral_levels"]
    z_levels_by_lat = directional_axial["z_levels_by_lateral"]
    axial_by_lat = directional_axial["axial_studies_by_lateral_level"]

    qty_fields = {
        "blade": "blade_force_x_n",
        "blade_direct": "blade_direct_surface_force_x_n",
        "blade_virtual_work": "blade_virtual_work_x_n",
        "ground": "ground_force_x_n",
        "ground_direct": "ground_direct_surface_force_x_n",
        "ground_virtual_work": "ground_virtual_work_x_n",
        "dielectric_kh": "dielectric_interface_kh_x_n",
        "dielectric_contour": "dielectric_contour_diff_x_n",
        "dielectric_virtual_work": "dielectric_virtual_work_x_n",
        "wall": "physical_wall_reaction_x_n",
        "net": "net_system_force_x_n",
        "net_virtual_work": "net_virtual_work_ledger_x_n",
        "net_direct_kh": "net_direct_kh_ledger_x_n",
        "net_article_plus_wall": "net_article_plus_wall_ledger_x_n",
        "h1_literal": "h1_3d_literal_eq11_force_n",
        "h1_half_factor": "h1_3d_half_factor_force_n",
    }

    expected_all_elec_closure = (
        "blade", "blade_direct", "blade_virtual_work",
        "ground", "ground_direct", "ground_virtual_work",
        "dielectric_kh", "dielectric_contour", "dielectric_virtual_work",
        "wall", "net", "net_virtual_work", "net_direct_kh", "net_article_plus_wall",
    )

    for k_lat in lateral_levels:
        k_str = str(k_lat)
        z_lvls = z_levels_by_lat[k_str]
        solves_k = [raw_solves[f"klat_{k_lat}_kz_{kz}"] for kz in z_lvls]
        dz_levels = [s["effective_axial_dz_m"] for s in solves_k]
        ratios = [dz_levels[i] / dz_levels[i + 1] for i in range(len(dz_levels) - 1)]
        res_proxies = [abs(s["blade_force_x_n"]) * s["solver_residual"] for s in solves_k]

        body_map: Dict[str, List[float]] = {}
        for q_name, f_key in qty_fields.items():
            if all(s.get(f_key) is not None for s in solves_k):
                body_map[q_name] = [float(s[f_key]) for s in solves_k]

        uncomputed_k = [b for b in expected_all_elec_closure if b not in body_map]
        recomp_records = {
            name: json.loads(
                json.dumps(
                    asdict(
                        compute_multilevel_convergence_metrics(
                            grid_spacings_m=dz_levels,
                            values_n=vals,
                            solver_residual_forces_n=res_proxies,
                            quantity_name=f"axial_klat{k_lat}_{name}",
                            solver_residual_classification="ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND",
                        )
                    )
                )
            )
            for name, vals in body_map.items()
        }
        rec_k = axial_by_lat[f"k_lat_{k_lat}"]
        if rec_k["uncomputed_ledgers"] != uncomputed_k:
            raise AssertionError(f"Tampered axial uncomputed_ledgers at k_lat={k_lat}")
        if uncomputed_k and rec_k["all_electrode_and_closure_bodies_qualified"]:
            raise AssertionError(f"Broad qualification illegally True despite uncomputed ledgers at k_lat={k_lat}")
        if compare_stripped_payloads(rec_k["dz_levels_m"], dz_levels, path=f"axial.k_lat_{k_lat}.dz_levels_m", rtol=1e-12, atol=1e-12):
            raise AssertionError(f"Tampered axial dz_levels_m for k_lat={k_lat}")
        if compare_stripped_payloads(rec_k["refinement_ratios"], ratios, path=f"axial.k_lat_{k_lat}.ratios", rtol=1e-12, atol=1e-12):
            raise AssertionError(f"Tampered axial refinement_ratios for k_lat={k_lat}")
        diffs_rec = compare_stripped_payloads(
            rec_k["per_body_records"], recomp_records, path=f"axial.k_lat_{k_lat}.per_body_records", rtol=1e-12, atol=1e-12
        )
        if diffs_rec:
            raise AssertionError(f"Tampered axial per_body_records at k_lat={k_lat}: {diffs_rec[:3]}")

        core_axial = ("blade", "ground", "dielectric_kh", "wall", "net")
        all_qual = all(recomp_records[b]["is_asymptotic_qualified"] for b in core_axial)
        all_h1_qual = all(recomp_records[b]["is_asymptotic_qualified"] for b in ("h1_literal", "h1_half_factor"))
        all_elec_qual = bool(
            len(uncomputed_k) == 0
            and all(recomp_records[b]["is_asymptotic_qualified"] for b in expected_all_elec_closure)
        )
        max_qual = float(max(recomp_records[b]["gci_error_estimate_n"] for b in core_axial)) if all_qual else None
        max_diag = float(max(recomp_records[b]["diagnostic_finest_envelope_n"] for b in core_axial))
        max_all_diag = float(max(recomp_records[b]["diagnostic_finest_envelope_n"] for b in body_map))
        reported_u = max_qual if max_qual is not None else max_diag

        if rec_k["is_qualified"] is not all_qual:
            raise AssertionError(f"Tampered axial is_qualified at k_lat={k_lat}")
        if rec_k["all_h1_variants_qualified"] is not all_h1_qual:
            raise AssertionError(f"Tampered axial all_h1_variants_qualified at k_lat={k_lat}")
        if rec_k["all_electrode_and_closure_bodies_qualified"] is not all_elec_qual:
            raise AssertionError(f"Tampered axial all_electrode_and_closure_bodies_qualified at k_lat={k_lat}")
        if not math.isclose(rec_k["max_diagnostic_envelope_n"], max_diag, rel_tol=1e-12, abs_tol=1e-12):
            raise AssertionError(f"Tampered axial max_diagnostic_envelope_n at k_lat={k_lat}")
        if not math.isclose(rec_k["max_all_including_h1_and_direct_envelope_n"], max_all_diag, rel_tol=1e-12, abs_tol=1e-12):
            raise AssertionError(f"Tampered axial max_all_including_h1_and_direct_envelope_n at k_lat={k_lat}")
        if not math.isclose(rec_k["reported_uncertainty_n"], reported_u, rel_tol=1e-12, abs_tol=1e-12):
            raise AssertionError(f"Tampered axial reported_uncertainty_n at k_lat={k_lat}")

    finest_lat = lateral_levels[-1]
    match_diffs = compare_stripped_payloads(
        directional_axial["matched_finest_lateral_axial_provenance"],
        axial_by_lat[f"k_lat_{finest_lat}"],
        path="matched_finest_lateral_axial_provenance",
        rtol=1e-12,
        atol=1e-12,
    )
    if match_diffs:
        raise AssertionError(f"matched_finest_lateral_axial_provenance mismatch: {match_diffs[:3]}")

    recomp_cross_terms: Dict[str, Dict[str, Any]] = {}
    for idx in range(len(lateral_levels) - 1):
        k_lo, k_hi = lateral_levels[idx], lateral_levels[idx + 1]
        k1 = f"klat_{k_lo}_kz_1"
        k2 = f"klat_{k_lo}_kz_2"
        k3 = f"klat_{k_hi}_kz_1"
        k4 = f"klat_{k_hi}_kz_2"
        if all(key in raw_solves for key in (k1, k2, k3, k4)):
            pair_key = f"klat_{k_lo}_to_{k_hi}_kz_1_to_2"
            ct_map: Dict[str, Any] = {}
            computed_q: List[str] = []
            uncomputed_ct: List[str] = []
            for q_name, f_key in qty_fields.items():
                vals4 = [raw_solves[k][f_key] for k in (k1, k2, k3, k4)]
                if any(v is None for v in vals4):
                    uncomputed_ct.append(q_name)
                    continue
                dz_lo = float(vals4[1] - vals4[0])
                dz_hi = float(vals4[3] - vals4[2])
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
            recomp_cross_terms[pair_key] = ct_map

    ct_diffs = compare_stripped_payloads(
        directional_axial["directional_cross_term_interactions"],
        recomp_cross_terms,
        path="directional_cross_term_interactions",
        rtol=1e-12,
        atol=1e-12,
    )
    if ct_diffs:
        raise AssertionError(f"Tampered directional_cross_term_interactions: {ct_diffs[:5]}")


def generate_r18_evidence(output_path: Path = R18_EVIDENCE_PATH) -> Dict[str, Any]:
    t_total_start = time.perf_counter()
    tracemalloc.start()

    scientific_code_sha = os.environ.get("SCIENTIFIC_CODE_SHA") or _git_output(["rev-parse", "HEAD"])
    checkout_sha = _git_output(["rev-parse", "HEAD"])
    governing_review = discover_governing_review_round(require_match=True)
    protected_blobs = _compute_frozen_blobs()
    for rel, exp in EXPECTED_FROZEN_BLOBS.items():
        if protected_blobs[rel] != exp:
            raise AssertionError(f"Protected frozen blob mismatch for {rel}: {protected_blobs[rel]} != {exp}")
    historical_verified = verify_historical_artifacts_immutability()
    sci_code_hashes = _compute_scientific_code_hashes()

    params = _trusted_fig21_params()
    predeclared_criteria = dict(TRUSTED_PREDECLARED_CRITERIA)
    input_ledger = [asdict(rec) for rec in get_patent_parameter_ledger(params)]
    input_params_sha256 = _compute_trusted_input_parameters_sha256(params)

    print("[1/7] Running manufactured dielectric-interface & unequal-half-cell conductor benchmarks...")
    t0 = time.perf_counter()
    mfg_diel = run_manufactured_dielectric_interface_benchmark()
    mfg_cond = run_manufactured_unequal_half_cell_conductor_benchmark()
    assert mfg_diel["passes"], "Manufactured dielectric interface benchmark failed"
    assert mfg_cond["passes"], "Manufactured unequal-half-cell conductor benchmark failed"
    manufactured_benchmarks = {
        "dielectric_interface_unequal_half_cells": mfg_diel,
        "unequal_half_cell_conductor_and_zero_sheet": mfg_cond,
        "benchmark_runtime_s": float(time.perf_counter() - t0),
    }

    print("[2/7] Running independent 3D finite-plate electrode benchmark (levels 1, 2, 4)...")
    t_elec = time.perf_counter()
    electrode_bench = run_conforming_3d_electrode_force_benchmark(levels=(1, 2, 4))
    electrode_bench["benchmark_runtime_s"] = float(time.perf_counter() - t_elec)

    print("[3/7] Running independent 3D analytical conforming dielectric virtual-work benchmark (levels 1, 2, 4)...")
    t1 = time.perf_counter()
    diel_bench = run_conforming_3d_dielectric_virtual_work_benchmark(levels=(1, 2, 4))
    diel_bench["benchmark_runtime_s"] = float(time.perf_counter() - t1)

    print("[4/7] Running full 101.6 mm FIG. 21 3-level convergence + full VW per-grid 1.0x-3.0x domain sweeps...")
    t2 = time.perf_counter()
    fig21_full = run_conforming_fig21_full_article_convergence_study(
        levels=(1, 2, 3),
        params=params,
        ground_sheet_mode="finite_thickness_0p25mm",
        compute_dielectric_virtual_work=True,
        compute_electrode_virtual_work=True,
        compute_domain_virtual_work=True,
        per_grid_clearance_multipliers=(1.0, 1.5, 2.0, 3.0),
        run_solver_tolerance_check=True,
    )
    fig21_full["study_runtime_s"] = float(time.perf_counter() - t2)

    print("[5/7] Running electrode virtual-work perturbation-step sensitivity diagnostic at 101.6 mm (level 2)...")
    t_step = time.perf_counter()
    step_sens = run_conforming_fig21_electrode_vw_step_sensitivity(refinement_level=2, params=params)
    step_sens["step_sensitivity_runtime_s"] = float(time.perf_counter() - t_step)

    print("[6/7] Running independent 0.25 mm vs zero-thickness ground-sheet comparison at 101.6 mm (level 2)...")
    t3 = time.perf_counter()
    ground_cmp = run_conforming_fig21_ground_sheet_comparison(refinement_level=2, params=params)
    ground_cmp["comparison_runtime_s"] = float(time.perf_counter() - t3)

    print("[7/7] Running matched lateral-level axial convergence & directional cross-terms WITH FULL VW (k_lat=1,2,3)...")
    t4 = time.perf_counter()
    directional_axial = run_conforming_fig21_directional_interaction_study(
        lateral_levels=(1, 2, 3),
        z_levels_by_lateral={1: (1, 2, 4), 2: (1, 2, 4), 3: (1, 2, 3)},
        params=params,
        ground_sheet_mode="finite_thickness_0p25mm",
        compute_dielectric_virtual_work=True,
        compute_electrode_virtual_work=True,
    )
    directional_axial["directional_runtime_s"] = float(time.perf_counter() - t4)

    gate_eval = _evaluate_gate_from_study_data(
        params, input_params_sha256, diel_bench, fig21_full, directional_axial
    )
    exact_ref_adv = _build_exact_reference_adversarial_regression_evidence()
    r17_cmp = _build_r17_to_r18_comparison(
        R17_HISTORICAL_EVIDENCE_PATH,
        fig21_full,
        directional_axial,
        step_sens,
        gate_eval,
    )

    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    total_runtime_s = float(time.perf_counter() - t_total_start)

    payload: Dict[str, Any] = {
        "schema_version": "p2_r18_evidence_v1.0",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "provenance": {
            "scientific_code_sha": scientific_code_sha,
            "tested_checkout_sha": checkout_sha,
            "governing_review": governing_review,
            "input_parameters_sha256": input_params_sha256,
            "scientific_code_files": sci_code_hashes,
            "protected_frozen_blobs": protected_blobs,
            "historical_artifacts_verified": historical_verified,
            "regeneration_command": "python scripts/run_p2_r18_full_article_study.py --verify-full-regeneration",
            "h1_coordinate_convention": H1_COORDINATE_CONVENTION,
            "whole_body_thrust_status": "NOT MEASURED / NOT ESTABLISHED",
            "scientific_acceptance_status": "PENDING_INDEPENDENT_CHATGPT_R18_REVIEW",
        },
        "predeclared_criteria": predeclared_criteria,
        "input_geometry_and_parameter_provenance": input_ledger,
        "computational_resources": {
            "total_runtime_s": total_runtime_s,
            "peak_traced_memory_mb": float(peak_bytes / (1024.0 * 1024.0)),
        },
        "manufactured_benchmarks": manufactured_benchmarks,
        "electrode_3d_finite_plate_benchmark": electrode_bench,
        "dielectric_3d_analytical_benchmark": diel_bench,
        "fig21_101p6mm_full_article_convergence": fig21_full,
        "fig21_electrode_vw_step_sensitivity_k2": step_sens,
        "fig21_ground_sheet_representation_comparison": ground_cmp,
        "fig21_101p6mm_directional_axial_study": directional_axial,
        "central_discrimination_gate_evaluation": gate_eval,
        "exact_reference_adversarial_regression_evidence": exact_ref_adv,
        "r17_to_r18_numerical_comparison": r17_cmp,
    }

    _check_recursive_finiteness(payload)
    digest = _canonical_sha256(payload)
    artifact = {
        "artifact_sha256": digest,
        "payload": payload,
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(artifact, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    raw_file_sha = hashlib.sha256(output_path.read_bytes()).hexdigest()
    print(
        f"Wrote verified P2 R18 evidence artifact to {output_path} "
        f"(payload_sha256={digest}, file_sha256={raw_file_sha}, runtime={total_runtime_s:.2f}s)"
    )
    return artifact


def verify_r18_evidence_artifact(
    path: Path = R18_EVIDENCE_PATH,
    mode: str = "full_regeneration",
    check_git_provenance: bool = True,
) -> Dict[str, Any]:
    """Cryptographically and semantically verify a P2 R18 evidence artifact."""
    if mode not in ("full_regeneration", "fast_dev", "semantic_only"):
        raise ValueError(f"Unsupported verification mode: {mode!r}")

    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict) or "artifact_sha256" not in raw or "payload" not in raw:
        raise AssertionError("Artifact top-level JSON schema invalid: missing artifact_sha256 or payload")
    payload = raw["payload"]
    _check_recursive_finiteness(payload)

    actual_digest = _canonical_sha256(payload)
    if actual_digest != raw["artifact_sha256"]:
        raise AssertionError(
            f"Artifact SHA-256 mismatch: expected {raw['artifact_sha256']}, computed {actual_digest}"
        )

    if payload.get("schema_version") != "p2_r18_evidence_v1.0":
        raise AssertionError(f"Unexpected schema_version: {payload.get('schema_version')!r}")
    required_top = {
        "provenance",
        "predeclared_criteria",
        "input_geometry_and_parameter_provenance",
        "computational_resources",
        "manufactured_benchmarks",
        "electrode_3d_finite_plate_benchmark",
        "dielectric_3d_analytical_benchmark",
        "fig21_101p6mm_full_article_convergence",
        "fig21_electrode_vw_step_sensitivity_k2",
        "fig21_ground_sheet_representation_comparison",
        "fig21_101p6mm_directional_axial_study",
        "central_discrimination_gate_evaluation",
        "exact_reference_adversarial_regression_evidence",
        "r17_to_r18_numerical_comparison",
    }
    missing_top = required_top - set(payload.keys())
    if missing_top:
        raise AssertionError(f"Missing required top-level keys: {sorted(missing_top)}")

    prov = payload["provenance"]
    if prov.get("whole_body_thrust_status") != "NOT MEASURED / NOT ESTABLISHED":
        raise AssertionError("whole_body_thrust_status must be 'NOT MEASURED / NOT ESTABLISHED'")
    expected_review = discover_governing_review_round(require_match=True)
    if prov.get("governing_review") != expected_review:
        raise AssertionError(f"governing_review {prov.get('governing_review')!r} != {expected_review!r}")

    # Historical R10/R11/R12 immutability + 4 protected frozen blobs
    historical_verified = verify_historical_artifacts_immutability()
    rec_frozen = prov.get("protected_frozen_blobs", {})
    live_frozen = _compute_frozen_blobs()
    for rel, exp_hash in EXPECTED_FROZEN_BLOBS.items():
        if rec_frozen.get(rel) != exp_hash:
            raise AssertionError(f"Recorded frozen blob mismatch for {rel}: {rec_frozen.get(rel)} != {exp_hash}")
        if live_frozen[rel] != exp_hash:
            raise AssertionError(f"Live frozen blob mismatch for {rel}: {live_frozen[rel]} != {exp_hash}")

    # Exact Git-tree hash binding at BOTH scientific_code_sha AND tested_checkout_sha AND live disk!
    if check_git_provenance:
        sci_sha = prov.get("scientific_code_sha", "")
        chk_sha = prov.get("tested_checkout_sha", "")
        if not _is_valid_40_hex(sci_sha):
            raise AssertionError(f"Invalid scientific_code_sha: {sci_sha!r}")
        if not _is_valid_40_hex(chk_sha):
            raise AssertionError(f"Invalid tested_checkout_sha: {chk_sha!r}")
        if not _is_git_ancestor(sci_sha, "HEAD"):
            raise AssertionError(f"scientific_code_sha {sci_sha} is NOT an ancestor of current HEAD")
        if not _is_git_ancestor(chk_sha, "HEAD"):
            raise AssertionError(f"tested_checkout_sha {chk_sha} is NOT an ancestor of current HEAD")
        if not _is_git_ancestor(sci_sha, chk_sha):
            raise AssertionError(
                f"scientific_code_sha {sci_sha} is NOT an ancestor of tested_checkout_sha {chk_sha}"
            )

        live_code_hashes = _compute_scientific_code_hashes()
        sci_tree_hashes = _compute_scientific_code_hashes_at_commit(sci_sha)
        chk_tree_hashes = _compute_scientific_code_hashes_at_commit(chk_sha)
        rec_code_hashes = prov.get("scientific_code_files", {})
        if set(rec_code_hashes.keys()) != set(TRACKED_SCIENTIFIC_FILES):
            raise AssertionError("scientific_code_files key mismatch")
        for rel in TRACKED_SCIENTIFIC_FILES:
            if rec_code_hashes.get(rel) != sci_tree_hashes[rel]:
                raise AssertionError(f"Git-tree mismatch at scientific_code_sha={sci_sha} for {rel}")
            if rec_code_hashes.get(rel) != chk_tree_hashes[rel]:
                raise AssertionError(f"Git-tree mismatch at tested_checkout_sha={chk_sha} for {rel}")
            if rec_code_hashes.get(rel) != live_code_hashes[rel]:
                raise AssertionError(f"Working-tree mismatch for {rel}")

    # Trusted predeclared criteria & input parameters hash
    crit_diffs = compare_stripped_payloads(
        TRUSTED_PREDECLARED_CRITERIA,
        payload["predeclared_criteria"],
        path="predeclared_criteria",
        rtol=1e-15,
        atol=1e-18,
    )
    if crit_diffs:
        raise AssertionError(f"Untrusted or tampered predeclared_criteria: {crit_diffs[:5]}")

    params = _trusted_fig21_params()
    expected_input_sha = _compute_trusted_input_parameters_sha256(params)
    if prov.get("input_parameters_sha256") != expected_input_sha:
        raise AssertionError("input_parameters_sha256 mismatch against trusted inputs")

    # Complete semantic recalculation of ALL solves (incl. H1 audit sign & all 4 closure ledgers)
    f21 = payload["fig21_101p6mm_full_article_convergence"]
    solves = f21["solves"]
    if len(solves) < 3:
        raise AssertionError("Full-article study must contain >= 3 refinement levels")
    if f21.get("uncomputed_ledgers"):
        raise AssertionError(f"Unexpected uncomputed ledgers in full-article convergence: {f21['uncomputed_ledgers']}")

    for s in solves:
        exp_contour = float(s["article_outer_box_force_x_n"] - (s["blade_force_x_n"] + s["ground_force_x_n"]))
        if not math.isclose(s["dielectric_contour_diff_x_n"], exp_contour, rel_tol=1e-12, abs_tol=1e-12):
            raise AssertionError(f"Tampered dielectric_contour_diff_x_n at k={s['refinement_level']}")
        exp_net = float(
            s["blade_force_x_n"] + s["ground_force_x_n"] + s["dielectric_interface_kh_x_n"] + s["physical_wall_reaction_x_n"]
        )
        if not math.isclose(s["net_system_force_x_n"], exp_net, rel_tol=1e-12, abs_tol=1e-12):
            raise AssertionError(f"Tampered net_system_force_x_n at k={s['refinement_level']}")
        exp_net_dir = float(
            s["blade_direct_surface_force_x_n"]
            + s["ground_direct_surface_force_x_n"]
            + s["dielectric_interface_kh_x_n"]
            + s["physical_wall_reaction_x_n"]
        )
        if not math.isclose(s["net_direct_kh_ledger_x_n"], exp_net_dir, rel_tol=1e-12, abs_tol=1e-12):
            raise AssertionError(f"Tampered net_direct_kh_ledger_x_n at k={s['refinement_level']}")
        exp_net_art = float(s["article_outer_box_force_x_n"] + s["physical_wall_reaction_x_n"])
        if not math.isclose(s["net_article_plus_wall_ledger_x_n"], exp_net_art, rel_tol=1e-12, abs_tol=1e-12):
            raise AssertionError(f"Tampered net_article_plus_wall_ledger_x_n at k={s['refinement_level']}")
        exp_net_vw = float(
            s["blade_virtual_work_x_n"]
            + s["ground_virtual_work_x_n"]
            + s["dielectric_virtual_work_x_n"]
            + s["physical_wall_reaction_x_n"]
        )
        if not math.isclose(s["net_virtual_work_ledger_x_n"], exp_net_vw, rel_tol=1e-12, abs_tol=1e-12):
            raise AssertionError(f"Tampered net_virtual_work_ledger_x_n at k={s['refinement_level']}")

        # Verify H1 quadrature sign & face integral identity (P2-R12-F2!)
        h1_a = s["h1_quadrature_audit"]
        exp_h1_lit = float(-EPSILON_0 * (h1_a["proximal_e2_integral_v2_m"] - h1_a["distal_e2_integral_v2_m"]))
        if not math.isclose(s["h1_3d_literal_eq11_force_n"], exp_h1_lit, rel_tol=1e-12, abs_tol=1e-12):
            raise AssertionError(f"Tampered H1 literal sign/integral at k={s['refinement_level']}")
        if not math.isclose(s["h1_3d_half_factor_force_n"], 0.5 * exp_h1_lit, rel_tol=1e-12, abs_tol=1e-12):
            raise AssertionError(f"Tampered H1 half-factor at k={s['refinement_level']}")
        if s["h1_3d_literal_eq11_force_n"] >= 0.0:
            raise AssertionError(f"FIG. 21 proximal-dominant H1 MUST be negative (-x) at k={s['refinement_level']}")

    # Recalculate ALL 16 lateral convergence records
    spacings = [s["effective_lateral_h_m"] for s in solves]
    res_proxies = [abs(s["blade_force_x_n"]) * s["solver_residual"] for s in solves]
    series_map = {
        "blade": [s["blade_force_x_n"] for s in solves],
        "blade_direct": [s["blade_direct_surface_force_x_n"] for s in solves],
        "blade_virtual_work": [s["blade_virtual_work_x_n"] for s in solves],
        "ground": [s["ground_force_x_n"] for s in solves],
        "ground_direct": [s["ground_direct_surface_force_x_n"] for s in solves],
        "ground_virtual_work": [s["ground_virtual_work_x_n"] for s in solves],
        "dielectric_kh": [s["dielectric_interface_kh_x_n"] for s in solves],
        "dielectric_contour": [s["dielectric_contour_diff_x_n"] for s in solves],
        "dielectric_virtual_work": [s["dielectric_virtual_work_x_n"] for s in solves],
        "wall": [s["physical_wall_reaction_x_n"] for s in solves],
        "net": [s["net_system_force_x_n"] for s in solves],
        "net_virtual_work": [s["net_virtual_work_ledger_x_n"] for s in solves],
        "net_direct_kh": [s["net_direct_kh_ledger_x_n"] for s in solves],
        "net_article_plus_wall": [s["net_article_plus_wall_ledger_x_n"] for s in solves],
        "h1_literal": [s["h1_3d_literal_eq11_force_n"] for s in solves],
        "h1_half_factor": [s["h1_3d_half_factor_force_n"] for s in solves],
    }
    for name, vals in series_map.items():
        recomp = json.loads(
            json.dumps(
                asdict(
                    compute_multilevel_convergence_metrics(
                        grid_spacings_m=spacings,
                        values_n=vals,
                        solver_residual_forces_n=res_proxies,
                        quantity_name=name,
                        solver_residual_classification="ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND",
                    )
                )
            )
        )
        conv_diffs = compare_stripped_payloads(
            f21["per_body_convergence"][name], recomp, path=f"per_body_convergence.{name}", rtol=1e-12, atol=1e-12
        )
        if conv_diffs:
            raise AssertionError(f"Semantic convergence mismatch for {name}: {conv_diffs[:3]}")

    # Recalculate ALL per-grid domain qualification records (including ALL VW/direct/closure/H1 series!)
    for idx_d, dom in enumerate(f21["per_grid_domain_studies"]):
        if dom["uncomputed_quantities"]:
            raise AssertionError(f"Domain study {idx_d} missing expected VW/direct quantities: {dom['uncomputed_quantities']}")
        recomp_dom = json.loads(
            json.dumps(
                asdict(
                    qualify_domain_clearance_sweep(
                        clearance_multipliers=dom["clearance_multipliers"],
                        blade_forces_n=dom["blade_forces_n"],
                        ground_forces_n=dom["ground_forces_n"],
                        dielectric_forces_n=dom["dielectric_forces_n"],
                        physical_wall_reactions_n=dom["physical_wall_reactions_n"],
                        net_system_forces_n=dom["net_system_forces_n"],
                        h1_literal_forces_n=dom["h1_literal_forces_n"],
                        h1_half_factor_forces_n=dom["h1_half_factor_forces_n"],
                        blade_direct_forces_n=dom["blade_direct_forces_n"],
                        blade_virtual_work_forces_n=dom["blade_virtual_work_forces_n"],
                        ground_direct_forces_n=dom["ground_direct_forces_n"],
                        ground_virtual_work_forces_n=dom["ground_virtual_work_forces_n"],
                        dielectric_contour_forces_n=dom["dielectric_contour_forces_n"],
                        dielectric_virtual_work_forces_n=dom["dielectric_virtual_work_forces_n"],
                        net_virtual_work_forces_n=dom["net_virtual_work_forces_n"],
                        net_direct_kh_forces_n=dom["net_direct_kh_forces_n"],
                        net_article_plus_wall_forces_n=dom["net_article_plus_wall_forces_n"],
                        grid_label=dom["grid_label"],
                        refinement_level=dom["refinement_level"],
                        evaluated_clearance_multiplier=dom["evaluated_clearance_multiplier"],
                        near_body_mesh_invariance_verified=dom["near_body_mesh_invariance_verified"],
                        max_near_body_face_drift_m=dom["max_near_body_face_drift_m"],
                    )
                )
            )
        )
        dom_diffs = compare_stripped_payloads(
            dom, recomp_dom, path=f"per_grid_domain_studies[{idx_d}]", rtol=1e-12, atol=1e-12
        )
        if dom_diffs:
            raise AssertionError(f"Semantic domain qualification mismatch at idx {idx_d}: {dom_diffs[:3]}")

    # Reconstruct ALL axial records & ALL 16 directional cross-terms from raw_solves_by_klat_kz
    _reconstruct_and_verify_directional_axial(payload["fig21_101p6mm_directional_axial_study"])

    # Recalculate central production discrimination gate
    recomp_gate = json.loads(
        json.dumps(
            _evaluate_gate_from_study_data(
                params,
                expected_input_sha,
                payload["dielectric_3d_analytical_benchmark"],
                f21,
                payload["fig21_101p6mm_directional_axial_study"],
            )
        )
    )
    gate_diffs = compare_stripped_payloads(
        payload["central_discrimination_gate_evaluation"],
        recomp_gate,
        path="central_discrimination_gate_evaluation",
        rtol=1e-12,
        atol=1e-12,
    )
    if gate_diffs:
        raise AssertionError(f"Central gate semantic recalculation mismatch: {gate_diffs[:5]}")

    gate = payload["central_discrimination_gate_evaluation"]
    if gate["is_resolved"] is not False:
        raise AssertionError("FIG. 21 must fail closed")
    if gate["combined_uncertainty_rss_n"] is not None or gate["conservative_uncertainty_linear_n"] is not None:
        raise AssertionError("Incomplete budget must keep combined totals null")
    if gate["uncertainty_budget_summary"]["qualification_mode"] != "PRODUCTION_STRICT_REGISTRY_CERTIFICATION":
        raise AssertionError("Production evidence must use PRODUCTION_STRICT_REGISTRY_CERTIFICATION mode")

    # Verify live exact-reference adversarial regression evidence with STRICT zero/nonzero exactness (rtol=0.0, atol=0.0)!
    recomp_adv = _build_exact_reference_adversarial_regression_evidence()
    adv_diffs = compare_stripped_payloads(
        payload["exact_reference_adversarial_regression_evidence"],
        recomp_adv,
        path="exact_reference_adversarial_regression_evidence",
        rtol=0.0,
        atol=0.0,
    )
    if adv_diffs:
        raise AssertionError(f"Exact-reference adversarial regression evidence mismatch (strict exact check): {adv_diffs[:5]}")

    # Verify R17-to-R18 comparison deltas against preserved R17 historical artifact
    recomp_r17_cmp = _build_r17_to_r18_comparison(
        R17_HISTORICAL_EVIDENCE_PATH,
        f21,
        payload["fig21_101p6mm_directional_axial_study"],
        payload["fig21_electrode_vw_step_sensitivity_k2"],
        gate,
    )
    cmp_diffs = compare_stripped_payloads(
        payload["r17_to_r18_numerical_comparison"],
        recomp_r17_cmp,
        path="r17_to_r18_numerical_comparison",
        rtol=1e-12,
        atol=1e-12,
    )
    if cmp_diffs:
        raise AssertionError(f"R17-to-R18 comparison semantic mismatch: {cmp_diffs[:5]}")

    # Regeneration verification
    if mode == "fast_dev":
        live_mfg_diel = json.loads(json.dumps(run_manufactured_dielectric_interface_benchmark()))
        live_mfg_cond = json.loads(json.dumps(run_manufactured_unequal_half_cell_conductor_benchmark()))
        for key, live_val in (
            ("dielectric_interface_unequal_half_cells", live_mfg_diel),
            ("unequal_half_cell_conductor_and_zero_sheet", live_mfg_cond),
        ):
            d_mfg = compare_stripped_payloads(
                strip_nondeterministic_metadata(payload["manufactured_benchmarks"][key]),
                strip_nondeterministic_metadata(live_val),
                path=f"manufactured_benchmarks.{key}",
            )
            if d_mfg:
                raise AssertionError(f"Fast dev regen mismatch in {key}: {d_mfg[:3]}")
        live_k1 = json.loads(
            json.dumps(
                asdict(
                    solve_conforming_fig21_3d(
                        params=params,
                        refinement_level=1,
                        ground_sheet_mode="finite_thickness_0p25mm",
                        compute_dielectric_virtual_work=True,
                        compute_electrode_virtual_work=True,
                    )
                )
            )
        )
        d_k1 = compare_stripped_payloads(
            strip_nondeterministic_metadata(solves[0]),
            strip_nondeterministic_metadata(live_k1),
            path="fig21_k1_fast_dev_regen",
        )
        if d_k1:
            raise AssertionError(f"Fast dev k=1 regeneration mismatch: {d_k1[:5]}")
        gate_banner = "FAST_DEV_VERIFICATION_NOT_FULL_REGEN: PASS"

    elif mode == "full_regeneration":
        with tempfile.TemporaryDirectory() as tmpd:
            regen_art = generate_r18_evidence(Path(tmpd) / "regen_r18.json")
        exp_stripped = strip_nondeterministic_metadata(payload)
        act_stripped = strip_nondeterministic_metadata(regen_art["payload"])
        exp_stripped["provenance"].pop("scientific_code_sha", None)
        act_stripped["provenance"].pop("scientific_code_sha", None)
        full_diffs = compare_stripped_payloads(
            exp_stripped,
            act_stripped,
            path="full_regeneration",
            allow_propagated_order_p_tol=True,
        )
        if full_diffs:
            raise AssertionError(f"Full deterministic regeneration mismatch: {full_diffs[:5]}")
        gate_banner = "FULL_DETERMINISTIC_REGENERATION_GATE: PASS"

    else:
        gate_banner = "SEMANTIC_AND_PROVENANCE_VERIFICATION_ONLY: PASS"

    raw_file_sha = hashlib.sha256(path.read_bytes()).hexdigest()
    print(
        f"{gate_banner} | artifact={path} "
        f"(payload_sha256={actual_digest}, file_sha256={raw_file_sha})"
    )
    return {
        "payload_sha256": actual_digest,
        "file_sha256": raw_file_sha,
        "mode": mode,
        "gate_banner": gate_banner,
        "historical_artifacts_verified": historical_verified,
        "verified": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate or cryptographically/semantically verify P2 R18 full-article conforming evidence."
    )
    parser.add_argument("--output", type=Path, default=R18_EVIDENCE_PATH)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--verify-full-regeneration", action="store_true")
    group.add_argument("--verify-fast", action="store_true")
    group.add_argument("--verify-historical-only", action="store_true")
    args = parser.parse_args()

    if args.verify_historical_only:
        res = verify_historical_artifacts_immutability()
        print(f"HISTORICAL_ARTIFACTS_IMMUTABILITY_GATE: PASS | {json.dumps(res, sort_keys=True)}")
    elif args.verify_full_regeneration:
        verify_r18_evidence_artifact(args.output, mode="full_regeneration", check_git_provenance=True)
    elif args.verify_fast:
        verify_r18_evidence_artifact(args.output, mode="fast_dev", check_git_provenance=True)
    else:
        generate_r18_evidence(args.output)


if __name__ == "__main__":
    main()
