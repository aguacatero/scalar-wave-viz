"""Dedicated R12 adversarial TDD regression suite for ChatGPT Independent P2 R11 Findings (F1–F4).

Covers:
    - P2-R11-F1: Discrimination gate fail-closed context, complete solve/grid/parameter-hash binding
                 (dx, dy, dz, level, clearance, blade_length, solve_id, input_parameters_sha256,
                 evidence_source, explicit is_stale boolean), tight scale-aware value matching
                 (rejecting 2.9 uN vs 2.0 uN and 2.0001 uN vs 2.0 uN), disabled covariance
                 override (R10 counterexample 1,1,8,8,8,8 uN MUST remain NOT RESOLVED even with
                 claimed 18 uN covariance override), and disabled cross-grid string bypass.
    - P2-R11-F2: Conformal electrode virtual work (+dW_e*/dx|_V) vs closed Maxwell-stress contour vs
                 direct conductor surface integration on FIG. 21 (101.6 mm) and independent 3D
                 smooth parallel-plate benchmark; reconciliation of all four whole-device closure
                 ledgers (contour+KH+wall, VW+wall, direct+KH+wall, article-box+wall) with honest
                 preservation of the sharp-corner direct-surface deficit and zero arbitrary fudge factors.
    - P2-R11-F3: Exact-reference convergence zero-bound bypass closure (mandatory [1,1,1] N, res [0,0,0],
                 ref=2.0 N, tol=1.0 N -> is_validated_bound=False, gci=None, bias=1.0 N, abs/rel=False),
                 biased-but-within-tolerance separation from exact zero, NaN/Inf/negative/excessive
                 tolerance rejection, missing/mismatched ExactReferenceProvenance rejection, verified
                 closed-form exact zero, and H1 literal + half-factor & electrode coverage in aggregates.
    - P2-R11-F4: Exact Git-tree hash binding at claimed scientific_code_sha (defeating older-ancestor
                 SHA substitution such as R10/R11 SHA with live hashes), tested_checkout_sha ancestry
                 binding, trusted predeclared criteria binding (defeating coordinated criteria+hash
                 rehash tampering), full semantic reconstruction of axial records and directional
                 cross-terms from linked raw_solves_by_klat_kz, historical R10 & R11 immutability,
                 and committed R12 artifact verification.
"""

from __future__ import annotations

import copy
import json
import math
import tempfile
import unittest
from dataclasses import asdict
from pathlib import Path

from exodus_conforming_3d import (
    DISCRIMINATING_THRESHOLD_N,
    ExactReferenceProvenance,
    compute_multilevel_convergence_metrics,
    qualify_domain_clearance_sweep,
    run_conforming_3d_electrode_force_benchmark,
    solve_conforming_fig21_3d,
)
from exodus_hypothesis_evaluator import (
    COVARIANCE_EXCEPTION_ENABLED,
    CURRENT_GOVERNING_REVIEW,
    VALIDATED_UNCERTAINTY_BOUND_CLASSIFICATION,
    CovarianceModelProvenance,
    EvaluatedSolveContext,
    NumericalQualificationProvenance,
    discover_governing_review_round,
    evaluate_physical_scale_discrimination_gate,
)
from scripts.run_p2_r12_full_article_study import (
    R12_EVIDENCE_PATH,
    _canonical_sha256,
    verify_historical_artifacts_immutability,
    verify_r12_evidence_artifact,
)


