"""Dedicated R11 adversarial TDD regression suite for ChatGPT Independent P2 R10 Findings (F1–F5).

Covers:
    - P2-R10-F1: Fail-closed qualification defaults, explicit typed matching provenance, diagnostic vs bound
                 separation, mandatory correlated-uncertainty counterexample (1, 1, 8, 8, 8, 8 uN -> RSS 16.06 uN,
                 correlated 32 uN, linear 34 uN vs 23.7 uN -> NOT RESOLVED), and production caller audit.
    - P2-R10-F2: Manufactured dielectric interface benchmark (unequal half-cells, rejecting harmonic epsilon),
                 manufactured unequal-half-cell conductor & zero-thickness ground-sheet field/traction benchmark,
                 homogeneous_only fail-closed rejection, contour-offset sensitivity, and independent electrode vs
                 article vs dielectric vs wall comparison.
    - P2-R10-F3: Domain qualification strictly referenced to evaluated 1.0x solve, 1.0x->1.5x vs 1.5x->2.0x vs
                 3.0x holdout separation, zero near-body mesh drift, H1/net inclusion, separate physical wall
                 reaction, and asymptotic estimate != validated bound (domain_truncation_bound_is_qualified=False).
    - P2-R10-F4: Constant biased sequence rejection (zero variation != proven zero error), missing/invalid solver
                 residual rejection, proxy vs certified bound distinction, matched lateral-level axial refinement
                 and directional cross-terms, H1 literal & half-factor convergence, and separate abs/rel criteria.
    - P2-R10-F5: Semantic evidence verification & tamper-resistance (tampered+rehashed forces/convergence/gate,
                 stale scientific source SHA or code hash, frozen blob tamper, inconsistent qualification states,
                 and deterministic regeneration excluding nondeterministic runtime/timestamp metadata).
"""

from __future__ import annotations

import copy
import hashlib
import json
import math
import subprocess
import tempfile
import unittest
from dataclasses import asdict
from pathlib import Path

from exodus_conforming_3d import (
    DIELECTRIC_CLOSURE_REL_TOL,
    DISCRIMINATING_THRESHOLD_N,
    build_conforming_3d_grid,
    compute_multilevel_convergence_metrics,
    qualify_domain_clearance_sweep,
    run_conforming_fig21_directional_interaction_study,
    run_manufactured_dielectric_interface_benchmark,
    run_manufactured_unequal_half_cell_conductor_benchmark,
    solve_conforming_fig21_3d,
)
from exodus_hypothesis_evaluator import (
    CURRENT_GOVERNING_REVIEW,
    VALIDATED_UNCERTAINTY_BOUND_CLASSIFICATION,
    CovarianceModelProvenance,
    EvaluatedSolveContext,
    NumericalQualificationProvenance,
    discover_governing_review_round,
    evaluate_physical_scale_discrimination_gate,
    run_3d_mesh_convergence_study,
    run_3d_z_mesh_convergence_study,
    solve_exodus_electrostatics_3d,
)
from exodus_patent_geometry import ExodusPatentParameters
from scripts.run_p2_r11_full_article_study import (
    R10_HISTORICAL_EVIDENCE_PATH,
    R11_EVIDENCE_PATH,
    _canonical_sha256,
    compare_stripped_payloads,
    strip_nondeterministic_metadata,
    verify_r11_evidence_artifact,
)

REPO_ROOT = Path(__file__).resolve().parent.parent


