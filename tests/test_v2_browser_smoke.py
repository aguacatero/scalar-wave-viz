"""Playwright end-to-end browser tests for Slice V2-A (Whole-Device Force Story).

Verifies frozen V2 Design Specification R4 §7.1, §7.3, §7.4:
1. Segregated Surface A (qualitative 3D Exodus DUT H0/H1/H2, zero 1D/2D numbers) vs Surface B (separate P0/P1 analogues),
   keyboard tablist navigation, non-conflating 3D Boundary A/B shells & 2D P1 contour overlay, zero raw LaTeX delimiters.
2. Synchronized Boundary A/B/C ledgers for 1D (N) and 2D signed (Fx, Fy) (N/m), pre-debounce synchronous clearing,
   coarse n=41 UNBALANCED_EXCEEDS_TOLERANCE warning, lossless 400 INVALID_FORCE_DOMAIN & 200 WITHHELD_INVALID_CONTOUR_TOPOLOGY.
3. Simultaneous HTTP-200 COMPUTED primary + WITHHELD_INELIGIBLE_MESH_LEVEL study provenance preserving signed primary N/m
   vectors while rendering native verbatim { n, reason } study diagnostics independently (V2-SPEC-R2-L1, R3-M1).
4. Bidirectional direct transport-switch adversarial tests in ready state: live -> offline and offline -> live with zero
   request dispatch (V2-SPEC-R2-M1).
5. Pending-request transport-transition settlement adversarial tests: live -> offline and offline -> live during pending
   work with delayed HTTP 200 and delayed HTTP 500/network error, verifying synchronous cancellation/idle settlement,
   zero stale values, zero obsolete error banners, and zero permanently pending state (V2-SPEC-R3-M2).
6. Chapter 5 mathematical scalar-wave isolation (> 240 ms zero solve/study traffic) & responsive desktop 1280x860 /
   mobile 375x812 & 390x844 layouts (scrollWidth - innerWidth <= 1 px) with zero page errors.
"""

from __future__ import annotations

import http.server
import json
import os
import re
import sys
import threading
import time
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import electrostatics_baseline as eb  # noqa: E402
import electrostatics_numerics as en  # noqa: E402
import v1_solver_adapter as adapter  # noqa: E402
from test_v0_browser_smoke import QuietHandler, find_browser_executable, is_playwright_available  # noqa: E402


