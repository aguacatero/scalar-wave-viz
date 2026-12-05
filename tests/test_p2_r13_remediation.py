"""Dedicated R13 adversarial TDD regression suite for ChatGPT Independent P2 R12 Findings (F1–F4).

Covers:
    - P2-R12-F1: Complete exact-solve provenance binding (z_refinement_level + referenced_clearance_multiplier
                 on ALL three provenance types, strict 64-char hex SHA-256 digests, canonical solve identity,
                 verified production evidence registry vs explicit synthetic test fixture separation,
                 disabled covariance override, preserved 34 uN counterexample, null totals on failure).
    - P2-R12-F2: Single explicit coordinate/sign convention for H1 Patent Eq. 11 shared across
                 exodus_patent_geometry, exodus_hypothesis_evaluator, and exodus_conforming_3d;
                 manufactured proximal-dominant & distal-dominant fields; half-factor & parity checks;
                 preserved face integrals/areas and explicit non-thrust disclaimer.
    - P2-R12-F3: Trusted independently verifiable analytical-reference registry (rejecting forged
                 reference_id='fake' and self-attested is_independently_verified=True), wrong quantity
                 and wrong geometry/parameters rejection, strict separation of exact zero vs machine-scale
                 nonzero bias/residual vs nonzero tolerance agreement, safe rejection of malformed
                 non-numeric metadata strings, and preserved [1,1,1] ref=2 tol=1 counterexample.
    - P2-R12-F4: Full VW coverage in domain/axial/cross-term studies (or explicit uncomputed/unqualified
                 semantics without silent zero-synthesis or partial-coverage qualification), electrode VW
                 perturbation-step sensitivity diagnostic, explicit distinction of shared wall traction
                 vs separate VW wall derivative, R10/R11/R12 historical immutability, and R13 artifact
                 verification binding tracked hashes at BOTH scientific_code_sha and tested_checkout_sha.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math
import tempfile
import unittest
from dataclasses import asdict
from pathlib import Path

import numpy as np

from exodus_conforming_3d import (
    DISCRIMINATING_THRESHOLD_N,
    ExactReferenceProvenance,
    compute_multilevel_convergence_metrics,
    qualify_domain_clearance_sweep,
    run_conforming_fig21_directional_interaction_study,
    run_conforming_fig21_electrode_vw_step_sensitivity,
    solve_conforming_fig21_3d,
)
from exodus_hypothesis_evaluator import (
    COVARIANCE_EXCEPTION_ENABLED,
    CURRENT_GOVERNING_REVIEW,
    VALIDATED_UNCERTAINTY_BOUND_CLASSIFICATION,
    CovarianceModelProvenance,
    EvaluatedSolveContext,
    NumericalQualificationProvenance,
    compute_3d_patent_face_h1_quadrature,
    discover_governing_review_round,
    evaluate_physical_scale_discrimination_gate,
)
from exodus_patent_geometry import (
    EPSILON_0,
    H1_COORDINATE_CONVENTION,
    compute_h1_patent_eq11_quadrature,
)
from scripts.run_p2_r13_full_article_study import (
    R13_EVIDENCE_PATH,
    _canonical_sha256,
    compare_stripped_payloads,
    verify_historical_artifacts_immutability,
    verify_r13_evidence_artifact,
)


def _sha256_hex(tag: str) -> str:
    return hashlib.sha256(tag.encode("utf-8")).hexdigest()


def _make_r13_synthetic_fixture_gate_kwargs(
    u_solver: float = 1.0e-6,
    u_closure: float = 2.0e-6,
    u_mesh: float = 2.0e-6,
    u_axial: float = 2.0e-6,
    u_domain: float = 2.0e-6,
    u_model: float = 1.0e-6,
) -> dict:
    solve_id = "fig21_101p6mm_k3_kz3_1p0x"
    param_sha = _sha256_hex("r13_unit_test_params_v1")
    ctx = EvaluatedSolveContext(
        blade_length_m=0.1016,
        refinement_level=3,
        clearance_multiplier=1.0,
        lateral_dx_m=0.0005291667,
        lateral_dy_m=0.0005291667,
        axial_dz_m=0.0042333333,
        solve_id=solve_id,
        z_refinement_level=3,
        input_parameters_sha256=param_sha,
    )
    mesh_prov = NumericalQualificationProvenance(
        provenance_type="mesh_convergence",
        num_levels=3,
        is_qualified=True,
        bound_classification=VALIDATED_UNCERTAINTY_BOUND_CLASSIFICATION,
        reported_uncertainty_n=u_mesh,
        blade_length_m=ctx.blade_length_m,
        matched_lateral_level=ctx.refinement_level,
        z_refinement_level=ctx.z_refinement_level,
        referenced_clearance_multiplier=ctx.clearance_multiplier,
        fixed_lateral_dx_m=ctx.lateral_dx_m,
        fixed_lateral_dy_m=ctx.lateral_dy_m,
        fixed_axial_dz_m=ctx.axial_dz_m,
        solve_id=solve_id,
        input_parameters_sha256=param_sha,
        evidence_source="synthetic_unit_test_fixture:mesh_bound",
        evidence_artifact_sha256=_sha256_hex("r13_unit_mesh_artifact"),
        qualification_scope="synthetic_unit_test_fixture",
        is_stale=False,
    )
    axial_prov = NumericalQualificationProvenance(
        provenance_type="axial_convergence",
        num_levels=3,
        is_qualified=True,
        bound_classification=VALIDATED_UNCERTAINTY_BOUND_CLASSIFICATION,
        reported_uncertainty_n=u_axial,
        blade_length_m=ctx.blade_length_m,
        matched_lateral_level=ctx.refinement_level,
        z_refinement_level=ctx.z_refinement_level,
        referenced_clearance_multiplier=ctx.clearance_multiplier,
        fixed_lateral_dx_m=ctx.lateral_dx_m,
        fixed_lateral_dy_m=ctx.lateral_dy_m,
        finest_axial_dz_m=ctx.axial_dz_m,
        solve_id=solve_id,
        input_parameters_sha256=param_sha,
        evidence_source="synthetic_unit_test_fixture:axial_bound",
        evidence_artifact_sha256=_sha256_hex("r13_unit_axial_artifact"),
        qualification_scope="synthetic_unit_test_fixture",
        is_stale=False,
    )
    domain_prov = NumericalQualificationProvenance(
        provenance_type="domain_truncation",
        num_levels=4,
        is_qualified=True,
        bound_classification=VALIDATED_UNCERTAINTY_BOUND_CLASSIFICATION,
        reported_uncertainty_n=u_domain,
        blade_length_m=ctx.blade_length_m,
        matched_lateral_level=ctx.refinement_level,
        z_refinement_level=ctx.z_refinement_level,
        referenced_clearance_multiplier=ctx.clearance_multiplier,
        fixed_lateral_dx_m=ctx.lateral_dx_m,
        fixed_lateral_dy_m=ctx.lateral_dy_m,
        fixed_axial_dz_m=ctx.axial_dz_m,
        solve_id=solve_id,
        input_parameters_sha256=param_sha,
        evidence_source="synthetic_unit_test_fixture:domain_bound",
        evidence_artifact_sha256=_sha256_hex("r13_unit_domain_artifact"),
        qualification_scope="synthetic_unit_test_fixture",
        is_stale=False,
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


class ExodusP2R13RemediationTests(unittest.TestCase):
    """Adversarial TDD regression suite for ChatGPT Independent P2 R12 Findings P2-R12-F1..F4."""

    def test_p2_r13_f1_complete_provenance_binding_and_production_separation(self):
        """P2-R12-F1: z_level & clearance on all 3 types, 64-hex SHA-256, production registry fail-closed."""
        self.assertEqual(CURRENT_GOVERNING_REVIEW, "P2_R12_REMEDIATION")
        self.assertEqual(discover_governing_review_round(require_match=True), "P2_R12_REMEDIATION")
        self.assertFalse(COVARIANCE_EXCEPTION_ENABLED)

        # 1. Explicit synthetic fixture mode resolves ONLY when ALL fields match, and tags mode explicitly
        pos_kw = _make_r13_synthetic_fixture_gate_kwargs()
        is_res, status, is_cons, _, rss, lin, summary = evaluate_physical_scale_discrimination_gate(**pos_kw)
        self.assertTrue(is_res)
        self.assertTrue(is_cons)
        self.assertEqual(status, "RESOLVED_CONSERVED_WITHIN_DISCRIMINATING_THRESHOLD")
        self.assertEqual(summary["qualification_mode"], "SYNTHETIC_UNIT_TEST_FIXTURE_NOT_PRODUCTION_CERTIFICATION")
        self.assertAlmostEqual(lin, 10.0e-6, places=12)

        # 2. PRODUCTION DEFAULT (allow_synthetic_test_fixture=False) MUST FAIL CLOSED on uncertified strings!
        prod_kw = dict(pos_kw)
        prod_kw["allow_synthetic_test_fixture"] = False
        p_res, _, p_cons, _, p_rss, p_lin, p_sum = evaluate_physical_scale_discrimination_gate(**prod_kw)
        self.assertFalse(p_res, "Production gate MUST fail closed without certified registry evidence!")
        self.assertFalse(p_cons)
        self.assertIsNone(p_rss)
        self.assertIsNone(p_lin)
        self.assertEqual(p_sum["qualification_mode"], "PRODUCTION_STRICT_REGISTRY_CERTIFICATION")

        # 3. Preserved 34 uN conservative counterexample (1,1,8,8,8,8 uN) with covariance override disabled!
        ce_kw = _make_r13_synthetic_fixture_gate_kwargs(
            u_solver=1.0e-6, u_closure=8.0e-6, u_mesh=8.0e-6, u_axial=8.0e-6, u_domain=8.0e-6, u_model=1.0e-6
        )
        ce_kw["covariance_model_provenance"] = CovarianceModelProvenance(
            is_independently_validated=True,
            combined_uncertainty_n=18.0e-6,
            covariance_method="claimed_block_covariance",
            validation_reference="arbitrary_string",
        )
        ce_res, ce_status, _, _, _, ce_lin, ce_sum = evaluate_physical_scale_discrimination_gate(**ce_kw)
        self.assertFalse(ce_res)
        self.assertAlmostEqual(ce_lin, 34.0e-6, places=12)
        self.assertEqual(ce_status, "NOT_RESOLVED_CONSERVATIVE_OR_CORRELATED_UNCERTAINTY_EXCEEDS_THRESHOLD")
        self.assertFalse(ce_sum["covariance_model_is_validated"])

        # 4. Exact ChatGPT P2-R12-F1 adversarial mutation matrix -> EVERY ONE MUST FAIL CLOSED with null totals!
        ctx_d = asdict(pos_kw["evaluated_solve_context"])
        mesh_d = asdict(pos_kw["mesh_qualification_provenance"])
        axial_d = asdict(pos_kw["axial_study_provenance"])
        dom_d = asdict(pos_kw["domain_qualification_provenance"])

        # Coordinated 16-char non-hex bogus hash across ALL 4 objects
        bogus_hash = "not_a_real_hash!"
        coord_bogus = {
            "evaluated_solve_context": {**ctx_d, "input_parameters_sha256": bogus_hash},
            "mesh_qualification_provenance": {**mesh_d, "input_parameters_sha256": bogus_hash},
            "axial_study_provenance": {**axial_d, "input_parameters_sha256": bogus_hash},
            "domain_qualification_provenance": {**dom_d, "input_parameters_sha256": bogus_hash},
        }
        # Coordinated 64-char non-hex bogus hash across ALL 4 objects
        nonhex_64 = "z" * 64
        coord_nonhex64 = {
            "evaluated_solve_context": {**ctx_d, "input_parameters_sha256": nonhex_64},
            "mesh_qualification_provenance": {**mesh_d, "input_parameters_sha256": nonhex_64},
            "axial_study_provenance": {**axial_d, "input_parameters_sha256": nonhex_64},
            "domain_qualification_provenance": {**dom_d, "input_parameters_sha256": nonhex_64},
        }
        mesh_no_clr = dict(mesh_d)
        mesh_no_clr.pop("referenced_clearance_multiplier")
        axial_no_clr = dict(axial_d)
        axial_no_clr.pop("referenced_clearance_multiplier")

        mutations = [
            ("ctx_z_level_99_vs_kz3", {"evaluated_solve_context": {**ctx_d, "z_refinement_level": 99}}),
            ("mesh_z_level_mismatch", {"mesh_qualification_provenance": {**mesh_d, "z_refinement_level": 2}}),
            ("axial_z_level_mismatch", {"axial_study_provenance": {**axial_d, "z_refinement_level": 2}}),
            ("domain_z_level_mismatch", {"domain_qualification_provenance": {**dom_d, "z_refinement_level": 2}}),
            ("mesh_clearance_3p0_on_1p0x", {"mesh_qualification_provenance": {**mesh_d, "referenced_clearance_multiplier": 3.0}}),
            ("axial_clearance_3p0_on_1p0x", {"axial_study_provenance": {**axial_d, "referenced_clearance_multiplier": 3.0}}),
            ("mesh_missing_clearance", {"mesh_qualification_provenance": mesh_no_clr}),
            ("axial_missing_clearance", {"axial_study_provenance": axial_no_clr}),
            ("coordinated_16char_bogus_hash", coord_bogus),
            ("coordinated_64char_nonhex_hash", coord_nonhex64),
            ("bad_artifact_sha256_mesh", {"mesh_qualification_provenance": {**mesh_d, "evidence_artifact_sha256": "short"}}),
            ("fabricated_evidence_source", {"mesh_qualification_provenance": {**mesh_d, "evidence_source": "fabricated_arbitrary_string"}}),
            ("stale_axial_evidence", {"axial_study_provenance": {**axial_d, "is_stale": True}}),
            ("invalid_solve_id_chars", {"evaluated_solve_context": {**ctx_d, "solve_id": "bad id with spaces!"}}),
        ]
        for label, overrides in mutations:
            with self.subTest(case=label):
                kw = dict(pos_kw)
                kw.update(overrides)
                r_ok, _, r_cons, _, r_rss, r_lin, _ = evaluate_physical_scale_discrimination_gate(**kw)
                self.assertFalse(r_ok, f"{label} MUST fail closed")
                self.assertFalse(r_cons)
                self.assertIsNone(r_rss, f"{label} MUST keep combined_rss_n=None")
                self.assertIsNone(r_lin, f"{label} MUST keep conservative_linear_n=None")

    def test_p2_r13_f2_h1_sign_convention_shared_helper_and_cross_parity(self):
        """P2-R12-F2: Single explicit coordinate/sign convention, manufactured proximal/distal fields, exact parity."""
        self.assertIn("-x", H1_COORDINATE_CONVENTION)
        self.assertIn("+x", H1_COORDINATE_CONVENTION)

        # 1. Manufactured proximal-dominant field: E_prox = 1e6 V/m (A=2e-4), E_dist = 1e5 V/m (A=4e-4)
        #    Proximal face outward normal is -x -> net Eq. 11 force MUST be NEGATIVE!
        dx, dy, dz = 1e-3, 1e-3, 1e-3
        e_sq_prox_dom = np.zeros((4, 6, 8), dtype=float)
        # Proximal plane ix=1, distal plane ix=5
        e_sq_prox_dom[1:3, 1:4, 1] = (1.0e6) ** 2  # 2*3 = 6 cells -> A = 6e-6 m^2
        e_sq_prox_dom[1:3, 1:5, 5] = (1.0e5) ** 2  # 2*4 = 8 cells -> A = 8e-6 m^2
        res_prox = compute_3d_patent_face_h1_quadrature(
            e_sq_3d=e_sq_prox_dom,
            dx=dx, dy=dy, dz=dz,
            x_blade_tip=2, x_blade_back=4,
            iz_min=1, iz_max=2,
            blade_tip_spans=[(1, 3)],
            iy_base_min=1, iy_base_max=4,
            sample_offset_cells=1,
        )
        expected_prox_lit = -EPSILON_0 * (6e-6 * 1e12 - 8e-6 * 1e10)
        self.assertLess(res_prox.literal_patent_eq11_force_n, 0.0, "Proximal-dominant H1 force MUST be negative (-x)")
        self.assertAlmostEqual(res_prox.literal_patent_eq11_force_n, expected_prox_lit, places=12)
        self.assertAlmostEqual(res_prox.half_factor_corrected_force_n, 0.5 * expected_prox_lit, places=12)

        # Verify direct shared helper gives exact bit-for-bit parity
        shared_prox = compute_h1_patent_eq11_quadrature(
            proximal_e2_samples=e_sq_prox_dom[1:3, 1:4, 1].ravel(),
            proximal_cell_areas_m2=np.full(6, dy * dz),
            distal_e2_samples=e_sq_prox_dom[1:3, 1:5, 5].ravel(),
            distal_cell_areas_m2=np.full(8, dy * dz),
        )
        self.assertAlmostEqual(shared_prox["literal_patent_eq11_force_n"], res_prox.literal_patent_eq11_force_n, places=14)
        self.assertAlmostEqual(shared_prox["half_factor_corrected_force_n"], res_prox.half_factor_corrected_force_n, places=14)

        # 2. Manufactured distal-dominant field: E_prox = 1e5 V/m, E_dist = 1e6 V/m -> MUST be POSITIVE (+x)!
        e_sq_dist_dom = np.zeros((4, 6, 8), dtype=float)
        e_sq_dist_dom[1:3, 1:4, 1] = (1.0e5) ** 2
        e_sq_dist_dom[1:3, 1:5, 5] = (1.0e6) ** 2
        res_dist = compute_3d_patent_face_h1_quadrature(
            e_sq_3d=e_sq_dist_dom,
            dx=dx, dy=dy, dz=dz,
            x_blade_tip=2, x_blade_back=4,
            iz_min=1, iz_max=2,
            blade_tip_spans=[(1, 3)],
            iy_base_min=1, iy_base_max=4,
            sample_offset_cells=1,
        )
        expected_dist_lit = -EPSILON_0 * (6e-6 * 1e10 - 8e-6 * 1e12)
        self.assertGreater(res_dist.literal_patent_eq11_force_n, 0.0, "Distal-dominant H1 force MUST be positive (+x)")
        self.assertAlmostEqual(res_dist.literal_patent_eq11_force_n, expected_dist_lit, places=12)
        self.assertAlmostEqual(res_dist.half_factor_corrected_force_n, 0.5 * expected_dist_lit, places=12)

        # 3. Conforming FIG. 21 k=1 solve: proximal tips dominate -> H1 MUST be negative (same sign as blade -1.03 N)
        #    and MUST preserve complete face integrals, areas, and non-thrust disclaimer in h1_quadrature_audit!
        s1 = solve_conforming_fig21_3d(refinement_level=1, compute_dielectric_virtual_work=False)
        self.assertLess(s1.h1_3d_literal_eq11_force_n, 0.0, "Conforming FIG. 21 proximal-dominant H1 MUST be negative (-x)!")
        self.assertAlmostEqual(s1.h1_3d_half_factor_force_n, 0.5 * s1.h1_3d_literal_eq11_force_n, places=14)
        audit = s1.h1_quadrature_audit
        self.assertGreater(audit["proximal_face_area_m2"], 0.0)
        self.assertGreater(audit["distal_face_area_m2"], 0.0)
        self.assertGreater(audit["proximal_e2_integral_v2_m"], audit["distal_e2_integral_v2_m"])
        self.assertAlmostEqual(
            audit["literal_patent_eq11_force_n"],
            -EPSILON_0 * (audit["proximal_e2_integral_v2_m"] - audit["distal_e2_integral_v2_m"]),
            places=12,
        )
        self.assertEqual(audit["coordinate_convention"], H1_COORDINATE_CONVENTION)
        self.assertIn("NOT", audit["non_thrust_disclaimer"].upper())

    def test_p2_r13_f3_trusted_reference_registry_and_exact_zero_hardening(self):
        """P2-R12-F3: Reject forged reference metadata, separate machine-scale nonzero error, catch bad strings."""
        hs = (0.004, 0.002, 0.001)

        # 1. Exact ChatGPT P2-R12-F3 forged-metadata counterexample -> MUST FAIL CLOSED!
        forged_prov = {
            "reference_id": "fake",
            "derivation_source": "fake",
            "is_independently_verified": True,
            "reference_value_n": 1.0,
            "reference_uncertainty_n": 0.0,
            "is_closed_form_exact": True,
        }
        rec_forged = compute_multilevel_convergence_metrics(
            hs, (1.0, 1.0, 1.0), solver_residual_forces_n=(0.0, 0.0, 0.0),
            quantity_name="blade",
            independent_exact_reference_n=1.0,
            independent_exact_reference_provenance=forged_prov,
        )
        self.assertFalse(rec_forged.is_validated_bound)
        self.assertFalse(rec_forged.is_asymptotic_qualified)
        self.assertIsNone(rec_forged.gci_error_estimate_n)
        self.assertEqual(rec_forged.qualification_status, "UNQUALIFIED_UNTRUSTED_OR_INVALID_REFERENCE_PROVENANCE")

        # 2. Genuine registry ID with WRONG quantity_name or WRONG geometry_parameters -> MUST FAIL CLOSED!
        wrong_qty_prov = ExactReferenceProvenance(
            reference_id="symmetry_odd_inversion_exact_zero",
            derivation_source="odd_symmetry_inversion",
            reference_value_n=0.0,
            reference_uncertainty_n=0.0,
            is_independently_verified=True,
            is_closed_form_exact=True,
            geometry_parameters={"symmetric_geometry": True},
        )
        rec_wrong_qty = compute_multilevel_convergence_metrics(
            hs, (0.0, 0.0, 0.0), solver_residual_forces_n=(0.0, 0.0, 0.0),
            quantity_name="asymmetric_fig21_blade",  # Not allowed for odd-symmetry zero!
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=wrong_qty_prov,
        )
        self.assertFalse(rec_wrong_qty.is_validated_bound)
        self.assertIsNone(rec_wrong_qty.gci_error_estimate_n)

        wrong_geom_prov = ExactReferenceProvenance(
            reference_id="ideal_1d_parallel_plate_capacitor_force_x",
            derivation_source="analytic_parallel_plate",
            reference_value_n=-1.0,  # Wrong value for V=1000, d=0.01, A=0.01, eps_r=1.0!
            reference_uncertainty_n=0.0,
            is_independently_verified=True,
            is_closed_form_exact=True,
            geometry_parameters={"voltage_v": 1000.0, "gap_d_m": 0.01, "area_m2": 0.01, "eps_r": 1.0},
        )
        rec_wrong_geom = compute_multilevel_convergence_metrics(
            hs, (-1.0, -1.0, -1.0), solver_residual_forces_n=(0.0, 0.0, 0.0),
            quantity_name="blade",
            independent_exact_reference_n=-1.0,
            independent_exact_reference_provenance=wrong_geom_prov,
        )
        self.assertFalse(rec_wrong_geom.is_validated_bound)
        self.assertIsNone(rec_wrong_geom.gci_error_estimate_n)

        # 3. Malformed non-numeric strings in reference metadata -> safely fail closed (NO unhandled exception!)
        for bad_meta in (
            {"reference_id": "symmetry_odd_inversion_exact_zero", "reference_value_n": "not_a_float", "reference_uncertainty_n": 0.0},
            {"reference_id": "symmetry_odd_inversion_exact_zero", "reference_value_n": 0.0, "reference_uncertainty_n": "NaN"},
            {"reference_id": "symmetry_odd_inversion_exact_zero", "reference_value_n": None, "reference_uncertainty_n": "bad"},
        ):
            with self.subTest(bad_meta=bad_meta):
                rec_bad = compute_multilevel_convergence_metrics(
                    hs, (0.0, 0.0, 0.0), solver_residual_forces_n=(0.0, 0.0, 0.0),
                    quantity_name="sym_null",
                    independent_exact_reference_n=0.0,
                    independent_exact_reference_provenance=bad_meta,
                )
                self.assertFalse(rec_bad.is_validated_bound)
                self.assertIsNone(rec_bad.gci_error_estimate_n)

        # 4. Machine-scale NONZERO bias (1e-15 N) or NONZERO algebraic residual proxy (1e-15 N)
        #    MUST NOT return EXACT_ZERO_ERROR_INDEPENDENTLY_VERIFIED or is_validated_bound=True!
        good_sym_prov = ExactReferenceProvenance(
            reference_id="symmetry_odd_inversion_exact_zero",
            derivation_source="odd_symmetry_inversion",
            reference_value_n=0.0,
            reference_uncertainty_n=0.0,
            is_independently_verified=True,
            is_closed_form_exact=True,
            geometry_parameters={"symmetric_geometry": True},
        )
        rec_nonzero_bias = compute_multilevel_convergence_metrics(
            hs, (1e-15, 1e-15, 1e-15), solver_residual_forces_n=(0.0, 0.0, 0.0),
            quantity_name="sym_null",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=good_sym_prov,
        )
        self.assertFalse(rec_nonzero_bias.is_validated_bound)
        self.assertNotEqual(rec_nonzero_bias.qualification_status, "EXACT_ZERO_ERROR_INDEPENDENTLY_VERIFIED")
        self.assertEqual(rec_nonzero_bias.qualification_status, "MACHINE_SCALE_NONZERO_BIAS_OR_RESIDUAL_NOT_EXACT_ZERO")

        rec_nonzero_res = compute_multilevel_convergence_metrics(
            hs, (0.0, 0.0, 0.0), solver_residual_forces_n=(1e-15, 1e-15, 1e-15),
            quantity_name="sym_null",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=good_sym_prov,
        )
        self.assertFalse(rec_nonzero_res.is_validated_bound)
        self.assertNotEqual(rec_nonzero_res.qualification_status, "EXACT_ZERO_ERROR_INDEPENDENTLY_VERIFIED")

        # 5. True closed-form exact zero (zero bias, zero ref uncertainty, zero residual, trusted registry) -> PASSES!
        rec_true_zero = compute_multilevel_convergence_metrics(
            hs, (0.0, 0.0, 0.0), solver_residual_forces_n=(0.0, 0.0, 0.0),
            quantity_name="sym_null",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=good_sym_prov,
        )
        self.assertTrue(rec_true_zero.is_validated_bound)
        self.assertEqual(rec_true_zero.gci_error_estimate_n, 0.0)
        self.assertEqual(rec_true_zero.qualification_status, "EXACT_ZERO_ERROR_INDEPENDENTLY_VERIFIED")

        # 6. Original [1,1,1], ref=2.0, tol=1.0 rejection preserved!
        rec_orig = compute_multilevel_convergence_metrics(
            hs, (1.0, 1.0, 1.0), solver_residual_forces_n=(0.0, 0.0, 0.0),
            quantity_name="blade",
            independent_exact_reference_n=2.0,
            exact_reference_tol_n=1.0,
            independent_exact_reference_provenance=good_sym_prov,
        )
        self.assertFalse(rec_orig.is_validated_bound)
        self.assertIsNone(rec_orig.gci_error_estimate_n)
        self.assertAlmostEqual(rec_orig.observed_bias_vs_reference_n, 1.0, places=12)

    def test_p2_r13_f4_vw_coverage_no_zero_synthesis_and_step_sensitivity(self):
        """P2-R12-F4: No zero-H1 synthesis, partial-coverage disallows broad qual, VW axial/cross-terms & step check."""
        # 1. Omitted H1 domain inputs MUST remain None (NEVER synthesized as all-zero sequences!)
        mults = (1.0, 1.5, 2.0, 3.0)
        dom_no_h1 = qualify_domain_clearance_sweep(
            clearance_multipliers=mults,
            blade_forces_n=(-1.0, -1.01, -1.015, -1.018),
            ground_forces_n=(1.0, 1.01, 1.015, 1.018),
            dielectric_forces_n=(0.09, 0.091, 0.0915, 0.0918),
            physical_wall_reactions_n=(-0.09, -0.05, -0.03, -0.015),
            net_system_forces_n=(-0.003, -0.002, -0.0015, -0.001),
            h1_literal_forces_n=None,
            h1_half_factor_forces_n=None,
            grid_label="test_no_h1_zero_synth",
            refinement_level=1,
        )
        self.assertIsNone(dom_no_h1.h1_literal_forces_n)
        self.assertIsNone(dom_no_h1.h1_half_factor_forces_n)
        self.assertIn("h1_literal", dom_no_h1.uncomputed_quantities)
        self.assertIn("h1_half_factor", dom_no_h1.uncomputed_quantities)
        self.assertIn("blade_virtual_work", dom_no_h1.uncomputed_quantities)

        # 2. Directional axial study with VW DISABLED MUST report uncomputed_ledgers and disallow full qual!
        dir_no_vw = run_conforming_fig21_directional_interaction_study(
            lateral_levels=(1,),
            z_levels_by_lateral={1: (1, 2, 4)},
            compute_dielectric_virtual_work=False,
            compute_electrode_virtual_work=False,
        )
        ax1_no_vw = dir_no_vw["axial_studies_by_lateral_level"]["k_lat_1"]
        self.assertFalse(ax1_no_vw["all_electrode_and_closure_bodies_qualified"])
        self.assertIn("blade_virtual_work", ax1_no_vw["uncomputed_ledgers"])
        self.assertIn("net_virtual_work", ax1_no_vw["uncomputed_ledgers"])

        # 3. Directional axial study with VW ENABLED populates VW records & cross-terms cleanly!
        dir_vw = run_conforming_fig21_directional_interaction_study(
            lateral_levels=(1, 2),
            z_levels_by_lateral={1: (1, 2, 4), 2: (1, 2, 3)},
            compute_dielectric_virtual_work=True,
            compute_electrode_virtual_work=True,
        )
        ax2_vw = dir_vw["matched_finest_lateral_axial_provenance"]
        self.assertEqual(ax2_vw["uncomputed_ledgers"], [])
        for vw_key in ("blade_virtual_work", "ground_virtual_work", "dielectric_virtual_work", "net_virtual_work"):
            self.assertIn(vw_key, ax2_vw["per_body_records"])
            self.assertIn(
                f"{vw_key}_cross_interaction_n",
                dir_vw["directional_cross_term_interactions"]["klat_1_to_2_kz_1_to_2"],
            )

        # 4. Electrode VW perturbation-step sensitivity diagnostic & shared wall-traction disclaimer
        step_diag = run_conforming_fig21_electrode_vw_step_sensitivity(refinement_level=1)
        self.assertIn("blade_abs_step_diff_n", step_diag)
        self.assertIn("blade_rel_step_diff", step_diag)
        self.assertIn("ground_abs_step_diff_n", step_diag)
        self.assertIn("ground_rel_step_diff", step_diag)
        self.assertIn("wall_traction_provenance_note", step_diag)
        self.assertIn("shared", step_diag["wall_traction_provenance_note"].lower())

    def test_p2_r13_f5_artifact_provenance_tested_checkout_tree_and_r10_r11_r12_immutability(self):
        """P2-R12-F4 / Phase 3: R10/R11/R12 immutability, R13 verification, and tamper resistance."""
        hist = verify_historical_artifacts_immutability()
        self.assertEqual(hist["r10"]["status"], "IMMUTABLE_HISTORICAL_VERIFIED")
        self.assertEqual(hist["r11"]["status"], "IMMUTABLE_HISTORICAL_VERIFIED")
        self.assertEqual(hist["r12"]["status"], "IMMUTABLE_HISTORICAL_VERIFIED")

        self.assertTrue(R13_EVIDENCE_PATH.exists(), f"Missing committed R13 evidence artifact: {R13_EVIDENCE_PATH}")
        ver = verify_r13_evidence_artifact(R13_EVIDENCE_PATH, mode="fast_dev", check_git_provenance=True)
        self.assertTrue(ver["verified"])
        self.assertEqual(ver["gate_banner"], "FAST_DEV_VERIFICATION_NOT_FULL_REGEN: PASS")

        base_art = json.loads(R13_EVIDENCE_PATH.read_text(encoding="utf-8"))

        def _write_rehashed(tmp_path: Path, mutated_payload: dict) -> Path:
            art = {"artifact_sha256": _canonical_sha256(mutated_payload), "payload": mutated_payload}
            tmp_path.write_text(json.dumps(art, indent=2, allow_nan=False) + "\n", encoding="utf-8")
            return tmp_path

        with tempfile.TemporaryDirectory() as tmpd:
            td = Path(tmpd)

            # Tamper 1: Substitute R12 scientific_code_sha (older ancestor) -> MUST FAIL!
            p1 = copy.deepcopy(base_art["payload"])
            p1["provenance"]["scientific_code_sha"] = "4a90767e20e3182d2313e15674290b0c84ca1185"
            with self.assertRaises(AssertionError):
                verify_r13_evidence_artifact(_write_rehashed(td / "t1_r12_sha.json", p1), mode="semantic_only", check_git_provenance=True)

            # Tamper 2: Substitute older ancestor for tested_checkout_sha -> MUST FAIL tested_checkout_sha tree check!
            p2 = copy.deepcopy(base_art["payload"])
            p2["provenance"]["tested_checkout_sha"] = "d40a406f7a83aad6a05b411e8198fbf2e544216a"
            with self.assertRaises(AssertionError):
                verify_r13_evidence_artifact(_write_rehashed(td / "t2_old_checkout.json", p2), mode="semantic_only", check_git_provenance=True)

            # Tamper 3: Flip H1 sign back to positive AND rehash -> MUST FAIL H1 sign audit!
            p3 = copy.deepcopy(base_art["payload"])
            p3["fig21_101p6mm_full_article_convergence"]["solves"][-1]["h1_3d_literal_eq11_force_n"] *= -1.0
            with self.assertRaises(AssertionError):
                verify_r13_evidence_artifact(_write_rehashed(td / "t3_h1_sign.json", p3), mode="semantic_only", check_git_provenance=True)

            # Tamper 4: Alter a VW directional cross-term AND rehash -> MUST FAIL cross-term reconstruction!
            p4 = copy.deepcopy(base_art["payload"])
            p4["fig21_101p6mm_directional_axial_study"]["directional_cross_term_interactions"]["klat_2_to_3_kz_1_to_2"]["net_virtual_work_cross_interaction_n"] += 1e-4
            with self.assertRaises(AssertionError):
                verify_r13_evidence_artifact(_write_rehashed(td / "t4_vw_cross.json", p4), mode="semantic_only", check_git_provenance=True)

            # Tamper 5: Alter VW domain sweep shift AND rehash -> MUST FAIL domain reconstruction!
            p5 = copy.deepcopy(base_art["payload"])
            p5["fig21_101p6mm_full_article_convergence"]["per_grid_domain_studies"][-1]["observed_shift_by_quantity_n"]["blade_virtual_work_n"] += 0.01
            with self.assertRaises(AssertionError):
                verify_r13_evidence_artifact(_write_rehashed(td / "t5_vw_domain.json", p5), mode="semantic_only", check_git_provenance=True)

            # Tamper 6: Coordinated criteria + input_parameters_sha256 tamper -> MUST FAIL trusted criteria!
            p6 = copy.deepcopy(base_art["payload"])
            p6["predeclared_criteria"]["discriminating_threshold_n"] = 1.0
            p6["provenance"]["input_parameters_sha256"] = _canonical_sha256({"tampered": True})
            with self.assertRaises(AssertionError):
                verify_r13_evidence_artifact(_write_rehashed(td / "t6_criteria.json", p6), mode="semantic_only", check_git_provenance=True)

            # Tamper 7: Alter observed_order_p by 1e-8 and rehash -> MUST FAIL 1e-12 semantic recalculation!
            p7 = copy.deepcopy(base_art["payload"])
            p7["fig21_101p6mm_directional_axial_study"]["axial_studies_by_lateral_level"]["k_lat_3"]["per_body_records"]["net_virtual_work"]["observed_order_p"] += 1e-8
            with self.assertRaises(AssertionError):
                verify_r13_evidence_artifact(_write_rehashed(td / "t7_order_p.json", p7), mode="semantic_only", check_git_provenance=True)

        # Cross-platform full-regeneration propagated observed_order_p conditioning check:
        # Small-step (~2.34 uN) cancellation residual allows propagated ~2.5e-6 shift on p_obs ONLY when
        # values_n match within strict REGEN_RTOL/REGEN_ATOL, while rejecting >1e-4 drift, rejecting 1e-5
        # drift on well-conditioned 10 mN steps, and never relaxing force tolerances.
        rec_small = {
            "values_n": [8.320931195796e-05, 8.785642146163e-05, 9.019908067774e-05],
            "refinement_ratios": [2.0, 1.5],
            "observed_order_p": 0.269063423856,
        }
        rec_small_xplat = {
            "values_n": [8.320931195796e-05, 8.785642146163e-05, 9.019908068374e-05],
            "refinement_ratios": [2.0, 1.5],
            "observed_order_p": 0.269065969139,
        }
        self.assertEqual(
            compare_stripped_payloads(rec_small, rec_small_xplat, allow_propagated_order_p_tol=True),
            [],
        )
        # Default (semantic_only) MUST remain strict and catch it!
        self.assertNotEqual(
            compare_stripped_payloads(rec_small, rec_small_xplat, allow_propagated_order_p_tol=False),
            [],
        )
        # Hard cap (1e-4) MUST still reject excessive observed_order_p drift!
        rec_small_bad_p = copy.deepcopy(rec_small_xplat)
        rec_small_bad_p["observed_order_p"] += 2e-4
        self.assertNotEqual(
            compare_stripped_payloads(rec_small, rec_small_bad_p, allow_propagated_order_p_tol=True),
            [],
        )
        # Well-conditioned 10 mN steps MUST still reject 1e-5 observed_order_p drift!
        rec_large = {
            "values_n": [1.00, 1.02, 1.03],
            "refinement_ratios": [2.0, 1.5],
            "observed_order_p": 1.709511291351,
        }
        rec_large_bad_p = copy.deepcopy(rec_large)
        rec_large_bad_p["observed_order_p"] += 1e-5
        self.assertNotEqual(
            compare_stripped_payloads(rec_large, rec_large_bad_p, allow_propagated_order_p_tol=True),
            [],
        )
        # Force mismatch > REGEN_ATOL (1e-10) MUST NEVER be relaxed!
        rec_small_bad_f = copy.deepcopy(rec_small_xplat)
        rec_small_bad_f["values_n"][2] += 1e-9
        self.assertNotEqual(
            compare_stripped_payloads(rec_small, rec_small_bad_f, allow_propagated_order_p_tol=True),
            [],
        )
