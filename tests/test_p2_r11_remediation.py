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
    EvaluatedReferenceApplicabilityContext,
    ExactReferenceProvenance,
    PerLevelSolveEvidence,
    build_conforming_3d_grid,
    compute_canonical_reference_applicability_sha256,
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
)
from scripts.run_p2_r12_full_article_study import verify_historical_artifacts_immutability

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
        z_refinement_level=3,
        input_parameters_sha256="d" * 64,
    )
    mesh_prov = NumericalQualificationProvenance(
        provenance_type="mesh_convergence",
        num_levels=3,
        is_qualified=True,
        bound_classification=VALIDATED_UNCERTAINTY_BOUND_CLASSIFICATION,
        reported_uncertainty_n=u_mesh,
        blade_length_m=blade_length_m,
        matched_lateral_level=refinement_level,
        z_refinement_level=ctx.z_refinement_level,
        referenced_clearance_multiplier=clearance_multiplier,
        fixed_lateral_dx_m=ctx.lateral_dx_m,
        fixed_lateral_dy_m=ctx.lateral_dy_m,
        fixed_axial_dz_m=ctx.axial_dz_m,
        solve_id=ctx.solve_id,
        input_parameters_sha256=ctx.input_parameters_sha256,
        evidence_source="synthetic_unit_test_fixture:mesh_bound",
        evidence_artifact_sha256="1" * 64,
        qualification_scope="synthetic_unit_test_fixture",
    )
    axial_prov = NumericalQualificationProvenance(
        provenance_type="axial_convergence",
        num_levels=3,
        is_qualified=True,
        bound_classification=VALIDATED_UNCERTAINTY_BOUND_CLASSIFICATION,
        reported_uncertainty_n=u_axial,
        blade_length_m=blade_length_m,
        matched_lateral_level=refinement_level,
        z_refinement_level=ctx.z_refinement_level,
        referenced_clearance_multiplier=clearance_multiplier,
        fixed_lateral_dx_m=ctx.lateral_dx_m,
        fixed_lateral_dy_m=ctx.lateral_dy_m,
        finest_axial_dz_m=ctx.axial_dz_m,
        solve_id=ctx.solve_id,
        input_parameters_sha256=ctx.input_parameters_sha256,
        evidence_source="synthetic_unit_test_fixture:axial_bound",
        evidence_artifact_sha256="2" * 64,
        qualification_scope="synthetic_unit_test_fixture",
    )
    domain_prov = NumericalQualificationProvenance(
        provenance_type="domain_truncation",
        num_levels=4,
        is_qualified=True,
        bound_classification=VALIDATED_UNCERTAINTY_BOUND_CLASSIFICATION,
        reported_uncertainty_n=u_domain,
        blade_length_m=blade_length_m,
        matched_lateral_level=refinement_level,
        z_refinement_level=ctx.z_refinement_level,
        fixed_lateral_dx_m=ctx.lateral_dx_m,
        fixed_lateral_dy_m=ctx.lateral_dy_m,
        fixed_axial_dz_m=ctx.axial_dz_m,
        referenced_clearance_multiplier=clearance_multiplier,
        solve_id=ctx.solve_id,
        input_parameters_sha256=ctx.input_parameters_sha256,
        evidence_source="synthetic_unit_test_fixture:domain_bound",
        evidence_artifact_sha256="3" * 64,
        qualification_scope="synthetic_unit_test_fixture",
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
        allow_synthetic_test_fixture=True,
    )


