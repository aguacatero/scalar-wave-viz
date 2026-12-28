"""Unit and adversarial regression tests for Phase P2: Exodus patent US11511891B2 reproduction and hypothesis separation.

Validates:
    - Sourced parameter audit covering all 12 patent geometry symbols, 5-category status taxonomy,
      and dynamic synchronization of consumed_value_si with active parameters (P2-R1-F3)
    - Explicit separation of FIGS. 4–8 single-blade schematic vs FIG. 21 9-blade epoxy test article (P2-R1-F3)
    - 1-cell-thick exterior surface masks (100a, 101a, 100b), fencepost-free widths, and material-side sampling (P2-R1-F2)
    - Analytic parallel-plate capacitor Maxwell-stress benchmark (P2-R1-F4)
    - Conventional Maxwell-stress electrostatics (H0) non-tautological whole-system momentum conservation,
      non-overlapping contour-offset sweep, enclosure clearance sweep, and dielectric Korteweg-Helmholtz closure (P2-R1-F4)
    - Constrained finite 3D apparatus model with SPD CG solver convergence, opposing blade/ground forces,
      independent 3D enclosure wall reaction, computed fringing ratio, and 3D mesh refinement convergence (P2-R1-F5)
    - Patent Eq. (11) (H1) analytical uniform-field and nonuniform-field regressions proving face quadrature
      vs spatial-mean plug-in (P2-R1-F2)
    - Programmatically evaluated controls (+V vs -V, V=0, symmetric capacitor, 180-deg spatial inversion BVP,
      asymmetric wall proximity coupling) and adversarial false-positive rejection gates (P2-R1-F6, P2-R1-M1)
    - Sourced literature benchmark audit (Tajmar & Schreiber 2020 Faraday-cage precision balance vs Patent FIG. 21
      air pendulum stand, candidate confounders) (P2-R1-F1)
    - Paired evidence manifest schema 1.2.0 and byte-for-byte preservation of P0/P1 baselines
"""

from __future__ import annotations

from dataclasses import replace
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import unittest
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from exodus_patent_geometry import (
    EPSILON_0,
    INCHES_TO_METERS,
    ExodusPatentParameters,
    build_exodus_2d_grid,
    build_inverted_180_grid,
    build_symmetric_control_grid,
    get_patent_parameter_ledger,
)
from exodus_hypothesis_evaluator import (
    CURRENT_GOVERNING_REVIEW,
    FIG21_MODEL_VARIANT_DECLARED_ARTICLE_101MM,
    FIG21_MODEL_VARIANT_SHORTENED_AXIAL_SURROGATE_25MM,
    PatentFaceH13DQuadratureResult,
    VERIFIED_WHOLE_BODY_STATES,
    benchmark_analytic_parallel_plate_maxwell_stress,
    benchmark_analytic_planar_dielectric_slab_force,
    benchmark_analytic_planar_dielectric_slab_force_3d,
    calibrate_domain_clearance_uncertainty_3d,
    compare_fig21_surrogate_to_declared_article,
    compute_3d_patent_face_h1_quadrature,
    compute_direct_enclosure_wall_tractions,
    compute_direct_enclosure_wall_tractions_3d,
    compute_electric_fields,
    compute_h0_whole_apparatus_ledger,
    compute_h1_patent_prediction,
    discover_governing_review_round,
    evaluate_exodus_patent,
    evaluate_experimental_controls,
    evaluate_physical_scale_discrimination_gate,
    generate_exodus_patent_manifest,
    run_3d_enclosure_clearance_sweep,
    run_3d_end_clearance_sweep,
    run_3d_mesh_convergence_study,
    run_3d_z_mesh_convergence_study,
    run_contour_offset_sweep,
    run_enclosure_clearance_sweep,
    run_mesh_convergence_study,
    solve_exodus_electrostatics,
    solve_exodus_electrostatics_3d,
    verify_control_assertions,
)
from examples.exodus_patent_demo import format_demo_bar_chart_labels


HISTORICAL_P2_R18_PR11_ACCEPTED_TEST_COUNT = 357
HISTORICAL_P2_R18_ACCEPTANCE_REVIEW_RELPATH = os.path.join(
    "docs", "reviews", "2026-12-09-P2-CHATGPT-R18-ACCEPTANCE-REVIEW.md"
)
HISTORICAL_P2_R18_ACCEPTANCE_REVIEW_SHA256 = (
    "00c55c61fe23db1d6c46ef2122f836a7b29b43ef817c1d6989ed0570d56278ec"
)
HISTORICAL_P2_R18_PR11_DESCRIPTION_SHA256 = (
    "1baa4ad4e623a82cef126cb2259f3f948d952379566ba9f387233aeb53dba295"
)


def load_immutable_historical_p2_r18_test_count(repo_root: str) -> int:
    """Load and verify the immutable historical 357-test reference from the canonical P2 R18 acceptance archive.

    Provenance:
      - Canonical independent review #6265903736 (submitted 2026-12-09T17:37:36Z,
        reviewed candidate HEAD 04e3fae49eae7888894d68f27a21a290d19611a5,
        scientific implementation SHA f2bccf1c2d4a79732cf23682afe538cb6ac34d3a),
        archived verbatim in docs/reviews/2026-12-09-P2-CHATGPT-R18-ACCEPTANCE-REVIEW.md.
      - Merged PR #11 integrated main CI Run 48423536711 (main@548065d10b59d75a114df51b85a36cf52554526b)
        and docs/handoffs/2026-12-09-P2-MERGED-POST-MERGE-CLOSEOUT.md record the same 357-test baseline.
    """
    review_path = os.path.join(repo_root, HISTORICAL_P2_R18_ACCEPTANCE_REVIEW_RELPATH)
    if not os.path.exists(review_path):
        raise AssertionError(f"Immutable historical P2 R18 acceptance review archive missing: {review_path}")
    with open(review_path, "rb") as f:
        raw_bytes = f.read()
    actual_sha = hashlib.sha256(raw_bytes).hexdigest()
    if actual_sha != HISTORICAL_P2_R18_ACCEPTANCE_REVIEW_SHA256:
        raise AssertionError(
            "Immutable historical P2 R18 acceptance review archive SHA-256 mismatch: "
            f"expected {HISTORICAL_P2_R18_ACCEPTANCE_REVIEW_SHA256}, got {actual_sha}"
        )
    review_text = raw_bytes.decode("utf-8")
    match = re.search(r"\breported\s+(\d+)\s+tests\b", review_text)
    if match is None:
        raise AssertionError(
            "Immutable historical P2 R18 acceptance review archive missing 'reported <N> tests' reference"
        )
    archived_count = int(match.group(1))
    if archived_count != HISTORICAL_P2_R18_PR11_ACCEPTED_TEST_COUNT:
        raise AssertionError(
            f"Archived P2 R18 test count ({archived_count}) disagrees with immutable reference "
            f"({HISTORICAL_P2_R18_PR11_ACCEPTED_TEST_COUNT})"
        )
    return archived_count


def validate_historical_p2_pr_description_metadata(
    pr_text: str,
    *,
    expected_historical_test_count: int = HISTORICAL_P2_R18_PR11_ACCEPTED_TEST_COUNT,
) -> None:
    """Validate historical PR #11 description metadata against immutable P2 R18 scientific and test-count references."""
    if "in high vacuum" in pr_text.lower():
        raise AssertionError("PR description must not falsely claim Tajmar & Schreiber was in high vacuum")
    if "o = 2.0 in" in pr_text.lower():
        raise AssertionError("PR description must not conflate overlap O with ground plane width W_gnd")
    if "W_{\\text{gnd}} = 2.0" not in pr_text:
        raise AssertionError("PR description must explicitly identify W_gnd = 2.0 in")
    if "o = 0.0" not in pr_text.lower():
        raise AssertionError("PR description must state O = 0.0 m lateral offset")
    if "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION" not in pr_text:
        raise AssertionError("PR description must retain NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION")

    claimed_counts = [int(m) for m in re.findall(r"\b(\d+)\s+tests passed\b", pr_text)]
    if not claimed_counts:
        raise AssertionError(
            f"PR description must claim exact historical P2 R18 test count "
            f"({expected_historical_test_count} tests passed)"
        )
    if any(c != expected_historical_test_count for c in claimed_counts):
        raise AssertionError(
            f"PR description historical test count claim(s) {claimed_counts} do not match "
            f"immutable P2 R18 acceptance reference ({expected_historical_test_count} tests passed)"
        )


class ExodusPatentParameterAuditTests(unittest.TestCase):
    """Test source-bound parameter audit and embodiment separation for US11511891B2 (P2-R1-F3)."""

    def test_parameter_audit_contains_all_12_patent_symbols(self):
        ledger = get_patent_parameter_ledger()
        symbols = {rec.symbol for rec in ledger}

        patent_symbols = ["T", "T1", "T2", "M", "N", "O", "P", "Q", "S", "S1", "U", "V"]
        for s in patent_symbols:
            self.assertIn(s, symbols, f"Missing required patent symbol {s}")

        extra_symbols = ["epsilon_r", "r_tip", "tan_delta", "D_enclosure", "wiring_geometry"]
        for s in extra_symbols:
            self.assertIn(s, symbols, f"Missing required audit parameter {s}")

    def test_parameter_status_five_category_taxonomy(self):
        """Regression P2-R1-F3: distinguish explicit, derived, external estimate, assumption, and omitted."""
        ledger_dict = {rec.symbol: rec for rec in get_patent_parameter_ledger()}

        for sym in ["V", "P", "N", "T1", "Q", "S"]:
            self.assertEqual(
                ledger_dict[sym].status,
                "PATENT_EXPLICIT_VALUE",
                f"Symbol {sym} must be marked PATENT_EXPLICIT_VALUE",
            )

        for sym in ["S1", "T", "M"]:
            self.assertEqual(
                ledger_dict[sym].status,
                "DERIVED_FROM_PATENT",
                f"Symbol {sym} must be marked DERIVED_FROM_PATENT",
            )

        for sym in ["epsilon_r", "T2"]:
            self.assertEqual(
                ledger_dict[sym].status,
                "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
                f"Symbol {sym} must be marked EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
            )

        for sym in ["O", "U"]:
            self.assertEqual(
                ledger_dict[sym].status,
                "MODELING_ASSUMPTION",
                f"Symbol {sym} must be marked MODELING_ASSUMPTION",
            )

        for sym in ["r_tip", "tan_delta", "D_enclosure", "wiring_geometry"]:
            self.assertEqual(
                ledger_dict[sym].status,
                "PATENT_OMITTED_UNKNOWN",
                f"Symbol {sym} must be marked PATENT_OMITTED_UNKNOWN",
            )
            self.assertIn("omitted", (ledger_dict[sym].patent_reference + " " + ledger_dict[sym].notes).lower())

    def test_consumed_value_si_synchronizes_with_custom_parameters(self):
        """Regression P2-R1-F3: consumed_value_si must reflect actual solver parameters."""
        custom_params = ExodusPatentParameters(
            applied_voltage_v=18500.0,
            gap_spacing_m=0.008,
            blade_height_m=0.009,
            base_plate_thickness_m=0.003,
            ground_plane_thickness_m=0.0025,
            enclosure_margin_x_m=0.032,
            dielectric_relative_permittivity=4.2,
        )
        ledger_dict = {rec.symbol: rec for rec in get_patent_parameter_ledger(custom_params)}

        self.assertAlmostEqual(ledger_dict["V"].consumed_value_si, 18500.0)
        self.assertAlmostEqual(ledger_dict["S"].consumed_value_si, 0.008)
        self.assertAlmostEqual(ledger_dict["P"].consumed_value_si, 0.009)
        self.assertAlmostEqual(ledger_dict["S1"].consumed_value_si, 0.017)
        self.assertAlmostEqual(ledger_dict["T"].consumed_value_si, 0.020)
        self.assertAlmostEqual(ledger_dict["T2"].consumed_value_si, 0.0025)
        self.assertAlmostEqual(ledger_dict["U"].consumed_value_si, 0.032)
        self.assertAlmostEqual(ledger_dict["epsilon_r"].consumed_value_si, 4.2)

    def test_embodiment_separation_figs_4_to_8_vs_fig_21(self):
        """Regression P2-R1-F3: separate FIGS. 4-8 single-stage vacuum schematic from FIG. 21 9-blade epoxy article."""
        p_schem = ExodusPatentParameters.figs_4_to_8_schematic()
        p_fig21 = ExodusPatentParameters.fig_21_nine_blade_article()

        self.assertEqual(p_schem.embodiment_id, "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC")
        self.assertEqual(p_schem.num_blades, 1)
        self.assertAlmostEqual(p_schem.dielectric_relative_permittivity, 1.0)

        self.assertEqual(p_fig21.embodiment_id, "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE")
        self.assertEqual(p_fig21.num_blades, 9)
        self.assertAlmostEqual(p_fig21.dielectric_relative_permittivity, 3.8)
        self.assertGreater(p_fig21.base_plate_width_m, p_schem.base_plate_width_m)

    def test_sourced_dimensions_match_patent_text(self):
        ledger_dict = {rec.symbol: rec for rec in get_patent_parameter_ledger()}
        self.assertAlmostEqual(ledger_dict["P"].nominal_value_si, 0.00635, places=5)
        self.assertAlmostEqual(ledger_dict["N"].nominal_value_si, 0.00635, places=5)
        self.assertAlmostEqual(ledger_dict["S"].nominal_value_si, 0.00635, places=5)
        self.assertAlmostEqual(ledger_dict["T1"].nominal_value_si, 0.00127, places=5)
        self.assertAlmostEqual(ledger_dict["Q"].nominal_value_si, 0.1016, places=4)
        self.assertAlmostEqual(ledger_dict["S1"].nominal_value_si, 0.0127, places=5)


