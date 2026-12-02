/**
 * Propulsion Explorer V2 — Force Story UI, Boundary A/B/C Ledgers,
 * V2-B Comparators, Coordinated Live Clearance Sweep & Null-Control Laboratory
 *
 * Implements Slices V2-A and V2-B of frozen V2 Design Specification R4
 * (docs/V2_FORCE_STORY_SPEC.md, §§2.5, 4, 5, 6, 7.1, 7.2, 7.3, 7.4):
 * - Pull-on-mount + synchronous subscribe() consumption of window.__v1SolverUI
 * - 8-predicate atomic identity & transport-epoch clearing barrier (V2-SPEC-R1-M3, R2-M1, R3-M2)
 * - Strictly segregated Surface A (qualitative 3D DUT H0/H1/H2) vs Surface B (separate 1D/2D P0/P1 analogues)
 * - Synchronized Boundary A/B/C signed ledgers (1D N, 2D signed (Fx, Fy) N/m, 3D PENDING_SCIENTIFIC_ACCEPTANCE)
 * - Independent ConvergenceStudyStatusRecord rendering preserving native { n, reason }[] verbatim (V2-SPEC-R2-L1, R3-M1)
 * - Non-conflating 3D Boundary A/B shell highlight & 2D P1 Boundary A/B/C contour overlay
 * - V2-B interactive H2 & reference propulsion comparators (exact parity with v2_comparators.py, §7.2.2)
 * - V2-B sequential 3-point live H2-WALL clearance sweep (W = 80/120/160 mm, n = 101) with symmetric V1 <-> V2
 *   single-slot arbitration, bounded 429 recovery, 0-retry 503 precedence, truthful partial-result semantics,
 *   and bundled B2 offline preset comparison fallback (§7.2.1)
 * - V2-B keyboard-accessible 6-control Null-Control Laboratory (§5)
 * - Full Chapter 5 scalar-wave isolation (V1-B3-POLISH-R1-M1 parity)
 */

