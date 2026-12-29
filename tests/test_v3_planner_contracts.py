"""V3-A Provisional Test-Article & Experiment Planner — Contract & Parity Tests.

Implements all 8 required Slice V3-A test identifiers from
docs/V3_TEST_ARTICLE_PLANNER_SPEC.md (§7.2):
  1. test_v3a_dual_embodiment_separately_allocated_and_total_bundle_controls
  2. test_v3a_pinned_nfc16_recursive_structural_equality_nested_malformed_and_compound_fatal_fixtures
  3. test_v3a_enforces_null_for_all_four_omitted_parameters_and_isolated_surrogate
  4. test_v3a_distinguishes_source_ref_patent_nominal_and_override_non_inheritance
  5. test_v3a_rejects_unauthorized_p2_computational_fields
  6. test_v3a_pinned_nfc16_binary64_exact_integer_roundtrip_edge_vectors_and_duplicate_surrogate_rejection
  7. test_v3a_embedded_golden_assets_parity
  8. test_v3_preserves_frozen_blobs_v2_pending_literal_and_v1_bridge_allowlist

Verifies exact cross-runtime parity across Python 3.12, Node.js, and offline
Playwright Chromium (<script> wrapper loading explorer/v3_nfc_16_0_0_tables.js,
explorer/v3_planner_data.js, and explorer/v3_planner_validator.js).
"""

from __future__ import annotations

import ast
import copy
import hashlib
import json
import math
import os
from pathlib import Path
import re
import struct
import subprocess
import unittest
from typing import Any

import v3_planner_validator as v3v
from scripts import generate_v3_planner_data as v3gen

REPO_ROOT = Path(__file__).resolve().parent.parent
SPEC_PATH = REPO_ROOT / "docs" / "V3_TEST_ARTICLE_PLANNER_SPEC.md"
VALIDATOR_JS_PATH = REPO_ROOT / "explorer" / "v3_planner_validator.js"
NFC_TABLES_JSON_PATH = REPO_ROOT / "explorer" / "v3_nfc_16_0_0_tables.json"
NFC_TABLES_JS_PATH = REPO_ROOT / "explorer" / "v3_nfc_16_0_0_tables.js"
PLANNER_DATA_JSON_PATH = REPO_ROOT / "explorer" / "v3_planner_data.json"
PLANNER_DATA_JS_PATH = REPO_ROOT / "explorer" / "v3_planner_data.js"


def _extract_embedded_fixture_bytes(spec_text: str, fixture_id: str) -> bytes:
    """Extract verbatim UTF-8 fixture bytes per §6.5 extraction rule."""
    begin_marker = f"<!-- BEGIN_NORMATIVE_FIXTURE: {fixture_id} -->"
    end_marker = f"<!-- END_NORMATIVE_FIXTURE: {fixture_id} -->"
    b_idx = spec_text.index(begin_marker)
    e_idx = spec_text.index(end_marker, b_idx)
    block = spec_text[b_idx + len(begin_marker) : e_idx]
    fence_start = block.index("````")
    content_start = block.index("\n", fence_start) + 1
    closing_fence = block.rindex("\n````")
    # Include the single trailing LF immediately preceding closing ```` fence line
    payload = block[content_start : closing_fence + 1]
    return payload.encode("utf-8")


def _run_node_json(js_script: str, payload: Any = None) -> Any:
    """Execute a Node.js helper passing JSON payload via stdin and parsing JSON stdout."""
    proc = subprocess.run(
        ["node", "-e", js_script],
        input=json.dumps(payload, ensure_ascii=False) if payload is not None else "",
        text=True,
        capture_output=True,
        cwd=str(REPO_ROOT),
        check=False,
    )
    if proc.returncode != 0:
        raise AssertionError(
            f"Node.js execution failed (rc={proc.returncode}):\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
        )
    return json.loads(proc.stdout)


def _find_param(asset: dict[str, Any], symbol: str) -> dict[str, Any]:
    for p in asset["parameters"]:
        if p["symbol"] == symbol:
            return p
    raise KeyError(symbol)


def _find_nc(asset: dict[str, Any], control_id: str) -> dict[str, Any]:
    for nc in asset["null_control_requirements"]:
        if nc["control_id"] == control_id:
            return nc
    raise KeyError(control_id)


def _make_doc_bundle_dict() -> dict[str, Any]:
    return v3v.build_authoritative_v3_planner_bundle(
        source_commit_sha=v3v.DOC_FIXTURE_SOURCE_COMMIT_SHA,
        v3_spec_blob_sha1=v3v.DOC_FIXTURE_V3_SPEC_BLOB_SHA1,
    )