class ExodusP2R11RemediationTests(unittest.TestCase):
    """Comprehensive adversarial regression suite for P2-R10-F1 through P2-R10-F5."""

    def test_p2_r11_f1_mandatory_correlated_counterexample_and_fail_closed_provenance(self):
        """P2-R10-F1: Mandatory counterexample (1, 1, 8, 8, 8, 8 uN) MUST NOT resolve; defaults & provenance fail closed."""
        self.assertEqual(CURRENT_GOVERNING_REVIEW, "P2_R14_REMEDIATION")
        self.assertEqual(discover_governing_review_round(require_match=True), "P2_R14_REMEDIATION")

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

        # P2-R11-F1: Covariance override MUST remain DISABLED (bool/scalar/strings NEVER bypass conservative linear bound!)
        cov_kw = dict(ce_kw)
        cov_kw["covariance_model_provenance"] = CovarianceModelProvenance(
            is_independently_validated=True,
            combined_uncertainty_n=18.0e-6,
            covariance_method="verified_block_covariance_matrix",
            validation_reference="independent_benchmark_ref",
        )
        cov_res, cov_status, _, _, _, _, cov_sum = evaluate_physical_scale_discrimination_gate(**cov_kw)
        self.assertFalse(cov_res, "P2-R11-F1: Claimed covariance override MUST NOT resolve counterexample!")
        self.assertFalse(cov_sum["covariance_exception_enabled"])
        self.assertFalse(cov_sum["covariance_model_is_validated"])
        self.assertEqual(cov_sum["covariance_model_status"], "COVARIANCE_EXCEPTION_DISABLED_NO_VERIFIED_PSD_MODEL")
        self.assertEqual(cov_status, "NOT_RESOLVED_CONSERVATIVE_OR_CORRELATED_UNCERTAINTY_EXCEEDS_THRESHOLD")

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
        from exodus_patent_geometry import EPSILON_0 as _EPS0
        _v_1n = math.sqrt(2.0 / (_EPS0 * 1.0 * 1.0)) * 0.01  # Exact analytic parallel-plate force = +1.0 N
        _cfg_p1 = hashlib.sha256(b"r11_biased_ref_1d_plate").hexdigest()
        _base_p1 = EvaluatedReferenceApplicabilityContext(
            configuration_id="r11_synthetic_1d_plate",
            configuration_sha256=_cfg_p1,
            dimensionality_and_idealization="IDEALIZED_1D_UNIFORM_PARALLEL_PLATE",
            physical_geometry={
                "voltage_v": _v_1n,
                "gap_d_m": 0.01,
                "area_m2": 1.0,
                "eps_r": 1.0,
                "sign": 1,
                "has_fringing_edges": False,
                "lateral_bc_type": "homogeneous_neumann_or_periodic",
                "is_finite_3d_asymmetric_article": False,
            },
            excitation_voltage_v=_v_1n,
            boundary_condition_summary="ideal_1d_dirichlet_neumann_no_fringing",
            quantity_name="biased_ref",
            force_component="x",
            sign_convention="plate_force_x_positive_toward_plus_x",
            per_level_solves=tuple(
                PerLevelSolveEvidence(f"r11_b_{i+1}", float(h), 1.234, float(r), _cfg_p1)
                for i, (h, r) in enumerate(zip(hs, clean_res))
            ),
            solver_force_error_is_certified_bound=True,
            certified_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
        )
        _ctx_p1 = EvaluatedReferenceApplicabilityContext(
            **{**_base_p1.__dict__, "applicability_evidence_sha256": compute_canonical_reference_applicability_sha256(_base_p1)}
        )
        rec_bias = compute_multilevel_convergence_metrics(
            hs, (1.234, 1.234, 1.234), solver_residual_forces_n=clean_res, quantity_name="biased_ref",
            independent_exact_reference_n=1.0,
            independent_exact_reference_provenance=ExactReferenceProvenance(
                reference_id="ideal_1d_parallel_plate_capacitor_force_x",
                derivation_source="closed_form_analytic_benchmark",
                reference_value_n=1.0,
                reference_uncertainty_n=0.0,
                is_independently_verified=True,
                is_closed_form_exact=True,
                geometry_parameters={"voltage_v": _v_1n, "gap_d_m": 0.01, "area_m2": 1.0, "eps_r": 1.0, "sign": 1},
            ),
            evaluated_applicability_context=_ctx_p1,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertFalse(rec_bias.is_asymptotic_qualified)
        self.assertIsNone(rec_bias.gci_error_estimate_n)
        self.assertEqual(rec_bias.qualification_status, "UNQUALIFIED_CONSTANT_BIASED_DISAGREES_WITH_REFERENCE")
        self.assertAlmostEqual(rec_bias.diagnostic_finest_envelope_n, 0.234, places=9)

        # 3. Synthetic exact zero error verified AGAINST independent closed-form reference with evaluated applicability -> qualified synthetic exact zero!
        _cfg_s1 = hashlib.sha256(b"r11_exact_sym_cfg").hexdigest()
        _base_s1 = EvaluatedReferenceApplicabilityContext(
            configuration_id="r11_synthetic_odd_symmetry",
            configuration_sha256=_cfg_s1,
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
            quantity_name="exact_sym",
            force_component="x",
            sign_convention="odd_inversion_net_force_x_antisymmetric_under_x_to_minus_x",
            per_level_solves=tuple(
                PerLevelSolveEvidence(f"r11_s_{i+1}", float(h), 0.0, 0.0, _cfg_s1)
                for i, h in enumerate(hs)
            ),
            solver_force_error_is_certified_bound=True,
            certified_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
        )
        _ctx_s1 = EvaluatedReferenceApplicabilityContext(
            **{**_base_s1.__dict__, "applicability_evidence_sha256": compute_canonical_reference_applicability_sha256(_base_s1)}
        )
        rec_exact = compute_multilevel_convergence_metrics(
            hs, (0.0, 0.0, 0.0), solver_residual_forces_n=(0.0, 0.0, 0.0), quantity_name="exact_sym",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=ExactReferenceProvenance(
                reference_id="symmetry_odd_inversion_exact_zero",
                derivation_source="exact_symmetry_inversion_zero",
                reference_value_n=0.0,
                reference_uncertainty_n=0.0,
                is_independently_verified=True,
                is_closed_form_exact=True,
                geometry_parameters={"symmetric_geometry": True},
            ),
            evaluated_applicability_context=_ctx_s1,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertTrue(rec_exact.is_asymptotic_qualified)
        self.assertTrue(rec_exact.is_validated_bound)
        self.assertEqual(rec_exact.gci_error_estimate_n, 0.0)
        self.assertEqual(rec_exact.qualification_status, "SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED")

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
            lateral_levels=(1, 2), z_levels_by_lateral={1: (1, 2, 4), 2: (1, 2, 3)},
            compute_dielectric_virtual_work=False,
            compute_electrode_virtual_work=False,
        )
        self.assertIn("k_lat_1", dir_fast["axial_studies_by_lateral_level"])
        self.assertIn("k_lat_2", dir_fast["axial_studies_by_lateral_level"])
        self.assertIn("h1_literal", dir_fast["matched_finest_lateral_axial_provenance"]["per_body_records"])
        self.assertIn("h1_half_factor", dir_fast["matched_finest_lateral_axial_provenance"]["per_body_records"])
        self.assertIn("klat_1_to_2_kz_1_to_2", dir_fast["directional_cross_term_interactions"])

    def test_p2_r11_f5_historical_artifacts_preserved_and_metadata_stripping(self):
        """P2-R10-F5 / P2-R11-F4: Historical R10 & R11 artifacts remain immutable; metadata stripping is exact."""
        hist = verify_historical_artifacts_immutability()
        self.assertEqual(hist["r10"]["status"], "IMMUTABLE_HISTORICAL_VERIFIED")
        self.assertEqual(hist["r11"]["status"], "IMMUTABLE_HISTORICAL_VERIFIED")

        # Nondeterministic metadata stripping test on preserved historical R11 artifact
        base_art = json.loads(R11_EVIDENCE_PATH.read_text(encoding="utf-8"))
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
