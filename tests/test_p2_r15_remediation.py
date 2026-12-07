"""Dedicated P2 R15 adversarial TDD regression suite for ChatGPT Independent P2 R14 Finding (P2-R14-F1).

Covers every mandatory requirement of Phase 2 & Phase 3:
    1. Literal False and omitted synthetic-mode flag (fail-closed production mode).
    2. Literal True as the genuine synthetic positive control (asserting complete state).
    3. Malformed mode values: "false", "true", 1, 0, None, (1,), [], {} -> fail closed with NO contradiction.
    4. Nonzero per-level residual evidence (5e-16 N) paired with zero caller residuals, AND reverse (zero per-level
       paired with 5e-16 N caller residuals), AND machine-scale discrepancies in per-level values/spacings.
    5. Missing and incomplete solve sequences on direct verify_trusted_exact_reference(...) calls.
    6. Unrecognized, empty, malformed, proxy-only, and mode-incompatible residual classifications
       ("UNKNOWN", "", None, 123, proxy, production-classification-in-synthetic-mode, etc.).
    7. Synthetic exact-zero records supplied to production uncertainty qualification & downstream aggregators.
    8. Original 5e-13 N R13 counterexample (both raw and with genuine symmetric context).
    9. Forged symmetry and voltage applicability, finite 3D vs 1D reference applicability, nonzero ref uncertainty/residual/bias.
    10. Historical R10-R14 evidence artifact immutability and R15 artifact verification with strict zero/nonzero assertions.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math
import tempfile
import unittest
from pathlib import Path

from exodus_conforming_3d import (
    CERTIFIED_PRODUCTION_RESIDUAL_BOUND_CLASSIFICATIONS,
    CERTIFIED_SYNTHETIC_RESIDUAL_BOUND_CLASSIFICATIONS,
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
    NumericalQualificationProvenance,
    discover_governing_review_round,
    evaluate_physical_scale_discrimination_gate,
)
from exodus_patent_geometry import EPSILON_0


def _sha256_hex(tag: str) -> str:
    return hashlib.sha256(tag.encode("utf-8")).hexdigest()


def _make_r15_sym_ctx(
    hs=(0.004, 0.002, 0.001),
    vals=(0.0, 0.0, 0.0),
    res=(0.0, 0.0, 0.0),
    quantity_name="symmetric_net_force_x",
    certified_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
    solver_force_error_is_certified_bound=True,
    physical_geometry=None,
    dimensionality_and_idealization="EXACT_ODD_INVERSION_SYMMETRIC_3D_BVP",
    excitation_voltage_v=25000.0,
    boundary_condition_summary="dirichlet_symmetric_odd_inversion",
    force_component="x",
    sign_convention="odd_inversion_net_force_x_antisymmetric_under_x_to_minus_x",
) -> EvaluatedReferenceApplicabilityContext:
    cfg_sha = _sha256_hex("r15_synthetic_sym_cfg_v1")
    geom = (
        dict(physical_geometry)
        if physical_geometry is not None
        else {
            "electrode_x_positions_m": (-0.01, 0.01),
            "electrode_voltages_v": (-excitation_voltage_v, excitation_voltage_v),
            "blade_symmetry_max_asymmetry_m": 0.0,
            "boundary_symmetry_max_asymmetry_m": 0.0,
            "dielectric_symmetry_max_asymmetry_m": 0.0,
            "is_finite_3d_asymmetric_article": False,
        }
    )
    levels = tuple(
        PerLevelSolveEvidence(f"r15_sym_lvl_{i+1}", float(h), float(v), float(r), cfg_sha)
        for i, (h, v, r) in enumerate(zip(hs, vals, res))
    )
    base = EvaluatedReferenceApplicabilityContext(
        configuration_id="r15_synthetic_odd_inversion_3d_bvp",
        configuration_sha256=cfg_sha,
        dimensionality_and_idealization=dimensionality_and_idealization,
        physical_geometry=geom,
        excitation_voltage_v=excitation_voltage_v,
        boundary_condition_summary=boundary_condition_summary,
        quantity_name=quantity_name,
        force_component=force_component,
        sign_convention=sign_convention,
        per_level_solves=levels,
        solver_force_error_is_certified_bound=solver_force_error_is_certified_bound,
        certified_residual_classification=certified_residual_classification,
    )
    return EvaluatedReferenceApplicabilityContext(
        **{**base.__dict__, "applicability_evidence_sha256": compute_canonical_reference_applicability_sha256(base)}
    )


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


class ExodusP2R15RemediationTests(unittest.TestCase):
    """Adversarial regression suite for P2-R14-F1 strict exact-reference certification contract."""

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

    def test_p2_r15_f1_strict_boolean_mode_decision_and_no_truthiness_contradiction(self):
        """P2-R14-F1: Only literal bool True activates synthetic mode; malformed truthy/falsy values fail closed."""
        hs = (0.004, 0.002, 0.001)
        zeros = (0.0, 0.0, 0.0)
        ctx = _make_r15_sym_ctx(hs=hs, vals=zeros, res=zeros)
        prov = _sym_prov()

        self.assertEqual(TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY, {})

        # 1. Omitted flag and literal False -> fail-closed PRODUCTION_STRICT_APPLICABILITY_REGISTRY
        for label, extra_kwargs in (
            ("omitted", {}),
            ("literal_false", {"allow_synthetic_exact_reference_fixture": False}),
        ):
            with self.subTest(case=label):
                rec = compute_multilevel_convergence_metrics(
                    hs, zeros, solver_residual_forces_n=zeros,
                    quantity_name="symmetric_net_force_x",
                    independent_exact_reference_n=0.0,
                    independent_exact_reference_provenance=prov,
                    evaluated_applicability_context=ctx,
                    solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
                    **extra_kwargs,
                )
                self._assert_not_certified(rec)
                self.assertEqual(rec.reference_verification_mode, "PRODUCTION_STRICT_APPLICABILITY_REGISTRY")
                self.assertEqual(
                    rec.qualification_status,
                    "UNQUALIFIED_PRODUCTION_EXACT_REFERENCE_UNAVAILABLE_DIAGNOSTIC_ONLY",
                )

        # 2. Malformed non-bool mode values ("false", "true", 1, 0, None, (1,), [], {}) -> FAIL CLOSED!
        for bad_flag in ("false", "true", 1, 0, None, (1,), [], {}):
            with self.subTest(bad_flag=bad_flag):
                rec = compute_multilevel_convergence_metrics(
                    hs, zeros, solver_residual_forces_n=zeros,
                    quantity_name="symmetric_net_force_x",
                    independent_exact_reference_n=0.0,
                    independent_exact_reference_provenance=prov,
                    evaluated_applicability_context=ctx,
                    solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
                    allow_synthetic_exact_reference_fixture=bad_flag,
                )
                self._assert_not_certified(rec)
                self.assertEqual(rec.reference_verification_mode, "INVALID_VERIFICATION_MODE_REJECTED")
                self.assertEqual(rec.qualification_status, "UNQUALIFIED_INVALID_VERIFICATION_MODE")

                # Direct verifier must agree identically!
                vres = verify_trusted_exact_reference(
                    quantity_name="symmetric_net_force_x",
                    supplied_reference_n=0.0,
                    raw_provenance=prov,
                    evaluated_applicability_context=ctx,
                    grid_spacings_m=hs,
                    values_n=zeros,
                    solver_residual_forces_n=zeros,
                    allow_synthetic_exact_reference_fixture=bad_flag,
                )
                self.assertFalse(vres.is_valid)
                self.assertFalse(vres.is_applicability_verified)
                self.assertFalse(vres.is_production_certified)
                self.assertEqual(vres.verification_mode, "INVALID_VERIFICATION_MODE_REJECTED")
                self.assertEqual(vres.reject_reason, "malformed_non_boolean_synthetic_fixture_flag")

        # 3. Literal True -> genuine synthetic positive control with complete certified synthetic state!
        rec_true = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertTrue(rec_true.is_validated_bound)
        self.assertTrue(rec_true.is_asymptotic_qualified)
        self.assertTrue(rec_true.is_synthetic_fixture_record)
        self.assertEqual(rec_true.gci_error_estimate_n, 0.0)
        self.assertEqual(rec_true.extrapolated_value_n, 0.0)
        self.assertEqual(rec_true.derived_reference_n, 0.0)
        self.assertEqual(rec_true.observed_bias_vs_reference_n, 0.0)
        self.assertEqual(rec_true.supplied_vs_derived_discrepancy_n, 0.0)
        self.assertEqual(rec_true.total_reference_comparison_error_n, 0.0)
        self.assertEqual(rec_true.reference_verification_mode, "SYNTHETIC_UNIT_TEST_FIXTURE_ONLY")
        self.assertEqual(rec_true.qualification_status, "SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED")
        self.assertIn("SYNTHETIC_UNIT_TEST_FIXTURE_ONLY", rec_true.error_estimate_classification)

    def test_p2_r15_f1_per_level_zero_nonzero_parity_missing_sequences_and_positive_classification_allowlist(self):
        """P2-R14-F1: Exact zero/nonzero per-level residual parity, complete solve sequences, positive allowlist."""
        hs = (0.004, 0.002, 0.001)
        zeros = (0.0, 0.0, 0.0)
        prov = _sym_prov()

        # 1. Nonzero per-level residual evidence (5e-16 N) paired with all-zero caller residuals -> MUST REJECT!
        ctx_5e16 = _make_r15_sym_ctx(hs=hs, vals=zeros, res=(5e-16, 5e-16, 5e-16))
        rec_per_level_nonzero = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx_5e16,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec_per_level_nonzero)
        self.assertEqual(rec_per_level_nonzero.qualification_status, "UNQUALIFIED_UNVERIFIED_REFERENCE_APPLICABILITY")
        self.assertGreaterEqual(rec_per_level_nonzero.total_reference_comparison_error_n, 5e-16)

        # 2. Reverse: zero per-level residual evidence paired with 5e-16 N caller residuals -> MUST REJECT!
        ctx_zero = _make_r15_sym_ctx(hs=hs, vals=zeros, res=zeros)
        rec_caller_nonzero = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=(5e-16, 5e-16, 5e-16),
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx_zero,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec_caller_nonzero)
        self.assertEqual(rec_caller_nonzero.qualification_status, "UNQUALIFIED_UNVERIFIED_REFERENCE_APPLICABILITY")

        # 3. Machine-scale discrepancy (5e-16 N) in per-level evaluated_value_n vs caller 0.0 -> MUST REJECT!
        ctx_val_5e16 = _make_r15_sym_ctx(hs=hs, vals=(5e-16, 5e-16, 5e-16), res=zeros)
        rec_val_mismatch = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx_val_5e16,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec_val_mismatch)
        self.assertEqual(rec_val_mismatch.qualification_status, "UNQUALIFIED_UNVERIFIED_REFERENCE_APPLICABILITY")

        # 4. Direct verify_trusted_exact_reference with missing or partial solve sequences -> MUST FAIL CLOSED!
        for desc, g_arg, v_arg, r_arg in (
            ("all_none", None, None, None),
            ("missing_res", hs, zeros, None),
            ("missing_vals", hs, None, zeros),
            ("missing_spacings", None, zeros, zeros),
            ("short_seq", (0.004, 0.002), (0.0, 0.0), (0.0, 0.0)),
        ):
            with self.subTest(direct_case=desc):
                vr = verify_trusted_exact_reference(
                    quantity_name="symmetric_net_force_x",
                    supplied_reference_n=0.0,
                    raw_provenance=prov,
                    evaluated_applicability_context=ctx_zero,
                    grid_spacings_m=g_arg,
                    values_n=v_arg,
                    solver_residual_forces_n=r_arg,
                    allow_synthetic_exact_reference_fixture=True,
                )
                self.assertFalse(vr.is_valid)
                self.assertFalse(vr.is_applicability_verified)
                self.assertIsNotNone(vr.reject_reason)

        # 5. Positive allowlist for certified residual classifications (reject UNKNOWN, "", None, proxy, mode-mismatch!)
        self.assertIn("CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE", CERTIFIED_SYNTHETIC_RESIDUAL_BOUND_CLASSIFICATIONS)
        self.assertIn("CERTIFIED_A_POSTERIORI_FORCE_ERROR_BOUND_PRODUCTION", CERTIFIED_PRODUCTION_RESIDUAL_BOUND_CLASSIFICATIONS)
        for bad_cls in (
            "UNKNOWN",
            "",
            "   ",
            None,
            123,
            "ARBITRARY_STRING",
            "ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND",
            "CERTIFIED_A_POSTERIORI_FORCE_ERROR_BOUND_PRODUCTION",  # Production class incompatible with synthetic mode!
        ):
            with self.subTest(bad_cls=bad_cls):
                rec_cls = compute_multilevel_convergence_metrics(
                    hs, zeros, solver_residual_forces_n=zeros,
                    quantity_name="symmetric_net_force_x",
                    independent_exact_reference_n=0.0,
                    independent_exact_reference_provenance=prov,
                    evaluated_applicability_context=ctx_zero,
                    solver_residual_classification=bad_cls,
                    allow_synthetic_exact_reference_fixture=True,
                )
                self._assert_not_certified(rec_cls)
                expected_status = (
                    "UNQUALIFIED_ALGEBRAIC_RESIDUAL_PROXY_NOT_CERTIFIED_BOUND"
                    if bad_cls == "ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND"
                    else "UNQUALIFIED_UNRECOGNIZED_OR_UNBOUND_RESIDUAL_CLASSIFICATION"
                )
                self.assertEqual(rec_cls.qualification_status, expected_status)

        # 6. Context certified_residual_classification mismatch vs caller solver_residual_classification -> MUST REJECT!
        ctx_no_cls = _make_r15_sym_ctx(hs=hs, vals=zeros, res=zeros, certified_residual_classification=None)
        rec_unbound_cls = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx_no_cls,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec_unbound_cls)
        self.assertEqual(rec_unbound_cls.qualification_status, "UNQUALIFIED_UNRECOGNIZED_OR_UNBOUND_RESIDUAL_CLASSIFICATION")

    def test_p2_r15_f1_downstream_production_isolation_and_preserved_r13_r14_negatives(self):
        """P2-R14-F1: Synthetic records cannot qualify production gate; R13 5e-13 N & forged/3D/1D negatives preserved."""
        hs = (0.004, 0.002, 0.001)
        zeros = (0.0, 0.0, 0.0)
        ctx_zero = _make_r15_sym_ctx(hs=hs, vals=zeros, res=zeros)
        prov_zero = _sym_prov()

        # 1. Synthetic record fed into production discrimination gate -> MUST FAIL CLOSED!
        rec_synth = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov_zero,
            evaluated_applicability_context=ctx_zero,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertTrue(rec_synth.is_synthetic_fixture_record)
        solve_id = "fig21_101p6mm_k3_kz3_1p0x"
        p_sha = _sha256_hex("r15_prod_isolation_params")
        ev_sha = _sha256_hex("r15_prod_isolation_artifact")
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
            "num_levels": 3,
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
            "evidence_source": "synthetic_exact_zero_record_injection",
            "evidence_artifact_sha256": ev_sha,
            "qualification_scope": "production",
            "per_body_records": {"symmetric_net_force_x": rec_synth.__dict__},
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

        # 2. Original R13 5e-13 N counterexample preserved!
        vals_5e13 = (5e-13, 5e-13, 5e-13)
        ctx_5e13 = _make_r15_sym_ctx(hs=hs, vals=vals_5e13, res=zeros)
        rec_5e13 = compute_multilevel_convergence_metrics(
            hs, vals_5e13, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=5e-13,
            independent_exact_reference_provenance=_sym_prov(ref_val=5e-13),
            evaluated_applicability_context=ctx_5e13,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec_5e13)
        self.assertEqual(rec_5e13.derived_reference_n, 0.0)
        self.assertEqual(rec_5e13.observed_bias_vs_reference_n, 5e-13)
        self.assertEqual(rec_5e13.supplied_vs_derived_discrepancy_n, 5e-13)

        # 3. Governing review round updated to P2_R14_REMEDIATION
        self.assertEqual(CURRENT_GOVERNING_REVIEW, "P2_R14_REMEDIATION")
        self.assertEqual(discover_governing_review_round(require_match=True), "P2_R14_REMEDIATION")

    def test_p2_r15_f2_artifact_verification_strict_zero_nonzero_and_r10_to_r14_immutability(self):
        """P2 R15: Verify R10-R14 historical immutability, R15 artifact integrity, and strict zero/nonzero tamper checks."""
        from scripts.run_p2_r15_full_article_study import (
            R15_EVIDENCE_PATH,
            _canonical_sha256,
            verify_historical_artifacts_immutability,
            verify_r15_evidence_artifact,
        )

        hist = verify_historical_artifacts_immutability()
        for key in ("r10", "r11", "r12", "r13", "r14"):
            self.assertEqual(hist[key]["status"], "IMMUTABLE_HISTORICAL_VERIFIED")

        self.assertTrue(R15_EVIDENCE_PATH.exists(), f"Missing committed R15 evidence artifact: {R15_EVIDENCE_PATH}")
        ver = verify_r15_evidence_artifact(R15_EVIDENCE_PATH, mode="fast_dev", check_git_provenance=True)
        self.assertTrue(ver["verified"])
        self.assertEqual(ver["gate_banner"], "FAST_DEV_VERIFICATION_NOT_FULL_REGEN: PASS")

        base_art = json.loads(R15_EVIDENCE_PATH.read_text(encoding="utf-8"))
        adv = base_art["payload"]["exact_reference_adversarial_regression_evidence"]
        self.assertFalse(adv["malformed_flag_string_false"]["is_validated_bound"])
        self.assertEqual(adv["malformed_flag_string_false"]["reference_verification_mode"], "INVALID_VERIFICATION_MODE_REJECTED")
        self.assertFalse(adv["malformed_flag_int_1"]["is_validated_bound"])
        self.assertFalse(adv["per_level_residual_5e16_vs_caller_zero"]["is_validated_bound"])
        self.assertFalse(adv["unrecognized_classification_unknown"]["is_validated_bound"])
        self.assertFalse(adv["direct_verifier_missing_sequences"]["is_valid"])
        self.assertFalse(adv["production_default_mode_on_genuine_context"]["is_validated_bound"])
        self.assertTrue(adv["synthetic_fixture_opt_in_on_genuine_context"]["is_validated_bound"])
        self.assertTrue(adv["synthetic_fixture_opt_in_on_genuine_context"]["is_synthetic_fixture_record"])

        def _write_rehashed(tmp_path: Path, mutated_payload: dict) -> Path:
            art = {"artifact_sha256": _canonical_sha256(mutated_payload), "payload": mutated_payload}
            tmp_path.write_text(json.dumps(art, indent=2, allow_nan=False) + "\n", encoding="utf-8")
            return tmp_path

        with tempfile.TemporaryDirectory() as tmpd:
            td = Path(tmpd)
            # Tamper 1: Substitute R14 scientific_code_sha -> MUST FAIL!
            p1 = copy.deepcopy(base_art["payload"])
            p1["provenance"]["scientific_code_sha"] = "4afe364725be3e0424694c65870676716c002e65"
            with self.assertRaises(AssertionError):
                verify_r15_evidence_artifact(_write_rehashed(td / "t1.json", p1), mode="semantic_only", check_git_provenance=True)

            # Tamper 2: Perturb certification-critical 0.0 -> 5e-16 in adversarial evidence -> MUST FAIL strict zero/nonzero check!
            p2 = copy.deepcopy(base_art["payload"])
            p2["exact_reference_adversarial_regression_evidence"]["per_level_residual_5e16_vs_caller_zero"]["total_reference_comparison_error_n"] = 0.0
            with self.assertRaises(AssertionError):
                verify_r15_evidence_artifact(_write_rehashed(td / "t2.json", p2), mode="semantic_only", check_git_provenance=True)


if __name__ == "__main__":
    unittest.main()
