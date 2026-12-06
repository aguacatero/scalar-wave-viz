"""Dedicated P2 R14 adversarial TDD regression suite for ChatGPT Independent P2 R13 Finding (P2-R13-F1).

Covers every mandatory remediation requirement for P2-R13-F1:
    1. Supplied 5e-13 N reference vs independently derived 0 N counterexample (both without
       applicability context AND with genuine synthetic symmetric applicability context).
    2. Forged symmetric_geometry=True on mismatched / asymmetric configurations.
    3. Forged zero-voltage metadata on energized configurations.
    4. Correct 1D analytical formula applied to finite 3D or fringing geometry.
    5. Wrong quantity, force component, or sign convention.
    6. Correct reference ID paired with unrelated per-level solve evidence.
    7. Nonzero machine-scale bias, nonzero solver residual, zero algebraic residual proxy alone,
       and nonzero reference uncertainty.
    8. Malformed, nonfinite, bool, and overflowing (10**1000, 1e308**2) numeric metadata.
    9. Genuine trusted analytical fixtures with explicitly established applicability and strict
       separation of synthetic unit-test fixtures from fail-closed production certification.
    10. Preservation of the existing ref=2.0 N, values=[1,1,1] N, tolerance=1.0 N rejection.
    11. Historical R10-R13 evidence artifact immutability and R14 artifact verification.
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
    EvaluatedReferenceApplicabilityContext,
    ExactReferenceProvenance,
    PerLevelSolveEvidence,
    TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY,
    compute_canonical_reference_applicability_sha256,
    compute_multilevel_convergence_metrics,
    verify_trusted_exact_reference,
)
from exodus_hypothesis_evaluator import (
    CURRENT_GOVERNING_REVIEW,
    discover_governing_review_round,
)
from exodus_patent_geometry import EPSILON_0


def _sha256_hex(tag: str) -> str:
    return hashlib.sha256(tag.encode("utf-8")).hexdigest()


def _make_symmetric_applicability_context(
    hs=(0.004, 0.002, 0.001),
    vals=(0.0, 0.0, 0.0),
    res=(0.0, 0.0, 0.0),
    quantity_name="symmetric_net_force_x",
    force_component="x",
    sign_convention="odd_inversion_net_force_x_antisymmetric_under_x_to_minus_x",
    dimensionality_and_idealization="EXACT_ODD_INVERSION_SYMMETRIC_3D_BVP",
    excitation_voltage_v=25000.0,
    boundary_condition_summary="dirichlet_symmetric_odd_inversion",
    physical_geometry=None,
    solver_force_error_is_certified_bound=True,
    config_sha=None,
    per_level_override=None,
) -> EvaluatedReferenceApplicabilityContext:
    cfg_sha = config_sha or _sha256_hex("r14_synthetic_symmetric_bvp_cfg_v1")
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
    levels = (
        per_level_override
        if per_level_override is not None
        else tuple(
            PerLevelSolveEvidence(
                solve_id=f"sym_bvp_level_{i+1}",
                grid_spacing_m=float(h),
                evaluated_value_n=float(v),
                solver_residual_force_n=float(r),
                configuration_sha256=cfg_sha,
            )
            for i, (h, v, r) in enumerate(zip(hs, vals, res))
        )
    )
    ctx = EvaluatedReferenceApplicabilityContext(
        configuration_id="synthetic_odd_inversion_symmetric_3d_bvp",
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
    )
    return EvaluatedReferenceApplicabilityContext(
        **{
            **ctx.__dict__,
            "applicability_evidence_sha256": compute_canonical_reference_applicability_sha256(ctx),
        }
    )


def _make_ideal_1d_plate_applicability_context(
    voltage_v: float,
    gap_d_m: float = 0.01,
    area_m2: float = 1.0,
    eps_r: float = 1.0,
    sign: int = 1,
    hs=(0.004, 0.002, 0.001),
    vals=(1.0, 1.0, 1.0),
    res=(0.0, 0.0, 0.0),
    quantity_name="parallel_plate_force_x",
    dimensionality_and_idealization="IDEALIZED_1D_UNIFORM_PARALLEL_PLATE",
    has_fringing_edges=False,
    lateral_bc_type="homogeneous_neumann_or_periodic",
    force_component="x",
    sign_convention="plate_force_x_positive_toward_plus_x",
    solver_force_error_is_certified_bound=True,
) -> EvaluatedReferenceApplicabilityContext:
    cfg_sha = _sha256_hex(f"r14_ideal_1d_plate_{voltage_v}_{gap_d_m}_{area_m2}_{eps_r}_{sign}")
    geom = {
        "voltage_v": voltage_v,
        "gap_d_m": gap_d_m,
        "area_m2": area_m2,
        "eps_r": eps_r,
        "sign": sign,
        "has_fringing_edges": has_fringing_edges,
        "lateral_bc_type": lateral_bc_type,
        "is_finite_3d_asymmetric_article": dimensionality_and_idealization == "FINITE_3D_ASYMMETRIC_ARTICLE",
    }
    levels = tuple(
        PerLevelSolveEvidence(
            solve_id=f"ideal_1d_plate_level_{i+1}",
            grid_spacing_m=float(h),
            evaluated_value_n=float(v),
            solver_residual_force_n=float(r),
            configuration_sha256=cfg_sha,
        )
        for i, (h, v, r) in enumerate(zip(hs, vals, res))
    )
    ctx = EvaluatedReferenceApplicabilityContext(
        configuration_id="synthetic_ideal_1d_parallel_plate",
        configuration_sha256=cfg_sha,
        dimensionality_and_idealization=dimensionality_and_idealization,
        physical_geometry=geom,
        excitation_voltage_v=voltage_v,
        boundary_condition_summary="ideal_1d_dirichlet_neumann_no_fringing",
        quantity_name=quantity_name,
        force_component=force_component,
        sign_convention=sign_convention,
        per_level_solves=levels,
        solver_force_error_is_certified_bound=solver_force_error_is_certified_bound,
    )
    return EvaluatedReferenceApplicabilityContext(
        **{
            **ctx.__dict__,
            "applicability_evidence_sha256": compute_canonical_reference_applicability_sha256(ctx),
        }
    )


class ExodusP2R14RemediationTests(unittest.TestCase):
    """Adversarial regression tests for P2-R13-F1 (Exact-Reference Applicability & Derived Reference Integrity)."""

    def test_p2_r14_f1_mandatory_5e13_counterexample_and_derived_reference_bias(self):
        """P2-R13-F1(B): Supplied 5e-13 N reference vs derived 0 N MUST NEVER certify exact zero."""
        hs = (0.004, 0.002, 0.001)
        vals = (5e-13, 5e-13, 5e-13)
        res = (0.0, 0.0, 0.0)
        raw_prov = {
            "reference_id": "symmetry_odd_inversion_exact_zero",
            "derivation_source": "symmetry",
            "reference_value_n": 5e-13,
            "reference_uncertainty_n": 0.0,
            "is_independently_verified": True,
            "is_closed_form_exact": True,
            "geometry_parameters": {"symmetric_geometry": True},
        }

        # 1. Exact ChatGPT P2-R13-F1 counterexample (no evaluated applicability context) -> MUST FAIL CLOSED!
        rec_raw = compute_multilevel_convergence_metrics(
            grid_spacings_m=hs,
            values_n=vals,
            solver_residual_forces_n=res,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=5e-13,
            independent_exact_reference_provenance=raw_prov,
        )
        self.assertFalse(rec_raw.is_validated_bound)
        self.assertFalse(rec_raw.is_asymptotic_qualified)
        self.assertIsNone(rec_raw.gci_error_estimate_n)
        self.assertNotEqual(rec_raw.qualification_status, "EXACT_ZERO_ERROR_INDEPENDENTLY_VERIFIED")
        self.assertNotEqual(rec_raw.qualification_status, "SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED")

        # 2. Even WITH a genuine symmetric evaluated applicability context AND synthetic fixture mode,
        #    the canonical independently derived reference is 0.0 N (NOT 5e-13 N), so actual_bias == 5e-13 N
        #    and supplied_vs_derived_discrepancy == 5e-13 N MUST be retained and exact-zero MUST fail!
        sym_ctx = _make_symmetric_applicability_context(
            hs=hs, vals=vals, res=res, quantity_name="symmetric_net_force_x"
        )
        rec_ctx = compute_multilevel_convergence_metrics(
            grid_spacings_m=hs,
            values_n=vals,
            solver_residual_forces_n=res,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=5e-13,
            independent_exact_reference_provenance=raw_prov,
            evaluated_applicability_context=sym_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertFalse(rec_ctx.is_validated_bound)
        self.assertFalse(rec_ctx.is_asymptotic_qualified)
        self.assertIsNone(rec_ctx.gci_error_estimate_n)
        self.assertEqual(rec_ctx.derived_reference_n, 0.0)
        self.assertAlmostEqual(rec_ctx.observed_bias_vs_reference_n, 5e-13, places=20)
        self.assertAlmostEqual(rec_ctx.supplied_vs_derived_discrepancy_n, 5e-13, places=20)
        self.assertGreaterEqual(rec_ctx.total_reference_comparison_error_n, 5e-13)
        self.assertNotEqual(rec_ctx.qualification_status, "EXACT_ZERO_ERROR_INDEPENDENTLY_VERIFIED")
        self.assertNotEqual(rec_ctx.qualification_status, "SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED")

        # 3. Direct call to verify_trusted_exact_reference returns canonical derived_reference_n = 0.0
        #    and retains nonzero discrepancy 5e-13 N.
        v_res = verify_trusted_exact_reference(
            quantity_name="symmetric_net_force_x",
            supplied_reference_n=5e-13,
            raw_provenance=raw_prov,
            evaluated_applicability_context=sym_ctx,
            grid_spacings_m=hs,
            values_n=vals,
            solver_residual_forces_n=res,
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertEqual(v_res.derived_reference_n, 0.0)
        self.assertAlmostEqual(v_res.supplied_vs_derived_discrepancy_n, 5e-13, places=20)
        self.assertFalse(v_res.is_exact_reference_match)

    def test_p2_r14_f1_forged_symmetry_voltage_geometry_quantity_component_sign_and_unrelated_solves(self):
        """P2-R13-F1(A): Reject forged symmetry, forged V=0, 1D-on-3D geometry, wrong qty/component/sign & unrelated solves."""
        hs = (0.004, 0.002, 0.001)
        zeros = (0.0, 0.0, 0.0)
        sym_prov = ExactReferenceProvenance(
            reference_id="symmetry_odd_inversion_exact_zero",
            derivation_source="odd_symmetry_inversion",
            reference_value_n=0.0,
            reference_uncertainty_n=0.0,
            is_independently_verified=True,
            is_closed_form_exact=True,
            geometry_parameters={"symmetric_geometry": True},
        )

        # 1. Forged symmetric_geometry=True on asymmetric physical geometry (nonzero blade asymmetry) -> REJECT!
        asym_ctx = _make_symmetric_applicability_context(
            hs=hs,
            vals=zeros,
            res=zeros,
            physical_geometry={
                "electrode_x_positions_m": (-0.01, 0.015),
                "blade_symmetry_max_asymmetry_m": 0.005,
                "boundary_symmetry_max_asymmetry_m": 0.0,
                "dielectric_symmetry_max_asymmetry_m": 0.0,
                "is_finite_3d_asymmetric_article": True,
            },
        )
        rec_forged_sym = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=sym_prov,
            evaluated_applicability_context=asym_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertFalse(rec_forged_sym.is_validated_bound)
        self.assertIsNone(rec_forged_sym.gci_error_estimate_n)

        # 2. Forged zero-voltage metadata on an energized (25 kV) configuration -> REJECT!
        zero_v_prov = ExactReferenceProvenance(
            reference_id="zero_voltage_trivial_bvp_exact_zero",
            derivation_source="zero_voltage_dirichlet_trivial_bvp",
            reference_value_n=0.0,
            reference_uncertainty_n=0.0,
            is_independently_verified=True,
            is_closed_form_exact=True,
            geometry_parameters={"voltage_v": 0.0},
        )
        energized_ctx = _make_symmetric_applicability_context(
            hs=hs,
            vals=zeros,
            res=zeros,
            quantity_name="zero_voltage_force_x",
            dimensionality_and_idealization="EXACT_ZERO_VOLTAGE_TRIVIAL_BVP",
            excitation_voltage_v=25000.0,  # Energized!
            boundary_condition_summary="dirichlet_all_zero_voltage",
            sign_convention="zero_voltage_electrostatic_force_x_identically_zero",
            physical_geometry={
                "applied_voltage_v": 25000.0,
                "max_abs_dirichlet_bc_v": 25000.0,
                "outer_wall_voltage_v": 0.0,
            },
        )
        rec_forged_v0 = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=zeros,
            quantity_name="zero_voltage_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=zero_v_prov,
            evaluated_applicability_context=energized_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertFalse(rec_forged_v0.is_validated_bound)
        self.assertIsNone(rec_forged_v0.gci_error_estimate_n)

        # 3. Correct 1D analytical parallel-plate formula applied to FINITE 3D article or fringing edges -> REJECT!
        v_1n = math.sqrt(2.0 / (EPSILON_0 * 1.0 * 1.0)) * 0.01
        plate_prov = ExactReferenceProvenance(
            reference_id="ideal_1d_parallel_plate_capacitor_force_x",
            derivation_source="closed_form_1d_parallel_plate",
            reference_value_n=1.0,
            reference_uncertainty_n=0.0,
            is_independently_verified=True,
            is_closed_form_exact=True,
            geometry_parameters={"voltage_v": v_1n, "gap_d_m": 0.01, "area_m2": 1.0, "eps_r": 1.0, "sign": 1},
        )
        for bad_3d_ctx in (
            _make_ideal_1d_plate_applicability_context(
                voltage_v=v_1n, dimensionality_and_idealization="FINITE_3D_ASYMMETRIC_ARTICLE"
            ),
            _make_ideal_1d_plate_applicability_context(
                voltage_v=v_1n, has_fringing_edges=True
            ),
            _make_ideal_1d_plate_applicability_context(
                voltage_v=v_1n, gap_d_m=0.02  # Evaluated gap contradicts formula gap 0.01 m!
            ),
        ):
            with self.subTest(bad_3d_ctx=bad_3d_ctx.dimensionality_and_idealization):
                rec_3d = compute_multilevel_convergence_metrics(
                    hs, (1.0, 1.0, 1.0), solver_residual_forces_n=zeros,
                    quantity_name="parallel_plate_force_x",
                    independent_exact_reference_n=1.0,
                    independent_exact_reference_provenance=plate_prov,
                    evaluated_applicability_context=bad_3d_ctx,
                    solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
                    allow_synthetic_exact_reference_fixture=True,
                )
                self.assertFalse(rec_3d.is_validated_bound)
                self.assertIsNone(rec_3d.gci_error_estimate_n)

        # 4. Wrong quantity, wrong force component ("y" vs "x"), or wrong sign convention -> REJECT!
        for bad_ctx in (
            _make_symmetric_applicability_context(hs=hs, vals=zeros, res=zeros, quantity_name="other_quantity"),
            _make_symmetric_applicability_context(hs=hs, vals=zeros, res=zeros, force_component="y"),
            _make_symmetric_applicability_context(hs=hs, vals=zeros, res=zeros, sign_convention="inverted_wrong_sign"),
        ):
            with self.subTest(bad_ctx=(bad_ctx.quantity_name, bad_ctx.force_component, bad_ctx.sign_convention)):
                rec_bad = compute_multilevel_convergence_metrics(
                    hs, zeros, solver_residual_forces_n=zeros,
                    quantity_name="symmetric_net_force_x",
                    independent_exact_reference_n=0.0,
                    independent_exact_reference_provenance=sym_prov,
                    evaluated_applicability_context=bad_ctx,
                    solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
                    allow_synthetic_exact_reference_fixture=True,
                )
                self.assertFalse(rec_bad.is_validated_bound)
                self.assertIsNone(rec_bad.gci_error_estimate_n)

        # 5. Correct reference ID paired with unrelated per-level solve evidence -> REJECT!
        cfg_sha = _sha256_hex("r14_cfg_mismatch")
        other_sha = _sha256_hex("r14_other_cfg")
        unrelated_cases = (
            # Mismatched grid spacings
            _make_symmetric_applicability_context(hs=(0.008, 0.004, 0.002), vals=zeros, res=zeros),
            # Mismatched evaluated values
            _make_symmetric_applicability_context(hs=hs, vals=(1e-3, 1e-3, 1e-3), res=zeros),
            # Mismatched solver residuals
            _make_symmetric_applicability_context(hs=hs, vals=zeros, res=(1e-9, 1e-9, 1e-9)),
            # Per-level configuration SHA mismatch
            _make_symmetric_applicability_context(
                hs=hs, vals=zeros, res=zeros, config_sha=cfg_sha,
                per_level_override=(
                    PerLevelSolveEvidence("s1", 0.004, 0.0, 0.0, cfg_sha),
                    PerLevelSolveEvidence("s2", 0.002, 0.0, 0.0, other_sha),
                    PerLevelSolveEvidence("s3", 0.001, 0.0, 0.0, cfg_sha),
                ),
            ),
        )
        for bad_solve_ctx in unrelated_cases:
            with self.subTest(bad_solve_ctx=bad_solve_ctx.per_level_solves[0]):
                rec_unrel = compute_multilevel_convergence_metrics(
                    hs, zeros, solver_residual_forces_n=zeros,
                    quantity_name="symmetric_net_force_x",
                    independent_exact_reference_n=0.0,
                    independent_exact_reference_provenance=sym_prov,
                    evaluated_applicability_context=bad_solve_ctx,
                    solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
                    allow_synthetic_exact_reference_fixture=True,
                )
                self.assertFalse(rec_unrel.is_validated_bound)
                self.assertIsNone(rec_unrel.gci_error_estimate_n)

    def test_p2_r14_f1_nonzero_bias_residual_proxy_uncertainty_overflow_and_production_separation(self):
        """P2-R13-F1: Nonzero bias/residual/uncertainty, residual proxy alone, overflow metadata, production vs synthetic."""
        hs = (0.004, 0.002, 0.001)
        zeros = (0.0, 0.0, 0.0)
        sym_prov = ExactReferenceProvenance(
            reference_id="symmetry_odd_inversion_exact_zero",
            derivation_source="odd_symmetry_inversion",
            reference_value_n=0.0,
            reference_uncertainty_n=0.0,
            is_independently_verified=True,
            is_closed_form_exact=True,
            geometry_parameters={"symmetric_geometry": True},
        )

        # 1. Production registry MUST be empty and default production mode MUST fail closed even on genuine context!
        self.assertEqual(TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY, {})
        good_sym_ctx = _make_symmetric_applicability_context(hs=hs, vals=zeros, res=zeros)
        rec_prod = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=sym_prov,
            evaluated_applicability_context=good_sym_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            # Default: allow_synthetic_exact_reference_fixture=False!
        )
        self.assertFalse(rec_prod.is_validated_bound)
        self.assertFalse(rec_prod.is_asymptotic_qualified)
        self.assertIsNone(rec_prod.gci_error_estimate_n)
        self.assertEqual(rec_prod.qualification_status, "UNQUALIFIED_PRODUCTION_EXACT_REFERENCE_UNAVAILABLE_DIAGNOSTIC_ONLY")

        # 2. Algebraic residual proxy alone (even when residual == [0,0,0]) MUST NOT certify exact zero!
        rec_proxy = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=sym_prov,
            evaluated_applicability_context=good_sym_ctx,
            solver_residual_classification="ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND",
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertFalse(rec_proxy.is_validated_bound)
        self.assertIsNone(rec_proxy.gci_error_estimate_n)
        self.assertEqual(rec_proxy.qualification_status, "UNQUALIFIED_ALGEBRAIC_RESIDUAL_PROXY_NOT_CERTIFIED_BOUND")

        # 3. Genuine synthetic exact fixture (all checks verified + explicit synthetic opt-in) -> PASSES as synthetic only!
        rec_synth = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=sym_prov,
            evaluated_applicability_context=good_sym_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertTrue(rec_synth.is_validated_bound)
        self.assertTrue(rec_synth.is_asymptotic_qualified)
        self.assertEqual(rec_synth.gci_error_estimate_n, 0.0)
        self.assertEqual(rec_synth.derived_reference_n, 0.0)
        self.assertEqual(rec_synth.observed_bias_vs_reference_n, 0.0)
        self.assertEqual(rec_synth.qualification_status, "SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED")
        self.assertIn("SYNTHETIC_UNIT_TEST_FIXTURE_ONLY", rec_synth.error_estimate_classification)

        # 3b. Genuine synthetic exact fixtures for zero_voltage_trivial_bvp_exact_zero AND ideal_1d_parallel_plate_capacitor_force_x:
        #     each passes ONLY in opt-in synthetic mode and fails closed in default production mode!
        v0_ctx = _make_symmetric_applicability_context(
            hs=hs,
            vals=zeros,
            res=zeros,
            quantity_name="zero_voltage_force_x",
            dimensionality_and_idealization="EXACT_ZERO_VOLTAGE_TRIVIAL_BVP",
            excitation_voltage_v=0.0,
            boundary_condition_summary="dirichlet_all_zero_voltage",
            sign_convention="zero_voltage_electrostatic_force_x_identically_zero",
            physical_geometry={"applied_voltage_v": 0.0, "max_abs_dirichlet_bc_v": 0.0, "outer_wall_voltage_v": 0.0},
        )
        v0_prov = ExactReferenceProvenance(
            reference_id="zero_voltage_trivial_bvp_exact_zero",
            derivation_source="trivial_zero_voltage_bvp",
            reference_value_n=0.0,
            reference_uncertainty_n=0.0,
            is_independently_verified=True,
            is_closed_form_exact=True,
            geometry_parameters={"voltage_v": 0.0},
        )
        rec_v0_prod = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=zeros,
            quantity_name="zero_voltage_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=v0_prov,
            evaluated_applicability_context=v0_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
        )
        self.assertFalse(rec_v0_prod.is_validated_bound)
        rec_v0_synth = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=zeros,
            quantity_name="zero_voltage_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=v0_prov,
            evaluated_applicability_context=v0_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertTrue(rec_v0_synth.is_validated_bound)
        self.assertEqual(rec_v0_synth.qualification_status, "SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED")

        v_1n = math.sqrt(2.0 / (EPSILON_0 * 1.0 * 1.0)) * 0.01
        plate_exact_val = float(0.5 * EPSILON_0 * 1.0 * 1.0 * ((v_1n / 0.01) ** 2))
        plate_ctx = _make_ideal_1d_plate_applicability_context(
            voltage_v=v_1n,
            vals=(plate_exact_val, plate_exact_val, plate_exact_val),
        )
        plate_prov = ExactReferenceProvenance(
            reference_id="ideal_1d_parallel_plate_capacitor_force_x",
            derivation_source="closed_form_1d_parallel_plate",
            reference_value_n=plate_exact_val,
            reference_uncertainty_n=0.0,
            is_independently_verified=True,
            is_closed_form_exact=True,
            geometry_parameters={"voltage_v": v_1n, "gap_d_m": 0.01, "area_m2": 1.0, "eps_r": 1.0, "sign": 1},
        )
        rec_plate_prod = compute_multilevel_convergence_metrics(
            hs, (plate_exact_val, plate_exact_val, plate_exact_val), solver_residual_forces_n=zeros,
            quantity_name="parallel_plate_force_x",
            independent_exact_reference_n=plate_exact_val,
            independent_exact_reference_provenance=plate_prov,
            evaluated_applicability_context=plate_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
        )
        self.assertFalse(rec_plate_prod.is_validated_bound)
        rec_plate_synth = compute_multilevel_convergence_metrics(
            hs, (plate_exact_val, plate_exact_val, plate_exact_val), solver_residual_forces_n=zeros,
            quantity_name="parallel_plate_force_x",
            independent_exact_reference_n=plate_exact_val,
            independent_exact_reference_provenance=plate_prov,
            evaluated_applicability_context=plate_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertTrue(rec_plate_synth.is_validated_bound)
        self.assertEqual(rec_plate_synth.qualification_status, "SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED")

        # 4. Nonzero machine-scale bias (1e-15 N), nonzero residual (1e-15 N), nonzero reference uncertainty (1e-15 N) -> REJECT!
        bias_ctx = _make_symmetric_applicability_context(hs=hs, vals=(1e-15, 1e-15, 1e-15), res=zeros)
        rec_bias = compute_multilevel_convergence_metrics(
            hs, (1e-15, 1e-15, 1e-15), solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=sym_prov,
            evaluated_applicability_context=bias_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertFalse(rec_bias.is_validated_bound)
        self.assertIsNone(rec_bias.gci_error_estimate_n)
        self.assertAlmostEqual(rec_bias.observed_bias_vs_reference_n, 1e-15, places=22)

        res_ctx = _make_symmetric_applicability_context(hs=hs, vals=zeros, res=(1e-15, 1e-15, 1e-15))
        rec_res = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=(1e-15, 1e-15, 1e-15),
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=sym_prov,
            evaluated_applicability_context=res_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertFalse(rec_res.is_validated_bound)
        self.assertIsNone(rec_res.gci_error_estimate_n)

        unc_prov = ExactReferenceProvenance(
            reference_id="symmetry_odd_inversion_exact_zero",
            derivation_source="odd_symmetry_inversion",
            reference_value_n=0.0,
            reference_uncertainty_n=1e-15,
            is_independently_verified=True,
            is_closed_form_exact=True,
            geometry_parameters={"symmetric_geometry": True},
        )
        rec_unc = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            independent_exact_reference_provenance=unc_prov,
            evaluated_applicability_context=good_sym_ctx,
            solver_residual_classification="CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE",
            allow_synthetic_exact_reference_fixture=True,
        )
        self.assertFalse(rec_unc.is_validated_bound)
        self.assertIsNone(rec_unc.gci_error_estimate_n)
        self.assertAlmostEqual(rec_unc.reference_uncertainty_n, 1e-15, places=22)

        # 5. Malformed, nonfinite, bool, and OVERFLOWING (10**1000, -10**1000, 1e308**2) metadata -> safe fail-closed!
        overflow_cases = (
            {"reference_id": "symmetry_odd_inversion_exact_zero", "derivation_source": "s", "reference_value_n": 10**1000, "reference_uncertainty_n": 0.0, "geometry_parameters": {}},
            {"reference_id": "symmetry_odd_inversion_exact_zero", "derivation_source": "s", "reference_value_n": 0.0, "reference_uncertainty_n": 10**1000, "geometry_parameters": {}},
            {"reference_id": "symmetry_odd_inversion_exact_zero", "derivation_source": "s", "reference_value_n": "1e500", "reference_uncertainty_n": "nan", "geometry_parameters": {}},
            {"reference_id": "ideal_1d_parallel_plate_capacitor_force_x", "derivation_source": "s", "reference_value_n": 1.0, "reference_uncertainty_n": 0.0, "geometry_parameters": {"voltage_v": 1e308, "gap_d_m": 1e-300, "area_m2": 1.0, "eps_r": 1.0, "sign": 1}},
            {"reference_id": "ideal_1d_dielectric_slab_virtual_work_force_x", "derivation_source": "s", "reference_value_n": -1.0, "reference_uncertainty_n": 0.0, "geometry_parameters": {"voltage_v": 10**1000, "gap_d_m": 0.01, "lz_m": 0.1, "eps_r": 3.8}},
        )
        for bad_meta in overflow_cases:
            with self.subTest(bad_meta=bad_meta["reference_id"]):
                rec_ovf = compute_multilevel_convergence_metrics(
                    hs, zeros, solver_residual_forces_n=zeros,
                    quantity_name="symmetric_net_force_x",
                    independent_exact_reference_n=0.0,
                    independent_exact_reference_provenance=bad_meta,
                    evaluated_applicability_context=good_sym_ctx,
                    allow_synthetic_exact_reference_fixture=True,
                )
                self.assertFalse(rec_ovf.is_validated_bound)
                self.assertIsNone(rec_ovf.gci_error_estimate_n)

        # Also test overflowing independent_exact_reference_n and exact_reference_tol_n directly!
        rec_ovf_ref = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=10**1000,
            independent_exact_reference_provenance=sym_prov,
        )
        self.assertFalse(rec_ovf_ref.is_validated_bound)
        self.assertIsNone(rec_ovf_ref.gci_error_estimate_n)

        rec_ovf_tol = compute_multilevel_convergence_metrics(
            hs, zeros, solver_residual_forces_n=zeros,
            quantity_name="symmetric_net_force_x",
            independent_exact_reference_n=0.0,
            exact_reference_tol_n=10**1000,
            independent_exact_reference_provenance=sym_prov,
        )
        self.assertFalse(rec_ovf_tol.is_validated_bound)
        self.assertIsNone(rec_ovf_tol.gci_error_estimate_n)

        # 6. Preserve original [1,1,1] N, ref=2.0 N, tol=1.0 N rejection!
        rec_orig = compute_multilevel_convergence_metrics(
            hs, (1.0, 1.0, 1.0), solver_residual_forces_n=zeros,
            quantity_name="blade",
            independent_exact_reference_n=2.0,
            exact_reference_tol_n=1.0,
            independent_exact_reference_provenance=sym_prov,
        )
        self.assertFalse(rec_orig.is_validated_bound)
        self.assertFalse(rec_orig.is_asymptotic_qualified)
        self.assertIsNone(rec_orig.gci_error_estimate_n)
        self.assertAlmostEqual(rec_orig.observed_bias_vs_reference_n, 1.0, places=12)

        # 7. Governing review round updated to P2_R13_REMEDIATION
        self.assertEqual(CURRENT_GOVERNING_REVIEW, "P2_R13_REMEDIATION")
        self.assertEqual(discover_governing_review_round(), "P2_R13_REMEDIATION")

    def test_p2_r14_f2_artifact_verification_and_r10_r11_r12_r13_immutability(self):
        """P2 R14: Verify R10-R13 historical immutability, R14 artifact integrity, and tamper resistance."""
        from scripts.run_p2_r14_full_article_study import (
            R14_EVIDENCE_PATH,
            _canonical_sha256,
            verify_historical_artifacts_immutability,
            verify_r14_evidence_artifact,
        )

        hist = verify_historical_artifacts_immutability()
        for key in ("r10", "r11", "r12", "r13"):
            self.assertEqual(hist[key]["status"], "IMMUTABLE_HISTORICAL_VERIFIED")

        self.assertTrue(R14_EVIDENCE_PATH.exists(), f"Missing committed R14 evidence artifact: {R14_EVIDENCE_PATH}")
        ver = verify_r14_evidence_artifact(R14_EVIDENCE_PATH, mode="fast_dev", check_git_provenance=True)
        self.assertTrue(ver["verified"])
        self.assertEqual(ver["gate_banner"], "FAST_DEV_VERIFICATION_NOT_FULL_REGEN: PASS")

        base_art = json.loads(R14_EVIDENCE_PATH.read_text(encoding="utf-8"))
        adv = base_art["payload"]["exact_reference_adversarial_regression_evidence"]
        self.assertFalse(adv["counterexample_5e13_raw"]["is_validated_bound"])
        self.assertFalse(adv["counterexample_5e13_with_context"]["is_validated_bound"])
        self.assertEqual(adv["counterexample_5e13_with_context"]["derived_reference_n"], 0.0)
        self.assertAlmostEqual(adv["counterexample_5e13_with_context"]["observed_bias_vs_reference_n"], 5e-13, places=20)
        self.assertFalse(adv["production_default_mode_on_genuine_context"]["is_validated_bound"])
        self.assertTrue(adv["synthetic_fixture_opt_in_on_genuine_context"]["is_validated_bound"])

        def _write_rehashed(tmp_path: Path, mutated_payload: dict) -> Path:
            art = {"artifact_sha256": _canonical_sha256(mutated_payload), "payload": mutated_payload}
            tmp_path.write_text(json.dumps(art, indent=2, allow_nan=False) + "\n", encoding="utf-8")
            return tmp_path

        with tempfile.TemporaryDirectory() as tmpd:
            td = Path(tmpd)
            # Tamper 1: Substitute R13 scientific_code_sha -> MUST FAIL!
            p1 = copy.deepcopy(base_art["payload"])
            p1["provenance"]["scientific_code_sha"] = "54ec6fbc1a69b58c4ec2df038da0512bbcb8e228"
            with self.assertRaises(AssertionError):
                verify_r14_evidence_artifact(_write_rehashed(td / "t1.json", p1), mode="semantic_only", check_git_provenance=True)

            # Tamper 2: Tamper exact_reference_adversarial_regression_evidence -> MUST FAIL live recalculation!
            p2 = copy.deepcopy(base_art["payload"])
            p2["exact_reference_adversarial_regression_evidence"]["counterexample_5e13_raw"]["is_validated_bound"] = True
            with self.assertRaises(AssertionError):
                verify_r14_evidence_artifact(_write_rehashed(td / "t2.json", p2), mode="semantic_only", check_git_provenance=True)


if __name__ == "__main__":
    unittest.main()