class ExodusGridAndSurfaceMaskTests(unittest.TestCase):
    """Test 2D discretization, exterior 1-cell surface masks, and fencepost-free widths (P2-R1-F2, P2-R1-F3)."""

    def setUp(self):
        self.params = ExodusPatentParameters(
            applied_voltage_v=25000.0,
            num_blades=1,
            dx_m=0.001,
            dy_m=0.001,
        )
        self.grid = build_exodus_2d_grid(self.params)

    def test_conductor_masks_are_disjoint(self):
        self.assertFalse(np.any(self.grid.mask_blade_101 & self.grid.mask_ground_102))
        self.assertFalse(np.any(self.grid.mask_blade_101 & self.grid.mask_enclosure_box))
        self.assertFalse(np.any(self.grid.mask_ground_102 & self.grid.mask_enclosure_box))

    def test_surface_masks_are_strictly_one_cell_thick_exterior_boundaries(self):
        """Regression P2-R1-F2: surface masks 100a, 101a, 100b must be 1-cell exterior boundary layers."""
        # Proximal tip 100a must occupy exactly 1 x-column
        ix_100a = np.unique(np.where(self.grid.mask_proximal_100a)[1])
        self.assertEqual(len(ix_100a), 1, "mask_proximal_100a must be strictly 1 cell thick in X")

        # Distal rear 101a must occupy exactly 1 x-column (the right-most column of the base plate)
        ix_101a = np.unique(np.where(self.grid.mask_distal_101a)[1])
        self.assertEqual(len(ix_101a), 1, "mask_distal_101a must be strictly 1 cell thick in X")

        # Every cell in 100a, 101a, 100b must be adjacent to at least one non-blade exterior cell
        blade = self.grid.mask_blade_101
        has_exterior_neighbor = np.zeros_like(blade)
        has_exterior_neighbor[1:-1, 1:-1] = (
            (~blade[1:-1, 2:])
            | (~blade[1:-1, :-2])
            | (~blade[2:, 1:-1])
            | (~blade[:-2, 1:-1])
        )
        for name, s_mask in [
            ("100a", self.grid.mask_proximal_100a),
            ("101a", self.grid.mask_distal_101a),
            ("100b", self.grid.mask_connecting_100b),
        ]:
            self.assertTrue(np.any(s_mask), f"Surface mask {name} must be non-empty")
            self.assertTrue(
                np.all(has_exterior_neighbor[s_mask]),
                f"Surface mask {name} contains interior solid cells not on the conductor boundary!",
            )

    def test_ground_plane_thickness_parameter_affects_ground_mask(self):
        """Regression P2-R1-F3: ground_plane_thickness_m must control ground electrode mask thickness."""
        g_thin = build_exodus_2d_grid(ExodusPatentParameters(ground_plane_thickness_m=0.001, dx_m=0.001, dy_m=0.001))
        g_thick = build_exodus_2d_grid(ExodusPatentParameters(ground_plane_thickness_m=0.004, dx_m=0.001, dy_m=0.001))

        nx_thin = len(np.unique(np.where(g_thin.mask_ground_102)[1]))
        nx_thick = len(np.unique(np.where(g_thick.mask_ground_102)[1]))
        self.assertEqual(nx_thin, 1)
        self.assertEqual(nx_thick, 4)

    def test_boundary_face_samples_are_strictly_outside_conductors(self):
        """Regression P2-R1-F2: sample points for face integration must never be inside conductors."""
        for face in self.grid.boundary_faces:
            self.assertFalse(np.any(self.grid.mask_blade_101[face.sample_iy_ext, face.sample_ix_ext]))
            self.assertFalse(np.any(self.grid.mask_ground_102[face.sample_iy_ext, face.sample_ix_ext]))
            self.assertFalse(np.any(self.grid.mask_enclosure_box[face.sample_iy_ext, face.sample_ix_ext]))

    def test_boundary_face_widths_have_no_fencepost_bias(self):
        """Regression P2-R1-F2: face widths must equal n_cells * dy without +1 fencepost inflation."""
        face_100a = next(f for f in self.grid.boundary_faces if f.face_name == "proximal_tip_100a")
        face_101a = next(f for f in self.grid.boundary_faces if f.face_name == "distal_rear_101a")

        # At dy = 1.0 mm, base_plate_width_m = 30.0 mm -> exactly 30 cells -> 0.0300 m (not 0.031 m)
        self.assertAlmostEqual(face_101a.length_m, 0.030, places=6)
        self.assertEqual(len(face_101a.sample_iy_ext), 30)
        # At dy = 1.0 mm, blade_thickness_m = 1.5 mm -> round(1.5) = 2 cells -> 0.002 m
        self.assertEqual(len(face_100a.sample_iy_ext) * self.grid.dy, face_100a.length_m)


class ExodusConventionalElectrostaticsH0Tests(unittest.TestCase):
    """Test conventional Maxwell-stress accounting (Model H0) and analytic benchmarks (P2-R1-F4)."""

    def setUp(self):
        self.params = ExodusPatentParameters(
            applied_voltage_v=25000.0,
            num_blades=1,
            dx_m=0.0006,
            dy_m=0.0006,
        )
        self.result = evaluate_exodus_patent(self.params)

    def test_analytic_parallel_plate_capacitor_maxwell_stress_benchmark(self):
        """Regression P2-R1-F4: verify Maxwell stress integrator against exact 1D parallel-plate solution."""
        bench = benchmark_analytic_parallel_plate_maxwell_stress(
            voltage_v=10000.0, gap_d_m=0.006, plate_width_m=0.060, dx_m=0.0005
        )
        self.assertLess(bench["field_relative_error"], 1e-6)
        self.assertLess(bench["pressure_relative_error"], 1e-6)
        self.assertLess(bench["blade_force_n_per_m"], -0.1)
        self.assertGreater(bench["ground_force_n_per_m"], 0.1)
        self.assertAlmostEqual(
            bench["blade_force_n_per_m"] + bench["ground_force_n_per_m"], 0.0, places=10
        )
        self.assertLess(abs(bench["net_system_force_n_per_m"]), 1e-10)

    def test_analytic_dielectric_slab_benchmark_and_virtual_work(self):
        """Regression P2-R3-F3: verify dielectric force across analytical virtual work, numerical virtual work, and contour stress."""
        bench = benchmark_analytic_planar_dielectric_slab_force(
            voltage_v=1000.0, eps_r=3.8, gap_d_m=0.010, dx_m=0.0005, lz_m=0.100
        )
        self.assertEqual(
            bench.benchmark_status,
            "INDEPENDENT_DIELECTRIC_BENCHMARK_CONTOURS_AND_VIRTUAL_WORK_AGREE",
        )
        # Numerical contour stress and virtual-work perturbation agree tightly (< 5%)
        self.assertLess(bench.relative_difference_contour_to_virtual_work, 0.05)
        # Both agree with idealized 1D analytical formula (< 15% due to 2D fringing)
        self.assertLess(bench.relative_difference_contour_to_analytic, 0.15)
        self.assertLess(bench.numerical_contour_stress_force_n, 0.0)
        self.assertLess(bench.numerical_virtual_work_force_n, 0.0)
        self.assertLess(bench.analytic_virtual_work_force_n, 0.0)

    def test_3d_independent_dielectric_reaction_and_virtual_work_benchmark(self):
        """Regression P2-R4-F3: 3D dielectric reaction validated via virtual work and Korteweg-Helmholtz traction."""
        bench3d = benchmark_analytic_planar_dielectric_slab_force_3d(
            voltage_v=1000.0, eps_r=3.8, gap_d_m=0.010, dx_m=0.001, lz_m=0.040, delta_cells=1
        )
        self.assertEqual(
            bench3d.benchmark_status,
            "PROVISIONAL_3D_DIELECTRIC_BENCHMARK_APPROXIMATE_AGREEMENT",
        )
        # Numerical contour stress and 3D virtual work agree tightly (< 8%)
        self.assertLess(bench3d.relative_difference_contour_to_virtual_work, 0.08)
        # Direct interface traction matches contour direction and magnitude within Cartesian staircasing limits (< 35%)
        self.assertLess(bench3d.relative_difference_interface_to_contour, 0.35)
        self.assertLess(bench3d.numerical_contour_stress_force_n, 0.0)
        self.assertLess(bench3d.numerical_virtual_work_force_n, 0.0)
        self.assertLess(bench3d.numerical_interface_traction_force_n, 0.0)
        self.assertLess(bench3d.analytic_virtual_work_force_n, 0.0)

    def test_laplace_solver_converges_to_small_residual(self):
        self.assertLess(self.result.solver_residual, 1e-8)

    def test_internal_electrode_forces_are_opposing(self):
        ledger = self.result.h0_ledger
        self.assertLess(ledger.blade_force_x.force_per_length_n_per_m, 0.0)
        self.assertGreater(ledger.ground_force_x.force_per_length_n_per_m, 0.0)

    def test_direct_enclosure_wall_traction_matches_inner_contour_reaction(self):
        """Regression P2-R1-F4: direct wall traction must match inner contour reaction."""
        ledger = self.result.h0_ledger
        f_contour = -ledger.enclosure_inner_contour_force_x.force_per_length_n_per_m
        f_wall = ledger.enclosure_direct_wall_force_x.total_enclosure_force_x_n_per_m

        rel_diff = abs(f_contour - f_wall) / (abs(f_contour) + 1e-12)
        self.assertLess(rel_diff, 0.01)

    def test_non_tautological_whole_system_momentum_conservation(self):
        """Regression P2-R1-F4: net_system_force_x must sum direct wall traction (non-tautological)."""
        ledger = self.result.h0_ledger
        f_sum = (
            ledger.blade_force_x.force_per_length_n_per_m
            + ledger.ground_force_x.force_per_length_n_per_m
            + ledger.dielectric_force_x.force_per_length_n_per_m
            + ledger.enclosure_direct_wall_force_x.total_enclosure_force_x_n_per_m
        )
        self.assertAlmostEqual(ledger.net_system_force_x.force_per_length_n_per_m, f_sum, places=12)
        self.assertGreater(abs(f_sum), 0.0, "Independent numerical sum must not be a hardcoded tautological 0.0")
        self.assertTrue(ledger.is_momentum_conserved)
        self.assertLess(ledger.residual_3d_extruded_n, 5e-4)
        self.assertLess(ledger.relative_residual_to_blade_force, 0.005)

    def test_non_overlapping_contour_offset_sweep_invariance(self):
        """Regression P2-R1-F4: contours must remain strictly disjoint in the gap and path-independent."""
        grid = self.result.grid
        ex = self.result.e_field_x_v_per_m
        ey = self.result.e_field_y_v_per_m

        for c in (1, 2, 3, 4, 5):
            led = compute_h0_whole_apparatus_ledger(grid, ex, ey, contour_offset=c)
            # Ground right contour index must remain strictly left of blade left contour index
            self.assertLess(led.ground_force_x.ix_max, led.blade_force_x.ix_min)

        rows = run_contour_offset_sweep(grid, ex, ey, offsets=(2, 3, 4))
        f_blades = [r["blade_force_x_n_per_m"] for r in rows]
        max_spread = (max(f_blades) - min(f_blades)) / abs(np.mean(f_blades))
        self.assertLess(max_spread, 0.015, f"Contour spread {max_spread:.4f} exceeds 1.5%")

    def test_enclosure_clearance_sensitivity_sweep(self):
        """Regression P2-R1-F4: quantify wall coupling decay with increasing enclosure clearance U."""
        rows = run_enclosure_clearance_sweep(clearances_m=(0.015, 0.025, 0.040))
        wall_mags = [abs(r["enclosure_wall_force_x_n_per_m"]) for r in rows]
        self.assertGreater(wall_mags[0], wall_mags[1])
        self.assertGreater(wall_mags[1], wall_mags[2])
        for r in rows:
            self.assertLess(abs(r["net_system_force_x_n_per_m"]), 0.005)

    def test_nonuniform_dielectric_korteweg_helmholtz_reaction_closure(self):
        """Regression P2-R1-F4: potted dielectric (eps_r > 1) must include dielectric body force for conservation."""
        p_diel = ExodusPatentParameters(
            applied_voltage_v=25000.0,
            num_blades=1,
            dielectric_relative_permittivity=3.8,
            dx_m=0.001,
            dy_m=0.001,
        )
        g_diel = build_exodus_2d_grid(p_diel)
        pot, _, _ = solve_exodus_electrostatics(g_diel)
        ex, ey, _ = compute_electric_fields(g_diel, pot)
        ledger = compute_h0_whole_apparatus_ledger(g_diel, ex, ey)

        self.assertNotEqual(ledger.dielectric_force_x.force_per_length_n_per_m, 0.0)
        self.assertTrue(ledger.is_momentum_conserved)
        self.assertLess(ledger.relative_residual_to_blade_force, 0.01)


