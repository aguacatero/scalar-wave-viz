"""Dedicated P2 R16 adversarial TDD regression suite for ChatGPT Independent P2 R15 Finding (P2-R15-F1).

Covers every mandatory requirement of Phase 3:
    1. Four-level matching residual sequences with nonzero residual exclusively at the coarsest level.
    2. Five-level sequences with nonzero residual exclusively outside the finest triplet.
    3. Nonzero earlier-level applicability residual versus zero caller residual.
    4. Reverse earlier-level mismatch (zero applicability residual vs nonzero caller residual).
    5. Sub-femto-Newton nonzero residuals (e.g., 1e-17 N, 1e-30 N) and incomplete/invalid residual evidence.
    6. All-zero four-level and five-level synthetic positive controls (literal True only).
    7. Default production-strict rejection (omitted & literal False) and malformed mode rejection.
    8. Malformed per_level_solves containers and entries validated before canonicalization (zero AttributeError).
    9. Preservation of R15 three-level regressions and unchanged ordinary finest-triplet Richardson math.
    10. Preservation of R13 canonical reference bias protections, downstream synthetic isolation,
        historical R10-R15 immutability, and strict R16 exact adversarial artifact verification.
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


def _make_r16_sym_ctx(
    hs=(0.008, 0.004, 0.002, 0.001),
    vals=(0.0, 0.0, 0.0, 0.0),
    res=(0.0, 0.0, 0.0, 0.0),
    quantity_name="symmetric_net_force_x",
    certified_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
    solver_force_error_is_certified_bound=True,
) -> EvaluatedReferenceApplicabilityContext:
    cfg_sha = _sha256_hex("r16_synthetic_sym_cfg_v1")
    geom = {
        "electrode_x_positions_m": (-0.01, 0.01),
        "electrode_voltages_v": (-25000.0, 25000.0),
        "blade_symmetry_max_asymmetry_m": 0.0,
        "boundary_symmetry_max_asymmetry_m": 0.0,
        "dielectric_symmetry_max_asymmetry_m": 0.0,
        "is_finite_3d_asymmetric_article": False,
    }
    levels = tuple(
        PerLevelSolveEvidence(f"r16_sym_lvl_{i+1}", float(h), float(v), float(r), cfg_sha)
        for i, (h, v, r) in enumerate(zip(hs, vals, res))
    )
    base = EvaluatedReferenceApplicabilityContext(
        configuration_id="r16_synthetic_odd_inversion_3d_bvp",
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


class ExodusP2R16RemediationTests(unittest.TestCase):
    """Adversarial TDD regression suite for P2-R15-F1 complete all-level residual accounting."""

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

    def test_p2_r16_f1_four_and_five_level_earlier_residual_and_sub_femtonewton_cases(self):
        """P2-R15-F1: Nonzero residuals on earlier levels (4- & 5-level, matching/mismatching/sub-fN) NEVER drop."""
        prov = _sym_prov()
        cls_synth = "CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE"

        # 1. Exact canonical R15 reproducer: 4-level matching sequences, coarsest residual = 5e-16 N
        hs4 = (0.008, 0.004, 0.002, 0.001)
        v4 = (0.0, 0.0, 0.0, 0.0)
        r4_nz = (5e-16, 0.0, 0.0, 0.0)
        r4_z = (0.0, 0.0, 0.0, 0.0)
        ctx4_nz = _make_r16_sym_ctx(hs=hs4, vals=v4, res=r4_nz)
        ctx4_z = _make_r16_sym_ctx(hs=hs4, vals=v4, res=r4_z)

        vr4_match = verify_trusted_exact_reference(
            "symmetric_net_force_x", 0.0, prov, ctx4_nz, hs4, v4, r4_nz, True
        )
        self.assertTrue(vr4_match.is_valid)
        self.assertEqual(vr4_match.max_per_level_residual_n, 5e-16)

        rec4_match = compute_multilevel_convergence_metrics(
            hs4, v4, solver_residual_forces_n=r4_nz,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx4_nz,
            solver_residual_classification=cls_synth,
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec4_match)
        self.assertEqual(rec4_match.qualification_status, "MACHINE_SCALE_NONZERO_BIAS_OR_RESIDUAL_NOT_EXACT_ZERO")
        self.assertEqual(rec4_match.total_reference_comparison_error_n, 5e-16)
        self.assertEqual(rec4_match.diagnostic_finest_envelope_n, 5e-16)
        self.assertIn("5.000e-16", rec4_match.notes)
        self.assertNotIn("solver_res=0.000e+00", rec4_match.notes)

        # 2. Five-level sequences with nonzero residual exclusively outside finest triplet (level 0, level 1, and both)
        hs5 = (0.016, 0.008, 0.004, 0.002, 0.001)
        v5 = (0.0, 0.0, 0.0, 0.0, 0.0)
        r5_z = (0.0, 0.0, 0.0, 0.0, 0.0)
        for label, r5_case, expected_max in (
            ("lvl0_only_5e16", (5e-16, 0.0, 0.0, 0.0, 0.0), 5e-16),
            ("lvl1_only_5e16", (0.0, 5e-16, 0.0, 0.0, 0.0), 5e-16),
            ("lvl0_1e17_lvl1_5e16", (1e-17, 5e-16, 0.0, 0.0, 0.0), 5e-16),
            ("lvl0_sub_fN_1e17", (1e-17, 0.0, 0.0, 0.0, 0.0), 1e-17),
            ("lvl1_sub_fN_1e30", (0.0, 1e-30, 0.0, 0.0, 0.0), 1e-30),
        ):
            with self.subTest(five_level_case=label):
                ctx5 = _make_r16_sym_ctx(hs=hs5, vals=v5, res=r5_case)
                vr5 = verify_trusted_exact_reference(
                    "symmetric_net_force_x", 0.0, prov, ctx5, hs5, v5, r5_case, True
                )
                self.assertTrue(vr5.is_valid)
                self.assertEqual(vr5.max_per_level_residual_n, expected_max)
                rec5 = compute_multilevel_convergence_metrics(
                    hs5, v5, solver_residual_forces_n=r5_case,
                    quantity_name="symmetric_net_force_x",
                    independent_exact_reference_n=0.0,
                    independent_exact_reference_provenance=prov,
                    evaluated_applicability_context=ctx5,
                    solver_residual_classification=cls_synth,
                    allow_synthetic_exact_reference_fixture=True,
                )
                self._assert_not_certified(rec5)
                self.assertEqual(rec5.qualification_status, "MACHINE_SCALE_NONZERO_BIAS_OR_RESIDUAL_NOT_EXACT_ZERO")
                self.assertEqual(rec5.total_reference_comparison_error_n, expected_max)

        # 3. Sub-femto-Newton residual on 4-level matching sequence
        r4_subfn = (1e-17, 0.0, 0.0, 0.0)
        ctx4_subfn = _make_r16_sym_ctx(hs=hs4, vals=v4, res=r4_subfn)
        rec4_subfn = compute_multilevel_convergence_metrics(
            hs4, v4, solver_residual_forces_n=r4_subfn,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx4_subfn,
            solver_residual_classification=cls_synth,
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec4_subfn)
        self.assertEqual(rec4_subfn.total_reference_comparison_error_n, 1e-17)

        # 4. Earlier-level mismatch: nonzero applicability residual vs zero caller residual (4-level & 5-level)
        vr4_app_nz = verify_trusted_exact_reference(
            "symmetric_net_force_x", 0.0, prov, ctx4_nz, hs4, v4, r4_z, True
        )
        self.assertFalse(vr4_app_nz.is_valid)
        self.assertEqual(vr4_app_nz.reject_reason, "per_level_solve_evidence_contradicts_evaluated_series:0")
        self.assertEqual(vr4_app_nz.max_per_level_residual_n, 5e-16)

        rec4_app_nz = compute_multilevel_convergence_metrics(
            hs4, v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx4_nz,
            solver_residual_classification=cls_synth,
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec4_app_nz)
        self.assertEqual(rec4_app_nz.qualification_status, "UNQUALIFIED_UNVERIFIED_REFERENCE_APPLICABILITY")
        self.assertEqual(rec4_app_nz.total_reference_comparison_error_n, 5e-16)
        self.assertEqual(rec4_app_nz.diagnostic_finest_envelope_n, 5e-16)

        # 5. Reverse earlier-level mismatch: zero applicability residual vs nonzero caller residual (4-level & 5-level)
        vr4_caller_nz = verify_trusted_exact_reference(
            "symmetric_net_force_x", 0.0, prov, ctx4_z, hs4, v4, r4_nz, True
        )
        self.assertFalse(vr4_caller_nz.is_valid)
        self.assertEqual(vr4_caller_nz.reject_reason, "per_level_solve_evidence_contradicts_evaluated_series:0")
        self.assertEqual(vr4_caller_nz.max_per_level_residual_n, 0.0)

        rec4_caller_nz = compute_multilevel_convergence_metrics(
            hs4, v4, solver_residual_forces_n=r4_nz,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx4_z,
            solver_residual_classification=cls_synth,
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec4_caller_nz)
        self.assertEqual(rec4_caller_nz.qualification_status, "UNQUALIFIED_UNVERIFIED_REFERENCE_APPLICABILITY")
        self.assertEqual(rec4_caller_nz.total_reference_comparison_error_n, 5e-16)
        self.assertEqual(rec4_caller_nz.diagnostic_finest_envelope_n, 5e-16)

        ctx5_z = _make_r16_sym_ctx(hs=hs5, vals=v5, res=r5_z)
        rec5_caller_nz = compute_multilevel_convergence_metrics(
            hs5, v5, solver_residual_forces_n=(0.0, 1e-17, 0.0, 0.0, 0.0),
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx5_z,
            solver_residual_classification=cls_synth,
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec5_caller_nz)
        self.assertEqual(rec5_caller_nz.total_reference_comparison_error_n, 1e-17)

    def test_p2_r16_f1_all_zero_positive_controls_production_rejection_and_malformed_per_level_solves(self):
        """P2-R15-F1: All-zero 4/5-level synthetic controls, default production fail-closed, malformed per_level_solves."""
        prov = _sym_prov()
        cls_synth = "CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE"
        self.assertEqual(TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY, {})

        # 1. All-zero 4-level and 5-level synthetic positive controls & default production-strict rejection
        for n_lvl, hs, vs, rs in (
            (4, (0.008, 0.004, 0.002, 0.001), (0.0,) * 4, (0.0,) * 4),
            (5, (0.016, 0.008, 0.004, 0.002, 0.001), (0.0,) * 5, (0.0,) * 5),
        ):
            ctx_z = _make_r16_sym_ctx(hs=hs, vals=vs, res=rs)
            with self.subTest(all_zero_levels=n_lvl):
                # Synthetic opt-in literal True -> PASS
                rec_ok = compute_multilevel_convergence_metrics(
                    hs, vs, solver_residual_forces_n=rs,
                    quantity_name="symmetric_net_force_x",
                    independent_exact_reference_n=0.0,
                    independent_exact_reference_provenance=prov,
                    evaluated_applicability_context=ctx_z,
                    solver_residual_classification=cls_synth,
                    allow_synthetic_exact_reference_fixture=True,
                )
                self.assertTrue(rec_ok.is_validated_bound)
                self.assertTrue(rec_ok.is_asymptotic_qualified)
                self.assertTrue(rec_ok.is_synthetic_fixture_record)
                self.assertEqual(rec_ok.gci_error_estimate_n, 0.0)
                self.assertEqual(rec_ok.total_reference_comparison_error_n, 0.0)
                self.assertEqual(rec_ok.qualification_status, "SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED")

                # Default production-strict (omitted & literal False) -> FAIL CLOSED
                for mode_label, extra in (("omitted", {}), ("literal_false", {"allow_synthetic_exact_reference_fixture": False})):
                    rec_prod = compute_multilevel_convergence_metrics(
                        hs, vs, solver_residual_forces_n=rs,
                        quantity_name="symmetric_net_force_x",
                        independent_exact_reference_n=0.0,
                        independent_exact_reference_provenance=prov,
                        evaluated_applicability_context=ctx_z,
                        solver_residual_classification=cls_synth,
                        **extra,
                    )
                    self._assert_not_certified(rec_prod)
                    self.assertEqual(rec_prod.reference_verification_mode, "PRODUCTION_STRICT_APPLICABILITY_REGISTRY")
                    self.assertEqual(
                        rec_prod.qualification_status,
                        "UNQUALIFIED_PRODUCTION_EXACT_REFERENCE_UNAVAILABLE_DIAGNOSTIC_ONLY",
                    )

        # 2. Malformed per_level_solves containers and entries -> NEVER AttributeError, ALWAYS fail closed, NEVER fabricate 0.0!
        hs4 = (0.008, 0.004, 0.002, 0.001)
        v4 = (0.0, 0.0, 0.0, 0.0)
        r4_z = (0.0, 0.0, 0.0, 0.0)
        ctx4_base = _make_r16_sym_ctx(hs=hs4, vals=v4, res=r4_z)

        malformed_cases = (
            ("none_container", None),
            ("string_container", "not_a_tuple"),
            ("int_container", 12345),
            ("list_container", list(ctx4_base.per_level_solves)),
            ("string_entries", ("bad0", "bad1", "bad2", "bad3")),
            ("dict_entries", ({"solve_id": "a"}, {"solve_id": "b"}, {"solve_id": "c"}, {"solve_id": "d"})),
            ("none_entries", (None, None, None, None)),
            ("mixed_valid_and_bad_entry", (ctx4_base.per_level_solves[0], "bad1", ctx4_base.per_level_solves[2], ctx4_base.per_level_solves[3])),
            ("too_short_tuple", ctx4_base.per_level_solves[:2]),
        )
        for label, bad_solves in malformed_cases:
            with self.subTest(malformed_per_level=label):
                bad_ctx = replace(ctx4_base, per_level_solves=bad_solves)
                # Direct canonicalizer must raise TypeError/ValueError, NEVER AttributeError!
                if label != "too_short_tuple":
                    with self.assertRaises((TypeError, ValueError)):
                        compute_canonical_reference_applicability_sha256(bad_ctx)

                # Verifier must fail closed cleanly with NO AttributeError and NO fabricated 0.0 residual!
                vr = verify_trusted_exact_reference(
                    "symmetric_net_force_x", 0.0, prov, bad_ctx, hs4, v4, r4_z, True
                )
                self.assertFalse(vr.is_valid)
                self.assertFalse(vr.is_applicability_verified)
                self.assertIsNotNone(vr.reject_reason)
                self.assertIsNone(vr.max_per_level_residual_n)

                # Metrics must fail closed cleanly and NOT fabricate total_reference_comparison_error_n == 0.0!
                rec = compute_multilevel_convergence_metrics(
                    hs4, v4, solver_residual_forces_n=r4_z,
                    quantity_name="symmetric_net_force_x",
                    independent_exact_reference_n=0.0,
                    independent_exact_reference_provenance=prov,
                    evaluated_applicability_context=bad_ctx,
                    solver_residual_classification=cls_synth,
                    allow_synthetic_exact_reference_fixture=True,
                )
                self._assert_not_certified(rec)
                self.assertIsNone(rec.total_reference_comparison_error_n)

        # 3. Incomplete/invalid residual entry with valid nonzero residual elsewhere preserves the nonzero diagnostic!
        bad_lvl = PerLevelSolveEvidence("bad_neg_res", 0.002, 0.0, -1.0, ctx4_base.configuration_sha256)
        nz_lvl = PerLevelSolveEvidence("nz_lvl0", 0.008, 0.0, 5e-16, ctx4_base.configuration_sha256)
        mixed_solves = (nz_lvl, ctx4_base.per_level_solves[1], bad_lvl, ctx4_base.per_level_solves[3])
        mixed_ctx_raw = replace(ctx4_base, per_level_solves=mixed_solves)
        mixed_ctx = replace(
            mixed_ctx_raw,
            applicability_evidence_sha256=compute_canonical_reference_applicability_sha256(mixed_ctx_raw),
        )
        vr_mixed = verify_trusted_exact_reference(
            "symmetric_net_force_x", 0.0, prov, mixed_ctx, hs4, v4, r4_z, True
        )
        self.assertFalse(vr_mixed.is_valid)
        self.assertEqual(vr_mixed.max_per_level_residual_n, 5e-16)
        rec_mixed = compute_multilevel_convergence_metrics(
            hs4, v4, solver_residual_forces_n=r4_z,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=mixed_ctx,
            solver_residual_classification=cls_synth,
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec_mixed)
        self.assertEqual(rec_mixed.total_reference_comparison_error_n, 5e-16)

    def test_p2_r16_f1_preserved_richardson_math_r13_bias_r15_three_level_and_downstream_isolation(self):
        """P2-R15-F1: Preserve ordinary finest-triplet Richardson math, R13 bias, R15 3-level & downstream isolation."""
        # 1. Ordinary 4-level converging sequence: finest-triplet Richardson p_obs & GCI unchanged!
        hs4 = (0.008, 0.004, 0.002, 0.001)
        # f(h) = 1.0 + 100.0 * h^2 -> exact p = 2.0 on finest triplet regardless of coarsest level perturbation
        vals_4 = (1.0 + 100.0 * (0.008 ** 2) + 0.05, 1.0 + 100.0 * (0.004 ** 2), 1.0 + 100.0 * (0.002 ** 2), 1.0 + 100.0 * (0.001 ** 2))
        rec_rich_4 = compute_multilevel_convergence_metrics(
            hs4, vals_4, solver_residual_forces_n=(1e-12, 1e-12, 1e-12, 1e-12),
            quantity_name="blade_force_x",
        )
        rec_rich_3 = compute_multilevel_convergence_metrics(
            hs4[-3:], vals_4[-3:], solver_residual_forces_n=(1e-12, 1e-12, 1e-12),
            quantity_name="blade_force_x",
        )
        self.assertAlmostEqual(rec_rich_4.observed_order_p, 2.0, places=9)
        self.assertAlmostEqual(rec_rich_4.observed_order_p, rec_rich_3.observed_order_p, places=12)
        self.assertAlmostEqual(rec_rich_4.gci_error_estimate_n, rec_rich_3.gci_error_estimate_n, places=12)
        self.assertAlmostEqual(rec_rich_4.extrapolated_value_n, rec_rich_3.extrapolated_value_n, places=12)

        # 2. Preserved R15 3-level regressions & R13 canonical 5e-13 N bias protection
        hs3 = (0.004, 0.002, 0.001)
        z3 = (0.0, 0.0, 0.0)
        prov = _sym_prov()
        ctx3_z = _make_r16_sym_ctx(hs=hs3, vals=z3, res=z3)
        rec_bad_flag = compute_multilevel_convergence_metrics(
            hs3, z3, solver_residual_forces_n=z3,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx3_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture="false",
        )
        self._assert_not_certified(rec_bad_flag)
        self.assertEqual(rec_bad_flag.qualification_status, "UNQUALIFIED_INVALID_VERIFICATION_MODE")

        vals_5e13 = (5e-13, 5e-13, 5e-13)
        ctx3_5e13 = _make_r16_sym_ctx(hs=hs3, vals=vals_5e13, res=z3)
        rec_5e13 = compute_multilevel_convergence_metrics(
            hs3, vals_5e13, solver_residual_forces_n=z3,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=5e-13,
            independent_exact_reference_provenance=_sym_prov(ref_val=5e-13),
            evaluated_applicability_context=ctx3_5e13,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self._assert_not_certified(rec_5e13)
        self.assertEqual(rec_5e13.derived_reference_n, 0.0)
        self.assertEqual(rec_5e13.observed_bias_vs_reference_n, 5e-13)

        # 3. Downstream production isolation on 4-level synthetic record
        ctx4_z = _make_r16_sym_ctx(hs=hs4, vals=(0.0,) * 4, res=(0.0,) * 4)
        rec4_synth = compute_multilevel_convergence_metrics(
            hs4, (0.0,) * 4, solver_residual_forces_n=(0.0,) * 4,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=prov,
            evaluated_applicability_context=ctx4_z,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertTrue(rec4_synth.is_synthetic_fixture_record)
        solve_id = "fig21_101p6mm_k3_kz3_1p0x"
        p_sha = _sha256_hex("r16_prod_isolation_params")
        ev_sha = _sha256_hex("r16_prod_isolation_artifact")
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
            "evidence_source": "synthetic_4lvl_exact_zero_injection",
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

        # 4. Governing review round updated to P2_R15_REMEDIATION
        self.assertEqual(CURRENT_GOVERNING_REVIEW, "P2_R15_REMEDIATION")
        self.assertEqual(discover_governing_review_round(require_match=True), "P2_R15_REMEDIATION")

    def test_p2_r16_f2_artifact_verification_strict_zero_nonzero_and_r10_to_r15_immutability(self):
        """P2 R16: Verify R10-R15 historical immutability, R16 artifact integrity, and strict zero/nonzero tamper checks."""
        from scripts.run_p2_r16_full_article_study import (
            R16_EVIDENCE_PATH,
            _canonical_sha256,
            verify_historical_artifacts_immutability,
            verify_r16_evidence_artifact,
        )

        hist = verify_historical_artifacts_immutability()
        for key in ("r10", "r11", "r12", "r13", "r14", "r15"):
            self.assertEqual(hist[key]["status"], "IMMUTABLE_HISTORICAL_VERIFIED")

        self.assertTrue(R16_EVIDENCE_PATH.exists(), f"Missing committed R16 evidence artifact: {R16_EVIDENCE_PATH}")
        ver = verify_r16_evidence_artifact(R16_EVIDENCE_PATH, mode="fast_dev", check_git_provenance=True)
        self.assertTrue(ver["verified"])
        self.assertEqual(ver["gate_banner"], "FAST_DEV_VERIFICATION_NOT_FULL_REGEN: PASS")

        base_art = json.loads(R16_EVIDENCE_PATH.read_text(encoding="utf-8"))

        # Strict tamper test 1: perturbing 5e-16 -> 0.0 in 4-level matching adversarial evidence MUST FAIL!
        tampered_5e16 = copy.deepcopy(base_art)
        tampered_5e16["payload"]["exact_reference_adversarial_regression_evidence"]["four_level_coarsest_residual_5e16_matching"]["total_reference_comparison_error_n"] = 0.0
        tampered_5e16["artifact_sha256"] = _canonical_sha256(tampered_5e16["payload"])
        with tempfile.TemporaryDirectory() as td:
            tp = Path(td) / "tampered_5e16.json"
            tp.write_text(json.dumps(tampered_5e16), encoding="utf-8")
            with self.assertRaises(AssertionError):
                verify_r16_evidence_artifact(tp, mode="fast_dev", check_git_provenance=False)

        # Strict tamper test 2: perturbing 1e-17 -> 0.0 in sub-femto-Newton adversarial evidence MUST FAIL!
        tampered_1e17 = copy.deepcopy(base_art)
        tampered_1e17["payload"]["exact_reference_adversarial_regression_evidence"]["four_level_sub_femtonewton_1e17_matching"]["total_reference_comparison_error_n"] = 0.0
        tampered_1e17["artifact_sha256"] = _canonical_sha256(tampered_1e17["payload"])
        with tempfile.TemporaryDirectory() as td:
            tp2 = Path(td) / "tampered_1e17.json"
            tp2.write_text(json.dumps(tampered_1e17), encoding="utf-8")
            with self.assertRaises(AssertionError):
                verify_r16_evidence_artifact(tp2, mode="fast_dev", check_git_provenance=False)

        # Strict tamper test 3: forging scientific_code_sha to older commit MUST FAIL!
        tampered_sha = copy.deepcopy(base_art)
        tampered_sha["payload"]["provenance"]["scientific_code_sha"] = "ac82633477b29d30df4ef9a36661a318fe5a17fc"
        tampered_sha["artifact_sha256"] = _canonical_sha256(tampered_sha["payload"])
        with tempfile.TemporaryDirectory() as td:
            tp3 = Path(td) / "tampered_sha.json"
            tp3.write_text(json.dumps(tampered_sha), encoding="utf-8")
            with self.assertRaises(AssertionError):
                verify_r16_evidence_artifact(tp3, mode="fast_dev", check_git_provenance=True)


if __name__ == "__main__":
    unittest.main()
