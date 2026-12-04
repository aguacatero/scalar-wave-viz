#!/usr/bin/env python3
"""Reproducible P2 R11 Full-Article 101.6 mm FIG. 21 Conforming Evidence Generator & Semantic Verifier.

Generates strict JSON (`allow_nan=False`) scientific evidence at:
    docs/evidence/p2_r11_full_article_evidence.json
while preserving historical R10 evidence untouched at:
    docs/evidence/p2_r10_full_article_evidence.json

Remediates ChatGPT Independent P2 R10 Finding P2-R10-F5 (and integrates P2-R10-F1..F4):
    - Exact scientific source SHA binding + verified git ancestry to candidate PR HEAD
    - Exact git blob & SHA-256 hashes of all scientific Python modules + input parameter hash
    - Protected frozen blob verification (all 4 P0/P1/V1-Spec/V2-Spec blobs)
    - Strict JSON schema, finiteness, and semantic recalculation of ALL derived metrics:
        * Per-solve force & dielectric closure identities
        * Per-body multi-level convergence (recomputed via compute_multilevel_convergence_metrics)
        * Per-grid domain clearance qualification (recomputed via qualify_domain_clearance_sweep)
        * Matched axial & directional cross-term provenance
        * Central discrimination gate (recomputed via evaluate_physical_scale_discrimination_gate)
        * Historical R10-to-R11 numerical comparison deltas
    - Deterministic regeneration comparison with documented tolerances and explicit exclusion
      of nondeterministic runtime, memory, and timestamp metadata.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
import time
import tracemalloc
from dataclasses import asdict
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
    compute_multilevel_convergence_metrics,
    qualify_domain_clearance_sweep,
    run_conforming_3d_dielectric_virtual_work_benchmark,
    run_conforming_fig21_directional_interaction_study,
    run_conforming_fig21_full_article_convergence_study,
    run_conforming_fig21_ground_sheet_comparison,
    run_manufactured_dielectric_interface_benchmark,
    run_manufactured_unequal_half_cell_conductor_benchmark,
    solve_conforming_fig21_3d,
)
from exodus_hypothesis_evaluator import (
    EvaluatedSolveContext,
    NumericalQualificationProvenance,
    discover_governing_review_round,
    evaluate_physical_scale_discrimination_gate,
)
from exodus_patent_geometry import ExodusPatentParameters, get_patent_parameter_ledger

EXPECTED_FROZEN_BLOBS: Dict[str, str] = {
    "electrostatics_baseline.py": "97f65dfa25db7730323edd5e52c98b17371fdeaa",
    "electrostatics_numerics.py": "a29f1f3a55946f33760179677dd3dbeb6a2ebde2",
    "docs/V1_SOLVER_INTEGRATION_SPEC.md": "3ccf8ae0e8caa4d367d93eddd173dda98a13f00a",
    "docs/V2_FORCE_STORY_SPEC.md": "7d4b66be574b937f3750d135f351d3b1e6e3f142",
}

TRACKED_SCIENTIFIC_FILES: Tuple[str, ...] = (
    "exodus_conforming_3d.py",
    "exodus_hypothesis_evaluator.py",
    "exodus_patent_geometry.py",
    "scripts/run_p2_r11_full_article_study.py",
)

R10_HISTORICAL_EVIDENCE_PATH = REPO_ROOT / "docs" / "evidence" / "p2_r10_full_article_evidence.json"
R11_EVIDENCE_PATH = REPO_ROOT / "docs" / "evidence" / "p2_r11_full_article_evidence.json"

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
})

REGEN_RTOL = 1e-7
REGEN_ATOL = 1e-10


def _git_output(args: List[str]) -> str:
    return subprocess.check_output(["git", *args], cwd=str(REPO_ROOT), text=True).strip()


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


def _compute_frozen_blobs() -> Dict[str, str]:
    return {rel: _git_output(["hash-object", rel]) for rel in EXPECTED_FROZEN_BLOBS}


def strip_nondeterministic_metadata(obj: Any) -> Any:
    """Recursively strip nondeterministic runtime, memory, timestamp, and checkout metadata."""
    if isinstance(obj, dict):
        return {
            k: strip_nondeterministic_metadata(v)
            for k, v in obj.items()
            if k not in NONDETERMINISTIC_KEYS
        }
    if isinstance(obj, list):
        return [strip_nondeterministic_metadata(v) for v in obj]
    return obj


def compare_stripped_payloads(
    expected: Any,
    actual: Any,
    path: str = "root",
    rtol: float = REGEN_RTOL,
    atol: float = REGEN_ATOL,
) -> List[str]:
    """Compare two metadata-stripped evidence payloads with documented numerical tolerances."""
    diffs: List[str] = []
    if isinstance(expected, dict) and isinstance(actual, dict):
        exp_keys = set(expected.keys())
        act_keys = set(actual.keys())
        for k in sorted(exp_keys - act_keys):
            diffs.append(f"{path}.{k}: missing in actual")
        for k in sorted(act_keys - exp_keys):
            diffs.append(f"{path}.{k}: unexpected in actual")
        for k in sorted(exp_keys & act_keys):
            diffs.extend(compare_stripped_payloads(expected[k], actual[k], f"{path}.{k}", rtol=rtol, atol=atol))
        return diffs
    if isinstance(expected, (list, tuple)) and isinstance(actual, (list, tuple)):
        if len(expected) != len(actual):
            diffs.append(f"{path}: length mismatch {len(expected)} != {len(actual)}")
            return diffs
        for idx, (e_item, a_item) in enumerate(zip(expected, actual)):
            diffs.extend(compare_stripped_payloads(e_item, a_item, f"{path}[{idx}]", rtol=rtol, atol=atol))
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


def _build_r10_to_r11_comparison(
    r10_path: Path,
    fig21_full: Dict[str, Any],
    ground_cmp: Dict[str, Any],
    directional_axial: Dict[str, Any],
    gate_eval: Dict[str, Any],
) -> Dict[str, Any]:
    """Build explicit R10-to-R11 numerical comparison preserving historical R10 evidence untouched."""
    r10_raw = json.loads(r10_path.read_text(encoding="utf-8"))
    r10_p = r10_raw["payload"]
    r10_f21 = r10_p["fig21_101p6mm_full_article_convergence"]
    r10_s3 = r10_f21["solves"][-1]
    r10_d3 = r10_f21["per_grid_domain_studies"][-1]
    r10_gcmp = r10_p["fig21_ground_sheet_representation_comparison"]
    r10_ax = r10_p["fig21_101p6mm_axial_z_convergence"]
    r10_gate = r10_p["central_discrimination_gate_evaluation"]

    r11_s3 = fig21_full["solves"][-1]
    r11_d3 = fig21_full["per_grid_domain_studies"][-1]
    r11_ax3 = directional_axial["matched_finest_lateral_axial_provenance"]

    def _delta(a: float, b: float) -> Dict[str, float]:
        return {
            "r10": float(a),
            "r11": float(b),
            "delta_r11_minus_r10": float(b - a),
        }

    return {
        "historical_r10_evidence_path": "docs/evidence/p2_r10_full_article_evidence.json",
        "historical_r10_canonical_sha256": str(r10_raw["artifact_sha256"]),
        "historical_r10_raw_file_sha256": hashlib.sha256(r10_path.read_bytes()).hexdigest(),
        "geometry_101p6mm": {
            "r10_blade_length_m": float(r10_f21["blade_length_m"]),
            "r11_blade_length_m": float(fig21_full["blade_length_m"]),
            "r10_finest_shape": list(r10_s3["shape"]),
            "r11_finest_shape": list(r11_s3["shape"]),
            "r10_max_coord_drift_m": float(r10_f21["max_physical_feature_coord_drift_m"]),
            "r11_max_coord_drift_m": float(fig21_full["max_physical_feature_coord_drift_m"]),
        },
        "ground_sheet_representation_k2": {
            "delta_blade_n": _delta(r10_gcmp["delta_blade_n"], ground_cmp["delta_blade_n"]),
            "delta_ground_n": _delta(r10_gcmp["delta_ground_n"], ground_cmp["delta_ground_n"]),
            "delta_dielectric_n": _delta(r10_gcmp["delta_dielectric_n"], ground_cmp["delta_dielectric_n"]),
            "r11_zero_sheet_direct_vs_box_ground_diff_n": float(
                abs(
                    ground_cmp["zero_thickness_sheet"]["ground_direct_surface_force_x_n"]
                    - ground_cmp["zero_thickness_sheet"]["ground_force_x_n"]
                )
            ),
        },
        "finest_k3_per_body_forces_n": {
            "blade_force_x_n": _delta(r10_s3["blade_force_x_n"], r11_s3["blade_force_x_n"]),
            "ground_force_x_n": _delta(r10_s3["ground_force_x_n"], r11_s3["ground_force_x_n"]),
            "article_outer_box_force_x_n": _delta(r10_s3["article_outer_box_force_x_n"], r11_s3["article_outer_box_force_x_n"]),
            "physical_wall_reaction_x_n": _delta(r10_s3["physical_wall_reaction_x_n"], r11_s3["physical_wall_reaction_x_n"]),
        },
        "finest_k3_dielectric_forces_n": {
            "dielectric_interface_kh_x_n": _delta(r10_s3["dielectric_interface_kh_x_n"], r11_s3["dielectric_interface_kh_x_n"]),
            "dielectric_contour_diff_x_n": _delta(r10_s3["dielectric_contour_diff_x_n"], r11_s3["dielectric_contour_diff_x_n"]),
            "dielectric_virtual_work_x_n": _delta(r10_s3["dielectric_virtual_work_x_n"], r11_s3["dielectric_virtual_work_x_n"]),
            "dielectric_three_way_rel_discrepancy": _delta(
                r10_s3["dielectric_three_way_rel_discrepancy"], r11_s3["dielectric_three_way_rel_discrepancy"]
            ),
            "dielectric_three_way_abs_discrepancy_n": _delta(
                r10_s3["dielectric_three_way_abs_discrepancy_n"], r11_s3["dielectric_three_way_abs_discrepancy_n"]
            ),
        },
        "finest_k3_whole_device_closure": {
            "net_system_force_x_n": _delta(r10_s3["net_system_force_x_n"], r11_s3["net_system_force_x_n"]),
            "relative_closure_residual": _delta(r10_s3["relative_closure_residual"], r11_s3["relative_closure_residual"]),
        },
        "finest_k3_h1_predictions_n": {
            "h1_3d_literal_eq11_force_n": _delta(r10_s3["h1_3d_literal_eq11_force_n"], r11_s3["h1_3d_literal_eq11_force_n"]),
            "h1_3d_half_factor_force_n": _delta(r10_s3["h1_3d_half_factor_force_n"], r11_s3["h1_3d_half_factor_force_n"]),
        },
        "mesh_axial_domain_diagnostics_n": {
            "mesh_max_core_diagnostic_envelope_n": _delta(
                r10_f21["max_core_diagnostic_envelope_n"], fig21_full["max_core_diagnostic_envelope_n"]
            ),
            "axial_max_diagnostic_envelope_n": _delta(
                r10_ax["max_diagnostic_envelope_n"], r11_ax3["max_diagnostic_envelope_n"]
            ),
            "axial_matched_lateral_level": {
                "r10": 1,
                "r11": int(r11_ax3["matched_lateral_level"]),
            },
            "domain_k3_reported_sensitivity_n": _delta(
                r10_d3["finite_box_placement_sensitivity_n"], r11_d3["observed_shift_from_evaluated_to_largest_n"]
            ),
            "domain_k3_reference_basis": {
                "r10": "last_pair_1.5x_to_2.0x_on_stretched_margin",
                "r11": "evaluated_1.0x_to_3.0x_with_zero_drift_near_body_collar",
            },
        },
        "uncertainty_budget_and_discrimination": {
            "r10_is_resolved": bool(r10_gate["is_resolved"]),
            "r11_is_resolved": bool(gate_eval["is_resolved"]),
            "r10_combined_rss_n": r10_gate["combined_uncertainty_rss_n"],
            "r11_combined_rss_n": gate_eval["combined_uncertainty_rss_n"],
            "r10_conservative_linear_n": r10_gate["conservative_uncertainty_linear_n"],
            "r11_conservative_linear_n": gate_eval["conservative_uncertainty_linear_n"],
            "r10_completeness_status": r10_gate["uncertainty_budget_summary"]["uncertainty_budget_completeness_status"],
            "r11_completeness_status": gate_eval["uncertainty_budget_summary"]["uncertainty_budget_completeness_status"],
            "r10_known_partial_rss_n": float(r10_gate["uncertainty_budget_summary"]["known_components_partial_rss_n"]),
            "r11_known_partial_rss_n": float(gate_eval["uncertainty_budget_summary"]["known_components_partial_rss_n"]),
        },
    }


def _evaluate_gate_from_study_data(
    params: ExodusPatentParameters,
    diel_bench: Dict[str, Any],
    fig21_full: Dict[str, Any],
    directional_axial: Dict[str, Any],
) -> Dict[str, Any]:
    """Deterministic centralized gate evaluation directly from raw study outputs."""
    finest_solve = fig21_full["solves"][-1]
    finest_domain = fig21_full["per_grid_domain_studies"][-1]
    matched_axial = directional_axial["matched_finest_lateral_axial_provenance"]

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
        "CONFORMING_THREE_WAY_DIELECTRIC_VERIFIED_WITHIN_5PCT_MODEL_PARAMS_UNBOUNDED"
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
        solve_id=f"fig21_101p6mm_k{finest_solve['refinement_level']}_1p0x",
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
        evidence_source="run_conforming_fig21_full_article_convergence_study",
    )

    domain_prov = NumericalQualificationProvenance(
        provenance_type="domain_truncation",
        num_levels=len(finest_domain["clearance_multipliers"]),
        is_qualified=bool(finest_domain["domain_truncation_bound_is_qualified"]),
        bound_classification=str(finest_domain["bound_classification"]),
        reported_uncertainty_n=domain_err_n,
        blade_length_m=float(params.blade_length_m),
        referenced_clearance_multiplier=float(finest_domain["evaluated_clearance_multiplier"]),
        evidence_source="qualify_domain_clearance_sweep",
    )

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
        mesh_error_is_qualified=False,  # Diagnostic/GCI estimate != validated bound
        axial_error_is_qualified=False,  # Matched k_lat=3 axial convergence unqualified
        domain_bound_is_qualified=bool(finest_domain["domain_truncation_bound_is_qualified"]),
        axial_study_provenance=matched_axial,
        mesh_qualification_provenance=mesh_prov,
        domain_qualification_provenance=domain_prov,
        evaluated_solve_context=solve_ctx,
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


def generate_r11_evidence(output_path: Path = R11_EVIDENCE_PATH) -> Dict[str, Any]:
    t_total_start = time.perf_counter()
    tracemalloc.start()

    scientific_code_sha = os.environ.get("SCIENTIFIC_CODE_SHA") or _git_output(["rev-parse", "HEAD"])
    checkout_sha = _git_output(["rev-parse", "HEAD"])
    governing_review = discover_governing_review_round(require_match=True)
    protected_blobs = _compute_frozen_blobs()
    for rel, exp in EXPECTED_FROZEN_BLOBS.items():
        if protected_blobs[rel] != exp:
            raise AssertionError(f"Protected frozen blob mismatch for {rel}: {protected_blobs[rel]} != {exp}")
    sci_code_hashes = _compute_scientific_code_hashes()

    params = ExodusPatentParameters.fig_21_nine_blade_article(
        applied_voltage_v=25000.0,
        blade_length_m=0.1016,
        enclosure_margin_x_m=0.0127,
        enclosure_margin_y_m=0.0127,
        enclosure_margin_z_m=0.0127,
    )
    predeclared_criteria = {
        "target_effect_scale_n": TARGET_EFFECT_SCALE_N,
        "discriminating_threshold_n": DISCRIMINATING_THRESHOLD_N,
        "relative_closure_threshold": 0.005,
        "dielectric_three_way_rel_tolerance": DIELECTRIC_CLOSURE_REL_TOL,
        "solver_rtol": DEFAULT_SOLVER_RTOL,
        "deterministic_regen_rtol": REGEN_RTOL,
        "deterministic_regen_atol": REGEN_ATOL,
    }
    input_ledger = [asdict(rec) for rec in get_patent_parameter_ledger(params)]
    input_params_sha256 = _canonical_sha256({
        "params": asdict(params),
        "predeclared_criteria": predeclared_criteria,
        "levels": [1, 2, 3],
        "clearance_multipliers": [1.0, 1.5, 2.0, 3.0],
        "directional_axial_z_levels": {"1": [1, 2, 4], "2": [1, 2, 4], "3": [1, 2, 3]},
        "ground_sheet_mode": "finite_thickness_0p25mm",
    })

    print("[1/5] Running manufactured dielectric-interface & unequal-half-cell conductor benchmarks...")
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

    print("[2/5] Running independent 3D analytical conforming dielectric virtual-work benchmark (levels 1, 2, 4)...")
    t1 = time.perf_counter()
    diel_bench = run_conforming_3d_dielectric_virtual_work_benchmark(levels=(1, 2, 4))
    diel_bench["benchmark_runtime_s"] = float(time.perf_counter() - t1)

    print("[3/5] Running full 101.6 mm FIG. 21 3-level conforming convergence + 1.0x-3.0x invariant near-body sweeps...")
    t2 = time.perf_counter()
    fig21_full = run_conforming_fig21_full_article_convergence_study(
        levels=(1, 2, 3),
        params=params,
        ground_sheet_mode="finite_thickness_0p25mm",
        compute_dielectric_virtual_work=True,
        per_grid_clearance_multipliers=(1.0, 1.5, 2.0, 3.0),
        run_solver_tolerance_check=True,
    )
    fig21_full["study_runtime_s"] = float(time.perf_counter() - t2)

    print("[4/5] Running independent 0.25 mm vs zero-thickness ground-sheet comparison at 101.6 mm (level 2)...")
    t3 = time.perf_counter()
    ground_cmp = run_conforming_fig21_ground_sheet_comparison(refinement_level=2, params=params)
    ground_cmp["comparison_runtime_s"] = float(time.perf_counter() - t3)

    print("[5/5] Running matched lateral-level axial convergence & directional cross-term study (k_lat=1,2,3)...")
    t4 = time.perf_counter()
    directional_axial = run_conforming_fig21_directional_interaction_study(
        lateral_levels=(1, 2, 3),
        z_levels_by_lateral={1: (1, 2, 4), 2: (1, 2, 4), 3: (1, 2, 3)},
        params=params,
        ground_sheet_mode="finite_thickness_0p25mm",
    )
    directional_axial["directional_runtime_s"] = float(time.perf_counter() - t4)

    gate_eval = _evaluate_gate_from_study_data(params, diel_bench, fig21_full, directional_axial)
    r10_cmp = _build_r10_to_r11_comparison(
        R10_HISTORICAL_EVIDENCE_PATH, fig21_full, ground_cmp, directional_axial, gate_eval
    )

    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    total_runtime_s = float(time.perf_counter() - t_total_start)

    payload: Dict[str, Any] = {
        "schema_version": "p2_r11_evidence_v1.0",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "provenance": {
            "scientific_code_sha": scientific_code_sha,
            "tested_checkout_sha": checkout_sha,
            "governing_review": governing_review,
            "input_parameters_sha256": input_params_sha256,
            "scientific_code_files": sci_code_hashes,
            "protected_frozen_blobs": protected_blobs,
            "whole_body_thrust_status": "NOT MEASURED / NOT ESTABLISHED",
            "scientific_acceptance_status": "PENDING_INDEPENDENT_CHATGPT_R11_REVIEW",
        },
        "predeclared_criteria": predeclared_criteria,
        "input_geometry_and_parameter_provenance": input_ledger,
        "computational_resources": {
            "total_runtime_s": total_runtime_s,
            "peak_traced_memory_mb": float(peak_bytes / (1024.0 * 1024.0)),
        },
        "manufactured_benchmarks": manufactured_benchmarks,
        "dielectric_3d_analytical_benchmark": diel_bench,
        "fig21_101p6mm_full_article_convergence": fig21_full,
        "fig21_ground_sheet_representation_comparison": ground_cmp,
        "fig21_101p6mm_directional_axial_study": directional_axial,
        "central_discrimination_gate_evaluation": gate_eval,
        "r10_to_r11_numerical_comparison": r10_cmp,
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
        f"Wrote verified P2 R11 evidence artifact to {output_path} "
        f"(payload_sha256={digest}, file_sha256={raw_file_sha}, runtime={total_runtime_s:.2f}s)"
    )
    return artifact


def verify_r11_evidence_artifact(
    path: Path = R11_EVIDENCE_PATH,
    check_git_provenance: bool = True,
    verify_fast_regeneration: bool = True,
    verify_full_regeneration: bool = False,
) -> Dict[str, Any]:
    """Semantically verify a P2 R11 evidence artifact against tampering, staleness, and inconsistency (P2-R10-F5)."""
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict) or "artifact_sha256" not in raw or "payload" not in raw:
        raise AssertionError("Artifact top-level JSON schema invalid: missing artifact_sha256 or payload")
    payload = raw["payload"]
    _check_recursive_finiteness(payload)

    # 1. Self-contained canonical payload digest check
    actual_digest = _canonical_sha256(payload)
    if actual_digest != raw["artifact_sha256"]:
        raise AssertionError(
            f"Artifact SHA-256 mismatch: expected {raw['artifact_sha256']}, computed {actual_digest}"
        )

    # 2. Strict schema & required keys check
    if payload.get("schema_version") != "p2_r11_evidence_v1.0":
        raise AssertionError(f"Unexpected schema_version: {payload.get('schema_version')!r}")
    required_top = {
        "provenance",
        "predeclared_criteria",
        "input_geometry_and_parameter_provenance",
        "computational_resources",
        "manufactured_benchmarks",
        "dielectric_3d_analytical_benchmark",
        "fig21_101p6mm_full_article_convergence",
        "fig21_ground_sheet_representation_comparison",
        "fig21_101p6mm_directional_axial_study",
        "central_discrimination_gate_evaluation",
        "r10_to_r11_numerical_comparison",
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

    # 3. Protected frozen blobs verification (live against disk + expected constants)
    rec_frozen = prov.get("protected_frozen_blobs", {})
    live_frozen = _compute_frozen_blobs()
    for rel, exp_hash in EXPECTED_FROZEN_BLOBS.items():
        if rec_frozen.get(rel) != exp_hash:
            raise AssertionError(f"Recorded frozen blob mismatch for {rel}: {rec_frozen.get(rel)} != {exp_hash}")
        if live_frozen[rel] != exp_hash:
            raise AssertionError(f"Live frozen blob mismatch for {rel}: {live_frozen[rel]} != {exp_hash}")

    # 4. Exact scientific source SHA ancestry & live code hash binding
    if check_git_provenance:
        sci_sha = prov.get("scientific_code_sha", "")
        if not isinstance(sci_sha, str) or len(sci_sha) != 40:
            raise AssertionError(f"Invalid scientific_code_sha: {sci_sha!r}")
        # Verify scientific_code_sha is an ancestor of current HEAD (allows evidence commit ahead of code commit)
        rc = subprocess.run(
            ["git", "merge-base", "--is-ancestor", sci_sha, "HEAD"],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
        ).returncode
        if rc != 0:
            raise AssertionError(f"scientific_code_sha {sci_sha} is NOT an ancestor of current HEAD")

        live_code_hashes = _compute_scientific_code_hashes()
        rec_code_hashes = prov.get("scientific_code_files", {})
        for rel in TRACKED_SCIENTIFIC_FILES:
            if rec_code_hashes.get(rel) != live_code_hashes[rel]:
                raise AssertionError(
                    f"Stale or tampered scientific code hash for {rel}: "
                    f"recorded={rec_code_hashes.get(rel)}, live={live_code_hashes[rel]}"
                )

    # 5. Input parameter hash recalculation
    params = ExodusPatentParameters.fig_21_nine_blade_article(
        applied_voltage_v=25000.0,
        blade_length_m=0.1016,
        enclosure_margin_x_m=0.0127,
        enclosure_margin_y_m=0.0127,
        enclosure_margin_z_m=0.0127,
    )
    expected_input_sha = _canonical_sha256({
        "params": asdict(params),
        "predeclared_criteria": payload["predeclared_criteria"],
        "levels": [1, 2, 3],
        "clearance_multipliers": [1.0, 1.5, 2.0, 3.0],
        "directional_axial_z_levels": {"1": [1, 2, 4], "2": [1, 2, 4], "3": [1, 2, 3]},
        "ground_sheet_mode": "finite_thickness_0p25mm",
    })
    if prov.get("input_parameters_sha256") != expected_input_sha:
        raise AssertionError(
            f"input_parameters_sha256 mismatch: recorded={prov.get('input_parameters_sha256')}, "
            f"recomputed={expected_input_sha}"
        )

    # 6. Semantic recalculation of EVERY solve identity, convergence record, domain sweep, and gate predicate!
    f21 = payload["fig21_101p6mm_full_article_convergence"]
    solves = f21["solves"]
    if len(solves) < 3:
        raise AssertionError("Full-article study must contain >= 3 refinement levels")

    for s in solves:
        exp_contour = float(s["article_outer_box_force_x_n"] - (s["blade_force_x_n"] + s["ground_force_x_n"]))
        if not math.isclose(s["dielectric_contour_diff_x_n"], exp_contour, rel_tol=1e-12, abs_tol=1e-12):
            raise AssertionError(f"Tampered dielectric_contour_diff_x_n at k={s['refinement_level']}")
        exp_net = float(
            s["blade_force_x_n"] + s["ground_force_x_n"] + s["dielectric_interface_kh_x_n"] + s["physical_wall_reaction_x_n"]
        )
        if not math.isclose(s["net_system_force_x_n"], exp_net, rel_tol=1e-12, abs_tol=1e-12):
            raise AssertionError(f"Tampered net_system_force_x_n at k={s['refinement_level']}")
        char_f = max(abs(s["blade_force_x_n"]), abs(s["ground_force_x_n"]), abs(s["article_outer_box_force_x_n"]), 1e-12)
        exp_rel = abs(exp_net) / char_f
        if not math.isclose(s["relative_closure_residual"], exp_rel, rel_tol=1e-12, abs_tol=1e-12):
            raise AssertionError(f"Tampered relative_closure_residual at k={s['refinement_level']}")
        if s["dielectric_virtual_work_x_n"] is not None:
            exp_abs = max(
                abs(s["dielectric_interface_kh_x_n"] - s["dielectric_virtual_work_x_n"]),
                abs(s["dielectric_contour_diff_x_n"] - s["dielectric_virtual_work_x_n"]),
                abs(s["dielectric_interface_kh_x_n"] - s["dielectric_contour_diff_x_n"]),
            )
            exp_3rel = exp_abs / max(abs(s["dielectric_virtual_work_x_n"]), abs(s["dielectric_interface_kh_x_n"]), 1e-12)
            if not math.isclose(s["dielectric_three_way_abs_discrepancy_n"], exp_abs, rel_tol=1e-12, abs_tol=1e-12):
                raise AssertionError(f"Tampered dielectric_three_way_abs_discrepancy_n at k={s['refinement_level']}")
            if not math.isclose(s["dielectric_three_way_rel_discrepancy"], exp_3rel, rel_tol=1e-12, abs_tol=1e-12):
                raise AssertionError(f"Tampered dielectric_three_way_rel_discrepancy at k={s['refinement_level']}")

    # Recalculate per-body convergence from raw solves
    spacings = [s["effective_lateral_h_m"] for s in solves]
    res_proxies = [abs(s["blade_force_x_n"]) * s["solver_residual"] for s in solves]
    series_map = {
        "blade": [s["blade_force_x_n"] for s in solves],
        "ground": [s["ground_force_x_n"] for s in solves],
        "dielectric_kh": [s["dielectric_interface_kh_x_n"] for s in solves],
        "dielectric_contour": [s["dielectric_contour_diff_x_n"] for s in solves],
        "dielectric_virtual_work": [s["dielectric_virtual_work_x_n"] for s in solves],
        "wall": [s["physical_wall_reaction_x_n"] for s in solves],
        "net": [s["net_system_force_x_n"] for s in solves],
        "h1_literal": [s["h1_3d_literal_eq11_force_n"] for s in solves],
        "h1_half_factor": [s["h1_3d_half_factor_force_n"] for s in solves],
    }
    for name, vals in series_map.items():
        recomp = asdict(
            compute_multilevel_convergence_metrics(
                grid_spacings_m=spacings,
                values_n=vals,
                solver_residual_forces_n=res_proxies,
                quantity_name=name,
                solver_residual_classification="ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND",
            )
        )
        # Normalize tuples -> lists for JSON parity
        recomp_json = json.loads(json.dumps(recomp))
        conv_diffs = compare_stripped_payloads(
            f21["per_body_convergence"][name], recomp_json, path=f"per_body_convergence.{name}", rtol=1e-12, atol=1e-12
        )
        if conv_diffs:
            raise AssertionError(f"Semantic convergence mismatch for {name}: {conv_diffs[:3]}")

    # Recalculate per-grid domain qualification from raw force sweeps
    for idx_d, dom in enumerate(f21["per_grid_domain_studies"]):
        recomp_dom = asdict(
            qualify_domain_clearance_sweep(
                clearance_multipliers=dom["clearance_multipliers"],
                blade_forces_n=dom["blade_forces_n"],
                ground_forces_n=dom["ground_forces_n"],
                dielectric_forces_n=dom["dielectric_forces_n"],
                physical_wall_reactions_n=dom["physical_wall_reactions_n"],
                net_system_forces_n=dom["net_system_forces_n"],
                h1_literal_forces_n=dom["h1_literal_forces_n"],
                h1_half_factor_forces_n=dom["h1_half_factor_forces_n"],
                grid_label=dom["grid_label"],
                refinement_level=dom["refinement_level"],
                evaluated_clearance_multiplier=dom["evaluated_clearance_multiplier"],
                near_body_mesh_invariance_verified=dom["near_body_mesh_invariance_verified"],
                max_near_body_face_drift_m=dom["max_near_body_face_drift_m"],
            )
        )
        recomp_dom_json = json.loads(json.dumps(recomp_dom))
        dom_diffs = compare_stripped_payloads(
            dom, recomp_dom_json, path=f"per_grid_domain_studies[{idx_d}]", rtol=1e-12, atol=1e-12
        )
        if dom_diffs:
            raise AssertionError(f"Semantic domain qualification mismatch at idx {idx_d}: {dom_diffs[:3]}")
        if dom["domain_truncation_bound_is_qualified"] and dom["validated_domain_bound_n"] is None:
            raise AssertionError("Inconsistent domain qualification: qualified=True with validated_domain_bound_n=None")

    # Recalculate central discrimination gate directly from raw study data!
    recomp_gate = _evaluate_gate_from_study_data(
        params,
        payload["dielectric_3d_analytical_benchmark"],
        f21,
        payload["fig21_101p6mm_directional_axial_study"],
    )
    recomp_gate_json = json.loads(json.dumps(recomp_gate))
    gate_diffs = compare_stripped_payloads(
        payload["central_discrimination_gate_evaluation"],
        recomp_gate_json,
        path="central_discrimination_gate_evaluation",
        rtol=1e-12,
        atol=1e-12,
    )
    if gate_diffs:
        raise AssertionError(f"Central gate semantic recalculation mismatch: {gate_diffs[:5]}")

    gate = payload["central_discrimination_gate_evaluation"]
    if gate["is_resolved"] is not False:
        raise AssertionError("FIG. 21 must fail closed while errors & omitted model params exceed 23.7 uN")
    if gate["combined_uncertainty_rss_n"] is not None or gate["conservative_uncertainty_linear_n"] is not None:
        raise AssertionError("Incomplete budget must keep combined_uncertainty_rss_n and conservative_uncertainty_linear_n null")

    # Verify historical R10 comparison deltas against preserved R10 artifact
    if not R10_HISTORICAL_EVIDENCE_PATH.exists():
        raise AssertionError(f"Historical R10 artifact missing: {R10_HISTORICAL_EVIDENCE_PATH}")
    recomp_r10_cmp = _build_r10_to_r11_comparison(
        R10_HISTORICAL_EVIDENCE_PATH,
        f21,
        payload["fig21_ground_sheet_representation_comparison"],
        payload["fig21_101p6mm_directional_axial_study"],
        gate,
    )
    cmp_diffs = compare_stripped_payloads(
        payload["r10_to_r11_numerical_comparison"],
        recomp_r10_cmp,
        path="r10_to_r11_numerical_comparison",
        rtol=1e-12,
        atol=1e-12,
    )
    if cmp_diffs:
        raise AssertionError(f"R10-to-R11 comparison semantic mismatch: {cmp_diffs[:5]}")

    # 7. Deterministic regeneration verification (excluding runtime/memory/timestamp metadata)
    if verify_fast_regeneration and not verify_full_regeneration:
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
                raise AssertionError(f"Fast deterministic regen mismatch in {key}: {d_mfg[:3]}")

        # Regenerate level k=1 full 101.6 mm FIG. 21 solve and compare physics within documented tolerances
        live_k1 = json.loads(
            json.dumps(
                asdict(
                    solve_conforming_fig21_3d(
                        params=params,
                        refinement_level=1,
                        ground_sheet_mode="finite_thickness_0p25mm",
                        compute_dielectric_virtual_work=True,
                    )
                )
            )
        )
        d_k1 = compare_stripped_payloads(
            strip_nondeterministic_metadata(solves[0]),
            strip_nondeterministic_metadata(live_k1),
            path="fig21_k1_deterministic_regen",
        )
        if d_k1:
            raise AssertionError(f"Fast deterministic k=1 regeneration mismatch: {d_k1[:5]}")

    if verify_full_regeneration:
        import tempfile

        with tempfile.TemporaryDirectory() as tmpd:
            regen_art = generate_r11_evidence(Path(tmpd) / "regen.json")
        # Compare all physics sections excluding nondeterministic runtime/timestamp/checkout metadata
        exp_stripped = strip_nondeterministic_metadata(payload)
        act_stripped = strip_nondeterministic_metadata(regen_art["payload"])
        # scientific_code_sha may differ if committed 1 commit later; compare via provenance separately
        exp_stripped["provenance"].pop("scientific_code_sha", None)
        act_stripped["provenance"].pop("scientific_code_sha", None)
        full_diffs = compare_stripped_payloads(exp_stripped, act_stripped, path="full_regeneration")
        if full_diffs:
            raise AssertionError(f"Full deterministic regeneration mismatch: {full_diffs[:5]}")

    raw_file_sha = hashlib.sha256(path.read_bytes()).hexdigest()
    print(
        f"Verified P2 R11 evidence artifact {path} "
        f"(payload_sha256={actual_digest}, file_sha256={raw_file_sha}, semantic+regen=PASS)"
    )
    return {
        "payload_sha256": actual_digest,
        "file_sha256": raw_file_sha,
        "verified": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate or semantically verify P2 R11 full-article conforming evidence.")
    parser.add_argument("--output", type=Path, default=R11_EVIDENCE_PATH)
    parser.add_argument("--verify-only", action="store_true")
    parser.add_argument("--verify-full-regeneration", action="store_true")
    args = parser.parse_args()
    if args.verify_only or args.verify_full_regeneration:
        verify_r11_evidence_artifact(
            args.output,
            check_git_provenance=True,
            verify_fast_regeneration=not args.verify_full_regeneration,
            verify_full_regeneration=args.verify_full_regeneration,
        )
    else:
        generate_r11_evidence(args.output)


if __name__ == "__main__":
    main()