class ExodusFinite3DModelTests(unittest.TestCase):
    """Test constrained finite 3D apparatus model and 3D mesh convergence (P2-R1-F5, P2-R2-F1..F3)."""

    def test_finite_3d_model_solver_convergence_opposing_forces_and_conservation(self):
        """Regression P2-R1-F5, P2-R2-F2, P2-R2-F3: 3D solver must converge, produce opposing forces, and direct walls."""
        params = ExodusPatentParameters(applied_voltage_v=25000.0, num_blades=1)
        res_3d = solve_exodus_electrostatics_3d(params)

        # 1. Distinguish linear algebra solver residual from discrete momentum closure residual
        self.assertLess(res_3d.solver_residual, 1e-8, "3D SPD CG solver must converge to < 1e-8")
        self.assertLess(
            res_3d.solver_residual,
            1e-7,
            "Linear algebra residual must be orders of magnitude below force residual",
        )

        # 2. Opposing physical electrode forces
        self.assertLess(res_3d.finite_3d_blade_force_x_n, -0.02, "3D blade must be attracted in -x toward ground")
        self.assertGreater(res_3d.finite_3d_ground_force_x_n, 0.02, "3D ground must be attracted in +x toward blade")

        # 3. Direct 6-wall electrostatic surface traction matches diagnostic contour
        self.assertLess(
            res_3d.finite_3d_direct_wall_to_contour_agreement_rel,
            0.01,
            "Direct 6-wall traction must agree with diagnostic inner contour flux to < 1%",
        )

        # 4. Strict scientific tolerance gate against target patent effect scale (237 uN)
        # Coarse grid (dx=2mm) net residual (~593 uN) exceeds 237 uN budget, so it must NOT pass as conserved!
        self.assertGreater(
            abs(res_3d.finite_3d_net_system_force_x_n),
            res_3d.target_effect_scale_n,
            "Coarse 3D grid net residual exceeds 237 uN patent target scale",
        )
        self.assertFalse(
            res_3d.finite_3d_is_conserved,
            "Coarse 3D grid must fail conservation gate when residual exceeds 237 uN budget (P2-R2-F2)",
        )
        self.assertEqual(
            res_3d.finite_3d_conservation_status,
            "RESIDUAL_EXCEEDS_TARGET_EFFECT_SCALE_AT_COARSE_RESOLUTION",
        )

        # 5. Fringing ratio must be genuinely computed from 3D/2D ratio
        expected_ratio = res_3d.finite_3d_blade_force_x_n / res_3d.extruded_2d_blade_force_at_matched_dx_n
        self.assertAlmostEqual(res_3d.end_fringing_ratio_3d_to_extruded_2d, expected_ratio, places=12)
        self.assertGreater(res_3d.end_fringing_ratio_3d_to_extruded_2d, 0.85)
        self.assertLess(res_3d.end_fringing_ratio_3d_to_extruded_2d, 1.05)

    def test_finite_3d_mesh_refinement_convergence(self):
        """Regression P2-R2-F1, P2-R4-F1 & P2-R5-F1: commensurate fixed-geometry 3D refinement, ground thickness, and H1 face quantities."""
        results = run_3d_mesh_convergence_study(
            subdivisions=(1, 2, 3),
            h0_lateral_m=0.00127,
            dz_m=0.00254,
        )
        self.assertEqual(len(results), 3)

        for r in results:
            self.assertLess(r.solver_residual, 1e-8)
            self.assertLess(r.finite_3d_blade_force_x_n, 0.0)
            self.assertGreater(r.finite_3d_ground_force_x_n, 0.0)
            self.assertLess(r.finite_3d_enclosure_direct_wall_force_x_n, 0.0)
            self.assertGreater(abs(r.finite_3d_net_system_force_x_n), 0.0)

            # Fixed-geometry commensurate ratios must be exactly 1.0000 across all levels (P2-R4-F1)
            self.assertAlmostEqual(r.tip_width_discretization_ratio, 1.0, places=4)
            self.assertAlmostEqual(r.gap_discretization_ratio, 1.0, places=4)
            self.assertAlmostEqual(r.blade_pitch_discretization_ratio, 1.0, places=4)
            self.assertAlmostEqual(r.ground_width_discretization_ratio, 1.0, places=4)
            self.assertAlmostEqual(r.z_extent_discretization_ratio, 1.0, places=4)

            # Ground electrode thickness tracking (P2-R5-F1 & P2-R6-F1)
            # Sourced copper tape backing T2 = 0.25 mm (EXTERNAL_ESTIMATE_FOR_UNSPECIFIED)
            # On Cartesian mesh with dx > T2, 1-cell representation gives actual thickness dx,
            # yielding discretization ratios: dx / 0.00025 (5.08 at level 1, 2.54 at level 2, 1.693 at level 3)
            self.assertEqual(r.target_ground_thickness_m, 0.00025)
            self.assertGreater(r.actual_ground_thickness_m, 0.0)
            self.assertAlmostEqual(
                r.ground_thickness_discretization_ratio,
                r.actual_ground_thickness_m / 0.00025,
                places=3,
            )

            # Multi-body H1 face surface quantities recorded (P2-R5-F4)
            self.assertGreater(r.h1_3d_proximal_area_m2, 0.0)
            self.assertGreater(r.h1_3d_distal_area_m2, 0.0)
            self.assertGreater(r.h1_3d_e2_integral_proximal_tip_v2_m, 0.0)
            self.assertGreater(r.h1_3d_e2_integral_distal_base_v2_m, 0.0)
            # On single blade, distal area (30.97 cm^2) is 24x tip area (1.29 cm^2), so distal integral dominates
            # making literal Eq. (11) positive (+0.065 N), opposing claimed forward thrust
            self.assertGreater(r.h1_3d_literal_patent_eq11_force_n, 0.0)
            self.assertAlmostEqual(
                r.h1_3d_half_factor_corrected_force_n,
                0.5 * r.h1_3d_literal_patent_eq11_force_n,
                places=9,
            )

        # Discretization ratios across the 3 levels reflect thinning toward physical 0.25 mm (P2-R6-F1)
        self.assertAlmostEqual(results[0].ground_thickness_discretization_ratio, 5.08, places=2)
        self.assertAlmostEqual(results[1].ground_thickness_discretization_ratio, 2.54, places=2)
        self.assertAlmostEqual(results[2].ground_thickness_discretization_ratio, 1.693, places=2)

        # Monotone change between successive refinement levels
        self.assertGreater(results[1].relative_change_blade_to_prev, 0.0)
        self.assertGreater(results[2].relative_change_blade_to_prev, 0.0)

        # Richardson extrapolation and observed order
        finest = results[-1]
        self.assertLess(finest.richardson_extrapolated_blade_3d_n, -0.05)
        self.assertGreater(finest.estimated_discretization_error_percent, 0.0)
        self.assertIn(
            finest.observed_order_status,
            ("UNQUALIFIED_OUT_OF_RANGE_OBSERVED_ORDER", "NON_ASYMPTOTIC_FRACTIONAL_ORDER_CORNER_SINGULARITY"),
        )
        self.assertGreater(finest.mesh_force_discretization_uncertainty_n, 0.0)

        # Post-refinement production discrimination gate evaluation (P2-R5-F2)
        # Fails closed because omitted model parameters are unbounded and whole-body status is unverified
        self.assertEqual(
            finest.physical_scale_discrimination_status,
            "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION",
        )
        self.assertFalse(finest.finite_3d_is_conserved)

    def test_finite_3d_z_mesh_refinement_and_full_3d_discretization_bounds(self):
        """Regression P2-R5-F1, P2-R6-F1 & P2-R7-F4: isolate and bound longitudinal z-grid sensitivity and full 3D refinement."""
        z_results = run_3d_z_mesh_convergence_study(
            subdivisions=(1, 2),
            dx_3d_m=0.00127,
            dz0_m=0.00254,
        )
        self.assertEqual(len(z_results), 2)
        self.assertGreater(z_results[1].relative_change_blade_to_prev, 0.0)
        self.assertLess(z_results[1].relative_change_blade_to_prev, 0.05)

        # Numerical longitudinal discretization uncertainty bound in Newtons (P2-R6-F1 & P2-R7-F4)
        self.assertIsNotNone(z_results[1].z_mesh_discretization_uncertainty_n)
        u_z = z_results[1].z_mesh_discretization_uncertainty_n
        delta_f = abs(z_results[1].finite_3d_blade_force_x_n - z_results[0].finite_3d_blade_force_x_n)
        self.assertAlmostEqual(u_z, delta_f, places=6)
        self.assertGreater(u_z, 2.37e-5)  # Exceeds 23.7 uN threshold, correctly demonstrating why coarse grids fail closed
        self.assertIsNotNone(z_results[1].axial_grid_sensitivity_estimate_n)
        self.assertAlmostEqual(z_results[1].axial_grid_sensitivity_estimate_n, u_z, places=6)
        self.assertIn("axial_grid_sensitivity_estimate_n", z_results[1].uncertainty_budget_summary)
        self.assertAlmostEqual(z_results[1].uncertainty_budget_summary["axial_grid_sensitivity_estimate_n"], u_z, places=6)

        # Full 3D simultaneous refinement (lateral and longitudinal)
        full3d_results = run_3d_mesh_convergence_study(
            subdivisions=(1, 2),
            h0_lateral_m=0.00127,
            dz_m=0.00254,
            refine_z=True,
        )
        self.assertEqual(len(full3d_results), 2)
        self.assertAlmostEqual(full3d_results[0].z_extent_discretization_ratio, 1.0, places=4)
        self.assertAlmostEqual(full3d_results[1].z_extent_discretization_ratio, 1.0, places=4)
        self.assertGreater(full3d_results[1].relative_change_blade_to_prev, 0.0)

    def test_fig21_nine_blade_multilevel_mesh_convergence(self):
        """Regression P2-R5-F1, P2-R6-F1 & P2-R7-F1: 3-level fixed-geometry force convergence on FIG. 21 nine-blade potted article."""
        p21 = replace(
            ExodusPatentParameters.fig_21_nine_blade_article(),
            enclosure_margin_x_m=0.015,
            enclosure_margin_y_m=0.015,
            enclosure_margin_z_m=0.010,
            blade_length_m=0.0254,
        )
        results21 = run_3d_mesh_convergence_study(
            subdivisions=(1, 2, 3),
            base_params=p21,
            h0_lateral_m=0.00127,
            dz_m=0.00254,
            refine_z=True,
        )
        self.assertEqual(len(results21), 3)

        # Predeclared per-body bounds for each level (P2-R7-F1)
        expected_bounds = [
            # Level 1 (dx=1.27mm, dz=2.54mm)
            {
                "blade_min": -0.185, "blade_max": -0.165,
                "ground_min": 0.175, "ground_max": 0.195,
                "dielectric_min": 0.020, "dielectric_max": 0.025,
                "wall_min": -0.012, "wall_max": -0.007,
                "net_min": 0.022, "net_max": 0.027,
            },
            # Level 2 (dx=0.635mm, dz=1.27mm)
            {
                "blade_min": -0.225, "blade_max": -0.205,
                "ground_min": 0.220, "ground_max": 0.240,
                "dielectric_min": 0.020, "dielectric_max": 0.025,
                "wall_min": -0.013, "wall_max": -0.009,
                "net_min": 0.024, "net_max": 0.029,
            },
            # Level 3 (dx=0.4233mm, dz=0.8467mm)
            {
                "blade_min": -0.240, "blade_max": -0.220,
                "ground_min": 0.235, "ground_max": 0.255,
                "dielectric_min": 0.020, "dielectric_max": 0.025,
                "wall_min": -0.015, "wall_max": -0.011,
                "net_min": 0.025, "net_max": 0.030,
            },
        ]

        level_table = []
        for idx, (r, bounds) in enumerate(zip(results21, expected_bounds)):
            self.assertEqual(r.num_blades, 9)
            self.assertEqual(r.fig21_model_variant, FIG21_MODEL_VARIANT_SHORTENED_AXIAL_SURROGATE_25MM)

            # Record level data
            row = {
                "level": idx + 1,
                "h_m": r.dx_m,
                "blade_force_n": r.finite_3d_blade_force_x_n,
                "ground_force_n": r.finite_3d_ground_force_x_n,
                "dielectric_force_n": r.finite_3d_dielectric_force_x_n,
                "direct_wall_force_n": r.finite_3d_enclosure_direct_wall_force_x_n,
                "net_residual_n": r.finite_3d_net_system_force_x_n,
                "h1_proximal_e2": r.h1_3d_e2_integral_proximal_tip_v2_m,
                "h1_distal_e2": r.h1_3d_e2_integral_distal_base_v2_m,
            }
            level_table.append(row)

            # Assert predeclared per-body bounds
            self.assertGreaterEqual(r.finite_3d_blade_force_x_n, bounds["blade_min"])
            self.assertLessEqual(r.finite_3d_blade_force_x_n, bounds["blade_max"])
            self.assertGreaterEqual(r.finite_3d_ground_force_x_n, bounds["ground_min"])
            self.assertLessEqual(r.finite_3d_ground_force_x_n, bounds["ground_max"])
            self.assertGreaterEqual(r.finite_3d_dielectric_force_x_n, bounds["dielectric_min"])
            self.assertLessEqual(r.finite_3d_dielectric_force_x_n, bounds["dielectric_max"])
            self.assertGreaterEqual(r.finite_3d_enclosure_direct_wall_force_x_n, bounds["wall_min"])
            self.assertLessEqual(r.finite_3d_enclosure_direct_wall_force_x_n, bounds["wall_max"])
            self.assertGreaterEqual(r.finite_3d_net_system_force_x_n, bounds["net_min"])
            self.assertLessEqual(r.finite_3d_net_system_force_x_n, bounds["net_max"])

            self.assertAlmostEqual(r.tip_width_discretization_ratio, 1.0, places=4)
            self.assertAlmostEqual(r.gap_discretization_ratio, 1.0, places=4)
            self.assertAlmostEqual(r.blade_pitch_discretization_ratio, 1.0, places=4)
            self.assertAlmostEqual(r.z_extent_discretization_ratio, 1.0, places=4)
            self.assertEqual(
                r.whole_body_3d_mechanical_accounting,
                "UNVERIFIED_PENDING_CONFORMING_INTERFACE_MESHING",
            )
            self.assertFalse(r.finite_3d_is_conserved)

        # Monotone per-body convergence across levels
        self.assertGreater(results21[1].relative_change_blade_to_prev, 0.0)
        self.assertLess(results21[1].relative_change_blade_to_prev, 0.25)
        self.assertGreater(results21[2].relative_change_blade_to_prev, 0.0)
        self.assertLess(results21[2].relative_change_blade_to_prev, 0.10)

        # Ground sheet non-asymptotic coarse-grid thinning (P2-R7-F1)
        # Ground plane thickness is 0.25 mm (0.00025 m); cell sizes are 1.27 mm, 0.635 mm, 0.4233 mm
        # Ratios h / t_ground: 5.08, 2.54, 1.693 (> 1.0), explaining fractional convergence order
        self.assertAlmostEqual(p21.ground_plane_thickness_m, 0.00025, places=6)
        ratios = [r.dx_m / p21.ground_plane_thickness_m for r in results21]
        self.assertAlmostEqual(ratios[0], 5.08, places=2)
        self.assertAlmostEqual(ratios[1], 2.54, places=2)
        self.assertAlmostEqual(ratios[2], 1.693, places=2)
        self.assertTrue(all(ratio > 1.0 for ratio in ratios))

        # Observed fractional order stability (P2-R9-F4 updated status classification)
        finest21 = results21[-1]
        self.assertIsNotNone(finest21.observed_order_p)
        self.assertGreater(finest21.observed_order_p, 0.5)
        self.assertLess(finest21.observed_order_p, 1.0)
        self.assertIn(
            finest21.observed_order_status,
            ("QUALIFIED_ASYMPTOTIC_RICHARDSON_GCI_ESTIMATE", "NON_ASYMPTOTIC_FRACTIONAL_ORDER_CORNER_SINGULARITY"),
        )

        # Finding P2-R8-F1: Assert inter-level per-body differences Delta F_k > 23.7 uN (fail closed against discrimination budget)
        discrimination_budget_n = 2.37e-5
        for k in range(len(results21) - 1):
            r_k = results21[k]
            r_next = results21[k + 1]
            delta_blade = abs(r_next.finite_3d_blade_force_x_n - r_k.finite_3d_blade_force_x_n)
            delta_ground = abs(r_next.finite_3d_ground_force_x_n - r_k.finite_3d_ground_force_x_n)
            delta_net = abs(r_next.finite_3d_net_system_force_x_n - r_k.finite_3d_net_system_force_x_n)
            self.assertGreater(
                delta_blade,
                discrimination_budget_n,
                f"Level {k+1}->{k+2} blade difference {delta_blade} N must exceed 23.7 uN discrimination threshold",
            )
            self.assertGreater(
                delta_ground,
                discrimination_budget_n,
                f"Level {k+1}->{k+2} ground difference {delta_ground} N must exceed 23.7 uN discrimination threshold",
            )
            self.assertGreater(
                delta_net,
                discrimination_budget_n,
                f"Level {k+1}->{k+2} net difference {delta_net} N must exceed 23.7 uN discrimination threshold",
            )

    def test_fig21_surrogate_to_declared_article_transfer_scaling(self):
        """Regression P2-R7-F1 & P2-R8-F1: Transfer scaling across 3 lengths between surrogate and declared article."""
        comp = compare_fig21_surrogate_to_declared_article(
            dx_m=0.00127,
            dy_m=0.00127,
            dz_m=0.00254,
            blade_lengths_m=(0.0254, 0.0508, 0.1016),
        )
        self.assertEqual(comp["surrogate_variant"], FIG21_MODEL_VARIANT_SHORTENED_AXIAL_SURROGATE_25MM)
        self.assertEqual(comp["declared_variant"], FIG21_MODEL_VARIANT_DECLARED_ARTICLE_101MM)
        self.assertEqual(comp["transfer_validation_status"], "SINGLE_GRID_EMPIRICAL_LINEAR_FIT_OBSERVATION")
        self.assertEqual(len(comp["blade_lengths_m"]), 3)
        self.assertEqual(len(comp["blade_forces_n"]), 3)
        self.assertEqual(len(comp["ground_forces_n"]), 3)
        self.assertEqual(len(comp["dielectric_forces_n"]), 3)
        self.assertEqual(len(comp["wall_forces_n"]), 3)
        self.assertEqual(len(comp["net_forces_n"]), 3)
        self.assertEqual(len(comp["h1_predicted_forces_n"]), 3)

        # 3-length linear regression R^2 > 0.99 and max fit residual < 50 uN
        self.assertGreater(comp["linear_fit_r2"], 0.99)
        self.assertLess(comp["max_fit_residual_n"], 5.0e-5)

        self.assertAlmostEqual(comp["length_ratio"], 4.0, places=4)
        # Force scales approximately 4x (observed ~4.128x due to constant end-cap fringing)
        self.assertGreater(comp["force_ratio"], 3.8)
        self.assertLess(comp["force_ratio"], 4.3)
        # Core linear force density is large negative attraction
        self.assertLess(comp["interior_force_per_m"], -5.0)
        self.assertGreater(comp["interior_force_per_m"], -8.0)
        # End cap relief is positive force reducing blade attraction
        self.assertGreater(comp["end_caps_relief_force_n"], 0.0)
        # Relief fraction is small (< 5% of total article force)
        self.assertLess(comp["end_fringing_effect_percent"], 5.0)

    def test_3d_direct_six_wall_surface_traction_matches_inner_contour(self):
        """Regression P2-R2-F3: direct 6-wall electrostatic surface traction matches diagnostic contour."""
        params = ExodusPatentParameters.figs_4_to_8_schematic()
        res = solve_exodus_electrostatics_3d(params, dx_3d_m=0.0015, dy_3d_m=0.0015, dz_3d_m=0.0030)
        walls = res.finite_3d_direct_wall_tractions

        # Tractions exist on all faces
        self.assertNotEqual(walls.left_wall_force_x_n, 0.0)
        self.assertNotEqual(walls.right_wall_force_x_n, 0.0)
        self.assertNotEqual(walls.total_enclosure_force_x_n, 0.0)

        # Direct 6-wall sum matches inner contour outward stress flux to < 0.5% at 1.5mm
        self.assertLess(res.finite_3d_direct_wall_to_contour_agreement_rel, 0.005)

    def test_adversarial_rejection_of_unconverged_or_permissive_3d_force(self):
        """Regression P2-R2-F2: reject arbitrary permissive threshold (1500 uN); enforce 237 uN budget."""
        params = ExodusPatentParameters(applied_voltage_v=25000.0, num_blades=1)
        res_3d = solve_exodus_electrostatics_3d(params, dx_3d_m=0.002, dy_3d_m=0.002, dz_3d_m=0.004)

        # If an unprincipled 1500 uN threshold were used, it would erroneously claim conservation
        erroneous_permissive_gate = abs(res_3d.finite_3d_net_system_force_x_n) < 1.5e-3
        self.assertTrue(erroneous_permissive_gate, "Coarse grid would erroneously pass under 1500 uN")

        # But principled scientific gate against 237 uN target effect scale rejects it
        self.assertFalse(
            res_3d.finite_3d_is_conserved,
            "Must reject coarse grid momentum conservation when residual exceeds 237 uN",
        )
        self.assertEqual(
            res_3d.finite_3d_conservation_status,
            "RESIDUAL_EXCEEDS_TARGET_EFFECT_SCALE_AT_COARSE_RESOLUTION",
        )

    def test_3d_enclosure_clearance_and_end_margin_sweeps(self):
        """Regression P2-R2-F1: sweep domain clearance U and end clearance Z in 3D."""
        u_sweep = run_3d_enclosure_clearance_sweep(clearance_multipliers=(1.0, 1.5))
        self.assertEqual(len(u_sweep), 2)
        for row in u_sweep:
            self.assertIn("blade_force_x_n", row)
            self.assertIn("enclosure_wall_force_x_n", row)
            self.assertLess(row["blade_force_x_n"], 0.0)

        z_sweep = run_3d_end_clearance_sweep(margin_z_values=(0.015, 0.025))
        self.assertEqual(len(z_sweep), 2)
        for row in z_sweep:
            self.assertIn("end_fringing_ratio", row)
            self.assertGreater(row["end_fringing_ratio"], 0.8)

    def test_3d_nine_blade_epoxy_test_article_solve(self):
        """Regression P2-R2-F1 & P2-R5-F3: solve 3D model for FIG. 21 9-blade potted article with provisional dielectric accounting."""
        p21 = ExodusPatentParameters.fig_21_nine_blade_article()
        res21 = solve_exodus_electrostatics_3d(p21, dx_3d_m=0.003, dy_3d_m=0.003, dz_3d_m=0.006)

        self.assertEqual(res21.num_blades, 9)
        self.assertEqual(
            res21.dielectric_force_status,
            "PROVISIONAL_3D_APPROXIMATE_INTERFACE_AND_CONTOUR_DIFF",
        )
        self.assertIsNone(res21.finite_3d_dielectric_virtual_work_x_n)
        self.assertIsNotNone(res21.finite_3d_dielectric_interface_to_contour_agreement_rel)
        self.assertGreater(res21.finite_3d_dielectric_interface_to_contour_agreement_rel, 0.0)
        self.assertLess(res21.finite_3d_blade_force_x_n, -0.2, "9-blade attraction exceeds 200 mN")
        self.assertGreater(res21.finite_3d_ground_force_x_n, 0.2, "9-blade ground repulsion exceeds 200 mN")
        self.assertNotEqual(res21.finite_3d_dielectric_force_x_n, 0.0, "Dielectric reaction is non-zero")
        self.assertNotEqual(
            res21.finite_3d_enclosure_direct_wall_force_x_n,
            0.0,
            "Outer wall reaction is non-zero",
        )

    def test_3d_uncertainty_budget_and_discrimination_gate(self):
        """Regression P2-R3-F2, P2-R4-F2, P2-R5-F2 & P2-R7-F2: 5-part uncertainty budget and strict 23.7 uN physical discrimination gate."""
        res = solve_exodus_electrostatics_3d()
        self.assertAlmostEqual(res.tip_width_discretization_ratio, 1.0, places=4)
        self.assertAlmostEqual(res.gap_discretization_ratio, 1.0, places=4)

        # 5-part uncertainty budget
        self.assertLess(res.linear_algebra_solver_residual_n, 1e-8)
        self.assertGreater(res.discrete_momentum_closure_residual_n, 0.0)
        self.assertGreater(res.mesh_force_discretization_uncertainty_n, 0.0)
        self.assertGreater(res.domain_boundary_clearance_uncertainty_n, 0.0)
        self.assertIsNone(res.missing_parameter_model_uncertainty_n)
        self.assertFalse(res.missing_parameter_model_uncertainty_is_bounded)
        self.assertTrue(len(res.missing_parameter_model_uncertainty_notes) > 20)
        # P2-R9-F5: Because missing_parameter_model and axial_z are unbounded/missing on a single-grid solve,
        # full combined totals MUST be None (never silently substituting 0.0), while partial known-component sums are > 0.
        self.assertIsNone(res.combined_uncertainty_rss_n)
        self.assertIsNone(res.conservative_uncertainty_linear_n)
        self.assertIn("combined_rss_n", res.uncertainty_budget_summary)
        self.assertIsNone(res.uncertainty_budget_summary["combined_rss_n"])
        self.assertGreater(res.uncertainty_budget_summary["known_components_partial_rss_n"], 0.0)
        self.assertEqual(
            res.uncertainty_budget_summary["partial_budget_status"],
            "PARTIAL_KNOWN_COMPONENTS_ONLY_NOT_GATE_QUALIFYING",
        )

        # Strict separation: direct wall reaction traction vs boundary placement sensitivity (P2-R7-F2)
        self.assertNotEqual(res.direct_wall_reaction_x_n, 0.0)
        self.assertIsNotNone(res.domain_boundary_placement_sensitivity_n)
        self.assertGreater(res.domain_boundary_placement_sensitivity_n, 0.0)
        self.assertEqual(res.calibrated_domain_clearance_uncertainty_n, res.domain_boundary_placement_sensitivity_n)
        self.assertNotEqual(res.domain_boundary_placement_sensitivity_n, res.direct_wall_reaction_x_n)

        # Strict discrimination threshold: 10% of 237 uN = 23.7 uN
        self.assertEqual(res.discriminating_threshold_n, 2.37e-5)
        self.assertGreater(res.discrete_momentum_closure_residual_n, res.discriminating_threshold_n)
        self.assertEqual(
            res.physical_scale_discrimination_status,
            "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION",
        )
        self.assertFalse(res.finite_3d_is_conserved)
        self.assertEqual(
            res.whole_body_3d_mechanical_accounting,
            "VACUUM_NO_DIELECTRIC_UNVERIFIED_PENDING_CONVERGENCE",
        )

    def test_adversarial_uncertainty_budget_injection_fails_closed(self):
        """Regression P2-R4-F2, P2-R5-F2 & P2-R6-F3: Adversarially inject edge-cases into production gate."""
        base_res = solve_exodus_electrostatics_3d()
        threshold = base_res.discriminating_threshold_n  # 2.37e-5 N
        verified_status = "VERIFIED_CONSERVATIVE_ALL_BODIES_CLOSED"

        # Case 1: Tiny closure (1 uN), but large mesh error (50 uN > 23.7 uN) -> MUST FAIL CLOSED
        _ctx_ok = {
            "blade_length_m": 0.1016,
            "refinement_level": 3,
            "z_refinement_level": 3,
            "clearance_multiplier": 1.0,
            "lateral_dx_m": 0.0005291667,
            "lateral_dy_m": 0.0005291667,
            "axial_dz_m": 0.0042333333,
            "solve_id": "test_p2_exodus_gate_unit_solve",
            "input_parameters_sha256": "a" * 64,
        }
        _prov_mesh_ok = lambda u: {
            "provenance_type": "mesh_convergence", "num_levels": 3, "is_qualified": True,
            "bound_classification": "VALIDATED_UNCERTAINTY_BOUND", "reported_uncertainty_n": u, "is_stale": False,
            "blade_length_m": 0.1016, "matched_lateral_level": 3, "z_refinement_level": 3,
            "referenced_clearance_multiplier": 1.0,
            "fixed_lateral_dx_m": 0.0005291667, "fixed_lateral_dy_m": 0.0005291667, "fixed_axial_dz_m": 0.0042333333,
            "solve_id": "test_p2_exodus_gate_unit_solve", "input_parameters_sha256": "a" * 64,
            "evidence_source": "synthetic_unit_test_fixture:mesh_bound",
            "evidence_artifact_sha256": "1" * 64,
            "qualification_scope": "synthetic_unit_test_fixture",
        }
        _prov_axial_ok = lambda u: {
            "provenance_type": "axial_convergence", "num_levels": 3, "is_qualified": True,
            "bound_classification": "VALIDATED_UNCERTAINTY_BOUND", "reported_uncertainty_n": u,
            "blade_length_m": 0.1016, "matched_lateral_level": 3, "z_refinement_level": 3,
            "referenced_clearance_multiplier": 1.0,
            "fixed_lateral_dx_m": 0.0005291667, "fixed_lateral_dy_m": 0.0005291667, "finest_axial_dz_m": 0.0042333333,
            "solve_id": "test_p2_exodus_gate_unit_solve", "input_parameters_sha256": "a" * 64,
            "evidence_source": "synthetic_unit_test_fixture:axial_bound",
            "evidence_artifact_sha256": "2" * 64,
            "qualification_scope": "synthetic_unit_test_fixture",
            "is_stale": False,
        }
        _prov_dom_ok = lambda u: {
            "provenance_type": "domain_truncation", "num_levels": 4, "is_qualified": True,
            "bound_classification": "VALIDATED_UNCERTAINTY_BOUND", "reported_uncertainty_n": u,
            "blade_length_m": 0.1016, "matched_lateral_level": 3, "z_refinement_level": 3,
            "fixed_lateral_dx_m": 0.0005291667, "fixed_lateral_dy_m": 0.0005291667, "fixed_axial_dz_m": 0.0042333333,
            "referenced_clearance_multiplier": 1.0,
            "solve_id": "test_p2_exodus_gate_unit_solve", "input_parameters_sha256": "a" * 64,
            "evidence_source": "synthetic_unit_test_fixture:domain_bound",
            "evidence_artifact_sha256": "3" * 64,
            "qualification_scope": "synthetic_unit_test_fixture",
            "is_stale": False,
        }
        is_res, status, _, _, _, _, _ = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=1.0e-6,
            mesh_force_discretization_uncertainty_n=5.0e-5,
            domain_boundary_clearance_uncertainty_n=5.0e-6,
            missing_parameter_model_uncertainty_n=5.0e-6,
            relative_residual=0.001,
            whole_body_status=verified_status,
            discriminating_threshold_n=threshold,
            missing_parameter_model_is_bounded=True,
            z_mesh_discretization_uncertainty_n=5.0e-6,
            mesh_error_is_qualified=True,
            axial_error_is_qualified=True,
            domain_bound_is_qualified=True,
            mesh_qualification_provenance=_prov_mesh_ok(5.0e-5),
            axial_study_provenance=_prov_axial_ok(5.0e-6),
            domain_qualification_provenance=_prov_dom_ok(5.0e-6),
            evaluated_solve_context=_ctx_ok,
            allow_synthetic_test_fixture=True,
        )
        self.assertFalse(is_res)
        self.assertEqual(status, "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION")

        # Case 2: Tiny closure (1 uN), but large domain clearance error (40 uN > 23.7 uN) -> MUST FAIL CLOSED
        is_res, status, _, _, _, _, _ = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=1.0e-6,
            mesh_force_discretization_uncertainty_n=5.0e-6,
            domain_boundary_clearance_uncertainty_n=4.0e-5,
            missing_parameter_model_uncertainty_n=5.0e-6,
            relative_residual=0.001,
            whole_body_status=verified_status,
            discriminating_threshold_n=threshold,
            missing_parameter_model_is_bounded=True,
            z_mesh_discretization_uncertainty_n=5.0e-6,
            mesh_error_is_qualified=True,
            axial_error_is_qualified=True,
            domain_bound_is_qualified=True,
            mesh_qualification_provenance=_prov_mesh_ok(5.0e-6),
            axial_study_provenance=_prov_axial_ok(5.0e-6),
            domain_qualification_provenance=_prov_dom_ok(4.0e-5),
            evaluated_solve_context=_ctx_ok,
            allow_synthetic_test_fixture=True,
        )
        self.assertFalse(is_res)
        self.assertEqual(status, "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION")

        # Case 3: Tiny closure (1 uN), but large model parameter error (30 uN > 23.7 uN) -> MUST FAIL CLOSED
        is_res, status, _, _, _, _, _ = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=1.0e-6,
            mesh_force_discretization_uncertainty_n=5.0e-6,
            domain_boundary_clearance_uncertainty_n=5.0e-6,
            missing_parameter_model_uncertainty_n=3.0e-5,
            relative_residual=0.001,
            whole_body_status=verified_status,
            discriminating_threshold_n=threshold,
            missing_parameter_model_is_bounded=True,
            z_mesh_discretization_uncertainty_n=5.0e-6,
            mesh_error_is_qualified=True,
            axial_error_is_qualified=True,
            domain_bound_is_qualified=True,
            mesh_qualification_provenance=_prov_mesh_ok(5.0e-6),
            axial_study_provenance=_prov_axial_ok(5.0e-6),
            domain_qualification_provenance=_prov_dom_ok(5.0e-6),
            evaluated_solve_context=_ctx_ok,
            allow_synthetic_test_fixture=True,
        )
        self.assertFalse(is_res)
        self.assertEqual(status, "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION")

        # Case 4: All individual errors < 23.7 uN (15 uN each), but combined RSS & linear > 23.7 uN -> MUST FAIL CLOSED
        is_res, status, _, _, _, _, _ = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=1.0e-6,
            mesh_force_discretization_uncertainty_n=1.5e-5,
            domain_boundary_clearance_uncertainty_n=1.5e-5,
            missing_parameter_model_uncertainty_n=1.5e-5,
            relative_residual=0.001,
            whole_body_status=verified_status,
            discriminating_threshold_n=threshold,
            missing_parameter_model_is_bounded=True,
            z_mesh_discretization_uncertainty_n=5.0e-6,
            mesh_error_is_qualified=True,
            axial_error_is_qualified=True,
            domain_bound_is_qualified=True,
            mesh_qualification_provenance=_prov_mesh_ok(1.5e-5),
            axial_study_provenance=_prov_axial_ok(5.0e-6),
            domain_qualification_provenance=_prov_dom_ok(1.5e-5),
            evaluated_solve_context=_ctx_ok,
            allow_synthetic_test_fixture=True,
        )
        self.assertFalse(is_res)
        self.assertIn(
            status,
            (
                "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION",
                "NOT_RESOLVED_CONSERVATIVE_OR_CORRELATED_UNCERTAINTY_EXCEEDS_THRESHOLD",
            ),
        )

        # Case 5a: Small errors everywhere, but VACUUM unverified status (Finding P2-R6-F3) -> MUST FAIL CLOSED
        is_res, status, _, _, _, _, _ = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=1.0e-6,
            mesh_force_discretization_uncertainty_n=2.0e-6,
            domain_boundary_clearance_uncertainty_n=2.0e-6,
            missing_parameter_model_uncertainty_n=2.0e-6,
            relative_residual=0.001,
            whole_body_status="VACUUM_NO_DIELECTRIC_UNVERIFIED_PENDING_CONVERGENCE",
            discriminating_threshold_n=threshold,
            missing_parameter_model_is_bounded=True,
        )
        self.assertFalse(is_res)
        self.assertEqual(status, "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION")

        # Case 5b: Small errors everywhere, but DIELECTRIC unverified status -> MUST FAIL CLOSED
        is_res, status, _, _, _, _, _ = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=1.0e-6,
            mesh_force_discretization_uncertainty_n=2.0e-6,
            domain_boundary_clearance_uncertainty_n=2.0e-6,
            missing_parameter_model_uncertainty_n=2.0e-6,
            relative_residual=0.001,
            whole_body_status="UNVERIFIED_PENDING_CONFORMING_INTERFACE_MESHING",
            discriminating_threshold_n=threshold,
            missing_parameter_model_is_bounded=True,
        )
        self.assertFalse(is_res)
        self.assertEqual(status, "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION")

        # Case 5c: Non-allowlisted / empty / None whole_body_status -> MUST FAIL CLOSED
        for bad_status in ["VERIFIED_BODY", "CUSTOM_STATUS", "", "   "]:
            is_res, _, _, _, _, _, _ = evaluate_physical_scale_discrimination_gate(
                linear_algebra_solver_residual_n=1e-10,
                discrete_momentum_closure_residual_n=1.0e-6,
                mesh_force_discretization_uncertainty_n=2.0e-6,
                domain_boundary_clearance_uncertainty_n=2.0e-6,
                missing_parameter_model_uncertainty_n=2.0e-6,
                relative_residual=0.001,
                whole_body_status=bad_status,
                discriminating_threshold_n=threshold,
                missing_parameter_model_is_bounded=True,
            )
            self.assertFalse(is_res)

        # Case 5d: Negative uncertainty input -> MUST REJECT WITH INVALID STATUS
        is_res, status, _, _, _, _, _ = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=-1.0,
            mesh_force_discretization_uncertainty_n=2.0e-6,
            domain_boundary_clearance_uncertainty_n=2.0e-6,
            missing_parameter_model_uncertainty_n=2.0e-6,
            relative_residual=0.001,
            whole_body_status=verified_status,
            discriminating_threshold_n=threshold,
            missing_parameter_model_is_bounded=True,
        )
        self.assertFalse(is_res)
        self.assertEqual(status, "NOT_RESOLVED_INVALID_OR_UNBOUNDED_UNCERTAINTY")

        # Case 5e: NaN uncertainty input -> MUST REJECT WITH INVALID STATUS
        is_res, status, _, _, _, _, _ = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=float("nan"),
            mesh_force_discretization_uncertainty_n=2.0e-6,
            domain_boundary_clearance_uncertainty_n=2.0e-6,
            missing_parameter_model_uncertainty_n=2.0e-6,
            relative_residual=0.001,
            whole_body_status=verified_status,
            discriminating_threshold_n=threshold,
            missing_parameter_model_is_bounded=True,
        )
        self.assertFalse(is_res)
        self.assertEqual(status, "NOT_RESOLVED_INVALID_OR_UNBOUNDED_UNCERTAINTY")

        # Case 6: Small errors everywhere, but unbounded model parameters -> MUST FAIL CLOSED
        is_res, status, _, _, rss, lin, b_sum = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=1.0e-6,
            mesh_force_discretization_uncertainty_n=2.0e-6,
            domain_boundary_clearance_uncertainty_n=2.0e-6,
            missing_parameter_model_uncertainty_n=None,
            relative_residual=0.001,
            whole_body_status=verified_status,
            discriminating_threshold_n=threshold,
            missing_parameter_model_is_bounded=False,
            z_mesh_discretization_uncertainty_n=2.0e-6,
            mesh_error_is_qualified=True,
            axial_error_is_qualified=True,
            domain_bound_is_qualified=True,
            mesh_qualification_provenance=_prov_mesh_ok(2.0e-6),
            axial_study_provenance=_prov_axial_ok(2.0e-6),
            domain_qualification_provenance=_prov_dom_ok(2.0e-6),
            evaluated_solve_context=_ctx_ok,
            allow_synthetic_test_fixture=True,
        )
        self.assertFalse(is_res)
        self.assertEqual(status, "NOT_RESOLVED_UNBOUNDED_MODEL_PARAMETER_UNCERTAINTY")
        self.assertIsNone(rss)
        self.assertIsNone(lin)
        self.assertEqual(
            b_sum["uncertainty_budget_completeness_status"],
            "INCOMPLETE_MISSING_OR_UNQUALIFIED_COMPONENTS",
        )

        # Case 7a: Verified status but omitted axial convergence evidence (Finding P2-R8-F4) -> MUST FAIL CLOSED
        is_res, status, is_cons, _, rss, lin, b_sum = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=1.0e-6,
            mesh_force_discretization_uncertainty_n=2.0e-6,
            domain_boundary_clearance_uncertainty_n=2.0e-6,
            missing_parameter_model_uncertainty_n=2.0e-6,
            relative_residual=0.001,
            whole_body_status=verified_status,
            discriminating_threshold_n=threshold,
            missing_parameter_model_is_bounded=True,
            z_mesh_discretization_uncertainty_n=None,  # Missing axial evidence!
            mesh_error_is_qualified=True,
            domain_bound_is_qualified=True,
            mesh_qualification_provenance=_prov_mesh_ok(2.0e-6),
            domain_qualification_provenance=_prov_dom_ok(2.0e-6),
            evaluated_solve_context=_ctx_ok,
            allow_synthetic_test_fixture=True,
        )
        self.assertFalse(is_res)
        self.assertFalse(is_cons)
        self.assertEqual(status, "NOT_RESOLVED_MISSING_AXIAL_GRID_DISCRETIZATION_EVIDENCE")
        self.assertIsNone(b_sum["axial_grid_sensitivity_estimate_n"])

        # Case 7b: Verified status but omitted domain clearance calibration (Finding P2-R8-F5) -> MUST FAIL CLOSED
        is_res, status, is_cons, _, rss, lin, b_sum = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=1.0e-6,
            mesh_force_discretization_uncertainty_n=2.0e-6,
            domain_boundary_clearance_uncertainty_n=None,  # Missing domain calibration!
            missing_parameter_model_uncertainty_n=2.0e-6,
            relative_residual=0.001,
            whole_body_status=verified_status,
            discriminating_threshold_n=threshold,
            missing_parameter_model_is_bounded=True,
            z_mesh_discretization_uncertainty_n=2.0e-6,
            mesh_error_is_qualified=True,
            axial_error_is_qualified=True,
            mesh_qualification_provenance=_prov_mesh_ok(2.0e-6),
            axial_study_provenance=_prov_axial_ok(2.0e-6),
            evaluated_solve_context=_ctx_ok,
            allow_synthetic_test_fixture=True,
        )
        self.assertFalse(is_res)
        self.assertFalse(is_cons)
        self.assertEqual(status, "NOT_RESOLVED_MISSING_DOMAIN_CLEARANCE_EVIDENCE")
        self.assertIsNone(rss)
        self.assertIsNone(lin)
        self.assertIsNone(b_sum["domain_clearance_n"])

        # Case 7c: Missing domain clearance returns None for combined bounds, never NaN (Finding P2-R8-F5)
        is_res, status, _, _, rss, lin, b_sum = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=1.0e-6,
            mesh_force_discretization_uncertainty_n=2.0e-6,
            domain_boundary_clearance_uncertainty_n=None,
            missing_parameter_model_uncertainty_n=2.0e-6,
            relative_residual=0.001,
            whole_body_status="UNVERIFIED_PENDING_CONFORMING_INTERFACE_MESHING",
            discriminating_threshold_n=threshold,
            missing_parameter_model_is_bounded=True,
            z_mesh_discretization_uncertainty_n=2.0e-6,
            mesh_error_is_qualified=True,
            axial_error_is_qualified=True,
            mesh_qualification_provenance=_prov_mesh_ok(2.0e-6),
            axial_study_provenance=_prov_axial_ok(2.0e-6),
            evaluated_solve_context=_ctx_ok,
            allow_synthetic_test_fixture=True,
        )
        self.assertFalse(is_res)
        self.assertIsNone(rss)
        self.assertIsNone(lin)
        self.assertIsNone(b_sum["domain_clearance_n"])

        # Case 8: All criteria satisfied, allowlisted verified status, validated bounds & conservative linear < 23.7 uN -> RESOLVED
        is_res, status, is_cons, _, rss, lin, b_sum = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=1.0e-6,
            mesh_force_discretization_uncertainty_n=2.0e-6,
            domain_boundary_clearance_uncertainty_n=2.0e-6,
            missing_parameter_model_uncertainty_n=2.0e-6,
            relative_residual=0.001,
            whole_body_status=verified_status,
            discriminating_threshold_n=threshold,
            missing_parameter_model_is_bounded=True,
            z_mesh_discretization_uncertainty_n=2.0e-6,
            mesh_error_is_qualified=True,
            axial_error_is_qualified=True,
            domain_bound_is_qualified=True,
            mesh_qualification_provenance=_prov_mesh_ok(2.0e-6),
            axial_study_provenance=_prov_axial_ok(2.0e-6),
            domain_qualification_provenance=_prov_dom_ok(2.0e-6),
            evaluated_solve_context=_ctx_ok,
            allow_synthetic_test_fixture=True,
        )
        self.assertTrue(is_res)
        self.assertTrue(is_cons)
        self.assertEqual(status, "RESOLVED_CONSERVED_WITHIN_DISCRIMINATING_THRESHOLD")
        self.assertIsNotNone(rss)
        self.assertIsNotNone(lin)
        self.assertLess(rss, threshold)
        self.assertLess(lin, threshold)

    def test_fig21_nine_blade_commensurate_geometry_and_force_balance(self):
        """Regression P2-R3-F2: FIG. 21 9-blade 3D article on commensurate grid with 1.0000 geometry ratios."""
        p21 = ExodusPatentParameters.fig_21_nine_blade_article()
        res = solve_exodus_electrostatics_3d(p21, dx_3d_m=0.00127, dy_3d_m=0.00127, dz_3d_m=0.00254)

        self.assertEqual(res.num_blades, 9)
        self.assertAlmostEqual(res.tip_width_discretization_ratio, 1.0, places=4)
        self.assertAlmostEqual(res.gap_discretization_ratio, 1.0, places=4)
        self.assertLess(res.finite_3d_direct_wall_to_contour_agreement_rel, 0.005)
        self.assertEqual(
            res.physical_scale_discrimination_status,
            "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION",
        )


