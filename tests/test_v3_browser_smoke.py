"""Playwright end-to-end browser smoke tests for Slice V3-B (Provisional Test-Article Planner UI).

Implements both required Slice V3-B test identifiers from
docs/V3_TEST_ARTICLE_PLANNER_SPEC.md (§5, §7.1(2), §7.2):
  1. test_v3b_four_state_machine_and_valid_to_invalid_synchronous_clear
  2. test_v3b_offline_responsive_keyboard_aria_chapter5_isolation
"""

from __future__ import annotations

import http.server
import json
import os
from pathlib import Path
import re
import sys
import threading
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import v3_planner_validator as v3v  # noqa: E402
from test_v0_browser_smoke import QuietHandler, find_browser_executable, is_playwright_available  # noqa: E402


@unittest.skipUnless(is_playwright_available(), "Playwright is not installed")
class TestV3PlannerBrowserSmoke(unittest.TestCase):
    """End-to-end Playwright smoke & adversarial UI verification for Slice V3-B."""

    static_server = None
    static_thread = None
    static_port = None
    browser = None
    playwright_context = None

    @classmethod
    def setUpClass(cls) -> None:
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise unittest.SkipTest("Playwright not installed")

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
    def tearDownClass(cls) -> None:
        try:
            if cls.browser:
                cls.browser.close()
        finally:
            if cls.playwright_context:
                cls.playwright_context.__exit__(None, None, None)
            if cls.static_server:
                cls.static_server.shutdown()
                cls.static_server.server_close()

    def _open_page(self, url: str, viewport: dict[str, int] | None = None, block_network: bool = False):
        vp = viewport or {"width": 1280, "height": 860}
        context = self.browser.new_context(viewport=vp)
        page = context.new_page()
        page_errors: list[str] = []
        page.on("pageerror", lambda err: page_errors.append(str(err)))
        if block_network:
            page.route("http://**/*", lambda route: route.abort())
            page.route("https://**/*", lambda route: route.abort())
        page.goto(url)
        page.wait_for_selector("#webgl-canvas")
        page.wait_for_selector("#loading-overlay.hidden")
        page.wait_for_function(
            "() => Boolean(window.__explorer && window.__v2ForceStoryUI && window.V3PlannerValidator && window.__v3PlannerUI)"
        )
        return context, page, page_errors

    def test_v3b_four_state_machine_and_valid_to_invalid_synchronous_clear(self) -> None:
        """Verify VALID dual-embodiment rendering, 4-state transitions, synchronous DOM clearing, and slice boundaries."""
        url = f"http://127.0.0.1:{self.static_port}/index.html"
        ctx, page, errors = self._open_page(url)
        try:
            page.click("#tab-btn-v3-planner")
            self.assertTrue(page.locator("#tab-v3-planner").is_visible())

            # 1. Valid initial mount after synchronous offline validation
            self.assertEqual(page.locator("#tab-v3-planner").get_attribute("data-planner-state"), "VALID")
            self.assertIn("PLANNER PROVENANCE VALID", page.locator("#v3-state-banner").inner_text())

            # Hardcoded static governance banner & exact §1.5 safety disclaimer always visible
            static_text = page.locator("#v3-static-governance-banner").inner_text()
            self.assertIn("WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED", static_text)
            self.assertIn("P2 COMPUTATIONAL RESOLUTION: NOT RESOLVED", static_text)
            self.assertIn("COMPUTATIONAL ACCEPTANCE IS NOT EXPERIMENTAL VALIDATION", static_text)
            self.assertIn("EXPLORER P2 COMPUTATIONAL INTEGRATION: NOT AUTHORIZED", static_text)
            self.assertEqual(
                page.locator("#v3-mandatory-disclaimer").inner_text().strip(),
                v3v.MANDATORY_SAFETY_AND_NON_CONSTRUCTION_DISCLAIMER,
            )

            # 2. Both embodiments selectable (FIG. 21 9-blade default vs FIGS. 4-8 1-blade)
            self.assertIn("FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE", page.locator("#v3-emb-summary").inner_text())
            self.assertIn("9", page.locator("#v3-emb-summary").inner_text())
            self.assertEqual(page.locator("#v3-param-list .v3-param-card").count(), 19)
            self.assertEqual(page.locator("#v3-param-list .v3-param-omitted").count(), 4)
            self.assertIn("57.15 mm", page.locator('#v3-param-list [data-symbol="W_base"]').inner_text())
            self.assertIn("3.8", page.locator('#v3-param-list [data-symbol="epsilon_r"]').inner_text())

            # D_enclosure ONLY carries separate non-physical 0.025 m modeling surrogate <details>
            self.assertEqual(page.locator("#v3-param-list .v3-surrogate-details").count(), 1)
            d_enc_text = page.locator('#v3-param-list [data-symbol="D_enclosure"]').inner_text()
            self.assertIn("UNKNOWN / OMITTED IN PATENT", d_enc_text)
            page.click('#v3-param-list [data-symbol="D_enclosure"] .v3-surrogate-details summary')
            self.assertIn(
                "NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC",
                page.locator('#v3-param-list [data-symbol="D_enclosure"] .v3-surrogate-details').inner_text(),
            )

            # Switch to FIGS. 4-8 single-stage embodiment
            page.click("#v3-emb-figs48")
            self.assertIn("FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC", page.locator("#v3-emb-summary").inner_text())
            self.assertIn("30 mm", page.locator('#v3-param-list [data-symbol="W_base"]').inner_text())
            self.assertIn("1 (vacuum schematic baseline override)", page.locator('#v3-param-list [data-symbol="epsilon_r"]').inner_text())

            # 3. Sub-view 2: 4 omitted parameters, Eq. 4 & Eq. 11 obligations, zero P2 diagnostic numbers
            page.click("#v3-subtab-governance")
            self.assertEqual(page.locator("#v3-omitted-list .v3-param-omitted").count(), 4)
            eq_text = page.locator("#v3-eq-obligations-list").inner_text()
            self.assertIn("US11511891B2_EQ_4", eq_text)
            self.assertIn("US11511891B2_EQ_11", eq_text)
            gov_text = page.locator("#v3-gov-disclosures-list").inner_text()
            self.assertIn("NOT_RESOLVED", gov_text)
            self.assertIn("PENDING_SCIENTIFIC_ACCEPTANCE", gov_text)
            self.assertIn("computational_outputs_ingested: false", gov_text)
            # Zero forbidden P2 computational numbers anywhere in V3 panel
            full_v3_text = page.locator("#tab-v3-planner").inner_text()
            self.assertNotIn("102.177", full_v3_text)
            self.assertNotIn("145.983", full_v3_text)
            self.assertNotIn("23.7", full_v3_text)

            # 4. Sub-view 3 & Sub-view 4 slice boundaries (V3-C & V3-D placeholders)
            page.click("#v3-subtab-readiness")
            self.assertIn(
                "READINESS_PLANNER_UNAVAILABLE_PENDING_V3_C",
                page.locator("#v3-subpanel-readiness").inner_text(),
            )
            page.click("#v3-subtab-export")
            self.assertEqual(
                page.locator("#v3-export-placeholder").get_attribute("data-export-status"),
                "EXPORT_UNAVAILABLE_PENDING_V3_D",
            )
            self.assertTrue(page.locator("#v3-btn-export-json").is_disabled())
            self.assertTrue(page.locator("#v3-btn-export-md").is_disabled())

            # 5. VALID -> INVALID synchronous clearing (inject forbidden P2 key blade_force_n)
            page.click("#v3-subtab-inspector")
            invalid_state = page.evaluate(
                """() => {
                  const obj = JSON.parse(window.V3_PLANNER_DATA_RAW_JSON);
                  obj.assets_by_embodiment.FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE.blade_force_n = -0.5;
                  return window.__v3PlannerUI.revalidateFromRawJson(JSON.stringify(obj));
                }"""
            )
            self.assertEqual(invalid_state["plannerState"], "INVALID")
            self.assertEqual(invalid_state["primaryErrorCode"], "UNAUTHORIZED_P2_COMPUTATIONAL_FIELD")
            self.assertEqual(page.locator("#tab-v3-planner").get_attribute("data-planner-state"), "INVALID")
            self.assertIn("PLANNER PROVENANCE INVALID", page.locator("#v3-state-banner").inner_text())
            self.assertIn("UNAUTHORIZED_P2_COMPUTATIONAL_FIELD", page.locator("#v3-state-errors").inner_text())
            # Zero stale parameter / category / omission / governance content survives!
            for cleared_id in (
                "#v3-emb-summary",
                "#v3-param-count",
                "#v3-param-list",
                "#v3-category-list",
                "#v3-omitted-list",
                "#v3-eq-obligations-list",
                "#v3-gov-disclosures-list",
            ):
                self.assertEqual(page.locator(cleared_id).inner_text().strip(), "", cleared_id)
            self.assertEqual(
                page.locator("#v3-export-placeholder").get_attribute("data-export-status"),
                "EXPORT_BLOCKED_INVALID_OR_UNAVAILABLE_STATE",
            )
            # Hardcoded static governance banner remains visible in INVALID state
            self.assertIn("WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED", page.locator("#v3-static-governance-banner").inner_text())

            # 6. INVALID -> VALID recovery, then VALID -> UNAVAILABLE, then UNAVAILABLE -> VALID
            rec1 = page.evaluate("() => window.__v3PlannerUI.revalidateFromHostGlobals()")
            self.assertEqual(rec1["plannerState"], "VALID")
            self.assertEqual(page.locator("#v3-param-list .v3-param-card").count(), 19)

            unavail = page.evaluate("() => window.__v3PlannerUI.revalidateFromRawJson('')")
            self.assertEqual(unavail["plannerState"], "UNAVAILABLE")
            self.assertEqual(unavail["primaryErrorCode"], "BUNDLE_UNAVAILABLE")
            self.assertEqual(page.locator("#tab-v3-planner").get_attribute("data-planner-state"), "UNAVAILABLE")
            self.assertEqual(page.locator("#v3-param-list").inner_text().strip(), "")
            self.assertIn("BUNDLE_UNAVAILABLE", page.locator("#v3-state-errors").inner_text())

            rec2 = page.evaluate("() => window.__v3PlannerUI.revalidateFromHostGlobals()")
            self.assertEqual(rec2["plannerState"], "VALID")
            self.assertEqual(page.locator("#v3-param-list .v3-param-card").count(), 19)

            self.assertEqual(errors, [], f"Unexpected page errors: {errors}")
        finally:
            ctx.close()

    def test_v3b_offline_responsive_keyboard_aria_chapter5_isolation(self) -> None:
        """Verify offline file:// loading, v3Nfc browser parity, keyboard ARIA, Chapter 5 isolation, responsive overflow, and frozen V2 preservation."""
        file_url = (REPO_ROOT / "explorer" / "index.html").resolve().as_uri()
        ctx, page, errors = self._open_page(file_url, viewport={"width": 1280, "height": 860}, block_network=True)
        try:
            page.click("#tab-btn-v3-planner")
            self.assertEqual(page.locator("#tab-v3-planner").get_attribute("data-planner-state"), "VALID")

            # 1. Offline file:// v3Nfc parity on U+0897, U+1E6E3, and braced escape rejection
            nfc_parity = page.evaluate(
                """() => {
                  const v = window.V3PlannerValidator;
                  return {
                    u0897Err: v.parseStrictV3JsonText('{"a\\\\u0345\\\\u0897":1,"a\\\\u0897\\\\u0345":2}').error,
                    u1eErr: v.parseStrictV3JsonText('{"a\\\\u0345\\\\uD839\\\\uDEE3":1,"a\\\\uD839\\\\uDEE3\\\\u0345":2}').error,
                    bracedErr: v.parseStrictV3JsonText('{"a\\\\u0345\\\\u{1E6E3}":1,"a\\\\u{1E6E3}\\\\u0345":2}').error
                  };
                }"""
            )
            self.assertEqual(nfc_parity["u0897Err"], "NORMALIZED_KEY_COLLISION")
            self.assertIsNone(nfc_parity["u1eErr"])
            self.assertEqual(nfc_parity["bracedErr"], "INVALID_NON_FINITE_OR_TYPE")

            # 2. Component filter sync with 3D scene (keeps V3 Planner tab active)
            page.click('.v3-comp-chip[data-v3-comp="enclosure_walls"]')
            self.assertTrue(page.locator("#tab-v3-planner").is_visible())
            self.assertEqual(page.locator("#v3-param-list .v3-param-card").count(), 2)
            page.click('.v3-comp-chip[data-v3-comp="all"]')
            self.assertEqual(page.locator("#v3-param-list .v3-param-card").count(), 19)

            # 3. Keyboard tablist navigation across all 4 sub-views
            page.focus("#v3-subtab-inspector")
            page.keyboard.press("ArrowRight")
            self.assertEqual(page.locator("#v3-subtab-governance").get_attribute("aria-selected"), "true")
            page.keyboard.press("End")
            self.assertEqual(page.locator("#v3-subtab-export").get_attribute("aria-selected"), "true")
            page.keyboard.press("Home")
            self.assertEqual(page.locator("#v3-subtab-inspector").get_attribute("aria-selected"), "true")

            # 4. Zero raw LaTeX delimiters in rendered V3 DOM
            v3_dom_text = page.locator("#tab-v3-planner").inner_text()
            self.assertIsNone(re.search(r"\\\(|\\\)|\\\[|\\\]|\$\$", v3_dom_text))

            # 5. Chapter 5 scalar-wave isolation (zero /api/v1/* requests)
            api_requests: list[str] = []
            page.on("request", lambda req: api_requests.append(req.url) if "/api/v1/" in req.url else None)
            page.evaluate("() => window.__explorer.toggleScalarWaveContrast(true)")
            page.wait_for_timeout(280)
            self.assertTrue(page.locator("#v3-wave-isolation-panel").is_visible())
            self.assertTrue(page.locator("#v3-planner-main-content").is_hidden())
            self.assertEqual(api_requests, [])
            # Exit wave mode -> V3 main content restored
            page.evaluate("() => window.__v1SolverUI.setMode('schematic_3d')")
            page.wait_for_timeout(120)
            self.assertTrue(page.locator("#v3-wave-isolation-panel").is_hidden())
            self.assertTrue(page.locator("#v3-planner-main-content").is_visible())

            # 6. Frozen V2 PENDING_SCIENTIFIC_ACCEPTANCE preserved intact
            page.click("#tab-btn-v2-story")
            self.assertIn("PENDING_SCIENTIFIC_ACCEPTANCE", page.locator("#tab-v2-story").inner_text())
            page.click("#tab-btn-v3-planner")

            # 7. Responsive horizontal overflow <= 1 px at desktop 1280x860, mobile 375x812, mobile 390x844
            for w, h in ((1280, 860), (375, 812), (390, 844)):
                page.set_viewport_size({"width": w, "height": h})
                if w <= 420:
                    page.click("#mobile-tab-controls")
                page.wait_for_timeout(80)
                overflow = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
                self.assertLessEqual(overflow, 1, f"Horizontal overflow {overflow}px at {w}x{h}")

            self.assertEqual(errors, [], f"Unexpected offline page errors: {errors}")
        finally:
            ctx.close()


if __name__ == "__main__":
    unittest.main()
