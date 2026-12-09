"""Dedicated P2 R18 adversarial TDD regression suite for ChatGPT Independent P2 R17 Finding (P2-R17-F1).

Covers every mandatory requirement of Section 5 with exact (rtol=0.0, atol=0.0) residual assertions
and canonically recomputed applicability digests isolating cardinality defects from digest failures:
    1. Cardinality mismatches: 2 vs 4, 3 vs 4, 4 vs 5, and extra applicability levels (4 vs 3, 5 vs 3).
    2. All-zero incomplete sequences retaining null (None) max/comparison-error semantics.
    3. Positive residual only on applicability side (5e-16, 1e-17, 1e-30 N) -> exact max & partial classification.
    4. Positive residual only on caller side (5e-16, 1e-17, 1e-30 N) -> exact max & partial classification.
    5. Positive residuals on BOTH sides in BOTH maximum-order directions -> exact max & partial classification.
    6. Invalid caller entries preceding and following positive residuals, plus missing caller residuals (None).
    7. Early mode and tolerance rejection with incomplete all-zero AND nonzero applicability contexts.
    8. Matching-cardinality 3/4/5-level literal-True synthetic positive controls & default production rejection.
    9. Ordinary finest-triplet Richardson convergence (p_obs = 2.0) & downstream synthetic isolation.
    10. Historical R10-R17 immutability and strict R18 artifact verification (including nonzero->null & nonzero->zero tampers).
"""

from __future__ import annotations

import copy
import hashlib
import json
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from exodus_conforming_3d import (
    EvaluatedReferenceApplicabilityContext,
    ExactReferenceProvenance,
    PerLevelSolveEvidence,
    TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY,
    compute_canonical_reference_applicability_sha256,
    compute_multilevel_convergence_metrics,
    verify_trusted_exact_reference,
)
from exodus_hypothesis_evaluator import (
    COVARIANCE_EXCEPTION_ENABLED,
    CURRENT_GOVERNING_REVIEW,
    VALIDATED_UNCERTAINTY_BOUND_CLASSIFICATION,
    EvaluatedSolveContext,
    discover_governing_review_round,
    evaluate_physical_scale_discrimination_gate,
)

PARTIAL_CLASS = "PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND"
SYNTH_RES_CLASS = "CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE"


def _sha256_hex(tag: str) -> str:
    return hashlib.sha256(tag.encode("utf-8")).hexdigest()


def _make_r18_sym_ctx(
    hs=(0.008, 0.004, 0.002),
    vals=(0.0, 0.0, 0.0),
    res=(0.0, 0.0, 0.0),
    quantity_name="symmetric_net_force_x",
    certified_residual_classification=SYNTH_RES_CLASS,
    solver_force_error_is_certified_bound=True,
) -> EvaluatedReferenceApplicabilityContext:
    """Build a canonically hashed applicability context for ANY supplied level count (isolating cardinality from digest errors)."""
    cfg_sha = _sha256_hex("r18_synthetic_sym_cfg_v1")
    geom = {
        "electrode_x_positions_m": (-0.01, 0.01),
        "electrode_voltages_v": (-25000.0, 25000.0),
        "blade_symmetry_max_asymmetry_m": 0.0,
        "boundary_symmetry_max_asymmetry_m": 0.0,
        "dielectric_symmetry_max_asymmetry_m": 0.0,
        "is_finite_3d_asymmetric_article": False,
    }
    levels = tuple(
        PerLevelSolveEvidence(f"r18_sym_lvl_{i+1}", float(h), float(v), float(r), cfg_sha)
        for i, (h, v, r) in enumerate(zip(hs, vals, res))
    )
    base = EvaluatedReferenceApplicabilityContext(
        configuration_id="r18_synthetic_odd_inversion_3d_bvp",
        configuration_sha256=cfg_sha,
        dimensionality_and_idealization="EXACT_ODD_INVERSION_SYMMETRIC_3D_BVP",
        physical_geometry=geom,
        excitation_voltage_v=25000.0,
        boundary_condition_summary="dirichlet_symmetric_odd_inversion",
        quantity_name=quantity_name,
        force_component="x",
        sign_convention="odd_inversion_net_force_x_antisymmetric_under_x_to_minus_x",
        per_level_solves=levels,
        solver_force_error_is_certified_bound=solver_force_error_is_certified_bound,
        certified_residual_classification=certified_residual_classification,
    )
    return replace(base, applicability_evidence_sha256=compute_canonical_reference_applicability_sha256(base))