class ExodusPatentAlternativeHypothesisH1Tests(unittest.TestCase):
    """Test patent Eq. (11) transcription, analytical uniform/nonuniform regressions, and proof obligations (P2-R1-F2)."""

    def setUp(self):
        self.params = ExodusPatentParameters(
            applied_voltage_v=25000.0,
            num_blades=1,
            dx_m=0.0005,
            dy_m=0.0005,
        )
        self.grid = build_exodus_2d_grid(self.params)

    def test_h1_analytical_uniform_field_regression(self):
        """Regression P2-R1-F2: for a uniform field E0, quadrature and mean plug-in must match analytical eps0*E0^2*(w1 - w2)."""
        e0 = 2.0e6  # 2 MV/m uniform field
        ex = np.full((self.grid.ny, self.grid.nx), e0, dtype=float)
        ey = np.zeros_like(ex)
        e_mag = np.abs(ex)

        h1 = compute_h1_patent_prediction(self.grid, ex, ey, e_mag)
        w2 = h1.proximal_width_m
        w1 = h1.distal_width_m

        expected_per_m = -EPSILON_0 * (e0 ** 2) * (w2 - w1)
        self.assertAlmostEqual(h1.predicted_force_per_length_n_per_m, expected_per_m, places=9)
        self.assertAlmostEqual(h1.mean_field_plugin_force_per_length_n_per_m, expected_per_m, places=9)

    def test_h1_analytical_nonuniform_field_regression_proves_quadrature_vs_mean_plugin(self):
        """Regression P2-R1-F2: for a spatially varying field on 100a, quadrature > mean-field plug-in by Cauchy-Schwarz."""
        face_100a = next(f for f in self.grid.boundary_faces if f.face_name == "proximal_tip_100a")
        ex = np.zeros((self.grid.ny, self.grid.nx), dtype=float)
        ey = np.zeros_like(ex)

        # Apply nonuniform field [1, 2, 3] MV/m on the 3 sample points of 100a and 0 on 101a
        vals = np.linspace(1.0e6, 3.0e6, len(face_100a.sample_iy_ext))
        ex[face_100a.sample_iy_ext, face_100a.sample_ix_ext] = vals
        e_mag = np.abs(ex)

        h1 = compute_h1_patent_prediction(self.grid, ex, ey, e_mag)
        expected_int_e2 = float(np.sum(vals ** 2) * self.grid.dy)
        expected_mean_e2 = float((np.mean(vals) ** 2) * h1.proximal_width_m)

        self.assertAlmostEqual(h1.proximal_face_integral_e2_dl, expected_int_e2, places=5)
        self.assertGreater(expected_int_e2, expected_mean_e2)
        self.assertGreater(
            abs(h1.predicted_force_per_length_n_per_m),
            abs(h1.mean_field_plugin_force_per_length_n_per_m),
        )

    def test_h1_formula_uses_correct_corresponding_face_widths(self):
        """Regression P2-R1-F2: proximal area must use tip width, distal area must use base width."""
        result = evaluate_exodus_patent(self.params)
        h1 = result.h1_prediction
        self.assertAlmostEqual(h1.proximal_width_m, 0.0015, places=6)
        self.assertAlmostEqual(h1.distal_width_m, 0.0300, places=6)

    def test_h1_omits_half_factor_and_proof_obligations_flagged(self):
        result = evaluate_exodus_patent(self.params)
        h1 = result.h1_prediction
        self.assertAlmostEqual(h1.missing_half_factor_force_3d_extruded_n, 0.5 * h1.predicted_force_3d_extruded_n)

        notes_text = " ".join(h1.proof_obligation_notes)
        self.assertIn("Eq. (4)", notes_text)
        self.assertIn("stationary action", notes_text)
        self.assertIn("1/2", notes_text)
        self.assertIn("Cauchy-Schwarz", notes_text)
        self.assertIn("tip rounding radius", notes_text)
        self.assertIn("Maxwell stress", notes_text)

    def test_h1_near_tip_field_mesh_refinement_convergence(self):
        """Regression P2-R2-M2: near-tip field scales with mesh resolution due to omitted tip rounding radius r_tip."""
        rows = run_mesh_convergence_study()
        self.assertEqual(len(rows), 4)

        # Tip mean and max electric fields increase as mesh refines corner singularity
        tip_means = [r["tip_mean_field_v_per_m"] for r in rows]
        tip_maxs = [r["tip_max_field_v_per_m"] for r in rows]
        for i in range(len(rows) - 1):
            self.assertLess(tip_means[i], tip_means[i + 1], "Tip mean field must increase as corner is refined")
            self.assertLess(tip_maxs[i], tip_maxs[i + 1], "Tip max field must increase as corner is refined")

    def test_true_3d_patent_face_h1_quadrature_and_cauchy_schwarz(self):
        """Regression P2-R5-F4: True 3D material-side face quadrature on 100a and 101a vs literal Eq. (11) and 0.5x."""
        res = solve_exodus_electrostatics_3d(dx_3d_m=0.00127, dy_3d_m=0.00127, dz_3d_m=0.00254)

        # Proximal tip and distal rear areas are positive and physically scaled
        self.assertGreater(res.h1_3d_proximal_area_m2, 0.0)
        self.assertGreater(res.h1_3d_distal_area_m2, 0.0)
        self.assertGreater(res.h1_3d_e2_integral_proximal_tip_v2_m, 0.0)
        self.assertGreater(res.h1_3d_e2_integral_distal_base_v2_m, 0.0)

        # Proximal tip has much higher field density than distal rear base
        self.assertGreater(
            res.h1_3d_spatial_mean_e_proximal_v_per_m,
            res.h1_3d_spatial_mean_e_distal_v_per_m,
        )

        # Single blade: distal base area (30 mm) dominates single tip (1.27 mm),
        # so literal Eq. (11) force is positive (+x, rearward away from ground)
        self.assertGreater(res.h1_3d_literal_patent_eq11_force_n, 0.0)

        # Corrected half-factor Maxwell traction is exactly 0.5 * literal patent Eq. (11) force
        self.assertAlmostEqual(
            res.h1_3d_half_factor_corrected_force_n,
            0.5 * res.h1_3d_literal_patent_eq11_force_n,
            places=9,
        )

        # Nine-blade article: 9 tips dominate base plate, directing force toward ground (-x)
        p21 = ExodusPatentParameters.fig_21_nine_blade_article()
        res21 = solve_exodus_electrostatics_3d(p21, dx_3d_m=0.00127, dy_3d_m=0.00127, dz_3d_m=0.00254)
        self.assertLess(res21.h1_3d_literal_patent_eq11_force_n, 0.0)
        self.assertAlmostEqual(
            res21.h1_3d_half_factor_corrected_force_n,
            0.5 * res21.h1_3d_literal_patent_eq11_force_n,
            places=9,
        )

        # Cauchy-Schwarz / Jensen inequality: face integral of E^2 exceeds spatial mean plug-in
        # |integral E^2 dA| >= (<E>)^2 * Area
        int_e2_prox = res.h1_3d_e2_integral_proximal_tip_v2_m
        plugin_prox = (res.h1_3d_spatial_mean_e_proximal_v_per_m ** 2) * res.h1_3d_proximal_area_m2
        self.assertGreaterEqual(int_e2_prox, plugin_prox * 0.9999)

    def test_true_3d_patent_face_h1_uniform_field_analytic_benchmark(self):
        """Regression P2-R5-F4 & P2-R6-M1: direct 3D near-face numerical quadrature benchmark on known 3D fields."""
        # 1. Direct 3D Uniform Field Benchmark: Ex = E0, Ey = 0, Ez = 0
        dx, dy, dz = 0.001, 0.001, 0.002
        nx, ny, nz = 30, 40, 25
        e0 = 2.0e6  # 2 MV/m
        e_sq_uniform = np.full((nz, ny, nx), e0 ** 2, dtype=float)

        # Proximal face: span of 11 cells in y, 25 cells in z -> Area = 11*0.001 * 25*0.002 = 0.00055 m^2
        blade_spans = [(15, 25)]
        # Distal base: span of 21 cells in y, 25 cells in z -> Area = 21*0.001 * 25*0.002 = 0.00105 m^2
        iy_base_min, iy_base_max = 10, 30
        iz_min, iz_max = 0, nz - 1
        x_tip, x_back = 10, 20

        quad_uniform = compute_3d_patent_face_h1_quadrature(
            e_sq_3d=e_sq_uniform,
            dx=dx,
            dy=dy,
            dz=dz,
            blade_tip_spans=blade_spans,
            iy_base_min=iy_base_min,
            iy_base_max=iy_base_max,
            iz_min=iz_min,
            iz_max=iz_max,
            x_blade_tip=x_tip,
            x_blade_back=x_back,
            sample_offset_cells=1,
        )

        expected_area_prox = 11 * dy * nz * dz
        expected_area_dist = 21 * dy * nz * dz
        self.assertAlmostEqual(quad_uniform.proximal_face_area_m2, expected_area_prox, places=12)
        self.assertAlmostEqual(quad_uniform.distal_face_area_m2, expected_area_dist, places=12)

        expected_int_prox = (e0 ** 2) * expected_area_prox
        expected_int_dist = (e0 ** 2) * expected_area_dist
        self.assertAlmostEqual(quad_uniform.proximal_e2_integral_v2_m, expected_int_prox, places=6)
        self.assertAlmostEqual(quad_uniform.distal_e2_integral_v2_m, expected_int_dist, places=6)

        # On uniform field, mean field equals root-mean-square field
        self.assertAlmostEqual(quad_uniform.proximal_spatial_mean_e_v_per_m, e0, places=6)
        self.assertAlmostEqual(quad_uniform.distal_spatial_mean_e_v_per_m, e0, places=6)

        # Literal Eq. (11) matches analytical formula exactly
        expected_f_literal = -EPSILON_0 * (expected_int_prox - expected_int_dist)
        self.assertAlmostEqual(quad_uniform.literal_patent_eq11_force_n, expected_f_literal, places=9)
        # On uniform field, spatial mean plug-in equals literal quadrature to machine precision
        self.assertAlmostEqual(
            quad_uniform.spatial_mean_plugin_force_n,
            quad_uniform.literal_patent_eq11_force_n,
            places=9,
        )
        self.assertAlmostEqual(
            quad_uniform.half_factor_corrected_force_n,
            0.5 * quad_uniform.literal_patent_eq11_force_n,
            places=9,
        )
        self.assertTrue(quad_uniform.cauchy_schwarz_inequality_holds)

        # Controlled face offset sensitivity on uniform field: zero force change
        quad_offset2 = compute_3d_patent_face_h1_quadrature(
            e_sq_3d=e_sq_uniform,
            dx=dx,
            dy=dy,
            dz=dz,
            blade_tip_spans=blade_spans,
            iy_base_min=iy_base_min,
            iy_base_max=iy_base_max,
            iz_min=iz_min,
            iz_max=iz_max,
            x_blade_tip=x_tip,
            x_blade_back=x_back,
            sample_offset_cells=2,
        )
        self.assertAlmostEqual(
            quad_uniform.literal_patent_eq11_force_n,
            quad_offset2.literal_patent_eq11_force_n,
            places=9,
        )

        # Offset sensitivity on a field with non-zero gradient along x (P2-R7-M1)
        e_sq_x_grad = np.zeros((nz, ny, nx), dtype=float)
        for ix in range(nx):
            e_val_x = e0 * (1.0 + 0.1 * (ix - x_tip))
            e_sq_x_grad[:, :, ix] = e_val_x ** 2

        quad_x_off1 = compute_3d_patent_face_h1_quadrature(
            e_sq_3d=e_sq_x_grad,
            dx=dx,
            dy=dy,
            dz=dz,
            blade_tip_spans=blade_spans,
            iy_base_min=iy_base_min,
            iy_base_max=iy_base_max,
            iz_min=iz_min,
            iz_max=iz_max,
            x_blade_tip=x_tip,
            x_blade_back=x_back,
            sample_offset_cells=1,
        )
        quad_x_off2 = compute_3d_patent_face_h1_quadrature(
            e_sq_3d=e_sq_x_grad,
            dx=dx,
            dy=dy,
            dz=dz,
            blade_tip_spans=blade_spans,
            iy_base_min=iy_base_min,
            iy_base_max=iy_base_max,
            iz_min=iz_min,
            iz_max=iz_max,
            x_blade_tip=x_tip,
            x_blade_back=x_back,
            sample_offset_cells=2,
        )
        f_x1 = quad_x_off1.literal_patent_eq11_force_n
        f_x2 = quad_x_off2.literal_patent_eq11_force_n
        delta_f_offset = abs(f_x2 - f_x1)
        self.assertNotEqual(f_x1, f_x2)
        self.assertGreater(delta_f_offset, 1.0e-7)

        # Strict bounds validation raising ValueError (P2-R7-M1)
        with self.assertRaises(ValueError):
            compute_3d_patent_face_h1_quadrature(
                e_sq_3d=e_sq_uniform,
                dx=dx, dy=dy, dz=dz,
                blade_tip_spans=blade_spans,
                iy_base_min=iy_base_min, iy_base_max=iy_base_max,
                iz_min=iz_min, iz_max=iz_max,
                x_blade_tip=x_tip, x_blade_back=x_back,
                sample_offset_cells=0,  # Invalid offset < 1
            )
        with self.assertRaises(ValueError):
            compute_3d_patent_face_h1_quadrature(
                e_sq_3d=e_sq_uniform,
                dx=dx, dy=dy, dz=dz,
                blade_tip_spans=blade_spans,
                iy_base_min=iy_base_min, iy_base_max=iy_base_max,
                iz_min=iz_min, iz_max=iz_max,
                x_blade_tip=x_tip, x_blade_back=x_back,
                sample_offset_cells=15,  # Exceeds proximal index bounds (x_tip - 15 < 0)
            )

        # Finding P2-R8-M1: Reject empty spans, reversed spans, and non-positive/non-finite grid steps
        with self.assertRaises(ValueError):
            compute_3d_patent_face_h1_quadrature(
                e_sq_3d=e_sq_uniform,
                dx=dx, dy=dy, dz=dz,
                blade_tip_spans=[],  # Empty spans must raise ValueError
                iy_base_min=iy_base_min, iy_base_max=iy_base_max,
                iz_min=iz_min, iz_max=iz_max,
                x_blade_tip=x_tip, x_blade_back=x_back,
                sample_offset_cells=1,
            )
        with self.assertRaises(ValueError):
            compute_3d_patent_face_h1_quadrature(
                e_sq_3d=e_sq_uniform,
                dx=dx, dy=dy, dz=dz,
                blade_tip_spans=[(25, 15)],  # Reversed span (b_min > b_max)
                iy_base_min=iy_base_min, iy_base_max=iy_base_max,
                iz_min=iz_min, iz_max=iz_max,
                x_blade_tip=x_tip, x_blade_back=x_back,
                sample_offset_cells=1,
            )
        for bad_dx, bad_dy, bad_dz in [(0.0, dy, dz), (dx, -0.001, dz), (dx, dy, float("inf")), (float("nan"), dy, dz)]:
            with self.assertRaises(ValueError):
                compute_3d_patent_face_h1_quadrature(
                    e_sq_3d=e_sq_uniform,
                    dx=bad_dx, dy=bad_dy, dz=bad_dz,
                    blade_tip_spans=blade_spans,
                    iy_base_min=iy_base_min, iy_base_max=iy_base_max,
                    iz_min=iz_min, iz_max=iz_max,
                    x_blade_tip=x_tip, x_blade_back=x_back,
                    sample_offset_cells=1,
                )

        # 2. Direct 3D Non-Uniform Field Benchmark: E(y) varies across faces
        # Proves Cauchy-Schwarz inequality holds strictly and reveals quadrature vs mean disparity
        e_sq_nonuniform = np.zeros((nz, ny, nx), dtype=float)
        for iy in range(ny):
            e_val = e0 * (1.0 + 0.5 * (iy - ny / 2.0) / (ny / 2.0))
            e_sq_nonuniform[:, iy, :] = e_val ** 2

        quad_nonuniform = compute_3d_patent_face_h1_quadrature(
            e_sq_3d=e_sq_nonuniform,
            dx=dx,
            dy=dy,
            dz=dz,
            blade_tip_spans=blade_spans,
            iy_base_min=iy_base_min,
            iy_base_max=iy_base_max,
            iz_min=iz_min,
            iz_max=iz_max,
            x_blade_tip=x_tip,
            x_blade_back=x_back,
            sample_offset_cells=1,
        )
        self.assertTrue(quad_nonuniform.cauchy_schwarz_inequality_holds)
        self.assertGreater(
            quad_nonuniform.proximal_e2_integral_v2_m,
            (quad_nonuniform.proximal_spatial_mean_e_v_per_m ** 2) * quad_nonuniform.proximal_face_area_m2,
        )
        self.assertNotEqual(
            quad_nonuniform.literal_patent_eq11_force_n,
            quad_nonuniform.spatial_mean_plugin_force_n,
        )
        self.assertEqual(
            quad_nonuniform.quadrature_status,
            "PROVISIONAL_NEAR_FACE_QUADRATURE_SUBJECT_TO_OFFSET_SENSITIVITY",
        )

        # Verify that proof obligations explicitly flag omitted tip rounding radius
        result = evaluate_exodus_patent(self.params)
        notes = " ".join(result.h1_prediction.proof_obligation_notes)
        self.assertIn("tip rounding radius", notes.lower())
        self.assertIn("singularity", notes.lower())


