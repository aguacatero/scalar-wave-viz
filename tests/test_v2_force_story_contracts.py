"""Contract & cross-language (Python + Node/JS) unit tests for Slice V2-A (Whole-Device Force Story).

Verifies frozen V2 Design Specification R4 (docs/V2_FORCE_STORY_SPEC.md, blob 7d4b66be574b937f3750d135f351d3b1e6e3f142):
- Cross-geometry non-conflation (V2-SPEC-R1-M1): Surface A vs Surface B separation, 3D PENDING_SCIENTIFIC_ACCEPTANCE.
- Exhaustive discriminated LedgerRowValue schema & rejection tests (V2-SPEC-R1-M2): signed 2D (Fx, Fy) vectors,
  no scalar coercion, no 0.0 coercion on null-value statuses, no cross-unit N vs N/m mixing, lossless native V1 codes.
- Simultaneous COMPUTED primary force budget + WITHHELD_INELIGIBLE_MESH_LEVEL study provenance using an ACTUAL
  adapter-generated HTTP-200 /api/v1/study payload preserving native { n, reason }[] verbatim (V2-SPEC-R2-L1, R3-M1).
- 8-predicate V1 -> V2 atomic sync & transport-epoch validation (V2-SPEC-R1-M3, V2-SPEC-R2-M1).
- 7-class <-> 5-category Scientific Charter crosswalk (V2-SPEC-R1-L1).
- Cryptographic frozen baseline SHA-1 verification and zero Track B P2 leakage.
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import electrostatics_baseline as eb  # noqa: E402
import electrostatics_numerics as en  # noqa: E402
import v1_solver_adapter as adapter  # noqa: E402
import v2_comparators as comp  # noqa: E402

EXPLORER_DIR = REPO_ROOT / "explorer"
V2_DATA_JS = EXPLORER_DIR / "v2_force_story_data.js"
V2_UI_JS = EXPLORER_DIR / "v2_force_story_ui.js"
INDEX_HTML = EXPLORER_DIR / "index.html"

EXPECTED_FROZEN_BLOBS = {
    "electrostatics_baseline.py": "97f65dfa25db7730323edd5e52c98b17371fdeaa",
    "electrostatics_numerics.py": "a29f1f3a55946f33760179677dd3dbeb6a2ebde2",
    "docs/V1_SOLVER_INTEGRATION_SPEC.md": "3ccf8ae0e8caa4d367d93eddd173dda98a13f00a",
    "docs/V2_FORCE_STORY_SPEC.md": "7d4b66be574b937f3750d135f351d3b1e6e3f142",
}


def git_blob_sha1(path: Path) -> str:
    data = path.read_bytes()
    header = f"blob {len(data)}\0".encode("utf-8")
    return hashlib.sha1(header + data).hexdigest()


def run_node_v2(js_body: str, payload: dict | None = None) -> dict:
    node_bin = shutil.which("node")
    if not node_bin:
        raise unittest.SkipTest("Node.js runtime not available")
    wrapper = (
        f"const D = require({json.dumps(str(V2_DATA_JS))});\n"
        "const input = JSON.parse(require('fs').readFileSync(0, 'utf8') || '{}');\n"
        "const result = (() => {\n"
        + js_body
        + "\n})();\n"
        "process.stdout.write(JSON.stringify(result));\n"
    )
    proc = subprocess.run(
        [node_bin, "-e", wrapper],
        input=json.dumps(payload or {}),
        text=True,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        raise AssertionError(f"Node script failed (rc={proc.returncode}): {proc.stderr}")
    return json.loads(proc.stdout)


class V2ForceStoryContractTests(unittest.TestCase):
    """Contract, schema-rejection, adapter-provenance, and isolation tests for Slice V2-A."""

    def test_frozen_baseline_blobs_and_zero_p2_leakage(self):
        """Frozen P0/P1 kernels, accepted V1 Spec R5, and accepted V2 Spec R4 must be byte-for-byte unchanged."""
        for rel_path, expected_sha in EXPECTED_FROZEN_BLOBS.items():
            actual = git_blob_sha1(REPO_ROOT / rel_path)
            self.assertEqual(actual, expected_sha, f"Frozen blob mismatch for {rel_path}")

        forbidden_p2_tokens = (
            "exodus_hypothesis_evaluator",
            "exodus_patent_geometry",
            "p2_exodus",
            "p2_geometry",
            "p2_solver",
        )
        for src_path in (V2_DATA_JS, V2_UI_JS):
            txt = src_path.read_text(encoding="utf-8")
            for tok in forbidden_p2_tokens:
                self.assertNotIn(tok, txt, f"Forbidden Track B P2 reference '{tok}' found in {src_path.name}")

        # Zero raw LaTeX delimiters in V2 data/UI/HTML
        raw_latex_pat = re.compile(r"\\(?:frac|nabla|varepsilon|propto|oint|partial)\b")
        for path in (V2_DATA_JS, V2_UI_JS, INDEX_HTML):
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(raw_latex_pat.search(text), f"Raw LaTeX delimiter leaked into {path.name}")

    def test_cross_geometry_non_conflation_and_charter_crosswalk(self):
        """V2-SPEC-R1-M1 & L1: Surface A/B separation, 3D P2 pending slots, and 7-to-5 Charter crosswalk."""
        res = run_node_v2(
            """
            const surfA = D.SURFACE_A_QUALITATIVE_3D_DUT;
            const surfB = D.SURFACE_B_QUANTITATIVE_ANALOGUES;
            const snap3d = D.buildForceLedgerSnapshot({
              activeModelMode: 'schematic_3d',
              activeViewContext: '3d_schematic',
              transportMode: 'live',
              transportEpoch: 0,
              solveState: 'idle',
              clientStateGeneration: 1,
              lastRenderedResponse: null,
              lastRenderedOrigin: null,
              lastError: null
            }, 0);
            const snap3dErrs = D.validateForceLedgerSnapshot(snap3d);

            // Reject schematic_3d_exodus masquerading as quantitative_p0_p1_analogues
            const badSurfaceSnap = JSON.parse(JSON.stringify(snap3d));
            badSurfaceSnap.comparison_surface = 'quantitative_p0_p1_analogues';
            const badSurfaceErrs = D.validateForceLedgerSnapshot(badSurfaceSnap);

            // Charter crosswalk completeness
            const covered = new Set();
            const cwIssues = [];
            for (const cls of D.EPISTEMIC_CLASSES) {
              const entry = D.EPISTEMIC_CROSSWALK[cls];
              if (!entry || !Array.isArray(entry.charter_categories) || entry.charter_categories.length === 0) {
                cwIssues.push('Missing crosswalk for ' + cls);
                continue;
              }
              for (const cat of entry.charter_categories) {
                if (!D.CHARTER_CATEGORIES.includes(cat)) cwIssues.push('Unknown category ' + cat);
                covered.add(cat);
              }
            }

            // CONDITIONAL_ESTIMATE without what_if_parameters must be rejected
            const condMissingWhatIf = D.validateLedgerRowValue({
              status: 'CONDITIONAL_ESTIMATE',
              value_n: 5e-3,
              unit: 'N',
              validity_regime: 'atmospheric_1atm_collisional',
              assumptions: ['1 atm collisional air'],
              what_if_parameters: []
            }, 'N', 'comparator_estimate');

            return {
              surfA,
              surfB,
              snap3d,
              snap3dErrs,
              badSurfaceErrs,
              covered: Array.from(covered),
              allCharter: Array.from(D.CHARTER_CATEGORIES),
              cwIssues,
              condMissingWhatIf,
              audit: D.H1_CONTESTED_DERIVATION_AUDIT
            };
            """
        )

        self.assertEqual(res["snap3dErrs"], [])
        self.assertGreater(len(res["badSurfaceErrs"]), 0)
        self.assertEqual(res["cwIssues"], [])
        self.assertEqual(set(res["covered"]), set(res["allCharter"]))
        self.assertGreater(len(res["condMissingWhatIf"]), 0)

        # Surface A must have zero 1D N / 2D N/m numerical benchmark strings
        surf_a_json = json.dumps(res["surfA"])
        self.assertIn("QUALITATIVE 3D EXODUS COMPARISON", res["surfA"]["banner"])
        self.assertIn("SEPARATE IDEALIZED P0/P1 BENCHMARK ANALOGUE", res["surfB"]["banner"])
        self.assertNotIn("N/m", surf_a_json)
        self.assertIsNone(re.search(r"[+-]?\d+(?:\.\d+)?(?:e[+-]?\d+)?\s*N(?:/m)?\b", surf_a_json))
        self.assertNotIn("8.38e-2", surf_a_json)

        # H0 and H1 3D slots must be PENDING_SCIENTIFIC_ACCEPTANCE
        hyps = {h["id"]: h for h in res["surfA"]["hypotheses"]}
        self.assertEqual(hyps["H0"]["quantitative_3d_status"], "PENDING_SCIENTIFIC_ACCEPTANCE")
        self.assertEqual(hyps["H1"]["quantitative_3d_status"], "PENDING_SCIENTIFIC_ACCEPTANCE")

        # Eq. (4) & Eq. (11) audit ledger present
        refs = [a["equation_ref"] for a in res["audit"]]
        self.assertIn("US11511891B2 Eq. (4)", refs)
        self.assertIn("US11511891B2 Eq. (11)", refs)

        # 3D snapshot must have NONE unit domain, zero computed rows, and invariant thrust disclaimer
        self.assertEqual(res["snap3d"]["unit_domain"], "NONE")
        self.assertEqual(res["snap3d"]["whole_body_thrust_status"], "NOT MEASURED / NOT ESTABLISHED")
        self.assertEqual(res["snap3d"]["p2_scientific_status"], "PENDING_SCIENTIFIC_ACCEPTANCE")
        for row in res["snap3d"]["rows"]:
            self.assertNotIn(row["quantity"]["status"], ("COMPUTED_SCALAR_1D", "COMPUTED_VECTOR_2D", "COMPUTED_RESIDUAL_2D"))
            self.assertIsNone(row["quantity"]["value"])

    def test_typed_schema_rejection_matrix(self):
        """V2-SPEC-R1-M2 & R3-M1: Reject scalar coercion, 0.0 coercion of nulls, cross-unit mixing, and lossy failed_levels."""
        res = run_node_v2(
            """
            const checks = {};

            // 1. Scalar-only value on 2D vector row rejected
            checks.scalarOn2D = D.validateLedgerRowValue({
              status: 'COMPUTED_VECTOR_2D',
              value: 0.05,
              fx_n_per_m: 0.05,
              fy_n_per_m: 0.0,
              magnitude_n_per_m: 0.05,
              unit: 'N/m',
              uncertainty: { status: 'NUMERICAL_RESIDUAL_ONLY', value: null, unit: 'N/m', note: 'test' }
            }, 'N/m', 'primary_force_budget');

            // 2. Omitting signed fy_n_per_m rejected
            checks.missingFy = D.validateLedgerRowValue({
              status: 'COMPUTED_VECTOR_2D',
              fx_n_per_m: 0.05,
              magnitude_n_per_m: 0.05,
              unit: 'N/m',
              uncertainty: { status: 'NUMERICAL_RESIDUAL_ONLY', value: null, unit: 'N/m', note: 'test' }
            }, 'N/m', 'primary_force_budget');

            // 3. Cross-unit (1D scalar in N/m context & 2D vector in N context) rejected
            checks.crossUnit1Din2D = D.validateLedgerRowValue({
              status: 'COMPUTED_SCALAR_1D',
              value_n: 1.0,
              unit: 'N',
              uncertainty: { status: 'NOT_ASSESSED', value: null, unit: 'N', note: 'test' }
            }, 'N/m', 'primary_force_budget');

            checks.crossUnit2Din1D = D.validateLedgerRowValue({
              status: 'COMPUTED_VECTOR_2D',
              fx_n_per_m: 1.0,
              fy_n_per_m: 0.0,
              magnitude_n_per_m: 1.0,
              unit: 'N/m',
              uncertainty: { status: 'NUMERICAL_RESIDUAL_ONLY', value: null, unit: 'N/m', note: 'test' }
            }, 'N', 'primary_force_budget');

            // 4. Numeric 0.0 on EVERY null-value status MUST be rejected
            const nullZeroRejections = {};
            const nullStatuses = [
              { status: 'UNKNOWN_UNMODELED', value: 0.0, reason_code: 'R', note: 'N' },
              { status: 'OUT_OF_MODEL_VALIDITY_REGIME', value: 0.0, reason_code: 'R', note: 'N' },
              { status: 'INVALID_COMPARATOR_INPUT', value: 0.0, reason_code: 'R', note: 'N' },
              { status: 'NOT_APPLICABLE_VACUUM_MODEL', value: 0.0, reason_code: 'R', note: 'N' },
              { status: 'NOT_APPLICABLE_OPEN_1D_LIMIT', value: 0.0, reason_code: 'R', note: 'N' },
              { status: 'CLEARED_PENDING_OR_INACTIVE', value: 0.0, reason_code: 'R', note: 'N' },
              { status: 'NOT_RUN_SWEEP_TERMINATED', value: 0.0, reason_code: 'R', note: 'N' },
              { status: 'PENDING_SCIENTIFIC_ACCEPTANCE', value: 0.0, blocking_gate: 'TRACK_B_P2', note: 'N' },
              { status: 'WITHHELD_INVALID_CONTOUR_TOPOLOGY', value: 0.0, http_status: 200, native_v1_code: 'WITHHELD_INVALID_CONTOUR_TOPOLOGY', diagnostic: 'D' },
              { status: 'WITHHELD_INELIGIBLE_PRIMARY_GRID', value: 0.0, http_status: 200, native_v1_code: 'WITHHELD_INELIGIBLE_PRIMARY_GRID', diagnostic: 'D' },
              { status: 'WITHHELD_INELIGIBLE_MESH_LEVEL', value: 0.0, http_status: 200, native_v1_code: 'WITHHELD_INELIGIBLE_MESH_LEVEL', failed_levels: [{ n: 41, reason: 'r' }], diagnostic: 'D' },
              { status: 'REJECTED_INVALID_FORCE_DOMAIN', value: 0.0, http_status: 400, native_v1_code: 'INVALID_FORCE_DOMAIN', diagnostic: 'D' },
              { status: 'UNAVAILABLE_SOLVER_ERROR', value: 0.0, http_status: 500, native_v1_code: 'HTTP_500', diagnostic: 'D' }
            ];
            for (const item of nullStatuses) {
              const scope = item.status === 'WITHHELD_INELIGIBLE_MESH_LEVEL' ? 'convergence_study' : 'primary_force_budget';
              nullZeroRejections[item.status] = D.validateLedgerRowValue(item, 'N/m', scope);
            }
            checks.nullZeroRejections = nullZeroRejections;

            // 5. WITHHELD_INELIGIBLE_MESH_LEVEL on primary_force_budget MUST be rejected
            checks.studyStatusOnPrimary = D.validateLedgerRowValue({
              status: 'WITHHELD_INELIGIBLE_MESH_LEVEL',
              value: null,
              http_status: 200,
              native_v1_code: 'WITHHELD_INELIGIBLE_MESH_LEVEL',
              failed_levels: [{ n: 41, reason: 'too coarse' }],
              diagnostic: 'D'
            }, 'N/m', 'primary_force_budget');

            // 6. Lossy failed_levels: [41] number-only array MUST be rejected on BOTH row and study record
            checks.lossyNumberArrayRow = D.validateLedgerRowValue({
              status: 'WITHHELD_INELIGIBLE_MESH_LEVEL',
              value: null,
              http_status: 200,
              native_v1_code: 'WITHHELD_INELIGIBLE_MESH_LEVEL',
              failed_levels: [41],
              diagnostic: 'D'
            }, 'N/m', 'convergence_study');

            checks.lossyNumberArrayStudy = D.validateConvergenceStudyRecord({
              source_scope: 'convergence_study',
              status: 'WITHHELD_INELIGIBLE_MESH_LEVEL',
              force_mesh_sensitivity_status: 'WITHHELD_INELIGIBLE_MESH_LEVEL',
              study_n_list: [41, 81, 101],
              failed_levels: [41],
              rows: [],
              derived_sensitivity: null,
              native_v1_code: 'WITHHELD_INELIGIBLE_MESH_LEVEL',
              value: null
            });

            // 7. Fabricated study rows or 0.0 placeholder on withheld study MUST be rejected
            checks.fabricatedStudyRows = D.validateConvergenceStudyRecord({
              source_scope: 'convergence_study',
              status: 'WITHHELD_INELIGIBLE_MESH_LEVEL',
              force_mesh_sensitivity_status: 'WITHHELD_INELIGIBLE_MESH_LEVEL',
              study_n_list: [41, 81, 101],
              failed_levels: [{ n: 41, reason: 'r < 3h' }],
              rows: [{ n: 41, left_electrode_fx_n_per_m: 0.0 }],
              derived_sensitivity: null,
              native_v1_code: 'WITHHELD_INELIGIBLE_MESH_LEVEL',
              value: null
            });

            checks.zeroPlaceholderStudy = D.validateConvergenceStudyRecord({
              source_scope: 'convergence_study',
              status: 'WITHHELD_INELIGIBLE_MESH_LEVEL',
              force_mesh_sensitivity_status: 'WITHHELD_INELIGIBLE_MESH_LEVEL',
              study_n_list: [41, 81, 101],
              failed_levels: [{ n: 41, reason: 'r < 3h' }],
              rows: [],
              derived_sensitivity: null,
              native_v1_code: 'WITHHELD_INELIGIBLE_MESH_LEVEL',
              value: 0.0
            });

            return checks;
            """
        )

        self.assertGreater(len(res["scalarOn2D"]), 0)
        self.assertGreater(len(res["missingFy"]), 0)
        self.assertGreater(len(res["crossUnit1Din2D"]), 0)
        self.assertGreater(len(res["crossUnit2Din1D"]), 0)
        self.assertGreater(len(res["studyStatusOnPrimary"]), 0)
        self.assertGreater(len(res["lossyNumberArrayRow"]), 0)
        self.assertGreater(len(res["lossyNumberArrayStudy"]), 0)
        self.assertGreater(len(res["fabricatedStudyRows"]), 0)
        self.assertGreater(len(res["zeroPlaceholderStudy"]), 0)
        for st_name, errs in res["nullZeroRejections"].items():
            self.assertGreater(len(errs), 0, f"Status {st_name} failed to reject value: 0.0")

    def test_real_adapter_simultaneous_computed_primary_and_withheld_study_provenance(self):
        """V2-SPEC-R2-L1 & R3-M1: Actual HTTP-200 /api/v1/study payload preserves primary N/m vectors & verbatim { n, reason }."""
        req = {
            "request_id": 19,
            "mode": "grounded_box_2d",
            "parameters": {
                "n": 101,
                "box_width_m": 0.160,
                "left_electrode": {"center_x_m": -0.015, "center_y_m": 0.0, "radius_m": 0.007, "voltage_v": -20000.0},
                "right_electrode": {"center_x_m": 0.015, "center_y_m": 0.0, "radius_m": 0.007, "voltage_v": 0.0},
            },
            "probe_xy_m": [0.0, 0.0],
            "study_n_list": [41, 81, 101],
        }
        norm = adapter.validate_and_normalize_request("/api/v1/study", req)
        http_status, real_resp = adapter.solve_normalized_request(norm)

        self.assertEqual(http_status, 200)
        self.assertEqual(real_resp["force_budget_status"], "COMPUTED")
        self.assertEqual(real_resp["force_study"]["status"], "WITHHELD_INELIGIBLE_MESH_LEVEL")
        self.assertIsInstance(real_resp["force_study"]["failed_levels"], list)
        self.assertEqual(len(real_resp["force_study"]["failed_levels"]), 1)
        expected_failed = real_resp["force_study"]["failed_levels"][0]
        self.assertEqual(expected_failed["n"], 41)
        self.assertIn("< 3h", expected_failed["reason"])

        # Strip large solution matrices for snappy JSON stdin handoff while keeping every force/study/provenance field verbatim
        trimmed_resp = {k: v for k, v in real_resp.items() if k != "solution"}
        res = run_node_v2(
            """
            const resp = input.resp;
            const v1State = {
              activeModelMode: 'grounded_box_2d',
              activeViewContext: 'v1_2d',
              activeEndpoint: '/api/v1/study',
              transportMode: 'live',
              transportEpoch: 2,
              solveState: 'ready',
              clientStateGeneration: 5,
              currentCanonicalFingerprint: resp.input_fingerprint,
              latestDispatchedRequestId: resp.request_id,
              isComputed2DActive: true,
              lastRenderedResponse: resp,
              lastRenderedOrigin: { transportMode: 'live', transportEpoch: 2 },
              lastError: null
            };
            const snap = D.buildForceLedgerSnapshot(v1State, 4);
            const errs = D.validateForceLedgerSnapshot(snap);

            // Also test WITHHELD_INVALID_CONTOUR_TOPOLOGY study record preservation
            const topoResp = JSON.parse(JSON.stringify(resp));
            topoResp.force_mesh_sensitivity_status = 'WITHHELD_INVALID_CONTOUR_TOPOLOGY';
            topoResp.force_study = {
              status: 'WITHHELD_INVALID_CONTOUR_TOPOLOGY',
              study_n_list: [41, 81, 101],
              failed_levels: [{ n: 41, reason: 'Snapped contour intersected conductor mask at n=41' }],
              rows: [],
              derived_sensitivity: null
            };
            const topoState = Object.assign({}, v1State, { lastRenderedResponse: topoResp });
            const topoSnap = D.buildForceLedgerSnapshot(topoState, 4);
            const topoErrs = D.validateForceLedgerSnapshot(topoSnap);

            return { snap, errs, topoSnap, topoErrs };
            """,
            {"resp": trimmed_resp},
        )

        self.assertEqual(res["errs"], [])
        self.assertEqual(res["topoErrs"], [])
        snap = res["snap"]
        fb = real_resp["force_budget"]

        # Primary rows preserved untouched under source_scope === "primary_force_budget"
        rows_by_id = {r["row_id"]: r for r in snap["rows"]}
        self.assertEqual(rows_by_id["dut_active_electrode"]["source_scope"], "primary_force_budget")
        self.assertEqual(rows_by_id["dut_active_electrode"]["quantity"]["status"], "COMPUTED_VECTOR_2D")
        self.assertAlmostEqual(rows_by_id["dut_active_electrode"]["quantity"]["fx_n_per_m"], fb["left_electrode_fx_n_per_m"], places=12)
        self.assertAlmostEqual(rows_by_id["dut_active_electrode"]["quantity"]["fy_n_per_m"], fb["left_electrode_fy_n_per_m"], places=12)
        self.assertEqual(rows_by_id["boundary_b_enclosure_reaction"]["quantity"]["status"], "COMPUTED_VECTOR_2D")
        self.assertAlmostEqual(rows_by_id["boundary_b_enclosure_reaction"]["quantity"]["fx_n_per_m"], fb["enclosure_reaction_fx_n_per_m"], places=12)
        self.assertEqual(rows_by_id["boundary_c_closure_residual"]["quantity"]["status"], "COMPUTED_RESIDUAL_2D")
        self.assertEqual(rows_by_id["boundary_c_closure_residual"]["quantity"]["force_closure_status"], "BALANCED_WITHIN_TOLERANCE")

        # Independent study record preserves native { n, reason } verbatim with zero fabricated study rows or 0.0
        sp = snap["convergence_study_provenance"]
        self.assertEqual(sp["source_scope"], "convergence_study")
        self.assertEqual(sp["status"], "WITHHELD_INELIGIBLE_MESH_LEVEL")
        self.assertEqual(sp["native_v1_code"], "WITHHELD_INELIGIBLE_MESH_LEVEL")
        self.assertEqual(sp["rows"], [])
        self.assertIsNone(sp["derived_sensitivity"])
        self.assertIsNone(sp["value"])
        self.assertEqual(sp["failed_levels"], [expected_failed])

        # Topology study withholding also preserves primary vectors and verbatim reason
        tsp = res["topoSnap"]["convergence_study_provenance"]
        self.assertEqual(tsp["status"], "WITHHELD_INVALID_CONTOUR_TOPOLOGY")
        self.assertEqual(tsp["failed_levels"], [{"n": 41, "reason": "Snapped contour intersected conductor mask at n=41"}])
        self.assertEqual(res["topoSnap"]["rows"][0]["quantity"]["status"], "COMPUTED_VECTOR_2D")

    def test_lossless_v1_withheld_error_and_eight_predicate_transport_sync(self):
        """V2-SPEC-R1-M2, R1-M3, R2-M1: Lossless native statuses and 8-predicate transport-epoch clearing."""
        res = run_node_v2(
            """
            const baseResp = {
              request_id: 11,
              input_fingerprint: 'fp-abc',
              model_id: 'grounded_box_2d',
              force_budget_status: 'COMPUTED',
              force_budget: {
                units: 'N/m',
                left_electrode_fx_n_per_m: 0.08,
                left_electrode_fy_n_per_m: 0.0,
                right_electrode_fx_n_per_m: -0.16,
                right_electrode_fy_n_per_m: 0.0,
                enclosure_reaction_fx_n_per_m: 0.080001,
                enclosure_reaction_fy_n_per_m: 0.0,
                net_electrostatic_force_fx_n_per_m: 1e-6,
                net_electrostatic_force_fy_n_per_m: 0.0,
                net_electrostatic_force_norm_n_per_m: 1e-6,
                relative_closure_residual: 1e-5,
                tolerance_n_per_m: 1e-4,
                is_force_balanced_to_tolerance: true,
                force_closure_status: 'BALANCED_WITHIN_TOLERANCE'
              },
              force_study: null,
              provenance: { source_head_sha: 'abc123', kernel_blob_sha1: D.FROZEN_KERNEL_BLOB_SHA1 }
            };
            const readyState = {
              activeModelMode: 'grounded_box_2d',
              activeViewContext: 'v1_2d',
              activeEndpoint: '/api/v1/solve',
              transportMode: 'live',
              transportEpoch: 3,
              solveState: 'ready',
              clientStateGeneration: 10,
              currentCanonicalFingerprint: 'fp-abc',
              latestDispatchedRequestId: 11,
              isComputed2DActive: true,
              lastRenderedResponse: baseResp,
              lastRenderedOrigin: { transportMode: 'live', transportEpoch: 3 },
              lastError: null
            };

            // 1. Valid 8/8 predicates
            const okPred = D.evaluateV1SyncPredicates(readyState, 10);

            // 2. Transport mode switched live -> offline with stale lastRenderedOrigin -> MUST fail predicate 8
            const mismatchTransport = Object.assign({}, readyState, { transportMode: 'offline', transportEpoch: 4 });
            const predMismatch = D.evaluateV1SyncPredicates(mismatchTransport, 10);
            const clearedSnap = D.buildForceLedgerSnapshot(mismatchTransport, 10);
            const clearedErrs = D.validateForceLedgerSnapshot(clearedSnap);

            // 3. Same transportMode ('live') after live->offline->live roundtrip (epoch 3 vs 5) -> MUST fail predicate 8
            const roundtripEpoch = Object.assign({}, readyState, { transportMode: 'live', transportEpoch: 5 });
            const predRoundtrip = D.evaluateV1SyncPredicates(roundtripEpoch, 10);

            // 4. Forged computed snapshot with mismatched response_origin_transport MUST be rejected by validator
            const forged = D.buildForceLedgerSnapshot(readyState, 10);
            forged.transport_mode = 'offline';
            const forgedErrs = D.validateForceLedgerSnapshot(forged);

            // 5. Lossless native 400 INVALID_FORCE_DOMAIN
            const errDomainState = Object.assign({}, readyState, {
              solveState: 'error',
              lastRenderedResponse: null,
              lastRenderedOrigin: null,
              lastError: { code: 'INVALID_FORCE_DOMAIN', message: 'r < 3h', httpStatus: 400 }
            });
            const errDomainSnap = D.buildForceLedgerSnapshot(errDomainState, 10);

            // 6. Lossless native 200 WITHHELD_INVALID_CONTOUR_TOPOLOGY & WITHHELD_INELIGIBLE_PRIMARY_GRID
            const topoResp = Object.assign({}, baseResp, {
              force_budget: null,
              force_budget_status: 'WITHHELD_INVALID_CONTOUR_TOPOLOGY',
              force_budget_diagnostic: 'Snapped contour invalid'
            });
            const topoSnap = D.buildForceLedgerSnapshot(Object.assign({}, readyState, { lastRenderedResponse: topoResp }), 10);

            const primIneligResp = Object.assign({}, baseResp, {
              force_budget: null,
              force_budget_status: 'WITHHELD_INELIGIBLE_PRIMARY_GRID',
              force_budget_diagnostic: 'Primary grid n=41 ineligible'
            });
            const primIneligSnap = D.buildForceLedgerSnapshot(Object.assign({}, readyState, { lastRenderedResponse: primIneligResp }), 10);

            return {
              okPred,
              predMismatch,
              clearedStatus: clearedSnap.rows[0].quantity.status,
              clearedReason: clearedSnap.rows[0].quantity.reason_code,
              clearedErrs,
              predRoundtrip,
              forgedErrs,
              errDomainQty: errDomainSnap.rows[0].quantity,
              errDomainErrs: D.validateForceLedgerSnapshot(errDomainSnap),
              topoQty: topoSnap.rows[0].quantity,
              topoErrs: D.validateForceLedgerSnapshot(topoSnap),
              primIneligQty: primIneligSnap.rows[0].quantity,
              primIneligErrs: D.validateForceLedgerSnapshot(primIneligSnap)
            };
            """
        )

        self.assertTrue(res["okPred"]["ok"])
        self.assertFalse(res["predMismatch"]["ok"])
        self.assertEqual(res["predMismatch"]["failedPredicate"], 8)
        self.assertEqual(res["predMismatch"]["reasonCode"], "TRANSPORT_EPOCH_MISMATCH")
        self.assertEqual(res["clearedStatus"], "CLEARED_PENDING_OR_INACTIVE")
        self.assertEqual(res["clearedReason"], "TRANSPORT_EPOCH_MISMATCH")
        self.assertEqual(res["clearedErrs"], [])
        self.assertFalse(res["predRoundtrip"]["ok"])
        self.assertEqual(res["predRoundtrip"]["reasonCode"], "TRANSPORT_EPOCH_MISMATCH")
        self.assertGreater(len(res["forgedErrs"]), 0)

        self.assertEqual(res["errDomainQty"]["status"], "REJECTED_INVALID_FORCE_DOMAIN")
        self.assertEqual(res["errDomainQty"]["native_v1_code"], "INVALID_FORCE_DOMAIN")
        self.assertIsNone(res["errDomainQty"]["value"])
        self.assertEqual(res["errDomainErrs"], [])

        self.assertEqual(res["topoQty"]["status"], "WITHHELD_INVALID_CONTOUR_TOPOLOGY")
        self.assertIsNone(res["topoQty"]["value"])
        self.assertEqual(res["topoErrs"], [])

        self.assertEqual(res["primIneligQty"]["status"], "WITHHELD_INELIGIBLE_PRIMARY_GRID")
        self.assertIsNone(res["primIneligQty"]["value"])
        self.assertEqual(res["primIneligErrs"], [])

    def test_exact_p1_integration_contour_parity_and_withheld_suppression(self):
        """V2-A-R1-M1: JS snapped P1 contours match frozen electrostatics_numerics.py across unequal radii, off-axis, n, W; withheld budgets return null."""
        cases = [
            {
                "name": "unequal_radii_off_axis_80mm_n81",
                "n": 81,
                "box_width_m": 0.080,
                "left": (-0.016, 0.006, 0.005, -20000.0),
                "right": (0.015, -0.004, 0.009, 0.0),
            },
            {
                "name": "asymmetric_hv_bench_80mm_n101",
                "n": 101,
                "box_width_m": 0.080,
                "left": (-0.015, 0.0, 0.007, -20000.0),
                "right": (0.015, 0.0, 0.007, 0.0),
            },
            {
                "name": "wide_160mm_unequal_off_axis_n101",
                "n": 101,
                "box_width_m": 0.160,
                "left": (-0.015, 0.008, 0.007, -20000.0),
                "right": (0.018, -0.005, 0.008, 0.0),
            },
            {
                "name": "tight_40mm_dynamic_margin_n61",
                "n": 61,
                "box_width_m": 0.040,
                "left": (-0.010, 0.003, 0.004, -5000.0),
                "right": (0.010, -0.002, 0.0035, 5000.0),
            },
        ]

        py_payload = []
        py_expected = {}
        orig_contour_fn = en.compute_maxwell_stress_contour
        for c in cases:
            lx, ly, lr, lv = c["left"]
            rx, ry, rr, rv = c["right"]
            cfg = eb.GroundedBoxConfig(
                n=c["n"],
                box_width_m=c["box_width_m"],
                left_electrode=eb.ElectrodeConfig(center_x_m=lx, center_y_m=ly, radius_m=lr, voltage_v=lv),
                right_electrode=eb.ElectrodeConfig(center_x_m=rx, center_y_m=ry, radius_m=rr, voltage_v=rv),
            )
            sol = eb.electrode_pair_in_grounded_box(config=cfg)
            captured = []

            def _spy_contour(*args, **kwargs):
                res_c = orig_contour_fn(*args, **kwargs)
                captured.append(res_c)
                return res_c

            en.compute_maxwell_stress_contour = _spy_contour
            try:
                fb = en.evaluate_whole_apparatus_force_budget(sol)
            finally:
                en.compute_maxwell_stress_contour = orig_contour_fn
            self.assertEqual(len(captured), 3)
            c_left_py, c_right_py, c_enc_py = captured
            py_expected[c["name"]] = {
                "c_left": {
                    "indices": list(c_left_py.contour_indices),
                    "x_range": list(c_left_py.contour_x_range_m),
                    "y_range": list(c_left_py.contour_y_range_m),
                },
                "c_right": {
                    "indices": list(c_right_py.contour_indices),
                    "x_range": list(c_right_py.contour_x_range_m),
                    "y_range": list(c_right_py.contour_y_range_m),
                },
                "c_enclosure_inner": {
                    "indices": list(c_enc_py.contour_indices),
                    "x_range": list(c_enc_py.contour_x_range_m),
                    "y_range": list(c_enc_py.contour_y_range_m),
                },
            }
            py_payload.append({
                "name": c["name"],
                "resp": {
                    "force_budget_status": "COMPUTED",
                    "force_budget": {"left_electrode_fx_n_per_m": fb.left_electrode_fx_n_per_m},
                    "parameters": {
                        "n": c["n"],
                        "box_width_m": c["box_width_m"],
                        "left_electrode": {"center_x_m": lx, "center_y_m": ly, "radius_m": lr, "voltage_v": lv},
                        "right_electrode": {"center_x_m": rx, "center_y_m": ry, "radius_m": rr, "voltage_v": rv},
                    },
                    "solution": {"grid_spacing_m": float(sol.grid_spacing_m)},
                },
            })

        res = run_node_v2(
            """
            const computed = {};
            for (const item of input.cases) {
              computed[item.name] = D.computeExactP1IntegrationContours(item.resp);
            }
            const sample = input.cases[0].resp;
            const withheldTopo = D.computeExactP1IntegrationContours(Object.assign({}, sample, {
              force_budget_status: 'WITHHELD_INVALID_CONTOUR_TOPOLOGY',
              force_budget: null
            }));
            const withheldPrimary = D.computeExactP1IntegrationContours(Object.assign({}, sample, {
              force_budget_status: 'WITHHELD_INELIGIBLE_PRIMARY_GRID',
              force_budget: null
            }));
            const missingBudget = D.computeExactP1IntegrationContours(Object.assign({}, sample, {
              force_budget: null
            }));
            return { computed, withheldTopo, withheldPrimary, missingBudget };
            """,
            {"cases": py_payload},
        )

        for name, exp in py_expected.items():
            got = res["computed"][name]
            self.assertIsNotNone(got, f"Expected non-null contours for {name}")
            for cname in ("c_left", "c_right", "c_enclosure_inner"):
                self.assertEqual(
                    got[cname]["contour_indices"],
                    exp[cname]["indices"],
                    f"Contour index mismatch for {name}.{cname}",
                )
                for idx in (0, 1):
                    self.assertAlmostEqual(got[cname]["contour_x_range_m"][idx], exp[cname]["x_range"][idx], delta=1e-12)
                    self.assertAlmostEqual(got[cname]["contour_y_range_m"][idx], exp[cname]["y_range"][idx], delta=1e-12)

        # Unequal radii case must produce distinct contour spans for left vs right electrode
        unequal = res["computed"]["unequal_radii_off_axis_80mm_n81"]
        left_span = unequal["c_left"]["contour_x_range_m"][1] - unequal["c_left"]["contour_x_range_m"][0]
        right_span = unequal["c_right"]["contour_x_range_m"][1] - unequal["c_right"]["contour_x_range_m"][0]
        self.assertGreater(right_span, left_span)

        # Withheld / unavailable budgets MUST return null (suppressing contours)
        self.assertIsNone(res["withheldTopo"])
        self.assertIsNone(res["withheldPrimary"])
        self.assertIsNone(res["missingBudget"])

    def test_exhaustive_schema_validation_counterexamples(self):
        """V2-A-R1-M2: Reject every §7.3 counterexample from Review #6080392750 (uncertainty, vector/residual norms, units, study_n_list, crosswalk, snapshot provenance)."""
        res = run_node_v2(
            """
            const out = {};

            // 1. COMPUTED_VECTOR_2D inconsistent magnitude_n_per_m AND mismatched uncertainty.unit ('N' inside 'N/m')
            out.vecBadMagAndUncUnit = D.validateLedgerRowValue({
              status: 'COMPUTED_VECTOR_2D',
              fx_n_per_m: 3.0,
              fy_n_per_m: 4.0,
              magnitude_n_per_m: 99.0,
              unit: 'N/m',
              uncertainty: { status: 'NOT_ASSESSED', value: null, unit: 'N', note: 'wrong unit' }
            }, 'N/m', 'primary_force_budget');

            out.vecValid = D.validateLedgerRowValue({
              status: 'COMPUTED_VECTOR_2D',
              fx_n_per_m: 3.0,
              fy_n_per_m: 4.0,
              magnitude_n_per_m: 5.0,
              unit: 'N/m',
              uncertainty: { status: 'NUMERICAL_RESIDUAL_ONLY', value: null, unit: 'N/m', note: 'valid' }
            }, 'N/m', 'primary_force_budget');

            // 2. NullableUncertainty edge cases: NOT_ASSESSED/UNBOUNDED_UNKNOWN with 0.0, negative BOUNDED, invalid status
            out.uncNotAssessedZero = D.validateNullableUncertainty({ status: 'NOT_ASSESSED', value: 0.0, unit: 'N', note: 'bad' }, 'N');
            out.uncUnboundedZero = D.validateNullableUncertainty({ status: 'UNBOUNDED_UNKNOWN', value: 0.0, unit: 'N/m', note: 'bad' }, 'N/m');
            out.uncNegBounded = D.validateNullableUncertainty({ status: 'BOUNDED', value: -1e-4, unit: 'N/m', note: 'bad' }, 'N/m');
            out.uncBadStatus = D.validateNullableUncertainty({ status: 'APPROX', value: 1e-4, unit: 'N/m', note: 'bad' }, 'N/m');

            // 3. COMPUTED_RESIDUAL_2D inconsistent norm and negative relative_closure_residual
            out.resBadNorm = D.validateLedgerRowValue({
              status: 'COMPUTED_RESIDUAL_2D',
              net_fx_n_per_m: 3e-5,
              net_fy_n_per_m: 4e-5,
              norm_n_per_m: 9e-5,
              relative_closure_residual: 1e-4,
              tolerance_n_per_m: 1e-4,
              is_force_balanced_to_tolerance: true,
              force_closure_status: 'BALANCED_WITHIN_TOLERANCE',
              unit: 'N/m'
            }, 'N/m', 'primary_force_budget');

            out.resNegRel = D.validateLedgerRowValue({
              status: 'COMPUTED_RESIDUAL_2D',
              net_fx_n_per_m: 3e-5,
              net_fy_n_per_m: 4e-5,
              norm_n_per_m: 5e-5,
              relative_closure_residual: -0.05,
              tolerance_n_per_m: 1e-4,
              is_force_balanced_to_tolerance: true,
              force_closure_status: 'BALANCED_WITHIN_TOLERANCE',
              unit: 'N/m'
            }, 'N/m', 'primary_force_budget');

            // 4. CONDITIONAL_ESTIMATE (unit 'N') inside 'N/m' domain MUST be rejected; non-string assumptions rejected; valid 'N' accepted
            out.condIn2DDomain = D.validateLedgerRowValue({
              status: 'CONDITIONAL_ESTIMATE',
              value_n: 5e-3,
              unit: 'N',
              validity_regime: 'atmospheric_1atm_collisional',
              assumptions: ['1 atm air'],
              what_if_parameters: ['corona_current_ua']
            }, 'N/m', 'comparator_estimate');

            out.condNonStringWhatIf = D.validateLedgerRowValue({
              status: 'CONDITIONAL_ESTIMATE',
              value_n: 5e-3,
              unit: 'N',
              validity_regime: 'atmospheric_1atm_collisional',
              assumptions: ['1 atm air'],
              what_if_parameters: [42]
            }, 'N', 'comparator_estimate');

            out.condValid1D = D.validateLedgerRowValue({
              status: 'CONDITIONAL_ESTIMATE',
              value_n: 5e-3,
              unit: 'N',
              validity_regime: 'atmospheric_1atm_collisional',
              assumptions: ['1 atm air'],
              what_if_parameters: ['corona_current_ua']
            }, 'N', 'comparator_estimate');

            // 5. ConvergenceStudyStatusRecord.study_n_list non-integer elements ["41", true] & n < 3 MUST be rejected
            out.studyBadNListWithheld = D.validateConvergenceStudyRecord({
              source_scope: 'convergence_study',
              status: 'WITHHELD_INELIGIBLE_MESH_LEVEL',
              force_mesh_sensitivity_status: 'WITHHELD_INELIGIBLE_MESH_LEVEL',
              study_n_list: ['41', true],
              failed_levels: [{ n: 41, reason: 'r < 3h' }],
              rows: [],
              derived_sensitivity: null,
              native_v1_code: 'WITHHELD_INELIGIBLE_MESH_LEVEL',
              value: null
            });

            out.studyBadNListComputed = D.validateConvergenceStudyRecord({
              source_scope: 'convergence_study',
              status: 'STABLE_WITHIN_STUDY_TOLERANCE',
              force_mesh_sensitivity_status: 'STABLE_WITHIN_STUDY_TOLERANCE',
              study_n_list: ['41', true],
              failed_levels: [],
              observed_order_status: 'NOT_COMPUTED_NONUNIFORM_H_RATIO'
            });

            out.studySmallN = D.validateConvergenceStudyRecord({
              source_scope: 'convergence_study',
              status: 'STABLE_WITHIN_STUDY_TOLERANCE',
              force_mesh_sensitivity_status: 'STABLE_WITHIN_STUDY_TOLERANCE',
              study_n_list: [2, 41],
              failed_levels: [],
              observed_order_status: 'NOT_COMPUTED_NONUNIFORM_H_RATIO'
            });

            // 6. ForceLedgerSnapshot crosswalk mismatch, transport_mode, sync_identity, and provenance tampering
            const baseSnap = D.buildForceLedgerSnapshot({
              activeModelMode: 'schematic_3d',
              activeViewContext: '3d_schematic',
              transportMode: 'live',
              transportEpoch: 0,
              solveState: 'idle',
              clientStateGeneration: 1,
              lastRenderedResponse: null,
              lastRenderedOrigin: null,
              lastError: null
            }, 0);

            const badCrosswalk = JSON.parse(JSON.stringify(baseSnap));
            badCrosswalk.rows[0].epistemic_class = 'PUBLISHED_HYPOTHESIS';
            badCrosswalk.rows[0].charter_categories = ['EXPERIMENTAL MEASUREMENT'];
            out.snapBadCrosswalk = D.validateForceLedgerSnapshot(badCrosswalk);

            const badCondCrosswalk = JSON.parse(JSON.stringify(baseSnap));
            badCondCrosswalk.rows[6].epistemic_class = 'CONDITIONAL_CONFOUNDER_MODEL';
            badCondCrosswalk.rows[6].charter_categories = ['ESTABLISHED MODEL'];
            out.snapMissingWhatIfCrosswalk = D.validateForceLedgerSnapshot(badCondCrosswalk);

            const badTransport = JSON.parse(JSON.stringify(baseSnap));
            badTransport.transport_mode = 'cached';
            out.snapBadTransport = D.validateForceLedgerSnapshot(badTransport);

            const bad3DTransport = JSON.parse(JSON.stringify(baseSnap));
            bad3DTransport.transport_mode = 'live';
            out.snap3DLiveTransport = D.validateForceLedgerSnapshot(bad3DTransport);

            const badKernelSha = JSON.parse(JSON.stringify(baseSnap));
            badKernelSha.provenance.kernel_blob_sha1.electrostatics_numerics = 'deadbeef';
            out.snapBadKernelSha = D.validateForceLedgerSnapshot(badKernelSha);

            const badNegEpoch = JSON.parse(JSON.stringify(baseSnap));
            badNegEpoch.sync_identity.transport_epoch = -1;
            out.snapNegEpoch = D.validateForceLedgerSnapshot(badNegEpoch);

            const badOrigin = JSON.parse(JSON.stringify(baseSnap));
            badOrigin.sync_identity.response_origin_transport = 'bogus';
            out.snapBadOrigin = D.validateForceLedgerSnapshot(badOrigin);

            const badRowBoundary = JSON.parse(JSON.stringify(baseSnap));
            badRowBoundary.rows[0].boundary = 'boundary_z_fake';
            out.snapBadBoundary = D.validateForceLedgerSnapshot(badRowBoundary);

            return out;
            """
        )

        # Counterexample 1: BOTH magnitude mismatch and uncertainty unit mismatch must be flagged
        self.assertGreaterEqual(len(res["vecBadMagAndUncUnit"]), 2)
        self.assertTrue(any("magnitude_n_per_m" in e for e in res["vecBadMagAndUncUnit"]))
        self.assertTrue(any("uncertainty.unit" in e for e in res["vecBadMagAndUncUnit"]))
        self.assertEqual(res["vecValid"], [])

        # Counterexample 2: NullableUncertainty checks
        self.assertGreater(len(res["uncNotAssessedZero"]), 0)
        self.assertGreater(len(res["uncUnboundedZero"]), 0)
        self.assertGreater(len(res["uncNegBounded"]), 0)
        self.assertGreater(len(res["uncBadStatus"]), 0)

        # Counterexample 3: COMPUTED_RESIDUAL_2D checks
        self.assertTrue(any("norm_n_per_m" in e for e in res["resBadNorm"]))
        self.assertTrue(any("relative_closure_residual" in e for e in res["resNegRel"]))

        # Counterexample 4: CONDITIONAL_ESTIMATE unit-domain & string[] checks
        self.assertTrue(any("Cross-unit" in e for e in res["condIn2DDomain"]))
        self.assertGreater(len(res["condNonStringWhatIf"]), 0)
        self.assertEqual(res["condValid1D"], [])

        # Counterexample 5: study_n_list element-level integer >= 3 checks
        self.assertGreaterEqual(len(res["studyBadNListWithheld"]), 2)
        self.assertGreaterEqual(len(res["studyBadNListComputed"]), 2)
        self.assertGreater(len(res["studySmallN"]), 0)

        # Counterexample 6: Snapshot crosswalk, transport_mode, sync_identity, provenance, boundary
        self.assertTrue(any("crosswalk" in e for e in res["snapBadCrosswalk"]))
        self.assertTrue(any("crosswalk" in e for e in res["snapMissingWhatIfCrosswalk"]))
        self.assertGreater(len(res["snapBadTransport"]), 0)
        self.assertGreater(len(res["snap3DLiveTransport"]), 0)
        self.assertTrue(any("electrostatics_numerics" in e for e in res["snapBadKernelSha"]))
        self.assertGreater(len(res["snapNegEpoch"]), 0)
        self.assertGreater(len(res["snapBadOrigin"]), 0)
        self.assertGreater(len(res["snapBadBoundary"]), 0)

    def test_native_v1_response_validation_no_masking_and_offline_positive_controls(self):
        """V2-A-R2-M2: Validate native V1 payloads before normalization; never manufacture hashes or mask bad units/studies; verify all offline B2 snapshots pass."""
        req1d = adapter.validate_and_normalize_request(
            "/api/v1/solve",
            {"request_id": 1, "mode": "parallel_plate_1d", "parameters": {"area_m2": 0.01, "gap_m": 0.005, "voltage_v": 1000.0}},
        )
        _, live_1d = adapter.solve_normalized_request(req1d)

        req2d = adapter.validate_and_normalize_request(
            "/api/v1/study",
            {
                "request_id": 2,
                "mode": "grounded_box_2d",
                "parameters": {
                    "n": 101,
                    "box_width_m": 0.160,
                    "left_electrode": {"center_x_m": -0.015, "center_y_m": 0.0, "radius_m": 0.007, "voltage_v": -20000.0},
                    "right_electrode": {"center_x_m": 0.015, "center_y_m": 0.0, "radius_m": 0.007, "voltage_v": 0.0},
                },
                "probe_xy_m": [0.0, 0.0],
                "study_n_list": [41, 81, 101],
            },
        )
        _, live_2d_withheld_study = adapter.solve_normalized_request(req2d)
        trimmed_live_2d = {k: v for k, v in live_2d_withheld_study.items() if k != "solution"}

        res = run_node_v2(
            """
            const snapBundle = require(input.snapshotsPath);
            const h = snapBundle.helpers;
            const out = { offlineCount: 0, offlineErrors: [] };

            // 1. Positive control: EVERY bundled offline B2 snapshot + offline 1D engine must pass native + snapshot validation
            const off1d = h.evaluateParallelPlate1D({ area_m2: 0.01, gap_m: 0.005, voltage_v: 1000.0 }, 1);
            const off1dErrs = D.validateNativeV1Response(off1d, 'parallel_plate_1d');
            if (off1dErrs.length) out.offlineErrors.push({ id: 'eval1d', errs: off1dErrs });

            for (const [fp, _entry] of Object.entries(snapBundle.by_fingerprint)) {
              const s = h.lookupOfflineSnapshotByFingerprint(fp);
              out.offlineCount += 1;
              const nErrs = D.validateNativeV1Response(s, s.model_id);
              if (nErrs.length) out.offlineErrors.push({ fp, model: s.model_id, errs: nErrs });
              const st = {
                activeModelMode: s.model_id,
                activeViewContext: s.model_id === 'parallel_plate_1d' ? 'v1_1d' : 'v1_2d',
                transportMode: 'offline',
                transportEpoch: 1,
                solveState: 'ready',
                clientStateGeneration: 2,
                currentCanonicalFingerprint: s.input_fingerprint,
                latestDispatchedRequestId: s.request_id,
                lastRenderedResponse: s,
                lastRenderedOrigin: { transportMode: 'offline', transportEpoch: 1 },
                lastError: null
              };
              const built = D.buildForceLedgerSnapshot(st, 1);
              const sErrs = D.validateForceLedgerSnapshot(built);
              if (sErrs.length) out.offlineErrors.push({ fp, phase: 'snapshot', errs: sErrs });
              if (built.provenance.provenance_source !== 'native_solver_response') {
                out.offlineErrors.push({ fp, phase: 'prov_source', got: built.provenance.provenance_source });
              }
            }

            // 2. Positive control: Real live 1D and simultaneous computed-primary + withheld-study 2D responses pass
            out.live1DErrs = D.validateNativeV1Response(input.live1d, 'parallel_plate_1d');
            out.live2DWithheldStudyErrs = D.validateNativeV1Response(input.live2d, 'grounded_box_2d');

            // 3. Noncomputed placeholder provenance is distinct and rejected on computed snapshots
            const snap3d = D.buildForceLedgerSnapshot({ activeModelMode: 'schematic_3d', activeViewContext: '3d_schematic' }, 0);
            out.placeholderSource = snap3d.provenance.provenance_source;
            const liveState = {
              activeModelMode: 'grounded_box_2d',
              activeViewContext: 'v1_2d',
              transportMode: 'live',
              transportEpoch: 1,
              solveState: 'ready',
              clientStateGeneration: 3,
              currentCanonicalFingerprint: input.live2d.input_fingerprint,
              latestDispatchedRequestId: input.live2d.request_id,
              lastRenderedResponse: input.live2d,
              lastRenderedOrigin: { transportMode: 'live', transportEpoch: 1 },
              lastError: null
            };
            const validBuilt = D.buildForceLedgerSnapshot(liveState, 2);
            const forgedPlaceholder = JSON.parse(JSON.stringify(validBuilt));
            forgedPlaceholder.provenance.provenance_source = 'noncomputed_client_placeholder';
            out.forgedPlaceholderErrs = D.validateForceLedgerSnapshot(forgedPlaceholder);

            // 4. Adversarial: missing/empty provenance hashes MUST fail BOTH native validator AND snapshot validator (zero manufacturing!)
            const noProv = JSON.parse(JSON.stringify(input.live2d));
            delete noProv.provenance;
            out.missingProvNativeErrs = D.validateNativeV1Response(noProv, 'grounded_box_2d');
            out.missingProvSnapErrs = D.validateForceLedgerSnapshot(
              D.buildForceLedgerSnapshot(Object.assign({}, liveState, { lastRenderedResponse: noProv }), 2)
            );

            const emptyHashes = JSON.parse(JSON.stringify(input.live2d));
            emptyHashes.provenance.kernel_blob_sha1 = { electrostatics_baseline: '', electrostatics_numerics: '' };
            out.emptyHashNativeErrs = D.validateNativeV1Response(emptyHashes, 'grounded_box_2d');
            out.emptyHashSnapErrs = D.validateForceLedgerSnapshot(
              D.buildForceLedgerSnapshot(Object.assign({}, liveState, { lastRenderedResponse: emptyHashes }), 2)
            );

            const emptyObjHashes = JSON.parse(JSON.stringify(input.live1d));
            emptyObjHashes.provenance.kernel_blob_sha1 = {};
            out.emptyObj1DErrs = D.validateNativeV1Response(emptyObjHashes, 'parallel_plate_1d');

            // 5. Adversarial: wrong or missing native force_budget.units MUST fail BOTH native AND snapshot validators
            const wrongUnit = JSON.parse(JSON.stringify(input.live2d));
            wrongUnit.force_budget.units = 'N';
            out.wrongUnitNativeErrs = D.validateNativeV1Response(wrongUnit, 'grounded_box_2d');
            out.wrongUnitSnapErrs = D.validateForceLedgerSnapshot(
              D.buildForceLedgerSnapshot(Object.assign({}, liveState, { lastRenderedResponse: wrongUnit }), 2)
            );

            const missingUnit = JSON.parse(JSON.stringify(input.live2d));
            delete missingUnit.force_budget.units;
            out.missingUnitNativeErrs = D.validateNativeV1Response(missingUnit, 'grounded_box_2d');
            out.missingUnitSnapErrs = D.validateForceLedgerSnapshot(
              D.buildForceLedgerSnapshot(Object.assign({}, liveState, { lastRenderedResponse: missingUnit }), 2)
            );

            // 6. Adversarial: malformed withheld study with fabricated rows OR non-null derived_sensitivity MUST NOT be masked!
            const badWithheldRows = JSON.parse(JSON.stringify(input.live2d));
            badWithheldRows.force_study.rows = [{ n: 41, left_electrode_fx_n_per_m: 0.0 }];
            out.badWithheldRowsNativeErrs = D.validateNativeV1Response(badWithheldRows, 'grounded_box_2d');
            out.badWithheldRowsSnapErrs = D.validateForceLedgerSnapshot(
              D.buildForceLedgerSnapshot(Object.assign({}, liveState, { lastRenderedResponse: badWithheldRows }), 2)
            );

            const badWithheldSens = JSON.parse(JSON.stringify(input.live2d));
            badWithheldSens.force_study.derived_sensitivity = { units: 'N/m', max_component_last_step_diff_n_per_m: 0.0 };
            out.badWithheldSensNativeErrs = D.validateNativeV1Response(badWithheldSens, 'grounded_box_2d');
            out.badWithheldSensSnapErrs = D.validateForceLedgerSnapshot(
              D.buildForceLedgerSnapshot(Object.assign({}, liveState, { lastRenderedResponse: badWithheldSens }), 2)
            );

            const badWithheldNoFailed = JSON.parse(JSON.stringify(input.live2d));
            badWithheldNoFailed.force_study.failed_levels = [];
            out.badWithheldNoFailedErrs = D.validateNativeV1Response(badWithheldNoFailed, 'grounded_box_2d');

            // 7. Adversarial: invalid force_budget_status discriminant & withheld primary carrying non-null budget
            const badDisc = JSON.parse(JSON.stringify(input.live2d));
            badDisc.force_budget_status = 'COMPUTED_FAKE';
            out.badDiscErrs = D.validateNativeV1Response(badDisc, 'grounded_box_2d');

            const withheldWithBudget = JSON.parse(JSON.stringify(input.live2d));
            withheldWithBudget.force_budget_status = 'WITHHELD_INVALID_CONTOUR_TOPOLOGY';
            out.withheldWithBudgetErrs = D.validateNativeV1Response(withheldWithBudget, 'grounded_box_2d');

            return out;
            """,
            {
                "snapshotsPath": str(EXPLORER_DIR / "v1_reference_snapshots.js"),
                "live1d": live_1d,
                "live2d": trimmed_live_2d,
            },
        )

        self.assertGreater(res["offlineCount"], 0)
        self.assertEqual(res["offlineErrors"], [], f"Offline B2 snapshot errors: {res['offlineErrors']}")
        self.assertEqual(res["live1DErrs"], [])
        self.assertEqual(res["live2DWithheldStudyErrs"], [])
        self.assertEqual(res["placeholderSource"], "noncomputed_client_placeholder")
        self.assertGreater(len(res["forgedPlaceholderErrs"]), 0)

        for key in (
            "missingProvNativeErrs",
            "missingProvSnapErrs",
            "emptyHashNativeErrs",
            "emptyHashSnapErrs",
            "emptyObj1DErrs",
            "wrongUnitNativeErrs",
            "wrongUnitSnapErrs",
            "missingUnitNativeErrs",
            "missingUnitSnapErrs",
            "badWithheldRowsNativeErrs",
            "badWithheldRowsSnapErrs",
            "badWithheldSensNativeErrs",
            "badWithheldSensSnapErrs",
            "badWithheldNoFailedErrs",
            "badDiscErrs",
            "withheldWithBudgetErrs",
        ):
            self.assertGreater(len(res[key]), 0, f"Expected non-empty rejection errors for {key}")

    def test_computed_convergence_study_native_validation_adversarial_matrix(self):
        """V2-A-R3-M1: Real adapter-generated computed studies pass; malformed study rows, units, sensitivity metrics, and status contradictions fail closed before projection."""
        # Positive fixture 1: Canonical 40 mm preset -> STABLE_WITHIN_STUDY_TOLERANCE
        stable_norm = adapter.validate_and_normalize_request(
            "/api/v1/study",
            {
                "request_id": 31,
                "mode": "grounded_box_2d",
                "parameters": {
                    "n": 101,
                    "box_width_m": 0.040,
                    "left_electrode": {"center_x_m": -0.008, "center_y_m": 0.0, "radius_m": 0.003, "voltage_v": 500.0},
                    "right_electrode": {"center_x_m": 0.008, "center_y_m": 0.0, "radius_m": 0.003, "voltage_v": -500.0},
                },
                "probe_xy_m": [0.0, 0.0],
                "study_n_list": [41, 81, 101],
            },
        )
        http_s, stable_resp = adapter.solve_normalized_request(stable_norm)
        self.assertEqual(http_s, 200)
        self.assertEqual(stable_resp["force_study"]["status"], "STABLE_WITHIN_STUDY_TOLERANCE")
        self.assertTrue(stable_resp["force_study"]["derived_sensitivity"]["is_converged_to_tolerance"])

        # Positive fixture 2: Asymmetric HV 80 mm bench -> SENSITIVE_OR_UNBALANCED
        sens_norm = adapter.validate_and_normalize_request(
            "/api/v1/study",
            {
                "request_id": 32,
                "mode": "grounded_box_2d",
                "parameters": {
                    "n": 101,
                    "box_width_m": 0.080,
                    "left_electrode": {"center_x_m": -0.015, "center_y_m": 0.0, "radius_m": 0.007, "voltage_v": -20000.0},
                    "right_electrode": {"center_x_m": 0.015, "center_y_m": 0.0, "radius_m": 0.007, "voltage_v": 0.0},
                },
                "probe_xy_m": [0.0, 0.0],
                "study_n_list": [41, 81, 101],
            },
        )
        http_u, sens_resp = adapter.solve_normalized_request(sens_norm)
        self.assertEqual(http_u, 200)
        self.assertEqual(sens_resp["force_study"]["status"], "SENSITIVE_OR_UNBALANCED")
        self.assertFalse(sens_resp["force_study"]["derived_sensitivity"]["is_converged_to_tolerance"])

        trimmed_stable = {k: v for k, v in stable_resp.items() if k != "solution"}
        trimmed_sens = {k: v for k, v in sens_resp.items() if k != "solution"}

        res = run_node_v2(
            """
            function clone(obj) { return JSON.parse(JSON.stringify(obj)); }
            function testCase(baseResp, mutateFn) {
              const bad = clone(baseResp);
              mutateFn(bad);
              const nativeErrs = D.validateNativeV1Response(bad, 'grounded_box_2d');
              let buildThrew = false;
              try {
                D.buildConvergenceStudyProvenance(bad);
              } catch (_e) {
                buildThrew = true;
              }
              return { nativeErrs, buildThrew };
            }

            const out = {};
            // Positive controls
            out.stableNativeErrs = D.validateNativeV1Response(input.stable, 'grounded_box_2d');
            out.stableProj = D.buildConvergenceStudyProvenance(input.stable);
            out.stableRecErrs = D.validateConvergenceStudyRecord(out.stableProj);

            out.sensNativeErrs = D.validateNativeV1Response(input.sens, 'grounded_box_2d');
            out.sensProj = D.buildConvergenceStudyProvenance(input.sens);
            out.sensRecErrs = D.validateConvergenceStudyRecord(out.sensProj);

            // 1. String-valued mesh level in row (+ Review #6083919717 concrete counterexample)
            out.stringMeshLevel = testCase(input.stable, (r) => { r.force_study.rows[0].n = '41'; });
            out.reviewCounterexample = testCase(input.stable, (r) => {
              r.force_study.rows = [{ n: '41' }];
              r.force_study.derived_sensitivity = {};
            });

            // 2. Missing study-row force components
            out.missingForceComp = testCase(input.stable, (r) => { delete r.force_study.rows[1].left_electrode_fx_n_per_m; });

            // 3. Non-finite / invalid numeric study values (null / string / negative norm / inconsistent residual)
            out.invalidNumericNull = testCase(input.stable, (r) => { r.force_study.rows[2].right_electrode_fy_n_per_m = null; });
            out.negativeResidualNorm = testCase(input.stable, (r) => { r.force_study.rows[2].net_residual_magnitude_n_per_m = -1e-6; });
            out.inconsistentResidualSum = testCase(input.stable, (r) => { r.force_study.rows[1].net_residual_fx_n_per_m = 5.0; });
            out.nonFiniteValue = testCase(input.stable, (r) => { r.force_study.rows[0].grid_spacing_m = Number.NaN; });

            // 4. Missing derived_sensitivity.units
            out.missingSensUnits = testCase(input.stable, (r) => { delete r.force_study.derived_sensitivity.units; });

            // 5. Wrong derived_sensitivity.units
            out.wrongSensUnits = testCase(input.stable, (r) => { r.force_study.derived_sensitivity.units = 'N'; });

            // 6. Missing or incorrectly typed sensitivity metrics
            out.missingSensMetric = testCase(input.stable, (r) => { delete r.force_study.derived_sensitivity.max_component_last_step_diff_n_per_m; });
            out.badTypedSensMetric = testCase(input.stable, (r) => { r.force_study.derived_sensitivity.max_vector_last_step_diff_n_per_m = '1e-6'; });
            out.missingPerCompKey = testCase(input.stable, (r) => { delete r.force_study.derived_sensitivity.per_component_last_step_diff_n_per_m.box_fy; });
            out.badBoolFlag = testCase(input.stable, (r) => { r.force_study.derived_sensitivity.is_converged_to_tolerance = 'true'; });

            // 7. Contradiction between computed status and native is_converged_to_tolerance (both directions)
            out.contradictStableFalse = testCase(input.stable, (r) => { r.force_study.derived_sensitivity.is_converged_to_tolerance = false; });
            out.contradictSensTrue = testCase(input.sens, (r) => { r.force_study.derived_sensitivity.is_converged_to_tolerance = true; });

            return out;
            """,
            {"stable": trimmed_stable, "sens": trimmed_sens},
        )

        # Positive controls must pass cleanly
        self.assertEqual(res["stableNativeErrs"], [])
        self.assertEqual(res["stableRecErrs"], [])
        self.assertEqual(res["stableProj"]["status"], "STABLE_WITHIN_STUDY_TOLERANCE")
        self.assertEqual(res["sensNativeErrs"], [])
        self.assertEqual(res["sensRecErrs"], [])
        self.assertEqual(res["sensProj"]["status"], "SENSITIVE_OR_UNBALANCED")

        # Every adversarial case MUST fail BOTH validateNativeV1Response AND throw in buildConvergenceStudyProvenance
        for key in (
            "stringMeshLevel",
            "reviewCounterexample",
            "missingForceComp",
            "invalidNumericNull",
            "negativeResidualNorm",
            "inconsistentResidualSum",
            "nonFiniteValue",
            "missingSensUnits",
            "wrongSensUnits",
            "missingSensMetric",
            "badTypedSensMetric",
            "missingPerCompKey",
            "badBoolFlag",
            "contradictStableFalse",
            "contradictSensTrue",
        ):
            self.assertGreater(len(res[key]["nativeErrs"]), 0, f"Expected native validation error for {key}")
            self.assertTrue(res[key]["buildThrew"], f"Expected buildConvergenceStudyProvenance to fail closed for {key}")

    def test_v2b_comparator_python_js_numeric_parity_and_boundaries(self):
        """V2-B §7.2.2: Exact Python (v2_comparators.py) vs JS numeric parity across interior, boundary, and 0.0 inputs."""
        cases = {
            "h2_ion": [
                (0.0, 5.0e-3, 1.2e-4, "atmospheric_1atm_collisional"),
                (5.0e-5, 2.0e-2, 2.0e-4, "atmospheric_1atm_collisional"),
                (5.0e-4, 1.0e-1, 2.5e-4, "atmospheric_1atm_collisional"),
                (1.23e-4, 3.7e-2, 1.85e-4, "atmospheric_1atm_collisional"),
            ],
            "h2_wire": [
                (0.0, 5.0e-2, 2.5e-5),
                (1.0e-2, 0.3, 5.0e-5),
                (1.0e-1, 1.0, 6.5e-5),
                (3.7e-2, 0.42, 4.8e-5),
            ],
            "ref_photon": [
                (0.0,),
                (1.0,),
                (100.0,),
                (1000.0,),
            ],
            "ref_ion_exhaust": [
                (0.0, 100.0, 1.67e-27),
                (1.0e-2, 1000.0, comp.XENON_ION_MASS_KG),
                (1.0e-1, 5000.0, 4.0e-25),
                (2.5e-2, 1500.0, 6.6335e-26),
            ],
        }

        py_results = {
            "h2_ion": [comp.evaluate_h2_ion_wind_atmospheric(*args) for args in cases["h2_ion"]],
            "h2_wire": [comp.evaluate_h2_lorentz_lead_bound(*args) for args in cases["h2_wire"]],
            "ref_photon": [comp.evaluate_ref_photon_recoil(*args) for args in cases["ref_photon"]],
            "ref_ion_exhaust": [comp.evaluate_ref_ion_exhaust(*args) for args in cases["ref_ion_exhaust"]],
        }

        js_res = run_node_v2(
            """
            const out = { h2_ion: [], h2_wire: [], ref_photon: [], ref_ion_exhaust: [], schemaErrs: [] };
            for (const a of input.h2_ion) {
              const r = D.evaluateH2IonWindAtmospheric(a[0], a[1], a[2], a[3]);
              out.h2_ion.push(r);
              out.schemaErrs.push(...D.validateLedgerRowValue(r, 'N', 'comparator_estimate'));
            }
            for (const a of input.h2_wire) {
              const r = D.evaluateH2LorentzLeadBound(a[0], a[1], a[2]);
              out.h2_wire.push(r);
              out.schemaErrs.push(...D.validateLedgerRowValue(r, 'N', 'comparator_estimate'));
            }
            for (const a of input.ref_photon) {
              const r = D.evaluateRefPhotonRecoil(a[0]);
              out.ref_photon.push(r);
              out.schemaErrs.push(...D.validateLedgerRowValue(r, 'N', 'comparator_estimate'));
            }
            for (const a of input.ref_ion_exhaust) {
              const r = D.evaluateRefIonExhaust(a[0], a[1], a[2]);
              out.ref_ion_exhaust.push(r);
              out.schemaErrs.push(...D.validateLedgerRowValue(r, 'N', 'comparator_estimate'));
            }
            // Verify ESTABLISHED_MODEL + CONDITIONAL_ESTIMATE passes Charter crosswalk inside a ForceLedgerSnapshot
            const refRowSnap = {
              schema_version: 'v2.0',
              comparison_surface: 'quantitative_p0_p1_analogues',
              context_id: 'parallel_plate_1d',
              unit_domain: 'N',
              transport_mode: 'offline',
              sync_identity: { client_state_generation: 1, transport_epoch: 0, response_origin_transport: 'offline', input_fingerprint: null, request_id: null },
              convergence_study_provenance: null,
              whole_body_thrust_status: 'NOT MEASURED / NOT ESTABLISHED',
              p2_scientific_status: 'PENDING_SCIENTIFIC_ACCEPTANCE',
              provenance: {
                provenance_source: 'noncomputed_client_placeholder',
                source_head_sha: null,
                kernel_blob_sha1: {
                  electrostatics_baseline: D.FROZEN_KERNEL_BLOB_SHA1.electrostatics_baseline,
                  electrostatics_numerics: D.FROZEN_KERNEL_BLOB_SHA1.electrostatics_numerics
                }
              },
              rows: [{
                row_id: 'ref_photon',
                source_scope: 'comparator_estimate',
                boundary: 'boundary_b_environment',
                component_label: 'REF-PHOTON',
                epistemic_class: 'ESTABLISHED_MODEL',
                charter_categories: ['ESTABLISHED MODEL', 'WHAT-IF PARAMETER'],
                quantity: out.ref_photon[1],
                qualitative_direction: 'Opposite emitted EM beam',
                source_citation: 'Maxwell EM momentum flux'
              }]
            };
            out.refSnapErrs = D.validateForceLedgerSnapshot(refRowSnap);
            return out;
            """,
            cases,
        )

        self.assertEqual(js_res["schemaErrs"], [])
        self.assertEqual(js_res["refSnapErrs"], [])

        for key in ("h2_ion", "h2_wire", "ref_photon", "ref_ion_exhaust"):
            for idx, (py_r, js_r) in enumerate(zip(py_results[key], js_res[key])):
                self.assertEqual(py_r["status"], "CONDITIONAL_ESTIMATE", f"{key}[{idx}]")
                self.assertEqual(js_r["status"], "CONDITIONAL_ESTIMATE", f"{key}[{idx}]")
                self.assertEqual(py_r["unit"], "N")
                self.assertEqual(js_r["unit"], "N")
                self.assertEqual(py_r["charter_categories"], ["ESTABLISHED MODEL", "WHAT-IF PARAMETER"])
                self.assertEqual(js_r["charter_categories"], ["ESTABLISHED MODEL", "WHAT-IF PARAMETER"])
                self.assertTrue(len(py_r["what_if_parameters"]) > 0)
                self.assertEqual(py_r["what_if_parameters"], js_r["what_if_parameters"])
                py_v = py_r["value_n"]
                js_v = js_r["value_n"]
                tol = max(1e-15, 1e-12 * max(abs(js_v), abs(py_v)))
                self.assertLessEqual(abs(js_v - py_v), tol, f"Parity mismatch for {key}[{idx}]: py={py_v}, js={js_v}")
            # First case in every comparator has zero current/power -> exact 0.0 N
            self.assertEqual(py_results[key][0]["value_n"], 0.0)
            self.assertEqual(js_res[key][0]["value_n"], 0.0)

    def test_v2b_comparator_fail_closed_negative_matrix_python_and_js(self):
        """V2-B §7.2.2: Exhaustive fail-closed negative matrix (vacuum regime, priority rule, NaN/Inf/type/range) in Python & JS."""
        # 1. Valid numerics under rarefied_or_high_vacuum -> OUT_OF_MODEL_VALIDITY_REGIME (value: None)
        py_vac = comp.evaluate_h2_ion_wind_atmospheric(5.0e-5, 2.0e-2, 2.0e-4, "rarefied_or_high_vacuum")
        self.assertEqual(py_vac["status"], "OUT_OF_MODEL_VALIDITY_REGIME")
        self.assertIsNone(py_vac["value"])
        self.assertEqual(py_vac["reason_code"], "COLLISIONAL_DRIFT_INVALID_IN_VACUUM")

        # 2. Priority rule: invalid numeric inputs under rarefied_or_high_vacuum -> INVALID_COMPARATOR_INPUT FIRST
        priority_bad_cases = [
            (-1e-6, 2e-2, 2e-4, "rarefied_or_high_vacuum", "OUT_OF_RANGE"),
            (float("nan"), 2e-2, 2e-4, "rarefied_or_high_vacuum", "NON_FINITE_OR_TYPE_ERROR"),
            (float("inf"), 2e-2, 2e-4, "rarefied_or_high_vacuum", "NON_FINITE_OR_TYPE_ERROR"),
            (5e-5, 2e-2, 0.0, "rarefied_or_high_vacuum", "OUT_OF_RANGE"),
            (True, 2e-2, 2e-4, "rarefied_or_high_vacuum", "NON_FINITE_OR_TYPE_ERROR"),
            ("10", 2e-2, 2e-4, "rarefied_or_high_vacuum", "NON_FINITE_OR_TYPE_ERROR"),
            (None, 2e-2, 2e-4, "rarefied_or_high_vacuum", "NON_FINITE_OR_TYPE_ERROR"),
        ]
        for cur, gap, mob, reg, exp_reason in priority_bad_cases:
            r = comp.evaluate_h2_ion_wind_atmospheric(cur, gap, mob, reg)
            self.assertEqual(r["status"], "INVALID_COMPARATOR_INPUT", f"Priority rule violated for {(cur, gap, mob, reg)}")
            self.assertIsNone(r["value"])
            self.assertEqual(r["reason_code"], exp_reason)

        # 3. Unsupported pressure_regime whitelist rejections
        for bad_reg in ("", "low_vacuum", "760", 760, None, True, False):
            r = comp.evaluate_h2_ion_wind_atmospheric(5e-5, 2e-2, 2e-4, bad_reg)
            self.assertEqual(r["status"], "INVALID_COMPARATOR_INPUT")
            self.assertIsNone(r["value"])
            self.assertEqual(r["reason_code"], "UNSUPPORTED_PRESSURE_REGIME")

        # 4. Non-finite / type / range rejections across all 4 Python comparators
        for bad_type in (True, False, None, "10", "0", float("nan"), float("inf"), float("-inf")):
            self.assertEqual(comp.evaluate_h2_ion_wind_atmospheric(bad_type, 2e-2, 2e-4, "atmospheric_1atm_collisional")["status"], "INVALID_COMPARATOR_INPUT")
            self.assertEqual(comp.evaluate_h2_lorentz_lead_bound(bad_type, 0.3, 5e-5)["status"], "INVALID_COMPARATOR_INPUT")
            self.assertEqual(comp.evaluate_ref_photon_recoil(bad_type)["status"], "INVALID_COMPARATOR_INPUT")
            self.assertEqual(comp.evaluate_ref_ion_exhaust(bad_type, 1000.0, comp.XENON_ION_MASS_KG)["status"], "INVALID_COMPARATOR_INPUT")

        for out_of_range_call in (
            comp.evaluate_h2_ion_wind_atmospheric(-1e-9, 2e-2, 2e-4, "atmospheric_1atm_collisional"),
            comp.evaluate_h2_ion_wind_atmospheric(6e-4, 2e-2, 2e-4, "atmospheric_1atm_collisional"),
            comp.evaluate_h2_ion_wind_atmospheric(5e-5, 1e-3, 2e-4, "atmospheric_1atm_collisional"),
            comp.evaluate_h2_ion_wind_atmospheric(5e-5, 2e-1, 2e-4, "atmospheric_1atm_collisional"),
            comp.evaluate_h2_ion_wind_atmospheric(5e-5, 2e-2, 0.0, "atmospheric_1atm_collisional"),
            comp.evaluate_h2_ion_wind_atmospheric(5e-5, 2e-2, 3e-4, "atmospheric_1atm_collisional"),
            comp.evaluate_h2_lorentz_lead_bound(-1e-3, 0.3, 5e-5),
            comp.evaluate_h2_lorentz_lead_bound(0.2, 0.3, 5e-5),
            comp.evaluate_h2_lorentz_lead_bound(1e-2, 0.01, 5e-5),
            comp.evaluate_h2_lorentz_lead_bound(1e-2, 1.5, 5e-5),
            comp.evaluate_h2_lorentz_lead_bound(1e-2, 0.3, 1e-5),
            comp.evaluate_h2_lorentz_lead_bound(1e-2, 0.3, 1e-4),
            comp.evaluate_ref_photon_recoil(-1.0),
            comp.evaluate_ref_photon_recoil(1000.1),
            comp.evaluate_ref_ion_exhaust(-1e-4, 1000.0, comp.XENON_ION_MASS_KG),
            comp.evaluate_ref_ion_exhaust(0.2, 1000.0, comp.XENON_ION_MASS_KG),
            comp.evaluate_ref_ion_exhaust(1e-2, 0.0, comp.XENON_ION_MASS_KG),
            comp.evaluate_ref_ion_exhaust(1e-2, 6000.0, comp.XENON_ION_MASS_KG),
            comp.evaluate_ref_ion_exhaust(1e-2, 1000.0, 0.0),
            comp.evaluate_ref_ion_exhaust(1e-2, 1000.0, 5e-25),
        ):
            self.assertEqual(out_of_range_call["status"], "INVALID_COMPARATOR_INPUT")
            self.assertIsNone(out_of_range_call["value"])
            self.assertEqual(out_of_range_call["reason_code"], "OUT_OF_RANGE")

        # 5. Identical fail-closed negative matrix in Node/JS mirror
        js_neg = run_node_v2(
            """
            const out = {};
            out.vacValid = D.evaluateH2IonWindAtmospheric(5e-5, 2e-2, 2e-4, 'rarefied_or_high_vacuum');
            out.vacValidSchema = D.validateLedgerRowValue(out.vacValid, 'N', 'comparator_estimate');
            out.priorityNeg = D.evaluateH2IonWindAtmospheric(-1e-6, 2e-2, 2e-4, 'rarefied_or_high_vacuum');
            out.priorityNaN = D.evaluateH2IonWindAtmospheric(Number.NaN, 2e-2, 2e-4, 'rarefied_or_high_vacuum');
            out.priorityInf = D.evaluateH2IonWindAtmospheric(Number.POSITIVE_INFINITY, 2e-2, 2e-4, 'rarefied_or_high_vacuum');
            out.priorityZeroMob = D.evaluateH2IonWindAtmospheric(5e-5, 2e-2, 0.0, 'rarefied_or_high_vacuum');
            out.priorityBool = D.evaluateH2IonWindAtmospheric(true, 2e-2, 2e-4, 'rarefied_or_high_vacuum');
            out.priorityStr = D.evaluateH2IonWindAtmospheric('10', 2e-2, 2e-4, 'rarefied_or_high_vacuum');
            out.priorityNull = D.evaluateH2IonWindAtmospheric(null, 2e-2, 2e-4, 'rarefied_or_high_vacuum');
            out.badRegimes = ['', 'low_vacuum', '760', 760, null, true, false].map((r) =>
              D.evaluateH2IonWindAtmospheric(5e-5, 2e-2, 2e-4, r)
            );
            const badTypes = [true, false, null, undefined, '10', '0', Number.NaN, Number.POSITIVE_INFINITY, Number.NEGATIVE_INFINITY];
            out.badTypesIon = badTypes.map((v) => D.evaluateH2IonWindAtmospheric(v, 2e-2, 2e-4, 'atmospheric_1atm_collisional'));
            out.badTypesWire = badTypes.map((v) => D.evaluateH2LorentzLeadBound(v, 0.3, 5e-5));
            out.badTypesPhoton = badTypes.map((v) => D.evaluateRefPhotonRecoil(v));
            out.badTypesExhaust = badTypes.map((v) => D.evaluateRefIonExhaust(v, 1000, D.XENON_ION_MASS_KG));
            out.outOfRange = [
              D.evaluateH2IonWindAtmospheric(-1e-9, 2e-2, 2e-4, 'atmospheric_1atm_collisional'),
              D.evaluateH2IonWindAtmospheric(6e-4, 2e-2, 2e-4, 'atmospheric_1atm_collisional'),
              D.evaluateH2IonWindAtmospheric(5e-5, 2e-2, 0.0, 'atmospheric_1atm_collisional'),
              D.evaluateH2LorentzLeadBound(-1e-3, 0.3, 5e-5),
              D.evaluateH2LorentzLeadBound(0.2, 0.3, 5e-5),
              D.evaluateRefPhotonRecoil(-1),
              D.evaluateRefPhotonRecoil(1001),
              D.evaluateRefIonExhaust(1e-2, 0, D.XENON_ION_MASS_KG),
              D.evaluateRefIonExhaust(1e-2, 1000, 0),
              D.evaluateRefIonExhaust(1e-2, 1000, 5e-25)
            ];
            out.invalidSchema = D.validateLedgerRowValue(out.priorityNeg, 'N', 'comparator_estimate');
            return out;
            """
        )

        self.assertEqual(js_neg["vacValid"]["status"], "OUT_OF_MODEL_VALIDITY_REGIME")
        self.assertIsNone(js_neg["vacValid"]["value"])
        self.assertEqual(js_neg["vacValid"]["reason_code"], "COLLISIONAL_DRIFT_INVALID_IN_VACUUM")
        self.assertEqual(js_neg["vacValidSchema"], [])
        self.assertEqual(js_neg["invalidSchema"], [])

        for k in ("priorityNeg", "priorityNaN", "priorityInf", "priorityZeroMob", "priorityBool", "priorityStr", "priorityNull"):
            self.assertEqual(js_neg[k]["status"], "INVALID_COMPARATOR_INPUT", k)
            self.assertIsNone(js_neg[k]["value"], k)
        for item in js_neg["badRegimes"]:
            self.assertEqual(item["status"], "INVALID_COMPARATOR_INPUT")
            self.assertIsNone(item["value"])
            self.assertEqual(item["reason_code"], "UNSUPPORTED_PRESSURE_REGIME")
        for group_key in ("badTypesIon", "badTypesWire", "badTypesPhoton", "badTypesExhaust"):
            for item in js_neg[group_key]:
                self.assertEqual(item["status"], "INVALID_COMPARATOR_INPUT", group_key)
                self.assertIsNone(item["value"], group_key)
                self.assertEqual(item["reason_code"], "NON_FINITE_OR_TYPE_ERROR", group_key)
        for item in js_neg["outOfRange"]:
            self.assertEqual(item["status"], "INVALID_COMPARATOR_INPUT")
            self.assertIsNone(item["value"])
            self.assertEqual(item["reason_code"], "OUT_OF_RANGE")

    def test_v2b_null_control_matrix_sweep_payloads_and_real_adapter_3point_verification(self):
        """V2-B §5 & §7.2.1: 6-control matrix, NC-WALL non-conflation, zero P2 leakage in v2_comparators.py, and real 3-point P1 sweep."""
        comp_txt = (REPO_ROOT / "v2_comparators.py").read_text(encoding="utf-8")
        for tok in ("exodus_hypothesis_evaluator", "exodus_patent_geometry", "p2_exodus", "p2_geometry", "p2_solver"):
            self.assertNotIn(tok, comp_txt)

        info = run_node_v2(
            """
            const cfg = D.CLEARANCE_SWEEP_CONFIG;
            const payloads = cfg.box_widths_m.map((w, idx) => D.buildClearanceSweepStepPayload(w, idx + 10));
            return {
              cfg,
              payloads,
              controls: D.NULL_CONTROL_MATRIX
            };
            """
        )

        self.assertEqual(info["cfg"]["n"], 101)
        self.assertEqual(info["cfg"]["box_widths_m"], [0.08, 0.12, 0.16])
        self.assertEqual(info["cfg"]["max_retries_per_step"], 3)
        self.assertEqual(info["cfg"]["backoff_delays_ms"], [250, 500, 1000])
        self.assertEqual(info["cfg"]["step_deadline_ms"], 2000)

        ids = [c["id"] for c in info["controls"]]
        self.assertEqual(ids, ["NC-VAC", "NC-POL", "NC-FLIP", "NC-WALL", "NC-DUMMY", "NC-ISO"])
        nc_wall = next(c for c in info["controls"] if c["id"] == "NC-WALL")
        self.assertIn("NOT a universal monotonicity theorem", nc_wall["interactive_hook"])
        self.assertIn("NEVER equated to 3D uN", nc_wall["interactive_hook"])
        self.assertIn("consistent with, not uniquely diagnostic of", nc_wall["expected_h2"])
        self.assertIn("consistent with, not uniquely diagnostic of", nc_wall["qualified_interpretation"])
        self.assertIn("NC-DUMMY", nc_wall["assumptions_and_limitations"])
        self.assertIn("NC-ISO", nc_wall["assumptions_and_limitations"])
        self.assertIn("Never equate 2D N/m", nc_wall["assumptions_and_limitations"])

        # V2B-R1-F1: Enforce full frozen V2 Spec §5 schema & qualified scientific language across all 6 controls
        overclaim_pat = re.compile(r"\b(?:proves?|proved|proving|confirms?|confirmed|confirming)\b", re.IGNORECASE)
        required_nc_fields = (
            "manipulation",
            "observable_and_units",
            "targeted_confounders",
            "expected_h0",
            "expected_h1",
            "expected_h2",
            "assumptions_and_limitations",
            "qualified_interpretation",
            "interactive_hook",
        )
        for ctrl in info["controls"]:
            cid = ctrl["id"]
            self.assertNotIn("expected_h0_h2", ctrl, f"{cid} must separate H0 and H2 predictions per §5")
            for fld in required_nc_fields:
                self.assertIn(fld, ctrl, f"{cid} missing required §5 field {fld}")
                self.assertIsInstance(ctrl[fld], str, f"{cid}.{fld} must be a string")
                self.assertGreater(len(ctrl[fld].strip()), 10, f"{cid}.{fld} must be substantive")
                self.assertIsNone(
                    overclaim_pat.search(ctrl[fld]),
                    f"{cid}.{fld} contains unsupported proof/confirmation wording: {ctrl[fld]!r}",
                )
            self.assertIn("uN", ctrl["observable_and_units"], f"{cid} observable must specify SI force unit uN")
            self.assertIn("sigma_F", ctrl["observable_and_units"], f"{cid} observable must include measurement uncertainty +/- sigma_F")

        # Execute all 3 sweep payloads through the REAL accepted v1_solver_adapter
        enc_mags = []
        for payload in info["payloads"]:
            norm = adapter.validate_and_normalize_request("/api/v1/solve", payload)
            status_code, resp = adapter.solve_normalized_request(norm)
            self.assertEqual(status_code, 200)
            self.assertEqual(resp["force_budget_status"], "COMPUTED")
            fb = resp["force_budget"]
            self.assertEqual(fb["force_closure_status"], "BALANCED_WITHIN_TOLERANCE")
            self.assertLess(fb["net_electrostatic_force_norm_n_per_m"], 1e-4)
            enc_mags.append(abs(fb["enclosure_reaction_fx_n_per_m"]))

            # Validate native response through JS validateNativeV1Response
            trimmed = dict(resp)
            trimmed["solution"] = None
            val_res = run_node_v2(
                "return D.validateNativeV1Response(input.resp, 'grounded_box_2d');",
                {"resp": trimmed},
            )
            self.assertEqual(val_res, [])

        # Empirically verified case-specific 2D decay: ~8.38e-2 -> 1.96e-2 -> 8.43e-3 N/m
        self.assertGreater(enc_mags[0], enc_mags[1])
        self.assertGreater(enc_mags[1], enc_mags[2])
        self.assertAlmostEqual(enc_mags[0], 8.38e-2, delta=5e-3)
        self.assertAlmostEqual(enc_mags[1], 1.96e-2, delta=2e-3)
        self.assertAlmostEqual(enc_mags[2], 8.43e-3, delta=1e-3)

    def test_v2b_r1_f4_oversized_python_int_overflow_fail_closed(self):
        """V2B-R1-F4: Oversized Python integers (10**1000, -10**1000) fail closed with INVALID_COMPARATOR_INPUT across all 4 comparators & vacuum priority."""
        for huge in (10**1000, -(10**1000)):
            calls = [
                ("ion_atm_cur", comp.evaluate_h2_ion_wind_atmospheric(huge, 2e-2, 2e-4, "atmospheric_1atm_collisional")),
                ("ion_atm_gap", comp.evaluate_h2_ion_wind_atmospheric(5e-5, huge, 2e-4, "atmospheric_1atm_collisional")),
                ("ion_atm_mob", comp.evaluate_h2_ion_wind_atmospheric(5e-5, 2e-2, huge, "atmospheric_1atm_collisional")),
                ("ion_vac_priority_cur", comp.evaluate_h2_ion_wind_atmospheric(huge, 2e-2, 2e-4, "rarefied_or_high_vacuum")),
                ("ion_vac_priority_gap", comp.evaluate_h2_ion_wind_atmospheric(5e-5, huge, 2e-4, "rarefied_or_high_vacuum")),
                ("ion_vac_priority_mob", comp.evaluate_h2_ion_wind_atmospheric(5e-5, 2e-2, huge, "rarefied_or_high_vacuum")),
                ("wire_cur", comp.evaluate_h2_lorentz_lead_bound(huge, 0.3, 5e-5)),
                ("wire_len", comp.evaluate_h2_lorentz_lead_bound(1e-2, huge, 5e-5)),
                ("wire_b", comp.evaluate_h2_lorentz_lead_bound(1e-2, 0.3, huge)),
                ("photon_pow", comp.evaluate_ref_photon_recoil(huge)),
                ("exhaust_cur", comp.evaluate_ref_ion_exhaust(huge, 1000.0, comp.XENON_ION_MASS_KG)),
                ("exhaust_volt", comp.evaluate_ref_ion_exhaust(1e-2, huge, comp.XENON_ION_MASS_KG)),
                ("exhaust_mass", comp.evaluate_ref_ion_exhaust(1e-2, 1000.0, huge)),
            ]
            for label, res in calls:
                self.assertEqual(res["status"], "INVALID_COMPARATOR_INPUT", f"{label} ({huge > 0})")
                self.assertIsNone(res["value"], f"{label} value must be None")
                self.assertEqual(res["reason_code"], "NON_FINITE_OR_TYPE_ERROR", f"{label} reason_code")


if __name__ == "__main__":
    unittest.main()
