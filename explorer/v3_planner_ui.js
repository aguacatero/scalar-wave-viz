/**
 * Propulsion Explorer V3-B — Provisional Test-Article Planner UI & Four-State Inspector
 *
 * Implements Slice V3-B of docs/V3_TEST_ARTICLE_PLANNER_SPEC.md (§5.1–§5.3, §7.1(2)):
 * - Explicit Four-State Machine: INITIAL | VALID | INVALID | UNAVAILABLE
 *   with synchronous clearing of all stale numeric/table content on INVALID or UNAVAILABLE.
 * - Hardcoded static governance & mandatory safety disclaimers (NEVER read from untrusted payload).
 * - Dual-embodiment selector: FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE (9 blades) vs
 *   FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC (1 blade).
 * - Sub-view 1: Interactive 3D component-linked 19-parameter provenance ledger, 5 provenance
 *   badges, 9 planner categories, explicit UNKNOWN / OMITTED IN PATENT badges for all 4 null
 *   parameters, source_reference_nominal_si vs patent_nominal_si vs model_consumed_si distinction,
 *   and isolated expandable <details> for D_enclosure's non-physical 0.025 m modeling surrogate.
 * - Sub-view 2: Four omitted parameters, substantive Eq. 4 & Eq. 11 contested-derivation proof
 *   obligations, and qualitative governance disclosures (ZERO P2 computational diagnostic numbers).
 * - Sub-view 3: Static placeholder READINESS_PLANNER_UNAVAILABLE_PENDING_V3_C (V3-C boundary).
 * - Sub-view 4: Static disabled placeholder EXPORT_UNAVAILABLE_PENDING_V3_D (V3-D boundary).
 * - Chapter 5 scalar-wave contrast isolation (zero /api/v1/* traffic).
 * - Zero network calls; 100% offline file:// compatible.
 */