class ExodusProgrammaticControlsAndAdversarialTests(unittest.TestCase):
    """Test programmatically executed controls, literature accuracy, and adversarial false-positive gates (P2-R1-F1, P2-R1-F6)."""

    @classmethod
    def setUpClass(cls):
        cls.params = ExodusPatentParameters(dx_m=0.001, dy_m=0.001)
        cls.result = evaluate_exodus_patent(cls.params)
        cls.controls = cls.result.controls

    def test_polarity_reversal_control_compares_pos_and_neg_solutions(self):
        """Regression P2-R1-F6: verify +V and -V solutions have opposite potentials, identical |E|, and identical forces."""
        self.assertTrue(self.controls.polarity_reversal_evaluated)
        self.assertLess(self.controls.polarity_reversal_max_field_diff_relative, 1e-9)
        self.assertLess(self.controls.polarity_reversal_blade_force_diff_relative, 1e-9)

        # Direct check that +V and -V potentials are non-identical and exact negatives
        g_neg = build_exodus_2d_grid(replace(self.params, applied_voltage_v=-self.params.applied_voltage_v))
        pot_neg, _, _ = solve_exodus_electrostatics(g_neg)
        self.assertGreater(np.max(np.abs(self.result.potential_v - pot_neg)), 40000.0)
        self.assertLess(np.max(np.abs(self.result.potential_v + pot_neg)), 1e-6)

    def test_180_degree_spatial_inversion_bvp_reverses_force_vector(self):
        """Regression P2-R1-F6: 180-deg geometry inversion must be solved as a BVP and reverse Fx sign."""
        self.assertTrue(self.controls.inversion_180_evaluated)
        self.assertTrue(self.controls.inversion_180_vector_reversed)
        self.assertLess(self.controls.inversion_180_base_blade_force_x_n_per_m, -0.1)
        self.assertGreater(self.controls.inversion_180_inverted_blade_force_x_n_per_m, 0.1)
        self.assertLess(self.controls.inversion_180_relative_reversal_error, 1e-9)

    def test_asymmetric_wall_proximity_control_quantifies_environmental_wall_coupling(self):
        """Regression P2-R1-F6: shifting apparatus near grounded wall induces pair force balanced by wall reaction."""
        self.assertTrue(self.controls.wall_proximity_control_evaluated)
        self.assertGreater(
            abs(self.controls.wall_proximity_asymmetric_pair_force_n_per_m),
            abs(self.controls.wall_proximity_symmetric_pair_force_n_per_m) * 1.5,
        )
        self.assertLess(abs(self.controls.wall_proximity_asymmetric_net_residual_n_per_m), 5e-3)
        self.assertLess(
            abs(self.controls.wall_proximity_asymmetric_net_residual_n_per_m),
            0.02 * abs(self.controls.wall_proximity_asymmetric_wall_reaction_n_per_m),
        )

    def test_symmetric_electrode_control_yields_opposing_internal_and_zero_net_force(self):
        """Regression P2-R1-F6: symmetric capacitor must have opposing plate forces and zero net force."""
        self.assertTrue(self.controls.symmetric_control_evaluated)
        self.assertLess(self.controls.symmetric_blade_force_n_per_m, -0.1)
        self.assertGreater(self.controls.symmetric_ground_force_n_per_m, 0.1)
        self.assertAlmostEqual(self.controls.symmetric_control_net_force_3d_n, 0.0, delta=5e-5)

    def test_voltage_off_control_yields_exact_zero_field_and_force(self):
        self.assertTrue(self.controls.voltage_off_evaluated)
        self.assertEqual(self.controls.voltage_off_max_field_v_per_m, 0.0)
        self.assertEqual(self.controls.voltage_off_blade_force_n_per_m, 0.0)

    def test_adversarial_false_positive_controls_are_rejected_by_gate(self):
        """Regression P2-R1-M1 & F6: verify_control_assertions must reject corrupted control results."""
        self.assertTrue(verify_control_assertions(self.controls, strict=True))

        corrupted_cases = [
            replace(self.controls, polarity_reversal_max_field_diff_relative=0.05),
            replace(self.controls, polarity_reversal_blade_force_diff_relative=0.05),
            replace(self.controls, symmetric_control_net_force_3d_n=0.01),
            replace(self.controls, symmetric_blade_force_n_per_m=0.2),  # wrong sign (repulsive instead of attractive)
            replace(self.controls, voltage_off_blade_force_n_per_m=1e-4),
            replace(self.controls, inversion_180_vector_reversed=False),
            replace(self.controls, inversion_180_inverted_blade_force_x_n_per_m=-0.5),  # failed to reverse sign
            replace(self.controls, inversion_180_relative_reversal_error=0.02),
        ]
        for bad_ctrl in corrupted_cases:
            self.assertFalse(verify_control_assertions(bad_ctrl, strict=False))
            with self.assertRaises(ValueError):
                verify_control_assertions(bad_ctrl, strict=True)

    def test_tajmar_schreiber_literature_audit_accurately_characterizes_apparatus_and_confounders(self):
        """Regression P2-R1-F1: verify accurate apparatus description and candidate confounder framing."""
        lit = self.controls.literature_audit
        self.assertIn("10.1016/j.elstat.2020.103477", lit.tajmar_schreiber_doi)
        self.assertIn("Faraday cage", lit.tajmar_schreiber_apparatus)
        self.assertIn("precision balance", lit.tajmar_schreiber_apparatus)
        self.assertNotIn("torsion", lit.tajmar_schreiber_apparatus.lower())
        self.assertAlmostEqual(lit.tajmar_schreiber_max_voltage_v, 10000.0)
        self.assertAlmostEqual(lit.tajmar_schreiber_mass_accuracy_mg, 0.3)
        self.assertAlmostEqual(lit.tajmar_schreiber_force_accuracy_n * 1e6, 2.94, places=2)
        self.assertEqual(lit.comparison_status, "CONTEXTUAL_QUALITATIVE_ONLY_MISMATCHED_APPARATUS")
        self.assertGreaterEqual(len(lit.candidate_confounders_not_established_causes), 3)
        self.assertIn("candidate confounders", self.controls.literature_benchmark_summary.lower())