def _make_r12_valid_gate_kwargs(
    u_solver: float = 1.0e-6,
    u_closure: float = 2.0e-6,
    u_mesh: float = 2.0e-6,
    u_axial: float = 2.0e-6,
    u_domain: float = 2.0e-6,
    u_model: float = 1.0e-6,
) -> dict:
    solve_id = "r12_unit_test_solve_k3_kz3_1p0x"
    param_sha = "e" * 64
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
        fixed_lateral_dx_m=ctx.lateral_dx_m,
        fixed_lateral_dy_m=ctx.lateral_dy_m,
        fixed_axial_dz_m=ctx.axial_dz_m,
        solve_id=solve_id,
        input_parameters_sha256=param_sha,
        evidence_source="r12_unit_mesh_bound",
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
        fixed_lateral_dx_m=ctx.lateral_dx_m,
        fixed_lateral_dy_m=ctx.lateral_dy_m,
        finest_axial_dz_m=ctx.axial_dz_m,
        solve_id=solve_id,
        input_parameters_sha256=param_sha,
        evidence_source="r12_unit_axial_bound",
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
        fixed_lateral_dx_m=ctx.lateral_dx_m,
        fixed_lateral_dy_m=ctx.lateral_dy_m,
        fixed_axial_dz_m=ctx.axial_dz_m,
        referenced_clearance_multiplier=ctx.clearance_multiplier,
        solve_id=solve_id,
        input_parameters_sha256=param_sha,
        evidence_source="r12_unit_domain_bound",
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
    )


