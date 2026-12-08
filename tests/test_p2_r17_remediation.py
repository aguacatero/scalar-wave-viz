"""Dedicated P2 R17 adversarial TDD regression suite for ChatGPT Independent P2 R16 Finding (P2-R16-F1).

Covers every mandatory requirement of Phase 3 with exact (rtol=0.0, atol=0.0) residual preservation assertions:
    1. Short typed applicability tuples containing valid nonzero residuals (5e-16, 1e-17, 1e-30 N).
    2. Short all-zero typed applicability tuples retaining unknown/null semantics.
    3. Invalid caller entries preceding AND following valid nonzero residuals ((None, eps, 0, 0) & (eps, None, 0, 0)).
    4. Valid nonzero observations on BOTH caller and applicability sides when one or both are incomplete (exact max).
    5. Exact preservation of 5e-16, 1e-17, and 1e-30 N with explicit partial-diagnostic labeling (not validated bound).
    6. Incomplete evidence never qualifies as exact zero or a validated uncertainty bound.
    7. Literal-True synthetic positive controls (3/4/5-level all-zero) and default production-strict rejection.
    8. Preservation of all closed R12-R16 safeguards, ordinary finest-triplet Richardson math, and downstream isolation.
    9. Historical R10-R16 artifact immutability and strict R17 artifact verification (including 5e-16, 1e-17, 1e-30 tamper checks).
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


def _sha256_hex(tag: str) -> str:
    return hashlib.sha256(tag.encode("utf-8")).hexdigest()


def _make_r17_sym_ctx(
    hs=(0.008, 0.004, 0.002, 0.001),
    vals=(0.0, 0.0, 0.0, 0.0),
    res=(0.0, 0.0, 0.0, 0.0),
    quantity_name="symmetric_net_force_x",
    certified_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
    solver_force_error_is_certified_bound=True,
) -> EvaluatedReferenceApplicabilityContext:
    cfg_sha = _sha256_hex("r17_synthetic_sym_cfg_v1")
    geom = {
        "electrode_x_positions_m": (-0.01, 0.01),
        "electrode_voltages_v": (-25000.0, 25000.0),
        "blade_symmetry_max_asymmetry_m": 0.0,
        "boundary_symmetry_max_asymmetry_m": 0.0,
        "dielectric_symmetry_max_asymmetry_m": 0.0,
        "is_finite_3d_asymmetric_article": False,
    }
    levels = tuple(
        PerLevelSolveEvidence(f"r17_sym_lvl_{i+1}", float(h), float(v), float(r), cfg_sha)
        for i, (h, v, r) in enumerate(zip(hs, vals, res))
    )
    base = EvaluatedReferenceApplicabilityContext(
        configuration_id="r17_synthetic_odd_inversion_3d_bvp",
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


class ExodusP2R17RemediationTests(unittest.TestCase):
    """Adversarial TDD regression suite for P2-R16-F1 incomplete residual diagnostic preservation."""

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

    def test_p2_r17_f1_short_applicability_tuples_nonzero_and_all_zero_controls(self):
        """P2-R16-F1: Short typed applicability tuples retain exact valid nonzero residuals while keeping all-zero null."""
        hs4 = (0.008, 0.004, 0.002, 0.001)
        v4 = (0.0, 0.0, 0.0, 0.0)
        r4_z = (0.0, 0.0, 0.0, 0.0)
        prov = _sym_prov()
        cls_s = "CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE"

        # 1. Short typed tuples (< 3 levels) containing valid nonzero residuals: 5e-16, 1e-17, 1e-30 N
        for eps in (5e-16, 1e-17, 1e-30):
            with self.subTest(short_tuple_nonzero_eps=eps):
                ctx_full = _make_r17_sym_ctx(hs=hs4, vals=v4, res=(eps, 0.0, 0.0, 0.0))
                ctx_short = replace(ctx_full, per_level_solves=ctx_full.per_level_solves[:2])

                vr = verify_trusted_exact_reference(
                    "symmetric_net_force_x", 0.0, prov, ctx_short, hs4, v4, r4_z, True
                )
                self.assertFalse(vr.is_valid)
                self.assertFalse(vr.is_applicability_verified)
                self.assertFalse(vr.per_level_residual_evidence_complete)
                self.assertEqual(vr.reject_reason, "insufficient_per_level_solve_evidence")
                self.assertEqual(vr.max_per_level_residual_n, eps)

                rec = compute_multilevel_convergence_metrics(
                    hs4, v4, solver_residual_forces_n=r4_z,
                    quantity_name="symmetric_net_force_x",
                    independent_exact_reference_n=0.0,
                    independent_exact_reference_provenance=prov,
                    evaluated_applicability_context=ctx_short,
                    solver_residual_classification=cls_s,
                    allow_synthetic_exact_reference_fixture=True,
                )
                self._assert_not_certified(rec)
                self.assertEqual(rec.qualification_status, "UNQUALIFIED_UNVERIFIED_REFERENCE_APPLICABILITY")
                self.assertEqual(rec.total_reference_comparison_error_n, eps)
                self.assertEqual(rec.diagnostic_finest_envelope_n, eps)
                self.assertEqual(
                    rec.error_estimate_classification,
                    "PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND",
                )
                self.assertIn("PARTIAL OBSERVED DIAGNOSTIC ONLY", rec.notes)

        # 2. Short all-zero typed applicability tuple -> MUST remain unknown/null (never fabricate 0.0!)
        ctx4_z = _make_r17_sym_ctx(hs=hs4, vals=v4, res=r4_z)
        ctx_short_z = replace(ctx4_z, per_level_solves=ctx4_z.per_level_solves[:2])
        vr_sz = verify_trusted_exact_reference(
            "symmetric_net_force_x", 0.0, prov, ctx_short_z, hs4, v4, r4_z, True
        )
        self.assertFalse(vr_sz.is_valid)
        self.assertFalse(vr_sz.per_level_residual_evidence_complete)
        self.assertIsNone(vr_sz.max_per_level_residual_n)

        rec_sz = compute_multilevel_convergence_metrics(
            hs4, v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx_short_z,
            solver_residual_classification=cls_s,
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec_sz)
        self.assertIsNone(rec_sz.total_reference_comparison_error_n)

    def test_p2_r17_f1_invalid_caller_entries_before_after_nonzero_and_both_side_maxima(self):
        """P2-R16-F1: Scan all caller residuals past invalid entries; retain exact max across caller & applicability."""
        hs4 = (0.008, 0.004, 0.002, 0.001)
        v4 = (0.0, 0.0, 0.0, 0.0)
        r4_z = (0.0, 0.0, 0.0, 0.0)
        prov = _sym_prov()
        cls_s = "CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE"
        ctx4_z = _make_r17_sym_ctx(hs=hs4, vals=v4, res=r4_z)

        # 1. Invalid caller entries BEFORE and AFTER valid nonzero residuals (5e-16, 1e-17, 1e-30 N)
        for eps in (5e-16, 1e-17, 1e-30):
            for order_label, caller_res in (
                ("none_before", (None, eps, 0.0, 0.0)),
                ("none_after", (eps, None, 0.0, 0.0)),
                ("nan_before", (float("nan"), 0.0, eps, 0.0)),
                ("neg_before", (-1.0, 0.0, 0.0, eps)),
                ("bool_before", (True, eps, 0.0, 0.0)),
            ):
                with self.subTest(caller_case=order_label, eps=eps):
                    rec = compute_multilevel_convergence_metrics(
                        hs4, v4, solver_residual_forces_n=caller_res,
                        quantity_name="symmetric_net_force_x",
                        independent_exact_reference_n=0.0,
                        independent_exact_reference_provenance=prov,
                        evaluated_applicability_context=ctx4_z,
                        solver_residual_classification=cls_s,
                        allow_synthetic_exact_reference_fixture=True,
                    )
                    self._assert_not_certified(rec)
                    self.assertFalse(rec.solver_residual_evidence_valid)
                    self.assertEqual(rec.qualification_status, "UNQUALIFIED_INVALID_SOLVER_RESIDUAL_EVIDENCE")
                    self.assertEqual(rec.total_reference_comparison_error_n, eps)
                    self.assertEqual(rec.diagnostic_finest_envelope_n, eps)
                    self.assertEqual(
                        rec.error_estimate_classification,
                        "PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND",
                    )
                    self.assertIn("PARTIAL OBSERVED DIAGNOSTIC ONLY", rec.notes)

        # 2. Incomplete all-zero caller evidence -> MUST keep total_reference_comparison_error_n = None!
        rec_cz = compute_multilevel_convergence_metrics(
            hs4, v4, solver_residual_forces_n=(None, 0.0, 0.0, 0.0),
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx4_z,
            solver_residual_classification=cls_s,
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec_cz)
        self.assertFalse(rec_cz.solver_residual_evidence_valid)
        self.assertIsNone(rec_cz.total_reference_comparison_error_n)

        # 3. Valid nonzero observations on BOTH caller and applicability sides (exact maximum preserved!)
        ctx4_app_5e16 = _make_r17_sym_ctx(hs=hs4, vals=v4, res=(5e-16, 0.0, 0.0, 0.0))
        ctx4_app_1e17_short = replace(
            _make_r17_sym_ctx(hs=hs4, vals=v4, res=(1e-17, 0.0, 0.0, 0.0)),
            per_level_solves=_make_r17_sym_ctx(hs=hs4, vals=v4, res=(1e-17, 0.0, 0.0, 0.0)).per_level_solves[:2],
        )
        # 3a: Caller invalid + 1e-17 vs applicability 5e-16 -> max is 5e-16
        rec_both_app_wins = compute_multilevel_convergence_metrics(
            hs4, v4, solver_residual_forces_n=(None, 1e-17, 0.0, 0.0),
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx4_app_5e16,
            solver_residual_classification=cls_s,
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec_both_app_wins)
        self.assertEqual(rec_both_app_wins.total_reference_comparison_error_n, 5e-16)
        self.assertEqual(rec_both_app_wins.diagnostic_finest_envelope_n, 5e-16)

        # 3b: Caller invalid + 5e-16 vs short applicability 1e-17 -> max is 5e-16
        rec_both_caller_wins = compute_multilevel_convergence_metrics(
            hs4, v4, solver_residual_forces_n=(5e-16, None, 0.0, 0.0),
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx4_app_1e17_short,
            solver_residual_classification=cls_s,
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec_both_caller_wins)
        self.assertEqual(rec_both_caller_wins.total_reference_comparison_error_n, 5e-16)
        self.assertEqual(rec_both_caller_wins.diagnostic_finest_envelope_n, 5e-16)

        # 3c: Complete caller 1e-30 vs short applicability 1e-17 -> max is 1e-17
        rec_short_vs_caller = compute_multilevel_convergence_metrics(
            hs4, v4, solver_residual_forces_n=(1e-30, 0.0, 0.0, 0.0),
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx4_app_1e17_short,
            solver_residual_classification=cls_s,
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec_short_vs_caller)
        self.assertEqual(rec_short_vs_caller.total_reference_comparison_error_n, 1e-17)
        self.assertEqual(rec_short_vs_caller.diagnostic_finest_envelope_n, 1e-17)

        # 3d: Omitted caller residuals (None) with valid nonzero applicability 5e-16 -> preserves 5e-16 partial diagnostic!
        rec_none_caller_app_nz = compute_multilevel_convergence_metrics(
            hs4, v4, solver_residual_forces_n=None,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx4_app_5e16,
            solver_residual_classification=cls_s,
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec_none_caller_app_nz)
        self.assertFalse(rec_none_caller_app_nz.solver_residual_evidence_valid)
        self.assertEqual(rec_none_caller_app_nz.qualification_status, "UNQUALIFIED_MISSING_SOLVER_RESIDUAL_EVIDENCE")
        self.assertEqual(rec_none_caller_app_nz.total_reference_comparison_error_n, 5e-16)
        self.assertEqual(rec_none_caller_app_nz.diagnostic_finest_envelope_n, 5e-16)

    def test_p2_r17_f1_preserved_positive_controls_production_rejection_richardson_and_isolation(self):
        """P2-R16-F1: Preserve literal-True synthetic controls, production fail-closed, R12-R16 safeguards, Richardson & isolation."""
        prov = _sym_prov()
        cls_s = "CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE"
        self.assertEqual(TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY, {})

        # 1. Literal-True all-zero 3-, 4-, 5-level synthetic positive controls & default production rejection
        for hs, vs, rs in (
            ((0.004, 0.002, 0.001), (0.0,) * 3, (0.0,) * 3),
            ((0.008, 0.004, 0.002, 0.001), (0.0,) * 4, (0.0,) * 4),
            ((0.016, 0.008, 0.004, 0.002, 0.001), (0.0,) * 5, (0.0,) * 5),
        ):
            ctx_z = _make_r17_sym_ctx(hs=hs, vals=vs, res=rs)
            rec_ok = compute_multilevel_convergence_metrics(
                hs, vs, solver_residual_forces_n=rs,
                quantity_name="symmetric_net_force_x",
                independent_exact_reference_n=0.0,
                independent_exact_reference_provenance=prov,
                evaluated_applicability_context=ctx_z,
                solver_residual_classification=cls_s,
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
                solver_residual_classification=cls_s,
                allow_synthetic_exact_reference_fixture=False,
            )
            self._assert_not_certified(rec_prod)
            self.assertEqual(rec_prod.reference_verification_mode, "PRODUCTION_STRICT_APPLICABILITY_REGISTRY")

        # 2. Ordinary finest-triplet Richardson convergence unchanged
        hs4 = (0.008, 0.004, 0.002, 0.001)
        vals_4 = (1.0 + 100.0 * (0.008 ** 2) + 0.05, 1.0 + 100.0 * (0.004 ** 2), 1.0 + 100.0 * (0.002 ** 2), 1.0 + 100.0 * (0.001 ** 2))
        rec_r4 = compute_multilevel_convergence_metrics(hs4, vals_4, solver_residual_forces_n=(1e-12,) * 4, quantity_name="blade_force_x")
        rec_r3 = compute_multilevel_convergence_metrics(hs4[-3:], vals_4[-3:], solver_residual_forces_n=(1e-12,) * 3, quantity_name="blade_force_x")
        self.assertAlmostEqual(rec_r4.observed_order_p, 2.0, places=9)
        self.assertAlmostEqual(rec_r4.observed_order_p, rec_r3.observed_order_p, places=12)
        self.assertAlmostEqual(rec_r4.gci_error_estimate_n, rec_r3.gci_error_estimate_n, places=12)

        # 3. Downstream synthetic isolation preserved
        ctx4_z = _make_r17_sym_ctx(hs=hs4, vals=(0.0,) * 4, res=(0.0,) * 4)
        rec4_synth = compute_multilevel_convergence_metrics(
            hs4, (0.0,) * 4, solver_residual_forces_n=(0.0,) * 4,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx4_z,
            solver_residual_classification=cls_s,
            allow_synthetic_exact_reference_fixture=True,
        )
        solve_id = "fig21_101p6mm_k3_kz3_1p0x"
        p_sha = _sha256_hex("r17_prod_isolation_params")
        ev_sha = _sha256_hex("r17_prod_isolation_artifact")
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
            "evidence_source": "synthetic_r17_exact_zero_injection",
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

        # 4. Governing review round updated to P2_R16_REMEDIATION
        self.assertEqual(CURRENT_GOVERNING_REVIEW, "P2_R16_REMEDIATION")
        self.assertEqual(discover_governing_review_round(require_match=True), "P2_R16_REMEDIATION")

    def test_p2_r17_f2_artifact_verification_strict_exact_and_r10_to_r16_immutability(self):
        """P2 R17: Verify R10-R16 historical immutability, R17 artifact integrity, and strict 5e-16/1e-17/1e-30 tamper checks."""
        from scripts.run_p2_r17_full_article_study import (
            R17_EVIDENCE_PATH,
            _canonical_sha256,
            verify_historical_artifacts_immutability,
            verify_r17_evidence_artifact,
        )

        hist = verify_historical_artifacts_immutability()
        for key in ("r10", "r11", "r12", "r13", "r14", "r15", "r16"):
            self.assertEqual(hist[key]["status"], "IMMUTABLE_HISTORICAL_VERIFIED")

        self.assertTrue(R17_EVIDENCE_PATH.exists(), f"Missing committed R17 evidence artifact: {R17_EVIDENCE_PATH}")
        ver = verify_r17_evidence_artifact(R17_EVIDENCE_PATH, mode="fast_dev", check_git_provenance=True)
        self.assertTrue(ver["verified"])
        self.assertEqual(ver["gate_banner"], "FAST_DEV_VERIFICATION_NOT_FULL_REGEN: PASS")

        base_art = json.loads(R17_EVIDENCE_PATH.read_text(encoding="utf-8"))

        # Strict tamper tests: perturbing 5e-16 -> None, 1e-30 -> 0.0, and older SHA MUST ALL FAIL!
        for case_key, bad_val in (
            ("r17_short_applicability_tuple_5e16_preserved", None),
            ("r17_caller_none_before_1e30_preserved", 0.0),
            ("r17_caller_1e17_before_none_preserved", None),
        ):
            with self.subTest(tamper_case=case_key):
                tampered = copy.deepcopy(base_art)
                tampered["payload"]["exact_reference_adversarial_regression_evidence"][case_key]["total_reference_comparison_error_n"] = bad_val
                tampered["artifact_sha256"] = _canonical_sha256(tampered["payload"])
                with tempfile.TemporaryDirectory() as td:
                    tp = Path(td) / "tampered.json"
                    tp.write_text(json.dumps(tampered), encoding="utf-8")
                    with self.assertRaises(AssertionError):
                        verify_r17_evidence_artifact(tp, mode="fast_dev", check_git_provenance=False)

        tampered_sha = copy.deepcopy(base_art)
        tampered_sha["payload"]["provenance"]["scientific_code_sha"] = "e85b62bc85f3f10488cd5e3d0753f4d57f365756"
        tampered_sha["artifact_sha256"] = _canonical_sha256(tampered_sha["payload"])
        with tempfile.TemporaryDirectory() as td:
            tp_sha = Path(td) / "tampered_sha.json"
            tp_sha.write_text(json.dumps(tampered_sha), encoding="utf-8")
            with self.assertRaises(AssertionError):
                verify_r17_evidence_artifact(tp_sha, mode="fast_dev", check_git_provenance=True)


if __name__ == "__main__":
    unittest.main()