(function () {
  "use strict";

  var EMBODIMENT_FIG21 = "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE";
  var EMBODIMENT_FIGS48 = "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC";
  var SUBVIEW_IDS = ["inspector", "governance", "readiness", "export"];

  // 3D scene component -> linked US11511891B2 parameter symbols
  var COMPONENT_TO_SYMBOLS = {
    blade_electrode: ["V", "P", "N", "T1", "Q", "S", "S1", "T", "M", "O", "W_base", "r_tip"],
    ground_electrode: ["S", "S1", "T", "T2", "O", "W_gnd"],
    dielectric_block: ["epsilon_r", "tan_delta", "U"],
    support_mount: ["V", "wiring_geometry", "W_base"],
    enclosure_walls: ["D_enclosure", "U"],
  };

  var PROVENANCE_BADGE_META = {
    PATENT_EXPLICIT_VALUE: { label: "PATENT EXPLICIT", cls: "v3-badge-explicit" },
    DERIVED_FROM_PATENT: { label: "DERIVED FROM PATENT", cls: "v3-badge-derived" },
    EXTERNAL_ESTIMATE_FOR_UNSPECIFIED: {
      label: "EXTERNAL ESTIMATE (WHAT-IF)",
      cls: "v3-badge-estimate",
    },
    MODELING_ASSUMPTION: { label: "MODELING ASSUMPTION (WHAT-IF)", cls: "v3-badge-assumption" },
    PATENT_OMITTED_UNKNOWN: { label: "OMITTED / UNKNOWN", cls: "v3-badge-omitted" },
  };

  var state = {
    plannerState: "INITIAL", // INITIAL | VALID | INVALID | UNAVAILABLE
    selectedEmbodimentId: EMBODIMENT_FIG21,
    activeSubView: "inspector",
    activeComponentFilter: "all",
    activeCategoryFilter: "all",
    activeProvenanceFilter: "all",
    primaryErrorCode: null,
    errors: [],
    validatedBundle: null,
    isWaveIsolated: false,
  };

  function el(id) {
    return document.getElementById(id);
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function fmtNullableSi(val, units) {
    if (val === null || val === undefined) return "null";
    return String(val) + (units && units !== "dimensionless" ? " " + units : "");
  }

  function clearProjectedDomSynchronously() {
    var idsToClear = [
      "v3-emb-summary",
      "v3-param-count",
      "v3-param-list",
      "v3-category-list",
      "v3-omitted-list",
      "v3-eq-obligations-list",
      "v3-gov-disclosures-list",
    ];
    for (var i = 0; i < idsToClear.length; i++) {
      var node = el(idsToClear[i]);
      if (node) node.innerHTML = "";
    }
    var catSelect = el("v3-category-filter");
    if (catSelect) {
      catSelect.innerHTML = '<option value="all">All 9 Categories</option>';
      catSelect.value = "all";
    }
  }

  function syncExportPlaceholderState() {
    var box = el("v3-export-placeholder");
    var badge = el("v3-export-status-badge");
    var btnJson = el("v3-btn-export-json");
    var btnMd = el("v3-btn-export-md");

    var exportCode = "EXPORT_UNAVAILABLE_PENDING_V3_D";
    if (state.plannerState === "INITIAL") {
      exportCode = "EXPORT_BLOCKED_NOT_VALID";
    } else if (state.plannerState === "INVALID" || state.plannerState === "UNAVAILABLE") {
      exportCode = "EXPORT_BLOCKED_INVALID_OR_UNAVAILABLE_STATE";
    }

    if (box) box.setAttribute("data-export-status", exportCode);
    if (badge) badge.textContent = exportCode;
    if (btnJson) {
      btnJson.disabled = true;
      btnJson.setAttribute("aria-disabled", "true");
    }
    if (btnMd) {
      btnMd.disabled = true;
      btnMd.setAttribute("aria-disabled", "true");
    }
  }

  function syncStateBanner() {
    var panel = el("tab-v3-planner");
    if (panel) panel.setAttribute("data-planner-state", state.plannerState);

    var banner = el("v3-state-banner");
    var title = el("v3-state-title");
    var detail = el("v3-state-detail");
    var errBox = el("v3-state-errors");
    if (!banner || !title || !detail || !errBox) return;

    banner.className = "v3-state-banner";
    if (state.plannerState === "INITIAL") {
      banner.classList.add("v3-state-initial");
      title.textContent = "INITIALIZING PLANNER PROVENANCE...";
      detail.textContent =
        "Validating offline dual-embodiment bundle and pinned Unicode 16.0.0 tables.";
      errBox.textContent = "";
      errBox.classList.add("hidden");
    } else if (state.plannerState === "VALID") {
      banner.classList.add("v3-state-valid");
      title.textContent = "PLANNER PROVENANCE VALID (V3-A VERIFIED)";
      detail.textContent =
        "Both US11511891B2 embodiments passed Phase 0, Phase 1, and pinned SHA-256 Phase 2 verification offline with zero P2 computational outputs.";
      errBox.textContent = "";
      errBox.classList.add("hidden");
    } else if (state.plannerState === "INVALID") {
      banner.classList.add("v3-state-invalid");
      title.textContent = "PLANNER PROVENANCE INVALID";
      detail.textContent =
        "Integrity check failed. All projected parameter numbers and tables have been synchronously cleared; zero is never substituted for invalid data.";
      errBox.textContent =
        "primary_error_code=" +
        String(state.primaryErrorCode || "UNKNOWN") +
        " | errors=[" +
        state.errors.join(", ") +
        "]";
      errBox.classList.remove("hidden");
    } else {
      banner.classList.add("v3-state-unavailable");
      title.textContent = "PLANNER PROVENANCE UNAVAILABLE";
      detail.textContent =
        "Offline planner bundle or pinned Unicode 16.0.0 table is absent or unreadable. All parameter tables have been cleared; unavailable data is never shown as 0.";
      errBox.textContent =
        "primary_error_code=" +
        String(state.primaryErrorCode || "BUNDLE_UNAVAILABLE") +
        " | errors=[" +
        (state.errors.length ? state.errors.join(", ") : "BUNDLE_UNAVAILABLE") +
        "]";
      errBox.classList.remove("hidden");
    }
    syncExportPlaceholderState();
  }

  function getActiveValidatedAsset() {
    if (state.plannerState !== "VALID" || !state.validatedBundle) return null;
    return state.validatedBundle.assets_by_embodiment[state.selectedEmbodimentId] || null;
  }

  function renderValidAssetContent() {
    var asset = getActiveValidatedAsset();
    if (!asset) {
      clearProjectedDomSynchronously();
      return;
    }

    // 1. Embodiment summary
    var embSummary = el("v3-emb-summary");
    if (embSummary) {
      embSummary.innerHTML =
        "<strong>Selected Embodiment:</strong> <code>" +
        escapeHtml(asset.embodiment_id) +
        "</code> &bull; <strong>Blades (num_blades):</strong> " +
        escapeHtml(String(asset.num_blades)) +
        " &bull; <strong>Schema:</strong> <code>" +
        escapeHtml(asset.schema_version) +
        "</code> &bull; <strong>Pinned Digest:</strong> <code>" +
        escapeHtml(asset.projection_payload_sha256.slice(0, 16)) +
        "&hellip;</code>";
    }

    // 2. Populate 9-category dropdown preserving current selection if valid
    var catSelect = el("v3-category-filter");
    if (catSelect) {
      var prevCat = state.activeCategoryFilter;
      var optsHtml = '<option value="all">All 9 Categories</option>';
      for (var ci = 0; ci < asset.planner_categories.length; ci++) {
        var c = asset.planner_categories[ci];
        optsHtml +=
          '<option value="' +
          escapeHtml(c.category_id) +
          '">' +
          escapeHtml(c.category_label) +
          " (" +
          c.linked_symbols.length +
          ")</option>";
      }
      catSelect.innerHTML = optsHtml;
      catSelect.value = prevCat;
      if (catSelect.value !== prevCat) {
        state.activeCategoryFilter = "all";
        catSelect.value = "all";
      }
    }

    // 3. Filter and render 19-parameter provenance ledger
    var compSyms =
      state.activeComponentFilter === "all"
        ? null
        : COMPONENT_TO_SYMBOLS[state.activeComponentFilter] || null;

    var filtered = asset.parameters.filter(function (p) {
      if (compSyms && compSyms.indexOf(p.symbol) === -1) return false;
      if (
        state.activeCategoryFilter !== "all" &&
        p.planner_categories.indexOf(state.activeCategoryFilter) === -1
      ) {
        return false;
      }
      if (
        state.activeProvenanceFilter !== "all" &&
        p.provenance_category !== state.activeProvenanceFilter
      ) {
        return false;
      }
      return true;
    });

    var countNode = el("v3-param-count");
    if (countNode) {
      countNode.textContent =
        "Showing " +
        filtered.length +
        " of " +
        asset.parameters.length +
        " validated provenance records (4 patent-omitted unknowns strictly null).";
    }

    var paramList = el("v3-param-list");
    if (paramList) {
      paramList.innerHTML = filtered
        .map(function (p) {
          var meta = PROVENANCE_BADGE_META[p.provenance_category] || {
            label: p.provenance_category,
            cls: "",
          };
          var isOmitted = p.provenance_category === "PATENT_OMITTED_UNKNOWN";
          var charterBadges = p.charter_categories
            .map(function (cc) {
              return '<span class="v3-mini-badge">' + escapeHtml(cc) + "</span>";
            })
            .join("");

          var overrideHtml = "";
          if (p.is_override_from_source_reference_nominal && p.override_context) {
            overrideHtml =
              "<li><strong>Embodiment Override:</strong> " +
              escapeHtml(String(p.override_context.source_reference_nominal_si)) +
              " &rarr; " +
              escapeHtml(String(p.override_context.consumed_value_si)) +
              " (" +
              escapeHtml(p.override_context.override_reason) +
              ")</li>";
          }

          var surrogateHtml = "";
          if (p.modeling_surrogate_disclosure) {
            var sd = p.modeling_surrogate_disclosure;
            surrogateHtml =
              '<details class="v3-surrogate-details">' +
              "<summary>Non-Physical Modeling Surrogate Disclosure (Strictly Segregated)</summary>" +
              '<ul class="v3-kv-list">' +
              "<li><strong>Scope:</strong> <code>" +
              escapeHtml(sd.surrogate_scope) +
              "</code></li>" +
              "<li><strong>Surrogate Value:</strong> " +
              escapeHtml(String(sd.surrogate_value_si) + " " + sd.units) +
              "</li>" +
              "<li><strong>Note:</strong> " +
              escapeHtml(sd.note) +
              "</li>" +
              "</ul></details>";
          }

          return (
            '<article class="v3-param-card' +
            (isOmitted ? " v3-param-omitted" : "") +
            '" data-symbol="' +
            escapeHtml(p.symbol) +
            '" data-provenance="' +
            escapeHtml(p.provenance_category) +
            '">' +
            '<div class="v3-param-head">' +
            '<span class="v3-param-sym">' +
            escapeHtml(p.symbol) +
            "</span>" +
            '<span class="v3-mini-badge ' +
            meta.cls +
            '">' +
            escapeHtml(meta.label) +
            "</span>" +
            "</div>" +
            '<p class="v3-param-name">' +
            escapeHtml(p.name) +
            "</p>" +
            '<p class="v3-param-val">' +
            escapeHtml(p.display_value) +
            "</p>" +
            '<div class="v3-badge-row">' +
            charterBadges +
            '<span class="v3-mini-badge">Units: ' +
            escapeHtml(p.units) +
            "</span>" +
            "</div>" +
            '<details class="v3-param-details">' +
            "<summary>Provenance, Nominals &amp; Limitations</summary>" +
            '<ul class="v3-kv-list">' +
            "<li><strong>source_reference_nominal_si:</strong> " +
            escapeHtml(fmtNullableSi(p.source_reference_nominal_si, p.units)) +
            "</li>" +
            "<li><strong>patent_nominal_si:</strong> " +
            escapeHtml(fmtNullableSi(p.patent_nominal_si, p.units)) +
            "</li>" +
            "<li><strong>model_consumed_si:</strong> " +
            escapeHtml(fmtNullableSi(p.model_consumed_si, p.units)) +
            "</li>" +
            "<li><strong>planner_value_si:</strong> " +
            escapeHtml(fmtNullableSi(p.planner_value_si, p.units)) +
            "</li>" +
            overrideHtml +
            "<li><strong>missing_info_status:</strong> <code>" +
            escapeHtml(p.missing_info_status) +
            "</code></li>" +
            "<li><strong>Source Citation:</strong> " +
            escapeHtml(p.source_citation) +
            "</li>" +
            "<li><strong>Known Limitations:</strong> " +
            escapeHtml(p.known_limitations) +
            "</li>" +
            "</ul></details>" +
            surrogateHtml +
            "</article>"
          );
        })
        .join("");
    }

    // 4. Nine planner categories summary
    var catList = el("v3-category-list");
    if (catList) {
      catList.innerHTML = asset.planner_categories
        .map(function (c) {
          return (
            '<div class="v3-info-card" data-category-id="' +
            escapeHtml(c.category_id) +
            '">' +
            "<strong>" +
            escapeHtml(c.category_label) +
            "</strong> (<code>" +
            escapeHtml(c.category_id) +
            "</code>)" +
            "<p>" +
            escapeHtml(c.recorded_scope_summary) +
            "</p>" +
            "<p><strong>Boundary:</strong> " +
            escapeHtml(c.missing_input_and_safety_boundary) +
            "</p>" +
            "</div>"
          );
        })
        .join("");
    }

    // 5. Sub-view 2: Four omitted parameters
    var omittedList = el("v3-omitted-list");
    if (omittedList) {
      var omitted = asset.parameters.filter(function (p) {
        return p.provenance_category === "PATENT_OMITTED_UNKNOWN";
      });
      omittedList.innerHTML = omitted
        .map(function (p) {
          return (
            '<div class="v3-param-card v3-param-omitted" data-omitted-symbol="' +
            escapeHtml(p.symbol) +
            '">' +
            '<div class="v3-param-head"><span class="v3-param-sym">' +
            escapeHtml(p.symbol) +
            '</span><span class="v3-mini-badge v3-badge-omitted">OMITTED / UNKNOWN (null)</span></div>' +
            '<p class="v3-param-name">' +
            escapeHtml(p.name) +
            "</p>" +
            "<p>" +
            escapeHtml(p.known_limitations) +
            "</p>" +
            "</div>"
          );
        })
        .join("");
    }

    // 6. Sub-view 2: Eq. 4 & Eq. 11 contested-derivation proof obligations
    var eqList = el("v3-eq-obligations-list");
    if (eqList) {
      var obligations = asset.governance_and_scientific_disclosures.contested_derivation_proof_obligations;
      eqList.innerHTML = obligations
        .map(function (ob) {
          return (
            '<div class="v3-info-card" data-equation-ref="' +
            escapeHtml(ob.equation_ref) +
            '">' +
            '<div class="v3-param-head"><span class="v3-param-sym">' +
            escapeHtml(ob.equation_ref) +
            '</span><span class="v3-mini-badge v3-badge-estimate">' +
            escapeHtml(ob.disposition) +
            "</span></div>" +
            "<p>" +
            escapeHtml(ob.audit_summary) +
            "</p>" +
            "<p><strong>Source Contract:</strong> <code>" +
            escapeHtml(ob.source_contract) +
            "</code></p>" +
            "</div>"
          );
        })
        .join("");
    }

    // 7. Sub-view 2: Qualitative governance status disclosures (ZERO P2 computational figures)
    var govList = el("v3-gov-disclosures-list");
    if (govList) {
      var g = asset.governance_and_scientific_disclosures;
      var sp = asset.source_provenance;
      var rows = [
        ["p2_computational_resolution_code", g.p2_computational_resolution_code],
        ["whole_body_thrust_code", g.whole_body_thrust_code],
        ["combined_uncertainty_rss_n", String(g.combined_uncertainty_rss_n)],
        ["conservative_uncertainty_linear_n", String(g.conservative_uncertainty_linear_n)],
        ["qualification_mode", g.qualification_mode],
        ["covariance_exception_enabled", String(g.covariance_exception_enabled)],
        ["v2_ui_3d_exodus_literal_preserved", g.v2_ui_3d_exodus_literal_preserved],
        [
          "explorer_p2_computational_integration_status",
          g.explorer_p2_computational_integration_status,
        ],
        [
          "physical_propulsion_validation_established",
          String(g.physical_propulsion_validation_established),
        ],
        ["computational_outputs_ingested", String(sp.computational_outputs_ingested)],
        ["p2_r18_documentary_evidence_path", sp.p2_r18_documentary_citation.evidence_path],
      ];
      govList.innerHTML =
        '<div class="v3-info-card"><ul class="v3-kv-list">' +
        rows
          .map(function (pair) {
            return (
              "<li><strong>" +
              escapeHtml(pair[0]) +
              ":</strong> <code>" +
              escapeHtml(pair[1]) +
              "</code></li>"
            );
          })
          .join("") +
        "</ul></div>";
    }
  }

  function revalidateFromRawJson(rawJsonText, options) {
    var Validator = window.V3PlannerValidator;
    if (!Validator || typeof Validator.validateV3PlannerBundleJsonText !== "function") {
      state.plannerState = "UNAVAILABLE";
      state.primaryErrorCode = "BUNDLE_UNAVAILABLE";
      state.errors = ["BUNDLE_UNAVAILABLE"];
      state.validatedBundle = null;
      clearProjectedDomSynchronously();
      syncStateBanner();
      return getState();
    }

    var res;
    try {
      res = Validator.validateV3PlannerBundleJsonText(rawJsonText, options || {});
    } catch (err) {
      // Fail closed on table integrity errors (missing/corrupted/mismatched V3_NFC_16_0_0_TABLES*)
      state.plannerState = "UNAVAILABLE";
      state.primaryErrorCode = "BUNDLE_UNAVAILABLE";
      state.errors = ["BUNDLE_UNAVAILABLE"];
      state.validatedBundle = null;
      clearProjectedDomSynchronously();
      syncStateBanner();
      return getState();
    }

    if (res.ok) {
      var parsed = Validator.parseStrictV3JsonText(rawJsonText, {
        engine: options && options.engine,
        requireObjectRoot: true,
      });
      if (parsed.error !== null || !parsed.value) {
        state.plannerState = "INVALID";
        state.primaryErrorCode = parsed.error || "BUNDLE_STRUCTURAL_SHAPE_INVALID";
        state.errors = [state.primaryErrorCode];
        state.validatedBundle = null;
        clearProjectedDomSynchronously();
        syncStateBanner();
        return getState();
      }
      state.plannerState = "VALID";
      state.primaryErrorCode = null;
      state.errors = [];
      state.validatedBundle = parsed.value;
      syncStateBanner();
      renderValidAssetContent();
      return getState();
    }

    if (res.primary_error_code === "BUNDLE_UNAVAILABLE") {
      state.plannerState = "UNAVAILABLE";
    } else {
      state.plannerState = "INVALID";
    }
    state.primaryErrorCode = res.primary_error_code;
    state.errors = res.errors.slice();
    state.validatedBundle = null;
    // Mandatory synchronous clearing of all previously rendered numeric/table content (§5.2)
    clearProjectedDomSynchronously();
    syncStateBanner();
    return getState();
  }

  function revalidateFromHostGlobals() {
    var Validator = window.V3PlannerValidator;
    if (!Validator) {
      return revalidateFromRawJson(null);
    }
    try {
      // Initialize/verify default private NFC engine from host globals (fail-closed if missing/mismatched)
      Validator.getDefaultNfcEngine();
    } catch (err) {
      state.plannerState = "UNAVAILABLE";
      state.primaryErrorCode = "BUNDLE_UNAVAILABLE";
      state.errors = ["BUNDLE_UNAVAILABLE"];
      state.validatedBundle = null;
      clearProjectedDomSynchronously();
      syncStateBanner();
      return getState();
    }
    return revalidateFromRawJson(window.V3_PLANNER_DATA_RAW_JSON);
  }

  function selectEmbodiment(embId) {
    if (embId !== EMBODIMENT_FIG21 && embId !== EMBODIMENT_FIGS48) return;
    state.selectedEmbodimentId = embId;
    var btn21 = el("v3-emb-fig21");
    var btn48 = el("v3-emb-figs48");
    if (btn21) {
      btn21.classList.toggle("active", embId === EMBODIMENT_FIG21);
      btn21.setAttribute("aria-pressed", embId === EMBODIMENT_FIG21 ? "true" : "false");
    }
    if (btn48) {
      btn48.classList.toggle("active", embId === EMBODIMENT_FIGS48);
      btn48.setAttribute("aria-pressed", embId === EMBODIMENT_FIGS48 ? "true" : "false");
    }
    if (state.plannerState === "VALID") {
      renderValidAssetContent();
    }
  }

  function selectSubView(subViewId) {
    if (SUBVIEW_IDS.indexOf(subViewId) === -1) return;
    state.activeSubView = subViewId;
    for (var i = 0; i < SUBVIEW_IDS.length; i++) {
      var sid = SUBVIEW_IDS[i];
      var isAct = sid === subViewId;
      var tab = el("v3-subtab-" + sid);
      var panel = el("v3-subpanel-" + sid);
      if (tab) {
        tab.classList.toggle("active", isAct);
        tab.setAttribute("aria-selected", isAct ? "true" : "false");
        tab.tabIndex = isAct ? 0 : -1;
      }
      if (panel) {
        panel.classList.toggle("hidden", !isAct);
      }
    }
  }

  function setComponentFilter(compId, highlight3D) {
    state.activeComponentFilter = compId || "all";
    var chips = document.querySelectorAll(".v3-comp-chip");
    for (var i = 0; i < chips.length; i++) {
      var isAct = chips[i].getAttribute("data-v3-comp") === state.activeComponentFilter;
      chips[i].classList.toggle("active", isAct);
      chips[i].setAttribute("aria-pressed", isAct ? "true" : "false");
    }
    if (
      highlight3D &&
      compId &&
      compId !== "all" &&
      window.__explorer &&
      typeof window.__explorer.selectComponent === "function" &&
      typeof window.__explorer.switchTab === "function"
    ) {
      window.__explorer.selectComponent(compId);
      // Keep Test-Article Planner tab active after syncing 3D mesh highlight
      window.__explorer.switchTab("tab-v3-planner");
    }
    if (state.plannerState === "VALID") {
      renderValidAssetContent();
    }
  }

  function setCategoryFilter(catId) {
    state.activeCategoryFilter = catId || "all";
    var sel = el("v3-category-filter");
    if (sel) sel.value = state.activeCategoryFilter;
    if (state.plannerState === "VALID") renderValidAssetContent();
  }

  function setProvenanceFilter(prov) {
    state.activeProvenanceFilter = prov || "all";
    var sel = el("v3-provenance-filter");
    if (sel) sel.value = state.activeProvenanceFilter;
    if (state.plannerState === "VALID") renderValidAssetContent();
  }

  function syncWaveIsolation(v1State) {
    var isWave = Boolean(v1State && v1State.activeViewContext === "scalar_wave_contrast");
    state.isWaveIsolated = isWave;
    var wavePanel = el("v3-wave-isolation-panel");
    var mainBody = el("v3-planner-main-content");
    if (wavePanel) wavePanel.classList.toggle("hidden", !isWave);
    if (mainBody) mainBody.classList.toggle("hidden", isWave);
  }

  function getState() {
    return {
      plannerState: state.plannerState,
      selectedEmbodimentId: state.selectedEmbodimentId,
      activeSubView: state.activeSubView,
      activeComponentFilter: state.activeComponentFilter,
      activeCategoryFilter: state.activeCategoryFilter,
      activeProvenanceFilter: state.activeProvenanceFilter,
      primaryErrorCode: state.primaryErrorCode,
      errors: state.errors.slice(),
      isWaveIsolated: state.isWaveIsolated,
    };
  }

  function bindEvents() {
    var btn21 = el("v3-emb-fig21");
    var btn48 = el("v3-emb-figs48");
    if (btn21) {
      btn21.addEventListener("click", function () {
        selectEmbodiment(EMBODIMENT_FIG21);
      });
    }
    if (btn48) {
      btn48.addEventListener("click", function () {
        selectEmbodiment(EMBODIMENT_FIGS48);
      });
    }

    // Keyboard-accessible 4-subview tablist (ArrowLeft / ArrowRight / Home / End)
    var subTabs = SUBVIEW_IDS.map(function (sid) {
      return el("v3-subtab-" + sid);
    }).filter(Boolean);

    subTabs.forEach(function (tab, idx) {
      tab.addEventListener("click", function () {
        selectSubView(tab.getAttribute("data-subview"));
      });
      tab.addEventListener("keydown", function (ev) {
        var nextIdx = null;
        if (ev.key === "ArrowRight") nextIdx = (idx + 1) % subTabs.length;
        else if (ev.key === "ArrowLeft") nextIdx = (idx - 1 + subTabs.length) % subTabs.length;
        else if (ev.key === "Home") nextIdx = 0;
        else if (ev.key === "End") nextIdx = subTabs.length - 1;
        if (nextIdx !== null) {
          ev.preventDefault();
          var target = subTabs[nextIdx];
          selectSubView(target.getAttribute("data-subview"));
          target.focus();
        }
      });
    });

    // Component filter chips (bidirectional 3D highlight sync)
    var chips = document.querySelectorAll(".v3-comp-chip");
    for (var i = 0; i < chips.length; i++) {
      (function (chip) {
        chip.addEventListener("click", function () {
          setComponentFilter(chip.getAttribute("data-v3-comp"), true);
        });
      })(chips[i]);
    }

    var catSel = el("v3-category-filter");
    if (catSel) {
      catSel.addEventListener("change", function () {
        setCategoryFilter(catSel.value);
      });
    }
    var provSel = el("v3-provenance-filter");
    if (provSel) {
      provSel.addEventListener("change", function () {
        setProvenanceFilter(provSel.value);
      });
    }

    // Subscribe to V1 solver UI for Chapter 5 scalar-wave isolation
    if (window.__v1SolverUI && typeof window.__v1SolverUI.subscribe === "function") {
      if (typeof window.__v1SolverUI.getState === "function") {
        syncWaveIsolation(window.__v1SolverUI.getState());
      }
      window.__v1SolverUI.subscribe(function (evt) {
        if (evt && evt.state) {
          syncWaveIsolation(evt.state);
        }
      });
    }
  }

  function init() {
    // Explicit INITIAL state before synchronous validation runs (§5.2)
    clearProjectedDomSynchronously();
    syncStateBanner();
    bindEvents();
    revalidateFromHostGlobals();
  }

  window.__v3PlannerUI = Object.freeze({
    getState: getState,
    selectEmbodiment: selectEmbodiment,
    selectSubView: selectSubView,
    setComponentFilter: setComponentFilter,
    setCategoryFilter: setCategoryFilter,
    setProvenanceFilter: setProvenanceFilter,
    revalidateFromRawJson: revalidateFromRawJson,
    revalidateFromHostGlobals: revalidateFromHostGlobals,
  });

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