class ExodusP2R12RemediationTests(unittest.TestCase):
    """Adversarial TDD regression suite for ChatGPT Independent P2 R11 Findings P2-R11-F1..F4."""

    def test_p2_r12_f1_gate_context_grid_scale_tolerance_and_covariance_disabled(self):
        """P2-R11-F1: Close all provenance bypasses, scale-aware value matching, and disable covariance override."""
        self.assertEqual(CURRENT_GOVERNING_REVIEW, "P2_R11_REMEDIATION")
        self.assertEqual(discover_governing_review_round(require_match=True), "P2_R11_REMEDIATION")
        self.assertFalse(COVARIANCE_EXCEPTION_ENABLED)

        pos_kw = _make_r12_valid_gate_kwargs()
        is_res, status, is_cons, _, rss, lin, summary = evaluate_physical_scale_discrimination_gate(**pos_kw)
        self.assertTrue(is_res)
        self.assertTrue(is_cons)
        self.assertEqual(status, "RESOLVED_CONSERVED_WITHIN_DISCRIMINATING_THRESHOLD")
        self.assertIsNotNone(rss)
        self.assertAlmostEqual(lin, 10.0e-6, places=12)
        self.assertFalse(summary["covariance_exception_enabled"])

        # Mandatory R10/R11 counterexample (1,1,8,8,8,8 uN) WITH claimed 18 uN covariance override MUST FAIL CLOSED!
        ce_kw = _make_r12_valid_gate_kwargs(
            u_solver=1.0e-6, u_closure=8.0e-6, u_mesh=8.0e-6, u_axial=8.0e-6, u_domain=8.0e-6, u_model=1.0e-6
        )
        ce_kw["covariance_model_provenance"] = CovarianceModelProvenance(
            is_independently_validated=True,
            combined_uncertainty_n=18.0e-6,
            covariance_method="claimed_block_covariance",
            validation_reference="arbitrary_string",
        )
        ce_res, ce_status, ce_cons, _, _, ce_lin, ce_sum = evaluate_physical_scale_discrimination_gate(**ce_kw)
        self.assertFalse(ce_res)
        self.assertFalse(ce_cons)
        self.assertAlmostEqual(ce_lin, 34.0e-6, places=12)
        self.assertEqual(ce_status, "NOT_RESOLVED_CONSERVATIVE_OR_CORRELATED_UNCERTAINTY_EXCEEDS_THRESHOLD")
        self.assertFalse(ce_sum["covariance_model_is_validated"])
        self.assertEqual(ce_sum["covariance_model_status"], "COVARIANCE_EXCEPTION_DISABLED_NO_VERIFIED_PSD_MODEL")

        # Adversarial bypass matrix: EVERY case MUST fail closed with rss=None, lin=None!
        mesh_d = asdict(pos_kw["mesh_qualification_provenance"])
        axial_d = asdict(pos_kw["axial_study_provenance"])
        dom_d = asdict(pos_kw["domain_qualification_provenance"])
        ctx_d = asdict(pos_kw["evaluated_solve_context"])

        mesh_no_stale = dict(mesh_d)
        mesh_no_stale.pop("is_stale")
        axial_transfer_bypass = dict(axial_d)
        axial_transfer_bypass["matched_lateral_level"] = 1
        axial_transfer_bypass["cross_grid_transfer_validated"] = True
        axial_transfer_bypass["cross_grid_transfer_evidence"] = "fake_transfer_claim"

        bypass_cases = [
            ("omitted_context", {"evaluated_solve_context": None}),
            ("empty_context_dict", {"evaluated_solve_context": {}}),
            ("malformed_context_str", {"evaluated_solve_context": "invalid_context"}),
            ("context_missing_param_hash", {"evaluated_solve_context": {**ctx_d, "input_parameters_sha256": ""}}),
            ("context_short_param_hash", {"evaluated_solve_context": {**ctx_d, "input_parameters_sha256": "abc123"}}),
            ("context_missing_solve_id", {"evaluated_solve_context": {**ctx_d, "solve_id": "   "}}),
            ("context_bad_z_level", {"evaluated_solve_context": {**ctx_d, "z_refinement_level": 0}}),
            # Tight scale-aware value matching: 2.9 uN vs 2.0 uN (and 2.0001 uN vs 2.0 uN) MUST FAIL!
            ("near_value_mismatch_2p9uN_vs_2uN", {"mesh_qualification_provenance": {**mesh_d, "reported_uncertainty_n": 2.9e-6}}),
            ("near_value_mismatch_2p0001uN_vs_2uN", {"axial_study_provenance": {**axial_d, "reported_uncertainty_n": 2.0001e-6}}),
            # Grid spacing & identity mismatches
            ("mismatched_axial_dy", {"axial_study_provenance": {**axial_d, "fixed_lateral_dy_m": 0.0010583334}}),
            ("mismatched_axial_dz", {"axial_study_provenance": {**axial_d, "finest_axial_dz_m": 0.0084666667}}),
            ("mismatched_mesh_dx", {"mesh_qualification_provenance": {**mesh_d, "fixed_lateral_dx_m": 0.0010583334}}),
            ("mismatched_mesh_dy", {"mesh_qualification_provenance": {**mesh_d, "fixed_lateral_dy_m": 0.0010583334}}),
            ("mismatched_mesh_dz", {"mesh_qualification_provenance": {**mesh_d, "fixed_axial_dz_m": 0.0084666667}}),
            ("mismatched_mesh_level", {"mesh_qualification_provenance": {**mesh_d, "matched_lateral_level": 2}}),
            ("mismatched_domain_level", {"domain_qualification_provenance": {**dom_d, "matched_lateral_level": 2}}),
            ("mismatched_domain_dy", {"domain_qualification_provenance": {**dom_d, "fixed_lateral_dy_m": 0.0010583334}}),
            ("mismatched_domain_dz", {"domain_qualification_provenance": {**dom_d, "fixed_axial_dz_m": 0.0084666667}}),
            ("mismatched_solve_id", {"mesh_qualification_provenance": {**mesh_d, "solve_id": "different_solve"}}),
            ("mismatched_param_hash", {"domain_qualification_provenance": {**dom_d, "input_parameters_sha256": "f" * 64}}),
            ("missing_evidence_source", {"mesh_qualification_provenance": {**mesh_d, "evidence_source": ""}}),
            ("missing_is_stale_key", {"mesh_qualification_provenance": mesh_no_stale}),
            ("stale_true_domain", {"domain_qualification_provenance": {**dom_d, "is_stale": True}}),
            ("cross_grid_string_bypass_disabled", {"axial_study_provenance": axial_transfer_bypass}),
        ]
        for label, overrides in bypass_cases:
            with self.subTest(case=label):
                kw = dict(pos_kw)
                kw.update(overrides)
                r_ok, _, r_cons, _, r_rss, r_lin, _ = evaluate_physical_scale_discrimination_gate(**kw)
                self.assertFalse(r_ok, f"Bypass {label} MUST fail closed")
                self.assertFalse(r_cons, f"Bypass {label} MUST NOT claim conserved")
                self.assertIsNone(r_rss, f"Bypass {label} MUST keep combined_rss_n=None")
                self.assertIsNone(r_lin, f"Bypass {label} MUST keep conservative_linear_n=None")

    def test_p2_r12_f2_electrode_reconciliation_virtual_work_and_smooth_benchmark(self):
        """P2-R11-F2: Independent 3D smooth-plate benchmark, FIG. 21 electrode VW & 4 whole-device closure ledgers."""
        # 1. Independent 3D smooth finite parallel-plate benchmark: contour agrees with VW and contracts with h
        bench = run_conforming_3d_electrode_force_benchmark(levels=(1, 2, 4))
        self.assertTrue(bench["contour_vs_vw_contracts_with_refinement"], bench)
        self.assertTrue(bench["passes_contour_vs_vw_benchmark"], bench)
        self.assertLess(bench["finest_contour_vs_vw_rel_diff"], 0.005)  # < 0.5% at finest level (actual ~0.084%)
        self.assertEqual(len(bench["levels"]), 3)
        # Verify all three methods are preserved honestly (no forced equality!)
        finest_b = bench["levels"][-1]
        self.assertNotEqual(finest_b["direct_surface_force_x_n"], finest_b["contour_force_x_n"])
        self.assertLess(finest_b["contour_vs_vw_abs_diff_n"], finest_b["direct_vs_vw_abs_diff_n"])

        # 2. FIG. 21 (101.6 mm) k=1 with electrode + dielectric virtual work enabled
        res1 = solve_conforming_fig21_3d(
            refinement_level=1,
            compute_dielectric_virtual_work=True,
            compute_electrode_virtual_work=True,
        )
        self.assertIsNotNone(res1.blade_virtual_work_x_n)
        self.assertIsNotNone(res1.ground_virtual_work_x_n)
        self.assertIsNotNone(res1.net_virtual_work_ledger_x_n)

        # Verify exact algebraic definitions of all 4 distinct whole-device closure ledgers
        self.assertAlmostEqual(
            res1.net_system_force_x_n,
            res1.blade_force_x_n + res1.ground_force_x_n + res1.dielectric_interface_kh_x_n + res1.physical_wall_reaction_x_n,
            places=12,
        )
        self.assertAlmostEqual(
            res1.net_virtual_work_ledger_x_n,
            res1.blade_virtual_work_x_n + res1.ground_virtual_work_x_n + res1.dielectric_virtual_work_x_n + res1.physical_wall_reaction_x_n,
            places=12,
        )
        self.assertAlmostEqual(
            res1.net_direct_kh_ledger_x_n,
            res1.blade_direct_surface_force_x_n + res1.ground_direct_surface_force_x_n + res1.dielectric_interface_kh_x_n + res1.physical_wall_reaction_x_n,
            places=12,
        )
        self.assertAlmostEqual(
            res1.net_article_plus_wall_ledger_x_n,
            res1.article_outer_box_force_x_n + res1.physical_wall_reaction_x_n,
            places=12,
        )

        # Contour agrees much more closely with conformal VW (~2.7% at k=1) than direct surface integration (~26% corner deficit)
        recon = res1.electrode_force_reconciliation
        self.assertLess(recon["blade_contour_vs_vw_rel_diff"], 0.05)
        self.assertGreater(recon["blade_direct_vs_vw_rel_diff"], 0.15)
        self.assertLess(recon["ground_contour_vs_vw_rel_diff"], 0.05)
        # Independent 4-body VW ledger closes far better than direct+KH ledger!
        self.assertLess(abs(res1.net_virtual_work_ledger_x_n), 0.05 * abs(res1.net_direct_kh_ledger_x_n))

    def test_p2_r12_f3_exact_reference_bias_tolerance_and_provenance(self):
        """P2-R11-F3: Close exact-reference zero-bound bypass, validate provenance/tolerances, and include H1 variants."""
        hs = (0.004, 0.002, 0.001)

        # 1. MANDATORY P2-R11-F3 COUNTEREXAMPLE: [1,1,1] N, res [0,0,0], ref=2.0 N, tol=1.0 N
        rec_ce = compute_multilevel_convergence_metrics(
            grid_spacings_m=hs,
            values_n=(1.0, 1.0, 1.0),
            solver_residual_forces_n=(0.0, 0.0, 0.0),
            quantity_name="r11_f3_mandatory_counterexample",
            independent_exact_reference_n=2.0,
            exact_reference_tol_n=1.0,
            independent_exact_reference_provenance=ExactReferenceProvenance(
                reference_id="test_ref_2n",
                derivation_source="closed_form_test_ref",
                reference_value_n=2.0,
                reference_uncertainty_n=0.0,
                is_independently_verified=True,
                is_closed_form_exact=True,
            ),
        )
        self.assertFalse(rec_ce.is_validated_bound)
        self.assertFalse(rec_ce.is_asymptotic_qualified)
        self.assertIsNone(rec_ce.gci_error_estimate_n)
        self.assertAlmostEqual(rec_ce.observed_bias_vs_reference_n, 1.0, places=12)
        self.assertFalse(rec_ce.passes_predeclared_abs_criterion)
        self.assertFalse(rec_ce.passes_predeclared_rel_criterion)
        self.assertEqual(rec_ce.qualification_status, "UNQUALIFIED_INVALID_OR_EXCESSIVE_REFERENCE_TOLERANCE")

        # 2. Missing reference provenance -> MUST NOT certify zero error even when values == ref!
        rec_no_prov = compute_multilevel_convergence_metrics(
            grid_spacings_m=hs,
            values_n=(0.0, 0.0, 0.0),
            solver_residual_forces_n=(0.0, 0.0, 0.0),
            quantity_name="missing_ref_prov",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=None,
        )
        self.assertFalse(rec_no_prov.is_validated_bound)
        self.assertFalse(rec_no_prov.is_asymptotic_qualified)
        self.assertIsNone(rec_no_prov.gci_error_estimate_n)
        self.assertEqual(rec_no_prov.qualification_status, "UNQUALIFIED_MISSING_OR_INVALID_REFERENCE_PROVENANCE")

        # 3. Invalid tolerances (NaN, Inf, negative, bool) -> MUST FAIL CLOSED!
        valid_prov = ExactReferenceProvenance(
            reference_id="analytic_ref_1n",
            derivation_source="closed_form_analytic_ref",
            reference_value_n=1.0,
            reference_uncertainty_n=0.0,
            is_independently_verified=True,
            is_closed_form_exact=True,
        )
        for bad_tol in (float("nan"), float("inf"), -1e-12, True):
            with self.subTest(bad_tol=bad_tol):
                rec_bt = compute_multilevel_convergence_metrics(
                    grid_spacings_m=hs,
                    values_n=(1.0, 1.0, 1.0),
                    solver_residual_forces_n=(0.0, 0.0, 0.0),
                    quantity_name="bad_tol",
                    independent_exact_reference_n=1.0,
                    exact_reference_tol_n=bad_tol,
                    independent_exact_reference_provenance=valid_prov,
                )
                self.assertFalse(rec_bt.is_validated_bound)
                self.assertFalse(rec_bt.is_asymptotic_qualified)
                self.assertIsNone(rec_bt.gci_error_estimate_n)
                self.assertEqual(rec_bt.qualification_status, "UNQUALIFIED_INVALID_OR_EXCESSIVE_REFERENCE_TOLERANCE")

        # 4. Biased-but-within-tolerance: [1+5e-11]*3 vs ref=1.0 with tol=1e-10 -> NOT exact zero, reports actual bias!
        rec_tol = compute_multilevel_convergence_metrics(
            grid_spacings_m=hs,
            values_n=(1.0 + 5e-11, 1.0 + 5e-11, 1.0 + 5e-11),
            solver_residual_forces_n=(1e-12, 1e-12, 1e-12),
            quantity_name="biased_within_tol",
            independent_exact_reference_n=1.0,
            exact_reference_tol_n=1e-10,
            independent_exact_reference_provenance=valid_prov,
        )
        self.assertFalse(rec_tol.is_validated_bound)
        self.assertEqual(rec_tol.qualification_status, "TOLERANCE_AGREEMENT_NONZERO_BIAS_NOT_EXACT_ZERO")
        self.assertAlmostEqual(rec_tol.observed_bias_vs_reference_n, 5e-11, places=15)
        self.assertGreater(rec_tol.total_reference_comparison_error_n, 5e-11)
        self.assertNotEqual(rec_tol.diagnostic_finest_envelope_n, 0.0)

        # 5. Independently verified closed-form exact zero (zero bias, zero ref uncertainty, zero residual)
        rec_exact = compute_multilevel_convergence_metrics(
            grid_spacings_m=hs,
            values_n=(0.0, 0.0, 0.0),
            solver_residual_forces_n=(0.0, 0.0, 0.0),
            quantity_name="verified_exact_zero",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=ExactReferenceProvenance(
                reference_id="exact_symmetry_identity",
                derivation_source="odd_symmetry_analytic_zero",
                reference_value_n=0.0,
                reference_uncertainty_n=0.0,
                is_independently_verified=True,
                is_closed_form_exact=True,
            ),
        )
        self.assertTrue(rec_exact.is_validated_bound)
        self.assertTrue(rec_exact.is_asymptotic_qualified)
        self.assertEqual(rec_exact.gci_error_estimate_n, 0.0)
        self.assertEqual(rec_exact.qualification_status, "EXACT_ZERO_ERROR_INDEPENDENTLY_VERIFIED")

        # 6. Domain sweep aggregate MUST include BOTH h1_literal and h1_half_factor!
        mults = (1.0, 1.5, 2.0, 3.0)
        flat = (0.0, 0.0, 0.0, 0.0)
        h1_lit_large = (1.0, 0.9, 0.85, 0.80)  # 0.20 N shift from 1.0x -> 3.0x
        h1_half_small = (0.01, 0.01, 0.01, 0.01)
        dom = qualify_domain_clearance_sweep(
            clearance_multipliers=mults,
            blade_forces_n=flat,
            ground_forces_n=flat,
            dielectric_forces_n=flat,
            physical_wall_reactions_n=flat,
            net_system_forces_n=flat,
            h1_literal_forces_n=h1_lit_large,
            h1_half_factor_forces_n=h1_half_small,
            grid_label="test_h1_both",
            refinement_level=1,
        )
        self.assertAlmostEqual(dom.observed_shift_from_evaluated_to_largest_n, 0.20, places=12)

    def test_p2_r12_f4_git_tree_binding_cross_term_tamper_and_historical_immutability(self):
        """P2-R11-F4: Exact Git-tree binding, cross-term/axial reconstruction, trusted criteria, and historical immutability."""
        # Historical R10 and R11 artifacts MUST remain byte-for-byte immutable!
        hist = verify_historical_artifacts_immutability()
        self.assertEqual(hist["r10"]["status"], "IMMUTABLE_HISTORICAL_VERIFIED")
        self.assertEqual(hist["r11"]["status"], "IMMUTABLE_HISTORICAL_VERIFIED")

        # Committed R12 artifact must exist and pass git-tree + semantic + fast_dev verification
        # (Full deterministic regeneration is enforced as a mandatory CI gate via --verify-full-regeneration!)
        self.assertTrue(R12_EVIDENCE_PATH.exists(), f"Missing committed R12 evidence artifact: {R12_EVIDENCE_PATH}")
        ver = verify_r12_evidence_artifact(R12_EVIDENCE_PATH, mode="fast_dev", check_git_provenance=True)
        self.assertTrue(ver["verified"])
        self.assertEqual(ver["gate_banner"], "FAST_DEV_VERIFICATION_NOT_FULL_REGEN: PASS")

        base_art = json.loads(R12_EVIDENCE_PATH.read_text(encoding="utf-8"))

        def _write_rehashed(tmp_path: Path, mutated_payload: dict) -> Path:
            art = {"artifact_sha256": _canonical_sha256(mutated_payload), "payload": mutated_payload}
            tmp_path.write_text(json.dumps(art, indent=2, allow_nan=False) + "\n", encoding="utf-8")
            return tmp_path

        with tempfile.TemporaryDirectory() as tmpd:
            td = Path(tmpd)

            # Tamper 1 (P2-R11-F4): Older ancestor SHA substitution (R11 SHA b58f08af...) with live hashes unchanged -> MUST FAIL!
            p1 = copy.deepcopy(base_art["payload"])
            p1["provenance"]["scientific_code_sha"] = "b58f08af0affcbc821d607fcbb5030db7bd4631c"
            with self.assertRaises(AssertionError):
                verify_r12_evidence_artifact(_write_rehashed(td / "t1_older_sha.json", p1), mode="semantic_only", check_git_provenance=True)

            # Tamper 2 (P2-R11-F4): Alter a directional cross-term entry AND rehash -> MUST FAIL reconstruction!
            p2 = copy.deepcopy(base_art["payload"])
            p2["fig21_101p6mm_directional_axial_study"]["directional_cross_term_interactions"]["klat_1_to_2_kz_1_to_2"]["blade_cross_interaction_n"] += 1e-4
            with self.assertRaises(AssertionError):
                verify_r12_evidence_artifact(_write_rehashed(td / "t2_cross_term.json", p2), mode="semantic_only", check_git_provenance=True)

            # Tamper 3 (P2-R11-F4): Coordinated tamper of predeclared_criteria + recomputed input_parameters_sha256 + rehash -> MUST FAIL!
            p3 = copy.deepcopy(base_art["payload"])
            p3["predeclared_criteria"]["discriminating_threshold_n"] = 1.0  # Weakened threshold!
            p3["provenance"]["input_parameters_sha256"] = _canonical_sha256({"tampered": True})
            with self.assertRaises(AssertionError):
                verify_r12_evidence_artifact(_write_rehashed(td / "t3_criteria.json", p3), mode="semantic_only", check_git_provenance=True)

            # Tamper 4 (P2-R11-F4): Alter non-finest per-lateral axial record (k_lat_2) AND rehash -> MUST FAIL!
            p4 = copy.deepcopy(base_art["payload"])
            p4["fig21_101p6mm_directional_axial_study"]["axial_studies_by_lateral_level"]["k_lat_2"]["max_diagnostic_envelope_n"] += 1e-3
            with self.assertRaises(AssertionError):
                verify_r12_evidence_artifact(_write_rehashed(td / "t4_axial_k2.json", p4), mode="semantic_only", check_git_provenance=True)

            # Tamper 5 (P2-R11-F4): Invalid tested_checkout_sha AND rehash -> MUST FAIL!
            p5 = copy.deepcopy(base_art["payload"])
            p5["provenance"]["tested_checkout_sha"] = "0" * 40
            with self.assertRaises(AssertionError):
                verify_r12_evidence_artifact(_write_rehashed(td / "t5_checkout_sha.json", p5), mode="semantic_only", check_git_provenance=True)

            # Tamper 6 (P2-R11-F2): Alter whole-device VW closure ledger AND rehash -> MUST FAIL!
            p6 = copy.deepcopy(base_art["payload"])
            p6["fig21_101p6mm_full_article_convergence"]["solves"][-1]["net_virtual_work_ledger_x_n"] = 0.0
            with self.assertRaises(AssertionError):
                verify_r12_evidence_artifact(_write_rehashed(td / "t6_vw_ledger.json", p6), mode="semantic_only", check_git_provenance=True)

            # Tamper 7: Alter gate is_resolved=True AND rehash -> MUST FAIL!
            p7 = copy.deepcopy(base_art["payload"])
            p7["central_discrimination_gate_evaluation"]["is_resolved"] = True
            with self.assertRaises(AssertionError):
                verify_r12_evidence_artifact(_write_rehashed(td / "t7_gate.json", p7), mode="semantic_only", check_git_provenance=True)
