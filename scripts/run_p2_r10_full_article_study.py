#!/usr/bin/env python3
"""Reproducible P2 R10 Full-Article 101.6 mm FIG. 21 Conforming Evidence Generator.

Generates strict JSON (`allow_nan=False`) scientific evidence at:
    docs/evidence/p2_r10_full_article_evidence.json

Covering all ChatGPT Independent P2 R9 findings (P2-R9-F1 through P2-R9-F5):
    - Full declared 101.6 mm FIG. 21 >=3-level physically fixed conforming convergence (k = 1, 2, 3)
    - Independent 0.25 mm finite-thickness vs zero-thickness ground-sheet comparison
    - Per-grid >=3-clearance domain sensitivity sweeps (1.0x, 1.5x, 2.0x on every level; zero copying)
    - >=3-level axial (z) refinement study (1, 2, 4) across all 5 bodies at 101.6 mm
    - Independent 3D analytical conforming dielectric virtual-work benchmark (levels 1, 2, 4)
      + 3-level FIG. 21 conforming three-way dielectric mechanical closure
    - Centralized fail-closed discrimination gate with correlated vs independent uncertainty accounting
    - Runtime, peak memory, exact git provenance, and SHA-256 artifact digest.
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
from typing import Any, Dict

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from exodus_conforming_3d import (
    DEFAULT_SOLVER_RTOL,
    DIELECTRIC_CLOSURE_REL_TOL,
    DISCRIMINATING_THRESHOLD_N,
    TARGET_EFFECT_SCALE_N,
    run_conforming_3d_dielectric_virtual_work_benchmark,
    run_conforming_fig21_axial_convergence_study,
    run_conforming_fig21_full_article_convergence_study,
    run_conforming_fig21_ground_sheet_comparison,
)
from exodus_hypothesis_evaluator import (
    discover_governing_review_round,
    evaluate_physical_scale_discrimination_gate,
)
from exodus_patent_geometry import ExodusPatentParameters, get_patent_parameter_ledger


def _git_output(args: list[str]) -> str:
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


def _canonical_sha256(payload: Dict[str, Any]) -> str:
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def generate_r10_evidence(output_path: Path) -> Dict[str, Any]:
    t_total_start = time.perf_counter()
    tracemalloc.start()

    source_sha = os.environ.get("PR_SOURCE_HEAD_SHA") or _git_output(["rev-parse", "HEAD"])
    checkout_sha = _git_output(["rev-parse", "HEAD"])
    governing_review = discover_governing_review_round(require_match=True)

    protected_blobs = {
        "electrostatics_baseline.py": _git_output(["hash-object", "electrostatics_baseline.py"]),
        "electrostatics_numerics.py": _git_output(["hash-object", "electrostatics_numerics.py"]),
        "docs/V1_SOLVER_INTEGRATION_SPEC.md": _git_output(["hash-object", "docs/V1_SOLVER_INTEGRATION_SPEC.md"]),
        "docs/V2_FORCE_STORY_SPEC.md": _git_output(["hash-object", "docs/V2_FORCE_STORY_SPEC.md"]),
    }

    params = ExodusPatentParameters.fig_21_nine_blade_article(
        applied_voltage_v=25000.0,
        blade_length_m=0.1016,
        enclosure_margin_x_m=0.0127,
        enclosure_margin_y_m=0.0127,
        enclosure_margin_z_m=0.0127,
    )

    print("[1/4] Running independent 3D analytical conforming dielectric virtual-work benchmark (levels 1, 2, 4)...")
    t0 = time.perf_counter()
    diel_bench = run_conforming_3d_dielectric_virtual_work_benchmark(levels=(1, 2, 4))
    diel_bench["benchmark_runtime_s"] = float(time.perf_counter() - t0)

    print("[2/4] Running full declared 101.6 mm FIG. 21 3-level conforming convergence + per-grid >=3-clearance sweeps...")
    t1 = time.perf_counter()
    fig21_full = run_conforming_fig21_full_article_convergence_study(
        levels=(1, 2, 3),
        params=params,
        ground_sheet_mode="finite_thickness_0p25mm",
        compute_dielectric_virtual_work=True,
        per_grid_clearance_multipliers=(1.0, 1.5, 2.0),
    )
    fig21_full["study_runtime_s"] = float(time.perf_counter() - t1)

    print("[3/4] Running independent 0.25 mm vs zero-thickness ground-sheet comparison at 101.6 mm (level 2)...")
    t2 = time.perf_counter()
    ground_cmp = run_conforming_fig21_ground_sheet_comparison(refinement_level=2, params=params)
    ground_cmp["comparison_runtime_s"] = float(time.perf_counter() - t2)

    print("[4/4] Running >=3-level axial (z) convergence study (1, 2, 4) at 101.6 mm across all bodies...")
    t3 = time.perf_counter()
    axial_prov = asdict(
        run_conforming_fig21_axial_convergence_study(
            z_levels=(1, 2, 4),
            fixed_lateral_level=1,
            params=params,
            ground_sheet_mode="finite_thickness_0p25mm",
        )
    )
    axial_prov["study_runtime_s"] = float(time.perf_counter() - t3)

    # Evaluate the centralized fail-closed discrimination gate on the finest 101.6 mm FIG. 21 solve
    finest_solve = fig21_full["solves"][-1]
    finest_domain = fig21_full["per_grid_domain_studies"][-1]
    lin_alg_err_n = float(abs(finest_solve["blade_force_x_n"]) * finest_solve["solver_residual"])
    closure_res_n = float(abs(finest_solve["net_system_force_x_n"]))
    mesh_err_n = (
        fig21_full["max_qualified_core_mesh_error_n"]
        if fig21_full["max_qualified_core_mesh_error_n"] is not None
        else fig21_full["max_core_diagnostic_envelope_n"]
    )
    axial_err_n = (
        axial_prov["max_qualified_body_error_n"]
        if axial_prov["max_qualified_body_error_n"] is not None
        else axial_prov["max_diagnostic_envelope_n"]
    )
    domain_err_n = (
        finest_domain["asymptotic_truncation_estimate_n"]
        if finest_domain["asymptotic_truncation_estimate_n"] is not None
        else finest_domain["finite_box_placement_sensitivity_n"]
    )

    # Whole-body mechanical accounting status reflects conforming three-way verification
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

    (
        is_resolved,
        phys_status,
        is_conserved,
        cons_status,
        rss_n,
        lin_n,
        budget_summary,
    ) = evaluate_physical_scale_discrimination_gate(
        linear_algebra_solver_residual_n=lin_alg_err_n,
        discrete_momentum_closure_residual_n=closure_res_n,
        mesh_force_discretization_uncertainty_n=mesh_err_n,
        domain_boundary_clearance_uncertainty_n=domain_err_n,
        missing_parameter_model_uncertainty_n=None,
        relative_residual=finest_solve["relative_closure_residual"],
        whole_body_status=whole_body_status,
        discriminating_threshold_n=DISCRIMINATING_THRESHOLD_N,
        missing_parameter_model_is_bounded=False,
        z_mesh_discretization_uncertainty_n=axial_err_n,
        mesh_error_is_qualified=bool(fig21_full["all_core_bodies_asymptotically_qualified"]),
        axial_error_is_qualified=bool(axial_prov["is_qualified"]),
        domain_bound_is_qualified=bool(finest_domain["domain_truncation_bound_is_qualified"]),
        axial_study_provenance=axial_prov,
    )

    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    total_runtime_s = float(time.perf_counter() - t_total_start)

    payload: Dict[str, Any] = {
        "schema_version": "p2_r10_evidence_v1.0",
        "generated_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "provenance": {
            "source_head_sha": source_sha,
            "tested_checkout_sha": checkout_sha,
            "governing_review": governing_review,
            "protected_frozen_blobs": protected_blobs,
            "whole_body_thrust_status": "NOT MEASURED / NOT ESTABLISHED",
            "scientific_acceptance_status": "PENDING_INDEPENDENT_CHATGPT_R10_REVIEW",
        },
        "predeclared_criteria": {
            "target_effect_scale_n": TARGET_EFFECT_SCALE_N,
            "discriminating_threshold_n": DISCRIMINATING_THRESHOLD_N,
            "relative_closure_threshold": 0.005,
            "dielectric_three_way_rel_tolerance": DIELECTRIC_CLOSURE_REL_TOL,
            "solver_rtol": DEFAULT_SOLVER_RTOL,
        },
        "input_geometry_and_parameter_provenance": [
            asdict(rec) for rec in get_patent_parameter_ledger(params)
        ],
        "computational_resources": {
            "total_runtime_s": total_runtime_s,
            "peak_traced_memory_mb": float(peak_bytes / (1024.0 * 1024.0)),
        },
        "dielectric_3d_analytical_benchmark": diel_bench,
        "fig21_101p6mm_full_article_convergence": fig21_full,
        "fig21_ground_sheet_representation_comparison": ground_cmp,
        "fig21_101p6mm_axial_z_convergence": axial_prov,
        "central_discrimination_gate_evaluation": {
            "is_resolved": is_resolved,
            "physical_scale_discrimination_status": phys_status,
            "is_conserved_to_discriminating_threshold": is_conserved,
            "conservation_status": cons_status,
            "whole_body_status": whole_body_status,
            "combined_uncertainty_rss_n": rss_n,
            "conservative_uncertainty_linear_n": lin_n,
            "uncertainty_budget_summary": budget_summary,
        },
    }

    _check_recursive_finiteness(payload)
    digest = _canonical_sha256(payload)
    artifact = {
        "artifact_sha256": digest,
        "payload": payload,
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(artifact, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"Wrote verified P2 R10 evidence artifact to {output_path} (sha256={digest}, runtime={total_runtime_s:.2f}s)")
    return artifact


def verify_committed_artifact(path: Path) -> None:
    raw = json.loads(path.read_text(encoding="utf-8"))
    payload = raw["payload"]
    _check_recursive_finiteness(payload)
    actual = _canonical_sha256(payload)
    expected = raw["artifact_sha256"]
    if actual != expected:
        raise AssertionError(f"Artifact SHA-256 mismatch: expected {expected}, computed {actual}")
    gate = payload["central_discrimination_gate_evaluation"]
    assert gate["is_resolved"] is False, "FIG. 21 must fail closed while model parameters/errors exceed 23.7 uN"
    assert gate["combined_uncertainty_rss_n"] is None, "Incomplete budget must keep combined_uncertainty_rss_n null"
    assert gate["conservative_uncertainty_linear_n"] is None, "Incomplete budget must keep conservative_uncertainty_linear_n null"
    assert payload["provenance"]["whole_body_thrust_status"] == "NOT MEASURED / NOT ESTABLISHED"
    print(f"Verified P2 R10 evidence artifact {path} (sha256={actual})")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate or verify P2 R10 full-article conforming evidence.")
    parser.add_argument(
        "--output",
        type=Path,
        default=REPO_ROOT / "docs" / "evidence" / "p2_r10_full_article_evidence.json",
    )
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    if args.verify_only:
        verify_committed_artifact(args.output)
    else:
        generate_r10_evidence(args.output)


if __name__ == "__main__":
    main()