def _build_43_negative_single_asset_fixtures(
    fig21_base: dict[str, Any], figs48_base: dict[str, Any]
) -> list[tuple[str, str, bool, str, list[str]]]:
    """Construct all 43 concrete negative single-asset fixtures (Table 2.7A: F1-NEG-01..22E).

    Returns list of (fixture_id, raw_json_text, expected_digest_computable,
                     expected_primary_error_code, expected_errors_sorted).
    """
    cases: list[tuple[str, str, bool, str, list[str]]] = []

    def dump(obj: dict[str, Any]) -> str:
        return json.dumps(obj, ensure_ascii=False)

    # F1-NEG-01: Alter V.planner_value_si (25000 -> 30000)
    a = copy.deepcopy(fig21_base)
    _find_param(a, "V")["planner_value_si"] = 30000
    cases.append((
        "F1-NEG-01", dump(a), True,
        "PARAMETER_TABLE_TAMPERED",
        ["PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-02: Reclassify r_tip to MODELING_ASSUMPTION with numeric 0
    a = copy.deepcopy(fig21_base)
    p = _find_param(a, "r_tip")
    p["provenance_category"] = "MODELING_ASSUMPTION"
    p["planner_value_si"] = 0
    p["model_consumed_si"] = 0
    p["source_reference_nominal_si"] = 0
    p["display_value"] = "0 m"
    p["missing_info_status"] = "MODELING_ASSUMPTION_UNBOUNDED"
    p["blocks_physical_specification"] = False
    p["charter_categories"] = ["WHAT-IF PARAMETER"]
    cases.append((
        "F1-NEG-02", dump(a), True,
        "UNKNOWN_PARAMETER_COERCED",
        ["PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH", "UNKNOWN_PARAMETER_COERCED"],
    ))

    # F1-NEG-03: Coerce ONLY D_enclosure.planner_value_si from null to 0.025 (Rule S3)
    a = copy.deepcopy(fig21_base)
    _find_param(a, "D_enclosure")["planner_value_si"] = 0.025
    cases.append((
        "F1-NEG-03", dump(a), True,
        "UNKNOWN_PARAMETER_COERCED",
        ["PROJECTION_DIGEST_MISMATCH", "UNKNOWN_PARAMETER_COERCED"],
    ))

    # F1-NEG-04A: Alter ONLY S.units ("m" -> "mm")
    a = copy.deepcopy(fig21_base)
    _find_param(a, "S")["units"] = "mm"
    cases.append((
        "F1-NEG-04A", dump(a), True,
        "PARAMETER_TABLE_TAMPERED",
        ["PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-04B: Alter ONLY W_gnd.source_citation
    a = copy.deepcopy(fig21_base)
    _find_param(a, "W_gnd")["source_citation"] = "Forged citation"
    cases.append((
        "F1-NEG-04B", dump(a), True,
        "PARAMETER_TABLE_TAMPERED",
        ["PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-05A: Append duplicate V record (20 records; Rules S2 & S4)
    a = copy.deepcopy(fig21_base)
    a["parameters"].append(copy.deepcopy(_find_param(a, "V")))
    cases.append((
        "F1-NEG-05A", dump(a), True,
        "PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID",
        ["PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-05B: Omit wiring_geometry record (18 records; Rules S2 & S4)
    a = copy.deepcopy(fig21_base)
    a["parameters"] = [x for x in a["parameters"] if x["symbol"] != "wiring_geometry"]
    cases.append((
        "F1-NEG-05B", dump(a), True,
        "PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID",
        ["PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-05C: Append extra 20th symbol "X_extra" (20 records; Rules S2 & S4)
    a = copy.deepcopy(fig21_base)
    extra = copy.deepcopy(_find_param(a, "V"))
    extra["symbol"] = "X_extra"
    a["parameters"].append(extra)
    cases.append((
        "F1-NEG-05C", dump(a), True,
        "PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID",
        ["PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-06A: Swap primary_confounders between NC-VAC and NC-WALL
    a = copy.deepcopy(fig21_base)
    vac, wall = _find_nc(a, "NC-VAC"), _find_nc(a, "NC-WALL")
    vac["primary_confounders"], wall["primary_confounders"] = (
        wall["primary_confounders"],
        vac["primary_confounders"],
    )
    cases.append((
        "F1-NEG-06A", dump(a), True,
        "NULL_CONTROL_LINKAGE_TAMPERED",
        ["NULL_CONTROL_LINKAGE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-06B: Swap linked_missing_parameters between NC-VAC and NC-WALL
    a = copy.deepcopy(fig21_base)
    vac, wall = _find_nc(a, "NC-VAC"), _find_nc(a, "NC-WALL")
    vac["linked_missing_parameters"], wall["linked_missing_parameters"] = (
        wall["linked_missing_parameters"],
        vac["linked_missing_parameters"],
    )
    cases.append((
        "F1-NEG-06B", dump(a), True,
        "NULL_CONTROL_LINKAGE_TAMPERED",
        ["NULL_CONTROL_LINKAGE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-07: Forged digest (alter V.planner_value_si=30000 AND recompute projection_payload_sha256)
    a = copy.deepcopy(fig21_base)
    _find_param(a, "V")["planner_value_si"] = 30000
    a["projection_payload_sha256"] = v3v.compute_v3_asset_preimage_sha256(a)
    cases.append((
        "F1-NEG-07", dump(a), True,
        "PARAMETER_TABLE_TAMPERED",
        ["PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-08: Swapped embodiment_id ONLY
    a = copy.deepcopy(fig21_base)
    a["embodiment_id"] = v3v.EMBODIMENT_FIGS48
    cases.append((
        "F1-NEG-08", dump(a), True,
        "BLADE_COUNT_MISMATCH",
        ["BLADE_COUNT_MISMATCH", "EMBODIMENT_PARAMETER_MISMATCH", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-09: Wrong trusted digest (valid FIG_21 stamped with FIGS_4_TO_8 pinned digest)
    a = copy.deepcopy(fig21_base)
    a["projection_payload_sha256"] = figs48_base["projection_payload_sha256"]
    cases.append((
        "F1-NEG-09", dump(a), True,
        "PROJECTION_DIGEST_MISMATCH",
        ["PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-10A: Mixed-embodiment W_base
    a = copy.deepcopy(fig21_base)
    for idx, p in enumerate(a["parameters"]):
        if p["symbol"] == "W_base":
            a["parameters"][idx] = copy.deepcopy(_find_param(figs48_base, "W_base"))
    cases.append((
        "F1-NEG-10A", dump(a), True,
        "EMBODIMENT_PARAMETER_MISMATCH",
        ["EMBODIMENT_PARAMETER_MISMATCH", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-10B: Mixed-embodiment epsilon_r
    a = copy.deepcopy(fig21_base)
    for idx, p in enumerate(a["parameters"]):
        if p["symbol"] == "epsilon_r":
            a["parameters"][idx] = copy.deepcopy(_find_param(figs48_base, "epsilon_r"))
    cases.append((
        "F1-NEG-10B", dump(a), True,
        "EMBODIMENT_PARAMETER_MISMATCH",
        ["EMBODIMENT_PARAMETER_MISMATCH", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-11: Incorrect blade count
    a = copy.deepcopy(fig21_base)
    a["num_blades"] = 1
    cases.append((
        "F1-NEG-11", dump(a), True,
        "BLADE_COUNT_MISMATCH",
        ["BLADE_COUNT_MISMATCH", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-12: Override epistemic inheritance violation on V
    a = copy.deepcopy(fig21_base)
    pv = _find_param(a, "V")
    pv["model_consumed_si"] = 30000
    pv["planner_value_si"] = 30000
    pv["is_override_from_source_reference_nominal"] = True
    pv["override_context"] = {
        "consumed_value_si": 30000,
        "embodiment_id": v3v.EMBODIMENT_FIG21,
        "override_reason": "Illegal patent explicit override test",
        "source_reference_nominal_si": 25000,
    }
    cases.append((
        "F1-NEG-12", dump(a), True,
        "OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION",
        [
            "OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION",
            "PARAMETER_TABLE_TAMPERED",
            "PROJECTION_DIGEST_MISMATCH",
        ],
    ))

    # F1-NEG-13A: Inject forbidden P2 key inside governance_and_scientific_disclosures (Rule S1)
    a = copy.deepcopy(fig21_base)
    a["governance_and_scientific_disclosures"]["partial_diagnostic_rss_n"] = 0.001
    cases.append((
        "F1-NEG-13A", dump(a), True,
        "UNAUTHORIZED_P2_COMPUTATIONAL_FIELD",
        ["PROJECTION_DIGEST_MISMATCH", "UNAUTHORIZED_P2_COMPUTATIONAL_FIELD"],
    ))

    # F1-NEG-13B: Inject forbidden P2 key at top level (Rule S1)
    a = copy.deepcopy(fig21_base)
    a["blade_force_n"] = -0.5
    cases.append((
        "F1-NEG-13B", dump(a), True,
        "UNAUTHORIZED_P2_COMPUTATIONAL_FIELD",
        ["PROJECTION_DIGEST_MISMATCH", "UNAUTHORIZED_P2_COMPUTATIONAL_FIELD"],
    ))

    # F1-NEG-13C: Inject non-P2 unknown extra key at top level
    a = copy.deepcopy(fig21_base)
    a["custom_note"] = "unexpected"
    cases.append((
        "F1-NEG-13C", dump(a), True,
        "UNEXPECTED_EXTRA_KEY",
        ["PROJECTION_DIGEST_MISMATCH", "UNEXPECTED_EXTRA_KEY"],
    ))

    # F1-NEG-14A: Coerce combined_uncertainty_rss_n from null to 0
    a = copy.deepcopy(fig21_base)
    a["governance_and_scientific_disclosures"]["combined_uncertainty_rss_n"] = 0
    cases.append((
        "F1-NEG-14A", dump(a), True,
        "GOVERNANCE_DISCLOSURE_TAMPERED",
        ["GOVERNANCE_DISCLOSURE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-14B: Change p2_computational_resolution_code to RESOLVED
    a = copy.deepcopy(fig21_base)
    a["governance_and_scientific_disclosures"]["p2_computational_resolution_code"] = "RESOLVED"
    cases.append((
        "F1-NEG-14B", dump(a), True,
        "GOVERNANCE_DISCLOSURE_TAMPERED",
        ["GOVERNANCE_DISCLOSURE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-15: Multi-failure
    a = copy.deepcopy(fig21_base)
    a["blade_force_n"] = -0.5
    a["num_blades"] = 1
    _find_param(a, "D_enclosure")["planner_value_si"] = 0.025
    vac, wall = _find_nc(a, "NC-VAC"), _find_nc(a, "NC-WALL")
    vac["linked_missing_parameters"], wall["linked_missing_parameters"] = (
        wall["linked_missing_parameters"],
        vac["linked_missing_parameters"],
    )
    cases.append((
        "F1-NEG-15", dump(a), True,
        "UNAUTHORIZED_P2_COMPUTATIONAL_FIELD",
        [
            "BLADE_COUNT_MISMATCH",
            "NULL_CONTROL_LINKAGE_TAMPERED",
            "PROJECTION_DIGEST_MISMATCH",
            "UNAUTHORIZED_P2_COMPUTATIONAL_FIELD",
            "UNKNOWN_PARAMETER_COERCED",
        ],
    ))

    # F1-NEG-16: Delete top-level parameters key
    a = copy.deepcopy(fig21_base)
    del a["parameters"]
    cases.append((
        "F1-NEG-16", dump(a), False,
        "ASSET_STRUCTURAL_SHAPE_INVALID",
        ["ASSET_STRUCTURAL_SHAPE_INVALID"],
    ))

    # F1-NEG-17: Unknown embodiment_id
    a = copy.deepcopy(fig21_base)
    a["embodiment_id"] = "FIG_99_UNKNOWN"
    cases.append((
        "F1-NEG-17", dump(a), False,
        "UNKNOWN_EMBODIMENT_ID",
        ["UNKNOWN_EMBODIMENT_ID"],
    ))

    # F1-NEG-18: Unsupported schema_version
    a = copy.deepcopy(fig21_base)
    a["schema_version"] = "v9.0"
    cases.append((
        "F1-NEG-18", dump(a), False,
        "UNSUPPORTED_SCHEMA_VERSION",
        ["UNSUPPORTED_SCHEMA_VERSION"],
    ))

    # F1-NEG-19A..19G: Nested Phase-0 structural failures
    a = copy.deepcopy(fig21_base)
    _find_nc(a, "NC-VAC")["primary_confounders"] = None
    cases.append(("F1-NEG-19A", dump(a), False, "ASSET_STRUCTURAL_SHAPE_INVALID", ["ASSET_STRUCTURAL_SHAPE_INVALID"]))

    a = copy.deepcopy(fig21_base)
    del a["source_provenance"]["p2_r18_documentary_citation"]["review_url"]
    cases.append(("F1-NEG-19B", dump(a), False, "ASSET_STRUCTURAL_SHAPE_INVALID", ["ASSET_STRUCTURAL_SHAPE_INVALID"]))

    a = copy.deepcopy(fig21_base)
    _find_param(a, "W_base")["override_context"]["consumed_value_si"] = "0.05715"
    cases.append(("F1-NEG-19C", dump(a), False, "ASSET_STRUCTURAL_SHAPE_INVALID", ["ASSET_STRUCTURAL_SHAPE_INVALID"]))

    a = copy.deepcopy(fig21_base)
    a["epistemic_classifications"]["whole_body_propulsion_not_established"] = "true"
    cases.append(("F1-NEG-19D", dump(a), False, "ASSET_STRUCTURAL_SHAPE_INVALID", ["ASSET_STRUCTURAL_SHAPE_INVALID"]))

    a = copy.deepcopy(fig21_base)
    a["governance_and_scientific_disclosures"]["combined_uncertainty_rss_n"] = "0"
    cases.append(("F1-NEG-19E", dump(a), False, "ASSET_STRUCTURAL_SHAPE_INVALID", ["ASSET_STRUCTURAL_SHAPE_INVALID"]))

    a = copy.deepcopy(fig21_base)
    a["research_readiness_checklist"][0]["linked_control_ids"] = None
    cases.append(("F1-NEG-19F", dump(a), False, "ASSET_STRUCTURAL_SHAPE_INVALID", ["ASSET_STRUCTURAL_SHAPE_INVALID"]))

    a = copy.deepcopy(fig21_base)
    _find_param(a, "D_enclosure")["modeling_surrogate_disclosure"]["surrogate_value_si"] = "0.025"
    cases.append(("F1-NEG-19G", dump(a), False, "ASSET_STRUCTURAL_SHAPE_INVALID", ["ASSET_STRUCTURAL_SHAPE_INVALID"]))

    # F1-NEG-20A: Compound fatal Phase-0 (schema_version + embodiment_id + missing parameters)
    a = copy.deepcopy(fig21_base)
    a["schema_version"] = "v9.0"
    a["embodiment_id"] = "FIG_99_UNKNOWN"
    del a["parameters"]
    cases.append(("F1-NEG-20A", dump(a), False, "UNSUPPORTED_SCHEMA_VERSION", ["UNSUPPORTED_SCHEMA_VERSION"]))

    # F1-NEG-20B: Compound fatal Phase-0 + Phase-1/2
    a = copy.deepcopy(fig21_base)
    _find_nc(a, "NC-VAC")["primary_confounders"] = None
    a["blade_force_n"] = -0.5
    a["num_blades"] = 1
    cases.append(("F1-NEG-20B", dump(a), False, "ASSET_STRUCTURAL_SHAPE_INVALID", ["ASSET_STRUCTURAL_SHAPE_INVALID"]))

    # F1-NEG-20C: Compound fatal raw JSON duplicate key + nested null array
    a = copy.deepcopy(fig21_base)
    _find_nc(a, "NC-VAC")["primary_confounders"] = None
    raw_20c = dump(a).replace('"num_blades": 9', '"num_blades": 9, "num_blades": 9', 1)
    cases.append(("F1-NEG-20C", raw_20c, False, "RAW_DUPLICATE_JSON_KEY", ["RAW_DUPLICATE_JSON_KEY"]))

    # F1-NEG-21A: NFC-equivalent duplicate in set-valued array
    a = copy.deepcopy(fig21_base)
    _find_param(a, "r_tip")["charter_categories"] = [
        "UNVERIFIED NUMERICAL OUTPUT",
        "e\u0301",
        "\u00e9",
    ]
    cases.append((
        "F1-NEG-21A", dump(a), True,
        "ARRAY_ORDER_OR_SET_INVALID",
        ["ARRAY_ORDER_OR_SET_INVALID", "PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-21B: Cross-version U+0897 V3-NFC-16.0.0 duplicate in set-valued array
    a = copy.deepcopy(fig21_base)
    _find_param(a, "r_tip")["charter_categories"] = [
        "UNVERIFIED NUMERICAL OUTPUT",
        "a\u0345\u0897",
        "a\u0897\u0345",
    ]
    cases.append((
        "F1-NEG-21B", dump(a), True,
        "ARRAY_ORDER_OR_SET_INVALID",
        ["ARRAY_ORDER_OR_SET_INVALID", "PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-22A: Cross-version U+0897 nested extra-key normalized collision + num_blades = 1
    a = copy.deepcopy(fig21_base)
    a["num_blades"] = 1
    raw_22a = dump(a).replace(
        '"combined_uncertainty_rss_n": null',
        '"a\\u0345\\u0897": 1, "a\\u0897\\u0345": 2, "combined_uncertainty_rss_n": null',
        1,
    )
    cases.append(("F1-NEG-22A", raw_22a, False, "NORMALIZED_KEY_COLLISION", ["NORMALIZED_KEY_COLLISION"]))

    # F1-NEG-22B: Cross-version U+0897 single-string canonical byte & preimage SHA-256 parity
    a = copy.deepcopy(fig21_base)
    _find_param(a, "W_gnd")["source_citation"] = "a\u0345\u0897"
    cases.append((
        "F1-NEG-22B", dump(a), True,
        "PARAMETER_TABLE_TAMPERED",
        ["PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"],
    ))

    # F1-NEG-22C: Post-16.0.0 Unicode 17.0 U+1E6E3 bidirectional immunity (RFC 8259 surrogate pair)
    raw_22c = dump(fig21_base).replace(
        '"combined_uncertainty_rss_n": null',
        '"a\\u0345\\uD839\\uDEE3": 1, "a\\uD839\\uDEE3\\u0345": 2, "combined_uncertainty_rss_n": null',
        1,
    )
    cases.append((
        "F1-NEG-22C", raw_22c, True,
        "UNEXPECTED_EXTRA_KEY",
        ["PROJECTION_DIGEST_MISMATCH", "UNEXPECTED_EXTRA_KEY"],
    ))

    # F1-NEG-22D: Compound Phase-0 precedence with U+0897 collision + schema_version + null array
    a = copy.deepcopy(fig21_base)
    a["schema_version"] = "v9.0"
    _find_nc(a, "NC-VAC")["primary_confounders"] = None
    raw_22d = dump(a).replace(
        '"combined_uncertainty_rss_n": null',
        '"a\\u0345\\u0897": 1, "a\\u0897\\u0345": 2, "combined_uncertainty_rss_n": null',
        1,
    )
    cases.append(("F1-NEG-22D", raw_22d, False, "NORMALIZED_KEY_COLLISION", ["NORMALIZED_KEY_COLLISION"]))

    # F1-NEG-22E: Invalid raw JSON wire braced Unicode escape \u{1E6E3}
    a = copy.deepcopy(fig21_base)
    a["num_blades"] = 1
    raw_22e = dump(a).replace(
        '"combined_uncertainty_rss_n": null',
        '"a\\u0345\\u{1E6E3}": 1, "a\\u{1E6E3}\\u0345": 2, "combined_uncertainty_rss_n": null',
        1,
    )
    cases.append(("F1-NEG-22E", raw_22e, False, "INVALID_NON_FINITE_OR_TYPE", ["INVALID_NON_FINITE_OR_TYPE"]))

    assert len(cases) == 43, f"Expected 43 negative single-asset fixtures, got {len(cases)}"
    return cases


def _build_18_bundle_fixtures(
    bundle_base: dict[str, Any],
) -> list[tuple[str, Any, bool, str | None, list[str]]]:
    """Construct all 18 Table 2.7B bundle fixtures (B-POS-01, B-NEG-01..13)."""
    cases: list[tuple[str, Any, bool, str | None, list[str]]] = []

    def dump(obj: Any) -> str:
        return json.dumps(obj, ensure_ascii=False)

    # B-POS-01
    cases.append(("B-POS-01", dump(bundle_base), True, None, []))

    # B-NEG-01: Omit FIGS_4_TO_8
    b = copy.deepcopy(bundle_base)
    del b["assets_by_embodiment"][v3v.EMBODIMENT_FIGS48]
    cases.append(("B-NEG-01", dump(b), False, "BUNDLE_REQUIRED_EMBODIMENT_MISSING", ["BUNDLE_REQUIRED_EMBODIMENT_MISSING"]))

    # B-NEG-02: Extra unknown key FIG_99
    b = copy.deepcopy(bundle_base)
    b["assets_by_embodiment"]["FIG_99"] = copy.deepcopy(bundle_base["assets_by_embodiment"][v3v.EMBODIMENT_FIG21])
    cases.append(("B-NEG-02", dump(b), False, "BUNDLE_UNEXPECTED_EMBODIMENT_KEY", ["BUNDLE_UNEXPECTED_EMBODIMENT_KEY"]))

    # B-NEG-03: Key-to-inner mismatch (valid FIGS_4_TO_8 stored under FIG_21 key)
    b = copy.deepcopy(bundle_base)
    b["assets_by_embodiment"][v3v.EMBODIMENT_FIG21] = copy.deepcopy(
        bundle_base["assets_by_embodiment"][v3v.EMBODIMENT_FIGS48]
    )
    cases.append(("B-NEG-03", dump(b), False, "BUNDLE_EMBODIMENT_KEY_MISMATCH", ["BUNDLE_EMBODIMENT_KEY_MISMATCH"]))

    # B-NEG-04: Wrong bundle_kind
    b = copy.deepcopy(bundle_base)
    b["bundle_kind"] = "WRONG_KIND"
    cases.append(("B-NEG-04", dump(b), False, "BUNDLE_STRUCTURAL_SHAPE_INVALID", ["BUNDLE_STRUCTURAL_SHAPE_INVALID"]))

    # B-NEG-05: Missing / null / empty bundle text
    cases.append(("B-NEG-05", "", False, "BUNDLE_UNAVAILABLE", ["BUNDLE_UNAVAILABLE"]))

    # B-NEG-06: Compound partial-bundle failure (valid FIGS_4_TO_8 + malformed FIG_21)
    b = copy.deepcopy(bundle_base)
    _find_nc(b["assets_by_embodiment"][v3v.EMBODIMENT_FIG21], "NC-VAC")["primary_confounders"] = None
    cases.append(("B-NEG-06", dump(b), False, "ASSET_STRUCTURAL_SHAPE_INVALID", ["ASSET_STRUCTURAL_SHAPE_INVALID"]))

    # B-NEG-07A/B/C: Malformed/missing/numeric bundle_kind
    b = copy.deepcopy(bundle_base); b["bundle_kind"] = None
    cases.append(("B-NEG-07A", dump(b), False, "BUNDLE_STRUCTURAL_SHAPE_INVALID", ["BUNDLE_STRUCTURAL_SHAPE_INVALID"]))
    b = copy.deepcopy(bundle_base); del b["bundle_kind"]
    cases.append(("B-NEG-07B", dump(b), False, "BUNDLE_STRUCTURAL_SHAPE_INVALID", ["BUNDLE_STRUCTURAL_SHAPE_INVALID"]))
    b = copy.deepcopy(bundle_base); b["bundle_kind"] = 123
    cases.append(("B-NEG-07C", dump(b), False, "BUNDLE_STRUCTURAL_SHAPE_INVALID", ["BUNDLE_STRUCTURAL_SHAPE_INVALID"]))

    # B-NEG-08A/B/C: Malformed/missing/numeric default_embodiment_id
    b = copy.deepcopy(bundle_base); b["default_embodiment_id"] = None
    cases.append(("B-NEG-08A", dump(b), False, "BUNDLE_STRUCTURAL_SHAPE_INVALID", ["BUNDLE_STRUCTURAL_SHAPE_INVALID"]))
    b = copy.deepcopy(bundle_base); del b["default_embodiment_id"]
    cases.append(("B-NEG-08B", dump(b), False, "BUNDLE_STRUCTURAL_SHAPE_INVALID", ["BUNDLE_STRUCTURAL_SHAPE_INVALID"]))
    b = copy.deepcopy(bundle_base); b["default_embodiment_id"] = 21
    cases.append(("B-NEG-08C", dump(b), False, "BUNDLE_STRUCTURAL_SHAPE_INVALID", ["BUNDLE_STRUCTURAL_SHAPE_INVALID"]))

    # B-NEG-09: Non-object assets_by_embodiment: null
    b = copy.deepcopy(bundle_base); b["assets_by_embodiment"] = None
    cases.append(("B-NEG-09", dump(b), False, "BUNDLE_STRUCTURAL_SHAPE_INVALID", ["BUNDLE_STRUCTURAL_SHAPE_INVALID"]))

    # B-NEG-10: Compound malformed envelope + mixed child assets
    b = copy.deepcopy(bundle_base)
    b["default_embodiment_id"] = None
    _find_nc(b["assets_by_embodiment"][v3v.EMBODIMENT_FIG21], "NC-VAC")["primary_confounders"] = None
    cases.append(("B-NEG-10", dump(b), False, "BUNDLE_STRUCTURAL_SHAPE_INVALID", ["BUNDLE_STRUCTURAL_SHAPE_INVALID"]))

    # B-NEG-11: Compound U+0897 collision inside FIG_21 + malformed envelope default_embodiment_id: null
    b = copy.deepcopy(bundle_base)
    b["default_embodiment_id"] = None
    raw_b11 = dump(b).replace(
        '"combined_uncertainty_rss_n": null',
        '"a\\u0345\\u0897": 1, "a\\u0897\\u0345": 2, "combined_uncertainty_rss_n": null',
        1,
    )
    cases.append(("B-NEG-11", raw_b11, False, "NORMALIZED_KEY_COLLISION", ["NORMALIZED_KEY_COLLISION"]))

    # B-NEG-12: Compound U+1E6E3 non-colliding extra keys inside FIG_21 + valid FIGS_4_TO_8
    raw_b12 = dump(bundle_base).replace(
        '"combined_uncertainty_rss_n": null',
        '"a\\u0345\\uD839\\uDEE3": 1, "a\\uD839\\uDEE3\\u0345": 2, "combined_uncertainty_rss_n": null',
        1,
    )
    cases.append(("B-NEG-12", raw_b12, False, "UNEXPECTED_EXTRA_KEY", ["PROJECTION_DIGEST_MISMATCH", "UNEXPECTED_EXTRA_KEY"]))

    # B-NEG-13: Compound invalid raw JSON braced escape \u{1E6E3} + default_embodiment_id: null
    b = copy.deepcopy(bundle_base)
    b["default_embodiment_id"] = None
    raw_b13 = dump(b).replace(
        '"combined_uncertainty_rss_n": null',
        '"a\\u0345\\u{1E6E3}": 1, "a\\u{1E6E3}\\u0345": 2, "combined_uncertainty_rss_n": null',
        1,
    )
    cases.append(("B-NEG-13", raw_b13, False, "INVALID_NON_FINITE_OR_TYPE", ["INVALID_NON_FINITE_OR_TYPE"]))

    assert len(cases) == 18, f"Expected 18 bundle fixtures, got {len(cases)}"
    return cases


def _generate_binary64_corpus() -> list[float]:
    """Generate >= 2,500 deterministic finite binary64 samples spanning ALL 2,047 biased exponents."""
    samples: list[float] = []
    # 1. Cover every single biased exponent 0..2046 (subnormal + normal, pos + neg)
    for biased_exp in range(0, 2047):
        mant = 1 if biased_exp == 0 else ((biased_exp * 2654435761) & ((1 << 52) - 1))
        bits_pos = (biased_exp << 52) | mant
        val = struct.unpack(">d", struct.pack(">Q", bits_pos))[0]
        if math.isfinite(val):
            samples.append(val)
            if biased_exp % 3 == 0:
                samples.append(-val)

    # 2. Dense boundary & exact-integer values across 2^53 < |x| < 10^21 + powers of 2 and 10
    specials: list[float] = [
        0.0, -0.0, 5e-324, -5e-324,
        2.225073858507201e-308, 2.2250738585072014e-308,
        1e-7, -1e-7, 1e-6, -1e-6, 1e-5, 0.1, 0.2, 0.3, 0.00635, 3.8, 12.5,
        1.0, -1.0, 25000.0,
        float(2**52), float(2**53 - 1), -float(2**53 - 1), float(2**53),
        float(2**53 + 2), float(2**54), float(2**60), float(2**69),
        1000000000000000000.0, -1000000000000000000.0,
        1000000000000000128.0, -1000000000000000128.0,
        1000000000000000256.0, -1000000000000000256.0,
        1e20, -1e20,
        math.nextafter(1e21, 0.0), -math.nextafter(1e21, 0.0),
        1e21, -1e21,
        math.nextafter(1e21, math.inf), -math.nextafter(1e21, math.inf),
        1e22, 1e23, 1.7976931348623157e308, -1.7976931348623157e308,
    ]
    for p in range(-25, 25):
        base = float(f"1e{p}")
        specials.extend([
            base,
            math.nextafter(base, 0.0),
            math.nextafter(base, math.inf),
            -base,
        ])
    # Dense exact integers in 2^53 < x < 1e21
    for exp_b in range(53, 70):
        base_f = float(1 << exp_b)
        for step in range(5):
            v = base_f
            for _ in range(step):
                v = math.nextafter(v, math.inf)
            if v < 1e21:
                specials.extend([v, -v])

    samples.extend(specials)
    # Deduplicate by IEEE-754 bit pattern while preserving deterministic order
    seen_bits: set[int] = set()
    unique: list[float] = []
    for x in samples:
        b = struct.unpack(">Q", struct.pack(">d", x))[0]
        if b not in seen_bits:
            seen_bits.add(b)
            unique.append(x)
    return unique


class TestV3PlannerContracts(unittest.TestCase):
    """Complete Slice V3-A contract, Unicode 16.0.0 NFC, binary64, and cross-runtime parity tests."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.engine = v3v.get_default_nfc_engine()
        cls.doc_root = v3v.get_doc_fixture_trust_root()
        cls.prod_root = v3v.get_production_trust_root()
        cls.spec_text = SPEC_PATH.read_text(encoding="utf-8")
        cls.doc_bundle = _make_doc_bundle_dict()
        cls.doc_fig21 = cls.doc_bundle["assets_by_embodiment"][v3v.EMBODIMENT_FIG21]
        cls.doc_figs48 = cls.doc_bundle["assets_by_embodiment"][v3v.EMBODIMENT_FIGS48]

    # ------------------------------------------------------------------
    # 1. Dual-embodiment positive controls & total bundle validation (Table 2.7A pos + Table 2.7B)
    # ------------------------------------------------------------------
    def test_v3a_dual_embodiment_separately_allocated_and_total_bundle_controls(self) -> None:
        # 5 positive single-asset controls (Table 2.7A) under Production Trust Root
        prod_bundle_raw = PLANNER_DATA_JSON_PATH.read_text(encoding="utf-8")
        prod_bundle_obj = json.loads(prod_bundle_raw)
        prod_fig21 = prod_bundle_obj["assets_by_embodiment"][v3v.EMBODIMENT_FIG21]
        prod_figs48 = prod_bundle_obj["assets_by_embodiment"][v3v.EMBODIMENT_FIGS48]

        # F1-POS-FIG21 & F1-POS-FIGS48
        for label, asset_obj in (("F1-POS-FIG21", prod_fig21), ("F1-POS-FIGS48", prod_figs48)):
            res = v3v.validate_v3_planner_asset_object(asset_obj, trust_root=self.prod_root)
            self.assertEqual(
                res,
                {"ok": True, "digest_computable": True, "primary_error_code": None, "errors": []},
                label,
            )

        # F1-POS-FIG21-PARSED & F1-POS-FIGS48-PARSED (distinct references + reordered key insertion order)
        fig21_parsed = json.loads(json.dumps(prod_fig21, ensure_ascii=False))
        figs48_reversed_keys = {k: prod_figs48[k] for k in reversed(list(prod_figs48.keys()))}
        for label, asset_obj in (
            ("F1-POS-FIG21-PARSED", fig21_parsed),
            ("F1-POS-FIGS48-PARSED", figs48_reversed_keys),
        ):
            res = v3v.validate_v3_planner_asset_object(asset_obj, trust_root=self.prod_root)
            self.assertTrue(res["ok"], label)
            self.assertEqual(res["errors"], [], label)

        # F1-POS-FIG21-SEP-COLL (freshly allocated nested lists/dicts for every collection)
        sep_coll = copy.deepcopy(prod_fig21)
        sep_coll["parameters"] = [dict(p) for p in sep_coll["parameters"]]
        sep_coll["planner_categories"] = [dict(c) for c in sep_coll["planner_categories"]]
        sep_coll["null_control_requirements"] = [dict(nc) for nc in sep_coll["null_control_requirements"]]
        sep_coll["research_readiness_checklist"] = [dict(rr) for rr in sep_coll["research_readiness_checklist"]]
        res_sep = v3v.validate_v3_planner_asset_object(sep_coll, trust_root=self.prod_root)
        self.assertTrue(res_sep["ok"], f"F1-POS-FIG21-SEP-COLL failed: {res_sep}")

        # Production bundle passes under Production Trust Root (Python & Node)
        prod_res = v3v.validate_v3_planner_bundle_json_text(prod_bundle_raw, trust_root=self.prod_root)
        self.assertTrue(prod_res["ok"], f"Production bundle failed: {prod_res}")
        self.assertEqual(prod_res["errors"], [])
        self.assertEqual(
            sorted(prod_res["assets"].keys()),
            sorted(v3v.CANONICAL_EMBODIMENTS),
        )

        # All 18 Table 2.7B bundle fixtures (B-POS-01, B-NEG-01..13) verified in Python AND Node.js
        bundle_cases = _build_18_bundle_fixtures(self.doc_bundle)
        node_cases_in = []
        for fid, raw_text, exp_ok, exp_primary, exp_errors in bundle_cases:
            py_res = v3v.validate_v3_planner_bundle_json_text(raw_text, trust_root=self.doc_root)
            self.assertEqual(py_res["ok"], exp_ok, f"{fid} Python ok mismatch: {py_res}")
            self.assertEqual(py_res["primary_error_code"], exp_primary, f"{fid} Python primary mismatch: {py_res}")
            self.assertEqual(py_res["errors"], exp_errors, f"{fid} Python errors mismatch: {py_res}")
            if not exp_ok:
                self.assertEqual(py_res["assets"], {}, f"{fid} must enforce zero partial acceptance")
            node_cases_in.append({"id": fid, "raw": raw_text})

        # Also test B-NEG-05 with explicit None / whitespace-only & B-NEG-12 literal UTF-8 wire form
        for empty_in in (None, "   \n\t "):
            res_empty = v3v.validate_v3_planner_bundle_json_text(empty_in, trust_root=self.doc_root)
            self.assertEqual(res_empty["primary_error_code"], "BUNDLE_UNAVAILABLE")
            self.assertEqual(res_empty["assets"], {})

        b12_literal = json.dumps(self.doc_bundle, ensure_ascii=False).replace(
            '"combined_uncertainty_rss_n": null',
            '"a\u0345\U0001e6e3": 1, "a\U0001e6e3\u0345": 2, "combined_uncertainty_rss_n": null',
            1,
        )
        res_b12_lit = v3v.validate_v3_planner_bundle_json_text(b12_literal, trust_root=self.doc_root)
        self.assertEqual(res_b12_lit["primary_error_code"], "UNEXPECTED_EXTRA_KEY")
        self.assertEqual(res_b12_lit["errors"], ["PROJECTION_DIGEST_MISMATCH", "UNEXPECTED_EXTRA_KEY"])
        self.assertEqual(res_b12_lit["assets"], {})
        node_cases_in.append({"id": "B-NEG-12-LITERAL-UTF8", "raw": b12_literal})

        node_bundle_res = _run_node_json(
            """
            const fs = require("fs");
            const v = require("./explorer/v3_planner_validator.js");
            const input = JSON.parse(fs.readFileSync(0, "utf8"));
            const out = {};
            for (const c of input.cases) {
              out[c.id] = v.validateV3PlannerBundleJsonText(c.raw, { trustRoot: v.DOC_FIXTURE_TRUST_ROOT });
            }
            out.__prod__ = v.validateV3PlannerBundleJsonText(input.prodRaw);
            out.__b_neg_05_null__ = v.validateV3PlannerBundleJsonText(null);
            out.__b_neg_05_undef__ = v.validateV3PlannerBundleJsonText(undefined);
            // F1-POS-FIG21-SEP-COLL in JS with freshly allocated collections
            const prodObj = JSON.parse(input.prodRaw).assets_by_embodiment.FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE;
            const sepObj = JSON.parse(JSON.stringify(prodObj));
            sepObj.parameters = sepObj.parameters.map(p => Object.assign({}, p, {
              charter_categories: [...p.charter_categories],
              planner_categories: [...p.planner_categories],
            }));
            out.__sep_coll__ = v.validateV3PlannerAssetObject(sepObj);
            process.stdout.write(JSON.stringify(out));
            """,
            {"cases": node_cases_in, "prodRaw": prod_bundle_raw},
        )
        for fid, _, exp_ok, exp_primary, exp_errors in bundle_cases:
            nr = node_bundle_res[fid]
            self.assertEqual(nr["ok"], exp_ok, f"{fid} Node ok mismatch: {nr}")
            self.assertEqual(nr["primary_error_code"], exp_primary, f"{fid} Node primary mismatch: {nr}")
            self.assertEqual(nr["errors"], exp_errors, f"{fid} Node errors mismatch: {nr}")
            if not exp_ok:
                self.assertEqual(nr["assets"], {}, f"{fid} Node zero partial acceptance")
        self.assertEqual(
            node_bundle_res["B-NEG-12-LITERAL-UTF8"]["errors"],
            ["PROJECTION_DIGEST_MISMATCH", "UNEXPECTED_EXTRA_KEY"],
        )
        self.assertTrue(node_bundle_res["__prod__"]["ok"])
        self.assertEqual(node_bundle_res["__b_neg_05_null__"]["primary_error_code"], "BUNDLE_UNAVAILABLE")
        self.assertEqual(node_bundle_res["__b_neg_05_undef__"]["primary_error_code"], "BUNDLE_UNAVAILABLE")
        self.assertTrue(node_bundle_res["__sep_coll__"]["ok"])

    # ------------------------------------------------------------------
    # 2. All 43 negative single-asset fixtures (Table 2.7A) + G-NEG-ORDER-* in Python & Node
    # ------------------------------------------------------------------
    def test_v3a_pinned_nfc16_recursive_structural_equality_nested_malformed_and_compound_fatal_fixtures(
        self,
    ) -> None:
        neg_cases = _build_43_negative_single_asset_fixtures(self.doc_fig21, self.doc_figs48)

        # Also add F1-NEG-22C literal UTF-8 wire variant and the 3 §6.6 G-NEG-ORDER-* fixtures
        raw_22c_literal = json.dumps(self.doc_fig21, ensure_ascii=False).replace(
            '"combined_uncertainty_rss_n": null',
            '"a\u0345\U0001e6e3": 1, "a\U0001e6e3\u0345": 2, "combined_uncertainty_rss_n": null',
            1,
        )
        extra_cases: list[tuple[str, str, bool, str, list[str]]] = [
            (
                "F1-NEG-22C-LITERAL-UTF8",
                raw_22c_literal,
                True,
                "UNEXPECTED_EXTRA_KEY",
                ["PROJECTION_DIGEST_MISMATCH", "UNEXPECTED_EXTRA_KEY"],
            )
        ]

        # G-NEG-ORDER-PARAMS: swap V and P
        a_ord_p = copy.deepcopy(self.doc_fig21)
        a_ord_p["parameters"][0], a_ord_p["parameters"][1] = (
            a_ord_p["parameters"][1],
            a_ord_p["parameters"][0],
        )
        extra_cases.append((
            "G-NEG-ORDER-PARAMS",
            json.dumps(a_ord_p, ensure_ascii=False),
            True,
            "ARRAY_ORDER_OR_SET_INVALID",
            ["ARRAY_ORDER_OR_SET_INVALID", "PROJECTION_DIGEST_MISMATCH"],
        ))

        # G-NEG-ORDER-CONTROLS: swap NC-VAC and NC-POL
        a_ord_c = copy.deepcopy(self.doc_fig21)
        a_ord_c["null_control_requirements"][0], a_ord_c["null_control_requirements"][1] = (
            a_ord_c["null_control_requirements"][1],
            a_ord_c["null_control_requirements"][0],
        )
        extra_cases.append((
            "G-NEG-ORDER-CONTROLS",
            json.dumps(a_ord_c, ensure_ascii=False),
            True,
            "ARRAY_ORDER_OR_SET_INVALID",
            ["ARRAY_ORDER_OR_SET_INVALID", "NULL_CONTROL_LINKAGE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"],
        ))

        # G-NEG-ORDER-SET: unsorted r_tip.charter_categories
        a_ord_s = copy.deepcopy(self.doc_fig21)
        _find_param(a_ord_s, "r_tip")["charter_categories"] = [
            "WHAT-IF PARAMETER",
            "UNVERIFIED NUMERICAL OUTPUT",
        ]
        extra_cases.append((
            "G-NEG-ORDER-SET",
            json.dumps(a_ord_s, ensure_ascii=False),
            True,
            "ARRAY_ORDER_OR_SET_INVALID",
            ["ARRAY_ORDER_OR_SET_INVALID", "PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"],
        ))

        all_cases = neg_cases + extra_cases
        node_in = []
        for fid, raw_text, exp_dig, exp_primary, exp_errors in all_cases:
            py_res = v3v.validate_v3_planner_asset_json_text(raw_text, trust_root=self.doc_root)
            self.assertFalse(py_res["ok"], f"{fid} Python unexpectedly passed")
            self.assertEqual(py_res["digest_computable"], exp_dig, f"{fid} Python digest_computable mismatch: {py_res}")
            self.assertEqual(py_res["primary_error_code"], exp_primary, f"{fid} Python primary mismatch: {py_res}")
            self.assertEqual(py_res["errors"], exp_errors, f"{fid} Python errors mismatch: {py_res}")
            node_in.append({"id": fid, "raw": raw_text})

        # Verify P8 array-order & duplicate preservation verbatim on F1-NEG-21A, F1-NEG-21B, G-NEG-ORDER-PARAMS
        # AND identical preimage SHA-256 on F1-NEG-22B and F1-NEG-22C (escaped vs literal UTF-8)
        f22c_escaped_raw = dict((c[0], c[1]) for c in all_cases)["F1-NEG-22C"]
        f22c_esc_parsed, e1 = v3v.parse_strict_v3_json_text(f22c_escaped_raw, require_object_root=True)
        f22c_lit_parsed, e2 = v3v.parse_strict_v3_json_text(raw_22c_literal, require_object_root=True)
        self.assertIsNone(e1)
        self.assertIsNone(e2)
        sha_22c_esc_py = v3v.compute_v3_asset_preimage_sha256(f22c_esc_parsed)
        sha_22c_lit_py = v3v.compute_v3_asset_preimage_sha256(f22c_lit_parsed)
        self.assertEqual(sha_22c_esc_py, sha_22c_lit_py)

        # Verify F1-NEG-21A/21B P8 preserves duplicates in serialized canonical JSON (never silently deduplicates)
        f21b_raw = dict((c[0], c[1]) for c in all_cases)["F1-NEG-21B"]
        f21b_parsed, _ = v3v.parse_strict_v3_json_text(f21b_raw, require_object_root=True)
        f21b_canon = v3v.serialize_v3_canon_json(f21b_parsed)
        self.assertEqual(f21b_canon.count('"a\u0897\u0345"'), 2)

        node_out = _run_node_json(
            """
            const fs = require("fs");
            const v = require("./explorer/v3_planner_validator.js");
            const input = JSON.parse(fs.readFileSync(0, "utf8"));
            const results = {};
            for (const c of input.cases) {
              results[c.id] = v.validateV3PlannerAssetJsonText(c.raw, { trustRoot: v.DOC_FIXTURE_TRUST_ROOT });
            }
            const pEsc = v.parseStrictV3JsonText(input.f22cEsc, { requireObjectRoot: true }).value;
            const pLit = v.parseStrictV3JsonText(input.f22cLit, { requireObjectRoot: true }).value;
            const p22b = v.parseStrictV3JsonText(input.f22b, { requireObjectRoot: true }).value;
            const p21b = v.parseStrictV3JsonText(input.f21b, { requireObjectRoot: true }).value;
            process.stdout.write(JSON.stringify({
              results,
              sha22cEsc: v.computeV3AssetPreimageSha256(pEsc),
              sha22cLit: v.computeV3AssetPreimageSha256(pLit),
              sha22b: v.computeV3AssetPreimageSha256(p22b),
              sha21b: v.computeV3AssetPreimageSha256(p21b),
            }));
            """,
            {
                "cases": node_in,
                "f22cEsc": f22c_escaped_raw,
                "f22cLit": raw_22c_literal,
                "f22b": dict((c[0], c[1]) for c in all_cases)["F1-NEG-22B"],
                "f21b": f21b_raw,
            },
        )
        for fid, _, exp_dig, exp_primary, exp_errors in all_cases:
            nr = node_out["results"][fid]
            self.assertFalse(nr["ok"], f"{fid} Node unexpectedly passed")
            self.assertEqual(nr["digest_computable"], exp_dig, f"{fid} Node digest_computable mismatch: {nr}")
            self.assertEqual(nr["primary_error_code"], exp_primary, f"{fid} Node primary mismatch: {nr}")
            self.assertEqual(nr["errors"], exp_errors, f"{fid} Node errors mismatch: {nr}")

        f22b_parsed, _ = v3v.parse_strict_v3_json_text(
            dict((c[0], c[1]) for c in all_cases)["F1-NEG-22B"], require_object_root=True
        )
        self.assertEqual(node_out["sha22cEsc"], sha_22c_esc_py)
        self.assertEqual(node_out["sha22cLit"], sha_22c_lit_py)
        self.assertEqual(node_out["sha22b"], v3v.compute_v3_asset_preimage_sha256(f22b_parsed))
        self.assertEqual(node_out["sha21b"], v3v.compute_v3_asset_preimage_sha256(f21b_parsed))

    # ------------------------------------------------------------------
    # 3. Four omitted parameters strictly null + isolated D_enclosure surrogate
    # ------------------------------------------------------------------
    def test_v3a_enforces_null_for_all_four_omitted_parameters_and_isolated_surrogate(self) -> None:
        prod_bundle = json.loads(PLANNER_DATA_JSON_PATH.read_text(encoding="utf-8"))
        for emb_id in v3v.CANONICAL_EMBODIMENTS:
            asset = prod_bundle["assets_by_embodiment"][emb_id]
            omitted_seen = set()
            for p in asset["parameters"]:
                sym = p["symbol"]
                if sym in v3v.OMITTED_SYMBOLS:
                    omitted_seen.add(sym)
                    self.assertEqual(p["provenance_category"], "PATENT_OMITTED_UNKNOWN")
                    self.assertIsNone(p["planner_value_si"])
                    self.assertIsNone(p["source_reference_nominal_si"])
                    self.assertIsNone(p["patent_nominal_si"])
                    self.assertIsNone(p["model_consumed_si"])
                    self.assertEqual(p["display_value"], "UNKNOWN / OMITTED IN PATENT")
                    self.assertEqual(p["missing_info_status"], "OMITTED_IN_PATENT_UNKNOWN")
                    self.assertTrue(p["blocks_physical_specification"])
                    self.assertEqual(
                        p["charter_categories"],
                        ["UNVERIFIED NUMERICAL OUTPUT", "WHAT-IF PARAMETER"],
                    )
                    if sym == "D_enclosure":
                        sd = p["modeling_surrogate_disclosure"]
                        self.assertIsNotNone(sd)
                        self.assertEqual(sd["surrogate_value_si"], 0.025)
                        self.assertEqual(sd["units"], "m")
                        self.assertEqual(
                            sd["surrogate_scope"],
                            "NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC",
                        )
                    else:
                        self.assertIsNone(p["modeling_surrogate_disclosure"])
                else:
                    self.assertIsNone(p["modeling_surrogate_disclosure"])
                    self.assertFalse(p["blocks_physical_specification"])
            self.assertEqual(omitted_seen, set(v3v.OMITTED_SYMBOLS))

            # Coercing any of the 4 omitted parameters to numeric fails with UNKNOWN_PARAMETER_COERCED
            for sym in sorted(v3v.OMITTED_SYMBOLS):
                mut = copy.deepcopy(asset)
                _find_param(mut, sym)["planner_value_si"] = 0.025 if sym == "D_enclosure" else 0.0
                res = v3v.validate_v3_planner_asset_object(mut, trust_root=self.prod_root)
                self.assertFalse(res["ok"])
                self.assertEqual(res["primary_error_code"], "UNKNOWN_PARAMETER_COERCED")
                self.assertEqual(res["errors"], ["PROJECTION_DIGEST_MISMATCH", "UNKNOWN_PARAMETER_COERCED"])

    # ------------------------------------------------------------------
    # 4. Source-ref nominal vs patent nominal vs consumed overrides & epistemic non-inheritance
    # ------------------------------------------------------------------
    def test_v3a_distinguishes_source_ref_patent_nominal_and_override_non_inheritance(self) -> None:
        prod_bundle = json.loads(PLANNER_DATA_JSON_PATH.read_text(encoding="utf-8"))
        fig21 = prod_bundle["assets_by_embodiment"][v3v.EMBODIMENT_FIG21]
        figs48 = prod_bundle["assets_by_embodiment"][v3v.EMBODIMENT_FIGS48]

        for asset in (fig21, figs48):
            counts: dict[str, int] = {}
            for p in asset["parameters"]:
                cat = p["provenance_category"]
                counts[cat] = counts.get(cat, 0) + 1
                if cat in ("PATENT_EXPLICIT_VALUE", "DERIVED_FROM_PATENT"):
                    self.assertIsNotNone(p["patent_nominal_si"])
                    self.assertEqual(p["patent_nominal_si"], p["source_reference_nominal_si"])
                else:
                    self.assertIsNone(p["patent_nominal_si"])
            self.assertEqual(counts, v3v.EXPECTED_PROVENANCE_CATEGORY_COUNTS)

        # FIG. 21: W_base overridden, epsilon_r not overridden
        f21_wb = _find_param(fig21, "W_base")
        f21_er = _find_param(fig21, "epsilon_r")
        self.assertTrue(f21_wb["is_override_from_source_reference_nominal"])
        self.assertEqual(f21_wb["source_reference_nominal_si"], 0.03)
        self.assertEqual(f21_wb["model_consumed_si"], 0.05715)
        self.assertEqual(f21_wb["override_context"]["embodiment_id"], v3v.EMBODIMENT_FIG21)
        self.assertIn("WHAT-IF PARAMETER", f21_wb["charter_categories"])
        self.assertFalse(f21_er["is_override_from_source_reference_nominal"])
        self.assertIsNone(f21_er["override_context"])

        # FIGS. 4-8: epsilon_r overridden, W_base not overridden
        f48_wb = _find_param(figs48, "W_base")
        f48_er = _find_param(figs48, "epsilon_r")
        self.assertFalse(f48_wb["is_override_from_source_reference_nominal"])
        self.assertIsNone(f48_wb["override_context"])
        self.assertTrue(f48_er["is_override_from_source_reference_nominal"])
        self.assertEqual(f48_er["source_reference_nominal_si"], 3.8)
        self.assertEqual(f48_er["model_consumed_si"], 1)
        self.assertEqual(f48_er["override_context"]["embodiment_id"], v3v.EMBODIMENT_FIGS48)
        self.assertIn("WHAT-IF PARAMETER", f48_er["charter_categories"])

        # Silent unflagged divergence (model_consumed_si != source_reference_nominal_si with is_override=False)
        mut = copy.deepcopy(fig21)
        _find_param(mut, "W_base")["is_override_from_source_reference_nominal"] = False
        _find_param(mut, "W_base")["override_context"] = None
        res = v3v.validate_v3_planner_asset_object(mut, trust_root=self.prod_root)
        self.assertIn("OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION", res["errors"])

    # ------------------------------------------------------------------
    # 5. Unauthorized P2 computational fields strictly rejected (all 21 keys + Rule S1)
    # ------------------------------------------------------------------
    def test_v3a_rejects_unauthorized_p2_computational_fields(self) -> None:
        self.assertEqual(len(v3v.FORBIDDEN_P2_COMPUTATIONAL_KEYS), 21)
        prod_raw = PLANNER_DATA_JSON_PATH.read_text(encoding="utf-8")
        for forbidden_k in sorted(v3v.FORBIDDEN_P2_COMPUTATIONAL_KEYS):
            self.assertNotIn(f'"{forbidden_k}"', prod_raw)

        prod_bundle = json.loads(prod_raw)
        fig21 = prod_bundle["assets_by_embodiment"][v3v.EMBODIMENT_FIG21]
        gov = fig21["governance_and_scientific_disclosures"]
        self.assertIsNone(gov["combined_uncertainty_rss_n"])
        self.assertIsNone(gov["conservative_uncertainty_linear_n"])
        self.assertEqual(gov["p2_computational_resolution_code"], "NOT_RESOLVED")
        self.assertEqual(gov["whole_body_thrust_code"], "NOT_MEASURED_NOT_ESTABLISHED")
        self.assertEqual(gov["v2_ui_3d_exodus_literal_preserved"], "PENDING_SCIENTIFIC_ACCEPTANCE")
        self.assertEqual(gov["explorer_p2_computational_integration_status"], "NOT_AUTHORIZED")
        self.assertFalse(fig21["source_provenance"]["computational_outputs_ingested"])

        # Inject EVERY ONE of the 21 forbidden keys at top level & nested governance -> Rule S1 (no UNEXPECTED_EXTRA_KEY)
        node_cases = []
        for idx, k in enumerate(sorted(v3v.FORBIDDEN_P2_COMPUTATIONAL_KEYS)):
            mut = copy.deepcopy(fig21)
            if idx % 2 == 0:
                mut[k] = 0.001
            else:
                mut["governance_and_scientific_disclosures"][k] = 0.001
            res = v3v.validate_v3_planner_asset_object(mut, trust_root=self.prod_root)
            self.assertFalse(res["ok"])
            self.assertEqual(res["primary_error_code"], "UNAUTHORIZED_P2_COMPUTATIONAL_FIELD")
            self.assertEqual(
                res["errors"],
                ["PROJECTION_DIGEST_MISMATCH", "UNAUTHORIZED_P2_COMPUTATIONAL_FIELD"],
            )
            node_cases.append({"key": k, "raw": json.dumps(mut, ensure_ascii=False)})

        node_res = _run_node_json(
            """
            const fs = require("fs");
            const v = require("./explorer/v3_planner_validator.js");
            const cases = JSON.parse(fs.readFileSync(0, "utf8"));
            const out = {};
            for (const c of cases) {
              out[c.key] = v.validateV3PlannerAssetJsonText(c.raw);
            }
            process.stdout.write(JSON.stringify(out));
            """,
            node_cases,
        )
        for k in sorted(v3v.FORBIDDEN_P2_COMPUTATIONAL_KEYS):
            self.assertEqual(
                node_res[k]["errors"],
                ["PROJECTION_DIGEST_MISMATCH", "UNAUTHORIZED_P2_COMPUTATIONAL_FIELD"],
            )

    # ------------------------------------------------------------------
    # 6. Pinned V3-NFC-16.0.0 table pin, corruption/global-mutation rejection, UAX #15,
    #    U+0897 / U+1E6E3 / \u{1E6E3}, Table 6.1A (B64-01..20), G-ROUNDTRIP-B64, G-EDGE-01..04
    # ------------------------------------------------------------------
    def test_v3a_pinned_nfc16_binary64_exact_integer_roundtrip_edge_vectors_and_duplicate_surrogate_rejection(
        self,
    ) -> None:
        # 6A. Table byte length, SHA-256 pin, and fail-closed corruption rejection (Python)
        raw_table_bytes = NFC_TABLES_JSON_PATH.read_bytes()
        self.assertEqual(len(raw_table_bytes), 58493)
        self.assertEqual(
            hashlib.sha256(raw_table_bytes).hexdigest(),
            v3v.PINNED_V3_NFC_TABLE_SHA256,
        )
        raw_table_text = raw_table_bytes.decode("utf-8")
        parsed_table = json.loads(raw_table_text)

        # Valid parsed-only path & valid dual-input path
        eng_parsed = v3v.V3Nfc16Engine(parsed_obj=parsed_table)
        self.assertEqual(eng_parsed.normalize("a\u0345\u0897"), "a\u0897\u0345")
        eng_dual = v3v.V3Nfc16Engine(raw_text=raw_table_text, parsed_obj=parsed_table)
        self.assertEqual(eng_dual.normalize("e\u0301"), "\u00e9")

        # Raw-byte corruption fails closed
        with self.assertRaises(v3v.V3NfcTableIntegrityError):
            v3v.V3Nfc16Engine(raw_bytes=raw_table_bytes[:-1] + b" ")
        with self.assertRaises(v3v.V3NfcTableIntegrityError):
            v3v.V3Nfc16Engine(raw_bytes=raw_table_bytes[:-2])
        # Present-but-mismatched parsed_obj vs raw_text fails closed (V3S-R8-L3)
        tampered_parsed = copy.deepcopy(parsed_table)
        tampered_parsed["ccc"]["897"] = 231
        with self.assertRaises(v3v.V3NfcTableIntegrityError):
            v3v.V3Nfc16Engine(raw_text=raw_table_text, parsed_obj=tampered_parsed)
        with self.assertRaises(v3v.V3NfcTableIntegrityError):
            v3v.V3Nfc16Engine(parsed_obj=tampered_parsed)

        # Post-init mutation of caller dict cannot affect materialized private runtime maps
        mutable_table = copy.deepcopy(parsed_table)
        eng_isolated = v3v.V3Nfc16Engine(parsed_obj=mutable_table)
        mutable_table["ccc"]["897"] = 1
        mutable_table["decomp"].clear()
        mutable_table["comp"].clear()
        self.assertEqual(eng_isolated.normalize("a\u0345\u0897"), "a\u0897\u0345")
        self.assertEqual(eng_isolated.normalize("e\u0301"), "\u00e9")

        # 6B. G-NFC-16-U0897, G-NFC-16-U1E6E3 (surrogate pair + literal UTF-8), G-NEG-JSON-BRACED-ESCAPE
        _, err_u0897 = v3v.parse_strict_v3_json_text('{"a\\u0345\\u0897": 1, "a\\u0897\\u0345": 2}')
        self.assertEqual(err_u0897, "NORMALIZED_KEY_COLLISION")
        u0897_a = v3v.serialize_v3_canon_json({"s": "a\u0345\u0897"}).encode("utf-8")
        u0897_b = v3v.serialize_v3_canon_json({"s": "a\u0897\u0345"}).encode("utf-8")
        self.assertEqual(u0897_a, u0897_b)
        self.assertEqual(len(u0897_a), 20)
        self.assertEqual(
            hashlib.sha256(u0897_a).hexdigest(),
            "1e50984d73700ced7d656ce4e0f7e7c794f4b1ea1365aa4bb72b520ddd426461",
        )

        p_1e6e3_esc, e_esc = v3v.parse_strict_v3_json_text(
            '{"a\\u0345\\uD839\\uDEE3":1,"a\\uD839\\uDEE3\\u0345":2}'
        )
        p_1e6e3_lit, e_lit = v3v.parse_strict_v3_json_text(
            '{"a\u0345\U0001e6e3":1,"a\U0001e6e3\u0345":2}'
        )
        self.assertIsNone(e_esc)
        self.assertIsNone(e_lit)
        b_1e6e3_esc = v3v.serialize_v3_canon_json(p_1e6e3_esc).encode("utf-8")
        b_1e6e3_lit = v3v.serialize_v3_canon_json(p_1e6e3_lit).encode("utf-8")
        self.assertEqual(b_1e6e3_esc, b_1e6e3_lit)
        self.assertEqual(len(b_1e6e3_esc), 35)
        self.assertEqual(
            hashlib.sha256(b_1e6e3_esc).hexdigest(),
            "5c1c51fcf05ec0aec2dd4779c3b8c18de910b4b6e0a2a2bdffc6a35ddd8c6126",
        )

        _, err_braced = v3v.parse_strict_v3_json_text(
            '{"a\\u0345\\u{1E6E3}":1,"a\\u{1E6E3}\\u0345":2}'
        )
        self.assertEqual(err_braced, "INVALID_NON_FINITE_OR_TYPE")

        # 6C. G-NFC-16-UAX15-SUITE: full 1,112,064-scalar corpus SHA-256 + official 19,965 NormalizationTest.txt
        h_scalar = hashlib.sha256()
        scalar_count = 0
        for cp in range(0x110000):
            if 0xD800 <= cp <= 0xDFFF:
                continue
            scalar_count += 1
            h_scalar.update(self.engine.normalize(chr(cp)).encode("utf-8"))
            h_scalar.update(b"\x00")
        self.assertEqual(scalar_count, 1112064)
        self.assertEqual(h_scalar.hexdigest(), v3v.PINNED_V3_NFC_SCALAR_CORPUS_SHA256)

        # If official Unicode 16.0.0 NormalizationTest.txt is present locally (or via V3_UCD_16_0_0_DIR),
        # run 100% of all 19,965 official NFC rows in Python AND Node.js!
        ucd_dir = Path(os.environ.get("V3_UCD_16_0_0_DIR", "/tmp/v3_ucd_16_0_0"))
        norm_test_path = ucd_dir / "NormalizationTest.txt"
        if norm_test_path.is_file():
            nt_bytes = norm_test_path.read_bytes()
            self.assertEqual(len(nt_bytes), v3v.PINNED_UCD_NORM_TEST_BYTES)
            self.assertEqual(hashlib.sha256(nt_bytes).hexdigest(), v3v.PINNED_UCD_NORM_TEST_SHA256)
            row_count = 0
            for line in nt_bytes.decode("utf-8").splitlines():
                if not line or line.startswith("#") or line.startswith("@"):
                    continue
                cols = line.split(";")
                c1, c2, c3, c4, c5 = [
                    "".join(chr(int(tok, 16)) for tok in col.strip().split())
                    for col in cols[:5]
                ]
                self.assertEqual(self.engine.normalize(c1), c2)
                self.assertEqual(self.engine.normalize(c2), c2)
                self.assertEqual(self.engine.normalize(c3), c2)
                self.assertEqual(self.engine.normalize(c4), c4)
                self.assertEqual(self.engine.normalize(c5), c4)
                row_count += 1
            self.assertEqual(row_count, 19965)

            # Also verify deterministic regeneration from UCD dir reproduces exact 58,493 B / 7ff52849...
            if (ucd_dir / "UnicodeData.txt").is_file() and (ucd_dir / "CompositionExclusions.txt").is_file():
                regen_bytes = v3gen.build_v3_nfc_16_0_0_tables_from_ucd_dir(ucd_dir)
                self.assertEqual(regen_bytes, raw_table_bytes)

        # 6D. G-EDGE-01..04 (§6.4)
        edge_vectors = [
            (
                "G-EDGE-01",
                {
                    "pos_zero": 0.0,
                    "neg_zero": -0.0,
                    "integer_float": 25000.0,
                    "fixed_decimal": 0.00635,
                    "exp_neg_threshold_high": 1e-6,
                    "exp_neg_threshold_low": 1e-7,
                    "exp_pos_threshold_low": 1e20,
                    "exp_pos_threshold_high": 1e21,
                    "small_sci": 5e-10,
                },
                269,
                "b542d8ba3c7d716ce766007328f3f8f06af8b03f26ab3f92e8aa6829bb9accff",
            ),
            (
                "G-EDGE-02",
                {
                    "controls": "\x00\b\t\n\f\r\x1b\x1f",
                    "quotes_and_slash": '"\\',
                    "unicode_nfc": "±3 µN — 180° — A ↔ B — e\u0301",
                },
                136,
                "4d620d46a2b7ef4f291a9d8fbdc97fdbcca6b223b446918876e03b0f8c1c2f39",
            ),
            (
                "G-EDGE-03",
                {
                    "\ue000": "bmp_private_use_U+E000",
                    "\U0001d438": "non_bmp_math_E_U+1D438",
                },
                74,
                "42018feb57c346d64501c0a0884316bb545b0397d1fe8fa184aaa47bd8f64d71",
            ),
            (
                "G-EDGE-04",
                {
                    "max_binary64": 1.7976931348623157e308,
                    "min_normal_binary64": 2.2250738585072014e-308,
                    "min_subnormal_binary64": 5e-324,
                    "max_safe_int": 9007199254740991,
                    "neg_safe_int": -9007199254740991,
                    "neg_exp_single_digit": -1e-9,
                },
                238,
                "fb3cb9342411484969d866b3be642a35ad910c944d0eb99d7eb2fd99eac1a060",
            ),
        ]
        for eid, obj, exp_len, exp_sha in edge_vectors:
            ser = v3v.serialize_v3_canon_json(obj).encode("utf-8")
            self.assertEqual(len(ser), exp_len, eid)
            self.assertEqual(hashlib.sha256(ser).hexdigest(), exp_sha, eid)

        # 6E. G-NEG-DUP-RAW, G-NEG-DUP-NFC, G-NEG-SURROGATE, G-NEG-NONFINITE, G-NEG-OVERFLOW, G-NEG-UNDERFLOW
        self.assertEqual(v3v.parse_strict_v3_json_text('{"a": 1, "a": 2}')[1], "RAW_DUPLICATE_JSON_KEY")
        self.assertEqual(v3v.parse_strict_v3_json_text('{"\\u00e9": 1, "e\\u0301": 2}')[1], "NORMALIZED_KEY_COLLISION")
        for sur_json in ('{"k": "\\ud800"}', '{"k": "\\udfff"}', '{"k": "\\uD839"}', '{"k": "\\uDEE3"}', '{"k": "\\uDEE3\\uD839"}'):
            self.assertEqual(v3v.parse_strict_v3_json_text(sur_json)[1], "INVALID_UNICODE_SURROGATE", sur_json)

        # Table 6.1A (B64-01..B64-19) exact rejections & exact integer Case 2 canonical outputs
        rejected_json_nums = [
            "9007199254740993", "-9007199254740993",
            "1000000000000000100", "-1000000000000000100",
            "100000000000000000001", "999999999999999900000", "-999999999999999900000",
            "100000000000000000000000",
            "1000000000000000064", "1000000000000000192", "9007199254740995",
            "1e400", "1.7976931348623159e+308", "1e-400", "1e-324",
            "NaN", "Infinity", "-Infinity",
        ]
        for tok in rejected_json_nums:
            self.assertEqual(
                v3v.parse_strict_v3_json_text(f'{{"x": {tok}}}')[1],
                "INVALID_NON_FINITE_OR_TYPE",
                f"Expected rejection for {tok}",
            )
        # Programmatic Python int rejections & non-finite floats
        for bad_py in (
            9007199254740993, -9007199254740993,
            1000000000000000100, 10**20 + 1, 999999999999999900000, 10**23, 10**400,
            float("nan"), float("inf"), float("-inf"),
        ):
            self.assertEqual(
                v3v.validate_in_memory_json_value({"x": bad_py}),
                "INVALID_NON_FINITE_OR_TYPE",
                repr(bad_py),
            )

        # Explicit B64-01..19 accepted canonical string checks (incl. R5 counterexample ±1000000000000000128)
        exact_b64_pairs = [
            ("-0.0", "0"),
            ("-0", "0"),
            ("0e0", "0"),
            ("-0.0e+10", "0"),
            ("1e20", "100000000000000000000"),
            ("100000000000000000000", "100000000000000000000"),
            ("1e21", "1e+21"),
            ("-1e21", "-1e+21"),
            ("1e-6", "0.000001"),
            ("1e-7", "1e-7"),
            ("9007199254740991", "9007199254740991"),
            ("-9007199254740991", "-9007199254740991"),
            ("9007199254740992", "9007199254740992"),
            ("1e+23", "1e+23"),
            ("1.7976931348623157e+308", "1.7976931348623157e+308"),
            ("2.2250738585072014e-308", "2.2250738585072014e-308"),
            ("5e-324", "5e-324"),
            ("1000000000000000128", "1000000000000000128"),
            ("-1000000000000000128", "-1000000000000000128"),
            ("1000000000000000100.0", "1000000000000000128"),
            ("1.0000000000000001e18", "1000000000000000128"),
            ("-1.0000000000000001e18", "-1000000000000000128"),
            ("999999999999999868928", "999999999999999868928"),
            ("-999999999999999868928", "-999999999999999868928"),
            ("1.0000000000000001e+21", "1.0000000000000001e+21"),
            ("-1.0000000000000001e+21", "-1.0000000000000001e+21"),
        ]
        for raw_num, expected_canon in exact_b64_pairs:
            parsed_obj, err = v3v.parse_strict_v3_json_text(f'{{"x": {raw_num}}}')
            self.assertIsNone(err, raw_num)
            canon_num = v3v.format_v3_canon_number(parsed_obj["x"])
            self.assertEqual(canon_num, expected_canon, raw_num)
            # Round-trip closure: parse(serialize(x)) -> serialize == serialize(x)
            rt_obj, rt_err = v3v.parse_strict_v3_json_text(f'{{"x": {canon_num}}}')
            self.assertIsNone(rt_err, f"Round-trip failed on {canon_num}")
            self.assertEqual(v3v.format_v3_canon_number(rt_obj["x"]), expected_canon)

        # 6F. B64-20 / G-ROUNDTRIP-B64: >= 2,500 finite binary64 samples across ALL 2,047 biased exponents
        corpus = _generate_binary64_corpus()
        self.assertGreaterEqual(len(corpus), 2500)
        py_formatted = []
        corpus_hex = []
        for x in corpus:
            s = v3v.format_v3_canon_number(x)
            rt_obj, rt_err = v3v.parse_strict_v3_json_text(f'{{"x": {s}}}')
            self.assertIsNone(rt_err, f"Python round-trip parse failed on {s} (from {x!r})")
            self.assertEqual(v3v.format_v3_canon_number(rt_obj["x"]), s)
            py_formatted.append(s)
            corpus_hex.append(f"{struct.unpack('>Q', struct.pack('>d', x))[0]:016x}")

        # 6G. Cross-runtime Node.js parity for ALL of 6A..6F + corruption/global-mutation + optional 19,965 UAX #15
        node_check = _run_node_json(
            """
            const fs = require("fs");
            const v = require("./explorer/v3_planner_validator.js");
            const input = JSON.parse(fs.readFileSync(0, "utf8"));

            // 1. Table corruption, dual-global mismatch & post-init global mutation immunity
            const rawTable = fs.readFileSync("./explorer/v3_nfc_16_0_0_tables.json", "utf8");
            const parsedTable = JSON.parse(rawTable);
            let rawCorruptRejected = false;
            try { v.createV3Nfc16Engine({ rawJsonText: rawTable.slice(0, -1) + " " }); } catch (_) { rawCorruptRejected = true; }
            const tamperedObj = JSON.parse(rawTable);
            tamperedObj.ccc["897"] = 231;
            let dualMismatchRejected = false;
            try { v.createV3Nfc16Engine({ rawJsonText: rawTable, parsedObj: tamperedObj }); } catch (_) { dualMismatchRejected = true; }
            let parsedOnlyCorruptRejected = false;
            try { v.createV3Nfc16Engine({ parsedObj: tamperedObj }); } catch (_) { parsedOnlyCorruptRejected = true; }
            // Parsed-only valid path & post-init mutation immunity
            const mutableObj = JSON.parse(rawTable);
            const engParsedOnly = v.createV3Nfc16Engine({ parsedObj: mutableObj });
            mutableObj.ccc["897"] = 1;
            mutableObj.decomp = {};
            mutableObj.comp = {};
            const postMutU0897 = engParsedOnly.normalize("a\\u0345\\u0897") === "a\\u0897\\u0345";
            const postMutEAcute = engParsedOnly.normalize("e\\u0301") === "\\u00e9";

            // 2. Full 1,112,064-scalar SHA-256 (Node.js crypto just for streaming hash, v3Nfc is 100% pure JS)
            const crypto = require("crypto");
            const hs = crypto.createHash("sha256");
            const eng = v.getDefaultNfcEngine();
            for (let cp = 0; cp < 0x110000; cp++) {
              if (cp >= 0xd800 && cp <= 0xdfff) continue;
              hs.update(Buffer.from(eng.normalize(String.fromCodePoint(cp)), "utf8"));
              hs.update(Buffer.from([0]));
            }
            const scalarSha = hs.digest("hex");

            // 3. Optional 19,965 official NormalizationTest.txt rows
            let uaxRows = 0;
            if (input.normTestPath && fs.existsSync(input.normTestPath)) {
              const lines = fs.readFileSync(input.normTestPath, "utf8").split(/\\r?\\n/);
              for (const line of lines) {
                if (!line || line.startsWith("#") || line.startsWith("@")) continue;
                const cols = line.split(";").slice(0, 5).map(col =>
                  col.trim().split(/\\s+/).map(tok => String.fromCodePoint(parseInt(tok, 16))).join("")
                );
                const [c1, c2, c3, c4, c5] = cols;
                if (
                  eng.normalize(c1) !== c2 ||
                  eng.normalize(c2) !== c2 ||
                  eng.normalize(c3) !== c2 ||
                  eng.normalize(c4) !== c4 ||
                  eng.normalize(c5) !== c4
                ) {
                  throw new Error("NormalizationTest mismatch on row " + uaxRows);
                }
                uaxRows++;
              }
            }

            // 4. U+0897, U+1E6E3, braced escape, G-EDGE-01..04
            const u0897Err = v.parseStrictV3JsonText('{"a\\\\u0345\\\\u0897": 1, "a\\\\u0897\\\\u0345": 2}').error;
            const u0897Sha = v.v3Sha256Hex(v.serializeV3CanonJson({ s: "a\\u0345\\u0897" }));
            const p1eEsc = v.parseStrictV3JsonText('{"a\\\\u0345\\\\uD839\\\\uDEE3":1,"a\\\\uD839\\\\uDEE3\\\\u0345":2}');
            const p1eLit = v.parseStrictV3JsonText('{"a\\u0345\\u{1E6E3}":1,"a\\u{1E6E3}\\u0345":2}');
            const u1eEscSha = v.v3Sha256Hex(v.serializeV3CanonJson(p1eEsc.value));
            const u1eLitSha = v.v3Sha256Hex(v.serializeV3CanonJson(p1eLit.value));
            const bracedErr = v.parseStrictV3JsonText('{"a\\\\u0345\\\\u{1E6E3}":1,"a\\\\u{1E6E3}\\\\u0345":2}').error;
            const bigIntErr = v.validateInMemoryJsonValue({ x: BigInt(1) });

            const edgeShas = {};
            for (const e of input.edges) {
              const ser = v.serializeV3CanonJson(e.obj);
              edgeShas[e.id] = { len: v.encodeUtf8Bytes(ser).length, sha: v.v3Sha256Hex(ser) };
            }
            // Explicit -0.0 in G-EDGE-01
            const g1Obj = Object.assign({}, input.edges[0].obj, { neg_zero: -0 });
            edgeShas["G-EDGE-01"] = {
              len: v.encodeUtf8Bytes(v.serializeV3CanonJson(g1Obj)).length,
              sha: v.v3Sha256Hex(v.serializeV3CanonJson(g1Obj)),
            };

            // 5. Rejected raw JSON tokens
            const rejOk = input.rejectedTokens.every(tok =>
              v.parseStrictV3JsonText('{"x": ' + tok + '}').error === "INVALID_NON_FINITE_OR_TYPE"
            );

            // 6. Full binary64 corpus parity & round-trip
            const buf = Buffer.alloc(8);
            const jsFormatted = [];
            let rtAllOk = true;
            for (const hx of input.corpusHex) {
              buf.writeBigUInt64BE(BigInt("0x" + hx), 0);
              const num = buf.readDoubleBE(0);
              const s = v.formatV3CanonNumber(num);
              const rt = v.parseStrictV3JsonText('{"x": ' + s + '}');
              if (rt.error !== null || v.formatV3CanonNumber(rt.value.x) !== s) {
                rtAllOk = false;
              }
              jsFormatted.push(s);
            }

            process.stdout.write(JSON.stringify({
              rawCorruptRejected,
              dualMismatchRejected,
              parsedOnlyCorruptRejected,
              postMutU0897,
              postMutEAcute,
              scalarSha,
              uaxRows,
              u0897Err,
              u0897Sha,
              u1eEscSha,
              u1eLitSha,
              bracedErr,
              bigIntErr,
              edgeShas,
              rejOk,
              rtAllOk,
              jsFormatted,
            }));
            """,
            {
                "normTestPath": str(norm_test_path) if norm_test_path.is_file() else "",
                "edges": [{"id": eid, "obj": obj} for eid, obj, _, _ in edge_vectors],
                "rejectedTokens": rejected_json_nums,
                "corpusHex": corpus_hex,
            },
        )

        self.assertTrue(node_check["rawCorruptRejected"])
        self.assertTrue(node_check["dualMismatchRejected"])
        self.assertTrue(node_check["parsedOnlyCorruptRejected"])
        self.assertTrue(node_check["postMutU0897"])
        self.assertTrue(node_check["postMutEAcute"])
        self.assertEqual(node_check["scalarSha"], v3v.PINNED_V3_NFC_SCALAR_CORPUS_SHA256)
        if norm_test_path.is_file():
            self.assertEqual(node_check["uaxRows"], 19965)
        self.assertEqual(node_check["u0897Err"], "NORMALIZED_KEY_COLLISION")
        self.assertEqual(
            node_check["u0897Sha"],
            "1e50984d73700ced7d656ce4e0f7e7c794f4b1ea1365aa4bb72b520ddd426461",
        )
        self.assertEqual(
            node_check["u1eEscSha"],
            "5c1c51fcf05ec0aec2dd4779c3b8c18de910b4b6e0a2a2bdffc6a35ddd8c6126",
        )
        self.assertEqual(node_check["u1eLitSha"], node_check["u1eEscSha"])
        self.assertEqual(node_check["bracedErr"], "INVALID_NON_FINITE_OR_TYPE")
        self.assertEqual(node_check["bigIntErr"], "INVALID_NON_FINITE_OR_TYPE")
        for eid, _, exp_len, exp_sha in edge_vectors:
            self.assertEqual(node_check["edgeShas"][eid]["len"], exp_len, eid)
            self.assertEqual(node_check["edgeShas"][eid]["sha"], exp_sha, eid)
        self.assertTrue(node_check["rejOk"])
        self.assertTrue(node_check["rtAllOk"])
        self.assertEqual(node_check["jsFormatted"], py_formatted)

        # 6H. Offline Playwright Chromium verification (<script> wrapper, file:// offline parity)
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            # Block all network requests to prove 100% offline zero-network execution
            page.route("**/*", lambda route: route.abort())
            page.set_content("<!doctype html><html><head></head><body></body></html>")
            page.add_script_tag(path=str(NFC_TABLES_JS_PATH))
            page.add_script_tag(path=str(PLANNER_DATA_JS_PATH))
            page.add_script_tag(path=str(VALIDATOR_JS_PATH))

            browser_res = page.evaluate(
                """() => {
                  const v = window.V3PlannerValidator;
                  // Validate offline bundle loaded from window.V3_PLANNER_DATA_RAW_JSON
                  const bundleRes = v.validateV3PlannerBundleJsonText(window.V3_PLANNER_DATA_RAW_JSON);
                  // Cross-version U+0897 & U+1E6E3 & braced escape in real Chromium
                  const u0897Err = v.parseStrictV3JsonText('{"a\\\\u0345\\\\u0897":1,"a\\\\u0897\\\\u0345":2}').error;
                  const u0897Sha = v.v3Sha256Hex(v.serializeV3CanonJson({ s: "a\\u0345\\u0897" }));
                  const u1eEsc = v.parseStrictV3JsonText('{"a\\\\u0345\\\\uD839\\\\uDEE3":1,"a\\\\uD839\\\\uDEE3\\\\u0345":2}');
                  const u1eLit = v.parseStrictV3JsonText('{"a\\u0345\\u{1E6E3}":1,"a\\u{1E6E3}\\u0345":2}');
                  const u1eEscSha = v.v3Sha256Hex(v.serializeV3CanonJson(u1eEsc.value));
                  const u1eLitSha = v.v3Sha256Hex(v.serializeV3CanonJson(u1eLit.value));
                  const bracedErr = v.parseStrictV3JsonText('{"a\\\\u0345\\\\u{1E6E3}":1,"a\\\\u{1E6E3}\\\\u0345":2}').error;
                  // Verify post-init global mutation immunity in Chromium
                  const eng = v.getDefaultNfcEngine();
                  window.V3_NFC_16_0_0_TABLES.ccc["897"] = 1;
                  window.V3_NFC_16_0_0_TABLES.decomp = {};
                  window.V3_NFC_16_0_0_TABLES_RAW_JSON = "CORRUPTED";
                  const postMutOk = eng.normalize("a\\u0345\\u0897") === "a\\u0897\\u0345" && eng.normalize("e\\u0301") === "\\u00e9";
                  // Verify initializing a fresh engine from mismatched/corrupted globals fails closed
                  let corruptInitFailed = false;
                  try { v.initDefaultEngineFromHost(window); } catch (_) { corruptInitFailed = true; }
                  // Verify G-EDGE-01..04 pure-JS SHA-256 in browser
                  const e1 = v.v3Sha256Hex(v.serializeV3CanonJson({
                    pos_zero: 0, neg_zero: -0, integer_float: 25000, fixed_decimal: 0.00635,
                    exp_neg_threshold_high: 1e-6, exp_neg_threshold_low: 1e-7,
                    exp_pos_threshold_low: 1e20, exp_pos_threshold_high: 1e21, small_sci: 5e-10
                  }));
                  const e3 = v.v3Sha256Hex(v.serializeV3CanonJson({
                    "\\uE000": "bmp_private_use_U+E000", "\\u{1D438}": "non_bmp_math_E_U+1D438"
                  }));
                  return {
                    bundleOk: bundleRes.ok,
                    bundleErrors: bundleRes.errors,
                    u0897Err, u0897Sha, u1eEscSha, u1eLitSha, bracedErr,
                    postMutOk, corruptInitFailed, e1, e3
                  };
                }"""
            )
            browser.close()

        self.assertTrue(browser_res["bundleOk"])
        self.assertEqual(browser_res["bundleErrors"], [])
        self.assertEqual(browser_res["u0897Err"], "NORMALIZED_KEY_COLLISION")
        self.assertEqual(
            browser_res["u0897Sha"],
            "1e50984d73700ced7d656ce4e0f7e7c794f4b1ea1365aa4bb72b520ddd426461",
        )
        self.assertEqual(
            browser_res["u1eEscSha"],
            "5c1c51fcf05ec0aec2dd4779c3b8c18de910b4b6e0a2a2bdffc6a35ddd8c6126",
        )
        self.assertEqual(browser_res["u1eLitSha"], browser_res["u1eEscSha"])
        self.assertEqual(browser_res["bracedErr"], "INVALID_NON_FINITE_OR_TYPE")
        self.assertTrue(browser_res["postMutOk"])
        self.assertTrue(browser_res["corruptInitFailed"])
        self.assertEqual(
            browser_res["e1"],
            "b542d8ba3c7d716ce766007328f3f8f06af8b03f26ab3f92e8aa6829bb9accff",
        )
        self.assertEqual(
            browser_res["e3"],
            "42018feb57c346d64501c0a0884316bb545b0397d1fe8fa184aaa47bd8f64d71",
        )

    # ------------------------------------------------------------------
    # 7. Embedded golden assets parity (§6.5.1 & §6.5.2) + all 10/10 golden digests preserved
    # ------------------------------------------------------------------
    def test_v3a_embedded_golden_assets_parity(self) -> None:
        # Verify ALL 6 embedded fixtures (10/10 digests) in docs/V3_TEST_ARTICLE_PLANNER_SPEC.md remain intact
        expected_embedded = [
            ("G-FULL-FIG21-ASSET", 48422, "60e0b694a92bdc1d746ab40deb21bfb083d0896eeaf3ff7b394143c108332473"),
            ("G-FULL-FIGS48-ASSET", 48403, "55837585f1a84a3599f87382946ab6766691fa697bb71813845060d1e699aa96"),
            ("G-FULL-FIG21-EXPORT-JSON", 48548, "4fa8dfa340d88ff2e01f480a5495bba86267fb30a02e9410adb4e02f9f21da3b"),
            ("G-FULL-FIGS48-EXPORT-JSON", 48529, "1c8c6820141d4d579f921981947db7ad1047e6b1e93b28c4a12e5daab42bc867"),
            ("G-FULL-FIG21-EXPORT-MD", 33550, "6d19da1e51b416e65c6b799708c94e94c1f6101525a3fdf086f1edb94ca743fe"),
            ("G-FULL-FIGS48-EXPORT-MD", 33528, "ffda96ee1eef7b64114a4fee24ee08b464a33e0c20297ca8f59c42b015804728"),
        ]
        extracted: dict[str, bytes] = {}
        for fid, exp_len, exp_sha in expected_embedded:
            raw = _extract_embedded_fixture_bytes(self.spec_text, fid)
            self.assertEqual(len(raw), exp_len, fid)
            self.assertEqual(hashlib.sha256(raw).hexdigest(), exp_sha, fid)
            extracted[fid] = raw

        # Python projection reproduces G-FULL-FIG21-ASSET and G-FULL-FIGS48-ASSET byte-for-byte
        py_fig21_bytes = v3v.serialize_v3_canon_json(self.doc_fig21).encode("utf-8")
        py_figs48_bytes = v3v.serialize_v3_canon_json(self.doc_figs48).encode("utf-8")
        self.assertEqual(py_fig21_bytes, extracted["G-FULL-FIG21-ASSET"])
        self.assertEqual(py_figs48_bytes, extracted["G-FULL-FIGS48-ASSET"])
        self.assertEqual(
            self.doc_fig21["projection_payload_sha256"],
            v3v.DOC_FIXTURE_PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT[v3v.EMBODIMENT_FIG21],
        )
        self.assertEqual(
            self.doc_figs48["projection_payload_sha256"],
            v3v.DOC_FIXTURE_PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT[v3v.EMBODIMENT_FIGS48],
        )

        # Documentary fixtures PASS under isolated DOC_FIXTURE_TRUST_ROOT and FAIL under default PRODUCTION_TRUST_ROOT
        for fid in ("G-FULL-FIG21-ASSET", "G-FULL-FIGS48-ASSET"):
            raw_str = extracted[fid].decode("utf-8")
            doc_res = v3v.validate_v3_planner_asset_json_text(raw_str, trust_root=self.doc_root)
            self.assertTrue(doc_res["ok"], f"{fid} failed under DOC_FIXTURE_TRUST_ROOT: {doc_res}")
            prod_res = v3v.validate_v3_planner_asset_json_text(raw_str, trust_root=self.prod_root)
            self.assertFalse(prod_res["ok"])
            self.assertEqual(prod_res["primary_error_code"], "SOURCE_PROVENANCE_MISMATCH")
            self.assertEqual(
                prod_res["errors"],
                ["PROJECTION_DIGEST_MISMATCH", "SOURCE_PROVENANCE_MISMATCH"],
            )

        # Node.js parity: JS buildAuthoritativeAsset reproduces BOTH embedded golden fixtures byte-for-byte
        # AND matches Python on both DOC_FIXTURE_TRUST_ROOT and PRODUCTION_TRUST_ROOT
        node_golden = _run_node_json(
            """
            const fs = require("fs");
            const v = require("./explorer/v3_planner_validator.js");
            const input = JSON.parse(fs.readFileSync(0, "utf8"));
            const eng = v.getDefaultNfcEngine();
            const f21 = v.buildAuthoritativeAsset("FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE", v.DOC_FIXTURE_TRUST_ROOT, eng);
            const f48 = v.buildAuthoritativeAsset("FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC", v.DOC_FIXTURE_TRUST_ROOT, eng);
            const f21Ser = v.serializeV3CanonJson(f21, { engine: eng });
            const f48Ser = v.serializeV3CanonJson(f48, { engine: eng });
            process.stdout.write(JSON.stringify({
              f21Match: f21Ser === input.fig21Raw,
              f48Match: f48Ser === input.figs48Raw,
              f21Sha: v.v3Sha256Hex(f21Ser),
              f48Sha: v.v3Sha256Hex(f48Ser),
              f21DocVal: v.validateV3PlannerAssetJsonText(input.fig21Raw, { trustRoot: v.DOC_FIXTURE_TRUST_ROOT }),
              f48DocVal: v.validateV3PlannerAssetJsonText(input.figs48Raw, { trustRoot: v.DOC_FIXTURE_TRUST_ROOT }),
              f21ProdVal: v.validateV3PlannerAssetJsonText(input.fig21Raw),
              f48ProdVal: v.validateV3PlannerAssetJsonText(input.figs48Raw),
            }));
            """,
            {
                "fig21Raw": extracted["G-FULL-FIG21-ASSET"].decode("utf-8"),
                "figs48Raw": extracted["G-FULL-FIGS48-ASSET"].decode("utf-8"),
            },
        )
        self.assertTrue(node_golden["f21Match"])
        self.assertTrue(node_golden["f48Match"])
        self.assertEqual(
            node_golden["f21Sha"],
            "60e0b694a92bdc1d746ab40deb21bfb083d0896eeaf3ff7b394143c108332473",
        )
        self.assertEqual(
            node_golden["f48Sha"],
            "55837585f1a84a3599f87382946ab6766691fa697bb71813845060d1e699aa96",
        )
        self.assertTrue(node_golden["f21DocVal"]["ok"])
        self.assertTrue(node_golden["f48DocVal"]["ok"])
        self.assertEqual(
            node_golden["f21ProdVal"]["errors"],
            ["PROJECTION_DIGEST_MISMATCH", "SOURCE_PROVENANCE_MISMATCH"],
        )
        self.assertEqual(
            node_golden["f48ProdVal"]["errors"],
            ["PROJECTION_DIGEST_MISMATCH", "SOURCE_PROVENANCE_MISMATCH"],
        )

    # ------------------------------------------------------------------
    # 8. Frozen blobs, V2 PENDING_SCIENTIFIC_ACCEPTANCE, V1 bridge allowlist, zero host NFC
    # ------------------------------------------------------------------
    def test_v3_preserves_frozen_blobs_v2_pending_literal_and_v1_bridge_allowlist(self) -> None:
        # Verify all frozen kernel/spec blobs and pinned V3 spec blob
        v3gen.verify_frozen_repository_blobs()

        # Verify active P2 R18 evidence raw file SHA-256 unchanged
        r18_path = REPO_ROOT / "docs" / "evidence" / "p2_r18_full_article_evidence.json"
        self.assertEqual(
            hashlib.sha256(r18_path.read_bytes()).hexdigest(),
            v3v.P2_R18_DOCUMENTARY_CITATION["raw_file_sha256"],
        )

        # Verify V2 PENDING_SCIENTIFIC_ACCEPTANCE literal remains preserved in V2 runtime data
        v2_data_text = (REPO_ROOT / "explorer" / "v2_force_story_data.js").read_text(encoding="utf-8")
        self.assertIn("PENDING_SCIENTIFIC_ACCEPTANCE", v2_data_text)

        # Verify V1 solver bridge files maintain zero P2 imports
        forbidden_p2_modules = {
            "exodus_patent_geometry",
            "exodus_electrostatics",
            "exodus_3d_model",
            "exodus_conforming_3d",
            "v3_planner_validator",
        }
        for rel in ("run_explorer.py", "v1_worker_bridge.py", "v1_solver_adapter.py"):
            tree = ast.parse((REPO_ROOT / rel).read_text(encoding="utf-8"), filename=rel)
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        self.assertNotIn(alias.name.split(".")[0], forbidden_p2_modules, rel)
                elif isinstance(node, ast.ImportFrom) and node.module:
                    self.assertNotIn(node.module.split(".")[0], forbidden_p2_modules, rel)

        # Verify ZERO host unicodedata.normalize / String.prototype.normalize("NFC") calls in V3-A validators
        py_src = (REPO_ROOT / "v3_planner_validator.py").read_text(encoding="utf-8")
        js_src = VALIDATOR_JS_PATH.read_text(encoding="utf-8")
        self.assertNotIn("import unicodedata", py_src)
        self.assertNotIn("unicodedata.normalize", py_src)
        self.assertIsNone(re.search(r'\.normalize\(\s*["\']NFC["\']', js_src))

        # Verify offline --check-committed gate passes cleanly
        v3gen.check_committed()


if __name__ == "__main__":
    unittest.main()
