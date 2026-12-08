"""Dedicated R10 TDD regression suite for ChatGPT Independent P2 R9 Findings (F1–F5 & review discovery).

Tests:
    - P2-R9-F5: Fail-closed incomplete uncertainty budgets (null combined totals on any missing/unqualified term)
    - Review discovery hardening: fail-closed on missing/empty directories, mismatched rounds, unauthorized fallback
    - P2-R9-F4: Multi-level per-body & axial convergence qualification (generalized p_obs, exact zero, non-asymptotic rejection)
    - P2-R9-F2: Per-grid >=3-clearance qualification, zero coarse-to-fine copying, monotonic decay != proven infinite bound
    - P2-R9-F3: Independent 3D analytical conforming dielectric virtual-work benchmark & FIG. 21 three-way closure
    - P2-R9-F1: Full 101.6 mm FIG. 21 physically fixed geometry, 0.25 mm vs zero-thickness ground sheet, and artifact SHA-256 verification
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from exodus_conforming_3d import (
    DIELECTRIC_CLOSURE_REL_TOL,
    DISCRIMINATING_THRESHOLD_N,
    EvaluatedReferenceApplicabilityContext,
    ExactReferenceProvenance,
    PerLevelSolveEvidence,
    build_conforming_3d_grid,
    compute_canonical_reference_applicability_sha256,
    compute_multilevel_convergence_metrics,
    qualify_domain_clearance_sweep,
    run_conforming_3d_dielectric_virtual_work_benchmark,
    run_conforming_fig21_ground_sheet_comparison,
    solve_conforming_fig21_3d,
)
from exodus_hypothesis_evaluator import (
    CURRENT_GOVERNING_REVIEW,
    discover_governing_review_round,
    evaluate_physical_scale_discrimination_gate,
    run_3d_mesh_convergence_study,
)
from exodus_patent_geometry import ExodusPatentParameters

REPO_ROOT = Path(__file__).resolve().parent.parent


class ExodusP2R10RemediationTests(unittest.TestCase):
    """Comprehensive R10 remediation regressions covering P2-R9-F1 through P2-R9-F5."""

    def test_p2_r10_f5_fail_closed_incomplete_uncertainty_budgets(self):
        """P2-R9-F5: Full combined uncertainty totals MUST be None whenever ANY required component is missing/unqualified."""
        base_kwargs = dict(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=1.0e-6,
            mesh_force_discretization_uncertainty_n=2.0e-6,
            domain_boundary_clearance_uncertainty_n=2.0e-6,
            missing_parameter_model_uncertainty_n=2.0e-6,
            relative_residual=0.001,
            whole_body_status="VERIFIED_CONSERVATIVE_ALL_BODIES_CLOSED",
            discriminating_threshold_n=DISCRIMINATING_THRESHOLD_N,
            missing_parameter_model_is_bounded=True,
            z_mesh_discretization_uncertainty_n=2.0e-6,
            mesh_error_is_qualified=True,
            axial_error_is_qualified=True,
            domain_bound_is_qualified=True,
            mesh_qualification_provenance={
                "provenance_type": "mesh_convergence",
                "num_levels": 3,
                "is_qualified": True,
                "bound_classification": "VALIDATED_UNCERTAINTY_BOUND",
                "reported_uncertainty_n": 2.0e-6,
                "blade_length_m": 0.1016,
                "matched_lateral_level": 3,
                "z_refinement_level": 3,
                "referenced_clearance_multiplier": 1.0,
                "fixed_lateral_dx_m": 0.0005291667,
                "fixed_lateral_dy_m": 0.0005291667,
                "fixed_axial_dz_m": 0.0042333333,
                "solve_id": "test_p2_r10_f5_solve",
                "input_parameters_sha256": "c" * 64,
                "evidence_source": "synthetic_unit_test_fixture:mesh_bound",
                "evidence_artifact_sha256": "1" * 64,
                "qualification_scope": "synthetic_unit_test_fixture",
                "is_stale": False,
            },
            axial_study_provenance={
                "provenance_type": "axial_convergence",
                "num_levels": 3,
                "is_qualified": True,
                "bound_classification": "VALIDATED_UNCERTAINTY_BOUND",
                "reported_uncertainty_n": 2.0e-6,
                "blade_length_m": 0.1016,
                "matched_lateral_level": 3,
                "z_refinement_level": 3,
                "referenced_clearance_multiplier": 1.0,
                "fixed_lateral_dx_m": 0.0005291667,
                "fixed_lateral_dy_m": 0.0005291667,
                "finest_axial_dz_m": 0.0042333333,
                "solve_id": "test_p2_r10_f5_solve",
                "input_parameters_sha256": "c" * 64,
                "evidence_source": "synthetic_unit_test_fixture:axial_bound",
                "evidence_artifact_sha256": "2" * 64,
                "qualification_scope": "synthetic_unit_test_fixture",
                "is_stale": False,
            },
            domain_qualification_provenance={
                "provenance_type": "domain_truncation",
                "num_levels": 4,
                "is_qualified": True,
                "bound_classification": "VALIDATED_UNCERTAINTY_BOUND",
                "reported_uncertainty_n": 2.0e-6,
                "blade_length_m": 0.1016,
                "matched_lateral_level": 3,
                "z_refinement_level": 3,
                "fixed_lateral_dx_m": 0.0005291667,
                "fixed_lateral_dy_m": 0.0005291667,
                "fixed_axial_dz_m": 0.0042333333,
                "referenced_clearance_multiplier": 1.0,
                "solve_id": "test_p2_r10_f5_solve",
                "input_parameters_sha256": "c" * 64,
                "evidence_source": "synthetic_unit_test_fixture:domain_bound",
                "evidence_artifact_sha256": "3" * 64,
                "qualification_scope": "synthetic_unit_test_fixture",
                "is_stale": False,
            },
            evaluated_solve_context={
                "blade_length_m": 0.1016,
                "refinement_level": 3,
                "z_refinement_level": 3,
                "clearance_multiplier": 1.0,
                "lateral_dx_m": 0.0005291667,
                "lateral_dy_m": 0.0005291667,
                "axial_dz_m": 0.0042333333,
                "solve_id": "test_p2_r10_f5_solve",
                "input_parameters_sha256": "c" * 64,
            },
            allow_synthetic_test_fixture=True,
        )

        # Positive control: all 6 components present, bounded, qualified, and < 23.7 uN
        is_res, status, is_cons, _, rss, lin, summary = evaluate_physical_scale_discrimination_gate(**base_kwargs)
        self.assertTrue(is_res)
        self.assertTrue(is_cons)
        self.assertEqual(status, "RESOLVED_CONSERVED_WITHIN_DISCRIMINATING_THRESHOLD")
        self.assertIsNotNone(rss)
        self.assertIsNotNone(lin)
        self.assertIsNotNone(summary["correlated_numerical_linear_sum_n"])
        self.assertEqual(summary["uncertainty_budget_completeness_status"], "COMPLETE_ALL_SIX_COMPONENTS_QUALIFIED")
        self.assertEqual(summary["missing_or_unqualified_components"], [])

        # Adversarial omission / unqualification matrix: EVERY case MUST yield rss=None, lin=None, is_resolved=False
        incomplete_cases = [
            ("missing_domain", {"domain_boundary_clearance_uncertainty_n": None}),
            ("missing_model", {"missing_parameter_model_uncertainty_n": None, "missing_parameter_model_is_bounded": False}),
            ("unbounded_model", {"missing_parameter_model_uncertainty_n": 1.0e-6, "missing_parameter_model_is_bounded": False}),
            ("missing_axial", {"z_mesh_discretization_uncertainty_n": None}),
            ("missing_mesh", {"mesh_force_discretization_uncertainty_n": None}),
            ("multiple_missing", {"domain_boundary_clearance_uncertainty_n": None, "z_mesh_discretization_uncertainty_n": None, "missing_parameter_model_uncertainty_n": None, "missing_parameter_model_is_bounded": False}),
            ("unqualified_mesh", {"mesh_error_is_qualified": False}),
            ("unqualified_axial", {"axial_error_is_qualified": False}),
            ("unqualified_domain", {"domain_bound_is_qualified": False}),
            ("two_level_axial_provenance", {"axial_study_provenance": {"num_levels": 2, "is_qualified": True}}),
            ("unqualified_axial_provenance", {"axial_study_provenance": {"num_levels": 3, "is_qualified": False}}),
        ]
        for label, overrides in incomplete_cases:
            with self.subTest(case=label):
                kw = dict(base_kwargs)
                kw.update(overrides)
                r_res, _, r_cons, _, r_rss, r_lin, r_sum = evaluate_physical_scale_discrimination_gate(**kw)
                self.assertFalse(r_res, f"{label} must not resolve")
                self.assertFalse(r_cons, f"{label} must not mark conserved")
                self.assertIsNone(r_rss, f"{label} MUST return combined_rss_n=None (never silent 0.0 substitution)")
                self.assertIsNone(r_lin, f"{label} MUST return conservative_linear_n=None")
                self.assertEqual(r_sum["uncertainty_budget_completeness_status"], "INCOMPLETE_MISSING_OR_UNQUALIFIED_COMPONENTS")
                self.assertEqual(r_sum["partial_budget_status"], "PARTIAL_KNOWN_COMPONENTS_ONLY_NOT_GATE_QUALIFYING")
                self.assertGreater(len(r_sum["missing_or_unqualified_components"]), 0)

        # Invalid numerical inputs (NaN, Inf, negative, bool, non-positive threshold) MUST fail closed
        invalid_cases = [
            {"linear_algebra_solver_residual_n": float("nan")},
            {"discrete_momentum_closure_residual_n": float("inf")},
            {"mesh_force_discretization_uncertainty_n": -1e-6},
            {"domain_boundary_clearance_uncertainty_n": float("-inf")},
            {"z_mesh_discretization_uncertainty_n": True},
            {"missing_parameter_model_uncertainty_n": -5.0},
            {"discriminating_threshold_n": 0.0},
        ]
        for bad in invalid_cases:
            with self.subTest(invalid=bad):
                kw = dict(base_kwargs)
                kw.update(bad)
                r_res, _, _, _, r_rss, r_lin, _ = evaluate_physical_scale_discrimination_gate(**kw)
                self.assertFalse(r_res)
                self.assertIsNone(r_rss)
                self.assertIsNone(r_lin)

    def test_p2_r10_review_discovery_hardening(self):
        """P2-R9 & P2-R10 robustness: discover_governing_review_round fails closed on missing/empty/mismatched dirs."""
        self.assertEqual(CURRENT_GOVERNING_REVIEW, "P2_R16_REMEDIATION")
        self.assertEqual(discover_governing_review_round(require_match=True), "P2_R16_REMEDIATION")

        # Missing directory fails closed even with allow_fallback=False or require_match=True
        missing_dir = str(REPO_ROOT / "docs" / "reviews_does_not_exist_r10")
        with self.assertRaises(FileNotFoundError):
            discover_governing_review_round(reviews_dir=missing_dir, require_match=False)
        with self.assertRaises(FileNotFoundError):
            discover_governing_review_round(reviews_dir=missing_dir, require_match=True, allow_fallback=True)
        # Explicit audited override works ONLY when require_match=False
        self.assertEqual(
            discover_governing_review_round(reviews_dir=missing_dir, require_match=False, allow_fallback=True),
            CURRENT_GOVERNING_REVIEW,
        )

        # Empty directory fails closed
        with tempfile.TemporaryDirectory() as tmpdir:
            with self.assertRaises(ValueError):
                discover_governing_review_round(reviews_dir=tmpdir, require_match=False)
            with self.assertRaises(ValueError):
                discover_governing_review_round(reviews_dir=tmpdir, require_match=True, allow_fallback=True)

            # Mismatched review round fails closed when require_match=True
            fake_review = Path(tmpdir) / "2026-12-02-P2-CHATGPT-R99-REVIEW.md"
            fake_review.write_text("# Fake R99\n", encoding="utf-8")
            self.assertEqual(discover_governing_review_round(reviews_dir=tmpdir, require_match=False), "P2_R99_REMEDIATION")
            with self.assertRaises(ValueError):
                discover_governing_review_round(reviews_dir=tmpdir, require_match=True)

    def test_p2_r10_f4_multilevel_convergence_qualification_engine(self):
        """P2-R9-F4: Multi-level convergence engine handles p_obs, exact zero, non-asymptotic & residual checks."""
        # 1. Uniform factor-2 exact p=2.0 convergence: f(h) = 1.0 + 10.0 * h^2
        hs = (0.004, 0.002, 0.001)
        vals = tuple(1.0 + 10.0 * (h ** 2) for h in hs)
        rec = compute_multilevel_convergence_metrics(hs, vals, solver_residual_forces_n=(1e-12, 1e-12, 1e-12), quantity_name="blade")
        self.assertTrue(rec.is_asymptotic_qualified)
        self.assertAlmostEqual(rec.observed_order_p, 2.0, places=4)
        self.assertAlmostEqual(rec.extrapolated_value_n, 1.0, places=8)
        self.assertGreater(rec.gci_error_estimate_n, 0.0)
        self.assertEqual(rec.error_estimate_classification, "RICHARDSON_GCI_ESTIMATE_NOT_MATHEMATICAL_GUARANTEED_BOUND")

        # 2. Non-uniform refinement ratios (r32=2.0, r21=1.5) exact p=2.0 recovery
        hs_nu = (0.006, 0.003, 0.002)
        vals_nu = tuple(-0.5 + 4.0 * (h ** 2) for h in hs_nu)
        rec_nu = compute_multilevel_convergence_metrics(
            hs_nu, vals_nu, solver_residual_forces_n=(1e-12, 1e-12, 1e-12), quantity_name="ground"
        )
        self.assertTrue(rec_nu.is_asymptotic_qualified)
        self.assertAlmostEqual(rec_nu.observed_order_p, 2.0, places=3)
        self.assertAlmostEqual(rec_nu.extrapolated_value_n, -0.5, places=7)

        # 3. Synthetic exact analytical zero error verified against independent reference with evaluated applicability -> justified 0.0
        cfg_sha_r10 = hashlib.sha256(b"r10_sym_null_cfg").hexdigest()
        base_ctx_r10 = EvaluatedReferenceApplicabilityContext(
            configuration_id="r10_synthetic_odd_symmetry",
            configuration_sha256=cfg_sha_r10,
            dimensionality_and_idealization="EXACT_ODD_INVERSION_SYMMETRIC_3D_BVP",
            physical_geometry={
                "electrode_x_positions_m": (-0.01, 0.01),
                "electrode_voltages_v": (-25000.0, 25000.0),
                "blade_symmetry_max_asymmetry_m": 0.0,
                "boundary_symmetry_max_asymmetry_m": 0.0,
                "dielectric_symmetry_max_asymmetry_m": 0.0,
                "is_finite_3d_asymmetric_article": False,
            },
            excitation_voltage_v=25000.0,
            boundary_condition_summary="dirichlet_symmetric_odd_inversion",
            quantity_name="sym_null",
            force_component="x",
            sign_convention="odd_inversion_net_force_x_antisymmetric_under_x_to_minus_x",
            per_level_solves=tuple(
                PerLevelSolveEvidence(f"r10_sym_{i+1}", float(h), 0.0, 0.0, cfg_sha_r10)
                for i, h in enumerate(hs)
            ),
            solver_force_error_is_certified_bound=True,
            certified_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
        )
        ctx_r10 = EvaluatedReferenceApplicabilityContext(
            **{**base_ctx_r10.__dict__, "applicability_evidence_sha256": compute_canonical_reference_applicability_sha256(base_ctx_r10)}
        )
        rec_zero = compute_multilevel_convergence_metrics(
            hs, (0.0, 0.0, 0.0), solver_residual_forces_n=(0.0, 0.0, 0.0),
            quantity_name="sym_null",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=ExactReferenceProvenance(
                reference_id="symmetry_odd_inversion_exact_zero",
                derivation_source="Odd symmetry inversion guarantees F_x = 0 identically.",
                reference_value_n=0.0,
                reference_uncertainty_n=0.0,
                is_independently_verified=True,
                is_closed_form_exact=True,
                geometry_parameters={"symmetric_geometry": True},
            ),
            evaluated_applicability_context=ctx_r10,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertTrue(rec_zero.is_asymptotic_qualified)
        self.assertEqual(rec_zero.qualification_status, "SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED")
        self.assertEqual(rec_zero.gci_error_estimate_n, 0.0)

        # 4. Oscillatory sequence -> rejected with non-zero finest diagnostic envelope
        rec_osc = compute_multilevel_convergence_metrics(
            hs, (1.0, 1.05, 1.02), solver_residual_forces_n=(1e-12, 1e-12, 1e-12), quantity_name="osc"
        )
        self.assertFalse(rec_osc.is_asymptotic_qualified)
        self.assertEqual(rec_osc.qualification_status, "UNQUALIFIED_NON_ASYMPTOTIC_OSCILLATORY")
        self.assertIsNone(rec_osc.gci_error_estimate_n)
        self.assertGreater(rec_osc.diagnostic_finest_envelope_n, 0.0)

        # 5. Diverging sequence -> rejected
        rec_div = compute_multilevel_convergence_metrics(
            hs, (1.0, 1.01, 1.05), solver_residual_forces_n=(1e-12, 1e-12, 1e-12), quantity_name="div"
        )
        self.assertFalse(rec_div.is_asymptotic_qualified)
        self.assertEqual(rec_div.qualification_status, "UNQUALIFIED_NON_CONTRACTING_OR_DIVERGING")

        # 6. Out-of-range p_obs (p=0.2) -> rejected
        vals_low_p = tuple(1.0 + 0.1 * (h ** 0.2) for h in hs)
        rec_lowp = compute_multilevel_convergence_metrics(
            hs, vals_low_p, solver_residual_forces_n=(1e-12, 1e-12, 1e-12), quantity_name="low_p"
        )
        self.assertFalse(rec_lowp.is_asymptotic_qualified)
        self.assertEqual(rec_lowp.qualification_status, "UNQUALIFIED_OUT_OF_RANGE_OBSERVED_ORDER")

        # 7. Solver residual contamination -> rejected
        rec_res = compute_multilevel_convergence_metrics(hs, vals, solver_residual_forces_n=(1e-4, 1e-4, 1e-4), quantity_name="res_bad")
        self.assertFalse(rec_res.is_asymptotic_qualified)
        self.assertEqual(rec_res.qualification_status, "UNQUALIFIED_SOLVER_RESIDUAL_CONTAMINATED")

        # 8. Fewer than 3 levels raises ValueError
        with self.assertRaises(ValueError):
            compute_multilevel_convergence_metrics((0.002, 0.001), (1.0, 1.01))

    def test_p2_r10_f2_domain_clearance_qualification_and_no_coarse_copying(self):
        """P2-R9-F2: >=3 clearances required; monotonic decay != proven infinite bound; zero coarse-to-fine copying."""
        with self.assertRaises(ValueError):
            qualify_domain_clearance_sweep((1.0, 2.0), (1.0, 0.9), (1.0, 0.9), (0.0, 0.0), (0.1, 0.05), (0.0, 0.0), "g", 1)

        # Power-law q=2 decay -> asymptotic estimate explicitly NOT qualified as a validated bound (P2-R10-F3)
        mults = (1.0, 1.5, 2.0)
        b_q2 = tuple(1.0 + 0.04 * (m ** -2.0) for m in mults)
        g_q2 = tuple(-1.0 - 0.03 * (m ** -2.0) for m in mults)
        d_q2 = tuple(0.05 + 0.01 * (m ** -2.0) for m in mults)
        w_q2 = tuple(-0.08 * (m ** -2.0) for m in mults)
        n_q2 = tuple(1e-4 * (m ** -2.0) for m in mults)
        q2_res = qualify_domain_clearance_sweep(mults, b_q2, g_q2, d_q2, w_q2, n_q2, "grid_q2", 2)
        self.assertTrue(q2_res.is_monotonically_decaying)
        self.assertTrue(q2_res.asymptotic_estimate_is_available)
        self.assertFalse(q2_res.domain_truncation_bound_is_qualified)
        self.assertIsNone(q2_res.validated_domain_bound_n)
        self.assertEqual(q2_res.domain_truncation_bound_status, "ASYMPTOTIC_POWER_LAW_ESTIMATE_NOT_VALIDATED_BOUND")
        self.assertAlmostEqual(q2_res.asymptotic_decay_exponent_q, 2.0, places=2)

        # Monotonic decay with sub-linear q=0.3 -> monotonic decay ALONE does NOT qualify an infinite bound!
        b_slow = tuple(1.0 + 0.04 * (m ** -0.3) for m in mults)
        slow_res = qualify_domain_clearance_sweep(mults, b_slow, g_q2, d_q2, w_q2, n_q2, "grid_slow", 2)
        self.assertTrue(slow_res.is_monotonically_decaying)
        self.assertFalse(slow_res.domain_truncation_bound_is_qualified)
        self.assertIsNone(slow_res.asymptotic_truncation_estimate_n)
        self.assertEqual(slow_res.domain_truncation_bound_status, "UNQUALIFIED_FINITE_BOX_SENSITIVITY_ONLY_NOT_PROVEN_INFINITE_BOUND")

        # Verify run_3d_mesh_convergence_study does NOT copy coarse-grid domain sensitivity to fine levels
        p_fast = ExodusPatentParameters.figs_4_to_8_schematic(
            blade_length_m=0.0254,
            enclosure_margin_x_m=0.0127,
            enclosure_margin_y_m=0.0127,
            enclosure_margin_z_m=0.010,
        )
        mesh_res = run_3d_mesh_convergence_study(
            subdivisions=(1, 2, 3),
            base_params=p_fast,
            h0_lateral_m=0.00254,
            dz_m=0.00508,
            refine_z=False,
            calibrate_domain_clearance_per_grid=False,
        )
        self.assertEqual(len(mesh_res), 3)
        for lvl in mesh_res:
            self.assertIsNone(lvl.domain_boundary_clearance_uncertainty_n)
            self.assertIsNone(lvl.combined_uncertainty_rss_n)
            self.assertGreater(lvl.mesh_force_discretization_uncertainty_n, 0.0)
            self.assertIn("per_body_mesh_convergence", lvl.uncertainty_budget_summary)

    def test_p2_r10_f3_conforming_3d_dielectric_benchmark_and_fig21_closure(self):
        """P2-R9-F3: Independent 3D analytical dielectric virtual-work benchmark & FIG. 21 three-way closure."""
        bench = run_conforming_3d_dielectric_virtual_work_benchmark(levels=(1, 2, 4))
        self.assertTrue(bench["passes_predeclared_closure_tolerance"])
        self.assertTrue(bench["three_way_contracts_with_refinement"])
        self.assertTrue(bench["kh_vs_vw_contracts_with_refinement"])
        self.assertLessEqual(bench["finest_max_three_way_rel_discrepancy"], DIELECTRIC_CLOSURE_REL_TOL)
        finest_lv = bench["levels"][-1]
        self.assertLess(finest_lv["virtual_work_vs_analytic_rel_err"], 0.05)
        self.assertLess(finest_lv["interface_vs_analytic_rel_err"], 0.05)

        # Full declared 101.6 mm FIG. 21 conforming three-way dielectric closure across k=1, 2, 3:
        # Must contract monotonically and satisfy predeclared <= 5.0% tolerance at k=3!
        res1 = solve_conforming_fig21_3d(refinement_level=1, compute_dielectric_virtual_work=True)
        res2 = solve_conforming_fig21_3d(refinement_level=2, compute_dielectric_virtual_work=True)
        res3 = solve_conforming_fig21_3d(refinement_level=3, compute_dielectric_virtual_work=True)
        for r in (res1, res2, res3):
            self.assertAlmostEqual(r.blade_length_m, 0.1016, places=6)
            self.assertAlmostEqual(r.ground_thickness_ratio, 1.0, places=6)
            self.assertIsNotNone(r.dielectric_virtual_work_x_n)
            self.assertIsNotNone(r.dielectric_three_way_rel_discrepancy)
        self.assertLess(res2.dielectric_three_way_rel_discrepancy, res1.dielectric_three_way_rel_discrepancy)
        self.assertLess(res3.dielectric_three_way_rel_discrepancy, res2.dielectric_three_way_rel_discrepancy)
        self.assertLessEqual(res3.dielectric_three_way_rel_discrepancy, DIELECTRIC_CLOSURE_REL_TOL)
        self.assertEqual(res3.dielectric_closure_status, "CONFORMING_THREE_WAY_VERIFIED_WITHIN_REL_TOL")

    def test_p2_r10_f1_conforming_fig21_ground_sheet_control_and_artifact_integrity(self):
        """P2-R9-F1 & Step 5: Exact fixed geometry, 0.25mm vs zero-thickness sheet, committed R10 artifact & frozen blobs."""
        params = ExodusPatentParameters.fig_21_nine_blade_article(
            blade_length_m=0.1016,
            enclosure_margin_x_m=0.0127,
            enclosure_margin_y_m=0.0127,
            enclosure_margin_z_m=0.0127,
        )
        g1 = build_conforming_3d_grid(params, refinement_level=1, ground_sheet_mode="finite_thickness_0p25mm")
        g2 = build_conforming_3d_grid(params, refinement_level=2, ground_sheet_mode="finite_thickness_0p25mm")
        self.assertEqual(g1.feature_coords_m, g2.feature_coords_m)
        self.assertAlmostEqual(g1.feature_coords_m["ground_thickness_m"], 0.00025, places=9)
        self.assertAlmostEqual(g2.feature_coords_m["ground_thickness_m"], 0.00025, places=9)

        # Independent ground-sheet representation control (0.25mm slab vs zero-thickness sheet)
        cmp_res = run_conforming_fig21_ground_sheet_comparison(refinement_level=1, params=params)
        self.assertAlmostEqual(cmp_res["finite_thickness_0p25mm"]["actual_ground_thickness_m"], 0.00025, places=9)
        self.assertEqual(cmp_res["zero_thickness_sheet"]["actual_ground_thickness_m"], 0.0)
        self.assertGreater(cmp_res["delta_blade_n"], 0.0)

        # Verify committed full-article R10 evidence artifact & SHA-256 digest
        art_path = REPO_ROOT / "docs" / "evidence" / "p2_r10_full_article_evidence.json"
        self.assertTrue(art_path.exists(), f"Missing R10 evidence artifact: {art_path}")
        raw = json.loads(art_path.read_text(encoding="utf-8"))
        payload = raw["payload"]
        canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
        self.assertEqual(hashlib.sha256(canonical).hexdigest(), raw["artifact_sha256"])

        f21 = payload["fig21_101p6mm_full_article_convergence"]
        self.assertEqual(f21["blade_length_m"], 0.1016)
        self.assertEqual(len(f21["solves"]), 3)
        self.assertTrue(f21["geometry_physically_fixed"])
        self.assertEqual(f21["max_physical_feature_coord_drift_m"], 0.0)
        self.assertTrue(f21["dielectric_three_way_contracts"])
        self.assertLessEqual(f21["finest_dielectric_three_way_rel_discrepancy"], DIELECTRIC_CLOSURE_REL_TOL)

        # Per-grid >=3-clearance sweeps must exist on ALL 3 levels with distinct computed sensitivities
        doms = f21["per_grid_domain_studies"]
        self.assertEqual(len(doms), 3)
        sens_vals = [d["finite_box_placement_sensitivity_n"] for d in doms]
        self.assertEqual(len(set(round(x, 12) for x in sens_vals)), 3, "Per-grid domain sensitivities must not be copied")

        # Axial study must have >=3 levels across all 5 bodies
        ax = payload["fig21_101p6mm_axial_z_convergence"]
        self.assertGreaterEqual(ax["num_levels"], 3)
        self.assertGreaterEqual(len(ax["per_body_records"]), 5)

        # Discrimination gate must fail closed truthfully with null combined totals while incomplete/unresolved
        gate = payload["central_discrimination_gate_evaluation"]
        self.assertFalse(gate["is_resolved"])
        self.assertIsNone(gate["combined_uncertainty_rss_n"])
        self.assertIsNone(gate["conservative_uncertainty_linear_n"])
        self.assertEqual(payload["provenance"]["whole_body_thrust_status"], "NOT MEASURED / NOT ESTABLISHED")

        # All four protected frozen blobs unchanged
        expected_blobs = {
            "electrostatics_baseline.py": "97f65dfa25db7730323edd5e52c98b17371fdeaa",
            "electrostatics_numerics.py": "a29f1f3a55946f33760179677dd3dbeb6a2ebde2",
            "docs/V1_SOLVER_INTEGRATION_SPEC.md": "3ccf8ae0e8caa4d367d93eddd173dda98a13f00a",
            "docs/V2_FORCE_STORY_SPEC.md": "7d4b66be574b937f3750d135f351d3b1e6e3f142",
        }
        for rel_path, exp_hash in expected_blobs.items():
            act = subprocess.check_output(["git", "hash-object", rel_path], cwd=str(REPO_ROOT), text=True).strip()
            self.assertEqual(act, exp_hash, f"Protected frozen blob changed: {rel_path}")


if __name__ == "__main__":
    unittest.main()
