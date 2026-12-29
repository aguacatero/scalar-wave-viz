/* V3-A Provisional Test-Article & Experiment Planner — Zero-Dependency Offline JS Validator.
 *
 * Implements docs/V3_TEST_ARTICLE_PLANNER_SPEC.md (§1–§6, Slice V3-A ONLY):
 * - Pinned Unicode 16.0.0 NFC engine (V3-NFC-16.0.0) backed strictly by verified
 *   explorer/v3_nfc_16_0_0_tables.json / window.V3_NFC_16_0_0_TABLES* (58,493 bytes,
 *   SHA-256 7ff52849...) with private immutable numeric-code-point Maps and ZERO
 *   fallback to unversioned host built-in NFC.
 * - Pure-JS UTF-8 encoder & RFC 6234 SHA-256 (synchronous offline file:// support).
 * - Strict RFC 8259 raw JSON text parser enforcing RAW_DUPLICATE_JSON_KEY,
 *   NORMALIZED_KEY_COLLISION (via V3-NFC-16.0.0), paired-surrogate decoding before
 *   INVALID_UNICODE_SURROGATE, and IEEE-754 binary64 input-domain representability
 *   (INVALID_NON_FINITE_OR_TYPE).
 * - Named canonical JSON serializer V3-CANON-JSON-1.0 (exact integer Case 2 via
 *   BigInt(x).toString(10) for 1 <= |x| < 1e21, ECMA-262 Case 3, UTF-16 key sort,
 *   exact array order & duplicate preservation).
 * - Single deterministic three-phase production validation pipeline (Phase 0,
 *   Phase 1 P1/P0_EXTRA/P2-P7 with suppression rules S1-S4, Phase 2 P8) and total
 *   bundle validation (validateV3PlannerBundleJsonText) with zero partial acceptance.
 *
 * Exclusions (Slice V3-A): zero UI code, zero exporters, zero P2 computational outputs.
 * WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED.
 */