@unittest.skipUnless(is_playwright_available(), "Playwright is not installed")
class V2ForceStoryBrowserTests(unittest.TestCase):
    """End-to-end Playwright regressions for Slice V2-A."""

    live_server = None
    live_thread = None
    live_port = None
    static_server = None
    static_thread = None
    static_port = None
    browser = None
    playwright_context = None

    @classmethod
    def setUpClass(cls):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise unittest.SkipTest("Playwright not installed")

        cls.live_server, cls.live_port = adapter.create_solver_server("127.0.0.1", 0)
        cls.live_thread = threading.Thread(target=cls.live_server.serve_forever, daemon=True)
        cls.live_thread.start()

        cls.static_server = http.server.HTTPServer(("127.0.0.1", 0), QuietHandler)
        cls.static_port = cls.static_server.server_address[1]
        cls.static_thread = threading.Thread(target=cls.static_server.serve_forever, daemon=True)
        cls.static_thread.start()

        cls.playwright_context = sync_playwright()
        cls.pw = cls.playwright_context.__enter__()

        browser_exe = find_browser_executable()
        args = [
            "--no-sandbox",
            "--disable-setuid-sandbox",
            "--disable-dev-shm-usage",
            "--allow-file-access-from-files",
        ]
        if os.uname().sysname == "Darwin":
            args.extend(["--use-gl=angle", "--use-angle=metal"])
        else:
            args.extend(["--use-gl=swiftshader"])

        launch_kwargs = {"headless": True, "args": args}
        if browser_exe:
            launch_kwargs["executable_path"] = browser_exe

        try:
            cls.browser = cls.pw.chromium.launch(**launch_kwargs)
        except Exception as exc:
            cls.playwright_context.__exit__(None, None, None)
            cls.browser = None
            raise unittest.SkipTest(f"Chromium failed to launch: {exc}")

    @classmethod
    def tearDownClass(cls):
        try:
            if cls.browser:
                cls.browser.close()
        finally:
            if cls.playwright_context:
                cls.playwright_context.__exit__(None, None, None)
            if cls.static_server:
                cls.static_server.shutdown()
                cls.static_server.server_close()
            if cls.live_server:
                cls.live_server.shutdown()
                cls.live_server.server_close()

    def _open_page(self, url: str, viewport: dict[str, int] | None = None):
        vp = viewport or {"width": 1280, "height": 860}
        context = self.browser.new_context(viewport=vp)
        page = context.new_page()
        page_errors: list[str] = []
        page.on("pageerror", lambda err: page_errors.append(str(err)))
        page.goto(url)
        page.wait_for_selector("#webgl-canvas")
        page.wait_for_selector("#loading-overlay.hidden")
        page.wait_for_function("() => Boolean(window.__v1SolverUI && window.__v2ForceStoryUI && window.V2ForceStoryData)")
        return context, page, page_errors

    def _wait_solve_state(self, page, expected_state: str, timeout_ms: int = 12000):
        page.wait_for_function(
            "(st) => window.__v1SolverUI && window.__v1SolverUI.getState().solveState === st",
            arg=expected_state,
            timeout=timeout_ms,
        )

    def test_surface_ab_non_conflation_keyboard_and_non_conflating_overlays(self):
        """V2-SPEC-R1-M1 & §6: Surface A/B separation, keyboard tablist, 3D/2D non-conflating overlays, zero LaTeX."""
        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            page.click("#tab-btn-v2-story")
            self.assertTrue(page.locator("#tab-v2-story").is_visible())

            # Surface A default: qualitative 3D Exodus comparison, zero 1D/2D benchmark numbers
            surf_a_text = page.locator("#v2-surface-panel-a").inner_text()
            self.assertIn("QUALITATIVE 3D EXODUS COMPARISON", surf_a_text)
            self.assertIn("PENDING_SCIENTIFIC_ACCEPTANCE", surf_a_text)
            self.assertNotIn("N/m", surf_a_text)
            self.assertIsNone(re.search(r"[+-]?\d+(?:\.\d+)?(?:e[+-]?\d+)?\s*N(?:/m)?\b", surf_a_text))

            # Keyboard ArrowRight transitions Surface A -> Surface B
            page.focus("#v2-surface-tab-a")
            page.keyboard.press("ArrowRight")
            self.assertEqual(page.locator("#v2-surface-tab-b").get_attribute("aria-selected"), "true")
            self.assertTrue(page.locator("#v2-surface-panel-b").is_visible())
            self.assertIn("SEPARATE IDEALIZED P0/P1 BENCHMARK ANALOGUE", page.locator("#v2-surface-panel-b").inner_text())

            # Toggle 3D Boundary A/B shell in 3D schematic mode -> visible, zero numeric vectors
            page.click("#v2-toggle-3d-boundaries")
            overlay_state = page.evaluate(
                """() => ({
                  visible: window.__explorer.isBoundaryOverlayVisible(),
                  hasNumeric: window.__explorer.boundaryOverlayGroup.userData.hasNumericVectors
                })"""
            )
            self.assertTrue(overlay_state["visible"])
            self.assertFalse(overlay_state["hasNumeric"])
            self.assertTrue(page.locator("#v2-toggle-2d-contours").is_disabled())

            # Switch to 2D via Surface B button -> 3D boundary shell & 3D forceGroup hidden, 2D contour toggle enabled
            page.click("button[data-v2-jump-mode='grounded_box_2d']")
            self._wait_solve_state(page, "ready")
            self.assertFalse(page.evaluate("() => window.__explorer.isBoundaryOverlayVisible()"))
            self.assertFalse(page.evaluate("() => window.__explorer.forceGroup.visible"))
            self.assertFalse(page.locator("#v2-toggle-2d-contours").is_disabled())

            # Enable 2D P1 contour overlay -> canvas stays non-blank and overlay flag active
            page.click("#v2-toggle-2d-contours")
            self.assertTrue(page.evaluate("() => window.__v2ForceStoryUI.getState().show2DContourOverlay"))

            # Zero raw LaTeX delimiters in V2 tab DOM
            v2_dom_text = page.locator("#tab-v2-story").inner_text()
            self.assertIsNone(re.search(r"\\(?:frac|nabla|varepsilon|propto|oint|partial)\b", v2_dom_text))
            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_1d_2d_ledger_sync_predebounce_clear_and_lossless_errors(self):
        """V2-SPEC-R1-M2 & R1-M3: 1D N, 2D signed (Fx, Fy) N/m, pre-debounce clear, 400 INVALID_FORCE_DOMAIN, 200 topology withhold."""
        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            page.click("#tab-btn-v2-story")
            page.evaluate("() => window.__v1SolverUI.setMode('parallel_plate_1d')")
            self._wait_solve_state(page, "ready")

            snap1d = page.evaluate("() => window.__v2ForceStoryUI.getSnapshot()")
            self.assertEqual(snap1d["context_id"], "parallel_plate_1d")
            self.assertEqual(snap1d["unit_domain"], "N")
            self.assertEqual(snap1d["rows"][0]["quantity"]["status"], "COMPUTED_SCALAR_1D")
            self.assertEqual(snap1d["rows"][4]["quantity"]["value_n"], 0.0)

            # Slider edit triggers IMMEDIATE synchronous V2 ledger clearing before 150 ms debounce fires
            clear_check = page.evaluate(
                """() => {
                  const slider = document.getElementById('v1-1d-voltage');
                  slider.value = '5000';
                  slider.dispatchEvent(new Event('input', { bubbles: true }));
                  const snap = window.__v2ForceStoryUI.getSnapshot();
                  return {
                    solveState: window.__v1SolverUI.getState().solveState,
                    row0Status: snap.rows[0].quantity.status,
                    row0Value: snap.rows[0].quantity.value
                  };
                }"""
            )
            self.assertEqual(clear_check["solveState"], "pending")
            self.assertEqual(clear_check["row0Status"], "CLEARED_PENDING_OR_INACTIVE")
            self.assertIsNone(clear_check["row0Value"])
            self._wait_solve_state(page, "ready")

            # Switch to 2D asymmetric_hv_80mm_bench at coarse n=41 -> signed (Fx, Fy) + UNBALANCED_EXCEEDS_TOLERANCE
            page.click("#tab-btn-solver")
            page.click("#v1-mode-2d")
            self._wait_solve_state(page, "ready")
            page.select_option("#v1-2d-preset", "asymmetric_hv_80mm_bench")
            self._wait_solve_state(page, "ready")
            page.select_option("#v1-2d-grid-n", "41")
            self._wait_solve_state(page, "ready")
            page.click("#tab-btn-v2-story")

            snap2d = page.evaluate("() => window.__v2ForceStoryUI.getSnapshot()")
            self.assertEqual(snap2d["unit_domain"], "N/m")
            self.assertEqual(snap2d["rows"][0]["quantity"]["status"], "COMPUTED_VECTOR_2D")
            self.assertEqual(snap2d["rows"][7]["quantity"]["status"], "COMPUTED_RESIDUAL_2D")
            self.assertEqual(snap2d["rows"][7]["quantity"]["force_closure_status"], "UNBALANCED_EXCEEDS_TOLERANCE")
            self.assertIn("DISCRETIZATION RESIDUAL, NOT THRUST", page.locator("#v2-ledger-tbody").inner_text())

            # Inject current 400 INVALID_FORCE_DOMAIN -> lossless REJECTED_INVALID_FORCE_DOMAIN
            def route_400(route):
                route.fulfill(
                    status=400,
                    content_type="application/json",
                    body=json.dumps({
                        "request_id": None,
                        "error": {"code": "INVALID_FORCE_DOMAIN", "message": "Electrode violates 3h clearance"},
                    }),
                )

            page.route("**/api/v1/solve", route_400)
            page.click("#tab-btn-solver")
            page.select_option("#v1-2d-grid-n", "81")
            self._wait_solve_state(page, "error")
            err_snap = page.evaluate("() => window.__v2ForceStoryUI.getSnapshot()")
            self.assertEqual(err_snap["rows"][0]["quantity"]["status"], "REJECTED_INVALID_FORCE_DOMAIN")
            self.assertEqual(err_snap["rows"][0]["quantity"]["native_v1_code"], "INVALID_FORCE_DOMAIN")
            self.assertIsNone(err_snap["rows"][0]["quantity"]["value"])
            page.unroute("**/api/v1/solve", route_400)

            # Inject HTTP 200 WITHHELD_INVALID_CONTOUR_TOPOLOGY -> lossless mapping
            def route_topo(route):
                req_json = json.loads(route.request.post_data or "{}")
                fp = page.evaluate("() => window.__v1SolverUI.getState().currentCanonicalFingerprint")
                route.fulfill(
                    status=200,
                    content_type="application/json",
                    body=json.dumps({
                        "request_id": req_json.get("request_id"),
                        "input_fingerprint": fp,
                        "model_id": "grounded_box_2d",
                        "epistemic_label": "ESTABLISHED MODEL",
                        "parameters": req_json.get("parameters"),
                        "solution": None,
                        "probe": None,
                        "force_budget": None,
                        "force_budget_status": "WITHHELD_INVALID_CONTOUR_TOPOLOGY",
                        "force_budget_diagnostic": "Contour touched conductor mask",
                        "force_mesh_sensitivity_status": "NOT_ASSESSED",
                        "probe_stability_status": "NOT_ASSESSED",
                        "force_study": None,
                        "probe_study": None,
                        "provenance": {
                            "source_head_sha": "test",
                            "kernel_blob_sha1": {
                                "electrostatics_baseline": "97f65dfa25db7730323edd5e52c98b17371fdeaa",
                                "electrostatics_numerics": "a29f1f3a55946f33760179677dd3dbeb6a2ebde2",
                            },
                            "whole_body_thrust_status": "NOT MEASURED / NOT ESTABLISHED",
                        },
                    }),
                )

            page.route("**/api/v1/solve", route_topo)
            page.select_option("#v1-2d-grid-n", "101")
            self._wait_solve_state(page, "ready")
            topo_snap = page.evaluate("() => window.__v2ForceStoryUI.getSnapshot()")
            self.assertEqual(topo_snap["rows"][0]["quantity"]["status"], "WITHHELD_INVALID_CONTOUR_TOPOLOGY")
            self.assertIsNone(topo_snap["rows"][0]["quantity"]["value"])
            page.unroute("**/api/v1/solve", route_topo)
            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_simultaneous_computed_primary_and_withheld_study_ui_provenance(self):
        """V2-SPEC-R2-L1 & R3-M1: Primary signed N/m vectors preserved alongside verbatim { n, reason } withheld study."""
        req = {
            "request_id": 1,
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
        _, real_study_resp = adapter.solve_normalized_request(norm)
        expected_reason = real_study_resp["force_study"]["failed_levels"][0]["reason"]

        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            page.click("#tab-btn-solver")
            page.click("#v1-mode-2d")
            self._wait_solve_state(page, "ready")

            def route_study(route):
                post = json.loads(route.request.post_data or "{}")
                fp = page.evaluate("() => window.__v1SolverUI.getState().currentCanonicalFingerprint")
                patched = dict(real_study_resp)
                patched["request_id"] = post.get("request_id")
                patched["input_fingerprint"] = fp
                route.fulfill(status=200, content_type="application/json", body=json.dumps(patched))

            page.route("**/api/v1/study", route_study)
            page.click("#v1-2d-btn-study")
            self._wait_solve_state(page, "ready")
            page.unroute("**/api/v1/study", route_study)

            page.click("#tab-btn-v2-story")
            snap = page.evaluate("() => window.__v2ForceStoryUI.getSnapshot()")
            self.assertEqual(snap["rows"][0]["source_scope"], "primary_force_budget")
            self.assertEqual(snap["rows"][0]["quantity"]["status"], "COMPUTED_VECTOR_2D")
            self.assertEqual(snap["rows"][7]["quantity"]["status"], "COMPUTED_RESIDUAL_2D")
            self.assertEqual(snap["convergence_study_provenance"]["source_scope"], "convergence_study")
            self.assertEqual(snap["convergence_study_provenance"]["status"], "WITHHELD_INELIGIBLE_MESH_LEVEL")
            self.assertEqual(snap["convergence_study_provenance"]["failed_levels"], [{"n": 41, "reason": expected_reason}])
            self.assertEqual(snap["convergence_study_provenance"]["rows"], [])
            self.assertIsNone(snap["convergence_study_provenance"]["value"])

            # Verify visible UI displays both signed primary Fx and verbatim study reason
            self.assertTrue(page.locator("#v2-study-provenance-card").is_visible())
            study_text = page.locator("#v2-study-provenance-card").inner_text()
            self.assertIn("WITHHELD_INELIGIBLE_MESH_LEVEL", study_text)
            self.assertIn(expected_reason, study_text)
            self.assertIn("6.711e-2", page.locator("#v2-ledger-tbody").inner_text())
            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_bidirectional_direct_transport_switch_ready_state(self):
        """V2-SPEC-R2-M1: Direct live->offline and offline->live switches on ready 2D ledger synchronously clear V2."""
        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            page.click("#tab-btn-v2-story")
            page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
            self._wait_solve_state(page, "ready")

            # Ready live ledger verified
            live_before = page.evaluate("() => ({ v1: window.__v1SolverUI.getState(), v2: window.__v2ForceStoryUI.getSnapshot() })")
            self.assertEqual(live_before["v1"]["transportMode"], "live")
            self.assertEqual(live_before["v2"]["rows"][0]["quantity"]["status"], "COMPUTED_VECTOR_2D")
            epoch0 = live_before["v1"]["transportEpoch"]

            # Direct setTransportMode("offline") with ZERO replacement dispatch -> synchronous V2 clear!
            after_off = page.evaluate(
                """() => {
                  window.__v1SolverUI.setTransportMode('offline');
                  return { v1: window.__v1SolverUI.getState(), v2: window.__v2ForceStoryUI.getSnapshot() };
                }"""
            )
            self.assertEqual(after_off["v1"]["transportMode"], "offline")
            self.assertEqual(after_off["v1"]["transportEpoch"], epoch0 + 1)
            self.assertEqual(after_off["v2"]["rows"][0]["quantity"]["status"], "CLEARED_PENDING_OR_INACTIVE")
            self.assertEqual(after_off["v2"]["rows"][0]["quantity"]["reason_code"], "TRANSPORT_EPOCH_MISMATCH")
            self.assertIsNone(after_off["v2"]["rows"][0]["quantity"]["value"])
            self.assertIn("TRANSPORT_EPOCH_MISMATCH", page.locator("#v2-ledger-status-banner").inner_text())

            # Now trigger a verified offline snapshot under the new epoch -> V2 renders offline snapshot cleanly
            page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
            self._wait_solve_state(page, "ready")
            ready_off = page.evaluate("() => ({ v1: window.__v1SolverUI.getState(), v2: window.__v2ForceStoryUI.getSnapshot() })")
            self.assertEqual(ready_off["v2"]["rows"][0]["quantity"]["status"], "COMPUTED_VECTOR_2D")
            self.assertEqual(ready_off["v2"]["sync_identity"]["response_origin_transport"], "offline")

            # Reverse direction: direct setTransportMode("live") with ZERO replacement dispatch -> synchronous V2 clear!
            after_live = page.evaluate(
                """() => {
                  window.__v1SolverUI.setTransportMode('live');
                  return { v1: window.__v1SolverUI.getState(), v2: window.__v2ForceStoryUI.getSnapshot() };
                }"""
            )
            self.assertEqual(after_live["v1"]["transportMode"], "live")
            self.assertEqual(after_live["v1"]["transportEpoch"], epoch0 + 2)
            self.assertEqual(after_live["v2"]["rows"][0]["quantity"]["status"], "CLEARED_PENDING_OR_INACTIVE")
            self.assertEqual(after_live["v2"]["rows"][0]["quantity"]["reason_code"], "TRANSPORT_EPOCH_MISMATCH")
            self.assertIsNone(after_live["v2"]["rows"][0]["quantity"]["value"])
            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_pending_transport_transitions_with_delayed_200_and_delayed_error(self):
        """V2-SPEC-R3-M2: Live->offline & offline->live during pending work settle to idle; delayed 200/500 discarded."""
        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            # Prime a real 2D response body to replay as a delayed HTTP 200
            page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
            self._wait_solve_state(page, "ready")
            sample_resp = page.evaluate("() => window.__v1SolverUI.getState().lastRenderedResponse")

            # Scenario A: Live -> offline during pending request + delayed HTTP 200
            # Use browser-side fetch interception so we control exact Promise resolution AFTER setTransportMode!
            res_delayed_200 = page.evaluate(
                """async (sample) => {
                  const origFetch = window.fetch;
                  let resolveFetch = null;
                  window.fetch = function (_url, _opts) {
                    return new Promise((resolve) => { resolveFetch = resolve; });
                  };
                  try {
                    window.__v1SolverUI.setMode('grounded_box_2d');
                    const duringPending = window.__v1SolverUI.getState();
                    const reqId = duringPending.latestDispatchedRequestId;
                    const fp = duringPending.currentCanonicalFingerprint;

                    // Direct transport switch while request is pending (zero replacement dispatch)
                    window.__v1SolverUI.setTransportMode('offline');
                    const rightAfterSwitch = {
                      v1: window.__v1SolverUI.getState(),
                      v2: window.__v2ForceStoryUI.getSnapshot(),
                      canvasStatusHidden: document.getElementById('v1-2d-canvas-status').classList.contains('hidden')
                    };

                    // Release delayed HTTP 200 matching old reqId & fp
                    const body = JSON.stringify(Object.assign({}, sample, { request_id: reqId, input_fingerprint: fp }));
                    resolveFetch(new Response(body, { status: 200, headers: { 'Content-Type': 'application/json' } }));
                    await new Promise((r) => setTimeout(r, 80));

                    const afterDelayed = {
                      v1: window.__v1SolverUI.getState(),
                      v2: window.__v2ForceStoryUI.getSnapshot(),
                      canvasStatusHidden: document.getElementById('v1-2d-canvas-status').classList.contains('hidden')
                    };
                    return { duringPending: duringPending.solveState, rightAfterSwitch, afterDelayed };
                  } finally {
                    window.fetch = origFetch;
                  }
                }""",
                sample_resp,
            )
            self.assertEqual(res_delayed_200["duringPending"], "pending")
            self.assertEqual(res_delayed_200["rightAfterSwitch"]["v1"]["solveState"], "idle")
            self.assertTrue(res_delayed_200["rightAfterSwitch"]["canvasStatusHidden"])
            self.assertEqual(res_delayed_200["rightAfterSwitch"]["v2"]["rows"][0]["quantity"]["status"], "CLEARED_PENDING_OR_INACTIVE")
            self.assertEqual(res_delayed_200["afterDelayed"]["v1"]["solveState"], "idle")
            self.assertTrue(res_delayed_200["afterDelayed"]["canvasStatusHidden"])
            self.assertIsNone(res_delayed_200["afterDelayed"]["v1"]["lastRenderedResponse"])
            self.assertEqual(res_delayed_200["afterDelayed"]["v2"]["rows"][0]["quantity"]["status"], "CLEARED_PENDING_OR_INACTIVE")

            # Scenario B: Live -> offline during pending request + delayed HTTP 500 error
            res_delayed_500 = page.evaluate(
                """async () => {
                  const origFetch = window.fetch;
                  let resolveFetch = null;
                  window.fetch = function (_url, _opts) {
                    return new Promise((resolve) => { resolveFetch = resolve; });
                  };
                  try {
                    window.__v1SolverUI.setTransportMode('live');
                    window.__v1SolverUI.setMode('grounded_box_2d');
                    window.__v1SolverUI.setTransportMode('offline');
                    resolveFetch(new Response(
                      JSON.stringify({ error: { code: 'HTTP_500', message: 'Late boom' } }),
                      { status: 500, headers: { 'Content-Type': 'application/json' } }
                    ));
                    await new Promise((r) => setTimeout(r, 80));
                    return {
                      solveState: window.__v1SolverUI.getState().solveState,
                      errorBannerHidden: document.getElementById('v1-error-banner').classList.contains('hidden'),
                      v2Status: window.__v2ForceStoryUI.getSnapshot().rows[0].quantity.status
                    };
                  } finally {
                    window.fetch = origFetch;
                  }
                }"""
            )
            self.assertEqual(res_delayed_500["solveState"], "idle")
            self.assertTrue(res_delayed_500["errorBannerHidden"])
            self.assertEqual(res_delayed_500["v2Status"], "CLEARED_PENDING_OR_INACTIVE")

            # Scenario C: Offline -> live during pending debounced work -> settles cleanly to idle with zero stray dispatch
            res_off_to_live = page.evaluate(
                """async () => {
                  window.__v1SolverUI.setTransportMode('offline');
                  window.__v1SolverUI.setMode('parallel_plate_1d');
                  // Trigger debounced slider edit (sets solveState="pending" + 150ms debounce timer)
                  const slider = document.getElementById('v1-1d-voltage');
                  slider.value = '12000';
                  slider.dispatchEvent(new Event('input', { bubbles: true }));
                  const beforeState = window.__v1SolverUI.getState().solveState;
                  // Switch offline -> live while debounced work is pending
                  window.__v1SolverUI.setTransportMode('live');
                  const immediateState = window.__v1SolverUI.getState().solveState;
                  await new Promise((r) => setTimeout(r, 220));
                  return {
                    beforeState,
                    immediateState,
                    afterDebounceState: window.__v1SolverUI.getState().solveState,
                    v2Status: window.__v2ForceStoryUI.getSnapshot().rows[0].quantity.status
                  };
                }"""
            )
            self.assertEqual(res_off_to_live["beforeState"], "pending")
            self.assertEqual(res_off_to_live["immediateState"], "idle")
            self.assertEqual(res_off_to_live["afterDebounceState"], "idle")
            self.assertEqual(res_off_to_live["v2Status"], "CLEARED_PENDING_OR_INACTIVE")
            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_chapter5_isolation_and_responsive_mobile_layouts(self):
        """Chapter 5 wave isolation (> 240 ms zero fetches) and desktop/mobile 375x812 & 390x844 overflow checks."""
        url = f"http://127.0.0.1:{self.live_port}/index.html"
        for vp in ({"width": 1280, "height": 860}, {"width": 375, "height": 812}, {"width": 390, "height": 844}):
            ctx, page, errors = self._open_page(url, viewport=vp)
            try:
                if vp["width"] <= 850:
                    page.click("#mobile-tab-controls")
                page.click("#tab-btn-v2-story")
                self.assertTrue(page.locator("#tab-v2-story").is_visible())

                # Check overflow on Surface A
                ov_a = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
                self.assertLessEqual(ov_a, 1, f"Horizontal overflow on Surface A at {vp}: {ov_a}px")

                # Check overflow on Surface B
                page.click("#v2-surface-tab-b")
                ov_b = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
                self.assertLessEqual(ov_b, 1, f"Horizontal overflow on Surface B at {vp}: {ov_b}px")

                # Enter 2D mode, then activate Chapter 5 scalar-wave contrast -> V2 isolated, zero fetches past 240 ms
                page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
                self._wait_solve_state(page, "ready")

                api_requests: list[str] = []
                page.on("request", lambda req: api_requests.append(req.url) if "/api/v1/" in req.url else None)
                page.evaluate("() => window.__explorer.toggleScalarWaveContrast(true)")
                page.wait_for_timeout(260)

                self.assertEqual(api_requests, [], f"Stray solver requests fired during Chapter 5 wave mode at {vp}")
                self.assertTrue(page.locator("#v2-wave-isolation-panel").is_visible())
                self.assertTrue(page.locator("#v2-story-main-content").is_hidden())
                self.assertFalse(page.evaluate("() => window.__explorer.isBoundaryOverlayVisible()"))

                # Cleanly exit wave contrast via explicit setMode("schematic_3d")
                page.evaluate("() => window.__v1SolverUI.setMode('schematic_3d')")
                self.assertTrue(page.locator("#v2-wave-isolation-panel").is_hidden())
                self.assertTrue(page.locator("#v2-story-main-content").is_visible())
                self.assertEqual(errors, [])
            finally:
                ctx.close()

    def test_static_http_automatic_fallback_settles_without_permanent_pending(self):
        """V2-SPEC-R3-M2: Static HTTP 501 fallback settles deterministically to ready offline snapshot."""
        url = f"http://127.0.0.1:{self.static_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            page.click("#tab-btn-v2-story")
            page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
            self._wait_solve_state(page, "ready")
            snap = page.evaluate("() => window.__v2ForceStoryUI.getSnapshot()")
            self.assertEqual(snap["transport_mode"], "offline")
            self.assertEqual(snap["sync_identity"]["response_origin_transport"], "offline")
            self.assertEqual(snap["rows"][0]["quantity"]["status"], "COMPUTED_VECTOR_2D")
            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_2d_exact_p1_contour_stroke_coordinates_and_withheld_suppression(self):
        """V2-A-R1-M1: Verify exact snapped P1 contour pixel coordinates on unequal/off-axis geometry and strict suppression when force budget is withheld."""
        # Build a real unequal-radius off-axis 2D solve response via the frozen P0/P1 kernels
        cfg = eb.GroundedBoxConfig(
            n=81,
            box_width_m=0.080,
            left_electrode=eb.ElectrodeConfig(center_x_m=-0.016, center_y_m=0.006, radius_m=0.005, voltage_v=-20000.0),
            right_electrode=eb.ElectrodeConfig(center_x_m=0.015, center_y_m=-0.004, radius_m=0.009, voltage_v=0.0),
        )
        sol = eb.electrode_pair_in_grounded_box(config=cfg)
        captured_contours = []
        orig_contour_fn = en.compute_maxwell_stress_contour

        def _spy_contour(*args, **kwargs):
            res_c = orig_contour_fn(*args, **kwargs)
            captured_contours.append(res_c)
            return res_c

        en.compute_maxwell_stress_contour = _spy_contour
        try:
            en.evaluate_whole_apparatus_force_budget(sol)
        finally:
            en.compute_maxwell_stress_contour = orig_contour_fn
        self.assertEqual(len(captured_contours), 3)
        c_left_py, c_right_py, c_enc_py = captured_contours
        norm_req = adapter.validate_and_normalize_request(
            "/api/v1/solve",
            {
                "request_id": 1,
                "mode": "grounded_box_2d",
                "parameters": {
                    "n": 81,
                    "box_width_m": 0.080,
                    "left_electrode": {"center_x_m": -0.016, "center_y_m": 0.006, "radius_m": 0.005, "voltage_v": -20000.0},
                    "right_electrode": {"center_x_m": 0.015, "center_y_m": -0.004, "radius_m": 0.009, "voltage_v": 0.0},
                },
                "probe_xy_m": [0.0, 0.0],
            },
        )
        _, unequal_resp = adapter.solve_normalized_request(norm_req)

        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            page.click("#tab-btn-v2-story")
            page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
            self._wait_solve_state(page, "ready")

            # Enable 2D P1 contour overlay
            page.click("#v2-toggle-2d-contours")
            self.assertTrue(page.evaluate("() => window.__v2ForceStoryUI.getState().show2DContourOverlay"))

            # Intercept /api/v1/solve with real unequal-radius off-axis response
            def route_unequal(route):
                post = json.loads(route.request.post_data or "{}")
                fp = page.evaluate("() => window.__v1SolverUI.getState().currentCanonicalFingerprint")
                patched = dict(unequal_resp)
                patched["request_id"] = post.get("request_id")
                patched["input_fingerprint"] = fp
                route.fulfill(status=200, content_type="application/json", body=json.dumps(patched))

            page.route("**/api/v1/solve", route_unequal)
            page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
            self._wait_solve_state(page, "ready")
            page.unroute("**/api/v1/solve", route_unequal)

            drawn = page.evaluate("() => window.__v2ForceStoryUI.getState().lastDrawn2DContours")
            self.assertIsNotNone(drawn)
            self.assertEqual(drawn["world_contours"]["c_left"]["contour_indices"], list(c_left_py.contour_indices))
            self.assertEqual(drawn["world_contours"]["c_right"]["contour_indices"], list(c_right_py.contour_indices))
            self.assertEqual(drawn["world_contours"]["c_enclosure_inner"]["contour_indices"], list(c_enc_py.contour_indices))

            # Distinct unequal-radius pixel boxes & off-axis vertical positions
            rect_l = drawn["canvas_rects"]["c_left"]
            rect_r = drawn["canvas_rects"]["c_right"]
            rect_enc = drawn["canvas_rects"]["c_enclosure_inner"]
            self.assertGreater(rect_l["width"], 0.0)
            self.assertGreater(rect_r["width"], rect_l["width"])
            self.assertNotAlmostEqual(rect_l["y"], rect_r["y"], places=2)
            self.assertLess(rect_enc["x"], rect_l["x"])
            self.assertGreater(rect_enc["x"] + rect_enc["width"], rect_r["x"] + rect_r["width"])

            # Now intercept /api/v1/solve returning a REAL non-null solution (canvas renders heatmap!)
            # BUT withheld force budget -> contours MUST be strictly suppressed (lastDrawn2DContours === null)
            def route_withheld_with_solution(route):
                post = json.loads(route.request.post_data or "{}")
                fp = page.evaluate("() => window.__v1SolverUI.getState().currentCanonicalFingerprint")
                patched = dict(unequal_resp)
                patched["request_id"] = post.get("request_id")
                patched["input_fingerprint"] = fp
                patched["force_budget"] = None
                patched["force_budget_status"] = "WITHHELD_INVALID_CONTOUR_TOPOLOGY"
                patched["force_budget_diagnostic"] = "Contour touched conductor mask"
                route.fulfill(status=200, content_type="application/json", body=json.dumps(patched))

            page.route("**/api/v1/solve", route_withheld_with_solution)
            page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
            self._wait_solve_state(page, "ready")
            page.unroute("**/api/v1/solve", route_withheld_with_solution)

            v2_state = page.evaluate("() => window.__v2ForceStoryUI.getState()")
            self.assertTrue(v2_state["show2DContourOverlay"])
            self.assertIsNone(v2_state["lastDrawn2DContours"])
            self.assertEqual(v2_state["snapshot"]["rows"][0]["quantity"]["status"], "WITHHELD_INVALID_CONTOUR_TOPOLOGY")
            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_atomic_contour_sync_bidirectional_transport_ready_and_pending_canvas_strokes(self):
        """V2-A-R2-M1: Bidirectional live<->offline transport switches (ready & pending) immediately remove V2 contour strokes and metadata while preserving V1."""
        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            # Helper to count actual V2 contour stroke pixels on #v1-2d-canvas along the known snapped perimeter rectangles:
            # - c_enclosure_inner bottom horizontal edge (amber #f59e0b; V1 never draws amber along bottom border)
            # - c_left left vertical edge (cyan #38bdf8; V1 never draws cyan at x ~ -22 mm)
            count_contour_strokes_js = """(rects) => {
              const canvas = document.getElementById('v1-2d-canvas');
              const ctx2d = canvas.getContext('2d');
              const img = ctx2d.getImageData(0, 0, canvas.width, canvas.height).data;
              const w = canvas.width;
              const h = canvas.height;
              function px(x, y) {
                const ix = Math.max(0, Math.min(w - 1, Math.round(x)));
                const iy = Math.max(0, Math.min(h - 1, Math.round(y)));
                const o = (iy * w + ix) * 4;
                return [img[o], img[o + 1], img[o + 2], img[o + 3]];
              }
              let amberEncBottom = 0;
              const enc = rects.c_enclosure_inner;
              const encY = enc.y + enc.height;
              for (let x = enc.x + 8; x <= enc.x + enc.width - 8; x += 1) {
                for (let dy = -2; dy <= 2; dy += 1) {
                  const [r, g, b] = px(x, encY + dy);
                  if (r > 200 && g > 120 && g < 200 && b < 70) {
                    amberEncBottom += 1;
                    break;
                  }
                }
              }
              let cyanLeftEdge = 0;
              const cl = rects.c_left;
              for (let y = cl.y + 4; y <= cl.y + cl.height - 4; y += 1) {
                for (let dx = -2; dx <= 2; dx += 1) {
                  const [r, g, b] = px(cl.x + dx, y);
                  if (r < 110 && g > 150 && b > 200) {
                    cyanLeftEdge += 1;
                    break;
                  }
                }
              }
              return { amberEncBottom, cyanLeftEdge };
            }"""

            page.click("#tab-btn-v2-story")
            page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
            self._wait_solve_state(page, "ready")

            # Enable 2D P1 contour overlay in ready LIVE state
            page.click("#v2-toggle-2d-contours")
            ready_live = page.evaluate("() => ({ v1: window.__v1SolverUI.getState(), v2: window.__v2ForceStoryUI.getState() })")
            self.assertIsNotNone(ready_live["v2"]["lastDrawn2DContours"])
            self.assertEqual(ready_live["v2"]["lastDrawn2DContours"]["sync_identity"]["transport_mode"], "live")
            saved_rects_live = ready_live["v2"]["lastDrawn2DContours"]["canvas_rects"]

            strokes_live = page.evaluate(count_contour_strokes_js, saved_rects_live)
            self.assertGreater(strokes_live["amberEncBottom"], 15, f"Expected amber enclosure contour strokes before switch: {strokes_live}")
            self.assertGreater(strokes_live["cyanLeftEdge"], 10, f"Expected cyan left-electrode contour strokes before switch: {strokes_live}")

            # 1. Direct ready LIVE -> OFFLINE transport switch (ZERO replacement dispatch):
            # V1 preserves non-pending solveState='ready' & lastRenderedResponse, while V2 MUST clear contours & metadata synchronously!
            after_l2o = page.evaluate(
                """() => {
                  window.__v1SolverUI.setTransportMode('offline');
                  return { v1: window.__v1SolverUI.getState(), v2: window.__v2ForceStoryUI.getState() };
                }"""
            )
            self.assertEqual(after_l2o["v1"]["transportMode"], "offline")
            self.assertEqual(after_l2o["v1"]["solveState"], "ready")
            self.assertIsNotNone(after_l2o["v1"]["lastRenderedResponse"])
            self.assertEqual(after_l2o["v2"]["snapshot"]["rows"][0]["quantity"]["status"], "CLEARED_PENDING_OR_INACTIVE")
            self.assertEqual(after_l2o["v2"]["snapshot"]["rows"][0]["quantity"]["reason_code"], "TRANSPORT_EPOCH_MISMATCH")
            self.assertIsNone(after_l2o["v2"]["lastDrawn2DContours"])

            strokes_after_l2o = page.evaluate(count_contour_strokes_js, saved_rects_live)
            self.assertEqual(strokes_after_l2o["amberEncBottom"], 0, f"Stale amber contour strokes persisted after live->offline: {strokes_after_l2o}")
            self.assertEqual(strokes_after_l2o["cyanLeftEdge"], 0, f"Stale cyan contour strokes persisted after live->offline: {strokes_after_l2o}")

            # 2. Fresh verified OFFLINE 2D snapshot under new epoch -> contours redraw cleanly with offline identity
            page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
            self._wait_solve_state(page, "ready")
            ready_off = page.evaluate("() => window.__v2ForceStoryUI.getState()")
            self.assertIsNotNone(ready_off["lastDrawn2DContours"])
            self.assertEqual(ready_off["lastDrawn2DContours"]["sync_identity"]["transport_mode"], "offline")
            saved_rects_off = ready_off["lastDrawn2DContours"]["canvas_rects"]

            strokes_off = page.evaluate(count_contour_strokes_js, saved_rects_off)
            self.assertGreater(strokes_off["amberEncBottom"], 15, f"Expected amber contour strokes in ready offline state: {strokes_off}")
            self.assertGreater(strokes_off["cyanLeftEdge"], 10, f"Expected cyan contour strokes in ready offline state: {strokes_off}")

            # 3. Reverse ready OFFLINE -> LIVE direct transport switch (ZERO replacement dispatch):
            after_o2l = page.evaluate(
                """() => {
                  window.__v1SolverUI.setTransportMode('live');
                  return { v1: window.__v1SolverUI.getState(), v2: window.__v2ForceStoryUI.getState() };
                }"""
            )
            self.assertEqual(after_o2l["v1"]["transportMode"], "live")
            self.assertEqual(after_o2l["v1"]["solveState"], "ready")
            self.assertIsNotNone(after_o2l["v1"]["lastRenderedResponse"])
            self.assertEqual(after_o2l["v2"]["snapshot"]["rows"][0]["quantity"]["reason_code"], "TRANSPORT_EPOCH_MISMATCH")
            self.assertIsNone(after_o2l["v2"]["lastDrawn2DContours"])

            strokes_after_o2l = page.evaluate(count_contour_strokes_js, saved_rects_off)
            self.assertEqual(strokes_after_o2l["amberEncBottom"], 0, f"Stale amber contour strokes persisted after offline->live: {strokes_after_o2l}")
            self.assertEqual(strokes_after_o2l["cyanLeftEdge"], 0, f"Stale cyan contour strokes persisted after offline->live: {strokes_after_o2l}")

            # 4. Pending invalidation & pending transport switches (live->offline and offline->live) with contours enabled
            page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
            self._wait_solve_state(page, "ready")
            self.assertIsNotNone(page.evaluate("() => window.__v2ForceStoryUI.getState().lastDrawn2DContours"))

            pending_check = page.evaluate(
                """() => {
                  const slider = document.getElementById('v1-2d-vleft');
                  slider.value = '-15000';
                  slider.dispatchEvent(new Event('input', { bubbles: true }));
                  const duringPending = {
                    solveState: window.__v1SolverUI.getState().solveState,
                    contours: window.__v2ForceStoryUI.getState().lastDrawn2DContours
                  };
                  window.__v1SolverUI.setTransportMode('offline');
                  const afterPendingSwitch = {
                    solveState: window.__v1SolverUI.getState().solveState,
                    contours: window.__v2ForceStoryUI.getState().lastDrawn2DContours
                  };
                  return { duringPending, afterPendingSwitch };
                }"""
            )
            self.assertEqual(pending_check["duringPending"]["solveState"], "pending")
            self.assertIsNone(pending_check["duringPending"]["contours"])
            self.assertEqual(pending_check["afterPendingSwitch"]["solveState"], "idle")
            self.assertIsNone(pending_check["afterPendingSwitch"]["contours"])
            strokes_pending = page.evaluate(count_contour_strokes_js, saved_rects_live)
            self.assertEqual(strokes_pending["amberEncBottom"], 0)
            self.assertEqual(strokes_pending["cyanLeftEdge"], 0)

            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_malformed_payload_fails_closed_in_v2_ui(self):
        """V2-A-R1-M2 & V2-A-R2-M2: Adversarial HTTP-200 payloads (missing/empty hashes, wrong units, malformed withheld studies, bad norm) fail closed with valid live/offline positive controls."""
        # Prepare a legitimate simultaneous COMPUTED primary + WITHHELD_INELIGIBLE_MESH_LEVEL study payload
        study_norm = adapter.validate_and_normalize_request(
            "/api/v1/study",
            {
                "request_id": 1,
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
        _, real_withheld_study_resp = adapter.solve_normalized_request(study_norm)

        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            page.click("#tab-btn-v2-story")
            page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
            self._wait_solve_state(page, "ready")
            good_resp = page.evaluate("() => window.__v1SolverUI.getState().lastRenderedResponse")

            # Positive control 1: Live 2D with contours enabled passes validation with native provenance
            page.click("#v2-toggle-2d-contours")
            pos_live = page.evaluate("() => window.__v2ForceStoryUI.getState()")
            self.assertEqual(pos_live["lastValidationErrors"], [])
            self.assertEqual(pos_live["snapshot"]["provenance"]["provenance_source"], "native_solver_response")
            self.assertIsNotNone(pos_live["lastDrawn2DContours"])

            # Positive control 2: Offline 2D snapshot passes validation cleanly with contours drawn
            page.evaluate("() => { window.__v1SolverUI.setTransportMode('offline'); window.__v1SolverUI.setMode('grounded_box_2d'); }")
            self._wait_solve_state(page, "ready")
            pos_off = page.evaluate("() => window.__v2ForceStoryUI.getState()")
            self.assertEqual(pos_off["lastValidationErrors"], [])
            self.assertEqual(pos_off["snapshot"]["transport_mode"], "offline")
            self.assertEqual(pos_off["snapshot"]["provenance"]["provenance_source"], "native_solver_response")
            self.assertIsNotNone(pos_off["lastDrawn2DContours"])

            # Switch back to live for adversarial HTTP-200 injections
            page.evaluate("() => window.__v1SolverUI.setTransportMode('live')")

            def run_adversarial_http_200(base_payload, mutator, expected_err_substr):
                def _route(route):
                    post = json.loads(route.request.post_data or "{}")
                    fp = page.evaluate("() => window.__v1SolverUI.getState().currentCanonicalFingerprint")
                    patched = json.loads(json.dumps(base_payload))
                    patched["request_id"] = post.get("request_id")
                    patched["input_fingerprint"] = fp
                    mutator(patched)
                    route.fulfill(status=200, content_type="application/json", body=json.dumps(patched))

                page.route("**/api/v1/solve", _route)
                page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
                self._wait_solve_state(page, "ready")
                page.unroute("**/api/v1/solve", _route)

                st = page.evaluate("() => window.__v2ForceStoryUI.getState()")
                self.assertGreater(len(st["lastValidationErrors"]), 0, f"Expected validation error containing '{expected_err_substr}'")
                self.assertTrue(
                    any(expected_err_substr in e for e in st["lastValidationErrors"]),
                    f"Expected '{expected_err_substr}' in {st['lastValidationErrors']}",
                )
                self.assertEqual(st["snapshot"]["rows"][0]["quantity"]["status"], "UNAVAILABLE_SOLVER_ERROR")
                self.assertEqual(st["snapshot"]["rows"][0]["quantity"]["native_v1_code"], "V2_SCHEMA_VALIDATION_FAILED")
                self.assertIsNone(st["snapshot"]["rows"][0]["quantity"]["value"])
                self.assertIsNone(st["lastDrawn2DContours"])
                return st

            # Case 1: Missing provenance.kernel_blob_sha1 ({}) — must NOT be manufactured
            run_adversarial_http_200(
                good_resp,
                lambda p: p["provenance"].update({"kernel_blob_sha1": {}}),
                "electrostatics_baseline",
            )

            # Case 2: Empty kernel hash strings ("")
            run_adversarial_http_200(
                good_resp,
                lambda p: p["provenance"]["kernel_blob_sha1"].update({"electrostatics_baseline": "", "electrostatics_numerics": ""}),
                "electrostatics_baseline",
            )

            # Case 3: Wrong native force_budget.units ("N" instead of "N/m")
            run_adversarial_http_200(
                good_resp,
                lambda p: p["force_budget"].update({"units": "N"}),
                "force_budget.units",
            )

            # Case 4: Malformed withheld study with fabricated non-empty rows
            run_adversarial_http_200(
                real_withheld_study_resp,
                lambda p: p["force_study"].update({"rows": [{"n": 41, "left_electrode_fx_n_per_m": 0.0}]}),
                "empty rows",
            )

            # Case 5: Malformed withheld study with non-null derived_sensitivity
            run_adversarial_http_200(
                real_withheld_study_resp,
                lambda p: p["force_study"].update({"derived_sensitivity": {"units": "N/m", "max_component_last_step_diff_n_per_m": 0.0}}),
                "derived_sensitivity === null",
            )

            # Case 6: Inconsistent residual norm_n_per_m (999.0)
            run_adversarial_http_200(
                good_resp,
                lambda p: p["force_budget"].update({"net_electrostatic_force_norm_n_per_m": 999.0}),
                "net_electrostatic_force_norm_n_per_m",
            )
            self.assertNotIn("9.990e+2", page.locator("#v2-ledger-tbody").inner_text())

            # Case 7: Tampered non-empty kernel hash
            run_adversarial_http_200(
                good_resp,
                lambda p: p["provenance"]["kernel_blob_sha1"].update({"electrostatics_numerics": "0" * 40}),
                "electrostatics_numerics",
            )

            # Positive control 3: Legitimate simultaneous COMPUTED primary + WITHHELD_INELIGIBLE_MESH_LEVEL study still passes cleanly!
            def _route_valid_withheld_study(route):
                post = json.loads(route.request.post_data or "{}")
                fp = page.evaluate("() => window.__v1SolverUI.getState().currentCanonicalFingerprint")
                patched = json.loads(json.dumps(real_withheld_study_resp))
                patched["request_id"] = post.get("request_id")
                patched["input_fingerprint"] = fp
                route.fulfill(status=200, content_type="application/json", body=json.dumps(patched))

            page.route("**/api/v1/solve", _route_valid_withheld_study)
            page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
            self._wait_solve_state(page, "ready")
            page.unroute("**/api/v1/solve", _route_valid_withheld_study)

            pos_simul = page.evaluate("() => window.__v2ForceStoryUI.getState()")
            self.assertEqual(pos_simul["lastValidationErrors"], [])
            self.assertEqual(pos_simul["snapshot"]["rows"][0]["quantity"]["status"], "COMPUTED_VECTOR_2D")
            self.assertEqual(pos_simul["snapshot"]["convergence_study_provenance"]["status"], "WITHHELD_INELIGIBLE_MESH_LEVEL")
            self.assertEqual(pos_simul["snapshot"]["convergence_study_provenance"]["rows"], [])
            self.assertIsNone(pos_simul["snapshot"]["convergence_study_provenance"]["derived_sensitivity"])
            self.assertIsNotNone(pos_simul["lastDrawn2DContours"])
            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_computed_study_http_200_adversarial_rejection_and_positive_control(self):
        """V2-A-R3-M1: Real adapter-generated computed study passes; malformed HTTP-200 computed studies fail closed with V2_SCHEMA_VALIDATION_FAILED and zero contours."""
        # Legitimate adapter-generated computed multi-grid study (STABLE_WITHIN_STUDY_TOLERANCE)
        study_norm = adapter.validate_and_normalize_request(
            "/api/v1/study",
            {
                "request_id": 1,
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
        _, valid_computed_study_resp = adapter.solve_normalized_request(study_norm)
        self.assertEqual(valid_computed_study_resp["force_study"]["status"], "STABLE_WITHIN_STUDY_TOLERANCE")

        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            count_amber_bottom_js = """(rects) => {
              const canvas = document.getElementById('v1-2d-canvas');
              const ctx2d = canvas.getContext('2d');
              const img = ctx2d.getImageData(0, 0, canvas.width, canvas.height).data;
              const w = canvas.width;
              const h = canvas.height;
              let count = 0;
              const enc = rects.c_enclosure_inner;
              const encY = enc.y + enc.height;
              for (let x = enc.x + 8; x <= enc.x + enc.width - 8; x += 1) {
                for (let dy = -2; dy <= 2; dy += 1) {
                  const ix = Math.max(0, Math.min(w - 1, Math.round(x)));
                  const iy = Math.max(0, Math.min(h - 1, Math.round(encY + dy)));
                  const o = (iy * w + ix) * 4;
                  if (img[o] > 200 && img[o + 1] > 120 && img[o + 1] < 200 && img[o + 2] < 70) {
                    count += 1;
                    break;
                  }
                }
              }
              return count;
            }"""

            page.click("#tab-btn-v2-story")
            page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
            self._wait_solve_state(page, "ready")
            page.click("#v2-toggle-2d-contours")

            def inject_study_http_200(mutator):
                def _route(route):
                    post = json.loads(route.request.post_data or "{}")
                    fp = page.evaluate("() => window.__v1SolverUI.getState().currentCanonicalFingerprint")
                    patched = json.loads(json.dumps(valid_computed_study_resp))
                    patched["request_id"] = post.get("request_id")
                    patched["input_fingerprint"] = fp
                    if mutator is not None:
                        mutator(patched)
                    route.fulfill(status=200, content_type="application/json", body=json.dumps(patched))

                page.route("**/api/v1/solve", _route)
                page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
                self._wait_solve_state(page, "ready")
                page.unroute("**/api/v1/solve", _route)
                return page.evaluate("() => window.__v2ForceStoryUI.getState()")

            # Positive control: legitimate computed multi-grid study renders cleanly with contours drawn
            pos_st = inject_study_http_200(None)
            self.assertEqual(pos_st["lastValidationErrors"], [])
            self.assertEqual(pos_st["snapshot"]["rows"][0]["quantity"]["status"], "COMPUTED_VECTOR_2D")
            self.assertEqual(pos_st["snapshot"]["convergence_study_provenance"]["status"], "STABLE_WITHIN_STUDY_TOLERANCE")
            self.assertIsNotNone(pos_st["lastDrawn2DContours"])
            saved_rects = pos_st["lastDrawn2DContours"]["canvas_rects"]
            self.assertGreater(page.evaluate(count_amber_bottom_js, saved_rects), 15)
            self.assertIn("STABLE_WITHIN_STUDY_TOLERANCE", page.locator("#v2-study-status-badge").inner_text())

            # Adversarial HTTP-200 computed-study mutations (all 7 required classes + exact Review #6083919717 counterexample)
            adversarial_cases = [
                ("review_counterexample_string_n_empty_sens", lambda p: (
                    p["force_study"].update({"rows": [{"n": "41"}], "derived_sensitivity": {}})
                )),
                ("string_valued_mesh_level", lambda p: p["force_study"]["rows"][0].update({"n": "41"})),
                ("missing_study_row_force_component", lambda p: p["force_study"]["rows"][1].pop("left_electrode_fx_n_per_m")),
                ("invalid_numeric_study_value", lambda p: p["force_study"]["rows"][2].update({"net_residual_magnitude_n_per_m": -0.5})),
                ("missing_sensitivity_units", lambda p: p["force_study"]["derived_sensitivity"].pop("units")),
                ("wrong_sensitivity_units", lambda p: p["force_study"]["derived_sensitivity"].update({"units": "N"})),
                ("missing_sensitivity_metric", lambda p: p["force_study"]["derived_sensitivity"].pop("max_component_last_step_diff_n_per_m")),
                ("contradicted_convergence_flag", lambda p: p["force_study"]["derived_sensitivity"].update({"is_converged_to_tolerance": False})),
            ]

            for label, mut in adversarial_cases:
                st = inject_study_http_200(mut)
                self.assertGreater(len(st["lastValidationErrors"]), 0, f"Expected validation error for {label}")
                self.assertEqual(st["snapshot"]["rows"][0]["quantity"]["status"], "UNAVAILABLE_SOLVER_ERROR", label)
                self.assertEqual(st["snapshot"]["rows"][0]["quantity"]["native_v1_code"], "V2_SCHEMA_VALIDATION_FAILED", label)
                self.assertIsNone(st["snapshot"]["rows"][0]["quantity"]["value"], label)
                self.assertIsNone(st["snapshot"]["convergence_study_provenance"], label)
                self.assertIsNone(st["lastDrawn2DContours"], label)
                self.assertEqual(page.evaluate(count_amber_bottom_js, saved_rects), 0, f"Stale contour strokes drawn for {label}")
                self.assertTrue(page.locator("#v2-study-provenance-card").is_hidden(), f"Study card must not render valid status for {label}")

            # Re-verify positive control recovers cleanly after adversarial injections
            pos_after = inject_study_http_200(None)
            self.assertEqual(pos_after["lastValidationErrors"], [])
            self.assertEqual(pos_after["snapshot"]["convergence_study_provenance"]["status"], "STABLE_WITHIN_STUDY_TOLERANCE")
            self.assertIsNotNone(pos_after["lastDrawn2DContours"])
            self.assertEqual(errors, [])
        finally:
            ctx.close()

    # =========================================================================
    # Slice V2-B Playwright End-to-End, Actual-Worker & Concurrency Tests
    # =========================================================================

    def test_v2b_actual_worker_live_3point_sweep_and_nc_wall_qualification(self):
        """V2-B §7.2.1 & §5: Real end-to-end 3-point live sweep against actual worker + qualified NC-WALL framing."""
        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            page.click("#tab-btn-v2-story")
            self.assertTrue(page.locator("#v2-clearance-sweep-section").is_visible())
            self.assertTrue(page.locator("#v2-sweep-trend-card").is_hidden())

            # Click the real UI button to run the 3-point live sweep (ZERO HTTP mocking)
            page.click("#v2-sweep-btn-run")
            page.wait_for_function(
                "() => window.__v2ForceStoryUI && window.__v2ForceStoryUI.getSweepState().state === 'COMPLETED'",
                timeout=20000,
            )

            sw = page.evaluate("() => window.__v2ForceStoryUI.getSweepState()")
            self.assertEqual(sw["state"], "COMPLETED")
            self.assertTrue(sw["trendSummaryVisible"])
            self.assertFalse(page.evaluate("() => window.__v1SolverUI.hasExternalSweepOwner()"))
            self.assertEqual(len(sw["steps"]), 3)

            mags = []
            for st, exp_w in zip(sw["steps"], (0.08, 0.12, 0.16)):
                self.assertEqual(st["status"], "COMPUTED")
                self.assertAlmostEqual(st["box_width_m"], exp_w, places=6)
                self.assertEqual(st["force_closure_status"], "BALANCED_WITHIN_TOLERANCE")
                self.assertLess(st["residual_norm_n_per_m"], 1e-4)
                mags.append(abs(st["enclosure_fx_n_per_m"]))

            self.assertGreater(mags[0], mags[1])
            self.assertGreater(mags[1], mags[2])
            self.assertAlmostEqual(mags[0], 8.38e-2, delta=5e-3)
            self.assertAlmostEqual(mags[1], 1.96e-2, delta=2e-3)
            self.assertAlmostEqual(mags[2], 8.43e-3, delta=1e-3)

            # Verify qualified case-specific 2D trend text (never universal monotonicity or 3D uN conflation)
            trend_text = page.locator("#v2-sweep-trend-card").inner_text()
            self.assertTrue(page.locator("#v2-sweep-trend-card").is_visible())
            self.assertIn("Case-Specific 2D Enclosure Reaction Trend (N/m)", trend_text)
            self.assertIn("does NOT establish universal monotonicity", trend_text)
            self.assertIn("NEVER equated to 3D micro-Newton torsion-balance measurements", trend_text)
            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_v2b_actual_worker_bidirectional_contention_and_real_429_recovery(self):
        """V2-B §7.2.1 (V2-SPEC-R2-M2): Actual-worker V2->V1 preemption AND V1->V2 sweep hitting REAL server HTTP 429."""
        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        mgr = self.live_server.worker_manager
        orig_recv = mgr._recv_frame_before
        gate_state = {"armed": False, "entered": threading.Event(), "release": threading.Event()}

        def gated_recv(handle, deadline, max_bytes=None):
            res = orig_recv(handle, deadline, max_bytes=max_bytes) if max_bytes is not None else orig_recv(handle, deadline)
            if gate_state["armed"]:
                gate_state["armed"] = False
                gate_state["entered"].set()
                # Hold real worker compute slot briefly until real HTTP 429 is observed (bounded <= 1.0s)
                gate_state["release"].wait(timeout=1.0)
            return res

        mgr._recv_frame_before = gated_recv
        try:
            page.click("#tab-btn-v2-story")

            # Warm up worker once so subprocess spawn is complete
            page.evaluate("() => window.__v1SolverUI.setMode('parallel_plate_1d')")
            self._wait_solve_state(page, "ready")

            # --- Part A: REAL V2 -> V1 preemption recovery against actual worker _compute_in_progress ---
            resp_statuses_a: list[int] = []

            def on_resp_a(resp):
                if "/api/v1/solve" in resp.url:
                    resp_statuses_a.append(resp.status)
                    if resp.status == 429:
                        gate_state["release"].set()

            page.on("response", on_resp_a)
            gate_state["entered"].clear()
            gate_state["release"].clear()
            gate_state["armed"] = True

            # Start real live 3-point sweep (step 1 = n=101 Laplace solve inside real child worker)
            page.evaluate("() => window.__v2ForceStoryUI.runLiveClearanceSweep()")
            self.assertTrue(gate_state["entered"].wait(timeout=8.0), "Real worker never entered _compute_in_progress during live sweep")

            # Preempt active live sweep with a real V1 2D mode request while real worker holds compute slot!
            page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")

            # Wait for V1's bounded post-preemption 429 retry to recover once the real worker releases slot
            self._wait_solve_state(page, "ready", timeout_ms=15000)
            page.remove_listener("response", on_resp_a)

            # Verify REAL server HTTP 429 occurred AND recovered cleanly with REAL HTTP 200 (zero HTTP mocks!)
            self.assertIn(429, resp_statuses_a, f"Expected real server 429 contention during V2->V1 preemption, got {resp_statuses_a}")
            self.assertIn(200, resp_statuses_a, f"Expected real server 200 recovery after 429, got {resp_statuses_a}")

            sw_after_a = page.evaluate("() => window.__v2ForceStoryUI.getSweepState()")
            snap_after_a = page.evaluate("() => window.__v2ForceStoryUI.getSnapshot()")
            self.assertEqual(sw_after_a["state"], "CANCELLED")
            self.assertFalse(sw_after_a["trendSummaryVisible"])
            self.assertEqual(snap_after_a["context_id"], "grounded_box_2d")
            self.assertEqual(snap_after_a["rows"][0]["quantity"]["status"], "COMPUTED_VECTOR_2D")

            # --- Part B: REAL V1 -> V2 sweep recovery after preempting an in-flight V1 /api/v1/study ---
            resp_statuses_b: list[int] = []

            def on_resp_b(resp):
                if "/api/v1/solve" in resp.url:
                    resp_statuses_b.append(resp.status)
                    if resp.status == 429:
                        gate_state["release"].set()

            page.on("response", on_resp_b)
            gate_state["entered"].clear()
            gate_state["release"].clear()
            gate_state["armed"] = True

            # Trigger a real V1 multi-grid convergence study via DOM button click
            page.evaluate("() => document.getElementById('v1-2d-btn-study').click()")
            self.assertTrue(gate_state["entered"].wait(timeout=8.0), "Real worker never entered _compute_in_progress during V1 study")

            # Immediately launch live V2 sweep while real worker still holds compute slot -> real 429 -> backoff -> COMPLETED!
            page.evaluate("() => window.__v2ForceStoryUI.runLiveClearanceSweep()")
            page.wait_for_function(
                "() => window.__v2ForceStoryUI && window.__v2ForceStoryUI.getSweepState().state === 'COMPLETED'",
                timeout=20000,
            )
            page.remove_listener("response", on_resp_b)

            self.assertIn(429, resp_statuses_b, f"Expected real server 429 contention during V1->V2 sweep, got {resp_statuses_b}")
            self.assertGreaterEqual(resp_statuses_b.count(200), 3)
            self.assertEqual(errors, [])
        finally:
            gate_state["release"].set()
            mgr._recv_frame_before = orig_recv
            ctx.close()

    def test_v2b_sweep_adversarial_429_exhaustion_503_zero_retry_and_payload_fail_closed(self):
        """V2-B §7.2.1: Exhausted 429 -> PARTIAL_ABORTED_BUSY, 503 -> 0 retries PARTIAL_ABORTED_POISONED, malformed/withheld 200 -> fail closed."""
        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            page.click("#tab-btn-v2-story")

            # Precompute a genuine verified 80 mm step-1 payload from real adapter for step 1 success
            step1_req = {
                "request_id": 1,
                "mode": "grounded_box_2d",
                "parameters": {
                    "n": 101,
                    "box_width_m": 0.08,
                    "left_electrode": {"center_x_m": -0.015, "center_y_m": 0.0, "radius_m": 0.007, "voltage_v": -20000.0},
                    "right_electrode": {"center_x_m": 0.015, "center_y_m": 0.0, "radius_m": 0.007, "voltage_v": 0.0},
                },
                "probe_xy_m": [0.0, 0.0],
                "include_convergence_study": False,
            }
            _, step1_real = adapter.solve_normalized_request(adapter.validate_and_normalize_request("/api/v1/solve", step1_req))

            # --- Case 1: Step 1 succeeds (200), Step 2 hits sustained 429 -> bounded 3 retries -> PARTIAL_ABORTED_BUSY ---
            step2_429_hits = {"count": 0}

            def route_step2_429(route):
                post = json.loads(route.request.post_data or "{}")
                w = post["parameters"]["box_width_m"]
                if abs(w - 0.08) < 1e-9:
                    resp = json.loads(json.dumps(step1_real))
                    resp["request_id"] = post["request_id"]
                    route.fulfill(status=200, content_type="application/json", body=json.dumps(resp))
                else:
                    step2_429_hits["count"] += 1
                    route.fulfill(
                        status=429,
                        content_type="application/json",
                        body=json.dumps({"error": {"code": "WORKER_BUSY", "message": "Busy"}, "request_id": post["request_id"]}),
                    )

            page.route("**/api/v1/solve", route_step2_429)
            page.click("#v2-sweep-btn-run")
            page.wait_for_function(
                "() => window.__v2ForceStoryUI.getSweepState().state === 'PARTIAL_ABORTED_BUSY'",
                timeout=10000,
            )
            page.unroute("**/api/v1/solve", route_step2_429)

            sw_busy = page.evaluate("() => window.__v2ForceStoryUI.getSweepState()")
            # Initial attempt + up to 3 bounded retries = 4 hits (or fewer if 2000ms deadline reached)
            self.assertGreaterEqual(step2_429_hits["count"], 2)
            self.assertLessEqual(step2_429_hits["count"], 4)
            self.assertEqual(sw_busy["steps"][0]["status"], "COMPUTED")
            self.assertEqual(sw_busy["steps"][1]["status"], "NOT_RUN_SWEEP_TERMINATED")
            self.assertIsNone(sw_busy["steps"][1]["value"])
            self.assertEqual(sw_busy["steps"][2]["status"], "NOT_RUN_SWEEP_TERMINATED")
            self.assertIsNone(sw_busy["steps"][2]["value"])
            self.assertFalse(sw_busy["trendSummaryVisible"])
            self.assertTrue(page.locator("#v2-sweep-trend-card").is_hidden())
            self.assertIn("PARTIAL SWEEP — INCOMPLETE", page.locator("#v2-sweep-status-banner").inner_text())

            # --- Case 2: Step 1 succeeds (200), Step 2 hits 503 WORKER_UNAVAILABLE_POISONED -> 0 retries! ---
            step2_503_hits = {"count": 0}

            def route_step2_503(route):
                post = json.loads(route.request.post_data or "{}")
                w = post["parameters"]["box_width_m"]
                if abs(w - 0.08) < 1e-9:
                    resp = json.loads(json.dumps(step1_real))
                    resp["request_id"] = post["request_id"]
                    route.fulfill(status=200, content_type="application/json", body=json.dumps(resp))
                else:
                    step2_503_hits["count"] += 1
                    route.fulfill(
                        status=503,
                        content_type="application/json",
                        body=json.dumps({"error": {"code": "WORKER_UNAVAILABLE_POISONED", "message": "Poisoned"}, "request_id": post["request_id"]}),
                    )

            page.route("**/api/v1/solve", route_step2_503)
            page.click("#v2-sweep-btn-run")
            page.wait_for_function(
                "() => window.__v2ForceStoryUI.getSweepState().state === 'PARTIAL_ABORTED_POISONED'",
                timeout=8000,
            )
            page.wait_for_timeout(350)
            page.unroute("**/api/v1/solve", route_step2_503)

            self.assertEqual(step2_503_hits["count"], 1, "HTTP 503 must perform strictly 0 retries")
            sw_503 = page.evaluate("() => window.__v2ForceStoryUI.getSweepState()")
            self.assertFalse(sw_503["trendSummaryVisible"])
            self.assertEqual(sw_503["steps"][1]["status"], "NOT_RUN_SWEEP_TERMINATED")
            self.assertIsNone(sw_503["steps"][1]["value"])

            # --- Case 3: Malformed HTTP 200 sweep payload (wrong units) AND withheld primary force budget fail closed ---
            for bad_label, mutator in (
                ("wrong_units", lambda r: r["force_budget"].update({"units": "N"})),
                ("withheld_primary", lambda r: r.update({"force_budget": None, "force_budget_status": "WITHHELD_INVALID_CONTOUR_TOPOLOGY", "force_budget_diagnostic": "Contour touched mask"})),
            ):
                def route_bad_200(route):
                    post = json.loads(route.request.post_data or "{}")
                    resp = json.loads(json.dumps(step1_real))
                    resp["request_id"] = post["request_id"]
                    mutator(resp)
                    route.fulfill(status=200, content_type="application/json", body=json.dumps(resp))

                page.route("**/api/v1/solve", route_bad_200)
                page.click("#v2-sweep-btn-run")
                page.wait_for_function(
                    "() => window.__v2ForceStoryUI.getSweepState().state === 'PARTIAL_ABORTED_ERROR'",
                    timeout=8000,
                )
                page.unroute("**/api/v1/solve", route_bad_200)

                sw_bad = page.evaluate("() => window.__v2ForceStoryUI.getSweepState()")
                self.assertFalse(sw_bad["trendSummaryVisible"], bad_label)
                self.assertEqual(sw_bad["steps"][0]["status"], "NOT_RUN_SWEEP_TERMINATED", bad_label)
                self.assertIsNone(sw_bad["steps"][0]["value"], bad_label)

            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_v2b_v1_post_preemption_supersede_503_normal429_and_late_deadline_timers(self):
        """V2-B §7.2.1: Normal non-sweep V1 429 (0 retries), post-preempt 503 (0 retries), superseding intent cancel, & late-timer deadline fail-closed."""
        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            # --- Case A: Normal non-sweep V1 429 MUST fail immediately with 0 retries (PR #28 preservation) ---
            normal_429_hits = {"count": 0}

            def route_normal_429(route):
                normal_429_hits["count"] += 1
                post = json.loads(route.request.post_data or "{}")
                route.fulfill(
                    status=429,
                    content_type="application/json",
                    body=json.dumps({"error": {"code": "WORKER_BUSY", "message": "Busy"}, "request_id": post.get("request_id")}),
                )

            page.route("**/api/v1/solve", route_normal_429)
            page.evaluate("() => window.__v1SolverUI.setMode('grounded_box_2d')")
            self._wait_solve_state(page, "error")
            page.wait_for_timeout(400)
            page.unroute("**/api/v1/solve", route_normal_429)
            self.assertEqual(normal_429_hits["count"], 1, "Normal non-sweep V1 429 must have strictly 0 retries")
            self.assertEqual(page.evaluate("() => window.__v1SolverUI.getState().lastError.code"), "WORKER_BUSY")

            # --- Case B: V1 post-preemption 503 -> 0 retries immediate fail-closed ---
            preempt_503_hits = {"count": 0}
            held_b = []

            def route_sweep_hang_then_503(route):
                post = json.loads(route.request.post_data or "{}")
                if post.get("mode") == "grounded_box_2d":
                    # Hold sweep step 1 genuinely in flight (never sleep inside Playwright sync route handler!)
                    held_b.append(route)
                else:
                    preempt_503_hits["count"] += 1
                    route.fulfill(
                        status=503,
                        content_type="application/json",
                        body=json.dumps({"error": {"code": "WORKER_UNAVAILABLE_POISONED", "message": "Poisoned"}, "request_id": post.get("request_id")}),
                    )

            page.route("**/api/v1/solve", route_sweep_hang_then_503)
            page.evaluate("() => window.__v2ForceStoryUI.runLiveClearanceSweep()")
            page.wait_for_timeout(60)
            self.assertEqual(len(held_b), 1, "Sweep step 1 must be genuinely in flight before preemption")
            page.evaluate("() => window.__v1SolverUI.setMode('parallel_plate_1d')")
            self._wait_solve_state(page, "error")
            page.wait_for_timeout(350)
            page.unroute("**/api/v1/solve", route_sweep_hang_then_503)
            for r in held_b:
                try:
                    r.abort()
                except Exception:
                    pass
            self.assertEqual(preempt_503_hits["count"], 1, "Post-preemption V1 503 must perform strictly 0 retries")
            self.assertEqual(page.evaluate("() => window.__v1SolverUI.getState().lastError.code"), "WORKER_UNAVAILABLE_POISONED")

            # --- Case C: Superseding newer V1 intent (Chapter 5 wave toggle) during V1 post-preempt retry backoff ---
            sup_hits = {"v1_hits": 0}
            held_c = []

            def route_sweep_then_429_supersede(route):
                post = json.loads(route.request.post_data or "{}")
                if post.get("mode") == "grounded_box_2d":
                    held_c.append(route)
                else:
                    sup_hits["v1_hits"] += 1
                    route.fulfill(
                        status=429,
                        content_type="application/json",
                        body=json.dumps({"error": {"code": "WORKER_BUSY", "message": "Busy"}, "request_id": post.get("request_id")}),
                    )

            page.route("**/api/v1/solve", route_sweep_then_429_supersede)
            page.evaluate("() => window.__v2ForceStoryUI.runLiveClearanceSweep()")
            page.wait_for_timeout(60)
            self.assertEqual(len(held_c), 1)
            page.evaluate("() => window.__v1SolverUI.setMode('parallel_plate_1d')")
            # Wait for first 429 to arm the 250 ms retry timer
            page.wait_for_function("() => window.__v1SolverUI.hasPendingRetryTimer() === true", timeout=5000)
            # Supersede via Chapter 5 scalar-wave contrast toggle -> synchronously cancels retry timer!
            page.evaluate("() => window.__explorer.toggleScalarWaveContrast(true)")
            self.assertFalse(page.evaluate("() => window.__v1SolverUI.hasPendingRetryTimer()"))
            hits_at_cancel = sup_hits["v1_hits"]
            page.wait_for_timeout(450)
            page.unroute("**/api/v1/solve", route_sweep_then_429_supersede)
            for r in held_c:
                try:
                    r.abort()
                except Exception:
                    pass
            self.assertEqual(sup_hits["v1_hits"], hits_at_cancel, "Superseded V1 retry timer must dispatch 0 extra fetches")
            page.evaluate("() => window.__explorer.toggleScalarWaveContrast(false)")

            # --- Case D: Late timer execution past 2000 ms hard deadline fails closed WITHOUT firing late fetch ---
            late_hits = {"v1_hits": 0, "sweep_hits": 0}
            held_d = []
            mode_d = {"phase": "v1_late"}

            def route_late_deadline(route):
                post = json.loads(route.request.post_data or "{}")
                if post.get("mode") == "parallel_plate_1d":
                    late_hits["v1_hits"] += 1
                    route.fulfill(
                        status=429,
                        content_type="application/json",
                        body=json.dumps({"error": {"code": "WORKER_BUSY", "message": "Busy"}, "request_id": post.get("request_id")}),
                    )
                else:
                    late_hits["sweep_hits"] += 1
                    if mode_d["phase"] == "v1_late":
                        held_d.append(route)
                    else:
                        route.fulfill(
                            status=429,
                            content_type="application/json",
                            body=json.dumps({"error": {"code": "WORKER_BUSY", "message": "Busy"}, "request_id": post.get("request_id")}),
                        )

            # Instrument Date.now() offset hook so we can simulate event-loop timer stall past 2000 ms
            page.evaluate(
                """() => {
                  window.__origDateNow = Date.now;
                  window.__clockOffsetMs = 0;
                  Date.now = () => window.__origDateNow() + window.__clockOffsetMs;
                }"""
            )
            page.route("**/api/v1/solve", route_late_deadline)

            # Subcase D1: V1 post-preempt timer fires late past 2000 ms deadline
            page.evaluate("() => window.__v2ForceStoryUI.runLiveClearanceSweep()")
            page.wait_for_timeout(60)
            self.assertEqual(len(held_d), 1)
            page.evaluate("() => window.__v1SolverUI.setMode('parallel_plate_1d')")
            page.wait_for_function("() => window.__v1SolverUI.hasPendingRetryTimer() === true", timeout=5000)
            hits_before_late_v1 = late_hits["v1_hits"]
            page.evaluate("() => { window.__clockOffsetMs += 2500; }")
            self._wait_solve_state(page, "error", timeout_ms=5000)
            self.assertEqual(late_hits["v1_hits"], hits_before_late_v1, "Late V1 timer past 2000 ms deadline must NOT fire late fetch")
            self.assertEqual(page.evaluate("() => window.__v1SolverUI.getState().lastError.code"), "HTTP_429_RETRY_EXHAUSTED")

            # Subcase D2: V2 sweep timer fires late past 2000 ms deadline
            mode_d["phase"] = "sweep_late"
            page.evaluate("() => { window.__clockOffsetMs = 0; }")
            page.evaluate("() => window.__v2ForceStoryUI.runLiveClearanceSweep()")
            page.wait_for_timeout(60)
            hits_before_late_sw = late_hits["sweep_hits"]
            page.evaluate("() => { window.__clockOffsetMs += 2500; }")
            page.wait_for_function(
                "() => window.__v2ForceStoryUI.getSweepState().state === 'PARTIAL_ABORTED_BUSY'",
                timeout=5000,
            )
            self.assertEqual(late_hits["sweep_hits"], hits_before_late_sw, "Late sweep timer past 2000 ms deadline must NOT fire late fetch")

            page.unroute("**/api/v1/solve", route_late_deadline)
            for r in held_d:
                try:
                    r.abort()
                except Exception:
                    pass
            page.evaluate("() => { if (window.__origDateNow) Date.now = window.__origDateNow; }")
            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_v2b_mid_sweep_preemption_stale_token_transport_offline_and_static_fallback(self):
        """V2-B §7.2.1: Stale endExternalSweepCoordination(oldToken) isolation, direct offline switch, wave preemption, & static HTTP fallback."""
        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            page.click("#tab-btn-v2-story")

            # --- Case 1: Rapid sweep cancel & restart + stale oldToken cannot release newer sweep ownership ---
            token_check = page.evaluate(
                """() => {
                  const t1 = window.__v1SolverUI.beginExternalSweepCoordination(() => false);
                  const t2 = window.__v1SolverUI.beginExternalSweepCoordination(() => false);
                  const staleRelease = window.__v1SolverUI.endExternalSweepCoordination(t1);
                  const stillOwnedAfterStale = window.__v1SolverUI.hasExternalSweepOwner();
                  const currentRelease = window.__v1SolverUI.endExternalSweepCoordination(t2);
                  const ownedAfterCurrent = window.__v1SolverUI.hasExternalSweepOwner();
                  return { t1, t2, staleRelease, stillOwnedAfterStale, currentRelease, ownedAfterCurrent };
                }"""
            )
            self.assertNotEqual(token_check["t1"], token_check["t2"])
            self.assertFalse(token_check["staleRelease"])
            self.assertTrue(token_check["stillOwnedAfterStale"])
            self.assertTrue(token_check["currentRelease"])
            self.assertFalse(token_check["ownedAfterCurrent"])

            # --- Case 2: Mid-sweep direct setTransportMode("offline") -> immediate abort, 0 stray fetches, offline B2 comparison ---
            offline_hits = {"count": 0}
            held_off = []

            def route_slow_sweep(route):
                offline_hits["count"] += 1
                held_off.append(route)

            page.route("**/api/v1/solve", route_slow_sweep)
            page.evaluate("() => window.__v2ForceStoryUI.runLiveClearanceSweep()")
            page.wait_for_timeout(60)
            self.assertEqual(len(held_off), 1)
            page.evaluate("() => window.__v1SolverUI.setTransportMode('offline')")
            hits_after_offline = offline_hits["count"]
            page.wait_for_timeout(300)
            page.unroute("**/api/v1/solve", route_slow_sweep)
            for r in held_off:
                try:
                    r.abort()
                except Exception:
                    pass

            self.assertEqual(offline_hits["count"], hits_after_offline, "Zero stray sweep fetches allowed after direct offline switch")
            self.assertEqual(page.evaluate("() => window.__v2ForceStoryUI.getSweepState().state"), "CANCELLED")
            self.assertTrue(page.locator("#v2-sweep-btn-run").is_disabled())
            self.assertTrue(page.locator("#v2-sweep-offline-card").is_visible())
            off_text = page.locator("#v2-sweep-offline-card").inner_text()
            self.assertIn("SOLVER BRIDGE OFFLINE", off_text)
            self.assertIn("asymmetric_hv_80mm_bench", off_text.lower())
            self.assertIn("bipolar_hv_80mm_bench", off_text.lower())

            # --- Case 2B: Mid-sweep Chapter 5 scalar-wave toggle -> synchronous cancel, 0 stray fetches past 260 ms, delayed 200 discarded ---
            page.evaluate("() => window.__v1SolverUI.setTransportMode('live')")
            wave_hits = {"count": 0}
            held_wave = []

            def route_wave_preempt(route):
                wave_hits["count"] += 1
                held_wave.append(route)

            page.route("**/api/v1/solve", route_wave_preempt)
            page.evaluate("() => window.__v2ForceStoryUI.runLiveClearanceSweep()")
            page.wait_for_timeout(60)
            self.assertEqual(len(held_wave), 1)
            page.evaluate("() => window.__explorer.toggleScalarWaveContrast(true)")
            hits_at_wave = wave_hits["count"]
            self.assertEqual(page.evaluate("() => window.__v2ForceStoryUI.getSweepState().state"), "CANCELLED")
            self.assertTrue(page.locator("#v2-story-main-content").is_hidden())
            self.assertTrue(page.locator("#v2-wave-isolation-panel").is_visible())
            page.wait_for_timeout(280)
            self.assertEqual(wave_hits["count"], hits_at_wave, "Zero stray sweep fetches allowed past 260 ms during Chapter 5 wave mode")
            page.unroute("**/api/v1/solve", route_wave_preempt)
            for r in held_wave:
                try:
                    r.abort()
                except Exception:
                    pass
            page.evaluate("() => window.__explorer.toggleScalarWaveContrast(false)")

            # --- Case 3: Static HTTP server (501 HTML) auto-falls back cleanly to offline preset comparison ---
            ctx_static, page_static, errors_static = self._open_page(f"http://127.0.0.1:{self.static_port}/index.html")
            try:
                page_static.click("#tab-btn-v2-story")
                page_static.click("#v2-sweep-btn-run")
                page_static.wait_for_function(
                    "() => window.__v1SolverUI.getState().transportMode === 'offline'",
                    timeout=6000,
                )
                self.assertTrue(page_static.locator("#v2-sweep-btn-run").is_disabled())
                self.assertTrue(page_static.locator("#v2-sweep-offline-card").is_visible())
                self.assertTrue(page_static.locator("#v2-sweep-trend-card").is_hidden())
                self.assertEqual(errors_static, [])
            finally:
                ctx_static.close()

            # --- Case 4: file:// serverless offline mode locks live sweep & renders bundled B2 comparison ---
            file_url = (REPO_ROOT / "explorer" / "index.html").resolve().as_uri()
            ctx_file, page_file, errors_file = self._open_page(file_url)
            try:
                page_file.click("#tab-btn-v2-story")
                self.assertEqual(page_file.evaluate("() => window.__v1SolverUI.getState().transportMode"), "offline")
                self.assertTrue(page_file.locator("#v2-sweep-btn-run").is_disabled())
                self.assertTrue(page_file.locator("#v2-sweep-offline-card").is_visible())
                self.assertTrue(page_file.locator("#v2-sweep-trend-card").is_hidden())
                self.assertIn("SOLVER BRIDGE OFFLINE", page_file.locator("#v2-sweep-offline-card").inner_text())
                self.assertEqual(errors_file, [])
            finally:
                ctx_file.close()

            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_v2b_comparators_ui_null_control_keyboard_and_responsive_layout(self):
        """V2-B §4, §5, §7.4: All 4 comparators, vacuum OUT_OF_MODEL_VALIDITY_REGIME, 6-control keyboard lab, & mobile overflow <= 1 px."""
        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url, viewport={"width": 1280, "height": 860})
        try:
            page.click("#tab-btn-v2-story")

            # 1. Verify initial atmospheric H2-ION + H2-WIRE + REF-PHOTON + REF-ION-EXHAUST
            comp_init = page.evaluate("() => window.__v2ForceStoryUI.getComparatorResults()")
            self.assertEqual(comp_init["h2_ion"]["status"], "CONDITIONAL_ESTIMATE")
            self.assertAlmostEqual(comp_init["h2_ion"]["value_n"], (50e-6 * 20e-3) / 2.0e-4, places=12)
            self.assertEqual(comp_init["h2_wire"]["status"], "CONDITIONAL_ESTIMATE")
            self.assertEqual(comp_init["ref_photon"]["status"], "CONDITIONAL_ESTIMATE")
            self.assertEqual(comp_init["ref_ion_exhaust"]["status"], "CONDITIONAL_ESTIMATE")

            # 2. Switch H2-ION to rarefied_or_high_vacuum -> OUT_OF_MODEL_VALIDITY_REGIME (value: null, NEVER 0.0 N)
            page.select_option("#v2-comp-ion-regime", "rarefied_or_high_vacuum")
            comp_vac = page.evaluate("() => window.__v2ForceStoryUI.getComparatorResults()")
            self.assertEqual(comp_vac["h2_ion"]["status"], "OUT_OF_MODEL_VALIDITY_REGIME")
            self.assertIsNone(comp_vac["h2_ion"]["value"])
            self.assertEqual(comp_vac["h2_ion"]["reason_code"], "COLLISIONAL_DRIFT_INVALID_IN_VACUUM")
            ion_out_txt = page.locator("#v2-comp-ion-output").inner_text()
            self.assertIn("OUT_OF_MODEL_VALIDITY_REGIME", ion_out_txt)
            self.assertIn("COLLISIONAL_DRIFT_INVALID_IN_VACUUM", ion_out_txt)

            # 3. Switch back to atmospheric & set zero current/power -> exact 0.0 N
            page.select_option("#v2-comp-ion-regime", "atmospheric_1atm_collisional")
            page.evaluate(
                """() => {
                  for (const id of ['v2-comp-ion-current', 'v2-comp-wire-current', 'v2-comp-photon-power', 'v2-comp-exhaust-current']) {
                    const el = document.getElementById(id);
                    el.value = '0';
                    el.dispatchEvent(new Event('input', { bubbles: true }));
                  }
                }"""
            )
            comp_zero = page.evaluate("() => window.__v2ForceStoryUI.getComparatorResults()")
            for k in ("h2_ion", "h2_wire", "ref_photon", "ref_ion_exhaust"):
                self.assertEqual(comp_zero[k]["status"], "CONDITIONAL_ESTIMATE")
                self.assertEqual(comp_zero[k]["value_n"], 0.0)

            # Experimental null reference & UNKNOWN_UNMODELED disclosures present
            self.assertIn("Tajmar & Schreiber (2020)", page.locator("#v2-comp-exp-ref").inner_text())
            self.assertIn("UNKNOWN_UNMODELED", page.locator("#v2-comp-h2-wire").inner_text())

            # 4. Keyboard navigation across all 6 Null-Control Lab tabs (ArrowRight, ArrowLeft, End, Home)
            nc_state0 = page.evaluate("() => window.__v2ForceStoryUI.getNullControlState()")
            self.assertEqual(nc_state0["controlIds"], ["NC-VAC", "NC-POL", "NC-FLIP", "NC-WALL", "NC-DUMMY", "NC-ISO"])
            self.assertEqual(nc_state0["activeId"], "NC-VAC")

            page.focus("#v2-nc-tab-NC-VAC")
            page.keyboard.press("ArrowRight")
            self.assertEqual(page.evaluate("() => window.__v2ForceStoryUI.getNullControlState().activeId"), "NC-POL")
            page.keyboard.press("ArrowRight")
            page.keyboard.press("ArrowRight")
            self.assertEqual(page.evaluate("() => window.__v2ForceStoryUI.getNullControlState().activeId"), "NC-WALL")
            nc_wall_txt = page.locator("#v2-nc-tabpanel").inner_text()
            self.assertIn("NOT a universal monotonicity theorem", nc_wall_txt)
            self.assertIn("NEVER equated to 3D uN", nc_wall_txt)
            self.assertIn("consistent with, not uniquely diagnostic of", nc_wall_txt)
            self.assertIn("sigma_F", nc_wall_txt)
            page.keyboard.press("End")
            self.assertEqual(page.evaluate("() => window.__v2ForceStoryUI.getNullControlState().activeId"), "NC-ISO")
            page.keyboard.press("Home")
            self.assertEqual(page.evaluate("() => window.__v2ForceStoryUI.getNullControlState().activeId"), "NC-VAC")
            page.keyboard.press("ArrowLeft")
            self.assertEqual(page.evaluate("() => window.__v2ForceStoryUI.getNullControlState().activeId"), "NC-ISO")

            # V2B-R1-F1: Verify ALL 6 rendered null-control panels display §5 fields & zero overclaiming verbs
            overclaim_pat = re.compile(r"\b(?:proves?|proved|proving|confirms?|confirmed|confirming)\b", re.IGNORECASE)
            for nc_id in ("NC-VAC", "NC-POL", "NC-FLIP", "NC-WALL", "NC-DUMMY", "NC-ISO"):
                page.evaluate("(id) => window.__v2ForceStoryUI.selectNullControl(id)", nc_id)
                panel_txt = page.locator("#v2-nc-tabpanel").inner_text()
                for heading in (
                    "Experimental Manipulation",
                    "Observable & SI Units",
                    "H0 Conventional Prediction",
                    "H1 Patent Hypothesis Prediction",
                    "H2 Confounder Signature",
                    "Key Assumptions & Limitations",
                    "Qualified Scientific Interpretation",
                ):
                    self.assertIn(heading, panel_txt, f"{nc_id} missing heading {heading!r}")
                self.assertIn("uN", panel_txt, f"{nc_id} missing SI unit uN")
                self.assertIn("sigma_F", panel_txt, f"{nc_id} missing uncertainty +/- sigma_F")
                self.assertIsNone(overclaim_pat.search(panel_txt), f"{nc_id} rendered overclaiming verb in: {panel_txt}")

            # 5. Desktop & Mobile responsive overflow check (<= 1 px) and zero raw LaTeX
            for vp in ({"width": 1280, "height": 860}, {"width": 390, "height": 844}, {"width": 375, "height": 812}):
                page.set_viewport_size(vp)
                page.wait_for_timeout(80)
                overflow = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
                self.assertLessEqual(overflow, 1, f"Horizontal overflow {overflow} px at viewport {vp}")

            v2_dom_text = page.locator("#tab-v2-story").inner_text()
            self.assertIsNone(re.search(r"\\(?:frac|nabla|varepsilon|propto|oint|partial)\b", v2_dom_text))
            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_v2b_r1_f2_sweep_unbalanced_200_and_nonmonotonic_trend_fail_closed(self):
        """V2B-R1-F2: Schema-valid unbalanced HTTP 200 (|F_net| >= 1e-4) and balanced nonmonotonic 200s must NOT report verified decay completion."""
        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            page.click("#tab-btn-v2-story")

            # Generate real adapter-backed payloads for 80, 120, 160 mm to clone valid provenance & fingerprints
            real_by_w = {}
            for w in (0.08, 0.12, 0.16):
                req = {
                    "request_id": 1,
                    "mode": "grounded_box_2d",
                    "parameters": {
                        "n": 101,
                        "box_width_m": w,
                        "left_electrode": {"center_x_m": -0.015, "center_y_m": 0.0, "radius_m": 0.007, "voltage_v": -20000.0},
                        "right_electrode": {"center_x_m": 0.015, "center_y_m": 0.0, "radius_m": 0.007, "voltage_v": 0.0},
                    },
                    "probe_xy_m": [0.0, 0.0],
                    "include_convergence_study": False,
                }
                _, real_by_w[w] = adapter.solve_normalized_request(adapter.validate_and_normalize_request("/api/v1/solve", req))

            def make_consistent_200(w_m, req_id, enc_fx, residual_fx):
                """Return a schema-valid, mathematically self-consistent HTTP 200 response with exact chosen enc_fx and residual_fx."""
                base = json.loads(json.dumps(real_by_w[w_m]))
                base["request_id"] = req_id
                fb = base["force_budget"]
                left_fx = 0.10
                right_fx = residual_fx - left_fx - enc_fx
                fb["left_electrode_fx_n_per_m"] = left_fx
                fb["left_electrode_fy_n_per_m"] = 0.0
                fb["right_electrode_fx_n_per_m"] = right_fx
                fb["right_electrode_fy_n_per_m"] = 0.0
                fb["enclosure_reaction_fx_n_per_m"] = enc_fx
                fb["enclosure_reaction_fy_n_per_m"] = 0.0
                fb["net_electrostatic_force_fx_n_per_m"] = residual_fx
                fb["net_electrostatic_force_fy_n_per_m"] = 0.0
                norm = abs(residual_fx)
                fb["net_electrostatic_force_norm_n_per_m"] = norm
                balanced = norm < 1e-4
                fb["tolerance_n_per_m"] = 1e-4
                fb["is_force_balanced_to_tolerance"] = balanced
                fb["force_closure_status"] = "BALANCED_WITHIN_TOLERANCE" if balanced else "UNBALANCED_EXCEEDS_TOLERANCE"
                fb["relative_closure_residual"] = norm / max(abs(left_fx), abs(right_fx), abs(enc_fx), 1e-12)
                return base

            # --- Subcase A: Step 1 balanced, Step 2 schema-valid UNBALANCED (|F_net| = 2.5e-4 >= 1e-4) ---
            dispatched_a = []

            def route_unbalanced_step2(route):
                post = json.loads(route.request.post_data or "{}")
                w = round(post["parameters"]["box_width_m"], 3)
                dispatched_a.append(w)
                if w == 0.08:
                    payload = make_consistent_200(0.08, post["request_id"], 8.38e-2, 2.0e-5)
                else:
                    payload = make_consistent_200(w, post["request_id"], 1.96e-2, 2.5e-4)
                route.fulfill(status=200, content_type="application/json", body=json.dumps(payload))

            page.route("**/api/v1/solve", route_unbalanced_step2)
            page.click("#v2-sweep-btn-run")
            page.wait_for_function(
                "() => window.__v2ForceStoryUI.getSweepState().state === 'PARTIAL_ABORTED_UNBALANCED'",
                timeout=8000,
            )
            page.unroute("**/api/v1/solve", route_unbalanced_step2)

            sw_a = page.evaluate("() => window.__v2ForceStoryUI.getSweepState()")
            self.assertEqual(dispatched_a, [0.08, 0.12], "Step 3 must not run after unbalanced Step 2 failure")
            self.assertEqual(sw_a["state"], "PARTIAL_ABORTED_UNBALANCED")
            self.assertFalse(sw_a["trendSummaryVisible"])
            self.assertTrue(page.locator("#v2-sweep-trend-card").is_hidden())
            self.assertEqual(sw_a["steps"][0]["status"], "COMPUTED")
            self.assertEqual(sw_a["steps"][1]["status"], "UNBALANCED_CLOSURE_FAILED")
            self.assertEqual(sw_a["steps"][1]["force_closure_status"], "UNBALANCED_EXCEEDS_TOLERANCE")
            self.assertEqual(sw_a["steps"][2]["status"], "NOT_RUN_SWEEP_TERMINATED")
            self.assertIsNone(sw_a["steps"][2]["value"])
            banner_a = page.locator("#v2-sweep-status-banner").inner_text()
            self.assertIn("PARTIAL SWEEP — INCOMPLETE", banner_a)
            self.assertIn("PARTIAL_ABORTED_UNBALANCED", banner_a)
            self.assertNotIn("COMPLETED —", banner_a)

            # --- Subcase B: All 3 steps schema-valid & balanced (< 1e-4), but NON-MONOTONIC |F_enc,x| (2.0e-2 -> 5.0e-2 -> 3.0e-2) ---
            enc_nonmono = {0.08: 2.0e-2, 0.12: 5.0e-2, 0.16: 3.0e-2}

            def route_nonmonotonic(route):
                post = json.loads(route.request.post_data or "{}")
                w = round(post["parameters"]["box_width_m"], 3)
                payload = make_consistent_200(w, post["request_id"], enc_nonmono[w], 1.5e-5)
                route.fulfill(status=200, content_type="application/json", body=json.dumps(payload))

            page.route("**/api/v1/solve", route_nonmonotonic)
            page.click("#v2-sweep-btn-run")
            page.wait_for_function(
                "() => window.__v2ForceStoryUI.getSweepState().state === 'COMPLETED_ANOMALOUS_NONMONOTONIC'",
                timeout=8000,
            )
            page.unroute("**/api/v1/solve", route_nonmonotonic)

            sw_b = page.evaluate("() => window.__v2ForceStoryUI.getSweepState()")
            self.assertEqual(sw_b["state"], "COMPLETED_ANOMALOUS_NONMONOTONIC")
            self.assertFalse(sw_b["trendSummaryVisible"])
            self.assertTrue(page.locator("#v2-sweep-trend-card").is_hidden())
            banner_b = page.locator("#v2-sweep-status-banner").inner_text()
            self.assertIn("ANOMALOUS / NON-MONOTONIC", banner_b)
            self.assertIn("did NOT decrease monotonically", banner_b)
            self.assertNotIn("decays as walls recede", banner_b)
            self.assertFalse(page.evaluate("() => window.__v1SolverUI.hasExternalSweepOwner()"))
            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_v2b_r1_f3_mid_sweep_static_and_transport_only_fallback_preserves_partial_warning(self):
        """V2B-R1-F3: HTTP 501/405/404 non-JSON and V1_A_TRANSPORT_ONLY after a computed Step 1 preserve PARTIAL SWEEP — INCOMPLETE alongside offline B2 fallback."""
        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            page.click("#tab-btn-v2-story")

            # Genuine verified live Step 1 response from accepted adapter
            step1_req = {
                "request_id": 1,
                "mode": "grounded_box_2d",
                "parameters": {
                    "n": 101,
                    "box_width_m": 0.08,
                    "left_electrode": {"center_x_m": -0.015, "center_y_m": 0.0, "radius_m": 0.007, "voltage_v": -20000.0},
                    "right_electrode": {"center_x_m": 0.015, "center_y_m": 0.0, "radius_m": 0.007, "voltage_v": 0.0},
                },
                "probe_xy_m": [0.0, 0.0],
                "include_convergence_study": False,
            }
            _, step1_real = adapter.solve_normalized_request(adapter.validate_and_normalize_request("/api/v1/solve", step1_req))

            variants = [
                ("static_501", 501, "text/html", "<html><body>501 Unsupported method</body></html>"),
                ("static_405", 405, "text/html", "<html><body>405 Method Not Allowed</body></html>"),
                ("static_404", 404, "text/html", "<html><body>404 Not Found</body></html>"),
                ("transport_only", 200, "application/json", json.dumps({"status": "V1_A_TRANSPORT_ONLY", "request_id": 2})),
            ]

            for label, status_code, ctype, body_text in variants:
                # Reset to live mode before each variant
                page.evaluate("() => window.__v1SolverUI.setTransportMode('live')")
                widths_seen = []

                def route_mid_fallback(route):
                    post = json.loads(route.request.post_data or "{}")
                    w = round(post["parameters"]["box_width_m"], 3)
                    widths_seen.append(w)
                    if w == 0.08:
                        resp = json.loads(json.dumps(step1_real))
                        resp["request_id"] = post["request_id"]
                        route.fulfill(status=200, content_type="application/json", body=json.dumps(resp))
                    else:
                        route.fulfill(status=status_code, content_type=ctype, body=body_text)

                page.route("**/api/v1/solve", route_mid_fallback)
                page.click("#v2-sweep-btn-run")
                page.wait_for_function(
                    "() => window.__v1SolverUI.getState().transportMode === 'offline' && window.__v2ForceStoryUI.getSweepState().state === 'PARTIAL_ABORTED_OFFLINE_FALLBACK'",
                    timeout=8000,
                )
                page.wait_for_timeout(150)
                page.unroute("**/api/v1/solve", route_mid_fallback)

                self.assertEqual(widths_seen, [0.08, 0.12], f"{label}: step 3 must never dispatch after fallback")
                sw = page.evaluate("() => window.__v2ForceStoryUI.getSweepState()")
                self.assertEqual(sw["state"], "PARTIAL_ABORTED_OFFLINE_FALLBACK", label)
                self.assertFalse(sw["trendSummaryVisible"], label)
                self.assertTrue(page.locator("#v2-sweep-trend-card").is_hidden(), label)

                # Step 1 live value preserved; Steps 2 & 3 terminated with null value
                self.assertEqual(sw["steps"][0]["status"], "COMPUTED", label)
                self.assertAlmostEqual(
                    sw["steps"][0]["enclosure_fx_n_per_m"],
                    step1_real["force_budget"]["enclosure_reaction_fx_n_per_m"],
                    places=9,
                )
                self.assertEqual(sw["steps"][1]["status"], "NOT_RUN_SWEEP_TERMINATED", label)
                self.assertIsNone(sw["steps"][1]["value"], label)
                self.assertEqual(sw["steps"][2]["status"], "NOT_RUN_SWEEP_TERMINATED", label)
                self.assertIsNone(sw["steps"][2]["value"], label)

                # Banner MUST preserve BOTH PARTIAL SWEEP — INCOMPLETE AND SOLVER BRIDGE OFFLINE
                banner_txt = page.locator("#v2-sweep-status-banner").inner_text()
                self.assertIn("PARTIAL SWEEP — INCOMPLETE", banner_txt, label)
                self.assertIn("PARTIAL_ABORTED_OFFLINE_FALLBACK", banner_txt, label)
                self.assertIn("SOLVER BRIDGE OFFLINE", banner_txt, label)

                # Table row 1 explicitly distinguishes prior live step from separate bundled B2 offline card
                row1_txt = page.locator("#v2-sweep-tbody tr").nth(0).inner_text()
                self.assertIn("PRIOR LIVE STEP", row1_txt, label)
                self.assertTrue(page.locator("#v2-sweep-offline-card").is_visible(), label)
                off_txt = page.locator("#v2-sweep-offline-card").inner_text()
                self.assertIn("NOT Live Sweep Data", off_txt, label)
                self.assertTrue(page.locator("#v2-sweep-btn-run").is_disabled(), label)

            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_v2b_r2_f1_stale_sweep_a_rejection_preserves_sweep_b_inflight_and_v1_429_recovery(self):
        """V2B-R2-F1: Stale aborted Sweep A rejection after synchronous Sweep B restart must preserve B's in-flight ownership, V1 bounded 429->200 recovery, and 503 0-retry precedence."""
        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            page.click("#tab-btn-v2-story")

            # Genuine verified 1D response from accepted adapter for V1 recovery target
            req_1d = {
                "request_id": 1,
                "mode": "parallel_plate_1d",
                "parameters": {"voltage_v": 1000.0, "gap_m": 0.01, "area_m2": 0.01},
            }
            _, real_1d_resp = adapter.solve_normalized_request(
                adapter.validate_and_normalize_request("/api/v1/solve", req_1d)
            )

            # --- Part 1: Sweep A in-flight -> sync cancel(A) + start(B) -> A abort settles -> V1 preempts B -> 429 -> bounded retry 200 ---
            held_sweep_routes = []
            v1_statuses = []

            def route_stale_a_then_b_then_v1_429_200(route):
                post = json.loads(route.request.post_data or "{}")
                if post.get("mode") == "grounded_box_2d":
                    # Hold both Sweep A and Sweep B fetches genuinely in flight
                    held_sweep_routes.append(route)
                    return
                # Preempting V1 1D request: return 429 on first attempt (Sweep B worker busy), then verified 200 on retry
                if len(v1_statuses) == 0:
                    v1_statuses.append(429)
                    route.fulfill(
                        status=429,
                        content_type="application/json",
                        body=json.dumps({"error": {"code": "WORKER_BUSY", "message": "Sweep B still finishing"}, "request_id": post.get("request_id")}),
                    )
                else:
                    v1_statuses.append(200)
                    resp = json.loads(json.dumps(real_1d_resp))
                    resp["request_id"] = post.get("request_id")
                    route.fulfill(status=200, content_type="application/json", body=json.dumps(resp))

            page.route("**/api/v1/solve", route_stale_a_then_b_then_v1_429_200)

            # 1. Start Sweep A with outstanding fetch
            page.evaluate("() => window.__v2ForceStoryUI.runLiveClearanceSweep()")
            page.wait_for_timeout(50)
            self.assertEqual(len(held_sweep_routes), 1, "Sweep A fetch must be in flight")

            # 2. Synchronously cancel A and start B in the SAME JS task (before A's abort rejection microtask settles)
            sync_gens = page.evaluate(
                """() => {
                  const genA = window.__v2ForceStoryUI.getSweepState().generation;
                  window.__v2ForceStoryUI.cancelLiveClearanceSweep();
                  window.__v2ForceStoryUI.runLiveClearanceSweep();
                  const stB = window.__v2ForceStoryUI.getSweepState();
                  return { genA, genB: stB.generation, stateB: stB.state, inFlightImmediate: stB.hasInFlightFetch };
                }"""
            )
            self.assertGreater(sync_gens["genB"], sync_gens["genA"])
            self.assertEqual(sync_gens["stateB"], "RUNNING")
            self.assertTrue(sync_gens["inFlightImmediate"])

            # 3. Allow Sweep A's abort rejection microtask to settle and Sweep B's fetch to hit the route
            page.wait_for_timeout(80)
            self.assertEqual(len(held_sweep_routes), 2, "Sweep B fetch must be in flight")
            st_b_after_a_settles = page.evaluate("() => window.__v2ForceStoryUI.getSweepState()")
            self.assertEqual(st_b_after_a_settles["state"], "RUNNING")
            self.assertTrue(
                st_b_after_a_settles["hasInFlightFetch"],
                "V2B-R2-F1: Stale Sweep A abort rejection MUST NOT clear Sweep B's in-flight ownership marker",
            )

            # 4. V1 user request preempts Sweep B -> hits 429 -> bounded retry recovers on HTTP 200
            page.evaluate("() => window.__v1SolverUI.setMode('parallel_plate_1d')")
            self._wait_solve_state(page, "ready", timeout_ms=8000)

            page.unroute("**/api/v1/solve", route_stale_a_then_b_then_v1_429_200)
            for r in held_sweep_routes:
                try:
                    r.abort()
                except Exception:
                    pass

            self.assertEqual(v1_statuses, [429, 200], f"Expected bounded V1 post-preemption 429->200 recovery, got {v1_statuses}")
            snap_after = page.evaluate("() => window.__v2ForceStoryUI.getSnapshot()")
            sw_after = page.evaluate("() => window.__v2ForceStoryUI.getSweepState()")
            self.assertEqual(snap_after["context_id"], "parallel_plate_1d")
            self.assertEqual(snap_after["rows"][0]["quantity"]["status"], "COMPUTED_SCALAR_1D")
            self.assertEqual(sw_after["state"], "CANCELLED")
            self.assertFalse(sw_after["hasInFlightFetch"])
            self.assertFalse(sw_after["trendSummaryVisible"])

            # --- Part 2: Preserved 503 zero-retry precedence after stale A -> sync restart B -> V1 preemption ---
            held_503_routes = []
            v1_503_hits = {"count": 0}

            def route_stale_a_then_b_then_v1_503(route):
                post = json.loads(route.request.post_data or "{}")
                if post.get("mode") == "grounded_box_2d":
                    held_503_routes.append(route)
                    return
                v1_503_hits["count"] += 1
                route.fulfill(
                    status=503,
                    content_type="application/json",
                    body=json.dumps({"error": {"code": "WORKER_UNAVAILABLE_POISONED", "message": "Worker poisoned"}, "request_id": post.get("request_id")}),
                )

            page.route("**/api/v1/solve", route_stale_a_then_b_then_v1_503)
            page.evaluate("() => window.__v2ForceStoryUI.runLiveClearanceSweep()")
            page.wait_for_timeout(50)
            page.evaluate("() => { window.__v2ForceStoryUI.cancelLiveClearanceSweep(); window.__v2ForceStoryUI.runLiveClearanceSweep(); }")
            page.wait_for_timeout(80)
            self.assertTrue(page.evaluate("() => window.__v2ForceStoryUI.getSweepState().hasInFlightFetch"))
            page.evaluate("() => window.__v1SolverUI.setMode('parallel_plate_1d')")
            self._wait_solve_state(page, "error", timeout_ms=5000)
            page.wait_for_timeout(350)
            page.unroute("**/api/v1/solve", route_stale_a_then_b_then_v1_503)
            for r in held_503_routes:
                try:
                    r.abort()
                except Exception:
                    pass

            self.assertEqual(v1_503_hits["count"], 1, "HTTP 503 after Sweep B preemption must perform strictly 0 retries")
            self.assertEqual(page.evaluate("() => window.__v1SolverUI.getState().lastError.code"), "WORKER_UNAVAILABLE_POISONED")
            self.assertEqual(errors, [])
        finally:
            ctx.close()

    def test_v2b_r2_f2_nonmonotonic_completed_sweep_preserves_warning_offline(self):
        """V2B-R2-F2: Completed balanced nonmonotonic sweep preserves BOTH anomalous warning and SOLVER BRIDGE OFFLINE after offline transition."""
        url = f"http://127.0.0.1:{self.live_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            page.click("#tab-btn-v2-story")

            real_by_w = {}
            for w in (0.08, 0.12, 0.16):
                req = {
                    "request_id": 1,
                    "mode": "grounded_box_2d",
                    "parameters": {
                        "n": 101,
                        "box_width_m": w,
                        "left_electrode": {"center_x_m": -0.015, "center_y_m": 0.0, "radius_m": 0.007, "voltage_v": -20000.0},
                        "right_electrode": {"center_x_m": 0.015, "center_y_m": 0.0, "radius_m": 0.007, "voltage_v": 0.0},
                    },
                    "probe_xy_m": [0.0, 0.0],
                    "include_convergence_study": False,
                }
                _, real_by_w[w] = adapter.solve_normalized_request(
                    adapter.validate_and_normalize_request("/api/v1/solve", req)
                )

            enc_nonmono = {0.08: 2.0e-2, 0.12: 5.0e-2, 0.16: 3.0e-2}

            def route_nonmono(route):
                post = json.loads(route.request.post_data or "{}")
                w = round(post["parameters"]["box_width_m"], 3)
                base = json.loads(json.dumps(real_by_w[w]))
                base["request_id"] = post["request_id"]
                fb = base["force_budget"]
                enc_fx = enc_nonmono[w]
                residual_fx = 1.5e-5
                left_fx = 0.10
                right_fx = residual_fx - left_fx - enc_fx
                fb["left_electrode_fx_n_per_m"] = left_fx
                fb["left_electrode_fy_n_per_m"] = 0.0
                fb["right_electrode_fx_n_per_m"] = right_fx
                fb["right_electrode_fy_n_per_m"] = 0.0
                fb["enclosure_reaction_fx_n_per_m"] = enc_fx
                fb["enclosure_reaction_fy_n_per_m"] = 0.0
                fb["net_electrostatic_force_fx_n_per_m"] = residual_fx
                fb["net_electrostatic_force_fy_n_per_m"] = 0.0
                fb["net_electrostatic_force_norm_n_per_m"] = abs(residual_fx)
                fb["tolerance_n_per_m"] = 1e-4
                fb["is_force_balanced_to_tolerance"] = True
                fb["force_closure_status"] = "BALANCED_WITHIN_TOLERANCE"
                fb["relative_closure_residual"] = abs(residual_fx) / max(abs(left_fx), abs(right_fx), abs(enc_fx))
                route.fulfill(status=200, content_type="application/json", body=json.dumps(base))

            page.route("**/api/v1/solve", route_nonmono)
            page.click("#v2-sweep-btn-run")
            page.wait_for_function(
                "() => window.__v2ForceStoryUI.getSweepState().state === 'COMPLETED_ANOMALOUS_NONMONOTONIC'",
                timeout=8000,
            )
            page.unroute("**/api/v1/solve", route_nonmono)

            # Switch transport offline after completed anomalous nonmonotonic sweep
            page.evaluate("() => window.__v1SolverUI.setTransportMode('offline')")
            page.wait_for_function("() => window.__v1SolverUI.getState().transportMode === 'offline'", timeout=4000)

            sw_off = page.evaluate("() => window.__v2ForceStoryUI.getSweepState()")
            self.assertEqual(sw_off["state"], "COMPLETED_ANOMALOUS_NONMONOTONIC")
            self.assertFalse(sw_off["trendSummaryVisible"])
            self.assertTrue(page.locator("#v2-sweep-trend-card").is_hidden())

            # Banner MUST visibly preserve BOTH anomalous/nonmonotonic warning AND SOLVER BRIDGE OFFLINE
            banner_txt = page.locator("#v2-sweep-status-banner").inner_text()
            self.assertIn("ANOMALOUS / NON-MONOTONIC SWEEP", banner_txt)
            self.assertIn("COMPLETED_ANOMALOUS_NONMONOTONIC", banner_txt)
            self.assertIn("did NOT decrease monotonically", banner_txt)
            self.assertIn("case-specific decay claim withheld", banner_txt)
            self.assertIn("SOLVER BRIDGE OFFLINE", banner_txt)
            self.assertNotIn("decays as walls recede", banner_txt)

            # Prior live rows remain labeled distinct from separate bundled B2 offline card
            for idx in range(3):
                row_txt = page.locator("#v2-sweep-tbody tr").nth(idx).inner_text()
                self.assertIn("PRIOR LIVE STEP", row_txt)
            self.assertTrue(page.locator("#v2-sweep-offline-card").is_visible())
            self.assertIn("NOT Live Sweep Data", page.locator("#v2-sweep-offline-card").inner_text())
            self.assertEqual(errors, [])
        finally:
            ctx.close()


if __name__ == "__main__":
    unittest.main()