class ExodusMeshConvergenceAndManifestTests(unittest.TestCase):
    """Test 2D mesh convergence, manifest schema 1.2.0, and P0/P1 baseline preservation."""

    def test_2d_mesh_convergence_study_monotone_and_conserved(self):
        rows = run_mesh_convergence_study()
        self.assertEqual(len(rows), 4)
        residuals = [r["residual_3d_extruded_n"] for r in rows]
        # Coarse residual is under 250 uN, refined grids achieve < 60 uN (< 0.1% relative residual)
        self.assertLess(residuals[0], 2.5e-4)
        self.assertLess(residuals[1], 6.0e-5)
        self.assertLess(residuals[2], 6.0e-5)
        self.assertLess(residuals[3], 6.0e-5)

        # Step-to-step relative change delta_k drops monotonically (12.18% -> 6.17% -> 2.61%)
        rel_chgs = [r["relative_change_blade_to_prev"] for r in rows[1:]]
        self.assertLess(rel_chgs[1], rel_chgs[0])
        self.assertLess(rel_chgs[2], rel_chgs[1])

        # Commensurate discretization ratios are 1.0
        for r in rows:
            self.assertAlmostEqual(r["tip_width_discretization_ratio"], 1.0, places=4)

        # Observed convergence order p_obs is in [0.2, 0.5] (consistent with r^-1/3 corner singularity)
        self.assertIn("observed_convergence_order_p_obs", rows[-1])
        p_obs = rows[-1]["observed_convergence_order_p_obs"]
        self.assertGreaterEqual(p_obs, 0.2, "Observed order must be >= 0.2")
        self.assertLessEqual(p_obs, 0.5, "Observed order must be <= 0.5")

        # Measured log-log tip field scaling alpha_tip is in [0.2, 0.5]
        for k in range(1, len(rows)):
            alpha = rows[k]["log_log_tip_scaling_alpha"]
            self.assertGreaterEqual(alpha, 0.2, f"Step {k} tip scaling alpha must be >= 0.2")
            self.assertLessEqual(alpha, 0.5, f"Step {k} tip scaling alpha must be <= 0.5")

        # Richardson extrapolation limits and assumed-order labeling
        self.assertTrue(rows[-1]["richardson_is_assumed_order_estimate"])
        self.assertIn("richardson_assumed_p1_estimate_n", rows[-1])
        self.assertIn("richardson_observed_order_extrapolated_n", rows[-1])
        self.assertIn("richardson_extrapolated_blade_3d_n", rows[-1])
        self.assertIn("estimated_discretization_error_percent", rows[-1])
        self.assertLess(rows[-1]["estimated_discretization_error_percent"], 15.0)

    def test_adversarial_rejection_of_stale_pr_or_literature_metadata(self):
        """Regression P2-R2-M1 & P2-R3-M1: PR metadata, literature audit, and manifest must reject stale claims."""
        # 1. Literature benchmark audit rejects torsion balance conflation
        params = ExodusPatentParameters(dx_m=0.001, dy_m=0.001)
        res = evaluate_exodus_patent(params)
        lit = res.controls.literature_audit
        self.assertNotIn("torsion", lit.tajmar_schreiber_apparatus.lower())
        self.assertEqual(lit.tajmar_schreiber_max_voltage_v, 10000.0)

        # 2. Manifest includes separated 3D FIG 21 model, 5-part uncertainty budget, and updated review status
        man = generate_exodus_patent_manifest(res)
        self.assertIn("fig21_nine_blade_3d_finite_model", man)
        self.assertIn("linear_algebra_solver_residual", man["finite_3d_apparatus_model"])
        self.assertIn("discrete_momentum_closure_residual_micro_n", man["finite_3d_apparatus_model"])
        self.assertIn("target_patent_effect_scale_micro_n", man["finite_3d_apparatus_model"])
        self.assertIn("uncertainty_budget_5_part", man["finite_3d_apparatus_model"])
        self.assertIn("uncertainty_budget_5_part", man["fig21_nine_blade_3d_finite_model"])
        self.assertIn(
            "COMMENSURATE_2D_CONVERGENCE_ANALYZED",
            man["scientific_disposition"]["force_convergence_status"],
        )

        # 3. Mechanically verify docs/PR_DESCRIPTION.md has no stale or conflicting claims (P2-R3-M1)
        repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        pr_desc_path = os.path.join(repo_root, "docs", "PR_DESCRIPTION.md")
        self.assertTrue(os.path.exists(pr_desc_path), "docs/PR_DESCRIPTION.md must exist")
        with open(pr_desc_path, "r", encoding="utf-8") as f:
            pr_text = f.read()

        # 4. Mechanically assert docs/PR_DESCRIPTION.md preserves immutable historical P2 R18
        #    PR #11 metadata and test count (357 tests passed, grounded in verbatim archive
        #    docs/reviews/2026-12-09-P2-CHATGPT-R18-ACCEPTANCE-REVIEW.md; P2R18-REP-R1-F1)
        expected_historical_count = load_immutable_historical_p2_r18_test_count(repo_root)
        validate_historical_p2_pr_description_metadata(
            pr_text,
            expected_historical_test_count=expected_historical_count,
        )

    def test_demo_plot_dynamic_parameter_label_updating(self):
        """Regression P2-R4-M3 & P2-R5-M1: demo plot labels must be dynamically formatted via shared formatter."""
        p_default = ExodusPatentParameters(dx_m=0.001, dy_m=0.001)
        res_default = evaluate_exodus_patent(p_default)
        labels_default = format_demo_bar_chart_labels(res_default)

        # Custom 3D model with different grid spacing
        f3d_custom = solve_exodus_electrostatics_3d(dx_3d_m=0.000635)
        res_custom = replace(res_default, finite_3d_model=f3d_custom)
        labels_custom = format_demo_bar_chart_labels(res_custom)

        self.assertEqual(len(labels_default), 8)
        self.assertEqual(len(labels_custom), 8)
        self.assertIn("1.27mm", labels_default[4])
        self.assertIn("0.64mm", labels_custom[4])
        self.assertNotEqual(labels_default[4], labels_custom[4])
        self.assertIn("µN", labels_default[5])
        self.assertIn("µN", labels_custom[5])

    def test_manifest_generation_and_schema_conformance(self):
        params = ExodusPatentParameters(dx_m=0.001, dy_m=0.001)
        result = evaluate_exodus_patent(params)
        manifest = generate_exodus_patent_manifest(result, source_head_sha="TEST_SHA", tested_checkout_sha="TEST_SHA")

        self.assertEqual(manifest["manifest_schema_version"], "1.2.0")
        self.assertEqual(manifest["phase"], "P2")
        self.assertEqual(manifest["patent_identifier"], "US11511891B2")
        self.assertIn("git_provenance", manifest)
        # Governing review dynamically updated from metadata (P2-R6-M2, P2-R7-M2, P2-R8-M2 & P2-R9)
        self.assertEqual(manifest["git_provenance"]["governing_review"], "P2_R17_REMEDIATION")
        self.assertEqual(manifest["git_provenance"]["governing_review"], CURRENT_GOVERNING_REVIEW)
        self.assertIn("parameter_audit", manifest)
        self.assertIn("h0_conventional_maxwell_stress", manifest)
        self.assertIn("finite_3d_apparatus_model", manifest)
        self.assertIn("h1_patent_alternative_prediction", manifest)
        self.assertIn("separated_fig21_nine_blade_epoxy_embodiment_summary", manifest)
        self.assertIn("fig21_nine_blade_3d_finite_model", manifest)
        self.assertIn("evaluated_controls_and_contextual_literature", manifest)
        self.assertIn("scientific_disposition", manifest)

        # P2-R8-F5: Strict JSON finiteness and serialization assertions
        json_str = json.dumps(manifest, indent=2, allow_nan=False)
        self.assertNotIn("NaN", json_str)
        self.assertNotIn("Infinity", json_str)
        parsed = json.loads(json_str)

        def _check_finiteness(obj, path=""):
            if isinstance(obj, dict):
                for k, v in obj.items():
                    _check_finiteness(v, f"{path}.{k}")
            elif isinstance(obj, list):
                for i, v in enumerate(obj):
                    _check_finiteness(v, f"{path}[{i}]")
            elif isinstance(obj, float):
                self.assertTrue(np.isfinite(obj), f"Non-finite float at {path}: {obj}")

        _check_finiteness(parsed)

        # Uncalibrated FIG. 21 fields must be None/null, NOT 0.0 or NaN
        fig21_model = manifest["fig21_nine_blade_3d_finite_model"]
        u_budget = fig21_model["uncertainty_budget_5_part"]
        self.assertIsNone(u_budget["domain_boundary_clearance_uncertainty_n"])
        self.assertIsNone(fig21_model["domain_boundary_placement_sensitivity_n"])
        self.assertIsNone(u_budget["combined_uncertainty_rss_n"])
        self.assertIsNone(u_budget["conservative_uncertainty_linear_n"])
        self.assertEqual(fig21_model["physical_scale_discrimination_status"], "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION")
        self.assertEqual(fig21_model["whole_body_3d_mechanical_accounting"], "UNVERIFIED_PENDING_CONFORMING_INTERFACE_MESHING")

        self.assertEqual(
            manifest["scientific_disposition"]["physical_thrust_measurement"],
            "NOT_MEASURED_AND_NOT_EVALUATED_NUMERICAL_SIMULATION_ONLY",
        )

    def test_calibrate_domain_clearance_uncertainty_3d(self):
        """Regression P2-R6-F2, P2-R7-F2 & P2-R8-F2: verify domain boundary clearance sensitivity calibration from >= 3 paired solves."""
        u_domain, meta = calibrate_domain_clearance_uncertainty_3d(
            dx_3d_m=0.002,
            dy_3d_m=0.002,
            dz_3d_m=0.004,
            clearance_multipliers=(1.0, 1.5, 2.0),
        )
        self.assertGreater(u_domain, 0.0)
        self.assertIn("delta_blade_n", meta)
        self.assertIn("delta_ground_n", meta)
        self.assertIn("direct_wall_reaction_x_n", meta)
        self.assertIn("domain_boundary_placement_sensitivity_n", meta)
        self.assertIn("domain_size_nominal_m", meta)
        self.assertIn("domain_size_expanded_m", meta)
        self.assertAlmostEqual(u_domain, meta["domain_boundary_placement_sensitivity_n"])
        # Direct wall reaction traction is non-zero
        self.assertNotEqual(meta["direct_wall_reaction_x_n"], 0.0)
        # Strict separation: placement sensitivity != direct wall reaction
        self.assertNotEqual(meta["domain_boundary_placement_sensitivity_n"], meta["direct_wall_reaction_x_n"])

        # P2-R8-F2: Monotonic decay of finite-difference coupling across levels
        self.assertEqual(len(meta["clearance_multipliers"]), 3)
        self.assertEqual(len(meta["step_differences_max_n"]), 2)
        self.assertTrue(meta["is_monotonically_decaying"])
        self.assertLess(meta["step_differences_max_n"][1], meta["step_differences_max_n"][0])
        self.assertEqual(meta["sensitivity_classification"], "FINITE_DIFFERENCE_PLACEMENT_SENSITIVITY_ESTIMATE_NOT_PROVEN_INFINITE_BOUND")

        # Test that altering domain placement sensitivity directly alters production gate RSS (when all 6 terms bounded/validated)
        _c_p = {
            "blade_length_m": 0.1016, "refinement_level": 3, "z_refinement_level": 3, "clearance_multiplier": 1.0,
            "lateral_dx_m": 0.0005291667, "lateral_dy_m": 0.0005291667, "axial_dz_m": 0.0042333333,
            "solve_id": "test_rss_domain_sens", "input_parameters_sha256": "b" * 64,
        }
        _m_p = lambda u: {
            "provenance_type": "mesh_convergence", "num_levels": 3, "is_qualified": True,
            "bound_classification": "VALIDATED_UNCERTAINTY_BOUND", "reported_uncertainty_n": u, "is_stale": False,
            "blade_length_m": 0.1016, "matched_lateral_level": 3, "z_refinement_level": 3,
            "referenced_clearance_multiplier": 1.0,
            "fixed_lateral_dx_m": 0.0005291667, "fixed_lateral_dy_m": 0.0005291667, "fixed_axial_dz_m": 0.0042333333,
            "solve_id": "test_rss_domain_sens", "input_parameters_sha256": "b" * 64,
            "evidence_source": "synthetic_unit_test_fixture:mesh", "evidence_artifact_sha256": "1" * 64,
            "qualification_scope": "synthetic_unit_test_fixture",
        }
        _a_p = lambda u: {
            "provenance_type": "axial_convergence", "num_levels": 3, "is_qualified": True,
            "bound_classification": "VALIDATED_UNCERTAINTY_BOUND", "reported_uncertainty_n": u,
            "blade_length_m": 0.1016, "matched_lateral_level": 3, "z_refinement_level": 3,
            "referenced_clearance_multiplier": 1.0,
            "fixed_lateral_dx_m": 0.0005291667, "fixed_lateral_dy_m": 0.0005291667, "finest_axial_dz_m": 0.0042333333,
            "solve_id": "test_rss_domain_sens", "input_parameters_sha256": "b" * 64,
            "evidence_source": "synthetic_unit_test_fixture:axial", "evidence_artifact_sha256": "2" * 64,
            "qualification_scope": "synthetic_unit_test_fixture",
            "is_stale": False,
        }
        _d_p = lambda u: {
            "provenance_type": "domain_truncation", "num_levels": 4, "is_qualified": True,
            "bound_classification": "VALIDATED_UNCERTAINTY_BOUND", "reported_uncertainty_n": u,
            "blade_length_m": 0.1016, "matched_lateral_level": 3, "z_refinement_level": 3,
            "fixed_lateral_dx_m": 0.0005291667, "fixed_lateral_dy_m": 0.0005291667, "fixed_axial_dz_m": 0.0042333333,
            "referenced_clearance_multiplier": 1.0,
            "solve_id": "test_rss_domain_sens", "input_parameters_sha256": "b" * 64,
            "evidence_source": "synthetic_unit_test_fixture:domain", "evidence_artifact_sha256": "3" * 64,
            "qualification_scope": "synthetic_unit_test_fixture",
            "is_stale": False,
        }
        _, _, _, _, rss_nom, _, _ = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=1.0e-6,
            mesh_force_discretization_uncertainty_n=5.0e-6,
            domain_boundary_clearance_uncertainty_n=1.0e-5,
            missing_parameter_model_uncertainty_n=0.0,
            relative_residual=0.001,
            whole_body_status="VERIFIED_CONSERVATIVE_ALL_BODIES_CLOSED",
            missing_parameter_model_is_bounded=True,
            z_mesh_discretization_uncertainty_n=1.0e-5,
            mesh_error_is_qualified=True,
            axial_error_is_qualified=True,
            domain_bound_is_qualified=True,
            mesh_qualification_provenance=_m_p(5.0e-6),
            axial_study_provenance=_a_p(1.0e-5),
            domain_qualification_provenance=_d_p(1.0e-5),
            evaluated_solve_context=_c_p,
            allow_synthetic_test_fixture=True,
        )
        _, _, _, _, rss_high, _, _ = evaluate_physical_scale_discrimination_gate(
            linear_algebra_solver_residual_n=1e-10,
            discrete_momentum_closure_residual_n=1.0e-6,
            mesh_force_discretization_uncertainty_n=5.0e-6,
            domain_boundary_clearance_uncertainty_n=2.0e-5,
            missing_parameter_model_uncertainty_n=0.0,
            relative_residual=0.001,
            whole_body_status="VERIFIED_CONSERVATIVE_ALL_BODIES_CLOSED",
            missing_parameter_model_is_bounded=True,
            z_mesh_discretization_uncertainty_n=1.0e-5,
            mesh_error_is_qualified=True,
            axial_error_is_qualified=True,
            domain_bound_is_qualified=True,
            mesh_qualification_provenance=_m_p(5.0e-6),
            axial_study_provenance=_a_p(1.0e-5),
            domain_qualification_provenance=_d_p(2.0e-5),
            evaluated_solve_context=_c_p,
            allow_synthetic_test_fixture=True,
        )
        self.assertIsNotNone(rss_nom)
        self.assertIsNotNone(rss_high)
        self.assertGreater(rss_high, rss_nom)

    def test_fig21_dielectric_closure_and_permittivity_sensitivity(self):
        """Regression P2-R6-F4, P2-R7-F3 & P2-R8-F3: FIG. 21 potting dielectric linearity, multi-resolution agreement, and unverified gate."""
        p21_base = replace(
            ExodusPatentParameters.fig_21_nine_blade_article(),
            enclosure_margin_x_m=0.015,
            enclosure_margin_y_m=0.015,
            enclosure_margin_z_m=0.010,
            blade_length_m=0.0254,
        )

        # 1. Permittivity sweep across eps_r in [1.5, 2.5, 3.8, 5.0] verifying linear proportionality to (eps_r - 1)
        eps_list = [1.5, 2.5, 3.8, 5.0]
        tractions = []
        for eps in eps_list:
            p_eps = replace(p21_base, dielectric_relative_permittivity=eps)
            res_eps = solve_exodus_electrostatics_3d(
                p_eps, dx_3d_m=0.00254, dy_3d_m=0.00254, dz_3d_m=0.00508, calibrate_domain_clearance=False
            )
            tractions.append(res_eps.finite_3d_dielectric_interface_traction_x_n)

        # Finding P2-R8-F3: Fit line F_diel vs (eps_r - 1), verify R^2 > 0.98 and relative intercept < 0.05
        x_chi = np.array(eps_list) - 1.0
        y_trac = np.array(tractions)
        slope, intercept = np.polyfit(x_chi, y_trac, 1)
        fit_residuals = y_trac - (slope * x_chi + intercept)
        ss_res = np.sum(fit_residuals ** 2)
        ss_tot = np.sum((y_trac - np.mean(y_trac)) ** 2)
        r2 = float(1.0 - (ss_res / ss_tot)) if ss_tot > 0 else 1.0
        rel_intercept = float(abs(intercept) / np.max(np.abs(y_trac)))

        # Finding P2-R8-F3: Linear fit F_diel vs (eps_r - 1) demonstrates monotonic response (R^2 > 0.98),
        # but exhibits a non-negligible intercept (|b|/max(|F|) ~ 0.19) due to 3D field redistribution
        # across the dielectric interface. Consequently, whole-body mechanical accounting is NOT closed.
        self.assertGreater(r2, 0.98, f"Permittivity monotonicity R^2 = {r2:.4f} must exceed 0.98")
        self.assertLess(rel_intercept, 0.25, f"Relative intercept |b|/max(|F|) = {rel_intercept:.4f} must be < 0.25")
        self.assertGreater(rel_intercept, 0.10, "Non-zero intercept must be honestly acknowledged")

        # 2. Multi-resolution interface-to-contour agreement sequence at nominal eps_r = 3.8
        res_lvl1 = solve_exodus_electrostatics_3d(
            p21_base, dx_3d_m=0.00254, dy_3d_m=0.00254, dz_3d_m=0.00508, calibrate_domain_clearance=False
        )
        res_lvl2 = solve_exodus_electrostatics_3d(
            p21_base, dx_3d_m=0.00127, dy_3d_m=0.00127, dz_3d_m=0.00254, calibrate_domain_clearance=False
        )

        # Component closure table across mesh levels (P2-R8-F3)
        closure_table = [
            {
                "level": 1,
                "blade_n": res_lvl1.finite_3d_blade_force_x_n,
                "ground_n": res_lvl1.finite_3d_ground_force_x_n,
                "dielectric_n": res_lvl1.finite_3d_dielectric_force_x_n,
                "wall_n": res_lvl1.finite_3d_enclosure_direct_wall_force_x_n,
                "net_residual_n": res_lvl1.finite_3d_net_system_force_x_n,
            },
            {
                "level": 2,
                "blade_n": res_lvl2.finite_3d_blade_force_x_n,
                "ground_n": res_lvl2.finite_3d_ground_force_x_n,
                "dielectric_n": res_lvl2.finite_3d_dielectric_force_x_n,
                "wall_n": res_lvl2.finite_3d_enclosure_direct_wall_force_x_n,
                "net_residual_n": res_lvl2.finite_3d_net_system_force_x_n,
            },
        ]
        for row in closure_table:
            self.assertNotEqual(row["dielectric_n"], 0.0)
            # Net residual is orders of magnitude above 23.7 uN threshold -> fails closed!
            self.assertGreater(abs(row["net_residual_n"]), 2.37e-5)

        self.assertIsNotNone(res_lvl1.finite_3d_dielectric_interface_to_contour_agreement_rel)
        self.assertIsNotNone(res_lvl2.finite_3d_dielectric_interface_to_contour_agreement_rel)
        self.assertGreater(res_lvl1.finite_3d_dielectric_interface_to_contour_agreement_rel, 0.0)
        self.assertGreater(res_lvl2.finite_3d_dielectric_interface_to_contour_agreement_rel, 0.0)

        # 3. Whole-body status remains unverified pending conforming meshing and virtual work remains None
        self.assertIsNone(res_lvl1.finite_3d_dielectric_virtual_work_x_n)
        self.assertIsNone(res_lvl2.finite_3d_dielectric_virtual_work_x_n)
        self.assertEqual(
            res_lvl2.whole_body_3d_mechanical_accounting,
            "UNVERIFIED_PENDING_CONFORMING_INTERFACE_MESHING",
        )
        self.assertFalse(res_lvl2.finite_3d_is_conserved)

    def test_governing_review_metadata_consistency(self):
        """Regression P2-R7-M2, P2-R8-M2, P2-R9 & P2-R10: Automated discovery matches CURRENT_GOVERNING_REVIEW and manifest metadata."""
        discovered = discover_governing_review_round(require_match=True)
        self.assertEqual(discovered, "P2_R17_REMEDIATION")
        self.assertEqual(CURRENT_GOVERNING_REVIEW, "P2_R17_REMEDIATION")
        self.assertEqual(discovered, CURRENT_GOVERNING_REVIEW)

    def test_p0_and_p1_baselines_remain_preserved(self):
        res = subprocess.run(
            ["git", "hash-object", "electrostatics_baseline.py"],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertEqual(res.stdout.strip(), "97f65dfa25db7730323edd5e52c98b17371fdeaa")

        self.assertTrue(os.path.exists("scalar_wave_3d.py"))
        self.assertTrue(os.path.exists("electrostatics_numerics.py"))
        self.assertTrue(os.path.exists("tests/test_p1_wave_3d.py"))
        self.assertTrue(os.path.exists("tests/test_p1_numerics.py"))


if __name__ == "__main__":
    unittest.main()