(function (root, factory) {
  "use strict";
  var api = factory(root);
  if (typeof module === "object" && module.exports) {
    module.exports = api;
  }
  if (root && typeof root === "object") {
    root.V3PlannerValidator = api;
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function (globalRoot) {
  "use strict";

  // -------------------------------------------------------------------------
  // Pinned Constants, Trust Roots, Deny-List & Error Precedence
  // -------------------------------------------------------------------------

  var PINNED_UNICODE_VERSION = "16.0.0";
  var PINNED_UCD_UNICODE_DATA_SHA256 =
    "ff58e5823bd095166564a006e47d111130813dcf8bf234ef79fa51a870edb48f";
  var PINNED_UCD_COMP_EXCL_SHA256 =
    "89e83cf9cc8bef6c1f8bf77e42cf6f0341dfa42e66261f4dbe9b492e7a23c8ee";
  var PINNED_V3_NFC_TABLE_BYTE_LENGTH = 58493;
  var PINNED_V3_NFC_TABLE_SHA256 =
    "7ff52849c26136ffd7c4488cdbac73b6c11e7b260367b8107255e1b9c504ca1d";
  var PINNED_V3_NFC_CCC_COUNT = 934;
  var PINNED_V3_NFC_DECOMP_COUNT = 2081;
  var PINNED_V3_NFC_COMP_COUNT = 961;

  var EMBODIMENT_FIG21 = "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE";
  var EMBODIMENT_FIGS48 = "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC";
  var CANONICAL_EMBODIMENTS = Object.freeze([EMBODIMENT_FIG21, EMBODIMENT_FIGS48]);

  var PINNED_SOURCE_COMMIT_SHA = "2f6d47e6fe438d9504206edc8276fe54fce7963a";
  var PINNED_V3_SPEC_BLOB_SHA1 = "4fcc68a0bf06375ae7dd39c6d7e2181690d4c5ef";
  var PINNED_PATENT_GEOMETRY_BLOB_SHA1 = "18ae4dc40c59dbaaa6a985c6260f9435daa4e272";
  var PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT = Object.freeze({
    FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE:
      "6542f62c40cbc36c20adbf2f1c7e8fe23b96578dc7777e31aea22f0015f29238",
    FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC:
      "ed0ed022c91ec5d6ed18bfd34fe08661c2fbe0dfc0e61a6d8d514f296b69a3d9",
  });

  var DOC_FIXTURE_SOURCE_COMMIT_SHA = "1111111111111111111111111111111111111111";
  var DOC_FIXTURE_V3_SPEC_BLOB_SHA1 = "2222222222222222222222222222222222222222";
  var DOC_FIXTURE_PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT = Object.freeze({
    FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE:
      "9d0857d5c8386c4e9b85d4207f6b0805b98a80cc2dab7560c41631e64d7d30c4",
    FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC:
      "4d9973ca1f09ffe225680a79af8e6b88777f81ef09b670e62b7084d857afbd1d",
  });

  var PRODUCTION_TRUST_ROOT = Object.freeze({
    label: "PRODUCTION",
    source_commit_sha: PINNED_SOURCE_COMMIT_SHA,
    v3_spec_blob_sha1: PINNED_V3_SPEC_BLOB_SHA1,
    payload_sha256_by_embodiment: PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT,
  });

  var DOC_FIXTURE_TRUST_ROOT = Object.freeze({
    label: "DOCUMENTARY_FIXTURE_ONLY",
    source_commit_sha: DOC_FIXTURE_SOURCE_COMMIT_SHA,
    v3_spec_blob_sha1: DOC_FIXTURE_V3_SPEC_BLOB_SHA1,
    payload_sha256_by_embodiment: DOC_FIXTURE_PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT,
  });

  var MANDATORY_SAFETY_AND_NON_CONSTRUCTION_DISCLAIMER =
    "PROVISIONAL RESEARCH PLAN ONLY \u2014 NOT A MANUFACTURING SPECIFICATION, " +
    "FABRICATION DRAWING, OPERATIONAL HIGH-VOLTAGE PROCEDURE, OR SAFETY CERTIFICATION. " +
    "High-voltage electrostatic apparatuses (e.g., 25\u201340 kVDC) present severe lethal shock, " +
    "arc-flash, stored-energy capacitor discharge, X-ray/corona ozone, and dielectric-breakdown " +
    "hazards. Any future physical laboratory evaluation requires independent qualified " +
    "electrical-engineering, mechanical, and institutional laboratory/high-voltage safety " +
    "review and approval. P2 computational resolution remains NOT RESOLVED, and whole-body " +
    "thrust is NOT MEASURED / NOT ESTABLISHED.";

  var FORBIDDEN_P2_COMPUTATIONAL_KEYS = new Set([
    "partial_diagnostic_rss_n",
    "partial_diagnostic_linear_n",
    "partial_diagnostic_components_n",
    "partial_diagnostic_rss_display",
    "partial_diagnostic_linear_display",
    "partial_budget_status",
    "physical_discrimination_target_n",
    "blade_force_n",
    "ground_force_n",
    "dielectric_force_n",
    "wall_reaction_n",
    "h1_force_n",
    "solver_residual_n",
    "mesh_discretization_n",
    "domain_clearance_n",
    "axial_grid_sensitivity_estimate_n",
    "discrete_momentum_closure_n",
    "solver_linear_algebra_n",
    "force_budget",
    "convergence_metrics",
    "p2_solver_results",
  ]);

  var ERROR_PRECEDENCE_ORDER = [
    "BUNDLE_UNAVAILABLE",
    "RAW_DUPLICATE_JSON_KEY",
    "NORMALIZED_KEY_COLLISION",
    "INVALID_UNICODE_SURROGATE",
    "INVALID_NON_FINITE_OR_TYPE",
    "UNSUPPORTED_SCHEMA_VERSION",
    "BUNDLE_STRUCTURAL_SHAPE_INVALID",
    "BUNDLE_REQUIRED_EMBODIMENT_MISSING",
    "BUNDLE_UNEXPECTED_EMBODIMENT_KEY",
    "BUNDLE_EMBODIMENT_KEY_MISMATCH",
    "UNKNOWN_EMBODIMENT_ID",
    "ASSET_STRUCTURAL_SHAPE_INVALID",
    "UNAUTHORIZED_P2_COMPUTATIONAL_FIELD",
    "UNEXPECTED_EXTRA_KEY",
    "BLADE_COUNT_MISMATCH",
    "SOURCE_PROVENANCE_MISMATCH",
    "EMBODIMENT_PARAMETER_MISMATCH",
    "PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID",
    "ARRAY_ORDER_OR_SET_INVALID",
    "UNKNOWN_PARAMETER_COERCED",
    "OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION",
    "PARAMETER_TABLE_TAMPERED",
    "GOVERNANCE_DISCLOSURE_TAMPERED",
    "NULL_CONTROL_LINKAGE_TAMPERED",
    "MANDATORY_DISCLAIMER_OR_EPISTEMIC_TAMPERED",
    "PROJECTION_DIGEST_MISMATCH",
  ];
  var ERROR_PRECEDENCE_RANK = Object.create(null);
  for (var ei = 0; ei < ERROR_PRECEDENCE_ORDER.length; ei++) {
    ERROR_PRECEDENCE_RANK[ERROR_PRECEDENCE_ORDER[ei]] = ei + 1;
  }

  var CANONICAL_SYMBOL_ORDER = [
    "V", "P", "N", "T1", "Q", "S", "S1", "T", "T2", "M",
    "O", "W_gnd", "U", "W_base", "epsilon_r", "r_tip",
    "tan_delta", "D_enclosure", "wiring_geometry",
  ];
  var OMITTED_SYMBOLS = new Set(["r_tip", "tan_delta", "D_enclosure", "wiring_geometry"]);
  var EMBODIMENT_DIFF_SYMBOLS = new Set(["W_base", "epsilon_r"]);
  var EXPECTED_PROVENANCE_CATEGORY_COUNTS = {
    DERIVED_FROM_PATENT: 3,
    EXTERNAL_ESTIMATE_FOR_UNSPECIFIED: 2,
    MODELING_ASSUMPTION: 3,
    PATENT_EXPLICIT_VALUE: 7,
    PATENT_OMITTED_UNKNOWN: 4,
  };
  var CANONICAL_PLANNER_CATEGORY_IDS = [
    "geometry", "electrode_assembly", "dielectric", "electrical_input",
    "environment", "instrumentation", "confounders", "evidence_grade", "safety",
  ];
  var CANONICAL_NULL_CONTROL_IDS = [
    "NC-VAC", "NC-POL", "NC-FLIP", "NC-WALL", "NC-DUMMY", "NC-ISO",
  ];
  var CANONICAL_READINESS_ITEM_IDS = [
    "RR-01", "RR-02", "RR-03", "RR-04", "RR-05", "RR-06",
  ];

  var P4C_OWNED_FIELDS = new Set([
    "provenance_category",
    "planner_value_si",
    "source_reference_nominal_si",
    "patent_nominal_si",
    "model_consumed_si",
    "display_value",
    "missing_info_status",
    "blocks_physical_specification",
    "modeling_surrogate_disclosure",
  ]);
  var P4E_OWNED_FIELDS = new Set([
    "planner_value_si",
    "model_consumed_si",
    "display_value",
    "is_override_from_source_reference_nominal",
    "override_context",
  ]);

  // -------------------------------------------------------------------------
  // Pure-JS UTF-8 Encoder & RFC 6234 SHA-256 (Offline file:// Compatible)
  // -------------------------------------------------------------------------

  function encodeUtf8Bytes(str) {
    if (typeof str !== "string") {
      throw new TypeError("encodeUtf8Bytes requires string");
    }
    var bytes = [];
    for (var i = 0; i < str.length; i++) {
      var code = str.charCodeAt(i);
      if (code < 0x80) {
        bytes.push(code);
      } else if (code < 0x800) {
        bytes.push(0xc0 | (code >> 6), 0x80 | (code & 0x3f));
      } else if (code >= 0xd800 && code <= 0xdbff) {
        if (i + 1 >= str.length) {
          throw new Error("Lone high UTF-16 surrogate in UTF-8 encoding");
        }
        var low = str.charCodeAt(i + 1);
        if (low < 0xdc00 || low > 0xdfff) {
          throw new Error("Lone high UTF-16 surrogate in UTF-8 encoding");
        }
        i++;
        var cp = 0x10000 + ((code - 0xd800) << 10) + (low - 0xdc00);
        bytes.push(
          0xf0 | (cp >> 18),
          0x80 | ((cp >> 12) & 0x3f),
          0x80 | ((cp >> 6) & 0x3f),
          0x80 | (cp & 0x3f)
        );
      } else if (code >= 0xdc00 && code <= 0xdfff) {
        throw new Error("Lone low UTF-16 surrogate in UTF-8 encoding");
      } else {
        bytes.push(
          0xe0 | (code >> 12),
          0x80 | ((code >> 6) & 0x3f),
          0x80 | (code & 0x3f)
        );
      }
    }
    return new Uint8Array(bytes);
  }

  var SHA256_K = new Uint32Array([
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2,
  ]);

  function sha256BytesHex(data) {
    var bytes = data instanceof Uint8Array ? data : encodeUtf8Bytes(String(data));
    var len = bytes.length;
    var bitLenHi = Math.floor(len / 0x20000000);
    var bitLenLo = (len << 3) >>> 0;
    var paddedLen = ((len + 9 + 63) >> 6) << 6;
    var buf = new Uint8Array(paddedLen);
    buf.set(bytes, 0);
    buf[len] = 0x80;
    var view = new DataView(buf.buffer);
    view.setUint32(paddedLen - 8, bitLenHi, false);
    view.setUint32(paddedLen - 4, bitLenLo, false);

    var h0 = 0x6a09e667;
    var h1 = 0xbb67ae85;
    var h2 = 0x3c6ef372;
    var h3 = 0xa54ff53a;
    var h4 = 0x510e527f;
    var h5 = 0x9b05688c;
    var h6 = 0x1f83d9ab;
    var h7 = 0x5be0cd19;
    var w = new Uint32Array(64);

    for (var offset = 0; offset < paddedLen; offset += 64) {
      for (var i = 0; i < 16; i++) {
        w[i] = view.getUint32(offset + i * 4, false);
      }
      for (var j = 16; j < 64; j++) {
        var s0 = ((w[j - 15] >>> 7) | (w[j - 15] << 25)) ^
          ((w[j - 15] >>> 18) | (w[j - 15] << 14)) ^ (w[j - 15] >>> 3);
        var s1 = ((w[j - 2] >>> 17) | (w[j - 2] << 15)) ^
          ((w[j - 2] >>> 19) | (w[j - 2] << 13)) ^ (w[j - 2] >>> 10);
        w[j] = (w[j - 16] + s0 + w[j - 7] + s1) >>> 0;
      }
      var a = h0, b = h1, c = h2, d = h3, e = h4, f = h5, g = h6, h = h7;
      for (var k = 0; k < 64; k++) {
        var S1 = ((e >>> 6) | (e << 26)) ^ ((e >>> 11) | (e << 21)) ^ ((e >>> 25) | (e << 7));
        var ch = (e & f) ^ (~e & g);
        var t1 = (h + S1 + ch + SHA256_K[k] + w[k]) >>> 0;
        var S0 = ((a >>> 2) | (a << 30)) ^ ((a >>> 13) | (a << 19)) ^ ((a >>> 22) | (a << 10));
        var maj = (a & b) ^ (a & c) ^ (b & c);
        var t2 = (S0 + maj) >>> 0;
        h = g; g = f; f = e; e = (d + t1) >>> 0;
        d = c; c = b; b = a; a = (t1 + t2) >>> 0;
      }
      h0 = (h0 + a) >>> 0;
      h1 = (h1 + b) >>> 0;
      h2 = (h2 + c) >>> 0;
      h3 = (h3 + d) >>> 0;
      h4 = (h4 + e) >>> 0;
      h5 = (h5 + f) >>> 0;
      h6 = (h6 + g) >>> 0;
      h7 = (h7 + h) >>> 0;
    }

    var hs = [h0, h1, h2, h3, h4, h5, h6, h7];
    var hex = "";
    for (var m = 0; m < 8; m++) {
      var part = hs[m].toString(16);
      while (part.length < 8) {
        part = "0" + part;
      }
      hex += part;
    }
    return hex;
  }

  function v3Sha256Hex(textOrBytes) {
    return sha256BytesHex(textOrBytes);
  }

  // -------------------------------------------------------------------------
  // Pinned V3-NFC-16.0.0 Table Integrity & Portable UAX #15 Engine (§6.1(1)(h))
  // -------------------------------------------------------------------------

  function isPlainObject(val) {
    if (val === null || typeof val !== "object" || Array.isArray(val)) {
      return false;
    }
    var proto = Object.getPrototypeOf(val);
    return proto === Object.prototype || proto === null;
  }

  function compareUtf16(a, b) {
    return a < b ? -1 : a > b ? 1 : 0;
  }

  // Explicit ECMA-262 OrdinaryOwnPropertyKeys guard (§6.1(1)(h)):
  // NEVER call JSON.stringify(plainObject) directly because decimal-index keys
  // ("300", "1037") enumerate before hex keys ("101FD").
  function serializeCompactNfcTableJson(obj) {
    if (!isPlainObject(obj)) {
      throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: table root must be a plain object");
    }
    function emit(val) {
      if (isPlainObject(val)) {
        var keys = Object.keys(val).sort(compareUtf16);
        var parts = new Array(keys.length);
        for (var i = 0; i < keys.length; i++) {
          var k = keys[i];
          parts[i] = JSON.stringify(k) + ":" + emit(val[k]);
        }
        return "{" + parts.join(",") + "}";
      }
      if (Array.isArray(val)) {
        var arrParts = new Array(val.length);
        for (var j = 0; j < val.length; j++) {
          arrParts[j] = emit(val[j]);
        }
        return "[" + arrParts.join(",") + "]";
      }
      if (typeof val === "number" && Number.isInteger(val)) {
        return String(val);
      }
      if (typeof val === "string") {
        return JSON.stringify(val);
      }
      throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: unsupported value type in NFC table");
    }
    return emit(obj) + "\n";
  }

  function validateNfcTableSchemaAndCounts(parsed) {
    if (!isPlainObject(parsed)) {
      throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: parsed table must be a plain object");
    }
    var keys = Object.keys(parsed).sort(compareUtf16);
    var expectedTop = ["ccc", "comp", "decomp", "source_sha256", "unicode_version"];
    if (keys.length !== expectedTop.length) {
      throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: unexpected top-level key count");
    }
    for (var i = 0; i < expectedTop.length; i++) {
      if (keys[i] !== expectedTop[i]) {
        throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: unexpected top-level keys");
      }
    }
    if (parsed.unicode_version !== PINNED_UNICODE_VERSION) {
      throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: unicode_version mismatch");
    }
    var src = parsed.source_sha256;
    if (
      !isPlainObject(src) ||
      Object.keys(src).length !== 2 ||
      src["CompositionExclusions.txt"] !== PINNED_UCD_COMP_EXCL_SHA256 ||
      src["UnicodeData.txt"] !== PINNED_UCD_UNICODE_DATA_SHA256
    ) {
      throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: source_sha256 mismatch");
    }
    if (!isPlainObject(parsed.ccc) || !isPlainObject(parsed.decomp) || !isPlainObject(parsed.comp)) {
      throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: ccc/decomp/comp must be plain objects");
    }
    if (Object.keys(parsed.ccc).length !== PINNED_V3_NFC_CCC_COUNT) {
      throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: ccc count mismatch");
    }
    if (Object.keys(parsed.decomp).length !== PINNED_V3_NFC_DECOMP_COUNT) {
      throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: decomp count mismatch");
    }
    if (Object.keys(parsed.comp).length !== PINNED_V3_NFC_COMP_COUNT) {
      throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: comp count mismatch");
    }
  }

  function verifyNfcRawText(rawText) {
    if (typeof rawText !== "string") {
      throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: rawText must be a string");
    }
    var bytes = encodeUtf8Bytes(rawText);
    if (bytes.length !== PINNED_V3_NFC_TABLE_BYTE_LENGTH) {
      throw new Error(
        "V3_NFC_TABLE_INTEGRITY_ERROR: byte length " +
          bytes.length +
          " !== " +
          PINNED_V3_NFC_TABLE_BYTE_LENGTH
      );
    }
    var sha = sha256BytesHex(bytes);
    if (sha !== PINNED_V3_NFC_TABLE_SHA256) {
      throw new Error(
        "V3_NFC_TABLE_INTEGRITY_ERROR: sha256 " + sha + " !== " + PINNED_V3_NFC_TABLE_SHA256
      );
    }
    var parsed;
    try {
      parsed = JSON.parse(rawText);
    } catch (err) {
      throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: malformed JSON: " + err.message);
    }
    validateNfcTableSchemaAndCounts(parsed);
    return parsed;
  }

  function createV3Nfc16Engine(options) {
    if (!options || typeof options !== "object") {
      throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: missing table initialization options");
    }
    var hasRaw = options.rawJsonText !== undefined && options.rawJsonText !== null;
    var hasParsed = options.parsedObj !== undefined && options.parsedObj !== null;
    if (!hasRaw && !hasParsed) {
      throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: missing NFC table data");
    }

    var verifiedWire;
    if (hasRaw) {
      verifiedWire = verifyNfcRawText(options.rawJsonText);
      if (hasParsed) {
        // Dual-global consistency check (§6.1(1)(h), V3S-R8-L3):
        // Independently re-serialize parsedObj and require exact 58,493 B / 7ff52849... pin.
        var reserBoth = serializeCompactNfcTableJson(options.parsedObj);
        verifyNfcRawText(reserBoth);
      }
    } else {
      var reserOnly = serializeCompactNfcTableJson(options.parsedObj);
      verifiedWire = verifyNfcRawText(reserOnly);
    }

    // Representation A: private immutable numeric-code-point Maps (§6.1(1)(h), V3SC-R1-L1)
    var cccByCp = new Map();
    var cccKeys = Object.keys(verifiedWire.ccc);
    for (var i = 0; i < cccKeys.length; i++) {
      var hk = cccKeys[i];
      var cval = verifiedWire.ccc[hk];
      if (!Number.isInteger(cval) || cval < 1 || cval > 254) {
        throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: invalid ccc entry");
      }
      cccByCp.set(parseInt(hk, 16), cval);
    }

    var decompByCp = new Map();
    var decompKeys = Object.keys(verifiedWire.decomp);
    for (var j = 0; j < decompKeys.length; j++) {
      var dk = decompKeys[j];
      var seq = verifiedWire.decomp[dk];
      if (!Array.isArray(seq) || seq.length < 1 || seq.length > 2) {
        throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: invalid decomp entry");
      }
      decompByCp.set(parseInt(dk, 16), Object.freeze(seq.slice()));
    }

    // Nested Map<number, Map<number, number>> looked up via compByPair.get(starter)?.get(cp)
    var compByPair = new Map();
    var compKeys = Object.keys(verifiedWire.comp);
    for (var k = 0; k < compKeys.length; k++) {
      var pk = compKeys[k];
      var commaIdx = pk.indexOf(",");
      if (commaIdx <= 0) {
        throw new Error("V3_NFC_TABLE_INTEGRITY_ERROR: invalid comp pair key");
      }
      var starterCp = parseInt(pk.slice(0, commaIdx), 16);
      var secondCp = parseInt(pk.slice(commaIdx + 1), 16);
      var composedCp = verifiedWire.comp[pk];
      var inner = compByPair.get(starterCp);
      if (!inner) {
        inner = new Map();
        compByPair.set(starterCp, inner);
      }
      inner.set(secondCp, composedCp);
    }

    var S_BASE = 0xac00;
    var L_BASE = 0x1100;
    var V_BASE = 0x1161;
    var T_BASE = 0x11a7;
    var V_COUNT = 21;
    var T_COUNT = 28;
    var N_COUNT = V_COUNT * T_COUNT; // 588

    function decomposeCp(cp, out) {
      if (cp >= 0xac00 && cp <= 0xd7a3) {
        var sIndex = cp - S_BASE;
        var lCp = L_BASE + Math.floor(sIndex / N_COUNT);
        var vCp = V_BASE + Math.floor((sIndex % N_COUNT) / T_COUNT);
        var tCp = T_BASE + (sIndex % T_COUNT);
        out.push(lCp, vCp);
        if (tCp !== T_BASE) {
          out.push(tCp);
        }
        return;
      }
      var dseq = decompByCp.get(cp);
      if (dseq !== undefined) {
        for (var idx = 0; idx < dseq.length; idx++) {
          decomposeCp(dseq[idx], out);
        }
        return;
      }
      out.push(cp);
    }

    function lookupCcc(cp) {
      var c = cccByCp.get(cp);
      return c === undefined ? 0 : c;
    }

    function lookupComp(starter, cp) {
      var m = compByPair.get(starter);
      return m === undefined ? undefined : m.get(cp);
    }

    function normalize(str) {
      if (typeof str !== "string") {
        throw new TypeError("v3Nfc requires a string");
      }
      var isAscii = true;
      for (var aIdx = 0; aIdx < str.length; aIdx++) {
        if (str.charCodeAt(aIdx) > 0x7f) {
          isAscii = false;
          break;
        }
      }
      if (isAscii) {
        return str;
      }

      // 1. Decode scalar code points (rejecting lone surrogates) + recursive NFD
      var nfd = [];
      for (var sIdx = 0; sIdx < str.length; sIdx++) {
        var cu = str.charCodeAt(sIdx);
        var cp;
        if (cu >= 0xd800 && cu <= 0xdbff) {
          if (sIdx + 1 >= str.length) {
            throw new Error("INVALID_UNICODE_SURROGATE: lone high surrogate");
          }
          var low = str.charCodeAt(sIdx + 1);
          if (low < 0xdc00 || low > 0xdfff) {
            throw new Error("INVALID_UNICODE_SURROGATE: lone high surrogate");
          }
          sIdx++;
          cp = 0x10000 + ((cu - 0xd800) << 10) + (low - 0xdc00);
        } else if (cu >= 0xdc00 && cu <= 0xdfff) {
          throw new Error("INVALID_UNICODE_SURROGATE: lone low surrogate");
        } else {
          cp = cu;
        }
        decomposeCp(cp, nfd);
      }

      // 2. Canonical ordering of contiguous combining-mark runs (ccc > 0)
      var len = nfd.length;
      var i = 0;
      while (i < len) {
        if (lookupCcc(nfd[i]) > 0) {
          var j = i + 1;
          while (j < len && lookupCcc(nfd[j]) > 0) {
            j++;
          }
          if (j - i > 1) {
            // Stable insertion sort on contiguous combining run
            for (var p = i + 1; p < j; p++) {
              var keyCp = nfd[p];
              var keyCcc = lookupCcc(keyCp);
              var q = p - 1;
              while (q >= i && lookupCcc(nfd[q]) > keyCcc) {
                nfd[q + 1] = nfd[q];
                q--;
              }
              nfd[q + 1] = keyCp;
            }
          }
          i = j;
        } else {
          i++;
        }
      }

      // 3. Canonical composition (UAX #15 D115/D117)
      var out = [];
      var starterIdx = -1;
      var lastCcc = 0;
      for (var idx = 0; idx < len; idx++) {
        var cur = nfd[idx];
        var cc = lookupCcc(cur);
        if (starterIdx >= 0 && (lastCcc === 0 || lastCcc < cc)) {
          var starter = out[starterIdx];
          var composed;
          if (starter >= 0x1100 && starter <= 0x1112 && cur >= 0x1161 && cur <= 0x1175) {
            composed = S_BASE + ((starter - L_BASE) * V_COUNT + (cur - V_BASE)) * T_COUNT;
          } else if (
            starter >= 0xac00 &&
            starter <= 0xd7a3 &&
            (starter - S_BASE) % T_COUNT === 0 &&
            cur >= 0x11a8 &&
            cur <= 0x11c2
          ) {
            composed = starter + (cur - T_BASE);
          } else {
            composed = lookupComp(starter, cur);
          }
          if (composed !== undefined) {
            out[starterIdx] = composed;
            // UAX #15 D115/D117: leave lastCcc unchanged on successful composition
            continue;
          }
        }
        if (cc === 0) {
          starterIdx = out.length;
          lastCcc = 0;
        } else {
          lastCcc = cc;
        }
        out.push(cur);
      }

      // Encode scalar code points back to JS UTF-16 string
      var chunks = [];
      for (var o = 0; o < out.length; o += 4096) {
        chunks.push(String.fromCodePoint.apply(null, out.slice(o, o + 4096)));
      }
      return chunks.join("");
    }

    return Object.freeze({
      normalize: normalize,
      unicodeVersion: PINNED_UNICODE_VERSION,
      tableSha256: PINNED_V3_NFC_TABLE_SHA256,
    });
  }

  var _defaultEngine = null;

  function initDefaultEngineFromHost(hostObj) {
    var target = hostObj || globalRoot;
    var hasRaw =
      target &&
      typeof target === "object" &&
      target.V3_NFC_16_0_0_TABLES_RAW_JSON !== undefined &&
      target.V3_NFC_16_0_0_TABLES_RAW_JSON !== null;
    var hasParsed =
      target &&
      typeof target === "object" &&
      target.V3_NFC_16_0_0_TABLES !== undefined &&
      target.V3_NFC_16_0_0_TABLES !== null;

    if (hasRaw || hasParsed) {
      return createV3Nfc16Engine({
        rawJsonText: hasRaw ? target.V3_NFC_16_0_0_TABLES_RAW_JSON : undefined,
        parsedObj: hasParsed ? target.V3_NFC_16_0_0_TABLES : undefined,
      });
    }

    // Node.js fallback: load sibling explorer/v3_nfc_16_0_0_tables.json directly
    if (typeof require === "function" && typeof __dirname === "string") {
      var fs = require("fs");
      var path = require("path");
      var tablePath = path.join(__dirname, "v3_nfc_16_0_0_tables.json");
      var raw = fs.readFileSync(tablePath, "utf8");
      return createV3Nfc16Engine({ rawJsonText: raw });
    }

    throw new Error(
      "V3_NFC_TABLE_INTEGRITY_ERROR: window.V3_NFC_16_0_0_TABLES_RAW_JSON / V3_NFC_16_0_0_TABLES missing"
    );
  }

  function getDefaultNfcEngine() {
    if (_defaultEngine === null) {
      _defaultEngine = initDefaultEngineFromHost(globalRoot);
    }
    return _defaultEngine;
  }

  function v3Nfc(str, engine) {
    var eng = engine || getDefaultNfcEngine();
    return eng.normalize(str);
  }

  // -------------------------------------------------------------------------
  // Strict RFC 8259 Raw JSON Parser (§2.6.2, §6.1(1))
  // -------------------------------------------------------------------------

  function hasLoneSurrogate(str) {
    for (var i = 0; i < str.length; i++) {
      var cu = str.charCodeAt(i);
      if (cu >= 0xd800 && cu <= 0xdbff) {
        if (i + 1 >= str.length) {
          return true;
        }
        var low = str.charCodeAt(i + 1);
        if (low < 0xdc00 || low > 0xdfff) {
          return true;
        }
        i++;
      } else if (cu >= 0xdc00 && cu <= 0xdfff) {
        return true;
      }
    }
    return false;
  }

  function isHexChar(code) {
    return (
      (code >= 0x30 && code <= 0x39) ||
      (code >= 0x41 && code <= 0x46) ||
      (code >= 0x61 && code <= 0x66)
    );
  }

  function parseStrictV3JsonText(rawText, options) {
    var opts = options || {};
    var eng = opts.engine || getDefaultNfcEngine();
    var requireObjectRoot = Boolean(opts.requireObjectRoot);

    if (typeof rawText !== "string") {
      return { value: null, error: "INVALID_NON_FINITE_OR_TYPE" };
    }

    var n = rawText.length;
    var pos = 0;
    var hasRawDup = false;
    var hasNfcCollision = false;
    var hasSurrogate = false;
    var hasNonFiniteOrType = false;

    function SyntaxErr(msg) {
      this.message = msg;
    }

    function skipWs() {
      while (pos < n) {
        var c = rawText.charCodeAt(pos);
        if (c === 0x20 || c === 0x09 || c === 0x0a || c === 0x0d) {
          pos++;
        } else {
          break;
        }
      }
    }

    function parseHex4() {
      if (pos + 4 > n) {
        throw new SyntaxErr("Truncated \\u escape");
      }
      for (var i = 0; i < 4; i++) {
        if (!isHexChar(rawText.charCodeAt(pos + i))) {
          throw new SyntaxErr("Invalid hex digit in \\u escape");
        }
      }
      var val = parseInt(rawText.slice(pos, pos + 4), 16);
      pos += 4;
      return val;
    }

    function parseString() {
      if (pos >= n || rawText.charCodeAt(pos) !== 0x22) {
        throw new SyntaxErr("Expected opening quote");
      }
      pos++;
      var chars = [];
      var localSurrogate = false;
      while (pos < n) {
        var cu = rawText.charCodeAt(pos);
        if (cu === 0x22) {
          pos++;
          return { text: chars.join(""), hasSurrogate: localSurrogate };
        }
        if (cu < 0x20) {
          throw new SyntaxErr("Unescaped control character in JSON string");
        }
        if (cu === 0x5c) {
          pos++;
          if (pos >= n) {
            throw new SyntaxErr("Truncated escape sequence");
          }
          var esc = rawText.charCodeAt(pos);
          pos++;
          if (esc === 0x22) chars.push('"');
          else if (esc === 0x5c) chars.push("\\");
          else if (esc === 0x2f) chars.push("/");
          else if (esc === 0x62) chars.push("\b");
          else if (esc === 0x66) chars.push("\f");
          else if (esc === 0x6e) chars.push("\n");
          else if (esc === 0x72) chars.push("\r");
          else if (esc === 0x74) chars.push("\t");
          else if (esc === 0x75) {
            // Strict RFC 8259 §7: 4 hex digits only (rejects JS \u{...} immediately)
            var code = parseHex4();
            if (code >= 0xd800 && code <= 0xdbff) {
              if (
                pos + 6 <= n &&
                rawText.charCodeAt(pos) === 0x5c &&
                rawText.charCodeAt(pos + 1) === 0x75
              ) {
                var saved = pos;
                pos += 2;
                var low = parseHex4();
                if (low >= 0xdc00 && low <= 0xdfff) {
                  var scalar = 0x10000 + ((code - 0xd800) << 10) + (low - 0xdc00);
                  chars.push(String.fromCodePoint(scalar));
                } else {
                  pos = saved;
                  hasSurrogate = true;
                  localSurrogate = true;
                  chars.push(String.fromCharCode(code));
                }
              } else {
                hasSurrogate = true;
                localSurrogate = true;
                chars.push(String.fromCharCode(code));
              }
            } else if (code >= 0xdc00 && code <= 0xdfff) {
              hasSurrogate = true;
              localSurrogate = true;
              chars.push(String.fromCharCode(code));
            } else {
              chars.push(String.fromCharCode(code));
            }
          } else {
            throw new SyntaxErr("Invalid escape");
          }
        } else if (cu >= 0xd800 && cu <= 0xdbff) {
          if (pos + 1 < n) {
            var nextCu = rawText.charCodeAt(pos + 1);
            if (nextCu >= 0xdc00 && nextCu <= 0xdfff) {
              chars.push(rawText.slice(pos, pos + 2));
              pos += 2;
              continue;
            }
          }
          hasSurrogate = true;
          localSurrogate = true;
          chars.push(rawText.charAt(pos));
          pos++;
        } else if (cu >= 0xdc00 && cu <= 0xdfff) {
          hasSurrogate = true;
          localSurrogate = true;
          chars.push(rawText.charAt(pos));
          pos++;
        } else {
          chars.push(rawText.charAt(pos));
          pos++;
        }
      }
      throw new SyntaxErr("Unterminated JSON string");
    }

    function parseNumber() {
      var start = pos;
      if (pos < n && rawText.charCodeAt(pos) === 0x2d) {
        pos++;
      }
      if (pos >= n) {
        throw new SyntaxErr("Invalid number");
      }
      var c0 = rawText.charCodeAt(pos);
      if (c0 === 0x30) {
        pos++;
        if (pos < n && rawText.charCodeAt(pos) >= 0x30 && rawText.charCodeAt(pos) <= 0x39) {
          throw new SyntaxErr("Leading zero in JSON number");
        }
      } else if (c0 >= 0x31 && c0 <= 0x39) {
        while (pos < n && rawText.charCodeAt(pos) >= 0x30 && rawText.charCodeAt(pos) <= 0x39) {
          pos++;
        }
      } else {
        throw new SyntaxErr("Invalid number start");
      }

      var isDecimalOrExp = false;
      if (pos < n && rawText.charCodeAt(pos) === 0x2e) {
        isDecimalOrExp = true;
        pos++;
        if (pos >= n || rawText.charCodeAt(pos) < 0x30 || rawText.charCodeAt(pos) > 0x39) {
          throw new SyntaxErr("Invalid fractional digits");
        }
        while (pos < n && rawText.charCodeAt(pos) >= 0x30 && rawText.charCodeAt(pos) <= 0x39) {
          pos++;
        }
      }

      var expIdx = pos;
      if (pos < n && (rawText.charCodeAt(pos) === 0x65 || rawText.charCodeAt(pos) === 0x45)) {
        isDecimalOrExp = true;
        pos++;
        if (pos < n && (rawText.charCodeAt(pos) === 0x2b || rawText.charCodeAt(pos) === 0x2d)) {
          pos++;
        }
        if (pos >= n || rawText.charCodeAt(pos) < 0x30 || rawText.charCodeAt(pos) > 0x39) {
          throw new SyntaxErr("Invalid exponent digits");
        }
        while (pos < n && rawText.charCodeAt(pos) >= 0x30 && rawText.charCodeAt(pos) <= 0x39) {
          pos++;
        }
      }

      var tok = rawText.slice(start, pos);
      if (!isDecimalOrExp) {
        // Class (a) raw JSON integer token: exact binary64 representability
        var bi = BigInt(tok);
        var f = Number(tok);
        if (!Number.isFinite(f) || BigInt(f) !== bi) {
          hasNonFiniteOrType = true;
          return 0;
        }
        return f === 0 ? 0 : f;
      } else {
        // Class (b) raw JSON decimal or exponent token
        var fv = Number(tok);
        if (!Number.isFinite(fv)) {
          hasNonFiniteOrType = true;
          return 0;
        }
        if (fv === 0) {
          var mantissa = rawText.slice(start, expIdx);
          if (/[1-9]/.test(mantissa)) {
            hasNonFiniteOrType = true;
            return 0;
          }
          return 0;
        }
        return fv;
      }
    }

    function parseObject() {
      pos++; // '{'
      skipWs();
      var obj = Object.create(null);
      var seenRaw = new Set();
      var seenNfc = new Set();

      if (pos < n && rawText.charCodeAt(pos) === 0x7d) {
        pos++;
        return obj;
      }

      while (true) {
        skipWs();
        if (pos >= n || rawText.charCodeAt(pos) !== 0x22) {
          throw new SyntaxErr("Expected object key string");
        }
        var keyRes = parseString();
        skipWs();
        if (pos >= n || rawText.charCodeAt(pos) !== 0x3a) {
          throw new SyntaxErr("Expected ':'");
        }
        pos++;
        var val = parseValue();

        var isNewRaw = !seenRaw.has(keyRes.text);
        if (!isNewRaw) {
          hasRawDup = true;
        } else {
          seenRaw.add(keyRes.text);
        }

        if (!keyRes.hasSurrogate) {
          var nfcKey = eng.normalize(keyRes.text);
          if (isNewRaw && seenNfc.has(nfcKey)) {
            hasNfcCollision = true;
          }
          seenNfc.add(nfcKey);
          obj[nfcKey] = val;
        } else {
          obj[keyRes.text] = val;
        }

        skipWs();
        if (pos >= n) {
          throw new SyntaxErr("Unterminated object");
        }
        var sep = rawText.charCodeAt(pos);
        if (sep === 0x2c) {
          pos++;
          continue;
        }
        if (sep === 0x7d) {
          pos++;
          return obj;
        }
        throw new SyntaxErr("Expected ',' or '}'");
      }
    }

    function parseArray() {
      pos++; // '['
      skipWs();
      var arr = [];
      if (pos < n && rawText.charCodeAt(pos) === 0x5d) {
        pos++;
        return arr;
      }
      while (true) {
        arr.push(parseValue());
        skipWs();
        if (pos >= n) {
          throw new SyntaxErr("Unterminated array");
        }
        var sep = rawText.charCodeAt(pos);
        if (sep === 0x2c) {
          pos++;
          continue;
        }
        if (sep === 0x5d) {
          pos++;
          return arr;
        }
        throw new SyntaxErr("Expected ',' or ']'");
      }
    }

    function parseValue() {
      skipWs();
      if (pos >= n) {
        throw new SyntaxErr("Unexpected EOF");
      }
      var c = rawText.charCodeAt(pos);
      if (c === 0x7b) return parseObject();
      if (c === 0x5b) return parseArray();
      if (c === 0x22) return parseString().text;
      if (c === 0x2d || (c >= 0x30 && c <= 0x39)) return parseNumber();
      if (rawText.startsWith("true", pos)) {
        pos += 4;
        return true;
      }
      if (rawText.startsWith("false", pos)) {
        pos += 5;
        return false;
      }
      if (rawText.startsWith("null", pos)) {
        pos += 4;
        return null;
      }
      throw new SyntaxErr("Unexpected token at index " + pos);
    }

    var root;
    try {
      root = parseValue();
      skipWs();
      if (pos !== n) {
        throw new SyntaxErr("Trailing tokens");
      }
    } catch (err) {
      if (err instanceof SyntaxErr) {
        return { value: null, error: "INVALID_NON_FINITE_OR_TYPE" };
      }
      throw err;
    }

    if (hasRawDup) return { value: null, error: "RAW_DUPLICATE_JSON_KEY" };
    if (hasNfcCollision) return { value: null, error: "NORMALIZED_KEY_COLLISION" };
    if (hasSurrogate) return { value: null, error: "INVALID_UNICODE_SURROGATE" };
    if (hasNonFiniteOrType) return { value: null, error: "INVALID_NON_FINITE_OR_TYPE" };
    if (requireObjectRoot && !isPlainObject(root)) {
      return { value: null, error: "INVALID_NON_FINITE_OR_TYPE" };
    }
    return { value: root, error: null };
  }

  function validateInMemoryJsonValue(value, options) {
    var opts = options || {};
    var eng = opts.engine || getDefaultNfcEngine();
    var requireObjectRoot = Boolean(opts.requireObjectRoot);

    var hasNfcCollision = false;
    var hasSurrogate = false;
    var hasNonFiniteOrType = false;
    var active = new Set();

    function walk(val) {
      if (val === null || typeof val === "boolean") {
        return;
      }
      if (typeof val === "number") {
        if (!Number.isFinite(val)) {
          hasNonFiniteOrType = true;
        }
        return;
      }
      if (typeof val === "string") {
        if (hasLoneSurrogate(val)) {
          hasSurrogate = true;
        }
        return;
      }
      if (Array.isArray(val)) {
        if (active.has(val)) {
          hasNonFiniteOrType = true;
          return;
        }
        active.add(val);
        for (var i = 0; i < val.length; i++) {
          walk(val[i]);
        }
        active.delete(val);
        return;
      }
      if (isPlainObject(val)) {
        if (active.has(val)) {
          hasNonFiniteOrType = true;
          return;
        }
        active.add(val);
        var keys = Object.keys(val);
        var seenNfc = new Set();
        for (var j = 0; j < keys.length; j++) {
          var k = keys[j];
          if (hasLoneSurrogate(k)) {
            hasSurrogate = true;
          } else {
            var nk = eng.normalize(k);
            if (seenNfc.has(nk)) {
              hasNfcCollision = true;
            } else {
              seenNfc.add(nk);
            }
          }
          walk(val[k]);
        }
        active.delete(val);
        return;
      }
      // undefined, function, symbol, bigint, non-plain object
      hasNonFiniteOrType = true;
    }

    walk(value);
    if (hasNfcCollision) return "NORMALIZED_KEY_COLLISION";
    if (hasSurrogate) return "INVALID_UNICODE_SURROGATE";
    if (hasNonFiniteOrType) return "INVALID_NON_FINITE_OR_TYPE";
    if (requireObjectRoot && !isPlainObject(value)) return "INVALID_NON_FINITE_OR_TYPE";
    return null;
  }

  // -------------------------------------------------------------------------
  // V3-CANON-JSON-1.0 Canonical Serializer (§6.1)
  // -------------------------------------------------------------------------

  function formatV3CanonNumber(x) {
    if (typeof x !== "number" || !Number.isFinite(x)) {
      throw new Error("Expected finite binary64 Number");
    }
    // Case 1: Zero (-0 or +0 -> "0")
    if (x === 0) {
      return "0";
    }
    // Case 2: Exact binary64 integer with 1 <= |x| < 1e21 (BigInt exact decimal!)
    if (Number.isInteger(x) && Math.abs(x) < 1e21) {
      return BigInt(x).toString(10);
    }
    // Case 3: Non-integer OR |x| >= 1e21 (ECMA-262 §6.1.6.1.20)
    return String(x);
  }

  function escapeV3CanonString(str, eng) {
    var norm = eng.normalize(str);
    var out = ['"'];
    for (var i = 0; i < norm.length; i++) {
      var cu = norm.charCodeAt(i);
      if (cu === 0x22) out.push('\\"');
      else if (cu === 0x5c) out.push("\\\\");
      else if (cu === 0x08) out.push("\\b");
      else if (cu === 0x0c) out.push("\\f");
      else if (cu === 0x0a) out.push("\\n");
      else if (cu === 0x0d) out.push("\\r");
      else if (cu === 0x09) out.push("\\t");
      else if (cu < 0x20) {
        var hx = cu.toString(16);
        out.push(hx.length === 1 ? "\\u000" + hx : "\\u00" + hx);
      } else {
        out.push(norm.charAt(i));
      }
    }
    out.push('"');
    return out.join("");
  }

  function serializeV3CanonJson(value, options) {
    var opts = options || {};
    var eng = opts.engine || getDefaultNfcEngine();
    var err = validateInMemoryJsonValue(value, { engine: eng, requireObjectRoot: false });
    if (err !== null) {
      throw new Error("Cannot canonicalize Phase-0-invalid value: " + err);
    }

    function emit(val, depth) {
      if (val === null) return "null";
      if (typeof val === "boolean") return val ? "true" : "false";
      if (typeof val === "number") return formatV3CanonNumber(val);
      if (typeof val === "string") return escapeV3CanonString(val, eng);
      if (Array.isArray(val)) {
        if (val.length === 0) return "[]";
        var inner = "  ".repeat(depth + 1);
        var outer = "  ".repeat(depth);
        var items = new Array(val.length);
        for (var i = 0; i < val.length; i++) {
          items[i] = inner + emit(val[i], depth + 1);
        }
        return "[\n" + items.join(",\n") + "\n" + outer + "]";
      }
      if (isPlainObject(val)) {
        var rawKeys = Object.keys(val);
        if (rawKeys.length === 0) return "{}";
        var entries = new Array(rawKeys.length);
        for (var j = 0; j < rawKeys.length; j++) {
          var rk = rawKeys[j];
          entries[j] = [eng.normalize(rk), val[rk]];
        }
        entries.sort(function (a, b) {
          return compareUtf16(a[0], b[0]);
        });
        var innerObj = "  ".repeat(depth + 1);
        var outerObj = "  ".repeat(depth);
        var lines = new Array(entries.length);
        for (var m = 0; m < entries.length; m++) {
          lines[m] =
            innerObj + escapeV3CanonString(entries[m][0], eng) + ": " + emit(entries[m][1], depth + 1);
        }
        return "{\n" + lines.join(",\n") + "\n" + outerObj + "}";
      }
      throw new Error("Unsupported value type in serializeV3CanonJson");
    }

    return emit(value, 0) + "\n";
  }

  function computeV3AssetPreimageSha256(asset, options) {
    var opts = options || {};
    var eng = opts.engine || getDefaultNfcEngine();
    var preimage = Object.create(null);
    var keys = Object.keys(asset);
    for (var i = 0; i < keys.length; i++) {
      var k = keys[i];
      if (eng.normalize(k) === "projection_payload_sha256") {
        continue;
      }
      preimage[k] = asset[k];
    }
    return sha256BytesHex(serializeV3CanonJson(preimage, { engine: eng }));
  }

  // -------------------------------------------------------------------------
  // Normative Structural Equality & Set Helpers (§2.6.0)
  // -------------------------------------------------------------------------

  function jsonKind(val) {
    if (val === null) return "null";
    if (typeof val === "boolean") return "boolean";
    if (typeof val === "number") {
      if (!Number.isFinite(val)) throw new Error("Non-finite number unsupported");
      return "number";
    }
    if (typeof val === "string") {
      if (hasLoneSurrogate(val)) throw new Error("Lone surrogate unsupported");
      return "string";
    }
    if (Array.isArray(val)) return "array";
    if (isPlainObject(val)) return "plain_object";
    throw new Error("Unsupported JSON value kind");
  }

  function nfcObjectMap(obj, eng) {
    var m = new Map();
    var keys = Object.keys(obj);
    for (var i = 0; i < keys.length; i++) {
      var k = keys[i];
      if (hasLoneSurrogate(k)) throw new Error("Lone surrogate in key");
      var nk = eng.normalize(k);
      if (m.has(nk)) throw new Error("Normalized key collision: " + nk);
      m.set(nk, obj[k]);
    }
    return m;
  }

  function v3StructurallyEqual(a, b, engine) {
    var eng = engine || getDefaultNfcEngine();
    var ka = jsonKind(a);
    var kb = jsonKind(b);
    if (ka !== kb) return false;
    if (ka === "null") return true;
    if (ka === "boolean") return a === b;
    if (ka === "number") return a === b;
    if (ka === "string") return eng.normalize(a) === eng.normalize(b);
    if (ka === "array") {
      if (a.length !== b.length) return false;
      for (var i = 0; i < a.length; i++) {
        if (!v3StructurallyEqual(a[i], b[i], eng)) return false;
      }
      return true;
    }
    if (ka === "plain_object") {
      var ma = nfcObjectMap(a, eng);
      var mb = nfcObjectMap(b, eng);
      if (ma.size !== mb.size) return false;
      var ok = true;
      ma.forEach(function (va, k) {
        if (!ok) return;
        if (!mb.has(k) || !v3StructurallyEqual(va, mb.get(k), eng)) {
          ok = false;
        }
      });
      return ok;
    }
    return false;
  }

  function v3NormalizedStringSetEquals(actualArr, expectedArr, engine) {
    var eng = engine || getDefaultNfcEngine();
    if (!Array.isArray(actualArr) || !Array.isArray(expectedArr)) {
      throw new TypeError("v3NormalizedStringSetEquals requires arrays");
    }
    var sa = new Set();
    for (var i = 0; i < actualArr.length; i++) {
      if (typeof actualArr[i] !== "string" || hasLoneSurrogate(actualArr[i])) {
        throw new Error("Non-string or lone surrogate in string array");
      }
      sa.add(eng.normalize(actualArr[i]));
    }
    var sb = new Set();
    for (var j = 0; j < expectedArr.length; j++) {
      if (typeof expectedArr[j] !== "string" || hasLoneSurrogate(expectedArr[j])) {
        throw new Error("Non-string or lone surrogate in string array");
      }
      sb.add(eng.normalize(expectedArr[j]));
    }
    if (sa.size !== sb.size) return false;
    var ok = true;
    sa.forEach(function (s) {
      if (!sb.has(s)) ok = false;
    });
    return ok;
  }

  function v3IsStrictlyAsciiSortedUnique(arr, engine) {
    var eng = engine || getDefaultNfcEngine();
    if (!Array.isArray(arr)) {
      throw new TypeError("v3IsStrictlyAsciiSortedUnique requires an array");
    }
    var normed = new Array(arr.length);
    for (var i = 0; i < arr.length; i++) {
      if (typeof arr[i] !== "string" || hasLoneSurrogate(arr[i])) {
        throw new Error("Non-string or lone surrogate in string array");
      }
      normed[i] = eng.normalize(arr[i]);
    }
    for (var j = 0; j < normed.length - 1; j++) {
      if (!(normed[j] < normed[j + 1])) {
        return false;
      }
    }
    return true;
  }

  // -------------------------------------------------------------------------
  // Compiled-In Authoritative Dual-Embodiment Reference Tables (§1.2-§4.3)
  // (Strictly separate from untrusted runtime JSON payload)
  // -------------------------------------------------------------------------

  var AUTH_EPISTEMIC = {
    charter_categories: [
      "ESTABLISHED MODEL",
      "EXPERIMENTAL MEASUREMENT",
      "PUBLISHED HYPOTHESIS",
      "UNVERIFIED NUMERICAL OUTPUT",
      "WHAT-IF PARAMETER",
    ],
    chatgpt_review_is_not_independent_solver_execution: true,
    computational_acceptance_is_not_experimental_validation: true,
    p3_scalar_and_nuclear_hypotheses_excluded: true,
    provenance_categories: [
      "DERIVED_FROM_PATENT",
      "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
      "MODELING_ASSUMPTION",
      "PATENT_EXPLICIT_VALUE",
      "PATENT_OMITTED_UNKNOWN",
    ],
    whole_body_propulsion_not_established: true,
  };

  var AUTH_GOVERNANCE = {
    combined_uncertainty_rss_n: null,
    conservative_uncertainty_linear_n: null,
    contested_derivation_proof_obligations: [
      {
        audit_summary:
          "Stationary action (delta integral L dt = 0) yields dynamical equations of motion along time trajectories; it does not establish pointwise spatial energy invariance d(U_t) = 0 across configuration displacements and omits power-supply electrical work (dW = V dQ) and structural reaction forces.",
        disposition: "CONTESTED_DERIVATION_PROOF_OBLIGATION",
        equation_ref: "US11511891B2_EQ_4",
        source_contract: "docs/EXODUS_MODEL_CONTRACT.md",
      },
      {
        audit_summary:
          "Claimed force F = epsilon_0 (E_2^2 A_2 - E_1^2 A_1) omits the standard Maxwell stress factor of 1/2 in T_n = (1/2) epsilon_0 E_n^2 and evaluates only two opposed electrode faces while omitting lateral/rear surfaces, feedthroughs, solid dielectric polarization stress, structural mount reactions, and return flux to external grounded boundaries.",
        disposition: "PUBLISHED_HYPOTHESIS",
        equation_ref: "US11511891B2_EQ_11",
        source_contract: "docs/EXODUS_MODEL_CONTRACT.md",
      },
    ],
    covariance_exception_enabled: false,
    eq4_eq11_proof_obligations_preserved: true,
    explorer_p2_computational_integration_status: "NOT_AUTHORIZED",
    p2_computational_resolution_code: "NOT_RESOLVED",
    p2_computational_resolution_display: "P2 Computational Resolution: NOT RESOLVED",
    physical_propulsion_validation_established: false,
    qualification_mode: "PRODUCTION_STRICT_REGISTRY_CERTIFICATION",
    v2_ui_3d_exodus_literal_preserved: "PENDING_SCIENTIFIC_ACCEPTANCE",
    whole_body_thrust_code: "NOT_MEASURED_NOT_ESTABLISHED",
    whole_body_thrust_display: "WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED",
  };

  var AUTH_PLANNER_CATEGORIES = [
    {
      category_id: "geometry",
      category_label: "Geometry",
      linked_control_ids: ["NC-DUMMY", "NC-FLIP"],
      linked_symbols: ["M", "N", "O", "P", "Q", "S", "S1", "T", "T1", "W_base", "W_gnd", "r_tip"],
      missing_input_and_safety_boundary:
        "r_tip strictly null (UNKNOWN / OMITTED IN PATENT); zero machining tolerances or CAD/STEP fabrication drawings.",
      recorded_scope_summary:
        "Patent/figure reference, nominal SI dimensions, derived relations (S1, T, M), blade count (num_blades), explicit tolerance omissions, and uncertain/omitted geometry.",
    },
    {
      category_id: "electrode_assembly",
      category_label: "Electrode assembly",
      linked_control_ids: ["NC-DUMMY", "NC-POL"],
      linked_symbols: ["N", "P", "Q", "T1", "T2", "W_base", "W_gnd", "r_tip"],
      missing_input_and_safety_boundary:
        "Copper-tape thickness T2 flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); no assembly sequence or fabrication recipe.",
      recorded_scope_summary:
        "Conductor roles (proximal tips 100a, distal base 101a, ground 102a), embodiment blade count (9 in FIG. 21; 1 in FIGS. 4-8), and unspecified finish, mounts, and connections.",
    },
    {
      category_id: "dielectric",
      category_label: "Dielectric",
      linked_control_ids: ["NC-DUMMY", "NC-POL"],
      linked_symbols: ["epsilon_r", "tan_delta"],
      missing_input_and_safety_boundary:
        "tan_delta strictly null; epsilon_r flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); zero epoxy mixing, potting, or curing instructions.",
      recorded_scope_summary:
        "Cited potting medium ('high voltage epoxy' in FIG. 21; vacuum schematic in FIGS. 4-8), external permittivity estimate (epsilon_r), and omitted loss tangent, conductivity, and breakdown properties.",
    },
    {
      category_id: "electrical_input",
      category_label: "Electrical input",
      linked_control_ids: ["NC-ISO", "NC-POL"],
      linked_symbols: ["V", "wiring_geometry"],
      missing_input_and_safety_boundary:
        "Patent nominal +25 kV is PUBLISHED HYPOTHESIS claim, not calibrated test telemetry; zero HV supply hookup or energization procedures.",
      recorded_scope_summary:
        "Cited nominal DC test potential (V = 25000 V; supply up to +40 kVDC) and omitted ripple, ramp rate, polarity dwell, and leakage current limits.",
    },
    {
      category_id: "environment",
      category_label: "Environment",
      linked_control_ids: ["NC-VAC", "NC-WALL"],
      linked_symbols: ["D_enclosure", "U"],
      missing_input_and_safety_boundary:
        "D_enclosure strictly null (UNKNOWN / OMITTED IN PATENT; 0.025 m modeling surrogate strictly segregated); U flagged MODELING_ASSUMPTION; zero vacuum-chamber fabrication plans.",
      recorded_scope_summary:
        "Atmospheric air versus high-vacuum regime distinction, grounded conductive ITO/chamber walls, clearances, and ground paths.",
    },
    {
      category_id: "instrumentation",
      category_label: "Instrumentation",
      linked_control_ids: ["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-POL", "NC-VAC", "NC-WALL"],
      linked_symbols: [],
      missing_input_and_safety_boundary:
        "Peer-reviewed literature benchmarks tagged EXPERIMENTAL MEASUREMENT; apparatus-specific calibration remains PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED.",
      recorded_scope_summary:
        "Required observable types (balance force \u00b5N, leakage current \u00b5A, pressure Torr/Pa, temperature), combined uncertainty \u00b1 sigma_F requirement, and peer-reviewed benchmark (Tajmar & Schreiber 2020 \u00b10.3 mg \u2248 \u00b13 \u00b5N under studied configurations).",
    },
    {
      category_id: "confounders",
      category_label: "Confounders",
      linked_control_ids: ["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-POL", "NC-VAC", "NC-WALL"],
      linked_symbols: ["D_enclosure", "r_tip", "tan_delta", "wiring_geometry"],
      missing_input_and_safety_boundary:
        "Preserves non-unique inference qualification on every control and frozen V2 \u00a75 NC-WALL caveats (\u00a74.1-\u00a74.2).",
      recorded_scope_summary:
        "All four competing ordinary mechanisms (H2-ION, H2-WIRE, H2-WALL, H2-DRIFT) mapped to all six null controls (NC-VAC through NC-ISO).",
    },
    {
      category_id: "evidence_grade",
      category_label: "Evidence grade",
      linked_control_ids: ["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-POL", "NC-VAC", "NC-WALL"],
      linked_symbols: [
        "D_enclosure", "M", "N", "O", "P", "Q", "S", "S1", "T", "T1", "T2", "U", "V",
        "W_base", "W_gnd", "epsilon_r", "r_tip", "tan_delta", "wiring_geometry",
      ],
      missing_input_and_safety_boundary:
        "Distinguishes established models, patent hypotheses, external estimates/assumptions, literature measurements, omitted unknowns, and unexecuted future observations.",
      recorded_scope_summary:
        "Canonical 5-category Scientific Charter epistemic labels, 5-category parameter provenance taxonomy, and qualitative fail-closed governance statuses.",
    },
    {
      category_id: "safety",
      category_label: "Safety",
      linked_control_ids: ["NC-ISO", "NC-POL", "NC-VAC"],
      linked_symbols: ["V", "wiring_geometry"],
      missing_input_and_safety_boundary:
        "Explicitly requires independent qualified HV, electrical, mechanical, and institutional laboratory safety review; zero safety certification claims.",
      recorded_scope_summary:
        "Mandatory non-removable high-voltage and experimental-laboratory safety review disclaimer across all views and exports.",
    },
  ];

  var AUTH_NULL_CONTROLS = [
    {
      case_specific_2d_model_caveat: null,
      control_id: "NC-VAC",
      control_name: "Vacuum Pressure Sweep",
      h0_prediction:
        "F_propellantless = 0 \u00b5N; atmospheric corona/ion-wind artifacts vanish as gas density drops ~7.9 orders of magnitude from 760 Torr to < 1e-5 Torr; residual wall or lead forces persist if unshielded.",
      h1_prediction:
        "Purported vacuum electrostatic effect should persist at < 1e-5 Torr (exact pressure dependence is not derived in US11511891B2).",
      h2_confounder_signature:
        "Corona ion wind (H2-ION, strictly atmospheric collisional regime only; never extrapolated into vacuum via mu ~ 1/P) and air convection collapse sharply below Paschen/rarefied transition; transient outgassing jets may spike during pumpdown (H2-DRIFT).",
      linked_missing_parameters: ["r_tip", "tan_delta"],
      non_unique_inference_qualification:
        "Signal collapse from 760 Torr to < 1e-5 Torr is consistent with, not uniquely diagnostic of, atmospheric ion wind (H2-ION) and gas convection; persistence in high vacuum does not eliminate chamber image charges (H2-WALL), HV cable forces (H2-WIRE), thermal radiation recoil, or outgassing bursts (H2-DRIFT).",
      observable_and_units:
        "Balance force F_x(P) \u00b1 sigma_F (\u00b5N), leakage current I(P) (\u00b5A), pressure P (Torr / Pa)",
      pre_test_evidence_requirement:
        "Calibrated pressure gauge trace, simultaneous HV leakage current log I(P), and stabilized baseline drift characterization in vacuum.",
      primary_confounders: ["H2-DRIFT", "H2-ION"],
      required_co_controls: ["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-WALL"],
      uncertainty_requirement:
        "Any residual vacuum signal or pressure-sweep delta must exceed full combined experimental measurement uncertainty \u00b1 sigma_F after pumpdown outgassing stabilization.",
      unresolved_question:
        "Does any statistically significant force persist below 1e-5 Torr once gas collisions are suppressed and leakage current is bounded?",
    },
    {
      case_specific_2d_model_caveat: null,
      control_id: "NC-POL",
      control_name: "Voltage Polarity Inversion",
      h0_prediction:
        "Pure Maxwell electrostatic traction is strictly even in voltage (F ~ V^2, Delta_F = 0 \u00b5N); 0 V baseline yields 0 \u00b5N.",
      h1_prediction:
        "US11511891B2 Eq. (11) scales with E^2 ~ V^2 (even in V, Delta_F = 0 \u00b5N); polarity-odd net shifts contradict pure E^2 scaling.",
      h2_confounder_signature:
        "Unipolar corona onset asymmetry (H2-ION), trapped dielectric space charge (H2-DRIFT), and DC Lorentz wire force F ~ I x B (H2-WIRE) shift magnitude or sign under polarity inversion.",
      linked_missing_parameters: ["r_tip", "tan_delta"],
      non_unique_inference_qualification:
        "Polarity-odd shifts are consistent with, not uniquely diagnostic of, asymmetric corona onset (H2-ION), DC wire Lorentz force (H2-WIRE), or trapped dielectric charge (H2-DRIFT); polarity-even scaling (F ~ V^2) is shared by conventional H0 wall/lead attraction and H1, so evenness alone is never uniquely diagnostic of H1.",
      observable_and_units:
        "Polarity asymmetry Delta_F = F(+V) - F(-V) \u00b1 sigma_DeltaF (\u00b5N), 0 V null, F(V) vs V^2 fit",
      pre_test_evidence_requirement:
        "Symmetric bipolar HV calibration log, dielectric discharge relaxation schedule, and 0 V zero-drift baseline runs.",
      primary_confounders: ["H2-DRIFT", "H2-ION", "H2-WIRE"],
      required_co_controls: ["NC-DUMMY", "NC-ISO", "NC-VAC", "NC-WALL"],
      uncertainty_requirement:
        "Requires matched |+V| = |-V| supply stability, full dielectric discharge rest periods, and statistical significance exceeding combined uncertainty \u00b1 sigma_DeltaF.",
      unresolved_question:
        "Is any observed force strictly even in V with zero trapped-charge hysteresis across alternating polarity cycles?",
    },
    {
      case_specific_2d_model_caveat: null,
      control_id: "NC-FLIP",
      control_name: "180\u00b0 Physical Orientation Flip",
      h0_prediction:
        "Zero true device-fixed thrust (F_device = 0 \u00b5N); lab-fixed environmental drifts remain invariant under DUT reversal.",
      h1_prediction:
        "Genuine device-fixed force must invert cleanly in lab coordinates: F_lab(180\u00b0) = -F_lab(0\u00b0).",
      h2_confounder_signature:
        "Thermal room gradients, floor tilt, pump vibration, and fixed feedthrough drag do not invert cleanly; off-center wall asymmetry changes if DUT position shifts.",
      linked_missing_parameters: ["D_enclosure", "wiring_geometry"],
      non_unique_inference_qualification:
        "Clean sign inversion F_lab(180\u00b0) = -F_lab(0\u00b0) is a necessary but not sufficient condition for a device-fixed force; off-center wall asymmetry (H2-WALL), device-attached cable stiffness (H2-WIRE), or directional thermal outgassing (H2-DRIFT) can rotate partially or fully with the test article, so NC-FLIP alone is not uniquely diagnostic.",
      observable_and_units: "Lab-frame force F_lab(0\u00b0) vs F_lab(180\u00b0) \u00b1 sigma_F (\u00b5N)",
      pre_test_evidence_requirement:
        "Verified symmetric mounting fixture preserving center-of-mass and wall clearances at both 0\u00b0 and 180\u00b0 orientations.",
      primary_confounders: ["H2-DRIFT", "H2-WALL"],
      required_co_controls: ["NC-DUMMY", "NC-ISO", "NC-VAC", "NC-WALL"],
      uncertainty_requirement:
        "Requires identical center-of-mass, cable routing, and wall clearances before and after 180\u00b0 rotation, evaluated against combined uncertainty \u00b1 sigma_F.",
      unresolved_question:
        "Does any candidate force invert cleanly in lab coordinates without shifting chamber-wall or cable geometry?",
    },
    {
      case_specific_2d_model_caveat:
        "Qualification-preserving synthesis anchored to frozen V2 \u00a75 (L170) and V2 DOM gate (tests/test_v2_browser_smoke.py L1144, L1709-1711): any modeled 2D N/m wall-clearance trend (including the separate accepted P1/V2 2D asymmetric_hv_80mm_bench n = 101 benchmark) is a case-specific 2D numerical trend, NOT a universal monotonicity theorem across arbitrary 3D geometries, does NOT establish universal monotonicity, and is NEVER equated with 3D \u00b5N balance measurements.",
      control_id: "NC-WALL",
      control_name: "Chamber Wall Clearance Sweep",
      h0_prediction:
        "In the distant-wall limit (d_wall -> infinity), external electrostatic wall coupling vanishes (F_wall -> 0 \u00b5N). Separate 2D P1 benchmark analogue is strictly case-specific and never equated to 3D \u00b5N balance measurements.",
      h1_prediction:
        "Internal-only claimed thrust should remain invariant within combined experimental uncertainty \u00b1 sigma_F once grounded walls are far enough away that external field coupling is negligible.",
      h2_confounder_signature:
        "Qualification-preserving synthesis of frozen V2 \u00a75 (L170) & explorer/v2_force_story_data.js (L2165): a measured reduction in \u00b5N balance force as grounded chamber walls move farther away \u2014 after controlling radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and cable routing and exceeding combined measurement uncertainty \u00b1 sigma_F \u2014 is consistent with, not uniquely diagnostic of, Boundary A <-> B capacitive image-charge coupling.",
      linked_missing_parameters: ["D_enclosure"],
      non_unique_inference_qualification:
        "Moving grounded walls can simultaneously alter radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and feedthrough geometry; observed force reduction is consistent with, not uniquely diagnostic of, H2-WALL image-charge coupling and must be combined with NC-DUMMY and NC-ISO and full uncertainty propagation before attributing the mechanism.",
      observable_and_units:
        "Measured balance force F_x(d_wall) \u00b1 sigma_F (\u00b5N) vs grounded enclosure clearance d_wall (m) (strictly separate from 2D N/m benchmark analogue)",
      pre_test_evidence_requirement:
        "Calibrated enclosure-clearance metrology, simultaneous thermal/pumping/magnetic shielding controls, and companion NC-DUMMY and NC-ISO measurements.",
      primary_confounders: ["H2-WALL"],
      required_co_controls: ["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-VAC"],
      uncertainty_requirement:
        "Any wall-clearance force dependence must exceed full combined experimental measurement uncertainty \u00b1 sigma_F with thermal view factors, pumping conductance, stray magnetic shielding, and cable routing controlled.",
      unresolved_question:
        "Does observed force vary with grounded-enclosure clearance beyond \u00b1 sigma_F once thermal, pumping, magnetic, and routing confounders are controlled?",
    },
    {
      case_specific_2d_model_caveat: null,
      control_id: "NC-DUMMY",
      control_name: "Symmetrical Zero-Asymmetry Dummy Load Control",
      h0_prediction:
        "Both symmetric dummy and isolated asymmetric DUT produce zero propellantless thrust; any shared residual reflects common thermal, wire, or EMI systematics.",
      h1_prediction:
        "Symmetric dummy has E_1^2 A_1 = E_2^2 A_2 -> F_H1_dummy = 0 \u00b5N, whereas asymmetric DUT should depart above combined uncertainty \u00b1 sigma_DeltaF.",
      h2_confounder_signature:
        "Nonzero force on a symmetric dummy exposes Joule heating, thermal convection/outgassing, HV lead pull, or balance EMI pickup (H2-DRIFT / H2-WIRE).",
      linked_missing_parameters: ["tan_delta", "wiring_geometry"],
      non_unique_inference_qualification:
        "Nonzero force on a symmetric dummy is consistent with, not uniquely diagnostic of, shared thermal, wire, or EMI artifacts; conversely, F_asym != F_dummy can still arise from geometry-dependent wall coupling (H2-WALL) or sharp-tip corona (H2-ION), so NC-DUMMY alone is not uniquely diagnostic of H1.",
      observable_and_units:
        "Differential force F_asym - F_dummy \u00b1 sigma_DeltaF (\u00b5N) at matched mass, voltage, power dissipation, and capacitance",
      pre_test_evidence_requirement:
        "Calibrated mass, capacitance, thermal-dissipation, and surface-area parity between asymmetric DUT and symmetric dummy article.",
      primary_confounders: ["H2-DRIFT", "H2-WIRE"],
      required_co_controls: ["NC-FLIP", "NC-ISO", "NC-VAC", "NC-WALL"],
      uncertainty_requirement:
        "Dummy must match spatial heat dissipation, total HV capacitance, and surface area; differential F_asym - F_dummy must exceed combined uncertainty \u00b1 sigma_DeltaF.",
      unresolved_question:
        "Does any asymmetric DUT signal exceed a thermally and electrically matched symmetric dummy control beyond \u00b1 sigma_DeltaF?",
    },
    {
      case_specific_2d_model_caveat: null,
      control_id: "NC-ISO",
      control_name: "Self-Contained Battery & Wireless Telemetry Isolation",
      h0_prediction:
        "Eliminates external wire Lorentz/electrostatic forces crossing Boundary A; isolated DUT net force equals remaining chamber, radiation, or outgassing coupling only.",
      h1_prediction:
        "True propellantless thrust must persist without external HV or power leads crossing Boundary A.",
      h2_confounder_signature:
        "Force disappearance when external HV feedthroughs are removed exposes lead-wire Lorentz, electrostatic, or mechanical stiffness artifacts (H2-WIRE).",
      linked_missing_parameters: ["wiring_geometry"],
      non_unique_inference_qualification:
        "Force disappearance upon lead removal is consistent with, not uniquely diagnostic of, H2-WIRE feedthrough artifacts; persistence under self-contained battery/wireless isolation does not eliminate chamber-wall image coupling (H2-WALL), thermal radiation, or on-board battery thermal drift (H2-DRIFT), so NC-ISO alone is not uniquely diagnostic.",
      observable_and_units:
        "Isolated balance force F_isolated \u00b1 sigma_F (\u00b5N) with zero external HV/power leads crossing Boundary A",
      pre_test_evidence_requirement:
        "Optical/RF telemetry link verification, on-board thermal monitoring, and recalibrated balance sensitivity under added mass.",
      primary_confounders: ["H2-WIRE"],
      required_co_controls: ["NC-DUMMY", "NC-FLIP", "NC-VAC", "NC-WALL"],
      uncertainty_requirement:
        "Must account for added on-board mass (reduced balance sensitivity), internal battery heat dissipation, and full combined uncertainty \u00b1 sigma_F.",
      unresolved_question:
        "Does any candidate signal survive complete removal of external HV/power leads crossing Boundary A beyond \u00b1 sigma_F?",
    },
  ];

  var AUTH_READINESS_CHECKLIST = [
    {
      blocks_experimental_interpretation: false,
      charter_category: "ESTABLISHED MODEL",
      evidence_realm: "THEORETICAL_PREDICTION_ESTABLISHED_MODEL",
      item_id: "RR-01",
      linked_control_ids: ["NC-POL", "NC-WALL"],
      linked_symbols: ["V"],
      readiness_status: "REFERENCE_ONLY_NOT_DUT_MEASUREMENT",
      summary:
        "Accepted P0/P1 Maxwell stress accounting establishes closed-system momentum conservation (1D N and 2D N/m benchmarks strictly segregated from 3D apparatus).",
      title: "Conventional Electrostatics Conservation Law (H0)",
    },
    {
      blocks_experimental_interpretation: true,
      charter_category: "UNVERIFIED NUMERICAL OUTPUT",
      evidence_realm: "SCOPED_NUMERICAL_BASELINE_UNRESOLVED",
      item_id: "RR-02",
      linked_control_ids: ["NC-WALL"],
      linked_symbols: ["D_enclosure", "U", "W_base", "epsilon_r"],
      readiness_status: "BLOCKED_BY_UNRESOLVED_COMPUTATIONAL_UNCERTAINTY",
      summary:
        "Merged P2 R18 computational baseline remains NOT RESOLVED with null combined RSS/linear uncertainty totals; computational outputs are excluded from Explorer V3.",
      title: "Scoped P2 Computational Resolution Status",
    },
    {
      blocks_experimental_interpretation: true,
      charter_category: "PUBLISHED HYPOTHESIS",
      evidence_realm: "PUBLISHED_PATENT_HYPOTHESIS",
      item_id: "RR-03",
      linked_control_ids: ["NC-DUMMY", "NC-FLIP", "NC-POL"],
      linked_symbols: ["M", "N", "P", "Q", "S", "S1", "T", "T1", "V", "W_gnd"],
      readiness_status: "REQUIRED_BEFORE_ANY_PHYSICAL_TESTING",
      summary:
        "US11511891B2 Eqs. (4) and (11) carry unresolved proof obligations (docs/EXODUS_MODEL_CONTRACT.md); patent grant is not experimental validation.",
      title: "Published Patent Proposition & Contested Derivations (H1)",
    },
    {
      blocks_experimental_interpretation: false,
      charter_category: "EXPERIMENTAL MEASUREMENT",
      evidence_realm: "PEER_REVIEWED_LITERATURE_MEASUREMENT",
      item_id: "RR-04",
      linked_control_ids: ["NC-VAC"],
      linked_symbols: [],
      readiness_status: "REFERENCE_ONLY_NOT_DUT_MEASUREMENT",
      summary:
        "Tajmar & Schreiber (2020, J. Electrostat. 107, 103477) reports null force bounds down to \u00b10.3 mg \u2248 \u00b13 \u00b5N under studied high-vacuum configurations; not a measurement of the cited Exodus article.",
      title: "Peer-Reviewed Laboratory Null Benchmark",
    },
    {
      blocks_experimental_interpretation: true,
      charter_category: "WHAT-IF PARAMETER",
      evidence_realm: "UNKNOWN_OMITTED_PARAMETER",
      item_id: "RR-05",
      linked_control_ids: ["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-POL", "NC-VAC", "NC-WALL"],
      linked_symbols: ["D_enclosure", "r_tip", "tan_delta", "wiring_geometry"],
      readiness_status: "BLOCKED_BY_OMITTED_PHYSICAL_PARAMETERS",
      summary:
        "r_tip, tan_delta, D_enclosure, and wiring_geometry are omitted in US11511891B2 (planner_value_si = null), blocking any closed physical specification or confounder bound.",
      title: "Four Patent-Omitted Physical Parameters",
    },
    {
      blocks_experimental_interpretation: true,
      charter_category: "UNVERIFIED NUMERICAL OUTPUT",
      evidence_realm: "PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED",
      item_id: "RR-06",
      linked_control_ids: ["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-POL", "NC-VAC", "NC-WALL"],
      linked_symbols: ["D_enclosure", "r_tip", "tan_delta", "wiring_geometry"],
      readiness_status: "NOT_AUTHORIZED_PROVISIONAL_PLAN_ONLY",
      summary:
        "All six null controls (NC-VAC through NC-ISO) with combined uncertainty \u00b1 sigma_F and independent HV/laboratory safety review remain unexecuted and unauthorized.",
      title: "Proposed Discriminating Null-Control Campaign (Unexecuted)",
    },
  ];

  var AUTH_BASE_PARAMETERS = [
    {
      blocks_physical_specification: false,
      charter_categories: ["PUBLISHED HYPOTHESIS"],
      display_value: "25000 V (+25 kVDC patent nominal; supply up to +40 kVDC)",
      is_override_from_source_reference_nominal: false,
      known_limitations: "Nominal test voltage is +25 kVDC; power supply capability up to +40 kVDC.",
      missing_info_status: "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      model_consumed_si: 25000,
      modeling_surrogate_disclosure: null,
      name: "Applied voltage difference Delta_V",
      override_context: null,
      patent_nominal_si: 25000,
      planner_categories: ["electrical_input", "evidence_grade", "safety"],
      planner_value_si: 25000,
      provenance_category: "PATENT_EXPLICIT_VALUE",
      source_citation: "Col. 14 / FIGS. 21-22 ('up to +40 kVDC', '+25 kV' test)",
      source_reference_nominal_si: 25000,
      symbol: "V",
      units: "V",
    },
    {
      blocks_physical_specification: false,
      charter_categories: ["PUBLISHED HYPOTHESIS"],
      display_value: "6.35 mm (0.25 in patent nominal)",
      is_override_from_source_reference_nominal: false,
      known_limitations: "Blade height 0.25 in (6.35 mm).",
      missing_info_status: "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      model_consumed_si: 0.00635,
      modeling_surrogate_disclosure: null,
      name: "Blade height (protrusion from distal base to proximal tip 100a)",
      override_context: null,
      patent_nominal_si: 0.00635,
      planner_categories: ["electrode_assembly", "evidence_grade", "geometry"],
      planner_value_si: 0.00635,
      provenance_category: "PATENT_EXPLICIT_VALUE",
      source_citation: "FIG. 5 / FIG. 21 ('each blade being substantially 0.25 inches in height')",
      source_reference_nominal_si: 0.00635,
      symbol: "P",
      units: "m",
    },
    {
      blocks_physical_specification: false,
      charter_categories: ["PUBLISHED HYPOTHESIS"],
      display_value: "6.35 mm (0.25 in patent nominal)",
      is_override_from_source_reference_nominal: false,
      known_limitations: "Blade spacing 0.25 in (6.35 mm) in multi-blade embodiment.",
      missing_info_status: "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      model_consumed_si: 0.00635,
      modeling_surrogate_disclosure: null,
      name: "Blade pitch / inter-blade spacing",
      override_context: null,
      patent_nominal_si: 0.00635,
      planner_categories: ["electrode_assembly", "evidence_grade", "geometry"],
      planner_value_si: 0.00635,
      provenance_category: "PATENT_EXPLICIT_VALUE",
      source_citation: "FIG. 5 / FIG. 21 ('spaced 0.25 inches apart')",
      source_reference_nominal_si: 0.00635,
      symbol: "N",
      units: "m",
    },
    {
      blocks_physical_specification: false,
      charter_categories: ["PUBLISHED HYPOTHESIS"],
      display_value: "1.27 mm (0.05 in patent nominal)",
      is_override_from_source_reference_nominal: false,
      known_limitations: "Blade conductive thickness 0.05 in (1.27 mm).",
      missing_info_status: "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      model_consumed_si: 0.00127,
      modeling_surrogate_disclosure: null,
      name: "Blade thickness / first electrode thickness",
      override_context: null,
      patent_nominal_si: 0.00127,
      planner_categories: ["electrode_assembly", "evidence_grade", "geometry"],
      planner_value_si: 0.00127,
      provenance_category: "PATENT_EXPLICIT_VALUE",
      source_citation: "FIG. 5 / FIG. 21 ('The 0.05 inch thick blades 100')",
      source_reference_nominal_si: 0.00127,
      symbol: "T1",
      units: "m",
    },
    {
      blocks_physical_specification: false,
      charter_categories: ["PUBLISHED HYPOTHESIS"],
      display_value: "101.6 mm (4.0 in patent nominal)",
      is_override_from_source_reference_nominal: false,
      known_limitations: "Blade length 4.0 in (101.6 mm).",
      missing_info_status: "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      model_consumed_si: 0.1016,
      modeling_surrogate_disclosure: null,
      name: "Blade length along z (extrusion dimension Lz)",
      override_context: null,
      patent_nominal_si: 0.1016,
      planner_categories: ["electrode_assembly", "evidence_grade", "geometry"],
      planner_value_si: 0.1016,
      provenance_category: "PATENT_EXPLICIT_VALUE",
      source_citation: "FIG. 5 / FIG. 21 ('each blade being substantially four inches in length')",
      source_reference_nominal_si: 0.1016,
      symbol: "Q",
      units: "m",
    },
    {
      blocks_physical_specification: false,
      charter_categories: ["PUBLISHED HYPOTHESIS"],
      display_value: "6.35 mm (0.25 in patent nominal)",
      is_override_from_source_reference_nominal: false,
      known_limitations: "Minimum inter-electrode gap 0.25 in (6.35 mm).",
      missing_info_status: "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      model_consumed_si: 0.00635,
      modeling_surrogate_disclosure: null,
      name: "Inter-electrode gap spacing (proximal 100a to ground 102a)",
      override_context: null,
      patent_nominal_si: 0.00635,
      planner_categories: ["evidence_grade", "geometry"],
      planner_value_si: 0.00635,
      provenance_category: "PATENT_EXPLICIT_VALUE",
      source_citation: "FIG. 5 / FIG. 21 ('gap between surfaces 100a and 102a was 0.25 inches')",
      source_reference_nominal_si: 0.00635,
      symbol: "S",
      units: "m",
    },
    {
      blocks_physical_specification: false,
      charter_categories: ["PUBLISHED HYPOTHESIS"],
      display_value: "12.7 mm (0.50 in derived S + P)",
      is_override_from_source_reference_nominal: false,
      known_limitations: "Derived sum of gap S (0.25 in) and blade height P (0.25 in) = 0.50 in (12.7 mm).",
      missing_info_status: "DERIVED_FROM_PATENT_NOMINALS",
      model_consumed_si: 0.0127,
      modeling_surrogate_disclosure: null,
      name: "Distal separation distance (distal base front to ground 102a)",
      override_context: null,
      patent_nominal_si: 0.0127,
      planner_categories: ["evidence_grade", "geometry"],
      planner_value_si: 0.0127,
      provenance_category: "DERIVED_FROM_PATENT",
      source_citation: "FIGS. 2, 3, 5, 21 (Derived relation S1 = S + P = 0.50 inches)",
      source_reference_nominal_si: 0.0127,
      symbol: "S1",
      units: "m",
    },
    {
      blocks_physical_specification: false,
      charter_categories: ["PUBLISHED HYPOTHESIS"],
      display_value: "13.97 mm (0.55 in derived S1 + T1)",
      is_override_from_source_reference_nominal: false,
      known_limitations: "Derived core depth S + P + T1 = 0.55 in (13.97 mm).",
      missing_info_status: "DERIVED_FROM_PATENT_NOMINALS",
      model_consumed_si: 0.01397,
      modeling_surrogate_disclosure: null,
      name: "Total electrode assembly core depth along x",
      override_context: null,
      patent_nominal_si: 0.01397,
      planner_categories: ["evidence_grade", "geometry"],
      planner_value_si: 0.01397,
      provenance_category: "DERIVED_FROM_PATENT",
      source_citation: "FIGS. 2, 3, 5 (Derived relation T = S1 + T1 = 0.55 inches)",
      source_reference_nominal_si: 0.01397,
      symbol: "T",
      units: "m",
    },
    {
      blocks_physical_specification: false,
      charter_categories: ["WHAT-IF PARAMETER"],
      display_value: "0.25 mm (external copper-tape thickness estimate)",
      is_override_from_source_reference_nominal: false,
      known_limitations: "Copper tape thickness not quantified in patent text; external engineering estimate 0.25 mm.",
      missing_info_status: "UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE",
      model_consumed_si: 0.00025,
      modeling_surrogate_disclosure: null,
      name: "Second electrode (ground plane) thickness",
      override_context: null,
      patent_nominal_si: null,
      planner_categories: ["electrode_assembly", "evidence_grade"],
      planner_value_si: 0.00025,
      provenance_category: "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
      source_citation: "FIG. 21 ('copper tape that only covered the electrode area')",
      source_reference_nominal_si: 0.00025,
      symbol: "T2",
      units: "m",
    },
    {
      blocks_physical_specification: false,
      charter_categories: ["PUBLISHED HYPOTHESIS"],
      display_value: "1.27 mm (derived M = T1, untapered rectangular assumption)",
      is_override_from_source_reference_nominal: false,
      known_limitations: "For rectangular blade profile without taper, proximal tip width M equals T1 = 1.27 mm.",
      missing_info_status: "DERIVED_ASSUMES_UNTAPERED_PROFILE",
      model_consumed_si: 0.00127,
      modeling_surrogate_disclosure: null,
      name: "Width of proximal electrode tip 100a",
      override_context: null,
      patent_nominal_si: 0.00127,
      planner_categories: ["evidence_grade", "geometry"],
      planner_value_si: 0.00127,
      provenance_category: "DERIVED_FROM_PATENT",
      source_citation: "FIGS. 2, 3, 5 (Derived from rectangular blade thickness M = T1)",
      source_reference_nominal_si: 0.00127,
      symbol: "M",
      units: "m",
    },
    {
      blocks_physical_specification: false,
      charter_categories: ["WHAT-IF PARAMETER"],
      display_value: "0 m (centered baseline modeling assumption)",
      is_override_from_source_reference_nominal: false,
      known_limitations:
        "Lateral electrode offset/overlap between 100a and 102a edges; symmetric centered alignment assumed in baseline (O = 0.0 m). Distinct from ground plane width W_gnd = 2.0 in.",
      missing_info_status: "MODELING_ASSUMPTION_UNBOUNDED",
      model_consumed_si: 0,
      modeling_surrogate_disclosure: null,
      name: "Lateral electrode offset / overlap",
      override_context: null,
      patent_nominal_si: null,
      planner_categories: ["evidence_grade", "geometry"],
      planner_value_si: 0,
      provenance_category: "MODELING_ASSUMPTION",
      source_citation: "FIGS. 2, 3, 5 (Symbol O: lateral offset between electrode edges)",
      source_reference_nominal_si: 0,
      symbol: "O",
      units: "m",
    },
    {
      blocks_physical_specification: false,
      charter_categories: ["PUBLISHED HYPOTHESIS"],
      display_value: "50.8 mm (2.0 in initial copper tape patent nominal)",
      is_override_from_source_reference_nominal: false,
      known_limitations:
        "Second electrode 102a width 2.0 inches (50.8 mm) initial copper tape in FIG. 21 (tested up to 3.0 in). Distinct from electrode offset O.",
      missing_info_status: "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      model_consumed_si: 0.0508,
      modeling_surrogate_disclosure: null,
      name: "Ground plane (second electrode 102a) lateral width",
      override_context: null,
      patent_nominal_si: 0.0508,
      planner_categories: ["electrode_assembly", "evidence_grade", "geometry"],
      planner_value_si: 0.0508,
      provenance_category: "PATENT_EXPLICIT_VALUE",
      source_citation: "Col. 14 / FIG. 21 ('two inches wide copper tape')",
      source_reference_nominal_si: 0.0508,
      symbol: "W_gnd",
      units: "m",
    },
    {
      blocks_physical_specification: false,
      charter_categories: ["WHAT-IF PARAMETER"],
      display_value: "25 mm (enclosure clearance modeling assumption)",
      is_override_from_source_reference_nominal: false,
      known_limitations:
        "Clearance from electrodes to outer grounded shield box; modeled at 25 mm (and swept in sensitivity studies).",
      missing_info_status: "MODELING_ASSUMPTION_UNBOUNDED",
      model_consumed_si: 0.025,
      modeling_surrogate_disclosure: null,
      name: "Dielectric extent / enclosure clearance margin",
      override_context: null,
      patent_nominal_si: null,
      planner_categories: ["environment", "evidence_grade"],
      planner_value_si: 0.025,
      provenance_category: "MODELING_ASSUMPTION",
      source_citation: "FIGS. 2, 3, 5, 21 (Symbol U margin)",
      source_reference_nominal_si: 0.025,
      symbol: "U",
      units: "m",
    },
    {
      blocks_physical_specification: false,
      charter_categories: ["WHAT-IF PARAMETER"],
      display_value: "57.15 mm (2.25 in; 9-blade FIG. 21 span override)",
      is_override_from_source_reference_nominal: true,
      known_limitations:
        "30 mm width assumed for single-blade FIGS. 4-8 schematic; 57.15 mm (2.25 in) for 9-blade FIG. 21 article.",
      missing_info_status: "MODELING_ASSUMPTION_UNBOUNDED",
      model_consumed_si: 0.05715,
      modeling_surrogate_disclosure: null,
      name: "Base plate lateral width (distal electrode 101a width)",
      override_context: {
        consumed_value_si: 0.05715,
        embodiment_id: EMBODIMENT_FIG21,
        override_reason:
          "9-blade FIG. 21 span (9 x 0.25 in = 57.15 mm) overrides single-stage schematic 0.03 m assumption",
        source_reference_nominal_si: 0.03,
      },
      patent_nominal_si: null,
      planner_categories: ["electrode_assembly", "evidence_grade", "geometry"],
      planner_value_si: 0.05715,
      provenance_category: "MODELING_ASSUMPTION",
      source_citation: "FIGS. 4-8 single-stage schematic / FIG. 21 9-blade span",
      source_reference_nominal_si: 0.03,
      symbol: "W_base",
      units: "m",
    },
    {
      blocks_physical_specification: false,
      charter_categories: ["WHAT-IF PARAMETER"],
      display_value: "3.8 (generic HV potting epoxy external estimate)",
      is_override_from_source_reference_nominal: false,
      known_limitations:
        "Specific epoxy formulation omitted in patent; generic high-voltage potting epoxy is ~3.5-4.5 (1.0 in vacuum schematic).",
      missing_info_status: "UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE",
      model_consumed_si: 3.8,
      modeling_surrogate_disclosure: null,
      name: "Dielectric material relative permittivity",
      override_context: null,
      patent_nominal_si: null,
      planner_categories: ["dielectric", "evidence_grade"],
      planner_value_si: 3.8,
      provenance_category: "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
      source_citation: "Col. 14 / FIG. 21 ('filled with high voltage epoxy dielectric')",
      source_reference_nominal_si: 3.8,
      symbol: "epsilon_r",
      units: "dimensionless",
    },
    {
      blocks_physical_specification: true,
      charter_categories: ["UNVERIFIED NUMERICAL OUTPUT", "WHAT-IF PARAMETER"],
      display_value: "UNKNOWN / OMITTED IN PATENT",
      is_override_from_source_reference_nominal: false,
      known_limitations: "Blade tip sharpness / curvature radius omitted in patent; modeled as rectangular grid cells.",
      missing_info_status: "OMITTED_IN_PATENT_UNKNOWN",
      model_consumed_si: null,
      modeling_surrogate_disclosure: null,
      name: "Blade tip edge fillet radius",
      override_context: null,
      patent_nominal_si: null,
      planner_categories: ["confounders", "electrode_assembly", "evidence_grade", "geometry"],
      planner_value_si: null,
      provenance_category: "PATENT_OMITTED_UNKNOWN",
      source_citation: "Not specified in patent text (omitted)",
      source_reference_nominal_si: null,
      symbol: "r_tip",
      units: "m",
    },
    {
      blocks_physical_specification: true,
      charter_categories: ["UNVERIFIED NUMERICAL OUTPUT", "WHAT-IF PARAMETER"],
      display_value: "UNKNOWN / OMITTED IN PATENT",
      is_override_from_source_reference_nominal: false,
      known_limitations: "Dielectric loss factor and volume/surface conductivity omitted in patent specification.",
      missing_info_status: "OMITTED_IN_PATENT_UNKNOWN",
      model_consumed_si: null,
      modeling_surrogate_disclosure: null,
      name: "Dielectric loss tangent / bulk DC leakage conductivity",
      override_context: null,
      patent_nominal_si: null,
      planner_categories: ["confounders", "dielectric", "evidence_grade"],
      planner_value_si: null,
      provenance_category: "PATENT_OMITTED_UNKNOWN",
      source_citation: "Not specified in patent text (omitted)",
      source_reference_nominal_si: null,
      symbol: "tan_delta",
      units: "dimensionless",
    },
    {
      blocks_physical_specification: true,
      charter_categories: ["UNVERIFIED NUMERICAL OUTPUT", "WHAT-IF PARAMETER"],
      display_value: "UNKNOWN / OMITTED IN PATENT",
      is_override_from_source_reference_nominal: false,
      known_limitations: "Exact dimensions and clearances of ITO-coated PET box and plastic bag omitted in patent.",
      missing_info_status: "OMITTED_IN_PATENT_UNKNOWN",
      model_consumed_si: null,
      modeling_surrogate_disclosure: {
        note:
          "Frozen exodus_patent_geometry.py assigns a 0.025 m default enclosure margin surrogate solely for domain construction; exact physical ITO-lined box dimensions and stand clearances are omitted in US11511891B2.",
        surrogate_scope: "NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC",
        surrogate_value_si: 0.025,
        units: "m",
      },
      name: "ITO-lined box dimensions and pendulum stand clearances",
      override_context: null,
      patent_nominal_si: null,
      planner_categories: ["confounders", "environment", "evidence_grade"],
      planner_value_si: null,
      provenance_category: "PATENT_OMITTED_UNKNOWN",
      source_citation: "FIG. 21 ('transparent box lined with ITO-coated PET film that was grounded')",
      source_reference_nominal_si: null,
      symbol: "D_enclosure",
      units: "m",
    },
    {
      blocks_physical_specification: true,
      charter_categories: ["UNVERIFIED NUMERICAL OUTPUT", "WHAT-IF PARAMETER"],
      display_value: "UNKNOWN / OMITTED IN PATENT",
      is_override_from_source_reference_nominal: false,
      known_limitations: "Lead wire diameter, stiffness, insulation, and routing omitted in patent.",
      missing_info_status: "OMITTED_IN_PATENT_UNKNOWN",
      model_consumed_si: null,
      modeling_surrogate_disclosure: null,
      name: "High voltage lead wire routing and feedthroughs",
      override_context: null,
      patent_nominal_si: null,
      planner_categories: ["confounders", "electrical_input", "evidence_grade", "safety"],
      planner_value_si: null,
      provenance_category: "PATENT_OMITTED_UNKNOWN",
      source_citation: "FIG. 21 ('wire carrying V+ was connected... through the back of the device')",
      source_reference_nominal_si: null,
      symbol: "wiring_geometry",
      units: "m",
    },
  ];

  function deepCloneJson(obj) {
    return JSON.parse(JSON.stringify(obj));
  }

  function buildAuthoritativeAsset(embodimentId, trustRoot, eng) {
    var tr = trustRoot || PRODUCTION_TRUST_ROOT;
    var params = deepCloneJson(AUTH_BASE_PARAMETERS);
    var numBlades;
    if (embodimentId === EMBODIMENT_FIG21) {
      numBlades = 9;
    } else if (embodimentId === EMBODIMENT_FIGS48) {
      numBlades = 1;
      for (var i = 0; i < params.length; i++) {
        if (params[i].symbol === "W_base") {
          params[i].display_value = "30 mm (single-stage FIGS. 4-8 schematic modeling assumption)";
          params[i].is_override_from_source_reference_nominal = false;
          params[i].model_consumed_si = 0.03;
          params[i].planner_value_si = 0.03;
          params[i].override_context = null;
        } else if (params[i].symbol === "epsilon_r") {
          params[i].display_value = "1 (vacuum schematic baseline override)";
          params[i].is_override_from_source_reference_nominal = true;
          params[i].model_consumed_si = 1;
          params[i].planner_value_si = 1;
          params[i].override_context = {
            consumed_value_si: 1,
            embodiment_id: EMBODIMENT_FIGS48,
            override_reason:
              "Single-stage FIGS. 4-8 schematic uses vacuum baseline (1) overriding FIG. 21 epoxy estimate (3.8)",
            source_reference_nominal_si: 3.8,
          };
        }
      }
    } else {
      throw new Error("Unknown embodiment_id: " + embodimentId);
    }

    var asset = {
      asset_kind: "V3_PLANNER_CANONICAL_ASSET",
      embodiment_id: embodimentId,
      epistemic_classifications: deepCloneJson(AUTH_EPISTEMIC),
      governance_and_scientific_disclosures: deepCloneJson(AUTH_GOVERNANCE),
      mandatory_safety_and_non_construction_disclaimer:
        MANDATORY_SAFETY_AND_NON_CONSTRUCTION_DISCLAIMER,
      null_control_requirements: deepCloneJson(AUTH_NULL_CONTROLS),
      num_blades: numBlades,
      overall_readiness_status: "NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION",
      parameters: params,
      planner_categories: deepCloneJson(AUTH_PLANNER_CATEGORIES),
      research_readiness_checklist: deepCloneJson(AUTH_READINESS_CHECKLIST),
      schema_version: "v3.0",
      source_provenance: {
        computational_outputs_ingested: false,
        frozen_kernel_blobs: {
          "docs/V1_SOLVER_INTEGRATION_SPEC.md": "3ccf8ae0e8caa4d367d93eddd173dda98a13f00a",
          "docs/V2_FORCE_STORY_SPEC.md": "7d4b66be574b937f3750d135f351d3b1e6e3f142",
          "electrostatics_baseline.py": "97f65dfa25db7730323edd5e52c98b17371fdeaa",
          "electrostatics_numerics.py": "a29f1f3a55946f33760179677dd3dbeb6a2ebde2",
        },
        p2_r18_documentary_citation: {
          canonical_payload_sha256:
            "e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e",
          evidence_path: "docs/evidence/p2_r18_full_article_evidence.json",
          raw_file_sha256:
            "993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571",
          review_url:
            "https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6265903736",
        },
        patent_geometry_source_blob_sha1: PINNED_PATENT_GEOMETRY_BLOB_SHA1,
        patent_geometry_source_path: "exodus_patent_geometry.py",
        repository: "aguacatero/scalar-wave-viz",
        source_commit_sha: tr.source_commit_sha,
        v3_spec_blob_sha1: tr.v3_spec_blob_sha1,
        v3_spec_path: "docs/V3_TEST_ARTICLE_PLANNER_SPEC.md",
      },
    };
    asset.projection_payload_sha256 = computeV3AssetPreimageSha256(asset, { engine: eng });
    return asset;
  }

  // -------------------------------------------------------------------------
  // Closed Schema Descriptors & Recursive projectClosed (§2.5, §2.6.0(7))
  // -------------------------------------------------------------------------

  var SCHEMA_CONTESTED_OBLIGATION = {
    kind: "object",
    fields: {
      audit_summary: "string",
      disposition: "string",
      equation_ref: "string",
      source_contract: "string",
    },
  };

  var SCHEMA_EPISTEMIC = {
    kind: "object",
    fields: {
      charter_categories: "string[]",
      chatgpt_review_is_not_independent_solver_execution: "boolean",
      computational_acceptance_is_not_experimental_validation: "boolean",
      p3_scalar_and_nuclear_hypotheses_excluded: "boolean",
      provenance_categories: "string[]",
      whole_body_propulsion_not_established: "boolean",
    },
  };

  var SCHEMA_GOVERNANCE = {
    kind: "object",
    fields: {
      combined_uncertainty_rss_n: "number|null",
      conservative_uncertainty_linear_n: "number|null",
      contested_derivation_proof_obligations: { kind: "array", item: SCHEMA_CONTESTED_OBLIGATION },
      covariance_exception_enabled: "boolean",
      eq4_eq11_proof_obligations_preserved: "boolean",
      explorer_p2_computational_integration_status: "string",
      p2_computational_resolution_code: "string",
      p2_computational_resolution_display: "string",
      physical_propulsion_validation_established: "boolean",
      qualification_mode: "string",
      v2_ui_3d_exodus_literal_preserved: "string",
      whole_body_thrust_code: "string",
      whole_body_thrust_display: "string",
    },
  };

  var SCHEMA_FROZEN_BLOBS = {
    kind: "object",
    fields: {
      "docs/V1_SOLVER_INTEGRATION_SPEC.md": "string",
      "docs/V2_FORCE_STORY_SPEC.md": "string",
      "electrostatics_baseline.py": "string",
      "electrostatics_numerics.py": "string",
    },
  };

  var SCHEMA_P2_CITATION = {
    kind: "object",
    fields: {
      canonical_payload_sha256: "string",
      evidence_path: "string",
      raw_file_sha256: "string",
      review_url: "string",
    },
  };

  var SCHEMA_SOURCE_PROVENANCE = {
    kind: "object",
    fields: {
      computational_outputs_ingested: "boolean",
      frozen_kernel_blobs: SCHEMA_FROZEN_BLOBS,
      p2_r18_documentary_citation: SCHEMA_P2_CITATION,
      patent_geometry_source_blob_sha1: "string",
      patent_geometry_source_path: "string",
      repository: "string",
      source_commit_sha: "string",
      v3_spec_blob_sha1: "string",
      v3_spec_path: "string",
    },
  };

  var SCHEMA_OVERRIDE_CONTEXT = {
    kind: "object",
    fields: {
      consumed_value_si: "number",
      embodiment_id: "string",
      override_reason: "string",
      source_reference_nominal_si: "number",
    },
  };

  var SCHEMA_SURROGATE_DISCLOSURE = {
    kind: "object",
    fields: {
      note: "string",
      surrogate_scope: "string",
      surrogate_value_si: "number",
      units: "string",
    },
  };

  var SCHEMA_PARAMETER = {
    kind: "object",
    fields: {
      blocks_physical_specification: "boolean",
      charter_categories: "string[]",
      display_value: "string",
      is_override_from_source_reference_nominal: "boolean",
      known_limitations: "string",
      missing_info_status: "string",
      model_consumed_si: "number|null",
      modeling_surrogate_disclosure: { kind: "nullable_object", item: SCHEMA_SURROGATE_DISCLOSURE },
      name: "string",
      override_context: { kind: "nullable_object", item: SCHEMA_OVERRIDE_CONTEXT },
      patent_nominal_si: "number|null",
      planner_categories: "string[]",
      planner_value_si: "number|null",
      provenance_category: "string",
      source_citation: "string",
      source_reference_nominal_si: "number|null",
      symbol: "string",
      units: "string",
    },
  };

  var SCHEMA_PLANNER_CATEGORY = {
    kind: "object",
    fields: {
      category_id: "string",
      category_label: "string",
      linked_control_ids: "string[]",
      linked_symbols: "string[]",
      missing_input_and_safety_boundary: "string",
      recorded_scope_summary: "string",
    },
  };

  var SCHEMA_NULL_CONTROL = {
    kind: "object",
    fields: {
      case_specific_2d_model_caveat: "string|null",
      control_id: "string",
      control_name: "string",
      h0_prediction: "string",
      h1_prediction: "string",
      h2_confounder_signature: "string",
      linked_missing_parameters: "string[]",
      non_unique_inference_qualification: "string",
      observable_and_units: "string",
      pre_test_evidence_requirement: "string",
      primary_confounders: "string[]",
      required_co_controls: "string[]",
      uncertainty_requirement: "string",
      unresolved_question: "string",
    },
  };

  var SCHEMA_READINESS_ITEM = {
    kind: "object",
    fields: {
      blocks_experimental_interpretation: "boolean",
      charter_category: "string",
      evidence_realm: "string",
      item_id: "string",
      linked_control_ids: "string[]",
      linked_symbols: "string[]",
      readiness_status: "string",
      summary: "string",
      title: "string",
    },
  };

  var SCHEMA_ASSET = {
    kind: "object",
    fields: {
      asset_kind: "string",
      embodiment_id: "string",
      epistemic_classifications: SCHEMA_EPISTEMIC,
      governance_and_scientific_disclosures: SCHEMA_GOVERNANCE,
      mandatory_safety_and_non_construction_disclaimer: "string",
      null_control_requirements: { kind: "array", item: SCHEMA_NULL_CONTROL },
      num_blades: "integer",
      overall_readiness_status: "string",
      parameters: { kind: "array", item: SCHEMA_PARAMETER },
      planner_categories: { kind: "array", item: SCHEMA_PLANNER_CATEGORY },
      projection_payload_sha256: "hex64",
      research_readiness_checklist: { kind: "array", item: SCHEMA_READINESS_ITEM },
      schema_version: "string",
      source_provenance: SCHEMA_SOURCE_PROVENANCE,
    },
  };

  function isLowerHex64(val, eng) {
    if (typeof val !== "string") return false;
    var nv = eng.normalize(val);
    return /^[0-9a-f]{64}$/.test(nv);
  }

  function checkStructuralSchema(val, spec, eng) {
    if (typeof spec === "string") {
      if (spec === "string") return typeof val === "string";
      if (spec === "string|null") return val === null || typeof val === "string";
      if (spec === "boolean") return typeof val === "boolean";
      if (spec === "number") return typeof val === "number" && Number.isFinite(val);
      if (spec === "number|null") {
        return val === null || (typeof val === "number" && Number.isFinite(val));
      }
      if (spec === "integer") {
        return typeof val === "number" && Number.isFinite(val) && Number.isInteger(val);
      }
      if (spec === "hex64") return isLowerHex64(val, eng);
      if (spec === "string[]") {
        if (!Array.isArray(val)) return false;
        for (var i = 0; i < val.length; i++) {
          if (typeof val[i] !== "string") return false;
        }
        return true;
      }
      throw new Error("Unknown primitive schema spec: " + spec);
    }
    if (spec.kind === "array") {
      if (!Array.isArray(val)) return false;
      for (var j = 0; j < val.length; j++) {
        if (!checkStructuralSchema(val[j], spec.item, eng)) return false;
      }
      return true;
    }
    if (spec.kind === "nullable_object") {
      return val === null || checkStructuralSchema(val, spec.item, eng);
    }
    if (spec.kind === "object") {
      if (!isPlainObject(val)) return false;
      var nmap = nfcObjectMap(val, eng);
      var reqKeys = Object.keys(spec.fields);
      for (var k = 0; k < reqKeys.length; k++) {
        var rk = reqKeys[k];
        if (!nmap.has(rk)) return false;
        if (!checkStructuralSchema(nmap.get(rk), spec.fields[rk], eng)) return false;
      }
      return true;
    }
    throw new Error("Unknown schema node");
  }

  function projectClosed(val, spec, engine) {
    var eng = engine || getDefaultNfcEngine();
    if (typeof spec === "string") return val;
    if (spec.kind === "array") {
      return val.map(function (item) {
        return projectClosed(item, spec.item, eng);
      });
    }
    if (spec.kind === "nullable_object") {
      return val === null ? null : projectClosed(val, spec.item, eng);
    }
    if (spec.kind === "object") {
      var nmap = nfcObjectMap(val, eng);
      var out = Object.create(null);
      var reqKeys = Object.keys(spec.fields);
      for (var i = 0; i < reqKeys.length; i++) {
        var rk = reqKeys[i];
        out[rk] = projectClosed(nmap.get(rk), spec.fields[rk], eng);
      }
      return out;
    }
    throw new Error("Unknown schema node in projectClosed");
  }

  // -------------------------------------------------------------------------
  // Three-Phase Single-Asset & Total Bundle Validation (§2.6.2, §2.6.3, §2.6.4)
  // -------------------------------------------------------------------------

  function selectPrimaryError(errors) {
    if (!errors || errors.length === 0) return null;
    var best = errors[0];
    var bestRank = ERROR_PRECEDENCE_RANK[best];
    for (var i = 1; i < errors.length; i++) {
      var r = ERROR_PRECEDENCE_RANK[errors[i]];
      if (r < bestRank) {
        best = errors[i];
        bestRank = r;
      }
    }
    return best;
  }

  function scanForbiddenP2Keys(val, eng) {
    if (isPlainObject(val)) {
      var keys = Object.keys(val);
      for (var i = 0; i < keys.length; i++) {
        var k = keys[i];
        if (FORBIDDEN_P2_COMPUTATIONAL_KEYS.has(eng.normalize(k))) return true;
        if (scanForbiddenP2Keys(val[k], eng)) return true;
      }
      return false;
    }
    if (Array.isArray(val)) {
      for (var j = 0; j < val.length; j++) {
        if (scanForbiddenP2Keys(val[j], eng)) return true;
      }
      return false;
    }
    return false;
  }

  function scanUnexpectedExtraKeys(val, spec, eng) {
    if (typeof spec === "string") return false;
    if (spec.kind === "array") {
      for (var i = 0; i < val.length; i++) {
        if (scanUnexpectedExtraKeys(val[i], spec.item, eng)) return true;
      }
      return false;
    }
    if (spec.kind === "nullable_object") {
      return val === null ? false : scanUnexpectedExtraKeys(val, spec.item, eng);
    }
    if (spec.kind === "object") {
      var nmap = nfcObjectMap(val, eng);
      var found = false;
      nmap.forEach(function (subVal, nk) {
        if (found) return;
        if (!Object.prototype.hasOwnProperty.call(spec.fields, nk)) {
          if (!FORBIDDEN_P2_COMPUTATIONAL_KEYS.has(nk)) {
            found = true;
          }
        } else {
          if (scanUnexpectedExtraKeys(subVal, spec.fields[nk], eng)) {
            found = true;
          }
        }
      });
      return found;
    }
    return false;
  }

  function phase0Fail(code) {
    return {
      ok: false,
      digest_computable: false,
      primary_error_code: code,
      errors: [code],
    };
  }

  function validateAssetAfterParse(asset, trustRoot, eng) {
    if (!isPlainObject(asset)) return phase0Fail("INVALID_NON_FINITE_OR_TYPE");
    var nmap = nfcObjectMap(asset, eng);

    // Step 5: UNSUPPORTED_SCHEMA_VERSION
    var sv = nmap.get("schema_version");
    if (typeof sv !== "string" || eng.normalize(sv) !== "v3.0") {
      return phase0Fail("UNSUPPORTED_SCHEMA_VERSION");
    }

    // Step 6: UNKNOWN_EMBODIMENT_ID
    var embRaw = nmap.get("embodiment_id");
    if (typeof embRaw !== "string") return phase0Fail("UNKNOWN_EMBODIMENT_ID");
    var embId = eng.normalize(embRaw);
    if (embId !== EMBODIMENT_FIG21 && embId !== EMBODIMENT_FIGS48) {
      return phase0Fail("UNKNOWN_EMBODIMENT_ID");
    }

    // Step 7: ASSET_STRUCTURAL_SHAPE_INVALID
    if (!checkStructuralSchema(asset, SCHEMA_ASSET, eng)) {
      return phase0Fail("ASSET_STRUCTURAL_SHAPE_INVALID");
    }

    var auth = buildAuthoritativeAsset(embId, trustRoot, eng);
    var otherEmbId = embId === EMBODIMENT_FIG21 ? EMBODIMENT_FIGS48 : EMBODIMENT_FIG21;
    var otherAuth = buildAuthoritativeAsset(otherEmbId, trustRoot, eng);

    var authParamBySym = Object.create(null);
    var otherParamBySym = Object.create(null);
    for (var ai = 0; ai < auth.parameters.length; ai++) {
      authParamBySym[auth.parameters[ai].symbol] = auth.parameters[ai];
    }
    for (var oi = 0; oi < otherAuth.parameters.length; oi++) {
      otherParamBySym[otherAuth.parameters[oi].symbol] = otherAuth.parameters[oi];
    }

    var errors = new Set();

    // P1: UNAUTHORIZED_P2_COMPUTATIONAL_FIELD
    if (scanForbiddenP2Keys(asset, eng)) {
      errors.add("UNAUTHORIZED_P2_COMPUTATIONAL_FIELD");
    }

    // P0_EXTRA: UNEXPECTED_EXTRA_KEY (Rule S1 suppresses forbidden P2 keys)
    if (scanUnexpectedExtraKeys(asset, SCHEMA_ASSET, eng)) {
      errors.add("UNEXPECTED_EXTRA_KEY");
    }

    // P2: BLADE_COUNT_MISMATCH
    if (!v3StructurallyEqual(nmap.get("num_blades"), auth.num_blades, eng)) {
      errors.add("BLADE_COUNT_MISMATCH");
    }

    // P3: SOURCE_PROVENANCE_MISMATCH
    var projProv = projectClosed(nmap.get("source_provenance"), SCHEMA_SOURCE_PROVENANCE, eng);
    if (!v3StructurallyEqual(projProv, auth.source_provenance, eng)) {
      errors.add("SOURCE_PROVENANCE_MISMATCH");
    }

    // P4: Authoritative 19-record parameter table (P4a-P4f)
    var paramsList = nmap.get("parameters");
    var actualSyms = paramsList.map(function (p) {
      return eng.normalize(nfcObjectMap(p, eng).get("symbol"));
    });

    // P4a: PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID
    var p4aFired =
      actualSyms.length !== 19 ||
      !v3NormalizedStringSetEquals(actualSyms, CANONICAL_SYMBOL_ORDER, eng);
    if (p4aFired) {
      errors.add("PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID");
    }

    // P4b: ARRAY_ORDER_OR_SET_INVALID
    var p4bFired = false;
    if (!p4aFired && !v3StructurallyEqual(actualSyms, CANONICAL_SYMBOL_ORDER, eng)) {
      p4bFired = true;
    }

    var fixedChecks = [
      ["planner_categories", "category_id", CANONICAL_PLANNER_CATEGORY_IDS],
      ["null_control_requirements", "control_id", CANONICAL_NULL_CONTROL_IDS],
      ["research_readiness_checklist", "item_id", CANONICAL_READINESS_ITEM_IDS],
    ];
    for (var fc = 0; fc < fixedChecks.length; fc++) {
      var arrKey = fixedChecks[fc][0];
      var idKey = fixedChecks[fc][1];
      var canonIds = fixedChecks[fc][2];
      var actualIds = nmap.get(arrKey).map(function (item) {
        return eng.normalize(nfcObjectMap(item, eng).get(idKey));
      });
      if (
        actualIds.length === canonIds.length &&
        v3NormalizedStringSetEquals(actualIds, canonIds, eng) &&
        !v3StructurallyEqual(actualIds, canonIds, eng)
      ) {
        p4bFired = true;
      }
    }

    var epMap = nfcObjectMap(nmap.get("epistemic_classifications"), eng);
    var setValuedArrays = [
      epMap.get("charter_categories"),
      epMap.get("provenance_categories"),
    ];
    for (var pi = 0; pi < paramsList.length; pi++) {
      var pm = nfcObjectMap(paramsList[pi], eng);
      setValuedArrays.push(pm.get("charter_categories"), pm.get("planner_categories"));
    }
    var catList = nmap.get("planner_categories");
    for (var ci = 0; ci < catList.length; ci++) {
      var cm = nfcObjectMap(catList[ci], eng);
      setValuedArrays.push(cm.get("linked_symbols"), cm.get("linked_control_ids"));
    }
    var ncList = nmap.get("null_control_requirements");
    for (var nci = 0; nci < ncList.length; nci++) {
      var ncm = nfcObjectMap(ncList[nci], eng);
      setValuedArrays.push(
        ncm.get("primary_confounders"),
        ncm.get("linked_missing_parameters"),
        ncm.get("required_co_controls")
      );
    }
    var rrList = nmap.get("research_readiness_checklist");
    for (var rri = 0; rri < rrList.length; rri++) {
      var rrm = nfcObjectMap(rrList[rri], eng);
      setValuedArrays.push(rrm.get("linked_symbols"), rrm.get("linked_control_ids"));
    }
    for (var svIdx = 0; svIdx < setValuedArrays.length; svIdx++) {
      if (!v3IsStrictlyAsciiSortedUnique(setValuedArrays[svIdx], eng)) {
        p4bFired = true;
      }
    }
    if (p4bFired) {
      errors.add("ARRAY_ORDER_OR_SET_INVALID");
    }

    // Per-record P4c, P4d, P4e, P4f
    var p4cFiredSyms = new Set();
    var p4eFiredSyms = new Set();
    var projectedParams = [];

    for (var prIdx = 0; prIdx < paramsList.length; prIdx++) {
      var pc = projectClosed(paramsList[prIdx], SCHEMA_PARAMETER, eng);
      var sym = eng.normalize(pc.symbol);
      projectedParams.push([sym, pc]);

      // P4c: UNKNOWN_PARAMETER_COERCED
      if (OMITTED_SYMBOLS.has(sym)) {
        var authRecC = authParamBySym[sym];
        P4C_OWNED_FIELDS.forEach(function (fk) {
          if (!v3StructurallyEqual(pc[fk], authRecC[fk], eng)) {
            errors.add("UNKNOWN_PARAMETER_COERCED");
            p4cFiredSyms.add(sym);
          }
        });
      }

      // P4d: OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION
      if (Object.prototype.hasOwnProperty.call(authParamBySym, sym)) {
        var isOvr = pc.is_override_from_source_reference_nominal;
        if (isOvr === true) {
          var hasWhatIf = pc.charter_categories.some(function (c) {
            return eng.normalize(c) === "WHAT-IF PARAMETER";
          });
          if (
            v3StructurallyEqual(pc.provenance_category, "PATENT_EXPLICIT_VALUE", eng) ||
            !hasWhatIf ||
            pc.override_context === null
          ) {
            errors.add("OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION");
          }
        }
        if (isOvr === false && pc.override_context !== null) {
          errors.add("OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION");
        }
        if (
          !OMITTED_SYMBOLS.has(sym) &&
          !v3StructurallyEqual(pc.model_consumed_si, pc.source_reference_nominal_si, eng) &&
          isOvr !== true
        ) {
          errors.add("OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION");
        }
      }

      // P4e: EMBODIMENT_PARAMETER_MISMATCH
      if (EMBODIMENT_DIFF_SYMBOLS.has(sym)) {
        var authRecE = authParamBySym[sym];
        var otherRecE = otherParamBySym[sym];
        if (!v3StructurallyEqual(pc, authRecE, eng)) {
          var ovrCtx = pc.override_context;
          var condEmb =
            v3StructurallyEqual(pc.planner_value_si, otherRecE.planner_value_si, eng) ||
            v3StructurallyEqual(pc.model_consumed_si, otherRecE.model_consumed_si, eng) ||
            (ovrCtx !== null && !v3StructurallyEqual(ovrCtx.embodiment_id, embId, eng)) ||
            (pc.is_override_from_source_reference_nominal ===
              otherRecE.is_override_from_source_reference_nominal &&
              pc.is_override_from_source_reference_nominal !==
                authRecE.is_override_from_source_reference_nominal);
          if (condEmb) {
            errors.add("EMBODIMENT_PARAMETER_MISMATCH");
            p4eFiredSyms.add(sym);
          }
        }
      }
    }

    // P4f: PARAMETER_TABLE_TAMPERED
    if (!p4aFired) {
      var actualCounts = Object.create(null);
      for (var cntIdx = 0; cntIdx < projectedParams.length; cntIdx++) {
        var cat = eng.normalize(projectedParams[cntIdx][1].provenance_category);
        actualCounts[cat] = (actualCounts[cat] || 0) + 1;
      }
      if (!v3StructurallyEqual(actualCounts, EXPECTED_PROVENANCE_CATEGORY_COUNTS, eng)) {
        errors.add("PARAMETER_TABLE_TAMPERED");
      }
    }

    var paramFieldKeys = Object.keys(SCHEMA_PARAMETER.fields);
    for (var pfIdx = 0; pfIdx < projectedParams.length; pfIdx++) {
      var pSym = projectedParams[pfIdx][0];
      var pObj = projectedParams[pfIdx][1];
      if (!Object.prototype.hasOwnProperty.call(authParamBySym, pSym)) continue;
      var aRec = authParamBySym[pSym];
      var ownedC = p4cFiredSyms.has(pSym);
      var ownedE = p4eFiredSyms.has(pSym);
      for (var kf = 0; kf < paramFieldKeys.length; kf++) {
        var fk2 = paramFieldKeys[kf];
        if ((ownedC && P4C_OWNED_FIELDS.has(fk2)) || (ownedE && P4E_OWNED_FIELDS.has(fk2))) {
          continue;
        }
        if (!v3StructurallyEqual(pObj[fk2], aRec[fk2], eng)) {
          errors.add("PARAMETER_TABLE_TAMPERED");
          break;
        }
      }
    }

    // P5: GOVERNANCE_DISCLOSURE_TAMPERED
    var projGov = projectClosed(
      nmap.get("governance_and_scientific_disclosures"),
      SCHEMA_GOVERNANCE,
      eng
    );
    if (!v3StructurallyEqual(projGov, auth.governance_and_scientific_disclosures, eng)) {
      errors.add("GOVERNANCE_DISCLOSURE_TAMPERED");
    }

    // P6: NULL_CONTROL_LINKAGE_TAMPERED
    var projNc = projectClosed(
      nmap.get("null_control_requirements"),
      { kind: "array", item: SCHEMA_NULL_CONTROL },
      eng
    );
    if (!v3StructurallyEqual(projNc, auth.null_control_requirements, eng)) {
      errors.add("NULL_CONTROL_LINKAGE_TAMPERED");
    }

    // P7: MANDATORY_DISCLAIMER_OR_EPISTEMIC_TAMPERED
    var projEp = projectClosed(nmap.get("epistemic_classifications"), SCHEMA_EPISTEMIC, eng);
    var projCats = projectClosed(
      nmap.get("planner_categories"),
      { kind: "array", item: SCHEMA_PLANNER_CATEGORY },
      eng
    );
    var projRr = projectClosed(
      nmap.get("research_readiness_checklist"),
      { kind: "array", item: SCHEMA_READINESS_ITEM },
      eng
    );
    if (
      !v3StructurallyEqual(nmap.get("asset_kind"), auth.asset_kind, eng) ||
      !v3StructurallyEqual(
        nmap.get("overall_readiness_status"),
        auth.overall_readiness_status,
        eng
      ) ||
      !v3StructurallyEqual(
        nmap.get("mandatory_safety_and_non_construction_disclaimer"),
        MANDATORY_SAFETY_AND_NON_CONSTRUCTION_DISCLAIMER,
        eng
      ) ||
      !v3StructurallyEqual(projEp, auth.epistemic_classifications, eng) ||
      !v3StructurallyEqual(projCats, auth.planner_categories, eng) ||
      !v3StructurallyEqual(projRr, auth.research_readiness_checklist, eng)
    ) {
      errors.add("MANDATORY_DISCLAIMER_OR_EPISTEMIC_TAMPERED");
    }

    // Phase 2 — Non-short-circuiting pinned embodiment digest check (P8)
    var computedSha = computeV3AssetPreimageSha256(asset, { engine: eng });
    var claimedSha = eng.normalize(nmap.get("projection_payload_sha256"));
    var pinnedSha = trustRoot.payload_sha256_by_embodiment[embId];
    if (computedSha !== claimedSha || computedSha !== pinnedSha) {
      errors.add("PROJECTION_DIGEST_MISMATCH");
    }

    var sortedErrors = Array.from(errors).sort(compareUtf16);
    return {
      ok: sortedErrors.length === 0,
      digest_computable: true,
      primary_error_code: selectPrimaryError(sortedErrors),
      errors: sortedErrors,
    };
  }

  function validateV3PlannerAssetJsonText(rawText, options) {
    var opts = options || {};
    var eng = opts.engine || getDefaultNfcEngine();
    var tr = opts.trustRoot || PRODUCTION_TRUST_ROOT;
    var parsed = parseStrictV3JsonText(rawText, { engine: eng, requireObjectRoot: true });
    if (parsed.error !== null) {
      return phase0Fail(parsed.error);
    }
    return validateAssetAfterParse(parsed.value, tr, eng);
  }

  function validateV3PlannerAssetObject(obj, options) {
    var opts = options || {};
    var eng = opts.engine || getDefaultNfcEngine();
    var tr = opts.trustRoot || PRODUCTION_TRUST_ROOT;
    var memErr = validateInMemoryJsonValue(obj, { engine: eng, requireObjectRoot: true });
    if (memErr !== null) {
      return phase0Fail(memErr);
    }
    return validateAssetAfterParse(obj, tr, eng);
  }

  function validateV3PlannerBundleJsonText(rawText, options) {
    var opts = options || {};
    var eng = opts.engine || getDefaultNfcEngine();
    var tr = opts.trustRoot || PRODUCTION_TRUST_ROOT;

    // Step 1: Missing / null / undefined / non-string / empty -> BUNDLE_UNAVAILABLE
    if (rawText === null || rawText === undefined || typeof rawText !== "string" || rawText.trim() === "") {
      return {
        ok: false,
        primary_error_code: "BUNDLE_UNAVAILABLE",
        errors: ["BUNDLE_UNAVAILABLE"],
        assets: {},
      };
    }

    // Step 2: Phase-0 strict JSON text parser
    var parsed = parseStrictV3JsonText(rawText, { engine: eng, requireObjectRoot: true });
    if (parsed.error !== null) {
      return {
        ok: false,
        primary_error_code: parsed.error,
        errors: [parsed.error],
        assets: {},
      };
    }

    var bMap = nfcObjectMap(parsed.value, eng);

    // Step 3: Total Schema-Version Gate (key presence & string type BEFORE v3Nfc)
    if (
      !bMap.has("schema_version") ||
      typeof bMap.get("schema_version") !== "string" ||
      eng.normalize(bMap.get("schema_version")) !== "v3.0"
    ) {
      return {
        ok: false,
        primary_error_code: "UNSUPPORTED_SCHEMA_VERSION",
        errors: ["UNSUPPORTED_SCHEMA_VERSION"],
        assets: {},
      };
    }

    // Step 4: Total Closed 4-Key Bundle Envelope Gate
    var bundleReqKeys = [
      "assets_by_embodiment",
      "bundle_kind",
      "default_embodiment_id",
      "schema_version",
    ];
    var bKeys = Array.from(bMap.keys());
    var envelopeOk =
      v3NormalizedStringSetEquals(bKeys, bundleReqKeys, eng) &&
      isPlainObject(bMap.get("assets_by_embodiment")) &&
      typeof bMap.get("bundle_kind") === "string" &&
      eng.normalize(bMap.get("bundle_kind")) === "V3_PLANNER_DUAL_EMBODIMENT_BUNDLE" &&
      typeof bMap.get("default_embodiment_id") === "string" &&
      eng.normalize(bMap.get("default_embodiment_id")) === EMBODIMENT_FIG21;
    if (!envelopeOk) {
      return {
        ok: false,
        primary_error_code: "BUNDLE_STRUCTURAL_SHAPE_INVALID",
        errors: ["BUNDLE_STRUCTURAL_SHAPE_INVALID"],
        assets: {},
      };
    }

    // Step 5: Required embodiment key set + child validation (non-short-circuiting)
    var aMap = nfcObjectMap(bMap.get("assets_by_embodiment"), eng);
    var reqEmbs = CANONICAL_EMBODIMENTS.slice().sort(compareUtf16);
    var bundleErrors = new Set();
    var assetsResults = {};

    for (var ri = 0; ri < reqEmbs.length; ri++) {
      if (!aMap.has(reqEmbs[ri])) {
        bundleErrors.add("BUNDLE_REQUIRED_EMBODIMENT_MISSING");
      }
    }
    aMap.forEach(function (_, k) {
      if (reqEmbs.indexOf(k) === -1) {
        bundleErrors.add("BUNDLE_UNEXPECTED_EMBODIMENT_KEY");
      }
    });

    for (var ki = 0; ki < reqEmbs.length; ki++) {
      var K = reqEmbs[ki];
      if (!aMap.has(K)) continue;
      var child = aMap.get(K);
      if (isPlainObject(child)) {
        var cMap = nfcObjectMap(child, eng);
        if (
          cMap.has("embodiment_id") &&
          typeof cMap.get("embodiment_id") === "string" &&
          eng.normalize(cMap.get("embodiment_id")) !== K
        ) {
          bundleErrors.add("BUNDLE_EMBODIMENT_KEY_MISMATCH");
        }
      }
      var childRes = validateV3PlannerAssetObject(child, { trustRoot: tr, engine: eng });
      assetsResults[K] = childRes;
      for (var ce = 0; ce < childRes.errors.length; ce++) {
        bundleErrors.add(childRes.errors[ce]);
      }
    }

    var sortedErrors = Array.from(bundleErrors).sort(compareUtf16);
    var ok = sortedErrors.length === 0;
    return {
      ok: ok,
      primary_error_code: selectPrimaryError(sortedErrors),
      errors: sortedErrors,
      // Zero Partial Acceptance Rule (§2.6.3 Step 6)
      assets: ok ? assetsResults : {},
    };
  }

  return Object.freeze({
    PINNED_UNICODE_VERSION: PINNED_UNICODE_VERSION,
    PINNED_V3_NFC_TABLE_BYTE_LENGTH: PINNED_V3_NFC_TABLE_BYTE_LENGTH,
    PINNED_V3_NFC_TABLE_SHA256: PINNED_V3_NFC_TABLE_SHA256,
    PINNED_SOURCE_COMMIT_SHA: PINNED_SOURCE_COMMIT_SHA,
    PINNED_V3_SPEC_BLOB_SHA1: PINNED_V3_SPEC_BLOB_SHA1,
    PINNED_PATENT_GEOMETRY_BLOB_SHA1: PINNED_PATENT_GEOMETRY_BLOB_SHA1,
    PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT:
      PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT,
    DOC_FIXTURE_SOURCE_COMMIT_SHA: DOC_FIXTURE_SOURCE_COMMIT_SHA,
    DOC_FIXTURE_V3_SPEC_BLOB_SHA1: DOC_FIXTURE_V3_SPEC_BLOB_SHA1,
    DOC_FIXTURE_PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT:
      DOC_FIXTURE_PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT,
    PRODUCTION_TRUST_ROOT: PRODUCTION_TRUST_ROOT,
    DOC_FIXTURE_TRUST_ROOT: DOC_FIXTURE_TRUST_ROOT,
    MANDATORY_SAFETY_AND_NON_CONSTRUCTION_DISCLAIMER:
      MANDATORY_SAFETY_AND_NON_CONSTRUCTION_DISCLAIMER,
    FORBIDDEN_P2_COMPUTATIONAL_KEYS: FORBIDDEN_P2_COMPUTATIONAL_KEYS,
    ERROR_PRECEDENCE_ORDER: ERROR_PRECEDENCE_ORDER,
    encodeUtf8Bytes: encodeUtf8Bytes,
    v3Sha256Hex: v3Sha256Hex,
    serializeCompactNfcTableJson: serializeCompactNfcTableJson,
    createV3Nfc16Engine: createV3Nfc16Engine,
    initDefaultEngineFromHost: initDefaultEngineFromHost,
    getDefaultNfcEngine: getDefaultNfcEngine,
    v3Nfc: v3Nfc,
    parseStrictV3JsonText: parseStrictV3JsonText,
    validateInMemoryJsonValue: validateInMemoryJsonValue,
    formatV3CanonNumber: formatV3CanonNumber,
    serializeV3CanonJson: serializeV3CanonJson,
    computeV3AssetPreimageSha256: computeV3AssetPreimageSha256,
    v3StructurallyEqual: v3StructurallyEqual,
    v3NormalizedStringSetEquals: v3NormalizedStringSetEquals,
    v3IsStrictlyAsciiSortedUnique: v3IsStrictlyAsciiSortedUnique,
    projectClosed: projectClosed,
    buildAuthoritativeAsset: buildAuthoritativeAsset,
    validateV3PlannerAssetJsonText: validateV3PlannerAssetJsonText,
    validateV3PlannerAssetObject: validateV3PlannerAssetObject,
    validateV3PlannerBundleJsonText: validateV3PlannerBundleJsonText,
  });
});