def _make_valid_gate_kwargs(
    u_solver: float = 1.0e-6,
    u_closure: float = 2.0e-6,
    u_mesh: float = 2.0e-6,
    u_axial: float = 2.0e-6,
    u_domain: float = 2.0e-6,
    u_model: float = 1.0e-6,
    blade_length_m: float = 0.1016,
    refinement_level: int = 3,
    clearance_multiplier: float = 1.0,
) -> dict:
    ctx = EvaluatedSolveContext(
        blade_length_m=blade_length_m,
        refinement_level=refinement_level,
        clearance_multiplier=clearance_multiplier,
        lateral_dx_m=0.0005291667,
        lateral_dy_m=0.0005291667,
        axial_dz_m=0.0042333333,
        solve_id="unit_test_validated_solve",
    )
    mesh_prov = NumericalQualificationProvenance(
        provenance_type="mesh_convergence",
        num_levels=3,
        is_qualified=True,
        bound_classification=VALIDATED_UNCERTAINTY_BOUND_CLASSIFICATION,
        reported_uncertainty_n=u_mesh,
        blade_length_m=blade_length_m,
        evidence_source="unit_test_validated_mesh_bound",
    )
    axial_prov = NumericalQualificationProvenance(
        provenance_type="axial_convergence",
        num_levels=3,
        is_qualified=True,
        bound_classification=VALIDATED_UNCERTAINTY_BOUND_CLASSIFICATION,
        reported_uncertainty_n=u_axial,
        blade_length_m=blade_length_m,
        matched_lateral_level=refinement_level,
        fixed_lateral_dx_m=ctx.lateral_dx_m,
        fixed_lateral_dy_m=ctx.lateral_dy_m,
        evidence_source="unit_test_validated_axial_bound",
    )
    domain_prov = NumericalQualificationProvenance(
        provenance_type="domain_truncation",
        num_levels=4,
        is_qualified=True,
        bound_classification=VALIDATED_UNCERTAINTY_BOUND_CLASSIFICATION,
        reported_uncertainty_n=u_domain,
        blade_length_m=blade_length_m,
        referenced_clearance_multiplier=clearance_multiplier,
        evidence_source="unit_test_validated_domain_bound",
    )
    return dict(
        linear_algebra_solver_residual_n=u_solver,
        discrete_momentum_closure_residual_n=u_closure,
        mesh_force_discretization_uncertainty_n=u_mesh,
        domain_boundary_clearance_uncertainty_n=u_domain,
        missing_parameter_model_uncertainty_n=u_model,
        relative_residual=0.001,
        whole_body_status="VERIFIED_CONSERVATIVE_ALL_BODIES_CLOSED",
        discriminating_threshold_n=DISCRIMINATING_THRESHOLD_N,
        missing_parameter_model_is_bounded=True,
        z_mesh_discretization_uncertainty_n=u_axial,
        mesh_error_is_qualified=True,
        axial_error_is_qualified=True,
        domain_bound_is_qualified=True,
        mesh_qualification_provenance=mesh_prov,
        axial_study_provenance=axial_prov,
        domain_qualification_provenance=domain_prov,
        evaluated_solve_context=ctx,
    )