def _sym_prov(ref_val: float = 0.0, ref_u: float = 0.0) -> ExactReferenceProvenance:
    return ExactReferenceProvenance(
        reference_id="symmetry_odd_inversion_exact_zero",
        derivation_source="odd_symmetry_inversion",
        reference_value_n=ref_val,
        reference_uncertainty_n=ref_u,
        is_independently_verified=True,
        is_closed_form_exact=True,
        geometry_parameters={"symmetric_geometry": True},
    )


class ExodusP2R18RemediationTests(unittest.TestCase):
    """Adversarial TDD regression suite for P2-R17-F1 cardinality-aware completeness semantics."""

    def _assert_not_certified(self, rec) -> None:
        self.assertFalse(rec.is_validated_bound)
        self.assertFalse(rec.is_asymptotic_qualified)
        self.assertIsNone(rec.gci_error_estimate_n)
        self.assertIsNone(rec.extrapolated_value_n)
        self.assertFalse(rec.is_synthetic_fixture_record)
        self.assertNotIn(
            rec.qualification_status,
            ("EXACT_ZERO_ERROR_INDEPENDENTLY_VERIFIED", "SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED"),
        )

    def test_p2_r18_f1_cardinality_mismatch_matrix_all_zero_and_single_or_both_side_nonzero(self):
        """P2-R17-F1: 2vs4, 3vs4, 4vs5, extra levels (4vs3, 5vs3) all enforce effective completeness=False."""
        prov = _sym_prov()
        hs_by_n = {
            2: (0.008, 0.004),
            3: (0.008, 0.004, 0.002),
            4: (0.008, 0.004, 0.002, 0.001),
            5: (0.016, 0.008, 0.004, 0.002, 0.001),
        }

        # Cardinality pairs: (n_app, n_caller, expected_reject)
        cardinality_pairs = (
            (2, 4, "insufficient_per_level_solve_evidence"),
            (3, 4, "per_level_solve_count_mismatch"),
            (4, 5, "per_level_solve_count_mismatch"),
            (4, 3, "per_level_solve_count_mismatch"),
            (5, 3, "per_level_solve_count_mismatch"),
        )

        for n_app, n_cal, expected_reject in cardinality_pairs:
            hs_app = hs_by_n[n_app]
            hs_cal = hs_by_n[n_cal]
            v_app = (0.0,) * n_app
            v_cal = (0.0,) * n_cal
            r_app_z = (0.0,) * n_app
            r_cal_z = (0.0,) * n_cal

            # 1. All-zero mismatched cardinality -> complete=False, vr.max=None, rec.total_err=None!
            with self.subTest(case="all_zero", n_app=n_app, n_cal=n_cal):
                ctx_z = _make_r18_sym_ctx(hs=hs_app, vals=v_app, res=r_app_z)
                vr = verify_trusted_exact_reference(
                    "symmetric_net_force_x", 0.0, prov, ctx_z, hs_cal, v_cal, r_cal_z, True
                )
                self.assertFalse(vr.is_valid)
                self.assertEqual(vr.reject_reason, expected_reject)
                self.assertFalse(vr.per_level_residual_evidence_complete)
                self.assertIsNone(vr.max_per_level_residual_n)

                rec = compute_multilevel_convergence_metrics(
                    hs_cal, v_cal, solver_residual_forces_n=r_cal_z,
                    quantity_name="symmetric_net_force_x",
                    independent_exact_reference_n=0.0,
                    independent_exact_reference_provenance=prov,
                    evaluated_applicability_context=ctx_z,
                    solver_residual_classification=SYNTH_RES_CLASS,
                    allow_synthetic_exact_reference_fixture=True,
                )
                self._assert_not_certified(rec)
                self.assertEqual(rec.qualification_status, "UNQUALIFIED_UNVERIFIED_REFERENCE_APPLICABILITY")
                self.assertIsNone(rec.total_reference_comparison_error_n)

            # 2. Positive residual ONLY on applicability side (5e-16, 1e-17, 1e-30) -> complete=False, exact max, PARTIAL_CLASS!
            for eps in (5e-16, 1e-17, 1e-30):
                with self.subTest(case="app_only_nonzero", n_app=n_app, n_cal=n_cal, eps=eps):
                    r_app_nz = (eps,) + (0.0,) * (n_app - 1)
                    ctx_nz = _make_r18_sym_ctx(hs=hs_app, vals=v_app, res=r_app_nz)
                    vr = verify_trusted_exact_reference(
                        "symmetric_net_force_x", 0.0, prov, ctx_nz, hs_cal, v_cal, r_cal_z, True
                    )
                    self.assertFalse(vr.is_valid)
                    self.assertEqual(vr.reject_reason, expected_reject)
                    self.assertFalse(vr.per_level_residual_evidence_complete)
                    self.assertEqual(vr.max_per_level_residual_n, eps)

                    rec = compute_multilevel_convergence_metrics(
                        hs_cal, v_cal, solver_residual_forces_n=r_cal_z,
                        quantity_name="symmetric_net_force_x",
                        independent_exact_reference_n=0.0,
                        independent_exact_reference_provenance=prov,
                        evaluated_applicability_context=ctx_nz,
                        solver_residual_classification=SYNTH_RES_CLASS,
                        allow_synthetic_exact_reference_fixture=True,
                    )
                    self._assert_not_certified(rec)
                    self.assertEqual(rec.total_reference_comparison_error_n, eps)
                    self.assertEqual(rec.diagnostic_finest_envelope_n, eps)
                    self.assertEqual(rec.error_estimate_classification, PARTIAL_CLASS)
                    self.assertIn("PARTIAL OBSERVED DIAGNOSTIC ONLY", rec.notes)

            # 3. Positive residual ONLY on caller side (5e-16, 1e-17, 1e-30) -> complete=False, exact max, PARTIAL_CLASS!
            for eps in (5e-16, 1e-17, 1e-30):
                with self.subTest(case="caller_only_nonzero", n_app=n_app, n_cal=n_cal, eps=eps):
                    r_cal_nz = (eps,) + (0.0,) * (n_cal - 1)
                    ctx_z = _make_r18_sym_ctx(hs=hs_app, vals=v_app, res=r_app_z)
                    vr = verify_trusted_exact_reference(
                        "symmetric_net_force_x", 0.0, prov, ctx_z, hs_cal, v_cal, r_cal_nz, True
                    )
                    self.assertFalse(vr.is_valid)
                    self.assertFalse(vr.per_level_residual_evidence_complete)
                    self.assertIsNone(vr.max_per_level_residual_n)

                    rec = compute_multilevel_convergence_metrics(
                        hs_cal, v_cal, solver_residual_forces_n=r_cal_nz,
                        quantity_name="symmetric_net_force_x",
                        independent_exact_reference_n=0.0,
                        independent_exact_reference_provenance=prov,
                        evaluated_applicability_context=ctx_z,
                        solver_residual_classification=SYNTH_RES_CLASS,
                        allow_synthetic_exact_reference_fixture=True,
                    )
                    self._assert_not_certified(rec)
                    self.assertEqual(rec.total_reference_comparison_error_n, eps)
                    self.assertEqual(rec.diagnostic_finest_envelope_n, eps)
                    self.assertEqual(rec.error_estimate_classification, PARTIAL_CLASS)

            # 4. Positive residuals on BOTH sides in BOTH maximum-order directions!
            for app_eps, cal_eps, expected_max in (
                (5e-16, 1e-17, 5e-16),
                (1e-17, 5e-16, 5e-16),
                (1e-17, 1e-30, 1e-17),
                (1e-30, 1e-17, 1e-17),
            ):
                with self.subTest(case="both_sides", n_app=n_app, n_cal=n_cal, app_eps=app_eps, cal_eps=cal_eps):
                    ctx_b = _make_r18_sym_ctx(hs=hs_app, vals=v_app, res=(app_eps,) + (0.0,) * (n_app - 1))
                    r_cal_b = (cal_eps,) + (0.0,) * (n_cal - 1)
                    rec = compute_multilevel_convergence_metrics(
                        hs_cal, v_cal, solver_residual_forces_n=r_cal_b,
                        quantity_name="symmetric_net_force_x",
                        independent_exact_reference_n=0.0,
                        independent_exact_reference_provenance=prov,
                        evaluated_applicability_context=ctx_b,
                        solver_residual_classification=SYNTH_RES_CLASS,
                        allow_synthetic_exact_reference_fixture=True,
                    )
                    self._assert_not_certified(rec)
                    self.assertEqual(rec.total_reference_comparison_error_n, expected_max)
                    self.assertEqual(rec.diagnostic_finest_envelope_n, expected_max)
                    self.assertEqual(rec.error_estimate_classification, PARTIAL_CLASS)

    def test_p2_r18_f1_early_mode_tolerance_missing_and_invalid_caller_with_incomplete_applicability(self):
        """P2-R17-F1: Early mode/tolerance/missing/invalid-caller paths respect incomplete cardinality semantics."""
        prov = _sym_prov()
        hs3 = (0.008, 0.004, 0.002)
        hs4 = (0.008, 0.004, 0.002, 0.001)
        v3 = (0.0,) * 3
        v4 = (0.0,) * 4
        r4_z = (0.0,) * 4
        ctx3_z = _make_r18_sym_ctx(hs=hs3, vals=v3, res=(0.0,) * 3)
        ctx3_5e16 = _make_r18_sym_ctx(hs=hs3, vals=v3, res=(5e-16, 0.0, 0.0))

        # 1. Early malformed mode rejection with incomplete all-zero 3-vs-4 context -> total_err MUST be None!
        for bad_flag in ("false", 1, None):
            with self.subTest(early_mode_all_zero=bad_flag):
                rec = compute_multilevel_convergence_metrics(
                    hs4, v4, solver_residual_forces_n=r4_z,
                    quantity_name="symmetric_net_force_x",
                    independent_exact_reference_n=0.0,
                    independent_exact_reference_provenance=prov,
                    evaluated_applicability_context=ctx3_z,
                    solver_residual_classification=SYNTH_RES_CLASS,
                    allow_synthetic_exact_reference_fixture=bad_flag,
                )
                self._assert_not_certified(rec)
                self.assertEqual(rec.qualification_status, "UNQUALIFIED_INVALID_VERIFICATION_MODE")
                self.assertIsNone(rec.total_reference_comparison_error_n)

        # 2. Early malformed mode rejection with incomplete nonzero 3-vs-4 context -> exact 5e-16 & PARTIAL_CLASS!
        rec_mode_nz = compute_multilevel_convergence_metrics(
            hs4, v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx3_5e16,
            solver_residual_classification=SYNTH_RES_CLASS,
            allow_synthetic_exact_reference_fixture="false",
        )
        self._assert_not_certified(rec_mode_nz)
        self.assertEqual(rec_mode_nz.qualification_status, "UNQUALIFIED_INVALID_VERIFICATION_MODE")
        self.assertEqual(rec_mode_nz.total_reference_comparison_error_n, 5e-16)
        self.assertEqual(rec_mode_nz.error_estimate_classification, PARTIAL_CLASS)

        # 3. Early tolerance rejection with incomplete all-zero 3-vs-4 context -> total_err MUST be None!
        for bad_tol in (1.0, -1e-12, None, float("nan"), 10**1000):
            with self.subTest(early_tol_all_zero=bad_tol):
                rec = compute_multilevel_convergence_metrics(
                    hs4, v4, solver_residual_forces_n=r4_z,
                    quantity_name="symmetric_net_force_x",
                    independent_exact_reference_n=0.0,
                    exact_reference_tol_n=bad_tol,
                    independent_exact_reference_provenance=prov,
                    evaluated_applicability_context=ctx3_z,
                    solver_residual_classification=SYNTH_RES_CLASS,
                    allow_synthetic_exact_reference_fixture=True,
                )
                self._assert_not_certified(rec)
                self.assertEqual(rec.qualification_status, "UNQUALIFIED_INVALID_OR_EXCESSIVE_REFERENCE_TOLERANCE")
                self.assertIsNone(rec.total_reference_comparison_error_n)

        # 4. Early tolerance rejection with incomplete nonzero 3-vs-4 context -> exact 5e-16 & PARTIAL_CLASS!
        rec_tol_nz = compute_multilevel_convergence_metrics(
            hs4, v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            exact_reference_tol_n=1.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx3_5e16,
            solver_residual_classification=SYNTH_RES_CLASS,
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec_tol_nz)
        self.assertEqual(rec_tol_nz.qualification_status, "UNQUALIFIED_INVALID_OR_EXCESSIVE_REFERENCE_TOLERANCE")
        self.assertEqual(rec_tol_nz.total_reference_comparison_error_n, 5e-16)
        self.assertEqual(rec_tol_nz.error_estimate_classification, PARTIAL_CLASS)

        # 5. Missing caller residuals (None) with 3-vs-4 all-zero -> None; with 3-vs-4 5e-16 -> 5e-16 & PARTIAL_CLASS!
        rec_miss_z = compute_multilevel_convergence_metrics(
            hs4, v4, solver_residual_forces_n=None,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx3_z,
            solver_residual_classification=SYNTH_RES_CLASS,
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec_miss_z)
        self.assertIsNone(rec_miss_z.total_reference_comparison_error_n)

        rec_miss_nz = compute_multilevel_convergence_metrics(
            hs4, v4, solver_residual_forces_n=None,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx3_5e16,
            solver_residual_classification=SYNTH_RES_CLASS,
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec_miss_nz)
        self.assertEqual(rec_miss_nz.total_reference_comparison_error_n, 5e-16)
        self.assertEqual(rec_miss_nz.error_estimate_classification, PARTIAL_CLASS)

        # 6. Invalid caller entries BEFORE and AFTER positive residuals with mismatched 3-vs-4 context!
        for eps in (5e-16, 1e-17, 1e-30):
            for seq in ((None, eps, 0.0, 0.0), (eps, None, 0.0, 0.0)):
                with self.subTest(invalid_caller_seq=seq, eps=eps):
                    rec = compute_multilevel_convergence_metrics(
                        hs4, v4, solver_residual_forces_n=seq,
                        quantity_name="symmetric_net_force_x",
                        independent_exact_reference_n=0.0,
                        independent_exact_reference_provenance=prov,
                        evaluated_applicability_context=ctx3_z,
                        solver_residual_classification=SYNTH_RES_CLASS,
                        allow_synthetic_exact_reference_fixture=True,
                    )
                    self._assert_not_certified(rec)
                    self.assertEqual(rec.total_reference_comparison_error_n, eps)
                    self.assertEqual(rec.error_estimate_classification, PARTIAL_CLASS)

    def test_p2_r18_f1_matching_cardinality_controls_production_richardson_and_isolation(self):
        """P2-R17-F1: Matching 3/4/5-level controls, production fail-closed, Richardson p_obs=2.0, and isolation."""
        prov = _sym_prov()
        self.assertEqual(TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY, {})

        # 1. Matching-cardinality 3/4/5-level literal-True synthetic positive controls & default production fail-closed
        for hs, vs, rs in (
            ((0.004, 0.002, 0.001), (0.0,) * 3, (0.0,) * 3),
            ((0.008, 0.004, 0.002, 0.001), (0.0,) * 4, (0.0,) * 4),
            ((0.016, 0.008, 0.004, 0.002, 0.001), (0.0,) * 5, (0.0,) * 5),
        ):
            ctx_z = _make_r18_sym_ctx(hs=hs, vals=vs, res=rs)
            vr = verify_trusted_exact_reference("symmetric_net_force_x", 0.0, prov, ctx_z, hs, vs, rs, True)
            self.assertTrue(vr.is_valid)
            self.assertTrue(vr.per_level_residual_evidence_complete)
            self.assertEqual(vr.max_per_level_residual_n, 0.0)

            rec_ok = compute_multilevel_convergence_metrics(
                hs, vs, solver_residual_forces_n=rs,
                quantity_name="symmetric_net_force_x",
                independent_exact_reference_n=0.0,
                independent_exact_reference_provenance=prov,
                evaluated_applicability_context=ctx_z,
                solver_residual_classification=SYNTH_RES_CLASS,
                allow_synthetic_exact_reference_fixture=True,
            )
            self.assertTrue(rec_ok.is_validated_bound)
            self.assertTrue(rec_ok.is_asymptotic_qualified)
            self.assertTrue(rec_ok.is_synthetic_fixture_record)
            self.assertEqual(rec_ok.gci_error_estimate_n, 0.0)
            self.assertEqual(rec_ok.total_reference_comparison_error_n, 0.0)

            rec_prod = compute_multilevel_convergence_metrics(
                hs, vs, solver_residual_forces_n=rs,
                quantity_name="symmetric_net_force_x",
                independent_exact_reference_n=0.0,
                independent_exact_reference_provenance=prov,
                evaluated_applicability_context=ctx_z,
                solver_residual_classification=SYNTH_RES_CLASS,
                allow_synthetic_exact_reference_fixture=False,
            )
            self._assert_not_certified(rec_prod)
            self.assertEqual(rec_prod.reference_verification_mode, "PRODUCTION_STRICT_APPLICABILITY_REGISTRY")

        # 2. Ordinary finest-triplet Richardson convergence (p_obs = 2.0) unchanged
        hs4 = (0.008, 0.004, 0.002, 0.001)
        vals_4 = (1.0 + 100.0 * (0.008 ** 2) + 0.05, 1.0 + 100.0 * (0.004 ** 2), 1.0 + 100.0 * (0.002 ** 2), 1.0 + 100.0 * (0.001 ** 2))
        rec_r4 = compute_multilevel_convergence_metrics(hs4, vals_4, solver_residual_forces_n=(1e-12,) * 4, quantity_name="blade_force_x")
        rec_r3 = compute_multilevel_convergence_metrics(hs4[-3:], vals_4[-3:], solver_residual_forces_n=(1e-12,) * 3, quantity_name="blade_force_x")
        self.assertAlmostEqual(rec_r4.observed_order_p, 2.0, places=9)
        self.assertAlmostEqual(rec_r4.observed_order_p, rec_r3.observed_order_p, places=12)
        self.assertAlmostEqual(rec_r4.gci_error_estimate_n, rec_r3.gci_error_estimate_n, places=12)

        # 3. Downstream synthetic isolation preserved
        ctx4_z = _make_r18_sym_ctx(hs=hs4, vals=(0.0,) * 4, res=(0.0,) * 4)
        rec4_synth = compute_multilevel_convergence_metrics(
            hs4, (0.0,) * 4, solver_residual_forces_n=(0.0,) * 4,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx4_z,
            solver_residual_classification=SYNTH_RES_CLASS,
            allow_synthetic_exact_reference_fixture=True,
        )
        solve_id = "fig21_101p6mm_k3_kz3_1p0x"
        p_sha = _sha256_hex("r18_prod_isolation_params")
        ev_sha = _sha256_hex("r18_prod_isolation_artifact")
        solve_ctx = EvaluatedSolveContext(
            blade_length_m=0.1016,
            refinement_level=3,
            clearance_multiplier=1.0,
            lateral_dx_m=0.0004233333333333333,
            lateral_dy_m=0.0004233333333333333,
            axial_dz_m=0.0008466666666666667,
            solve_id=solve_id,
            z_refinement_level=3,
            input_parameters_sha256=p_sha,
        )
        synth_axial_prov = {
            "provenance_type": "axial_convergence",
            "num_levels": 4,
            "is_qualified": True,
            "is_stale": False,
            "bound_classification": VALIDATED_UNCERTAINTY_BOUND_CLASSIFICATION,
            "reported_uncertainty_n": 0.0,
            "blade_length_m": 0.1016,
            "matched_lateral_level": 3,
            "z_refinement_level": 3,
            "referenced_clearance_multiplier": 1.0,
            "fixed_lateral_dx_m": 0.0004233333333333333,
            "fixed_lateral_dy_m": 0.0004233333333333333,
            "finest_axial_dz_m": 0.0008466666666666667,
            "solve_id": solve_id,
            "input_parameters_sha256": p_sha,
            "evidence_source": "synthetic_r18_exact_zero_injection",
            "evidence_artifact_sha256": ev_sha,
            "qualification_scope": "production",
            "per_body_records": {"symmetric_net_force_x": rec4_synth.__dict__},
        }
        is_res, _, _, _, rss_n, lin_n, summary = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=0.0,
            discrete_momentum_closure_residual_n=0.0,
            mesh_force_discretization_uncertainty_n=0.0,
            z_mesh_discretization_uncertainty_n=0.0,
            domain_boundary_clearance_uncertainty_n=0.0,
            missing_parameter_model_uncertainty_n=0.0,
            relative_residual=0.0,
            whole_body_status="CONFORMING_THREE_WAY_DIELECTRIC_AND_ELECTRODE_VW_AUDITED_MODEL_PARAMS_UNBOUNDED",
            mesh_error_is_qualified=True,
            axial_error_is_qualified=True,
            domain_bound_is_qualified=True,
            missing_parameter_model_is_bounded=True,
            evaluated_solve_context=solve_ctx,
            axial_study_provenance=synth_axial_prov,
            allow_synthetic_test_fixture=False,
        )
        self.assertFalse(is_res)
        self.assertIsNone(rss_n)
        self.assertIsNone(lin_n)
        self.assertFalse(COVARIANCE_EXCEPTION_ENABLED)
        self.assertIn("axial_z_provenance_contains_synthetic_fixture_record", summary["missing_or_unqualified_components"])

        # 4. Governing review round updated to P2_R17_REMEDIATION
        self.assertEqual(CURRENT_GOVERNING_REVIEW, "P2_R17_REMEDIATION")
        self.assertEqual(discover_governing_review_round(require_match=True), "P2_R17_REMEDIATION")

    def test_p2_r18_f2_artifact_verification_strict_exact_and_r10_to_r17_immutability(self):
        """P2 R18: Verify R10-R17 historical immutability, R18 artifact integrity, and strict nonzero->null / nonzero->zero tampers."""
        from scripts.run_p2_r18_full_article_study import (
            R18_EVIDENCE_PATH,
            _canonical_sha256,
            verify_historical_artifacts_immutability,
            verify_r18_evidence_artifact,
        )

        hist = verify_historical_artifacts_immutability()
        for key in ("r10", "r11", "r12", "r13", "r14", "r15", "r16", "r17"):
            self.assertEqual(hist[key]["status"], "IMMUTABLE_HISTORICAL_VERIFIED")

        self.assertTrue(R18_EVIDENCE_PATH.exists(), f"Missing committed R18 evidence artifact: {R18_EVIDENCE_PATH}")
        ver = verify_r18_evidence_artifact(R18_EVIDENCE_PATH, mode="fast_dev", check_git_provenance=True)
        self.assertTrue(ver["verified"])
        self.assertEqual(ver["gate_banner"], "FAST_DEV_VERIFICATION_NOT_FULL_REGEN: PASS")

        base_art = json.loads(R18_EVIDENCE_PATH.read_text(encoding="utf-8"))

        # Strict tamper tests: nonzero->null, nonzero->zero, null->zero, and older SHA MUST ALL FAIL!
        for case_key, field_name, bad_val in (
            ("r18_3vs4_app_5e16_partial_diagnostic", "total_reference_comparison_error_n", None),
            ("r18_3vs4_app_1e30_partial_diagnostic", "total_reference_comparison_error_n", 0.0),
            ("r18_3vs4_all_zero_null", "total_reference_comparison_error_n", 0.0),
            ("r18_early_mode_3vs4_all_zero_null", "total_reference_comparison_error_n", 0.0),
        ):
            with self.subTest(tamper_case=case_key, bad_val=bad_val):
                tampered = copy.deepcopy(base_art)
                tampered["payload"]["exact_reference_adversarial_regression_evidence"][case_key][field_name] = bad_val
                tampered["artifact_sha256"] = _canonical_sha256(tampered["payload"])
                with tempfile.TemporaryDirectory() as td:
                    tp = Path(td) / "tampered.json"
                    tp.write_text(json.dumps(tampered), encoding="utf-8")
                    with self.assertRaises(AssertionError):
                        verify_r18_evidence_artifact(tp, mode="fast_dev", check_git_provenance=False)

        tampered_sha = copy.deepcopy(base_art)
        tampered_sha["payload"]["provenance"]["scientific_code_sha"] = "752173952df22910808e9235eba07974df414a1e"
        tampered_sha["artifact_sha256"] = _canonical_sha256(tampered_sha["payload"])
        with tempfile.TemporaryDirectory() as td:
            tp_sha = Path(td) / "tampered_sha.json"
            tp_sha.write_text(json.dumps(tampered_sha), encoding="utf-8")
            with self.assertRaises(AssertionError):
                verify_r18_evidence_artifact(tp_sha, mode="fast_dev", check_git_provenance=True)


if __name__ == "__main__":
    unittest.main()