(function () {
  "use strict";

  var Data = window.V2ForceStoryData;
  if (!Data) return;

  var activeSurface = "surface_a"; // "surface_a" (3D qualitative) | "surface_b" (1D/2D benchmark)
  var show3DBoundaryOverlay = false;
  var show2DContourOverlay = false;
  var lastRenderedV2Generation = 0;
  var lastSnapshot = null;
  var lastEventType = "init";
  var lastV1State = null;
  var lastSyncOk = false;
  var lastDrawn2DContours = null;
  var lastValidationErrors = [];

  // --- Slice V2-B State ---
  var activeNullControlId = "NC-VAC";
  var lastComparatorResults = null;
  var sweepGeneration = 0;
  var sweepState = "IDLE"; // IDLE | RUNNING | COMPLETED | CANCELLED | PARTIAL_ABORTED_BUSY | PARTIAL_ABORTED_POISONED | PARTIAL_ABORTED_ERROR | OFFLINE_UNAVAILABLE
  var sweepAbortController = null;
  var sweepRetryTimerId = null;
  var sweepOwnerToken = null;
  var sweepFetchAttemptSeq = 0;
  var activeSweepFetchAttemptId = null;
  var sweepTransportEpoch = null;
  var sweepDiagnostic = "Ready to run live 3-point 2D clearance sweep via POST /api/v1/solve (coordinated single backend compute slot).";

  function makeInitialSweepSteps() {
    var widths = Data.CLEARANCE_SWEEP_CONFIG.box_widths_m;
    var out = [];
    for (var i = 0; i < widths.length; i++) {
      out.push({
        box_width_m: widths[i],
        status: "NOT_RUN",
        value: null,
        enclosure_fx_n_per_m: null,
        enclosure_fy_n_per_m: null,
        dut_net_fx_n_per_m: null,
        dut_net_fy_n_per_m: null,
        residual_norm_n_per_m: null,
        force_closure_status: null,
        reason_code: null,
        note: null,
        request_id: null,
        input_fingerprint: null
      });
    }
    return out;
  }

  var sweepSteps = makeInitialSweepSteps();

  function el(id) {
    return document.getElementById(id);
  }

  function setText(id, text) {
    var node = el(id);
    if (node) node.textContent = text;
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function fmtSignedSci(val, unit) {
    if (typeof val !== "number" || !Number.isFinite(val)) return "—";
    if (val === 0) return "0.0" + (unit ? " " + unit : "");
    var sign = val > 0 ? "+" : "";
    return sign + val.toExponential(3) + (unit ? " " + unit : "");
  }

  function fmtSci(val, unit) {
    if (typeof val !== "number" || !Number.isFinite(val)) return "—";
    if (val === 0) return "0.0" + (unit ? " " + unit : "");
    return val.toExponential(3) + (unit ? " " + unit : "");
  }

  function renderStaticSections() {
    // 1. Surface A — Qualitative 3D Exodus DUT Hypotheses (ZERO 1D/2D P0/P1 numbers!)
    var surfA = Data.SURFACE_A_QUALITATIVE_3D_DUT;
    setText("v2-surface-a-banner", surfA.banner);
    setText("v2-surface-a-subtitle", surfA.subtitle);

    var cardsHost = el("v2-surface-a-cards");
    if (cardsHost) {
      cardsHost.innerHTML = surfA.hypotheses.map(function (h) {
        var xw = Data.EPISTEMIC_CROSSWALK[h.epistemic_class];
        var pillCls = xw ? xw.pill_class : "pill-unverified";
        var badgeText = xw ? xw.badge_label : h.epistemic_class;
        return (
          '<article class="v2-hyp-card" data-hypothesis-id="' + escapeHtml(h.id) + '">' +
            '<div class="v2-hyp-head">' +
              '<h4 class="v2-hyp-title">' + escapeHtml(h.title) + "</h4>" +
              '<span class="provenance-pill ' + pillCls + '">' + escapeHtml(badgeText) + "</span>" +
            "</div>" +
            '<p class="v2-hyp-text">' + escapeHtml(h.summary) + "</p>" +
            '<p class="v2-hyp-meta"><strong>Boundary Expectation:</strong> ' + escapeHtml(h.boundary_expectation) + "</p>" +
            '<p class="v2-hyp-meta"><strong>3D Quantitative Slot:</strong> <span class="v2-status-chip v2-chip-pending">' + escapeHtml(h.quantitative_3d_status) + "</span></p>" +
            '<p class="v2-hyp-cite"><strong>Sources:</strong> ' + h.citations_html + "</p>" +
          "</article>"
        );
      }).join("");
    }

    // 2. Surface B static banner/subtitle
    var surfB = Data.SURFACE_B_QUANTITATIVE_ANALOGUES;
    setText("v2-surface-b-banner", surfB.banner);
    setText("v2-surface-b-subtitle", surfB.subtitle);

    // 3. Deeper <details> — US11511891B2 Eq. (4) & Eq. (11) Contested-Derivation Audit
    var auditBody = el("v2-h1-audit-tbody");
    if (auditBody) {
      auditBody.innerHTML = Data.H1_CONTESTED_DERIVATION_AUDIT.map(function (item) {
        return (
          "<tr>" +
            "<th scope='row'>" + escapeHtml(item.equation_ref) + "</th>" +
            "<td>" + item.claimed_statement_html + "</td>" +
            "<td>" + escapeHtml(item.audit_note) + "</td>" +
            "<td><span class='v2-status-chip v2-chip-warn'>" + escapeHtml(item.disposition) + "</span></td>" +
          "</tr>"
        );
      }).join("");
    }

    // 4. Deeper <details> — Boundary A/B/C Definitions & Momentum-Transfer Paths
    var bndHost = el("v2-boundary-defs-list");
    if (bndHost) {
      bndHost.innerHTML = Data.BOUNDARY_DEFINITIONS.map(function (b) {
        var pathsHtml = b.momentum_paths.map(function (p) {
          return "<li>" + escapeHtml(p) + "</li>";
        }).join("");
        return (
          '<div class="v2-bnd-def ' + b.color_class + '">' +
            "<h4>" + escapeHtml(b.title) + "</h4>" +
            "<p><strong>Control Volume:</strong> " + escapeHtml(b.control_volume) + "</p>" +
            "<p><strong>Conservation Law:</strong> " + b.conservation_html + "</p>" +
            "<ul>" + pathsHtml + "</ul>" +
          "</div>"
        );
      }).join("");
    }

    // 5. Deeper <details> — Scientific Charter 5-Category Crosswalk
    var cwBody = el("v2-charter-crosswalk-tbody");
    if (cwBody) {
      cwBody.innerHTML = Data.EPISTEMIC_CLASSES.map(function (cls) {
        var info = Data.EPISTEMIC_CROSSWALK[cls];
        return (
          "<tr>" +
            "<th scope='row'><span class='provenance-pill " + info.pill_class + "'>" + escapeHtml(info.badge_label) + "</span></th>" +
            "<td>" + escapeHtml(info.charter_categories.join(" + ")) + "</td>" +
            "<td>" + escapeHtml(info.what_if_rule) + "</td>" +
          "</tr>"
        );
      }).join("");
    }
  }

  function selectSurface(surfaceId) {
    if (surfaceId !== "surface_a" && surfaceId !== "surface_b") return;
    activeSurface = surfaceId;
    var tabA = el("v2-surface-tab-a");
    var tabB = el("v2-surface-tab-b");
    var panelA = el("v2-surface-panel-a");
    var panelB = el("v2-surface-panel-b");

    var isA = surfaceId === "surface_a";
    if (tabA) {
      tabA.classList.toggle("active", isA);
      tabA.setAttribute("aria-selected", isA ? "true" : "false");
      tabA.tabIndex = isA ? 0 : -1;
    }
    if (tabB) {
      tabB.classList.toggle("active", !isA);
      tabB.setAttribute("aria-selected", !isA ? "true" : "false");
      tabB.tabIndex = !isA ? 0 : -1;
    }
    if (panelA) panelA.classList.toggle("hidden", !isA);
    if (panelB) panelB.classList.toggle("hidden", isA);
  }

  function syncOverlaysWithContext(v1State) {
    var isWave = Boolean(v1State && v1State.activeViewContext === "scalar_wave_contrast");
    var is2D = Boolean(v1State && v1State.activeModelMode === "grounded_box_2d" && v1State.activeViewContext === "v1_2d");
    var is3D = Boolean(!isWave && (!v1State || (v1State.activeModelMode === "schematic_3d" && v1State.activeViewContext === "3d_schematic")));

    // 3D Boundary A/B shells are allowed ONLY in 3D schematic mode (NEVER in 2D or Chapter 5 wave)
    if (window.__explorer && typeof window.__explorer.setBoundaryOverlayVisible === "function") {
      window.__explorer.setBoundaryOverlayVisible(Boolean(show3DBoundaryOverlay && is3D));
    }

    var chk3D = el("v2-toggle-3d-boundaries");
    if (chk3D) {
      chk3D.disabled = !is3D;
      chk3D.checked = Boolean(show3DBoundaryOverlay);
      chk3D.setAttribute("aria-disabled", is3D ? "false" : "true");
    }

    var chk2D = el("v2-toggle-2d-contours");
    if (chk2D) {
      chk2D.disabled = !is2D;
      chk2D.checked = Boolean(show2DContourOverlay);
      chk2D.setAttribute("aria-disabled", is2D ? "false" : "true");
    }

    if (!is2D || !show2DContourOverlay || !lastSyncOk || lastValidationErrors.length > 0) {
      lastDrawn2DContours = null;
    }

    if (window.__v1SolverUI && typeof window.__v1SolverUI.redraw2DCanvasIfReady === "function" && is2D) {
      window.__v1SolverUI.redraw2DCanvasIfReady();
    }
  }

  /**
   * V2-A-R2-M1 & V2-A-R2-M2: Atomic 8-predicate + response-identity + native-validation gate
   * governing whether V2 2D Maxwell-stress contour overlays may be painted on #v1-2d-canvas.
   */
  function canDrawSynchronized2DContours(resp) {
    if (!show2DContourOverlay || !resp) return false;
    if (!lastV1State || !lastSnapshot) return false;
    if (!lastSyncOk || lastValidationErrors.length > 0) return false;
    if (lastV1State.activeViewContext === "scalar_wave_contrast") return false;
    if (lastV1State.activeModelMode !== "grounded_box_2d" || lastV1State.activeViewContext !== "v1_2d") return false;
    if (lastSnapshot.context_id !== "grounded_box_2d") return false;

    var liveV1 = (window.__v1SolverUI && typeof window.__v1SolverUI.getState === "function")
      ? window.__v1SolverUI.getState()
      : lastV1State;
    var syncCheck = Data.evaluateV1SyncPredicates(liveV1, lastRenderedV2Generation);
    if (!syncCheck.ok) return false;

    if (liveV1.lastRenderedResponse !== resp) return false;
    if (resp.request_id !== lastSnapshot.sync_identity.request_id) return false;
    if (resp.input_fingerprint !== lastSnapshot.sync_identity.input_fingerprint) return false;
    if (liveV1.transportMode !== lastSnapshot.transport_mode) return false;
    if (liveV1.transportEpoch !== lastSnapshot.sync_identity.transport_epoch) return false;
    if (
      !liveV1.lastRenderedOrigin ||
      liveV1.lastRenderedOrigin.transportMode !== lastSnapshot.sync_identity.response_origin_transport ||
      liveV1.lastRenderedOrigin.transportEpoch !== lastSnapshot.sync_identity.transport_epoch
    ) {
      return false;
    }

    if (Data.validateNativeV1Response(resp, "grounded_box_2d").length > 0) return false;
    return true;
  }

  /**
   * V2-A-R1-M1 & V2-A-R2-M1: Optional 2D P1 Boundary A/B/C contour overlay drawn cleanly on #v1-2d-canvas.
   * Uses exact snapped P1 integration paths (electrostatics_numerics.py dynamic margin_x/margin_y,
   * unequal electrode radii, 2.5*h enclosure margin, and grid-node snapping).
   * Strictly gated by all 8 V1 -> V2 synchronization predicates, response identity, transport epoch,
   * native payload validation, and COMPUTED force budget status.
   */
  function draw2DBoundaryContours(ctx, resp, bounds) {
    lastDrawn2DContours = null;
    if (!bounds || !canDrawSynchronized2DContours(resp)) return;

    var contours = Data.computeExactP1IntegrationContours(resp);
    if (!contours) return;

    var halfWMm = bounds.halfWMm;
    var plotX = bounds.plotX;
    var plotY = bounds.plotY;
    var plotSize = bounds.plotSize;

    function worldMmToCanvas(xMm, yMm) {
      var u = (xMm + halfWMm) / (2.0 * halfWMm);
      var v = 1.0 - (yMm + halfWMm) / (2.0 * halfWMm);
      return { cx: plotX + u * plotSize, cy: plotY + v * plotSize };
    }

    function contourToCanvasRect(c) {
      var topLeft = worldMmToCanvas(c.contour_x_range_m[0] * 1000.0, c.contour_y_range_m[1] * 1000.0);
      var bottomRight = worldMmToCanvas(c.contour_x_range_m[1] * 1000.0, c.contour_y_range_m[0] * 1000.0);
      return {
        x: topLeft.cx,
        y: topLeft.cy,
        width: bottomRight.cx - topLeft.cx,
        height: bottomRight.cy - topLeft.cy
      };
    }

    var rectLeft = contourToCanvasRect(contours.c_left);
    var rectRight = contourToCanvasRect(contours.c_right);
    var rectEnc = contourToCanvasRect(contours.c_enclosure_inner);

    ctx.save();
    ctx.setLineDash([6, 4]);
    ctx.lineWidth = 1.8;

    // Boundary A exact snapped electrode contours (c_left, c_right — cyan)
    ctx.strokeStyle = "#38bdf8";
    ctx.strokeRect(rectLeft.x, rectLeft.y, rectLeft.width, rectLeft.height);
    ctx.strokeRect(rectRight.x, rectRight.y, rectRight.width, rectRight.height);

    // Boundary B exact snapped inner enclosure contour (c_enclosure_inner — amber)
    ctx.strokeStyle = "#f59e0b";
    ctx.strokeRect(rectEnc.x, rectEnc.y, rectEnc.width, rectEnc.height);

    // Compact corner legend label on canvas
    ctx.setLineDash([]);
    ctx.font = "bold 10px ui-monospace, SFMono-Regular, Menlo, monospace";
    ctx.fillStyle = "#38bdf8";
    ctx.textAlign = "left";
    ctx.fillText("Boundary A (c_left, c_right — snapped P1)", plotX + 6, plotY + plotSize - 20);
    ctx.fillStyle = "#f59e0b";
    ctx.fillText("Boundary B (c_enclosure_inner — snapped P1)", plotX + 6, plotY + plotSize - 7);
    ctx.restore();

    lastDrawn2DContours = {
      sync_identity: {
        request_id: lastSnapshot.sync_identity.request_id,
        input_fingerprint: lastSnapshot.sync_identity.input_fingerprint,
        transport_mode: lastSnapshot.transport_mode,
        transport_epoch: lastSnapshot.sync_identity.transport_epoch
      },
      world_contours: contours,
      canvas_rects: {
        c_left: rectLeft,
        c_right: rectRight,
        c_enclosure_inner: rectEnc
      }
    };
  }

  function formatQuantityCellHtml(qty) {
    if (!qty || typeof qty !== "object") {
      return '<span class="v2-null-val">—</span>';
    }
    if (qty.status === "COMPUTED_SCALAR_1D") {
      return '<span class="v2-num-val">' + escapeHtml(fmtSignedSci(qty.value_n, "N")) + "</span>";
    }
    if (qty.status === "COMPUTED_VECTOR_2D") {
      return (
        '<div class="v2-vec-cell">' +
          '<span class="v2-num-val">F<sub>x</sub>: ' + escapeHtml(fmtSignedSci(qty.fx_n_per_m, "N/m")) + "</span>" +
          '<span class="v2-num-val">F<sub>y</sub>: ' + escapeHtml(fmtSignedSci(qty.fy_n_per_m, "N/m")) + "</span>" +
          '<span class="v2-vec-mag">|F|: ' + escapeHtml(fmtSci(qty.magnitude_n_per_m, "N/m")) + "</span>" +
        "</div>"
      );
    }
    if (qty.status === "COMPUTED_RESIDUAL_2D") {
      var chipCls = qty.is_force_balanced_to_tolerance ? "v2-chip-ok" : "v2-chip-warn";
      return (
        '<div class="v2-vec-cell">' +
          '<span class="v2-num-val">F<sub>net,x</sub>: ' + escapeHtml(fmtSignedSci(qty.net_fx_n_per_m, "N/m")) + "</span>" +
          '<span class="v2-num-val">F<sub>net,y</sub>: ' + escapeHtml(fmtSignedSci(qty.net_fy_n_per_m, "N/m")) + "</span>" +
          '<span class="v2-vec-mag">|F<sub>net</sub>|: ' + escapeHtml(fmtSci(qty.norm_n_per_m, "N/m")) + "</span>" +
          '<span class="v2-status-chip ' + chipCls + '">' + escapeHtml(qty.force_closure_status) + "</span>" +
          '<span class="v2-residual-tag">DISCRETIZATION RESIDUAL, NOT THRUST</span>' +
        "</div>"
      );
    }
    if (qty.status === "PENDING_SCIENTIFIC_ACCEPTANCE") {
      return '<span class="v2-null-val">—</span> <span class="v2-status-chip v2-chip-pending">PENDING_SCIENTIFIC_ACCEPTANCE (P2)</span>';
    }
    if (qty.status === "WITHHELD_INVALID_CONTOUR_TOPOLOGY" || qty.status === "WITHHELD_INELIGIBLE_PRIMARY_GRID") {
      return '<span class="v2-null-val">—</span> <span class="v2-status-chip v2-chip-warn">' + escapeHtml(qty.status) + "</span>";
    }
    if (qty.status === "REJECTED_INVALID_FORCE_DOMAIN") {
      return '<span class="v2-null-val">—</span> <span class="v2-status-chip v2-chip-err">REJECTED_INVALID_FORCE_DOMAIN (HTTP 400)</span>';
    }
    if (qty.status === "UNAVAILABLE_SOLVER_ERROR") {
      return '<span class="v2-null-val">—</span> <span class="v2-status-chip v2-chip-err">' + escapeHtml(qty.native_v1_code || "UNAVAILABLE_SOLVER_ERROR") + "</span>";
    }
    if (qty.status === "CLEARED_PENDING_OR_INACTIVE") {
      return '<span class="v2-null-val">—</span> <span class="v2-status-chip v2-chip-muted">' + escapeHtml(qty.reason_code || "CLEARED") + "</span>";
    }
    return '<span class="v2-null-val">—</span> <span class="v2-status-chip v2-chip-muted">' + escapeHtml(qty.status) + "</span>";
  }

  function renderConvergenceStudyCard(studyProv, is2D) {
    var card = el("v2-study-provenance-card");
    if (!card) return;
    if (!is2D || !studyProv) {
      card.classList.add("hidden");
      return;
    }

    card.classList.remove("hidden");
    setText("v2-study-status-badge", studyProv.status);
    setText("v2-study-scope-label", "source_scope: " + studyProv.source_scope);
    setText(
      "v2-study-levels-text",
      Array.isArray(studyProv.study_n_list) ? "Levels: [" + studyProv.study_n_list.join(", ") + "]" : "No multi-grid study run yet (click Run Convergence Study in V1 Solver)."
    );

    var failedHost = el("v2-study-failed-levels");
    if (failedHost) {
      if (studyProv.status === "WITHHELD_INELIGIBLE_MESH_LEVEL" || studyProv.status === "WITHHELD_INVALID_CONTOUR_TOPOLOGY") {
        var itemsHtml = studyProv.failed_levels.map(function (fl) {
          return "<li><code>n=" + escapeHtml(String(fl.n)) + "</code>: " + escapeHtml(fl.reason) + "</li>";
        }).join("");
        failedHost.innerHTML =
          '<div class="v2-study-withheld-note">' +
            "<strong>Multi-Grid Study Withheld (" + escapeHtml(studyProv.native_v1_code) + ") — Primary-Grid Signed Force Vectors Preserved Above</strong>" +
            "<p>Zero study rows synthesized (<code>rows: []</code>, <code>derived_sensitivity: null</code>, <code>value: null</code>). Native adapter diagnostics:</p>" +
            "<ul>" + itemsHtml + "</ul>" +
          "</div>";
        failedHost.classList.remove("hidden");
      } else if (studyProv.status === "STABLE_WITHIN_STUDY_TOLERANCE" || studyProv.status === "SENSITIVE_OR_UNBALANCED") {
        failedHost.innerHTML =
          '<p class="v2-study-ok-note">Observed Order Status: <code>' + escapeHtml(studyProv.observed_order_status) + "</code> (all observed_order values suppressed/null by contract).</p>";
        failedHost.classList.remove("hidden");
      } else {
        failedHost.innerHTML = "";
        failedHost.classList.add("hidden");
      }
    }
  }

  function renderSurfaceBSummary(snap, v1State) {
    var summaryHost = el("v2-surface-b-active-summary");
    if (!summaryHost) return;

    if (snap.context_id === "parallel_plate_1d") {
      var posRow = snap.rows[0];
      var negRow = snap.rows[1];
      var netRow = snap.rows[4];
      var isReady = posRow && posRow.quantity && posRow.quantity.status === "COMPUTED_SCALAR_1D";
      summaryHost.innerHTML =
        '<div class="v2-analogue-card">' +
          '<div class="v2-hyp-head">' +
            "<h4>Active Benchmark: 1D Ideal Parallel Plate (N)</h4>" +
            '<span class="provenance-pill pill-established">ESTABLISHED MODEL</span>' +
          "</div>" +
          "<p>" + escapeHtml(Data.SURFACE_B_QUANTITATIVE_ANALOGUES.analogues.parallel_plate_1d.lesson) + "</p>" +
          (isReady
            ? '<dl class="v1-kv-grid">' +
                "<dt>+ Plate Force</dt><dd>" + escapeHtml(fmtSignedSci(posRow.quantity.value_n, "N")) + "</dd>" +
                "<dt>&minus; Plate Force</dt><dd>" + escapeHtml(fmtSignedSci(negRow.quantity.value_n, "N")) + "</dd>" +
                "<dt>Net Pair Force</dt><dd>" + escapeHtml(fmtSignedSci(netRow.quantity.value_n, "N")) + "</dd>" +
              "</dl>"
            : '<p class="v2-cleared-note">1D quantitative readout currently cleared (' + escapeHtml(posRow.quantity.reason_code || posRow.quantity.status) + ").</p>") +
        "</div>";
      return;
    }

    if (snap.context_id === "grounded_box_2d") {
      var lRow = snap.rows[0];
      var rRow = snap.rows[1];
      var dutRow = snap.rows[4];
      var encRow = snap.rows[5];
      var resRow = snap.rows[7];
      var isComp = lRow && lRow.quantity && lRow.quantity.status === "COMPUTED_VECTOR_2D";
      summaryHost.innerHTML =
        '<div class="v2-analogue-card">' +
          '<div class="v2-hyp-head">' +
            "<h4>Active Benchmark: 2D Grounded Box (N/m)</h4>" +
            '<span class="provenance-pill pill-established">ESTABLISHED MODEL</span>' +
          "</div>" +
          "<p>" + escapeHtml(Data.SURFACE_B_QUANTITATIVE_ANALOGUES.analogues.grounded_box_2d.lesson) + "</p>" +
          (isComp
            ? '<dl class="v1-kv-grid">' +
                "<dt>Left Electrode F<sub>x</sub></dt><dd>" + escapeHtml(fmtSignedSci(lRow.quantity.fx_n_per_m, "N/m")) + "</dd>" +
                "<dt>Right Electrode F<sub>x</sub></dt><dd>" + escapeHtml(fmtSignedSci(rRow.quantity.fx_n_per_m, "N/m")) + "</dd>" +
                "<dt>DUT Flux (F<sub>L</sub>+F<sub>R</sub>)<sub>x</sub></dt><dd>" + escapeHtml(fmtSignedSci(dutRow.quantity.fx_n_per_m, "N/m")) + "</dd>" +
                "<dt>Enclosure Reaction F<sub>enc,x</sub></dt><dd>" + escapeHtml(fmtSignedSci(encRow.quantity.fx_n_per_m, "N/m")) + "</dd>" +
                "<dt>|F<sub>net</sub>| Closure Residual</dt><dd>" + escapeHtml(fmtSci(resRow.quantity.norm_n_per_m, "N/m")) + " (" + escapeHtml(resRow.quantity.force_closure_status) + ")</dd>" +
              "</dl>"
            : '<p class="v2-cleared-note">2D quantitative readout currently unavailable/cleared (' + escapeHtml(lRow.quantity.reason_code || lRow.quantity.native_v1_code || lRow.quantity.status) + ").</p>") +
        "</div>";
      return;
    }

    summaryHost.innerHTML =
      '<div class="v2-analogue-card">' +
        "<h4>No 1D/2D P0/P1 Benchmark Active</h4>" +
        "<p>Currently viewing the provisional 3D Exodus schematic. Select <strong>1D Parallel Plate (N)</strong> or <strong>2D Grounded Box (N/m)</strong> below to inspect a separate quantitative P0/P1 momentum-accounting benchmark.</p>" +
      "</div>";
  }

  function renderSnapshot(v1State, eventType) {
    lastV1State = v1State || null;
    lastEventType = eventType || "sync";
    lastSyncOk = false;
    lastDrawn2DContours = null;

    var isWave = Boolean(v1State && v1State.activeViewContext === "scalar_wave_contrast");
    var wavePanel = el("v2-wave-isolation-panel");
    var mainBody = el("v2-story-main-content");

    if (wavePanel) wavePanel.classList.toggle("hidden", !isWave);
    if (mainBody) mainBody.classList.toggle("hidden", isWave);

    var syncCheck = Data.evaluateV1SyncPredicates(v1State, lastRenderedV2Generation);
    var snap = null;
    var validationErrors = [];

    // V2-A-R2-M2: Validate native V1 scientific payload BEFORE normalizing into a ForceLedgerSnapshot
    if (syncCheck.ok && v1State && v1State.lastRenderedResponse) {
      validationErrors = Data.validateNativeV1Response(v1State.lastRenderedResponse, v1State.activeModelMode);
    }

    if (validationErrors.length === 0) {
      try {
        snap = Data.buildForceLedgerSnapshot(v1State, lastRenderedV2Generation);
        validationErrors = Data.validateForceLedgerSnapshot(snap);
      } catch (buildErr) {
        validationErrors = [buildErr && buildErr.message ? buildErr.message : String(buildErr)];
      }
    }

    // V2-A-R1-M2 & V2-A-R2-M2: Fail closed before rendering if native payload or built snapshot violates §7.3
    if (validationErrors.length > 0) {
      lastValidationErrors = validationErrors.slice();
      lastSyncOk = false;
      lastDrawn2DContours = null;
      snap = Data.buildForceLedgerSnapshot(
        Object.assign({}, v1State || {}, {
          solveState: "error",
          lastRenderedResponse: null,
          lastRenderedOrigin: null,
          lastError: {
            code: "V2_SCHEMA_VALIDATION_FAILED",
            message: "Malformed solver payload rejected by §7.3 schema validator: " + validationErrors[0],
            httpStatus: null
          }
        }),
        lastRenderedV2Generation
      );
      syncCheck = { ok: false, failedPredicate: null, reasonCode: "V2_SCHEMA_VALIDATION_FAILED" };
    } else {
      lastValidationErrors = [];
      lastSyncOk = Boolean(syncCheck.ok);
      if (syncCheck.ok && v1State && typeof v1State.clientStateGeneration === "number") {
        lastRenderedV2Generation = v1State.clientStateGeneration;
      }
    }
    lastSnapshot = snap;

    // Context & transport pills
    var ctxLabel =
      isWave ? "MATHEMATICAL TOY (ISOLATED)" :
      snap.context_id === "parallel_plate_1d" ? "1D PARALLEL PLATE (N)" :
      snap.context_id === "grounded_box_2d" ? "2D GROUNDED BOX (N/m)" :
      "3D EXODUS SCHEMATIC (P2 PENDING)";
    setText("v2-context-pill", ctxLabel);

    var epBadge = el("v2-epistemic-badge");
    if (epBadge) {
      if (isWave) {
        epBadge.textContent = "MATHEMATICAL TOY (ISOLATED)";
        epBadge.className = "provenance-pill pill-whatif";
      } else if (snap.context_id === "schematic_3d_exodus") {
        epBadge.textContent = "PROVISIONAL ILLUSTRATIVE SCENE";
        epBadge.className = "provenance-pill pill-provisional";
      } else {
        epBadge.textContent = "ESTABLISHED MODEL";
        epBadge.className = "provenance-pill pill-established";
      }
    }

    var tPill = el("v2-transport-pill");
    if (tPill) {
      var tLabel =
        snap.transport_mode === "static_schematic" ? "STATIC 3D SCHEMATIC" :
        snap.transport_mode === "offline" ? "SOLVER BRIDGE OFFLINE" :
        "LIVE P0/P1 BRIDGE";
      tPill.textContent = tLabel;
      tPill.classList.toggle("offline", snap.transport_mode === "offline");
    }

    // Sync identity & status banner
    var idText =
      "Context: " + snap.context_id +
      " | Unit Domain: " + snap.unit_domain +
      " | Gen: " + String(snap.sync_identity.client_state_generation) +
      " | Transport Epoch: " + String(snap.sync_identity.transport_epoch) +
      " | Origin: " + String(snap.sync_identity.response_origin_transport || "none");
    setText("v2-sync-identity-line", idText);

    var statusBanner = el("v2-ledger-status-banner");
    if (statusBanner) {
      if (isWave) {
        statusBanner.className = "v1-banner v1-banner-warn";
        statusBanner.textContent = "Chapter 5 scalar-wave contrast is active. Electrostatic ledgers and solver triggers are isolated.";
      } else if (snap.context_id === "schematic_3d_exodus") {
        statusBanner.className = "v1-banner v1-banner-warn";
        statusBanner.textContent = "3D Exodus quantitative whole-device forces are PENDING_SCIENTIFIC_ACCEPTANCE (Track B P2). Zero 1D N or 2D N/m values are projected onto the 3D blade.";
      } else if (syncCheck.ok) {
        var firstQ = snap.rows[0].quantity;
        if (firstQ.status === "WITHHELD_INVALID_CONTOUR_TOPOLOGY" || firstQ.status === "WITHHELD_INELIGIBLE_PRIMARY_GRID") {
          statusBanner.className = "v1-banner v1-banner-error";
          statusBanner.textContent = "Native V1 status " + firstQ.native_v1_code + " (HTTP 200): " + firstQ.diagnostic;
        } else {
          statusBanner.className = "v1-banner v1-banner-balanced";
          statusBanner.textContent = "Synchronized verified " + snap.unit_domain + " P0/P1 ledger (origin: " + snap.sync_identity.response_origin_transport + ", epoch " + String(snap.sync_identity.transport_epoch) + "). Separate idealized benchmark — NOT 3D Exodus geometry.";
        }
      } else if ((v1State && v1State.solveState === "error") || lastValidationErrors.length > 0) {
        var errQ = snap.rows[0].quantity;
        statusBanner.className = "v1-banner v1-banner-error";
        statusBanner.textContent = "Ledger cleared on solver error (" + String(errQ.native_v1_code || errQ.status) + "): " + String(errQ.diagnostic || "");
      } else {
        statusBanner.className = "v1-banner v1-banner-warn";
        var reasonMsg = syncCheck.reasonCode === "TRANSPORT_EPOCH_MISMATCH"
          ? "Transport mode changed (TRANSPORT_EPOCH_MISMATCH) — previous numeric ledger cleared synchronously until a fresh verified response publishes under the new transport epoch."
          : "Numeric ledger cleared (" + String(syncCheck.reasonCode || "PENDING_OR_IDLE") + ") — awaiting verified P0/P1 response.";
        statusBanner.textContent = reasonMsg;
      }
    }

    // Render Three-Boundary Ledger Table
    var tbody = el("v2-ledger-tbody");
    if (tbody) {
      var boundaryLabels = {
        boundary_a_dut: "Boundary A (DUT)",
        boundary_b_environment: "Boundary B (Env)",
        boundary_c_closed: "Boundary C (Closed)"
      };
      tbody.innerHTML = snap.rows.map(function (row) {
        return (
          '<tr data-row-id="' + escapeHtml(row.row_id) + '" data-source-scope="' + escapeHtml(row.source_scope) + '" data-row-status="' + escapeHtml(row.quantity.status) + '">' +
            '<td><span class="v2-bnd-tag v2-tag-' + escapeHtml(row.boundary) + '">' + escapeHtml(boundaryLabels[row.boundary] || row.boundary) + "</span></td>" +
            "<th scope='row'>" + escapeHtml(row.component_label) + "</th>" +
            "<td>" + formatQuantityCellHtml(row.quantity) + "</td>" +
          "</tr>"
        );
      }).join("");
    }

    // Render independent Convergence Study Provenance card (V2-SPEC-R2-L1, V2-SPEC-R3-M1)
    renderConvergenceStudyCard(snap.convergence_study_provenance, snap.context_id === "grounded_box_2d" && !isWave);

    // Render Surface B summary
    renderSurfaceBSummary(snap, v1State);

    // Sync 3D and 2D non-conflating overlays
    syncOverlaysWithContext(v1State);

    // Sync V2-B sweep transport & offline comparison card
    renderClearanceSweepUI();
  }

  // =========================================================================
  // Slice V2-B: Competing-Mechanism (H2) & Reference Propulsion Comparators
  // =========================================================================

  function fmtForceWithSubunit(valN) {
    if (typeof valN !== "number" || !Number.isFinite(valN)) return "—";
    if (valN === 0) return "0.0 N";
    var absV = Math.abs(valN);
    var sub = "";
    if (absV >= 1e-3) {
      sub = " (" + (valN * 1e3).toFixed(3) + " mN)";
    } else if (absV >= 1e-6) {
      sub = " (" + (valN * 1e6).toFixed(3) + " uN)";
    } else {
      sub = " (" + (valN * 1e9).toFixed(3) + " nN)";
    }
    return valN.toExponential(3) + " N" + sub;
  }

  function renderComparatorBox(targetId, res) {
    var box = el(targetId);
    if (!box || !res) return;
    box.classList.remove("v2-comp-invalid", "v2-comp-out-of-regime");
    if (res.status === "CONDITIONAL_ESTIMATE") {
      box.innerHTML =
        '<div><strong>' + escapeHtml(fmtForceWithSubunit(res.value_n)) + '</strong> ' +
        '<span class="v2-status-chip v2-chip-ok">CONDITIONAL_ESTIMATE</span></div>' +
        '<div class="v2-comp-note">Charter: ' + escapeHtml((res.charter_categories || []).join(" + ")) +
        " | Regime: <code>" + escapeHtml(res.validity_regime) + "</code></div>";
      return;
    }
    if (res.status === "OUT_OF_MODEL_VALIDITY_REGIME") {
      box.classList.add("v2-comp-out-of-regime");
      box.innerHTML =
        '<div><span class="v2-null-val">— (value: null)</span> ' +
        '<span class="v2-status-chip v2-chip-warn">OUT_OF_MODEL_VALIDITY_REGIME</span></div>' +
        '<div class="v2-comp-note"><code>' + escapeHtml(res.reason_code) + "</code>: " + escapeHtml(res.note) + "</div>";
      return;
    }
    box.classList.add("v2-comp-invalid");
    box.innerHTML =
      '<div><span class="v2-null-val">— (value: null)</span> ' +
      '<span class="v2-status-chip v2-chip-err">' + escapeHtml(res.status) + "</span></div>" +
      '<div class="v2-comp-note"><code>' + escapeHtml(res.reason_code || "INVALID") + "</code>: " + escapeHtml(res.note || "") + "</div>";
  }

  function renderComparators() {
    var ionRegimeEl = el("v2-comp-ion-regime");
    var ionCurEl = el("v2-comp-ion-current");
    var ionGapEl = el("v2-comp-ion-gap");
    var ionMobEl = el("v2-comp-ion-mobility");

    var ionRegime = ionRegimeEl ? ionRegimeEl.value : "atmospheric_1atm_collisional";
    var ionCurUa = ionCurEl ? Number(ionCurEl.value) : 50;
    var ionGapMm = ionGapEl ? Number(ionGapEl.value) : 20;
    var ionMobScale = ionMobEl ? Number(ionMobEl.value) : 2.0;

    setText("v2-comp-ion-current-val", String(ionCurUa) + " uA");
    setText("v2-comp-ion-gap-val", String(ionGapMm) + " mm");
    setText("v2-comp-ion-mobility-val", ionMobScale.toFixed(2) + "e-4 m^2/(V*s)");

    var resIon = Data.evaluateH2IonWindAtmospheric(
      ionCurUa * 1e-6,
      ionGapMm * 1e-3,
      ionMobScale * 1e-4,
      ionRegime
    );
    renderComparatorBox("v2-comp-ion-output", resIon);

    var wireCurEl = el("v2-comp-wire-current");
    var wireLenEl = el("v2-comp-wire-length");
    var wireBEl = el("v2-comp-wire-bfield");

    var wireCurMa = wireCurEl ? Number(wireCurEl.value) : 10;
    var wireLenMm = wireLenEl ? Number(wireLenEl.value) : 300;
    var wireBUt = wireBEl ? Number(wireBEl.value) : 50;

    setText("v2-comp-wire-current-val", String(wireCurMa) + " mA");
    setText("v2-comp-wire-length-val", String(wireLenMm) + " mm");
    setText("v2-comp-wire-bfield-val", String(wireBUt) + " uT");

    var resWire = Data.evaluateH2LorentzLeadBound(
      wireCurMa * 1e-3,
      wireLenMm * 1e-3,
      wireBUt * 1e-6
    );
    renderComparatorBox("v2-comp-wire-output", resWire);

    var phPowEl = el("v2-comp-photon-power");
    var phPowW = phPowEl ? Number(phPowEl.value) : 100;
    setText("v2-comp-photon-power-val", String(phPowW) + " W");

    var resPhoton = Data.evaluateRefPhotonRecoil(phPowW);
    renderComparatorBox("v2-comp-photon-output", resPhoton);

    var exCurEl = el("v2-comp-exhaust-current");
    var exVoltEl = el("v2-comp-exhaust-voltage");
    var exMassEl = el("v2-comp-exhaust-mass");

    var exCurMa = exCurEl ? Number(exCurEl.value) : 10;
    var exVoltV = exVoltEl ? Number(exVoltEl.value) : 1000;
    var exMassKg = exMassEl ? Number(exMassEl.value) : Data.XENON_ION_MASS_KG;

    setText("v2-comp-exhaust-current-val", String(exCurMa) + " mA");
    setText("v2-comp-exhaust-voltage-val", String(exVoltV) + " V");

    var resExhaust = Data.evaluateRefIonExhaust(
      exCurMa * 1e-3,
      exVoltV,
      exMassKg
    );
    renderComparatorBox("v2-comp-exhaust-output", resExhaust);

    lastComparatorResults = {
      h2_ion: resIon,
      h2_wire: resWire,
      ref_photon: resPhoton,
      ref_ion_exhaust: resExhaust
    };
    return lastComparatorResults;
  }

  // =========================================================================
  // Slice V2-B: Interactive 6-Control Null-Control Laboratory (§5)
  // =========================================================================

  function renderNullControlTabs() {
    var tablist = el("v2-nc-tablist");
    if (!tablist) return;
    tablist.innerHTML = Data.NULL_CONTROL_MATRIX.map(function (nc) {
      var isSel = nc.id === activeNullControlId;
      return (
        '<button type="button" class="v2-nc-tab' + (isSel ? " active" : "") + '"' +
          ' role="tab"' +
          ' id="v2-nc-tab-' + escapeHtml(nc.id) + '"' +
          ' data-nc-id="' + escapeHtml(nc.id) + '"' +
          ' aria-selected="' + (isSel ? "true" : "false") + '"' +
          ' aria-controls="v2-nc-tabpanel"' +
          ' tabindex="' + (isSel ? "0" : "-1") + '">' +
          escapeHtml(nc.short_label) +
        "</button>"
      );
    }).join("");

    var tabs = tablist.querySelectorAll(".v2-nc-tab");
    tabs.forEach(function (tab, idx) {
      tab.addEventListener("click", function () {
        selectNullControl(tab.dataset.ncId, false);
      });
      tab.addEventListener("keydown", function (ev) {
        var count = tabs.length;
        var nextIdx = null;
        if (ev.key === "ArrowRight") nextIdx = (idx + 1) % count;
        else if (ev.key === "ArrowLeft") nextIdx = (idx - 1 + count) % count;
        else if (ev.key === "Home") nextIdx = 0;
        else if (ev.key === "End") nextIdx = count - 1;
        if (nextIdx !== null) {
          ev.preventDefault();
          var targetId = tabs[nextIdx].dataset.ncId;
          selectNullControl(targetId, true);
        }
      });
    });
  }

  function selectNullControl(controlId, focusTab) {
    var found = null;
    for (var i = 0; i < Data.NULL_CONTROL_MATRIX.length; i++) {
      if (Data.NULL_CONTROL_MATRIX[i].id === controlId) {
        found = Data.NULL_CONTROL_MATRIX[i];
        break;
      }
    }
    if (!found) return;
    activeNullControlId = found.id;

    var tablist = el("v2-nc-tablist");
    if (tablist) {
      tablist.querySelectorAll(".v2-nc-tab").forEach(function (btn) {
        var isAct = btn.dataset.ncId === activeNullControlId;
        btn.classList.toggle("active", isAct);
        btn.setAttribute("aria-selected", isAct ? "true" : "false");
        btn.tabIndex = isAct ? 0 : -1;
        if (isAct && focusTab) {
          btn.focus();
        }
      });
    }

    var panel = el("v2-nc-tabpanel");
    if (panel) {
      panel.setAttribute("aria-labelledby", "v2-nc-tab-" + found.id);
      panel.innerHTML =
        '<div class="v2-hyp-head">' +
          '<h4 class="v2-hyp-title">' + escapeHtml(found.id) + " &mdash; " + escapeHtml(found.title) + "</h4>" +
          '<span class="v2-status-chip v2-chip-ok">NULL CONTROL</span>' +
        "</div>" +
        '<dl class="v2-nc-dl">' +
          "<dt>Experimental Manipulation</dt><dd>" + escapeHtml(found.manipulation) + "</dd>" +
          "<dt>Observable &amp; SI Units</dt><dd>" + escapeHtml(found.observable_and_units) + "</dd>" +
          "<dt>Targeted Confounders</dt><dd>" + escapeHtml(found.targeted_confounders) + "</dd>" +
          "<dt>H0 Conventional Prediction</dt><dd>" + escapeHtml(found.expected_h0) + "</dd>" +
          "<dt>H1 Patent Hypothesis Prediction</dt><dd>" + escapeHtml(found.expected_h1) + "</dd>" +
          "<dt>H2 Confounder Signature</dt><dd>" + escapeHtml(found.expected_h2) + "</dd>" +
          "<dt>Key Assumptions &amp; Limitations</dt><dd>" + escapeHtml(found.assumptions_and_limitations) + "</dd>" +
          "<dt>Qualified Scientific Interpretation</dt><dd>" + escapeHtml(found.qualified_interpretation) + "</dd>" +
          "<dt>Interactive Explorer Hook</dt><dd>" + escapeHtml(found.interactive_hook) + "</dd>" +
        "</dl>";
    }
  }

  // =========================================================================
  // Slice V2-B: Coordinated Live 3-Point H2-WALL Clearance Sweep (§7.2.1)
  // =========================================================================

  function clearSweepRetryTimer() {
    if (sweepRetryTimerId !== null) {
      clearTimeout(sweepRetryTimerId);
      sweepRetryTimerId = null;
    }
  }

  function renderOfflinePresetComparison() {
    var host = el("v2-sweep-offline-comparison");
    if (!host) return;
    var helpers = window.V1_REFERENCE_SNAPSHOTS && window.V1_REFERENCE_SNAPSHOTS.helpers;
    if (!helpers || typeof helpers.getPresetSnapshot !== "function") {
      host.innerHTML = '<p class="v2-comp-note">Bundled B2 reference snapshots unavailable.</p>';
      return;
    }
    var asym = helpers.getPresetSnapshot("asymmetric_hv_80mm_bench", 101);
    var bip = helpers.getPresetSnapshot("bipolar_hv_80mm_bench", 101);
    if (!asym || !bip || !asym.force_budget || !bip.force_budget) {
      host.innerHTML = '<p class="v2-comp-note">Committed B2 n=101 comparison snapshots unavailable.</p>';
      return;
    }
    host.innerHTML =
      '<div class="ledger-table-wrapper">' +
        '<table class="ledger-table v2-ledger-table" aria-label="Offline B2 Preset Enclosure Reaction Comparison">' +
          "<thead><tr><th>Bundled B2 Preset (W = 80 mm, n = 101)</th><th>F<sub>enc,x</sub> (N/m)</th><th>|F<sub>net</sub>| (N/m)</th></tr></thead>" +
          "<tbody>" +
            "<tr><th scope='row'>asymmetric_hv_80mm_bench (&minus;20 kV / 0 V)</th><td>" + escapeHtml(fmtSignedSci(asym.force_budget.enclosure_reaction_fx_n_per_m, "N/m")) + "</td><td>" + escapeHtml(fmtSci(asym.force_budget.net_electrostatic_force_norm_n_per_m, "N/m")) + "</td></tr>" +
            "<tr><th scope='row'>bipolar_hv_80mm_bench (&minus;10 kV / +10 kV)</th><td>" + escapeHtml(fmtSignedSci(bip.force_budget.enclosure_reaction_fx_n_per_m, "N/m")) + "</td><td>" + escapeHtml(fmtSci(bip.force_budget.net_electrostatic_force_norm_n_per_m, "N/m")) + "</td></tr>" +
          "</tbody>" +
        "</table>" +
      "</div>" +
      '<p class="v2-comp-note">Committed B2 offline reference snapshots (distinct from any live clearance sweep rows above). Single-ended HV (&minus;20 kV / 0 V) drives unbalanced external flux onto the grounded 0 V box, whereas symmetric bipolar (&minus;10 kV / +10 kV) cancels external box coupling by symmetry (2D N/m benchmark only).</p>';
  }

  function isBalancedSweepForceBudget(fb) {
    if (!fb || typeof fb !== "object") return false;
    if (fb.force_closure_status !== "BALANCED_WITHIN_TOLERANCE") return false;
    if (fb.is_force_balanced_to_tolerance !== true) return false;
    var norm = fb.net_electrostatic_force_norm_n_per_m;
    var encFx = fb.enclosure_reaction_fx_n_per_m;
    if (typeof norm !== "number" || !Number.isFinite(norm) || norm < 0) return false;
    if (norm >= Data.FORCE_BALANCE_TOLERANCE_N_PER_M) return false;
    if (typeof encFx !== "number" || !Number.isFinite(encFx)) return false;
    return true;
  }

  function isBalancedComputedStep(st) {
    if (!st || st.status !== "COMPUTED") return false;
    if (st.force_closure_status !== "BALANCED_WITHIN_TOLERANCE") return false;
    if (st.is_force_balanced_to_tolerance !== true) return false;
    if (typeof st.residual_norm_n_per_m !== "number" || !Number.isFinite(st.residual_norm_n_per_m) || st.residual_norm_n_per_m < 0) {
      return false;
    }
    if (st.residual_norm_n_per_m >= Data.FORCE_BALANCE_TOLERANCE_N_PER_M) return false;
    if (typeof st.enclosure_fx_n_per_m !== "number" || !Number.isFinite(st.enclosure_fx_n_per_m)) return false;
    return true;
  }

  function isMonotonicEnclosureDecay(steps) {
    if (!Array.isArray(steps) || steps.length !== 3) return false;
    for (var i = 0; i < 3; i++) {
      if (!isBalancedComputedStep(steps[i])) return false;
    }
    var m0 = Math.abs(steps[0].enclosure_fx_n_per_m);
    var m1 = Math.abs(steps[1].enclosure_fx_n_per_m);
    var m2 = Math.abs(steps[2].enclosure_fx_n_per_m);
    return m0 > m1 && m1 > m2;
  }

  function hasPriorComputedSweepSteps() {
    for (var i = 0; i < sweepSteps.length; i++) {
      if (sweepSteps[i].status === "COMPUTED") return true;
    }
    return false;
  }

  function isTrendSummaryAllowed(isOffline) {
    if (isOffline || sweepState !== "COMPLETED") return false;
    return isMonotonicEnclosureDecay(sweepSteps);
  }

  function renderClearanceSweepUI() {
    var v1 = window.__v1SolverUI && typeof window.__v1SolverUI.getState === "function" ? window.__v1SolverUI.getState() : lastV1State;
    var isWave = Boolean(v1 && v1.activeViewContext === "scalar_wave_contrast");
    var isOffline = Boolean(!v1 || v1.transportMode === "offline");
    var isRunning = sweepState === "RUNNING";
    var isPartialState = (
      sweepState === "CANCELLED" ||
      sweepState === "PARTIAL_ABORTED_BUSY" ||
      sweepState === "PARTIAL_ABORTED_POISONED" ||
      sweepState === "PARTIAL_ABORTED_ERROR" ||
      sweepState === "PARTIAL_ABORTED_UNBALANCED" ||
      sweepState === "PARTIAL_ABORTED_OFFLINE_FALLBACK"
    );

    var btnRun = el("v2-sweep-btn-run");
    var btnCancel = el("v2-sweep-btn-cancel");
    if (btnRun) {
      btnRun.disabled = isWave || isOffline || isRunning;
      btnRun.setAttribute("aria-disabled", btnRun.disabled ? "true" : "false");
    }
    if (btnCancel) {
      btnCancel.disabled = !isRunning;
      btnCancel.setAttribute("aria-disabled", btnCancel.disabled ? "true" : "false");
    }

    var banner = el("v2-sweep-status-banner");
    if (banner) {
      if (isOffline && isPartialState) {
        banner.className = "v1-banner v1-banner-error";
        banner.textContent =
          "PARTIAL SWEEP — INCOMPLETE (" + sweepState + ") | SOLVER BRIDGE OFFLINE: " +
          sweepDiagnostic +
          " Already-computed live row(s) above are strictly separate from the bundled B2 offline preset comparison below.";
      } else if (isOffline && sweepState === "COMPLETED_ANOMALOUS_NONMONOTONIC") {
        banner.className = "v1-banner v1-banner-warn";
        banner.textContent =
          "ANOMALOUS / NON-MONOTONIC SWEEP (COMPLETED_ANOMALOUS_NONMONOTONIC) | SOLVER BRIDGE OFFLINE: " +
          sweepDiagnostic +
          " Prior live row(s) above are strictly separate from the bundled B2 offline preset comparison below.";
      } else if (isOffline) {
        banner.className = "v1-banner v1-banner-warn";
        banner.textContent =
          "SOLVER BRIDGE OFFLINE — Live custom-width 3-point sweep requires `python run_v1_solver.py`. Separate bundled B2 W = 80 mm offline preset comparison shown below.";
      } else if (sweepState === "RUNNING") {
        banner.className = "v1-banner v1-banner-warn";
        banner.textContent = sweepDiagnostic || "Running sequential 3-point live clearance sweep...";
      } else if (sweepState === "COMPLETED") {
        banner.className = "v1-banner v1-banner-balanced";
        banner.textContent = "COMPLETED — All 3 live 2D clearance points (80, 120, 160 mm at n = 101) balanced within < 1.000e-4 N/m and verified.";
      } else if (sweepState === "COMPLETED_ANOMALOUS_NONMONOTONIC") {
        banner.className = "v1-banner v1-banner-warn";
        banner.textContent = "ANOMALOUS / NON-MONOTONIC SWEEP (COMPLETED_ANOMALOUS_NONMONOTONIC): " + sweepDiagnostic;
      } else if (isPartialState) {
        banner.className = "v1-banner v1-banner-error";
        banner.textContent = "PARTIAL SWEEP — INCOMPLETE (" + sweepState + "): " + sweepDiagnostic;
      } else {
        banner.className = "v1-banner v1-banner-warn";
        banner.textContent = sweepDiagnostic;
      }
    }

    var tbody = el("v2-sweep-tbody");
    if (tbody) {
      tbody.innerHTML = sweepSteps.map(function (st) {
        var widthMm = Math.round(st.box_width_m * 1000);
        var encCell = '<span class="v2-null-val">—</span>';
        var resCell = '<span class="v2-null-val">—</span>';
        var statusCell = '<span class="v2-status-chip v2-chip-muted">' + escapeHtml(st.status) + "</span>";
        if (st.status === "COMPUTED") {
          encCell = '<span class="v2-num-val">' + escapeHtml(fmtSignedSci(st.enclosure_fx_n_per_m, "N/m")) + "</span>";
          resCell = '<span class="v2-num-val">' + escapeHtml(fmtSci(st.residual_norm_n_per_m, "N/m")) + "</span>";
          var okCls = isBalancedComputedStep(st) ? "v2-chip-ok" : "v2-chip-warn";
          statusCell = '<span class="v2-status-chip ' + okCls + '">' + escapeHtml(st.force_closure_status || "COMPUTED") + "</span>";
          if (isOffline) {
            statusCell += ' <span class="v2-status-chip v2-chip-muted">PRIOR LIVE STEP (NOT B2 OFFLINE)</span>';
          }
        } else if (st.status === "UNBALANCED_CLOSURE_FAILED") {
          encCell = '<span class="v2-num-val">' + escapeHtml(fmtSignedSci(st.enclosure_fx_n_per_m, "N/m")) + "</span>";
          resCell = '<span class="v2-num-val">' + escapeHtml(fmtSci(st.residual_norm_n_per_m, "N/m")) + "</span>";
          statusCell = '<span class="v2-status-chip v2-chip-err">UNBALANCED_EXCEEDS_TOLERANCE (CLOSURE FAILED)</span>';
        } else if (st.status === "NOT_RUN_SWEEP_TERMINATED") {
          statusCell = '<span class="v2-status-chip v2-chip-err">NOT_RUN_SWEEP_TERMINATED</span>';
        } else if (st.status === "RUNNING") {
          statusCell = '<span class="v2-status-chip v2-chip-warn">RUNNING...</span>';
        }
        return (
          '<tr data-sweep-width-mm="' + String(widthMm) + '" data-sweep-step-status="' + escapeHtml(st.status) + '">' +
            "<th scope='row'>" + String(widthMm) + " mm</th>" +
            "<td>" + encCell + "</td>" +
            "<td>" + resCell + "</td>" +
            "<td>" + statusCell + "</td>" +
          "</tr>"
        );
      }).join("");
    }

    var trendCard = el("v2-sweep-trend-card");
    if (trendCard) {
      if (isTrendSummaryAllowed(isOffline)) {
        var f80 = Math.abs(sweepSteps[0].enclosure_fx_n_per_m);
        var f120 = Math.abs(sweepSteps[1].enclosure_fx_n_per_m);
        var f160 = Math.abs(sweepSteps[2].enclosure_fx_n_per_m);
        trendCard.classList.remove("hidden");
        trendCard.innerHTML =
          "<strong>Case-Specific 2D Enclosure Reaction Trend (N/m):</strong> " +
          "<code>|F<sub>enc,x</sub>|</code>: " +
          escapeHtml(f80.toExponential(2)) + " &rarr; " +
          escapeHtml(f120.toExponential(2)) + " &rarr; " +
          escapeHtml(f160.toExponential(2)) + " N/m as box width increases 80 &rarr; 120 &rarr; 160 mm (pinned n = 101; all 3 steps balanced within &lt; 1.000e-4 N/m). " +
          "This case-specific 2D P1 benchmark trend illustrates how grounded-wall image coupling decays as walls recede for this fixed geometry; " +
          "it does NOT establish universal monotonicity for arbitrary geometries and is NEVER equated to 3D micro-Newton torsion-balance measurements or unique identification of lab wall coupling.";
      } else {
        trendCard.classList.add("hidden");
        trendCard.innerHTML = "";
      }
    }

    var offlineCard = el("v2-sweep-offline-card");
    if (offlineCard) {
      offlineCard.classList.toggle("hidden", !isOffline);
      if (isOffline) {
        renderOfflinePresetComparison();
      }
    }
  }

  function terminateSweep(nextState, reasonCode, note, options) {
    sweepGeneration += 1;
    clearSweepRetryTimer();
    var wasInFlight = activeSweepFetchAttemptId !== null;
    activeSweepFetchAttemptId = null;
    if (sweepAbortController) {
      try {
        sweepAbortController.abort();
      } catch (_abortErr) {
        // ignore
      }
      sweepAbortController = null;
    }
    var tok = sweepOwnerToken;
    sweepOwnerToken = null;
    if ((!options || !options.skipRelease) && tok !== null && window.__v1SolverUI && typeof window.__v1SolverUI.endExternalSweepCoordination === "function") {
      window.__v1SolverUI.endExternalSweepCoordination(tok);
    }

    sweepState = nextState;
    sweepDiagnostic = note || "Sweep terminated.";
    for (var i = 0; i < sweepSteps.length; i++) {
      if (sweepSteps[i].status !== "COMPUTED" && sweepSteps[i].status !== "UNBALANCED_CLOSURE_FAILED") {
        sweepSteps[i].status = "NOT_RUN_SWEEP_TERMINATED";
        sweepSteps[i].value = null;
        sweepSteps[i].reason_code = reasonCode || nextState;
        sweepSteps[i].note = sweepDiagnostic;
      }
    }
    renderClearanceSweepUI();
    return wasInFlight;
  }

  function onSweepPreempted() {
    return terminateSweep(
      "CANCELLED",
      "PREEMPTED_BY_V1_OR_VIEW",
      "Sweep cancelled synchronously by newer V1 solver, view, or transport action.",
      { skipRelease: true }
    );
  }

  function cancelLiveClearanceSweep() {
    if (sweepState !== "RUNNING") return false;
    terminateSweep(
      "CANCELLED",
      "USER_CANCELLED",
      "Sweep cancelled by user before completion."
    );
    return true;
  }

  function runLiveClearanceSweep() {
    if (!window.__v1SolverUI || typeof window.__v1SolverUI.getState !== "function") return false;
    var v1 = window.__v1SolverUI.getState();
    if (!v1 || v1.activeViewContext === "scalar_wave_contrast") return false;
    if (v1.transportMode !== "live") {
      sweepState = "OFFLINE_UNAVAILABLE";
      sweepDiagnostic = "Live sweep unavailable while SOLVER BRIDGE OFFLINE.";
      renderClearanceSweepUI();
      return false;
    }
    if (typeof window.__v1SolverUI.beginExternalSweepCoordination !== "function") return false;

    var token = window.__v1SolverUI.beginExternalSweepCoordination(onSweepPreempted);
    if (token === null) return false;

    sweepOwnerToken = token;
    sweepGeneration += 1;
    var myGen = sweepGeneration;
    var myEpoch = window.__v1SolverUI.getState().transportEpoch;
    sweepTransportEpoch = myEpoch;
    sweepState = "RUNNING";
    sweepSteps = makeInitialSweepSteps();
    sweepDiagnostic = "Running step 1/3 (W = 80 mm, n = 101)...";
    renderClearanceSweepUI();

    function isSweepCurrent() {
      if (myGen !== sweepGeneration || sweepState !== "RUNNING") return false;
      var curV1 = window.__v1SolverUI && typeof window.__v1SolverUI.getState === "function" ? window.__v1SolverUI.getState() : null;
      if (!curV1 || curV1.activeViewContext === "scalar_wave_contrast") return false;
      if (curV1.transportMode !== "live" || curV1.transportEpoch !== myEpoch) return false;
      return true;
    }

    function executeSweepStep(stepIdx, retryAttempt, stepDeadlineMs) {
      if (!isSweepCurrent()) return;
      var cfg = Data.CLEARANCE_SWEEP_CONFIG;
      var widthM = cfg.box_widths_m[stepIdx];
      var widthMm = Math.round(widthM * 1000);
      sweepSteps[stepIdx].status = "RUNNING";
      sweepDiagnostic = "Running step " + String(stepIdx + 1) + "/3 (W = " + String(widthMm) + " mm, n = " + String(cfg.n) + ")" +
        (retryAttempt > 0 ? " [retry " + String(retryAttempt) + "/" + String(cfg.max_retries_per_step) + "]" : "") + "...";
      renderClearanceSweepUI();

      var reqId = typeof window.__v1SolverUI.allocateRequestId === "function"
        ? window.__v1SolverUI.allocateRequestId()
        : (stepIdx + 1);
      var payload = Data.buildClearanceSweepStepPayload(widthM, reqId);
      var helpers = window.V1_REFERENCE_SNAPSHOTS && window.V1_REFERENCE_SNAPSHOTS.helpers;
      if (!helpers || typeof helpers.computeInputFingerprint !== "function") {
        terminateSweep("PARTIAL_ABORTED_ERROR", "FINGERPRINT_HELPER_MISSING", "Cannot verify sweep response fingerprint without B2 helpers.");
        return;
      }
      var expectedFp = helpers.computeInputFingerprint("/api/v1/solve", payload);

      sweepFetchAttemptSeq += 1;
      var myAttemptId = sweepFetchAttemptSeq;
      var controller = typeof AbortController !== "undefined" ? new AbortController() : null;
      sweepAbortController = controller;
      activeSweepFetchAttemptId = myAttemptId;

      function releaseAttemptOwnership() {
        // V2B-R2-F1: Guard BOTH in-flight ownership and controller cleanup strictly by
        // monotonic attempt ID + sweep generation so a stale aborted/resolved fetch from
        // an earlier sweep can NEVER erase a newer sweep's in-flight marker.
        if (activeSweepFetchAttemptId === myAttemptId && myGen === sweepGeneration) {
          activeSweepFetchAttemptId = null;
          if (sweepAbortController === controller) {
            sweepAbortController = null;
          }
        }
      }

      var fetchOpts = {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      };
      if (controller) {
        fetchOpts.signal = controller.signal;
      }

      fetch("/api/v1/solve", fetchOpts).then(
        function (response) {
          releaseAttemptOwnership();
          if (!isSweepCurrent()) return;

          var contentType = (response.headers && response.headers.get("content-type")) || "";
          var isJsonHeader = contentType.toLowerCase().indexOf("application/json") !== -1;
          if (!isJsonHeader && (response.status === 501 || response.status === 405 || response.status === 404)) {
            var nextStaticState = hasPriorComputedSweepSteps() ? "PARTIAL_ABORTED_OFFLINE_FALLBACK" : "OFFLINE_UNAVAILABLE";
            terminateSweep(
              nextStaticState,
              "STATIC_HTTP_FALLBACK",
              "Static server fallback (HTTP " + String(response.status) + " non-JSON) at W = " + String(widthMm) + " mm; switched to offline mode."
            );
            if (window.__v1SolverUI && typeof window.__v1SolverUI.setTransportMode === "function") {
              window.__v1SolverUI.setTransportMode("offline");
            }
            return;
          }

          return response.text().then(
            function (rawText) {
              if (!isSweepCurrent()) return;
              var data = null;
              var parseFailed = false;
              try {
                data = JSON.parse(rawText);
              } catch (_pErr) {
                parseFailed = true;
              }

              if (response.status !== 200) {
                var errCode = (!parseFailed && data && data.error && data.error.code)
                  ? data.error.code
                  : ("HTTP_" + String(response.status));
                var errMsg = (!parseFailed && data && data.error && data.error.message)
                  ? data.error.message
                  : ("HTTP " + String(response.status) + " returned during sweep step W = " + String(widthMm) + " mm.");

                // §7.2.1: 503 worker-unavailable takes strict 0-retry precedence
                if (response.status === 503) {
                  terminateSweep("PARTIAL_ABORTED_POISONED", errCode, errMsg);
                  return;
                }

                // §7.2.1: Bounded 429 retry (max 3, [250, 500, 1000] ms, hard 2000 ms step deadline)
                if (response.status === 429) {
                  if (retryAttempt < cfg.max_retries_per_step) {
                    var delayMs = cfg.backoff_delays_ms[retryAttempt];
                    if (Date.now() + delayMs <= stepDeadlineMs) {
                      clearSweepRetryTimer();
                      sweepRetryTimerId = setTimeout(function () {
                        sweepRetryTimerId = null;
                        if (!isSweepCurrent()) return;
                        if (Date.now() > stepDeadlineMs) {
                          terminateSweep(
                            "PARTIAL_ABORTED_BUSY",
                            "HTTP_429_RETRY_EXHAUSTED",
                            "Solver remained busy past 2000 ms retry deadline at W = " + String(widthMm) + " mm."
                          );
                          return;
                        }
                        executeSweepStep(stepIdx, retryAttempt + 1, stepDeadlineMs);
                      }, delayMs);
                      return;
                    }
                  }
                  terminateSweep("PARTIAL_ABORTED_BUSY", "HTTP_429_RETRY_EXHAUSTED", errMsg);
                  return;
                }

                terminateSweep("PARTIAL_ABORTED_ERROR", errCode, errMsg);
                return;
              }

              if (parseFailed || !data || typeof data !== "object") {
                terminateSweep("PARTIAL_ABORTED_ERROR", "MALFORMED_JSON", "Malformed JSON returned during sweep step W = " + String(widthMm) + " mm.");
                return;
              }

              if (data.status === "V1_A_TRANSPORT_ONLY") {
                var nextTransportOnlyState = hasPriorComputedSweepSteps() ? "PARTIAL_ABORTED_OFFLINE_FALLBACK" : "OFFLINE_UNAVAILABLE";
                terminateSweep(
                  nextTransportOnlyState,
                  "V1_A_TRANSPORT_ONLY",
                  "Transport-only server (V1_A_TRANSPORT_ONLY) encountered at W = " + String(widthMm) + " mm; switched to offline mode."
                );
                if (window.__v1SolverUI && typeof window.__v1SolverUI.setTransportMode === "function") {
                  window.__v1SolverUI.setTransportMode("offline");
                }
                return;
              }

              // Strict request_id, input_fingerprint, native payload validation, and COMPUTED force_budget gate
              if (data.request_id !== reqId || data.input_fingerprint !== expectedFp) {
                terminateSweep("PARTIAL_ABORTED_ERROR", "IDENTITY_MISMATCH", "Sweep response identity mismatch at W = " + String(widthMm) + " mm.");
                return;
              }
              var nativeErrs = Data.validateNativeV1Response(data, "grounded_box_2d");
              if (nativeErrs.length > 0) {
                terminateSweep("PARTIAL_ABORTED_ERROR", "V2_SCHEMA_VALIDATION_FAILED", "Malformed 2D sweep payload rejected: " + nativeErrs[0]);
                return;
              }
              if (data.force_budget_status !== "COMPUTED" || !data.force_budget) {
                terminateSweep(
                  "PARTIAL_ABORTED_ERROR",
                  String(data.force_budget_status || "FORCE_BUDGET_WITHHELD"),
                  data.force_budget_diagnostic || ("Primary force budget withheld (" + String(data.force_budget_status) + ") at W = " + String(widthMm) + " mm.")
                );
                return;
              }

              var fb = data.force_budget;
              // V2B-R1-F2: Require strict BALANCED_WITHIN_TOLERANCE & finite 0 <= |F_net| < 1e-4 N/m at every step
              if (!isBalancedSweepForceBudget(fb)) {
                sweepSteps[stepIdx] = {
                  box_width_m: widthM,
                  status: "UNBALANCED_CLOSURE_FAILED",
                  value: null,
                  enclosure_fx_n_per_m: fb.enclosure_reaction_fx_n_per_m,
                  enclosure_fy_n_per_m: fb.enclosure_reaction_fy_n_per_m,
                  dut_net_fx_n_per_m: fb.left_electrode_fx_n_per_m + fb.right_electrode_fx_n_per_m,
                  dut_net_fy_n_per_m: fb.left_electrode_fy_n_per_m + fb.right_electrode_fy_n_per_m,
                  residual_norm_n_per_m: fb.net_electrostatic_force_norm_n_per_m,
                  force_closure_status: fb.force_closure_status,
                  is_force_balanced_to_tolerance: Boolean(fb.is_force_balanced_to_tolerance),
                  reason_code: "UNBALANCED_EXCEEDS_TOLERANCE",
                  note: "Force closure norm exceeded 1e-4 N/m threshold; verified completion withheld.",
                  request_id: data.request_id,
                  input_fingerprint: data.input_fingerprint
                };
                terminateSweep(
                  "PARTIAL_ABORTED_UNBALANCED",
                  "UNBALANCED_EXCEEDS_TOLERANCE",
                  "Step W = " + String(widthMm) + " mm failed force-closure balance gate (|F_net| = " +
                    fmtSci(fb.net_electrostatic_force_norm_n_per_m, "N/m") + " >= 1.000e-4 N/m; " +
                    String(fb.force_closure_status || "UNBALANCED_EXCEEDS_TOLERANCE") +
                    "). Sweep halted and verified trend withheld."
                );
                return;
              }

              sweepSteps[stepIdx] = {
                box_width_m: widthM,
                status: "COMPUTED",
                value: null,
                enclosure_fx_n_per_m: fb.enclosure_reaction_fx_n_per_m,
                enclosure_fy_n_per_m: fb.enclosure_reaction_fy_n_per_m,
                dut_net_fx_n_per_m: fb.left_electrode_fx_n_per_m + fb.right_electrode_fx_n_per_m,
                dut_net_fy_n_per_m: fb.left_electrode_fy_n_per_m + fb.right_electrode_fy_n_per_m,
                residual_norm_n_per_m: fb.net_electrostatic_force_norm_n_per_m,
                force_closure_status: fb.force_closure_status,
                is_force_balanced_to_tolerance: true,
                origin_transport: "live",
                reason_code: null,
                note: null,
                request_id: data.request_id,
                input_fingerprint: data.input_fingerprint
              };

              if (stepIdx + 1 < cfg.box_widths_m.length) {
                renderClearanceSweepUI();
                executeSweepStep(stepIdx + 1, 0, Date.now() + cfg.step_deadline_ms);
              } else {
                var doneTok = sweepOwnerToken;
                sweepOwnerToken = null;
                if (doneTok !== null && window.__v1SolverUI && typeof window.__v1SolverUI.endExternalSweepCoordination === "function") {
                  window.__v1SolverUI.endExternalSweepCoordination(doneTok);
                }
                // V2B-R1-F2: Verify actual observed monotonic decay before declaring verified decay completion
                if (isMonotonicEnclosureDecay(sweepSteps)) {
                  sweepState = "COMPLETED";
                  sweepDiagnostic = "All 3 live 2D clearance points (80, 120, 160 mm at n = 101) balanced within < 1.000e-4 N/m and verified.";
                } else {
                  var m80 = Math.abs(sweepSteps[0].enclosure_fx_n_per_m).toExponential(2);
                  var m120 = Math.abs(sweepSteps[1].enclosure_fx_n_per_m).toExponential(2);
                  var m160 = Math.abs(sweepSteps[2].enclosure_fx_n_per_m).toExponential(2);
                  sweepState = "COMPLETED_ANOMALOUS_NONMONOTONIC";
                  sweepDiagnostic =
                    "Observed |F_enc,x| values (" + m80 + " -> " + m120 + " -> " + m160 +
                    " N/m) did NOT decrease monotonically across 80 -> 120 -> 160 mm; case-specific decay claim withheld.";
                }
                renderClearanceSweepUI();
              }
            },
            function () {
              if (!isSweepCurrent()) return;
              terminateSweep("PARTIAL_ABORTED_ERROR", "RESPONSE_READ_ERROR", "Failed to read sweep response body at W = " + String(widthMm) + " mm.");
            }
          );
        },
        function (err) {
          releaseAttemptOwnership();
          if (!isSweepCurrent()) return;
          if (err && err.name === "AbortError") return;
          terminateSweep(
            "PARTIAL_ABORTED_ERROR",
            "NETWORK_ERROR",
            "Network failure during clearance sweep (" + (err && err.message ? err.message : "network error") + ")."
          );
        }
      );
    }

    executeSweepStep(0, 0, Date.now() + Data.CLEARANCE_SWEEP_CONFIG.step_deadline_ms);
    return true;
  }

  function bindEvents() {
    var tabA = el("v2-surface-tab-a");
    var tabB = el("v2-surface-tab-b");
    if (tabA) {
      tabA.addEventListener("click", function () { selectSurface("surface_a"); });
      tabA.addEventListener("keydown", function (ev) {
        if (ev.key === "ArrowRight" || ev.key === "ArrowLeft") {
          ev.preventDefault();
          selectSurface("surface_b");
          if (tabB) tabB.focus();
        }
      });
    }
    if (tabB) {
      tabB.addEventListener("click", function () { selectSurface("surface_b"); });
      tabB.addEventListener("keydown", function (ev) {
        if (ev.key === "ArrowRight" || ev.key === "ArrowLeft") {
          ev.preventDefault();
          selectSurface("surface_a");
          if (tabA) tabA.focus();
        }
      });
    }

    var chk3D = el("v2-toggle-3d-boundaries");
    if (chk3D) {
      chk3D.addEventListener("change", function () {
        show3DBoundaryOverlay = Boolean(chk3D.checked);
        syncOverlaysWithContext(lastV1State);
      });
    }

    var chk2D = el("v2-toggle-2d-contours");
    if (chk2D) {
      chk2D.addEventListener("change", function () {
        show2DContourOverlay = Boolean(chk2D.checked);
        syncOverlaysWithContext(lastV1State);
      });
    }

    // Quick context buttons inside Surface B (delegate strictly to V1 setMode, never bypassing Chapter 5 exit)
    document.querySelectorAll(".v2-context-jump-btn").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var mode = btn.dataset.v2JumpMode;
        if (window.__v1SolverUI && typeof window.__v1SolverUI.setMode === "function") {
          window.__v1SolverUI.setMode(mode);
        }
      });
    });

    // Slice V2-B: Comparator control listeners
    [
      "v2-comp-ion-regime",
      "v2-comp-ion-current",
      "v2-comp-ion-gap",
      "v2-comp-ion-mobility",
      "v2-comp-wire-current",
      "v2-comp-wire-length",
      "v2-comp-wire-bfield",
      "v2-comp-photon-power",
      "v2-comp-exhaust-current",
      "v2-comp-exhaust-voltage",
      "v2-comp-exhaust-mass"
    ].forEach(function (id) {
      var ctrl = el(id);
      if (ctrl) {
        ctrl.addEventListener("input", renderComparators);
        ctrl.addEventListener("change", renderComparators);
      }
    });

    // Slice V2-B: Coordinated Live Clearance Sweep buttons
    var btnSweepRun = el("v2-sweep-btn-run");
    if (btnSweepRun) {
      btnSweepRun.addEventListener("click", function () {
        runLiveClearanceSweep();
      });
    }
    var btnSweepCancel = el("v2-sweep-btn-cancel");
    if (btnSweepCancel) {
      btnSweepCancel.addEventListener("click", function () {
        cancelLiveClearanceSweep();
      });
    }
  }

  function initV2ForceStoryUI() {
    renderStaticSections();
    renderNullControlTabs();
    selectNullControl(activeNullControlId, false);
    renderComparators();
    bindEvents();
    selectSurface("surface_a");

    if (window.__v1SolverUI) {
      if (typeof window.__v1SolverUI.setV2CanvasOverlayRenderer === "function") {
        window.__v1SolverUI.setV2CanvasOverlayRenderer(draw2DBoundaryContours);
      }
      // Pull-on-mount synchronous read (§7.1.1)
      if (typeof window.__v1SolverUI.getState === "function") {
        renderSnapshot(window.__v1SolverUI.getState(), "init");
      }
      // Register synchronous push subscriber (§7.1.1)
      if (typeof window.__v1SolverUI.subscribe === "function") {
        window.__v1SolverUI.subscribe(function (evt) {
          if (evt && evt.state) {
            renderSnapshot(evt.state, evt.eventType);
          }
        });
      }
    } else {
      renderSnapshot(null, "init");
    }

    window.__v2ForceStoryUI = {
      getSnapshot: function () {
        return lastSnapshot;
      },
      getState: function () {
        return {
          activeSurface: activeSurface,
          show3DBoundaryOverlay: show3DBoundaryOverlay,
          show2DContourOverlay: show2DContourOverlay,
          lastRenderedV2Generation: lastRenderedV2Generation,
          lastEventType: lastEventType,
          lastDrawn2DContours: lastDrawn2DContours,
          lastValidationErrors: lastValidationErrors.slice(),
          activeNullControlId: activeNullControlId,
          sweepState: sweepState,
          snapshot: lastSnapshot
        };
      },
      selectSurface: selectSurface,
      set3DBoundaryOverlay: function (visible) {
        show3DBoundaryOverlay = Boolean(visible);
        syncOverlaysWithContext(lastV1State);
      },
      set2DContourOverlay: function (visible) {
        show2DContourOverlay = Boolean(visible);
        syncOverlaysWithContext(lastV1State);
      },
      getSweepState: function () {
        var v1 = window.__v1SolverUI && typeof window.__v1SolverUI.getState === "function" ? window.__v1SolverUI.getState() : lastV1State;
        var isOffline = Boolean(!v1 || v1.transportMode === "offline");
        return {
          state: sweepState,
          generation: sweepGeneration,
          transportEpoch: sweepTransportEpoch,
          ownerToken: sweepOwnerToken,
          hasInFlightFetch: activeSweepFetchAttemptId !== null,
          diagnostic: sweepDiagnostic,
          steps: sweepSteps.map(function (s) { return Object.assign({}, s); }),
          trendSummaryVisible: isTrendSummaryAllowed(isOffline)
        };
      },
      runLiveClearanceSweep: runLiveClearanceSweep,
      cancelLiveClearanceSweep: cancelLiveClearanceSweep,
      selectNullControl: function (id) {
        selectNullControl(id, false);
      },
      getNullControlState: function () {
        return {
          activeId: activeNullControlId,
          controlIds: Data.NULL_CONTROL_MATRIX.map(function (nc) { return nc.id; })
        };
      },
      getComparatorResults: function () {
        return lastComparatorResults ? JSON.parse(JSON.stringify(lastComparatorResults)) : null;
      },
      renderComparators: renderComparators
    };
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initV2ForceStoryUI);
  } else {
    initV2ForceStoryUI();
  }
})();