class ExodusP2R11RemediationTests(unittest.TestCase):
    """Comprehensive adversarial regression suite for P2-R10-F1 through P2-R10-F5."""

    def test_p2_r11_f1_mandatory_correlated_counterexample_and_fail_closed_provenance(self):
        """P2-R10-F1: Mandatory counterexample (1, 1, 8, 8, 8, 8 uN) MUST NOT resolve; defaults & provenance fail closed."""
        self.assertEqual(CURRENT_GOVERNING_REVIEW, "P2_R10_REMEDIATION")
        self.assertEqual(discover_governing_review_round(require_match=True), "P2_R10_REMEDIATION")

        # 1. Positive control: all 6 validated bounds with conservative linear sum 10 uN < 23.7 uN -> RESOLVED
        pos_kw = _make_valid_gate_kwargs(
            u_solver=1.0e-6, u_closure=2.0e-6, u_mesh=2.0e-6, u_axial=2.0e-6, u_domain=2.0e-6, u_model=1.0e-6
        )
        is_res, status, is_cons, _, rss, lin, summary = evaluate_physical_scale_discrimination_gate(**pos_kw)
        self.assertTrue(is_res)
        self.assertTrue(is_cons)
        self.assertEqual(status, "RESOLVED_CONSERVED_WITHIN_DISCRIMINATING_THRESHOLD")
        self.assertAlmostEqual(lin, 10.0e-6, places=12)
        self.assertAlmostEqual(summary["correlated_numerical_linear_sum_n"], 8.0e-6, places=12)

        # 2. MANDATORY R10-F1 ADVERSARIAL COUNTEREXAMPLE:
        #    solver=1 uN, model=1 uN, closure=mesh=axial=domain=8 uN
        #    RSS = 16.0623784 uN (< 23.7 uN), correlated = 32 uN, conservative linear = 34 uN >= 23.7 uN -> NOT RESOLVED!
        ce_kw = _make_valid_gate_kwargs(
            u_solver=1.0e-6, u_closure=8.0e-6, u_mesh=8.0e-6, u_axial=8.0e-6, u_domain=8.0e-6, u_model=1.0e-6
        )
        ce_res, ce_status, ce_cons, _, ce_rss, ce_lin, ce_sum = evaluate_physical_scale_discrimination_gate(**ce_kw)
        self.assertFalse(ce_res, "Mandatory R10-F1 counterexample MUST NOT resolve!")
        self.assertFalse(ce_cons)
        self.assertEqual(ce_status, "NOT_RESOLVED_CONSERVATIVE_OR_CORRELATED_UNCERTAINTY_EXCEEDS_THRESHOLD")
        self.assertAlmostEqual(ce_rss, math.sqrt(258.0) * 1e-6, places=12)
        self.assertAlmostEqual(ce_sum["correlated_numerical_linear_sum_n"], 32.0e-6, places=12)
        self.assertAlmostEqual(ce_lin, 34.0e-6, places=12)

        # Independently validated covariance model override (only when explicitly validated and < threshold)
        cov_kw = dict(ce_kw)
        cov_kw["covariance_model_provenance"] = CovarianceModelProvenance(
            is_independently_validated=True,
            combined_uncertainty_n=18.0e-6,
            covariance_method="verified_block_covariance_matrix",
            validation_reference="independent_benchmark_ref",
        )
        cov_res, _, _, _, _, _, cov_sum = evaluate_physical_scale_discrimination_gate(**cov_kw)
        self.assertTrue(cov_res)
        self.assertTrue(cov_sum["covariance_model_is_validated"])

        # 3. Fail-closed defaults: omitting qualification flags or provenance MUST fail closed with null totals
        is_def, _, _, _, rss_def, lin_def, sum_def = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=1e-6,
            mesh_force_discretization_uncertainty_n=1e-6,
            domain_boundary_clearance_uncertainty_n=1e-6,
            missing_parameter_model_uncertainty_n=1e-6,
            relative_residual=0.001,
            whole_body_status="VERIFIED_CONSERVATIVE_ALL_BODIES_CLOSED",
            discriminating_threshold_n=DISCRIMINATING_THRESHOLD_N,
            missing_parameter_model_is_bounded=True,
            z_mesh_discretization_uncertainty_n=1e-6,
        )
        self.assertFalse(is_def)
        self.assertIsNone(rss_def)
        self.assertIsNone(lin_def)
        self.assertEqual(sum_def["uncertainty_budget_completeness_status"], "INCOMPLETE_MISSING_OR_UNQUALIFIED_COMPONENTS")

        # 4. Adversarial provenance rejections (absent, malformed, stale, diagnostic-only, value/context mismatch)
        bad_prov_cases = [
            ("missing_axial_prov", {"axial_study_provenance": None}),
            ("missing_mesh_prov", {"mesh_qualification_provenance": None}),
            ("missing_domain_prov", {"domain_qualification_provenance": None}),
            ("malformed_axial_prov", {"axial_study_provenance": "not-a-dict"}),
            ("stale_axial_prov", {"axial_study_provenance": {**asdict(pos_kw["axial_study_provenance"]), "is_stale": True}}),
            ("bool_num_levels", {"axial_study_provenance": {**asdict(pos_kw["axial_study_provenance"]), "num_levels": True}}),
            ("diagnostic_only_mesh", {"mesh_qualification_provenance": {**asdict(pos_kw["mesh_qualification_provenance"]), "bound_classification": "RICHARDSON_GCI_ESTIMATE_NOT_MATHEMATICAL_GUARANTEED_BOUND"}}),
            ("asymptotic_only_domain", {"domain_qualification_provenance": {**asdict(pos_kw["domain_qualification_provenance"]), "bound_classification": "ASYMPTOTIC_POWER_LAW_ESTIMATE_NOT_VALIDATED_BOUND"}}),
            ("value_mismatch_mesh", {"mesh_qualification_provenance": {**asdict(pos_kw["mesh_qualification_provenance"]), "reported_uncertainty_n": 9.9e-6}}),
            ("lateral_mismatch_axial", {"axial_study_provenance": {**asdict(pos_kw["axial_study_provenance"]), "matched_lateral_level": 1}}),
            ("clearance_mismatch_domain", {"domain_qualification_provenance": {**asdict(pos_kw["domain_qualification_provenance"]), "referenced_clearance_multiplier": 2.0}}),
            ("blade_length_mismatch", {"mesh_qualification_provenance": {**asdict(pos_kw["mesh_qualification_provenance"]), "blade_length_m": 0.0254}}),
        ]
        for label, overrides in bad_prov_cases:
            with self.subTest(case=label):
                kw = dict(pos_kw)
                kw.update(overrides)
                r_ok, _, r_cons, _, r_rss, r_lin, r_sum = evaluate_physical_scale_discrimination_gate(**kw)
                self.assertFalse(r_ok, f"{label} MUST fail closed")
                self.assertFalse(r_cons)
                self.assertIsNone(r_rss, f"{label} MUST keep combined_rss_n=None")
                self.assertIsNone(r_lin, f"{label} MUST keep conservative_linear_n=None")
                self.assertGreater(len(r_sum["missing_or_unqualified_components"]), 0)

        # 5. Audit production callers fail closed cleanly
        p_small = ExodusPatentParameters.figs_4_to_8_schematic(
            blade_length_m=0.0254, enclosure_margin_x_m=0.0127, enclosure_margin_y_m=0.0127, enclosure_margin_z_m=0.010
        )
        single_res = solve_exodus_electrostatics_3d(p_small, dx_3d_m=0.00254, dy_3d_m=0.00254, dz_3d_m=0.00508, calibrate_domain_clearance=False)
        self.assertFalse(single_res.finite_3d_is_conserved)
        self.assertIsNone(single_res.combined_uncertainty_rss_n)
        self.assertFalse(single_res.uncertainty_budget_summary["mesh_error_is_qualified"])
        self.assertFalse(single_res.uncertainty_budget_summary["axial_error_is_qualified"])
        self.assertFalse(single_res.uncertainty_budget_summary["domain_bound_is_qualified"])

    def test_p2_r11_f2_manufactured_benchmarks_zero_sheet_and_contour_sensitivity(self):
        """P2-R10-F2: Manufactured dielectric jump, unequal-half-cell conductor & zero-sheet, contour offset sensitivity."""
        b_diel = run_manufactured_dielectric_interface_benchmark()
        self.assertTrue(b_diel["passes"], b_diel)
        self.assertTrue(b_diel["homogeneous_only_rejected_mixed_face"])
        self.assertLess(abs(b_diel["f_inner_uniform_vacuum_n"]), 1e-12)
        self.assertLess(b_diel["jump_rel_err"], 1e-12)
        self.assertLess(b_diel["kh_rel_err"], 1e-12)
        # Prove forbidden harmonic-epsilon normal stress formula is materially wrong (>50% error on eps=3.8!)
        self.assertGreater(b_diel["forbidden_harmonic_vs_vacuum_rel_err"], 0.5)

        b_cond = run_manufactured_unequal_half_cell_conductor_benchmark()
        self.assertTrue(b_cond["passes"], b_cond)
        self.assertLess(b_cond["finite_conductor_box_rel_err"], 1e-12)
        self.assertLess(b_cond["finite_conductor_direct_rel_err"], 1e-12)
        self.assertLess(b_cond["zero_sheet_ex_left_rel_err"], 1e-12)
        self.assertLess(b_cond["zero_sheet_ex_right_rel_err"], 1e-12)
        self.assertLess(b_cond["zero_sheet_direct_force_rel_err"], 1e-12)
        self.assertLess(b_cond["zero_sheet_surrounding_box_rel_err"], 1e-12)

        # Verify FIG. 21 k=1 electrode X contours sit strictly inside homogeneous dielectric (no conductor-adjacent X faces)
        res1 = solve_conforming_fig21_3d(refinement_level=1, compute_dielectric_virtual_work=True)
        self.assertEqual(res1.stress_box_audit["article_vacuum_box"]["medium_side"], "homogeneous_only")
        self.assertEqual(res1.stress_box_audit["article_vacuum_box"]["dielectric_interface_face_cells"], 0)
        self.assertLess(res1.dielectric_three_way_rel_discrepancy, 0.10)  # Improved from 14.95% in R10!
        self.assertIn("23.7 uN", res1.dielectric_closure_note)
        self.assertGreater(abs(res1.blade_direct_surface_force_x_n), 0.0)
        self.assertGreater(abs(res1.ground_direct_surface_force_x_n), 0.0)
        self.assertIn("article_contour_offset_abs_diff_n", res1.contour_offset_sensitivity)

    def test_p2_r11_f3_domain_exact_solve_reference_holdout_and_zero_near_body_drift(self):
        """P2-R10-F3: Exact 1.0x reference, 3.0x holdout, zero near-body drift, asymptotic estimate != validated bound."""
        mults = (1.0, 1.5, 2.0, 3.0)
        # Clean q=2 power-law synthetic series: F(m) = F_inf + C * m^(-2)
        b_q2 = tuple(-1.0 + 0.04 * (m ** -2.0) for m in mults)
        g_q2 = tuple(+1.0 - 0.03 * (m ** -2.0) for m in mults)
        d_q2 = tuple(+0.09 + 0.01 * (m ** -2.0) for m in mults)
        w_q2 = tuple(-0.09 * (m ** -2.0) for m in mults)
        n_q2 = tuple(1e-3 * (m ** -2.0) for m in mults)
        h1_l = tuple(0.40 + 0.02 * (m ** -2.0) for m in mults)
        h1_h = tuple(0.20 + 0.01 * (m ** -2.0) for m in mults)

        q2_res = qualify_domain_clearance_sweep(
            mults, b_q2, g_q2, d_q2, w_q2, n_q2, "syn_q2", 2,
            h1_literal_forces_n=h1_l,
            h1_half_factor_forces_n=h1_h,
            evaluated_clearance_multiplier=1.0,
            near_body_mesh_invariance_verified=True,
            max_near_body_face_drift_m=0.0,
        )
        self.assertTrue(q2_res.asymptotic_estimate_is_available)
        # CRITICAL R10-F3 INVARIANT: asymptotic estimate MUST NOT set domain_truncation_bound_is_qualified=True!
        self.assertFalse(q2_res.domain_truncation_bound_is_qualified)
        self.assertIsNone(q2_res.validated_domain_bound_n)
        self.assertEqual(q2_res.domain_truncation_bound_status, "ASYMPTOTIC_POWER_LAW_ESTIMATE_NOT_VALIDATED_BOUND")
        # Remainder referenced to 1.0x MUST equal 4.0 * remainder at 2.0x for q=2 (NEVER reusing 2.0x remainder on 1.0x!)
        self.assertAlmostEqual(q2_res.asymptotic_remainder_at_evaluated_domain_n, 4.0 * q2_res.asymptotic_remainder_at_fit_largest_domain_n, places=8)
        self.assertAlmostEqual(q2_res.asymptotic_remainder_at_evaluated_domain_n, 1.5 * 0.04, places=8)
        # Independent 3.0x holdout prediction matches exact q=2 curve to machine precision!
        self.assertEqual(q2_res.holdout_clearance_multiplier, 3.0)
        self.assertLess(q2_res.holdout_max_pred_vs_obs_error_n, 1e-12)
        self.assertTrue(q2_res.holdout_within_asymptotic_envelope)
        # Verify 1.0x->1.5x vs 1.5x->2.0x vs 1.0x->3.0x are strictly distinct
        self.assertGreater(q2_res.observed_shift_from_evaluated_to_largest_n, q2_res.first_pair_sensitivity_n)
        self.assertGreater(q2_res.first_pair_sensitivity_n, q2_res.last_pair_sensitivity_n)

        # Verify bit-for-bit near-body mesh invariance in build_conforming_3d_grid across 1.0x vs 3.0x
        p1 = ExodusPatentParameters.fig_21_nine_blade_article(
            blade_length_m=0.1016, enclosure_margin_x_m=0.0127, enclosure_margin_y_m=0.0127, enclosure_margin_z_m=0.0127
        )
        p3 = ExodusPatentParameters.fig_21_nine_blade_article(
            blade_length_m=0.1016, enclosure_margin_x_m=0.0127 * 3.0, enclosure_margin_y_m=0.0127 * 3.0, enclosure_margin_z_m=0.0127 * 3.0
        )
        g1 = build_conforming_3d_grid(p1, refinement_level=1, dielectric_pad_x_m=0.001)
        g3 = build_conforming_3d_grid(
            p3, refinement_level=1, dielectric_pad_x_m=0.001,
            fixed_near_body_margin_x_m=0.0127, fixed_near_body_margin_y_m=0.0127, fixed_near_body_margin_z_m=0.0127,
        )
        for arr1, arr3 in ((g1.x_faces, g3.x_faces), (g1.y_faces, g3.y_faces), (g1.z_faces, g3.z_faces)):
            sub3 = arr3[(arr3 >= arr1[0] - 1e-12) & (arr3 <= arr1[-1] + 1e-12)]
            self.assertEqual(len(sub3), len(arr1))
            self.assertLess(float(max(abs(sub3 - arr1))), 1e-14)

    def test_p2_r11_f4_convergence_biased_constant_missing_residuals_and_directional_cross_terms(self):
        """P2-R10-F4: Constant biased sequence rejected, missing/invalid residuals rejected, H1 & cross-terms tracked."""
        hs = (0.004, 0.002, 0.001)
        clean_res = (1e-12, 1e-12, 1e-12)

        # 1. Constant systematically biased nonzero values WITHOUT independent reference -> MUST FAIL CLOSED!
        rec_const = compute_multilevel_convergence_metrics(hs, (1.234, 1.234, 1.234), solver_residual_forces_n=clean_res, quantity_name="biased_const")
        self.assertFalse(rec_const.is_asymptotic_qualified)
        self.assertFalse(rec_const.is_validated_bound)
        self.assertIsNone(rec_const.gci_error_estimate_n)
        self.assertEqual(rec_const.qualification_status, "UNQUALIFIED_OBSERVED_ZERO_VARIATION_UNVERIFIED_BIAS")

        # 2. Constant biased values WITH disagreeing independent exact reference -> MUST FAIL CLOSED with bias envelope!
        rec_bias = compute_multilevel_convergence_metrics(
            hs, (1.234, 1.234, 1.234), solver_residual_forces_n=clean_res, quantity_name="biased_ref",
            independent_exact_reference_n=1.0,
        )
        self.assertFalse(rec_bias.is_asymptotic_qualified)
        self.assertIsNone(rec_bias.gci_error_estimate_n)
        self.assertEqual(rec_bias.qualification_status, "UNQUALIFIED_CONSTANT_BIASED_DISAGREES_WITH_REFERENCE")
        self.assertAlmostEqual(rec_bias.diagnostic_finest_envelope_n, 0.234, places=9)

        # 3. Exact zero error verified AGAINST independent reference -> qualified exact zero!
        rec_exact = compute_multilevel_convergence_metrics(
            hs, (0.0, 0.0, 0.0), solver_residual_forces_n=clean_res, quantity_name="exact_sym",
            independent_exact_reference_n=0.0,
        )
        self.assertTrue(rec_exact.is_asymptotic_qualified)
        self.assertTrue(rec_exact.is_validated_bound)
        self.assertEqual(rec_exact.gci_error_estimate_n, 0.0)
        self.assertEqual(rec_exact.qualification_status, "EXACT_ZERO_ERROR_INDEPENDENTLY_VERIFIED")

        # 4. Missing or invalid solver residual evidence MUST FAIL CLOSED (never default None -> 0.0!)
        vals_p2 = tuple(1.0 + 10.0 * (h ** 2) for h in hs)
        rec_miss = compute_multilevel_convergence_metrics(hs, vals_p2, solver_residual_forces_n=None, quantity_name="no_res")
        self.assertFalse(rec_miss.is_asymptotic_qualified)
        self.assertFalse(rec_miss.solver_residual_evidence_valid)
        self.assertEqual(rec_miss.qualification_status, "UNQUALIFIED_MISSING_SOLVER_RESIDUAL_EVIDENCE")

        for bad_res in ((float("nan"), 1e-12, 1e-12), (-1e-12, 1e-12, 1e-12), (True, 1e-12, 1e-12), (float("inf"), 0.0, 0.0)):
            with self.subTest(bad_res=bad_res):
                rec_bad = compute_multilevel_convergence_metrics(hs, vals_p2, solver_residual_forces_n=bad_res, quantity_name="bad_res")
                self.assertFalse(rec_bad.is_asymptotic_qualified)
                self.assertFalse(rec_bad.solver_residual_evidence_valid)
                self.assertEqual(rec_bad.qualification_status, "UNQUALIFIED_INVALID_SOLVER_RESIDUAL_EVIDENCE")

        # 5. Qualified GCI keeps is_validated_bound=False and evaluates abs & rel criteria separately
        #    Here GCI = 1.25 * 3e-5 / 3 = 1.25e-5 < 23.7e-6 (abs pass) and rel ~ 1.25e-5 < 0.005 (rel pass)
        vals_tight = tuple(1.0 + 10.0 * (h ** 2) for h in (0.004, 0.002, 0.001))
        rec_q = compute_multilevel_convergence_metrics(hs, vals_tight, solver_residual_forces_n=clean_res, quantity_name="gci_sep")
        self.assertTrue(rec_q.is_asymptotic_qualified)
        self.assertFalse(rec_q.is_validated_bound)
        self.assertTrue(rec_q.passes_predeclared_abs_criterion)
        self.assertTrue(rec_q.passes_predeclared_rel_criterion)
        # Large scale where rel passes (<0.5%) but abs fails (>23.7 uN):
        vals_rel_only = tuple(100.0 + 100.0 * (h ** 2) for h in hs)
        rec_rel_only = compute_multilevel_convergence_metrics(hs, vals_rel_only, solver_residual_forces_n=clean_res, quantity_name="rel_only")
        self.assertTrue(rec_rel_only.is_asymptotic_qualified)
        self.assertFalse(rec_rel_only.passes_predeclared_abs_criterion)
        self.assertTrue(rec_rel_only.passes_predeclared_rel_criterion)

        # 6. Directional lateral-axial interaction study includes matched levels, cross terms, and H1 literal/half-factor
        dir_fast = run_conforming_fig21_directional_interaction_study(
            lateral_levels=(1, 2), z_levels_by_lateral={1: (1, 2, 4), 2: (1, 2, 3)}
        )
        self.assertIn("k_lat_1", dir_fast["axial_studies_by_lateral_level"])
        self.assertIn("k_lat_2", dir_fast["axial_studies_by_lateral_level"])
        self.assertIn("h1_literal", dir_fast["matched_finest_lateral_axial_provenance"]["per_body_records"])
        self.assertIn("h1_half_factor", dir_fast["matched_finest_lateral_axial_provenance"]["per_body_records"])
        self.assertIn("klat_1_to_2_kz_1_to_2", dir_fast["directional_cross_term_interactions"])

    def test_p2_r11_f5_semantic_evidence_verification_and_tamper_resistance(self):
        """P2-R10-F5: Committed R11 evidence passes full semantic+regen verification; tampered+rehashed artifacts FAIL."""
        # Historical R10 artifact must remain preserved untouched!
        self.assertTrue(R10_HISTORICAL_EVIDENCE_PATH.exists())
        r10_raw = json.loads(R10_HISTORICAL_EVIDENCE_PATH.read_text(encoding="utf-8"))
        self.assertEqual(r10_raw["artifact_sha256"], "62c31ffcb12fb4e7b1dac70dd4cf3cd930cf982c130a0e53073848af791ac23b")

        # Committed R11 artifact must exist and pass full verification (including fast deterministic regen!)
        self.assertTrue(R11_EVIDENCE_PATH.exists(), f"Missing committed R11 evidence artifact: {R11_EVIDENCE_PATH}")
        ver = verify_r11_evidence_artifact(R11_EVIDENCE_PATH, check_git_provenance=True, verify_fast_regeneration=True)
        self.assertTrue(ver["verified"])

        base_art = json.loads(R11_EVIDENCE_PATH.read_text(encoding="utf-8"))

        def _write_rehashed(tmp_path: Path, mutated_payload: dict) -> Path:
            art = {"artifact_sha256": _canonical_sha256(mutated_payload), "payload": mutated_payload}
            tmp_path.write_text(json.dumps(art, indent=2, allow_nan=False) + "\n", encoding="utf-8")
            return tmp_path

        with tempfile.TemporaryDirectory() as tmpd:
            td = Path(tmpd)

            # Tamper 1: Alter a force value AND rehash artifact_sha256 -> MUST FAIL semantic recalculation!
            p1 = copy.deepcopy(base_art["payload"])
            p1["fig21_101p6mm_full_article_convergence"]["solves"][-1]["blade_force_x_n"] += 0.05
            with self.assertRaises(AssertionError):
                verify_r11_evidence_artifact(_write_rehashed(td / "t1.json", p1), check_git_provenance=True, verify_fast_regeneration=False)

            # Tamper 2: Fake observed_order_p / GCI AND rehash -> MUST FAIL convergence recalculation!
            p2 = copy.deepcopy(base_art["payload"])
            p2["fig21_101p6mm_full_article_convergence"]["per_body_convergence"]["blade"]["is_asymptotic_qualified"] = True
            p2["fig21_101p6mm_full_article_convergence"]["per_body_convergence"]["blade"]["observed_order_p"] = 2.0
            with self.assertRaises(AssertionError):
                verify_r11_evidence_artifact(_write_rehashed(td / "t2.json", p2), check_git_provenance=True, verify_fast_regeneration=False)

            # Tamper 3: Flip gate is_resolved=True AND rehash -> MUST FAIL gate recalculation!
            p3 = copy.deepcopy(base_art["payload"])
            p3["central_discrimination_gate_evaluation"]["is_resolved"] = True
            with self.assertRaises(AssertionError):
                verify_r11_evidence_artifact(_write_rehashed(td / "t3.json", p3), check_git_provenance=True, verify_fast_regeneration=False)

            # Tamper 4: Stale/non-ancestor scientific_code_sha AND rehash -> MUST FAIL git ancestry check!
            p4 = copy.deepcopy(base_art["payload"])
            p4["provenance"]["scientific_code_sha"] = "0" * 40
            with self.assertRaises(AssertionError):
                verify_r11_evidence_artifact(_write_rehashed(td / "t4.json", p4), check_git_provenance=True, verify_fast_regeneration=False)

            # Tamper 5: Stale scientific code file hash AND rehash -> MUST FAIL code hash binding!
            p5 = copy.deepcopy(base_art["payload"])
            p5["provenance"]["scientific_code_files"]["exodus_conforming_3d.py"]["content_sha256"] = "f" * 64
            with self.assertRaises(AssertionError):
                verify_r11_evidence_artifact(_write_rehashed(td / "t5.json", p5), check_git_provenance=True, verify_fast_regeneration=False)

            # Tamper 6: Altered frozen blob hash AND rehash -> MUST FAIL frozen blob verification!
            p6 = copy.deepcopy(base_art["payload"])
            p6["provenance"]["protected_frozen_blobs"]["electrostatics_baseline.py"] = "1" * 40
            with self.assertRaises(AssertionError):
                verify_r11_evidence_artifact(_write_rehashed(td / "t6.json", p6), check_git_provenance=True, verify_fast_regeneration=False)

            # Tamper 7: Inconsistent domain qualification flag AND rehash -> MUST FAIL domain recalculation!
            p7 = copy.deepcopy(base_art["payload"])
            p7["fig21_101p6mm_full_article_convergence"]["per_grid_domain_studies"][-1]["domain_truncation_bound_is_qualified"] = True
            with self.assertRaises(AssertionError):
                verify_r11_evidence_artifact(_write_rehashed(td / "t7.json", p7), check_git_provenance=True, verify_fast_regeneration=False)

            # Nondeterministic metadata stripping test: altering runtime/timestamp leaves stripped numerical payload identical!
            p8 = copy.deepcopy(base_art["payload"])
            p8["generated_at_utc"] = "2099-01-01T00:00:00Z"
            p8["computational_resources"]["total_runtime_s"] = 9999.0
            diffs = compare_stripped_payloads(
                strip_nondeterministic_metadata(base_art["payload"]),
                strip_nondeterministic_metadata(p8),
            )
            self.assertEqual(diffs, [])


if __name__ == "__main__":
    unittest.main()
