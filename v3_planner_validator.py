"""V3-A Provisional Test-Article & Experiment Planner — Core Validator & Canonical Engine.

Implements docs/V3_TEST_ARTICLE_PLANNER_SPEC.md (§1–§6, Slice V3-A ONLY):
- Pinned Unicode 16.0.0 NFC engine (V3-NFC-16.0.0) backed strictly by verified
  explorer/v3_nfc_16_0_0_tables.json (58,493 bytes, SHA-256 7ff52849...) with
  private immutable numeric-code-point lookup tables and ZERO host unicodedata
  fallback.
- Strict RFC 8259 raw JSON parser enforcing RAW_DUPLICATE_JSON_KEY,
  NORMALIZED_KEY_COLLISION (via V3-NFC-16.0.0), paired-surrogate decoding before
  INVALID_UNICODE_SURROGATE, and IEEE-754 binary64 input-domain representability
  (INVALID_NON_FINITE_OR_TYPE).
- Named canonical JSON serialization profile V3-CANON-JSON-1.0 (exact integer
  Case 2 for 1 <= |x| < 1e21, ECMA-262 §6.1.6.1.20 Case 3 with zero leading
  exponent zeros, UTF-16 code-unit key sorting, exact array preservation).
- Authoritative dual-embodiment projection from frozen exodus_patent_geometry.py
  (FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE & FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC)
  with strict P2 computational-output exclusion and isolated documentary vs.
  production trust roots.
- Single deterministic three-phase production validation pipeline (Phase 0,
  Phase 1 P1/P0_EXTRA/P2-P7 with suppression rules S1-S4, Phase 2 P8) and total
  bundle validation (validate_v3_planner_bundle_json_text) with zero partial
  acceptance.

Exclusions (Slice V3-A): zero UI code, zero HTML/CSS changes, zero exporters,
zero P2 computational diagnostic outputs, zero frozen baseline modifications.
"""

from __future__ import annotations

import hashlib
import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping, Sequence

import exodus_patent_geometry as epg

REPO_ROOT = Path(__file__).resolve().parent
DEFAULT_V3_NFC_TABLE_JSON_PATH = REPO_ROOT / "explorer" / "v3_nfc_16_0_0_tables.json"

# ---------------------------------------------------------------------------
# Pinned Unicode 16.0.0 UCD & Compact Wire Table Integrity Constants (§6.1(1)(h))
# ---------------------------------------------------------------------------

PINNED_UNICODE_VERSION = "16.0.0"
PINNED_UCD_UNICODE_DATA_BYTES = 2175362
PINNED_UCD_UNICODE_DATA_SHA256 = (
    "ff58e5823bd095166564a006e47d111130813dcf8bf234ef79fa51a870edb48f"
)
PINNED_UCD_COMP_EXCL_BYTES = 9007
PINNED_UCD_COMP_EXCL_SHA256 = (
    "89e83cf9cc8bef6c1f8bf77e42cf6f0341dfa42e66261f4dbe9b492e7a23c8ee"
)
PINNED_UCD_NORM_TEST_BYTES = 2798671
PINNED_UCD_NORM_TEST_SHA256 = (
    "d811971453e7075e1ad56fb1b301eece5aa80757b81f6156e74a1bfb3ae5ceb1"
)

PINNED_V3_NFC_TABLE_BYTE_LENGTH = 58493
PINNED_V3_NFC_TABLE_SHA256 = (
    "7ff52849c26136ffd7c4488cdbac73b6c11e7b260367b8107255e1b9c504ca1d"
)
PINNED_V3_NFC_CCC_COUNT = 934
PINNED_V3_NFC_DECOMP_COUNT = 2081
PINNED_V3_NFC_COMP_COUNT = 961
PINNED_V3_NFC_SCALAR_CORPUS_SHA256 = (
    "6e0aaa17a82be5b6f410942f1f99ae77832fb630e98780c6eaf6779ab278235d"
)

# ---------------------------------------------------------------------------
# Frozen Repository Provenance & Dual Trust Roots (§1.4, §2.5, §2.6.1, §6.5)
# ---------------------------------------------------------------------------

REPOSITORY_SLUG = "aguacatero/scalar-wave-viz"
V3_SPEC_PATH = "docs/V3_TEST_ARTICLE_PLANNER_SPEC.md"
PATENT_GEOMETRY_SOURCE_PATH = "exodus_patent_geometry.py"
PINNED_PATENT_GEOMETRY_BLOB_SHA1 = "18ae4dc40c59dbaaa6a985c6260f9435daa4e272"

FROZEN_KERNEL_BLOBS: dict[str, str] = {
    "docs/V1_SOLVER_INTEGRATION_SPEC.md": "3ccf8ae0e8caa4d367d93eddd173dda98a13f00a",
    "docs/V2_FORCE_STORY_SPEC.md": "7d4b66be574b937f3750d135f351d3b1e6e3f142",
    "electrostatics_baseline.py": "97f65dfa25db7730323edd5e52c98b17371fdeaa",
    "electrostatics_numerics.py": "a29f1f3a55946f33760179677dd3dbeb6a2ebde2",
}

P2_R18_DOCUMENTARY_CITATION: dict[str, str] = {
    "canonical_payload_sha256": "e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e",
    "evidence_path": "docs/evidence/p2_r18_full_article_evidence.json",
    "raw_file_sha256": "993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571",
    "review_url": "https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6265903736",
}

EMBODIMENT_FIG21 = "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"
EMBODIMENT_FIGS48 = "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"
CANONICAL_EMBODIMENTS: tuple[str, str] = (EMBODIMENT_FIG21, EMBODIMENT_FIGS48)

# Production Trust Root (V3-A baseline generated from verified main@2f6d47e6...
# and V3-Spec blob 4fcc68a0... after V3SC-R1-L1 accessor notation fix).
PINNED_SOURCE_COMMIT_SHA = "2f6d47e6fe438d9504206edc8276fe54fce7963a"
PINNED_V3_SPEC_BLOB_SHA1 = "4fcc68a0bf06375ae7dd39c6d7e2181690d4c5ef"
PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT: dict[str, str] = {
    EMBODIMENT_FIG21: "6542f62c40cbc36c20adbf2f1c7e8fe23b96578dc7777e31aea22f0015f29238",
    EMBODIMENT_FIGS48: "ed0ed022c91ec5d6ed18bfd34fe08661c2fbe0dfc0e61a6d8d514f296b69a3d9",
}

# Isolated Documentation-Only Fixture Trust Root (§2.6.1, §6.5 — rejected by default production root)
DOC_FIXTURE_SOURCE_COMMIT_SHA = "1111111111111111111111111111111111111111"
DOC_FIXTURE_V3_SPEC_BLOB_SHA1 = "2222222222222222222222222222222222222222"
DOC_FIXTURE_PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT: dict[str, str] = {
    EMBODIMENT_FIG21: "9d0857d5c8386c4e9b85d4207f6b0805b98a80cc2dab7560c41631e64d7d30c4",
    EMBODIMENT_FIGS48: "4d9973ca1f09ffe225680a79af8e6b88777f81ef09b670e62b7084d857afbd1d",
}


@dataclass(frozen=True)
class V3TrustRoot:
    """Explicit compiled-in trust root for production or isolated documentary validation."""

    source_commit_sha: str
    v3_spec_blob_sha1: str
    payload_sha256_by_embodiment: Mapping[str, str]
    label: str = "PRODUCTION"


def get_production_trust_root() -> V3TrustRoot:
    return V3TrustRoot(
        source_commit_sha=PINNED_SOURCE_COMMIT_SHA,
        v3_spec_blob_sha1=PINNED_V3_SPEC_BLOB_SHA1,
        payload_sha256_by_embodiment=dict(PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT),
        label="PRODUCTION",
    )


def get_doc_fixture_trust_root() -> V3TrustRoot:
    return V3TrustRoot(
        source_commit_sha=DOC_FIXTURE_SOURCE_COMMIT_SHA,
        v3_spec_blob_sha1=DOC_FIXTURE_V3_SPEC_BLOB_SHA1,
        payload_sha256_by_embodiment=dict(
            DOC_FIXTURE_PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT
        ),
        label="DOCUMENTARY_FIXTURE_ONLY",
    )


# ---------------------------------------------------------------------------
# Normative Constants, Deny-Lists & Error Precedence (§1.5, §2.6.2, §2.6.4)
# ---------------------------------------------------------------------------

MANDATORY_SAFETY_AND_NON_CONSTRUCTION_DISCLAIMER: str = (
    "PROVISIONAL RESEARCH PLAN ONLY — NOT A MANUFACTURING SPECIFICATION, "
    "FABRICATION DRAWING, OPERATIONAL HIGH-VOLTAGE PROCEDURE, OR SAFETY CERTIFICATION. "
    "High-voltage electrostatic apparatuses (e.g., 25–40 kVDC) present severe lethal shock, "
    "arc-flash, stored-energy capacitor discharge, X-ray/corona ozone, and dielectric-breakdown "
    "hazards. Any future physical laboratory evaluation requires independent qualified "
    "electrical-engineering, mechanical, and institutional laboratory/high-voltage safety "
    "review and approval. P2 computational resolution remains NOT RESOLVED, and whole-body "
    "thrust is NOT MEASURED / NOT ESTABLISHED."
)

FORBIDDEN_P2_COMPUTATIONAL_KEYS: frozenset[str] = frozenset(
    {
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
    }
)

ERROR_PRECEDENCE_ORDER: tuple[str, ...] = (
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
)
ERROR_PRECEDENCE_RANK: dict[str, int] = {
    code: idx for idx, code in enumerate(ERROR_PRECEDENCE_ORDER, start=1)
}

CANONICAL_SYMBOL_ORDER: tuple[str, ...] = (
    "V",
    "P",
    "N",
    "T1",
    "Q",
    "S",
    "S1",
    "T",
    "T2",
    "M",
    "O",
    "W_gnd",
    "U",
    "W_base",
    "epsilon_r",
    "r_tip",
    "tan_delta",
    "D_enclosure",
    "wiring_geometry",
)
OMITTED_SYMBOLS: frozenset[str] = frozenset(
    {"r_tip", "tan_delta", "D_enclosure", "wiring_geometry"}
)
EMBODIMENT_DIFF_SYMBOLS: frozenset[str] = frozenset({"W_base", "epsilon_r"})
EXPECTED_PROVENANCE_CATEGORY_COUNTS: dict[str, int] = {
    "DERIVED_FROM_PATENT": 3,
    "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED": 2,
    "MODELING_ASSUMPTION": 3,
    "PATENT_EXPLICIT_VALUE": 7,
    "PATENT_OMITTED_UNKNOWN": 4,
}
CANONICAL_PLANNER_CATEGORY_IDS: tuple[str, ...] = (
    "geometry",
    "electrode_assembly",
    "dielectric",
    "electrical_input",
    "environment",
    "instrumentation",
    "confounders",
    "evidence_grade",
    "safety",
)
CANONICAL_NULL_CONTROL_IDS: tuple[str, ...] = (
    "NC-VAC",
    "NC-POL",
    "NC-FLIP",
    "NC-WALL",
    "NC-DUMMY",
    "NC-ISO",
)
CANONICAL_READINESS_ITEM_IDS: tuple[str, ...] = (
    "RR-01",
    "RR-02",
    "RR-03",
    "RR-04",
    "RR-05",
    "RR-06",
)

P4C_OWNED_FIELDS: frozenset[str] = frozenset(
    {
        "provenance_category",
        "planner_value_si",
        "source_reference_nominal_si",
        "patent_nominal_si",
        "model_consumed_si",
        "display_value",
        "missing_info_status",
        "blocks_physical_specification",
        "modeling_surrogate_disclosure",
    }
)
P4E_OWNED_FIELDS: frozenset[str] = frozenset(
    {
        "planner_value_si",
        "model_consumed_si",
        "display_value",
        "is_override_from_source_reference_nominal",
        "override_context",
    }
)

# ---------------------------------------------------------------------------
# Pinned Unicode 16.0.0 NFC Engine (V3-NFC-16.0.0 — ZERO host unicodedata)
# ---------------------------------------------------------------------------


class V3NfcTableIntegrityError(RuntimeError):
    """Raised fail-closed whenever pinned V3-NFC-16.0.0 table integrity fails."""


def serialize_compact_nfc_table_json(obj: Any) -> str:
    """Serialize compact UTF-8 JSON with strict ascending ASCII lexical keys + trailing LF."""
    if not isinstance(obj, dict):
        raise V3NfcTableIntegrityError("NFC table root must be a JSON object.")

    def _emit(value: Any) -> str:
        if isinstance(value, dict):
            items = sorted(value.items(), key=lambda kv: kv[0])
            parts = []
            for k, v in items:
                if not isinstance(k, str):
                    raise V3NfcTableIntegrityError("NFC table key must be a string.")
                parts.append(f"{json.dumps(k, ensure_ascii=False)}:{_emit(v)}")
            return "{" + ",".join(parts) + "}"
        if isinstance(value, list):
            return "[" + ",".join(_emit(v) for v in value) + "]"
        if isinstance(value, bool):
            raise V3NfcTableIntegrityError("Unexpected boolean in NFC table.")
        if isinstance(value, int):
            return str(value)
        if isinstance(value, str):
            return json.dumps(value, ensure_ascii=False)
        raise V3NfcTableIntegrityError(f"Unsupported NFC table value type: {type(value).__name__}")

    return _emit(obj) + "\n"


def _validate_nfc_table_schema_and_counts(parsed: Any) -> None:
    if not isinstance(parsed, dict):
        raise V3NfcTableIntegrityError("Parsed NFC table must be a dict.")
    expected_top = ["ccc", "comp", "decomp", "source_sha256", "unicode_version"]
    if sorted(parsed.keys()) != expected_top:
        raise V3NfcTableIntegrityError(
            f"Unexpected NFC table top-level keys: {sorted(parsed.keys())}"
        )
    if parsed.get("unicode_version") != PINNED_UNICODE_VERSION:
        raise V3NfcTableIntegrityError(
            f"Unexpected unicode_version: {parsed.get('unicode_version')!r}"
        )
    src_sha = parsed.get("source_sha256")
    if not isinstance(src_sha, dict) or src_sha != {
        "CompositionExclusions.txt": PINNED_UCD_COMP_EXCL_SHA256,
        "UnicodeData.txt": PINNED_UCD_UNICODE_DATA_SHA256,
    }:
        raise V3NfcTableIntegrityError("NFC table source_sha256 mismatch.")
    ccc = parsed.get("ccc")
    decomp = parsed.get("decomp")
    comp = parsed.get("comp")
    if not (isinstance(ccc, dict) and isinstance(decomp, dict) and isinstance(comp, dict)):
        raise V3NfcTableIntegrityError("NFC table ccc/decomp/comp must be objects.")
    if len(ccc) != PINNED_V3_NFC_CCC_COUNT:
        raise V3NfcTableIntegrityError(
            f"NFC table ccc count {len(ccc)} != {PINNED_V3_NFC_CCC_COUNT}"
        )
    if len(decomp) != PINNED_V3_NFC_DECOMP_COUNT:
        raise V3NfcTableIntegrityError(
            f"NFC table decomp count {len(decomp)} != {PINNED_V3_NFC_DECOMP_COUNT}"
        )
    if len(comp) != PINNED_V3_NFC_COMP_COUNT:
        raise V3NfcTableIntegrityError(
            f"NFC table comp count {len(comp)} != {PINNED_V3_NFC_COMP_COUNT}"
        )


def _verify_nfc_raw_bytes(raw_bytes: bytes) -> dict[str, Any]:
    if len(raw_bytes) != PINNED_V3_NFC_TABLE_BYTE_LENGTH:
        raise V3NfcTableIntegrityError(
            f"NFC table byte length {len(raw_bytes)} != {PINNED_V3_NFC_TABLE_BYTE_LENGTH}"
        )
    digest = hashlib.sha256(raw_bytes).hexdigest()
    if digest != PINNED_V3_NFC_TABLE_SHA256:
        raise V3NfcTableIntegrityError(
            f"NFC table SHA-256 mismatch: {digest} != {PINNED_V3_NFC_TABLE_SHA256}"
        )
    try:
        parsed = json.loads(raw_bytes.decode("utf-8"))
    except Exception as exc:
        raise V3NfcTableIntegrityError(f"Malformed NFC table JSON: {exc}") from exc
    _validate_nfc_table_schema_and_counts(parsed)
    return parsed


class V3Nfc16Engine:
    """Self-contained UAX #15 NFC engine pinned to Unicode 16.0.0 (§6.1(1)(h))."""

    _S_BASE = 0xAC00
    _L_BASE = 0x1100
    _V_BASE = 0x1161
    _T_BASE = 0x11A7
    _L_COUNT = 19
    _V_COUNT = 21
    _T_COUNT = 28
    _N_COUNT = _V_COUNT * _T_COUNT  # 588
    _S_COUNT = _L_COUNT * _N_COUNT  # 11172

    def __init__(
        self,
        *,
        raw_bytes: bytes | None = None,
        raw_text: str | None = None,
        parsed_obj: Mapping[str, Any] | None = None,
    ) -> None:
        if raw_bytes is not None and raw_text is not None:
            raise V3NfcTableIntegrityError("Supply at most one of raw_bytes or raw_text.")
        if raw_text is not None:
            if not isinstance(raw_text, str):
                raise V3NfcTableIntegrityError("raw_text must be a string.")
            try:
                raw_bytes = raw_text.encode("utf-8")
            except UnicodeEncodeError as exc:
                raise V3NfcTableIntegrityError(f"Invalid UTF-8 in raw_text: {exc}") from exc

        verified_wire: dict[str, Any] | None = None
        if raw_bytes is not None:
            if not isinstance(raw_bytes, (bytes, bytearray)):
                raise V3NfcTableIntegrityError("raw_bytes must be bytes.")
            verified_wire = _verify_nfc_raw_bytes(bytes(raw_bytes))
            if parsed_obj is not None:
                # Dual-input consistency gate (§6.1(1)(h), V3S-R8-L3): verify parsed_obj independently too
                reserialized = serialize_compact_nfc_table_json(dict(parsed_obj)).encode("utf-8")
                _verify_nfc_raw_bytes(reserialized)
        elif parsed_obj is not None:
            reserialized = serialize_compact_nfc_table_json(dict(parsed_obj)).encode("utf-8")
            verified_wire = _verify_nfc_raw_bytes(reserialized)
        else:
            raise V3NfcTableIntegrityError("Missing NFC table data.")

        # Private immutable numeric-code-point runtime maps (Representation A, §6.1(1)(h))
        ccc_by_cp: dict[int, int] = {}
        for hex_k, val in verified_wire["ccc"].items():
            cp = int(hex_k, 16)
            if not isinstance(val, int) or isinstance(val, bool) or not (1 <= val <= 254):
                raise V3NfcTableIntegrityError(f"Invalid ccc entry for {hex_k!r}: {val!r}")
            ccc_by_cp[cp] = val

        decomp_by_cp: dict[int, tuple[int, ...]] = {}
        for hex_k, seq in verified_wire["decomp"].items():
            cp = int(hex_k, 16)
            if not isinstance(seq, list) or not (1 <= len(seq) <= 2):
                raise V3NfcTableIntegrityError(f"Invalid decomp entry for {hex_k!r}: {seq!r}")
            decomp_by_cp[cp] = tuple(int(c) for c in seq)

        comp_by_pair: dict[tuple[int, int], int] = {}
        for pair_k, composed in verified_wire["comp"].items():
            parts = pair_k.split(",")
            if len(parts) != 2:
                raise V3NfcTableIntegrityError(f"Invalid comp pair key: {pair_k!r}")
            first_cp = int(parts[0], 16)
            second_cp = int(parts[1], 16)
            comp_by_pair[(first_cp, second_cp)] = int(composed)

        self._ccc_by_cp = ccc_by_cp
        self._decomp_by_cp = decomp_by_cp
        self._comp_by_pair = comp_by_pair

    @classmethod
    def from_file(cls, path: Path = DEFAULT_V3_NFC_TABLE_JSON_PATH) -> "V3Nfc16Engine":
        try:
            raw_bytes = Path(path).read_bytes()
        except OSError as exc:
            raise V3NfcTableIntegrityError(f"Cannot read NFC table at {path}: {exc}") from exc
        return cls(raw_bytes=raw_bytes)

    def _decompose_cp(self, cp: int, out: list[int]) -> None:
        if 0xAC00 <= cp <= 0xD7A3:
            s_index = cp - self._S_BASE
            l_cp = self._L_BASE + (s_index // self._N_COUNT)
            v_cp = self._V_BASE + ((s_index % self._N_COUNT) // self._T_COUNT)
            t_cp = self._T_BASE + (s_index % self._T_COUNT)
            out.append(l_cp)
            out.append(v_cp)
            if t_cp != self._T_BASE:
                out.append(t_cp)
            return
        seq = self._decomp_by_cp.get(cp)
        if seq is not None:
            for sub_cp in seq:
                self._decompose_cp(sub_cp, out)
            return
        out.append(cp)

    def normalize(self, text: str) -> str:
        if not isinstance(text, str):
            raise TypeError(f"v3_nfc requires str, got {type(text).__name__}")
        if text.isascii():
            return text

        # 1. Recursive canonical decomposition (NFD) + lone-surrogate guard
        nfd: list[int] = []
        for ch in text:
            cp = ord(ch)
            if 0xD800 <= cp <= 0xDFFF:
                raise ValueError(f"Lone UTF-16 surrogate U+{cp:04X} rejected by v3_nfc")
            self._decompose_cp(cp, nfd)

        # 2. Canonical ordering of contiguous combining-mark runs (ccc > 0)
        ccc_get = self._ccc_by_cp.get
        n = len(nfd)
        i = 0
        while i < n:
            if ccc_get(nfd[i], 0) > 0:
                j = i + 1
                while j < n and ccc_get(nfd[j], 0) > 0:
                    j += 1
                if j - i > 1:
                    nfd[i:j] = sorted(nfd[i:j], key=lambda c: ccc_get(c, 0))
                i = j
            else:
                i += 1

        # 3. Canonical composition (UAX #15 D115/D117)
        comp_get = self._comp_by_pair.get
        out: list[int] = []
        starter_idx = -1
        last_ccc = 0

        for cp in nfd:
            cc = ccc_get(cp, 0)
            if starter_idx >= 0 and (last_ccc == 0 or last_ccc < cc):
                starter = out[starter_idx]
                composed: int | None = None
                if 0x1100 <= starter <= 0x1112 and 0x1161 <= cp <= 0x1175:
                    composed = (
                        self._S_BASE
                        + ((starter - self._L_BASE) * self._V_COUNT + (cp - self._V_BASE))
                        * self._T_COUNT
                    )
                elif (
                    0xAC00 <= starter <= 0xD7A3
                    and (starter - self._S_BASE) % self._T_COUNT == 0
                    and 0x11A8 <= cp <= 0x11C2
                ):
                    composed = starter + (cp - self._T_BASE)
                else:
                    composed = comp_get((starter, cp))

                if composed is not None:
                    out[starter_idx] = composed
                    # UAX #15 D115/D117: leave last_ccc unchanged on successful composition
                    continue

            if cc == 0:
                starter_idx = len(out)
                last_ccc = 0
            else:
                last_ccc = cc
            out.append(cp)

        return "".join(chr(cp) for cp in out)


_DEFAULT_NFC_ENGINE: V3Nfc16Engine | None = None


def get_default_nfc_engine() -> V3Nfc16Engine:
    global _DEFAULT_NFC_ENGINE
    if _DEFAULT_NFC_ENGINE is None:
        _DEFAULT_NFC_ENGINE = V3Nfc16Engine.from_file(DEFAULT_V3_NFC_TABLE_JSON_PATH)
    return _DEFAULT_NFC_ENGINE


def v3_nfc(text: str, engine: V3Nfc16Engine | None = None) -> str:
    """Normalize string using pinned Unicode 16.0.0 NFC (V3-NFC-16.0.0)."""
    eng = engine if engine is not None else get_default_nfc_engine()
    return eng.normalize(text)


# ---------------------------------------------------------------------------
# Strict RFC 8259 Raw JSON Parser (§2.6.2, §6.1(1))
# ---------------------------------------------------------------------------


class _JsonSyntaxError(Exception):
    pass


def _is_hex_digit(ch: str) -> bool:
    return ("0" <= ch <= "9") or ("a" <= ch <= "f") or ("A" <= ch <= "F")


def _has_lone_surrogate(s: str) -> bool:
    for ch in s:
        cp = ord(ch)
        if 0xD800 <= cp <= 0xDFFF:
            return True
    return False


def _validate_binary64_int_exact(n: int) -> float | None:
    try:
        f = float(n)
    except OverflowError:
        return None
    if not math.isfinite(f):
        return None
    if int(f) != n:
        return None
    return f


def parse_strict_v3_json_text(
    raw_text: str,
    *,
    engine: V3Nfc16Engine | None = None,
    require_object_root: bool = False,
) -> tuple[Any, str | None]:
    """Parse RFC 8259 JSON text with strict Phase-0 error precedence (Steps 1-4).

    Returns (parsed_value, phase0_error_code_or_None).
    Precedence on syntactically valid JSON:
        1. RAW_DUPLICATE_JSON_KEY
        2. NORMALIZED_KEY_COLLISION
        3. INVALID_UNICODE_SURROGATE
        4. INVALID_NON_FINITE_OR_TYPE
    On syntactically invalid JSON (e.g., JS braced escape \\u{1E6E3}, bare NaN):
        immediately returns (None, "INVALID_NON_FINITE_OR_TYPE").
    """
    if not isinstance(raw_text, str):
        return None, "INVALID_NON_FINITE_OR_TYPE"

    eng = engine if engine is not None else get_default_nfc_engine()
    n = len(raw_text)
    pos = 0

    has_raw_dup = False
    has_nfc_collision = False
    has_surrogate = False
    has_non_finite_or_type = False

    def skip_ws() -> None:
        nonlocal pos
        while pos < n and raw_text[pos] in (" ", "\t", "\n", "\r"):
            pos += 1

    def parse_hex4() -> int:
        nonlocal pos
        if pos + 4 > n:
            raise _JsonSyntaxError("Truncated \\u escape")
        chunk = raw_text[pos : pos + 4]
        for ch in chunk:
            if not _is_hex_digit(ch):
                raise _JsonSyntaxError("Invalid hex digit in \\u escape")
        pos += 4
        return int(chunk, 16)

    def parse_string() -> tuple[str, bool]:
        nonlocal pos, has_surrogate
        if pos >= n or raw_text[pos] != '"':
            raise _JsonSyntaxError("Expected string opening quote")
        pos += 1
        chars: list[str] = []
        local_surrogate = False
        while pos < n:
            ch = raw_text[pos]
            if ch == '"':
                pos += 1
                return "".join(chars), local_surrogate
            cp = ord(ch)
            if cp < 0x20:
                raise _JsonSyntaxError("Unescaped control character in JSON string")
            if ch == "\\":
                pos += 1
                if pos >= n:
                    raise _JsonSyntaxError("Truncated escape sequence")
                esc = raw_text[pos]
                pos += 1
                if esc == '"':
                    chars.append('"')
                elif esc == "\\":
                    chars.append("\\")
                elif esc == "/":
                    chars.append("/")
                elif esc == "b":
                    chars.append("\b")
                elif esc == "f":
                    chars.append("\f")
                elif esc == "n":
                    chars.append("\n")
                elif esc == "r":
                    chars.append("\r")
                elif esc == "t":
                    chars.append("\t")
                elif esc == "u":
                    # RFC 8259 §7: strictly 4 hex digits; rejects JS \u{...} immediately
                    code = parse_hex4()
                    if 0xD800 <= code <= 0xDBFF:
                        # Pair adjacent valid UTF-16 surrogate escapes BEFORE lone-surrogate check
                        if pos + 6 <= n and raw_text[pos : pos + 2] == "\\u":
                            saved_pos = pos
                            pos += 2
                            try:
                                low = parse_hex4()
                            except _JsonSyntaxError:
                                # Syntax error in second \u escape must propagate!
                                raise
                            if 0xDC00 <= low <= 0xDFFF:
                                scalar = 0x10000 + ((code - 0xD800) << 10) + (low - 0xDC00)
                                chars.append(chr(scalar))
                            else:
                                # First is a lone high surrogate; rewind so second \u is parsed normally
                                pos = saved_pos
                                has_surrogate = True
                                local_surrogate = True
                                chars.append(chr(code))
                        else:
                            has_surrogate = True
                            local_surrogate = True
                            chars.append(chr(code))
                    elif 0xDC00 <= code <= 0xDFFF:
                        has_surrogate = True
                        local_surrogate = True
                        chars.append(chr(code))
                    else:
                        chars.append(chr(code))
                else:
                    raise _JsonSyntaxError(f"Invalid escape \\{esc}")
            else:
                if 0xD800 <= cp <= 0xDFFF:
                    has_surrogate = True
                    local_surrogate = True
                chars.append(ch)
                pos += 1
        raise _JsonSyntaxError("Unterminated JSON string")

    def parse_number() -> int | float:
        nonlocal pos, has_non_finite_or_type
        start = pos
        if pos < n and raw_text[pos] == "-":
            pos += 1
        if pos >= n:
            raise _JsonSyntaxError("Invalid number")
        if raw_text[pos] == "0":
            pos += 1
            if pos < n and "0" <= raw_text[pos] <= "9":
                raise _JsonSyntaxError("Leading zero in number")
        elif "1" <= raw_text[pos] <= "9":
            while pos < n and "0" <= raw_text[pos] <= "9":
                pos += 1
        else:
            raise _JsonSyntaxError("Invalid number start")

        is_decimal_or_exp = False
        if pos < n and raw_text[pos] == ".":
            is_decimal_or_exp = True
            pos += 1
            if pos >= n or not ("0" <= raw_text[pos] <= "9"):
                raise _JsonSyntaxError("Invalid fractional digits")
            while pos < n and "0" <= raw_text[pos] <= "9":
                pos += 1

        exp_idx = pos
        if pos < n and raw_text[pos] in ("e", "E"):
            is_decimal_or_exp = True
            pos += 1
            if pos < n and raw_text[pos] in ("+", "-"):
                pos += 1
            if pos >= n or not ("0" <= raw_text[pos] <= "9"):
                raise _JsonSyntaxError("Invalid exponent digits")
            while pos < n and "0" <= raw_text[pos] <= "9":
                pos += 1

        tok = raw_text[start:pos]
        if not is_decimal_or_exp:
            # Class (a) raw JSON integer token
            int_val = int(tok)
            f_val = _validate_binary64_int_exact(int_val)
            if f_val is None:
                has_non_finite_or_type = True
                return 0.0
            if int_val == 0:
                return 0
            return int_val if abs(f_val) < 1e21 else f_val
        else:
            # Class (b) raw JSON decimal or exponent token
            f_val = float(tok)
            if not math.isfinite(f_val):
                has_non_finite_or_type = True
                return 0.0
            if f_val == 0.0:
                mantissa = raw_text[start:exp_idx]
                if any("1" <= ch <= "9" for ch in mantissa):
                    # Nonzero-mantissa underflow to zero
                    has_non_finite_or_type = True
                    return 0.0
                return 0.0
            return f_val

    def parse_object() -> dict[str, Any]:
        nonlocal pos, has_raw_dup, has_nfc_collision
        pos += 1  # consume '{'
        skip_ws()
        obj: dict[str, Any] = {}
        seen_raw: set[str] = set()
        seen_nfc: set[str] = set()

        if pos < n and raw_text[pos] == "}":
            pos += 1
            return obj

        while True:
            skip_ws()
            if pos >= n or raw_text[pos] != '"':
                raise _JsonSyntaxError("Expected object key string")
            raw_key, key_has_surrogate = parse_string()
            skip_ws()
            if pos >= n or raw_text[pos] != ":":
                raise _JsonSyntaxError("Expected ':' after object key")
            pos += 1
            val = parse_value()

            is_new_raw = raw_key not in seen_raw
            if not is_new_raw:
                has_raw_dup = True
            else:
                seen_raw.add(raw_key)

            if not key_has_surrogate:
                nfc_key = eng.normalize(raw_key)
                if is_new_raw and nfc_key in seen_nfc:
                    has_nfc_collision = True
                seen_nfc.add(nfc_key)
                obj[nfc_key] = val
            else:
                obj[raw_key] = val

            skip_ws()
            if pos >= n:
                raise _JsonSyntaxError("Unterminated object")
            if raw_text[pos] == ",":
                pos += 1
                continue
            if raw_text[pos] == "}":
                pos += 1
                return obj
            raise _JsonSyntaxError("Expected ',' or '}' in object")

    def parse_array() -> list[Any]:
        nonlocal pos
        pos += 1  # consume '['
        skip_ws()
        arr: list[Any] = []
        if pos < n and raw_text[pos] == "]":
            pos += 1
            return arr
        while True:
            arr.append(parse_value())
            skip_ws()
            if pos >= n:
                raise _JsonSyntaxError("Unterminated array")
            if raw_text[pos] == ",":
                pos += 1
                continue
            if raw_text[pos] == "]":
                pos += 1
                return arr
            raise _JsonSyntaxError("Expected ',' or ']' in array")

    def parse_value() -> Any:
        nonlocal pos
        skip_ws()
        if pos >= n:
            raise _JsonSyntaxError("Unexpected EOF")
        ch = raw_text[pos]
        if ch == "{":
            return parse_object()
        if ch == "[":
            return parse_array()
        if ch == '"':
            s, _ = parse_string()
            return s
        if ch == "-" or ("0" <= ch <= "9"):
            return parse_number()
        if raw_text.startswith("true", pos):
            pos += 4
            return True
        if raw_text.startswith("false", pos):
            pos += 5
            return False
        if raw_text.startswith("null", pos):
            pos += 4
            return None
        raise _JsonSyntaxError(f"Unexpected token at index {pos}")

    try:
        root = parse_value()
        skip_ws()
        if pos != n:
            raise _JsonSyntaxError("Trailing characters after JSON root value")
    except _JsonSyntaxError:
        return None, "INVALID_NON_FINITE_OR_TYPE"

    # Resolve strict Phase-0 precedence (Steps 1 -> 4)
    if has_raw_dup:
        return None, "RAW_DUPLICATE_JSON_KEY"
    if has_nfc_collision:
        return None, "NORMALIZED_KEY_COLLISION"
    if has_surrogate:
        return None, "INVALID_UNICODE_SURROGATE"
    if has_non_finite_or_type:
        return None, "INVALID_NON_FINITE_OR_TYPE"
    if require_object_root and not isinstance(root, dict):
        return None, "INVALID_NON_FINITE_OR_TYPE"
    return root, None


def validate_in_memory_json_value(
    value: Any,
    *,
    engine: V3Nfc16Engine | None = None,
    require_object_root: bool = False,
) -> str | None:
    """Validate an in-memory Python value for Phase-0 Steps 2-4 (NFC key collision, surrogates, binary64/types)."""
    eng = engine if engine is not None else get_default_nfc_engine()
    has_nfc_collision = False
    has_surrogate = False
    has_non_finite_or_type = False
    active_ids: set[int] = set()

    def walk(val: Any) -> None:
        nonlocal has_nfc_collision, has_surrogate, has_non_finite_or_type
        if val is None or isinstance(val, bool):
            return
        if isinstance(val, int):
            if _validate_binary64_int_exact(val) is None:
                has_non_finite_or_type = True
            return
        if isinstance(val, float):
            if not math.isfinite(val):
                has_non_finite_or_type = True
            return
        if isinstance(val, str):
            if _has_lone_surrogate(val):
                has_surrogate = True
            return
        if isinstance(val, list):
            oid = id(val)
            if oid in active_ids:
                has_non_finite_or_type = True
                return
            active_ids.add(oid)
            try:
                for item in val:
                    walk(item)
            finally:
                active_ids.remove(oid)
            return
        if isinstance(val, dict):
            oid = id(val)
            if oid in active_ids:
                has_non_finite_or_type = True
                return
            active_ids.add(oid)
            try:
                seen_nfc: set[str] = set()
                for k, v in val.items():
                    if not isinstance(k, str):
                        has_non_finite_or_type = True
                    elif _has_lone_surrogate(k):
                        has_surrogate = True
                    else:
                        nk = eng.normalize(k)
                        if nk in seen_nfc:
                            has_nfc_collision = True
                        else:
                            seen_nfc.add(nk)
                    walk(v)
            finally:
                active_ids.remove(oid)
            return
        has_non_finite_or_type = True

    walk(value)
    if has_nfc_collision:
        return "NORMALIZED_KEY_COLLISION"
    if has_surrogate:
        return "INVALID_UNICODE_SURROGATE"
    if has_non_finite_or_type:
        return "INVALID_NON_FINITE_OR_TYPE"
    if require_object_root and not isinstance(value, dict):
        return "INVALID_NON_FINITE_OR_TYPE"
    return None


# ---------------------------------------------------------------------------
# V3-CANON-JSON-1.0 Canonical Serializer (§6.1)
# ---------------------------------------------------------------------------


def format_v3_canon_number(value: int | float) -> str:
    """Format finite binary64 number per V3-CANON-JSON-1.0 §6.1(3) (3-case rules)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"Expected finite JSON number, got {type(value).__name__}")
    if isinstance(value, int):
        f = _validate_binary64_int_exact(value)
        if f is None:
            raise ValueError(f"Python int not exactly representable in binary64: {value}")
    else:
        f = float(value)
        if not math.isfinite(f):
            raise ValueError(f"Non-finite float rejected: {value!r}")

    # Case 1: Zero (-0.0 or +0.0 -> "0")
    if f == 0.0:
        return "0"

    # Case 2: Exact binary64 integer with 1 <= |x| < 1e21
    if f.is_integer() and abs(f) < 1e21:
        return str(int(f))

    # Case 3: Non-integer OR |x| >= 1e21 (ECMA-262 §6.1.6.1.20 shortest round-trip)
    sign = "-" if f < 0 else ""
    r = repr(abs(f))
    if "e" in r or "E" in r:
        mant, exp_str = r.lower().split("e", 1)
        exp = int(exp_str)
    else:
        mant, exp = r, 0

    if "." in mant:
        int_part, frac_part = mant.split(".", 1)
        raw_digits = int_part + frac_part
        n = len(int_part) + exp
    else:
        raw_digits = mant
        n = len(mant) + exp

    # Strip leading zeros, adjusting n
    lead = 0
    while lead < len(raw_digits) and raw_digits[lead] == "0":
        lead += 1
    s = raw_digits[lead:].rstrip("0")
    n -= lead
    k = len(s)

    is_int = f.is_integer()
    if not is_int and 0 < n < k:
        return f"{sign}{s[:n]}.{s[n:]}"
    if not is_int and -6 < n <= 0:
        return f"{sign}0.{'0' * (-n)}{s}"

    sig = s if k == 1 else f"{s[0]}.{s[1:]}"
    e_val = n - 1
    e_sign = "+" if e_val >= 0 else "-"
    return f"{sign}{sig}e{e_sign}{abs(e_val)}"


def _escape_v3_canon_string(text: str, eng: V3Nfc16Engine) -> str:
    norm = eng.normalize(text)
    out: list[str] = ['"']
    for ch in norm:
        cp = ord(ch)
        if ch == '"':
            out.append('\\"')
        elif ch == "\\":
            out.append("\\\\")
        elif cp == 0x08:
            out.append("\\b")
        elif cp == 0x0C:
            out.append("\\f")
        elif cp == 0x0A:
            out.append("\\n")
        elif cp == 0x0D:
            out.append("\\r")
        elif cp == 0x09:
            out.append("\\t")
        elif cp < 0x20:
            out.append(f"\\u{cp:04x}")
        else:
            out.append(ch)
    out.append('"')
    return "".join(out)


def serialize_v3_canon_json(
    value: Any, *, engine: V3Nfc16Engine | None = None
) -> str:
    """Serialize any Phase-0-valid JSON value per V3-CANON-JSON-1.0 (with trailing LF)."""
    eng = engine if engine is not None else get_default_nfc_engine()
    err = validate_in_memory_json_value(value, engine=eng, require_object_root=False)
    if err is not None:
        raise ValueError(f"Cannot canonicalize Phase-0-invalid value: {err}")

    def _emit(val: Any, depth: int) -> str:
        if val is None:
            return "null"
        if isinstance(val, bool):
            return "true" if val else "false"
        if isinstance(val, (int, float)):
            return format_v3_canon_number(val)
        if isinstance(val, str):
            return _escape_v3_canon_string(val, eng)
        if isinstance(val, list):
            if not val:
                return "[]"
            inner_indent = " " * (2 * (depth + 1))
            outer_indent = " " * (2 * depth)
            items = [f"{inner_indent}{_emit(item, depth + 1)}" for item in val]
            return "[\n" + ",\n".join(items) + f"\n{outer_indent}]"
        if isinstance(val, dict):
            if not val:
                return "{}"
            norm_entries: list[tuple[str, Any]] = []
            for k, v in val.items():
                norm_entries.append((eng.normalize(k), v))
            # UTF-16 code-unit order (§6.1(4))
            norm_entries.sort(key=lambda kv: kv[0].encode("utf-16-be"))
            inner_indent = " " * (2 * (depth + 1))
            outer_indent = " " * (2 * depth)
            lines = [
                f"{inner_indent}{_escape_v3_canon_string(nk, eng)}: {_emit(v, depth + 1)}"
                for nk, v in norm_entries
            ]
            return "{\n" + ",\n".join(lines) + f"\n{outer_indent}}}"
        raise ValueError(f"Unsupported type for V3-CANON-JSON-1.0: {type(val).__name__}")

    return _emit(value, 0) + "\n"


def compute_v3_asset_preimage_sha256(
    asset: Mapping[str, Any], *, engine: V3Nfc16Engine | None = None
) -> str:
    """Compute SHA-256 of the V3-CANON-JSON-1.0 preimage with top-level projection_payload_sha256 omitted."""
    eng = engine if engine is not None else get_default_nfc_engine()
    preimage: dict[str, Any] = {}
    for k, v in asset.items():
        if eng.normalize(k) == "projection_payload_sha256":
            continue
        preimage[k] = v
    raw = serialize_v3_canon_json(preimage, engine=eng).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


# ---------------------------------------------------------------------------
# Normative Value-Based Structural Equality & Set Helpers (§2.6.0)
# ---------------------------------------------------------------------------


def _json_kind(val: Any) -> str:
    if val is None:
        return "null"
    if isinstance(val, bool):
        return "boolean"
    if isinstance(val, int):
        if _validate_binary64_int_exact(val) is None:
            raise ValueError(f"Non-binary64 integer unsupported: {val}")
        return "number"
    if isinstance(val, float):
        if not math.isfinite(val):
            raise ValueError(f"Non-finite float unsupported: {val!r}")
        return "number"
    if isinstance(val, str):
        if _has_lone_surrogate(val):
            raise ValueError("Lone UTF-16 surrogate unsupported")
        return "string"
    if isinstance(val, list):
        return "array"
    if isinstance(val, dict):
        return "plain_object"
    raise TypeError(f"Unsupported JSON value kind: {type(val).__name__}")


def _nfc_dict_map(obj: dict[str, Any], eng: V3Nfc16Engine) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for k, v in obj.items():
        if not isinstance(k, str) or _has_lone_surrogate(k):
            raise ValueError("Invalid object key")
        nk = eng.normalize(k)
        if nk in out:
            raise ValueError(f"Normalized key collision on {nk!r}")
        out[nk] = v
    return out


def v3_structurally_equal(
    a: Any, b: Any, *, engine: V3Nfc16Engine | None = None
) -> bool:
    """Recursive typed JSON structural equality with V3-NFC-16.0.0 string semantics (§2.6.0)."""
    eng = engine if engine is not None else get_default_nfc_engine()
    ka = _json_kind(a)
    kb = _json_kind(b)
    if ka != kb:
        return False
    if ka == "null":
        return True
    if ka == "boolean":
        return a is b
    if ka == "number":
        return float(a) == float(b)
    if ka == "string":
        return eng.normalize(a) == eng.normalize(b)
    if ka == "array":
        if len(a) != len(b):
            return False
        return all(v3_structurally_equal(x, y, engine=eng) for x, y in zip(a, b))
    if ka == "plain_object":
        ma = _nfc_dict_map(a, eng)
        mb = _nfc_dict_map(b, eng)
        if len(ma) != len(mb):
            return False
        for k, va in ma.items():
            if k not in mb:
                return False
            if not v3_structurally_equal(va, mb[k], engine=eng):
                return False
        return True
    raise AssertionError("Unreachable JSON kind")


def v3_normalized_string_set_equals(
    actual_arr: Sequence[str],
    expected_arr: Sequence[str],
    *,
    engine: V3Nfc16Engine | None = None,
) -> bool:
    """Explicit V3-NFC-16.0.0 normalized string-set equality (§2.6.0(5))."""
    eng = engine if engine is not None else get_default_nfc_engine()
    sa: set[str] = set()
    for item in actual_arr:
        if not isinstance(item, str) or _has_lone_surrogate(item):
            raise ValueError("Non-string or lone surrogate in string array")
        sa.add(eng.normalize(item))
    sb: set[str] = set()
    for item in expected_arr:
        if not isinstance(item, str) or _has_lone_surrogate(item):
            raise ValueError("Non-string or lone surrogate in string array")
        sb.add(eng.normalize(item))
    return len(sa) == len(sb) and all(s in sb for s in sa)


def v3_is_strictly_ascii_sorted_unique(
    arr: Sequence[str], *, engine: V3Nfc16Engine | None = None
) -> bool:
    """Check strict ascending UTF-16 code-unit order & uniqueness after V3-NFC-16.0.0 (§2.6.0(6))."""
    eng = engine if engine is not None else get_default_nfc_engine()
    normed: list[bytes] = []
    for item in arr:
        if not isinstance(item, str) or _has_lone_surrogate(item):
            raise ValueError("Non-string or lone surrogate in string array")
        normed.append(eng.normalize(item).encode("utf-16-be"))
    for i in range(len(normed) - 1):
        if not (normed[i] < normed[i + 1]):
            return False
    return True


# ---------------------------------------------------------------------------
# Authoritative Dual-Embodiment Reference Projection (§1.2, §2.1-§4.3)
# ---------------------------------------------------------------------------

_CHARTER_BY_PROVENANCE: dict[str, list[str]] = {
    "PATENT_EXPLICIT_VALUE": ["PUBLISHED HYPOTHESIS"],
    "DERIVED_FROM_PATENT": ["PUBLISHED HYPOTHESIS"],
    "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED": ["WHAT-IF PARAMETER"],
    "MODELING_ASSUMPTION": ["WHAT-IF PARAMETER"],
    "PATENT_OMITTED_UNKNOWN": ["UNVERIFIED NUMERICAL OUTPUT", "WHAT-IF PARAMETER"],
}

_MISSING_INFO_STATUS_BY_SYMBOL: dict[str, str] = {
    "V": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
    "P": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
    "N": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
    "T1": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
    "Q": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
    "S": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
    "S1": "DERIVED_FROM_PATENT_NOMINALS",
    "T": "DERIVED_FROM_PATENT_NOMINALS",
    "T2": "UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE",
    "M": "DERIVED_ASSUMES_UNTAPERED_PROFILE",
    "O": "MODELING_ASSUMPTION_UNBOUNDED",
    "W_gnd": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
    "U": "MODELING_ASSUMPTION_UNBOUNDED",
    "W_base": "MODELING_ASSUMPTION_UNBOUNDED",
    "epsilon_r": "UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE",
    "r_tip": "OMITTED_IN_PATENT_UNKNOWN",
    "tan_delta": "OMITTED_IN_PATENT_UNKNOWN",
    "D_enclosure": "OMITTED_IN_PATENT_UNKNOWN",
    "wiring_geometry": "OMITTED_IN_PATENT_UNKNOWN",
}

_COMMON_DISPLAY_VALUE_BY_SYMBOL: dict[str, str] = {
    "V": "25000 V (+25 kVDC patent nominal; supply up to +40 kVDC)",
    "P": "6.35 mm (0.25 in patent nominal)",
    "N": "6.35 mm (0.25 in patent nominal)",
    "T1": "1.27 mm (0.05 in patent nominal)",
    "Q": "101.6 mm (4.0 in patent nominal)",
    "S": "6.35 mm (0.25 in patent nominal)",
    "S1": "12.7 mm (0.50 in derived S + P)",
    "T": "13.97 mm (0.55 in derived S1 + T1)",
    "T2": "0.25 mm (external copper-tape thickness estimate)",
    "M": "1.27 mm (derived M = T1, untapered rectangular assumption)",
    "O": "0 m (centered baseline modeling assumption)",
    "W_gnd": "50.8 mm (2.0 in initial copper tape patent nominal)",
    "U": "25 mm (enclosure clearance modeling assumption)",
    "r_tip": "UNKNOWN / OMITTED IN PATENT",
    "tan_delta": "UNKNOWN / OMITTED IN PATENT",
    "D_enclosure": "UNKNOWN / OMITTED IN PATENT",
    "wiring_geometry": "UNKNOWN / OMITTED IN PATENT",
}

_EMBODIMENT_DISPLAY_VALUE_OVERRIDES: dict[str, dict[str, str]] = {
    EMBODIMENT_FIG21: {
        "W_base": "57.15 mm (2.25 in; 9-blade FIG. 21 span override)",
        "epsilon_r": "3.8 (generic HV potting epoxy external estimate)",
    },
    EMBODIMENT_FIGS48: {
        "W_base": "30 mm (single-stage FIGS. 4-8 schematic modeling assumption)",
        "epsilon_r": "1 (vacuum schematic baseline override)",
    },
}

_OVERRIDE_REASONS: dict[tuple[str, str], str] = {
    (EMBODIMENT_FIG21, "W_base"): (
        "9-blade FIG. 21 span (9 x 0.25 in = 57.15 mm) overrides "
        "single-stage schematic 0.03 m assumption"
    ),
    (EMBODIMENT_FIGS48, "epsilon_r"): (
        "Single-stage FIGS. 4-8 schematic uses vacuum baseline (1) "
        "overriding FIG. 21 epoxy estimate (3.8)"
    ),
}

_D_ENCLOSURE_SURROGATE_DISCLOSURE: dict[str, Any] = {
    "note": (
        "Frozen exodus_patent_geometry.py assigns a 0.025 m default enclosure margin "
        "surrogate solely for domain construction; exact physical ITO-lined box dimensions "
        "and stand clearances are omitted in US11511891B2."
    ),
    "surrogate_scope": "NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC",
    "surrogate_value_si": 0.025,
    "units": "m",
}

_PLANNER_CATEGORIES: list[dict[str, Any]] = [
    {
        "category_id": "geometry",
        "category_label": "Geometry",
        "linked_control_ids": ["NC-DUMMY", "NC-FLIP"],
        "linked_symbols": [
            "M",
            "N",
            "O",
            "P",
            "Q",
            "S",
            "S1",
            "T",
            "T1",
            "W_base",
            "W_gnd",
            "r_tip",
        ],
        "missing_input_and_safety_boundary": (
            "r_tip strictly null (UNKNOWN / OMITTED IN PATENT); "
            "zero machining tolerances or CAD/STEP fabrication drawings."
        ),
        "recorded_scope_summary": (
            "Patent/figure reference, nominal SI dimensions, derived relations (S1, T, M), "
            "blade count (num_blades), explicit tolerance omissions, and uncertain/omitted geometry."
        ),
    },
    {
        "category_id": "electrode_assembly",
        "category_label": "Electrode assembly",
        "linked_control_ids": ["NC-DUMMY", "NC-POL"],
        "linked_symbols": ["N", "P", "Q", "T1", "T2", "W_base", "W_gnd", "r_tip"],
        "missing_input_and_safety_boundary": (
            "Copper-tape thickness T2 flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED "
            "(WHAT-IF PARAMETER); no assembly sequence or fabrication recipe."
        ),
        "recorded_scope_summary": (
            "Conductor roles (proximal tips 100a, distal base 101a, ground 102a), "
            "embodiment blade count (9 in FIG. 21; 1 in FIGS. 4-8), and unspecified finish, "
            "mounts, and connections."
        ),
    },
    {
        "category_id": "dielectric",
        "category_label": "Dielectric",
        "linked_control_ids": ["NC-DUMMY", "NC-POL"],
        "linked_symbols": ["epsilon_r", "tan_delta"],
        "missing_input_and_safety_boundary": (
            "tan_delta strictly null; epsilon_r flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED "
            "(WHAT-IF PARAMETER); zero epoxy mixing, potting, or curing instructions."
        ),
        "recorded_scope_summary": (
            "Cited potting medium ('high voltage epoxy' in FIG. 21; vacuum schematic in "
            "FIGS. 4-8), external permittivity estimate (epsilon_r), and omitted loss tangent, "
            "conductivity, and breakdown properties."
        ),
    },
    {
        "category_id": "electrical_input",
        "category_label": "Electrical input",
        "linked_control_ids": ["NC-ISO", "NC-POL"],
        "linked_symbols": ["V", "wiring_geometry"],
        "missing_input_and_safety_boundary": (
            "Patent nominal +25 kV is PUBLISHED HYPOTHESIS claim, not calibrated test telemetry; "
            "zero HV supply hookup or energization procedures."
        ),
        "recorded_scope_summary": (
            "Cited nominal DC test potential (V = 25000 V; supply up to +40 kVDC) and omitted "
            "ripple, ramp rate, polarity dwell, and leakage current limits."
        ),
    },
    {
        "category_id": "environment",
        "category_label": "Environment",
        "linked_control_ids": ["NC-VAC", "NC-WALL"],
        "linked_symbols": ["D_enclosure", "U"],
        "missing_input_and_safety_boundary": (
            "D_enclosure strictly null (UNKNOWN / OMITTED IN PATENT; 0.025 m modeling surrogate "
            "strictly segregated); U flagged MODELING_ASSUMPTION; zero vacuum-chamber fabrication plans."
        ),
        "recorded_scope_summary": (
            "Atmospheric air versus high-vacuum regime distinction, grounded conductive "
            "ITO/chamber walls, clearances, and ground paths."
        ),
    },
    {
        "category_id": "instrumentation",
        "category_label": "Instrumentation",
        "linked_control_ids": [
            "NC-DUMMY",
            "NC-FLIP",
            "NC-ISO",
            "NC-POL",
            "NC-VAC",
            "NC-WALL",
        ],
        "linked_symbols": [],
        "missing_input_and_safety_boundary": (
            "Peer-reviewed literature benchmarks tagged EXPERIMENTAL MEASUREMENT; "
            "apparatus-specific calibration remains PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED."
        ),
        "recorded_scope_summary": (
            "Required observable types (balance force µN, leakage current µA, pressure Torr/Pa, "
            "temperature), combined uncertainty ± sigma_F requirement, and peer-reviewed benchmark "
            "(Tajmar & Schreiber 2020 ±0.3 mg ≈ ±3 µN under studied configurations)."
        ),
    },
    {
        "category_id": "confounders",
        "category_label": "Confounders",
        "linked_control_ids": [
            "NC-DUMMY",
            "NC-FLIP",
            "NC-ISO",
            "NC-POL",
            "NC-VAC",
            "NC-WALL",
        ],
        "linked_symbols": ["D_enclosure", "r_tip", "tan_delta", "wiring_geometry"],
        "missing_input_and_safety_boundary": (
            "Preserves non-unique inference qualification on every control and frozen V2 §5 "
            "NC-WALL caveats (§4.1-§4.2)."
        ),
        "recorded_scope_summary": (
            "All four competing ordinary mechanisms (H2-ION, H2-WIRE, H2-WALL, H2-DRIFT) "
            "mapped to all six null controls (NC-VAC through NC-ISO)."
        ),
    },
    {
        "category_id": "evidence_grade",
        "category_label": "Evidence grade",
        "linked_control_ids": [
            "NC-DUMMY",
            "NC-FLIP",
            "NC-ISO",
            "NC-POL",
            "NC-VAC",
            "NC-WALL",
        ],
        "linked_symbols": [
            "D_enclosure",
            "M",
            "N",
            "O",
            "P",
            "Q",
            "S",
            "S1",
            "T",
            "T1",
            "T2",
            "U",
            "V",
            "W_base",
            "W_gnd",
            "epsilon_r",
            "r_tip",
            "tan_delta",
            "wiring_geometry",
        ],
        "missing_input_and_safety_boundary": (
            "Distinguishes established models, patent hypotheses, external estimates/assumptions, "
            "literature measurements, omitted unknowns, and unexecuted future observations."
        ),
        "recorded_scope_summary": (
            "Canonical 5-category Scientific Charter epistemic labels, 5-category parameter "
            "provenance taxonomy, and qualitative fail-closed governance statuses."
        ),
    },
    {
        "category_id": "safety",
        "category_label": "Safety",
        "linked_control_ids": ["NC-ISO", "NC-POL", "NC-VAC"],
        "linked_symbols": ["V", "wiring_geometry"],
        "missing_input_and_safety_boundary": (
            "Explicitly requires independent qualified HV, electrical, mechanical, and "
            "institutional laboratory safety review; zero safety certification claims."
        ),
        "recorded_scope_summary": (
            "Mandatory non-removable high-voltage and experimental-laboratory safety review "
            "disclaimer across all views and exports."
        ),
    },
]

_NULL_CONTROL_REQUIREMENTS: list[dict[str, Any]] = [
    {
        "case_specific_2d_model_caveat": None,
        "control_id": "NC-VAC",
        "control_name": "Vacuum Pressure Sweep",
        "h0_prediction": (
            "F_propellantless = 0 µN; atmospheric corona/ion-wind artifacts vanish as gas "
            "density drops ~7.9 orders of magnitude from 760 Torr to < 1e-5 Torr; residual "
            "wall or lead forces persist if unshielded."
        ),
        "h1_prediction": (
            "Purported vacuum electrostatic effect should persist at < 1e-5 Torr (exact "
            "pressure dependence is not derived in US11511891B2)."
        ),
        "h2_confounder_signature": (
            "Corona ion wind (H2-ION, strictly atmospheric collisional regime only; never "
            "extrapolated into vacuum via mu ~ 1/P) and air convection collapse sharply below "
            "Paschen/rarefied transition; transient outgassing jets may spike during pumpdown (H2-DRIFT)."
        ),
        "linked_missing_parameters": ["r_tip", "tan_delta"],
        "non_unique_inference_qualification": (
            "Signal collapse from 760 Torr to < 1e-5 Torr is consistent with, not uniquely "
            "diagnostic of, atmospheric ion wind (H2-ION) and gas convection; persistence in "
            "high vacuum does not eliminate chamber image charges (H2-WALL), HV cable forces "
            "(H2-WIRE), thermal radiation recoil, or outgassing bursts (H2-DRIFT)."
        ),
        "observable_and_units": (
            "Balance force F_x(P) ± sigma_F (µN), leakage current I(P) (µA), pressure P (Torr / Pa)"
        ),
        "pre_test_evidence_requirement": (
            "Calibrated pressure gauge trace, simultaneous HV leakage current log I(P), "
            "and stabilized baseline drift characterization in vacuum."
        ),
        "primary_confounders": ["H2-DRIFT", "H2-ION"],
        "required_co_controls": ["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-WALL"],
        "uncertainty_requirement": (
            "Any residual vacuum signal or pressure-sweep delta must exceed full combined "
            "experimental measurement uncertainty ± sigma_F after pumpdown outgassing stabilization."
        ),
        "unresolved_question": (
            "Does any statistically significant force persist below 1e-5 Torr once gas "
            "collisions are suppressed and leakage current is bounded?"
        ),
    },
    {
        "case_specific_2d_model_caveat": None,
        "control_id": "NC-POL",
        "control_name": "Voltage Polarity Inversion",
        "h0_prediction": (
            "Pure Maxwell electrostatic traction is strictly even in voltage "
            "(F ~ V^2, Delta_F = 0 µN); 0 V baseline yields 0 µN."
        ),
        "h1_prediction": (
            "US11511891B2 Eq. (11) scales with E^2 ~ V^2 (even in V, Delta_F = 0 µN); "
            "polarity-odd net shifts contradict pure E^2 scaling."
        ),
        "h2_confounder_signature": (
            "Unipolar corona onset asymmetry (H2-ION), trapped dielectric space charge "
            "(H2-DRIFT), and DC Lorentz wire force F ~ I x B (H2-WIRE) shift magnitude or "
            "sign under polarity inversion."
        ),
        "linked_missing_parameters": ["r_tip", "tan_delta"],
        "non_unique_inference_qualification": (
            "Polarity-odd shifts are consistent with, not uniquely diagnostic of, asymmetric "
            "corona onset (H2-ION), DC wire Lorentz force (H2-WIRE), or trapped dielectric "
            "charge (H2-DRIFT); polarity-even scaling (F ~ V^2) is shared by conventional H0 "
            "wall/lead attraction and H1, so evenness alone is never uniquely diagnostic of H1."
        ),
        "observable_and_units": (
            "Polarity asymmetry Delta_F = F(+V) - F(-V) ± sigma_DeltaF (µN), 0 V null, F(V) vs V^2 fit"
        ),
        "pre_test_evidence_requirement": (
            "Symmetric bipolar HV calibration log, dielectric discharge relaxation schedule, "
            "and 0 V zero-drift baseline runs."
        ),
        "primary_confounders": ["H2-DRIFT", "H2-ION", "H2-WIRE"],
        "required_co_controls": ["NC-DUMMY", "NC-ISO", "NC-VAC", "NC-WALL"],
        "uncertainty_requirement": (
            "Requires matched |+V| = |-V| supply stability, full dielectric discharge rest "
            "periods, and statistical significance exceeding combined uncertainty ± sigma_DeltaF."
        ),
        "unresolved_question": (
            "Is any observed force strictly even in V with zero trapped-charge hysteresis "
            "across alternating polarity cycles?"
        ),
    },
    {
        "case_specific_2d_model_caveat": None,
        "control_id": "NC-FLIP",
        "control_name": "180° Physical Orientation Flip",
        "h0_prediction": (
            "Zero true device-fixed thrust (F_device = 0 µN); lab-fixed environmental drifts "
            "remain invariant under DUT reversal."
        ),
        "h1_prediction": (
            "Genuine device-fixed force must invert cleanly in lab coordinates: "
            "F_lab(180°) = -F_lab(0°)."
        ),
        "h2_confounder_signature": (
            "Thermal room gradients, floor tilt, pump vibration, and fixed feedthrough drag "
            "do not invert cleanly; off-center wall asymmetry changes if DUT position shifts."
        ),
        "linked_missing_parameters": ["D_enclosure", "wiring_geometry"],
        "non_unique_inference_qualification": (
            "Clean sign inversion F_lab(180°) = -F_lab(0°) is a necessary but not sufficient "
            "condition for a device-fixed force; off-center wall asymmetry (H2-WALL), "
            "device-attached cable stiffness (H2-WIRE), or directional thermal outgassing "
            "(H2-DRIFT) can rotate partially or fully with the test article, so NC-FLIP alone "
            "is not uniquely diagnostic."
        ),
        "observable_and_units": "Lab-frame force F_lab(0°) vs F_lab(180°) ± sigma_F (µN)",
        "pre_test_evidence_requirement": (
            "Verified symmetric mounting fixture preserving center-of-mass and wall clearances "
            "at both 0° and 180° orientations."
        ),
        "primary_confounders": ["H2-DRIFT", "H2-WALL"],
        "required_co_controls": ["NC-DUMMY", "NC-ISO", "NC-VAC", "NC-WALL"],
        "uncertainty_requirement": (
            "Requires identical center-of-mass, cable routing, and wall clearances before and "
            "after 180° rotation, evaluated against combined uncertainty ± sigma_F."
        ),
        "unresolved_question": (
            "Does any candidate force invert cleanly in lab coordinates without shifting "
            "chamber-wall or cable geometry?"
        ),
    },
    {
        "case_specific_2d_model_caveat": (
            "Qualification-preserving synthesis anchored to frozen V2 §5 (L170) and V2 DOM gate "
            "(tests/test_v2_browser_smoke.py L1144, L1709-1711): any modeled 2D N/m wall-clearance "
            "trend (including the separate accepted P1/V2 2D asymmetric_hv_80mm_bench n = 101 "
            "benchmark) is a case-specific 2D numerical trend, NOT a universal monotonicity theorem "
            "across arbitrary 3D geometries, does NOT establish universal monotonicity, and is "
            "NEVER equated with 3D µN balance measurements."
        ),
        "control_id": "NC-WALL",
        "control_name": "Chamber Wall Clearance Sweep",
        "h0_prediction": (
            "In the distant-wall limit (d_wall -> infinity), external electrostatic wall coupling "
            "vanishes (F_wall -> 0 µN). Separate 2D P1 benchmark analogue is strictly case-specific "
            "and never equated to 3D µN balance measurements."
        ),
        "h1_prediction": (
            "Internal-only claimed thrust should remain invariant within combined experimental "
            "uncertainty ± sigma_F once grounded walls are far enough away that external field "
            "coupling is negligible."
        ),
        "h2_confounder_signature": (
            "Qualification-preserving synthesis of frozen V2 §5 (L170) & "
            "explorer/v2_force_story_data.js (L2165): a measured reduction in µN balance force "
            "as grounded chamber walls move farther away — after controlling radiative thermal "
            "view factors, vacuum pumping conductance, stray magnetic shielding, and cable routing "
            "and exceeding combined measurement uncertainty ± sigma_F — is consistent with, not "
            "uniquely diagnostic of, Boundary A <-> B capacitive image-charge coupling."
        ),
        "linked_missing_parameters": ["D_enclosure"],
        "non_unique_inference_qualification": (
            "Moving grounded walls can simultaneously alter radiative thermal view factors, "
            "vacuum pumping conductance, stray magnetic shielding, and feedthrough geometry; "
            "observed force reduction is consistent with, not uniquely diagnostic of, H2-WALL "
            "image-charge coupling and must be combined with NC-DUMMY and NC-ISO and full "
            "uncertainty propagation before attributing the mechanism."
        ),
        "observable_and_units": (
            "Measured balance force F_x(d_wall) ± sigma_F (µN) vs grounded enclosure clearance "
            "d_wall (m) (strictly separate from 2D N/m benchmark analogue)"
        ),
        "pre_test_evidence_requirement": (
            "Calibrated enclosure-clearance metrology, simultaneous thermal/pumping/magnetic "
            "shielding controls, and companion NC-DUMMY and NC-ISO measurements."
        ),
        "primary_confounders": ["H2-WALL"],
        "required_co_controls": ["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-VAC"],
        "uncertainty_requirement": (
            "Any wall-clearance force dependence must exceed full combined experimental "
            "measurement uncertainty ± sigma_F with thermal view factors, pumping conductance, "
            "stray magnetic shielding, and cable routing controlled."
        ),
        "unresolved_question": (
            "Does observed force vary with grounded-enclosure clearance beyond ± sigma_F once "
            "thermal, pumping, magnetic, and routing confounders are controlled?"
        ),
    },
    {
        "case_specific_2d_model_caveat": None,
        "control_id": "NC-DUMMY",
        "control_name": "Symmetrical Zero-Asymmetry Dummy Load Control",
        "h0_prediction": (
            "Both symmetric dummy and isolated asymmetric DUT produce zero propellantless thrust; "
            "any shared residual reflects common thermal, wire, or EMI systematics."
        ),
        "h1_prediction": (
            "Symmetric dummy has E_1^2 A_1 = E_2^2 A_2 -> F_H1_dummy = 0 µN, whereas asymmetric "
            "DUT should depart above combined uncertainty ± sigma_DeltaF."
        ),
        "h2_confounder_signature": (
            "Nonzero force on a symmetric dummy exposes Joule heating, thermal "
            "convection/outgassing, HV lead pull, or balance EMI pickup (H2-DRIFT / H2-WIRE)."
        ),
        "linked_missing_parameters": ["tan_delta", "wiring_geometry"],
        "non_unique_inference_qualification": (
            "Nonzero force on a symmetric dummy is consistent with, not uniquely diagnostic of, "
            "shared thermal, wire, or EMI artifacts; conversely, F_asym != F_dummy can still "
            "arise from geometry-dependent wall coupling (H2-WALL) or sharp-tip corona (H2-ION), "
            "so NC-DUMMY alone is not uniquely diagnostic of H1."
        ),
        "observable_and_units": (
            "Differential force F_asym - F_dummy ± sigma_DeltaF (µN) at matched mass, voltage, "
            "power dissipation, and capacitance"
        ),
        "pre_test_evidence_requirement": (
            "Calibrated mass, capacitance, thermal-dissipation, and surface-area parity between "
            "asymmetric DUT and symmetric dummy article."
        ),
        "primary_confounders": ["H2-DRIFT", "H2-WIRE"],
        "required_co_controls": ["NC-FLIP", "NC-ISO", "NC-VAC", "NC-WALL"],
        "uncertainty_requirement": (
            "Dummy must match spatial heat dissipation, total HV capacitance, and surface area; "
            "differential F_asym - F_dummy must exceed combined uncertainty ± sigma_DeltaF."
        ),
        "unresolved_question": (
            "Does any asymmetric DUT signal exceed a thermally and electrically matched symmetric "
            "dummy control beyond ± sigma_DeltaF?"
        ),
    },
    {
        "case_specific_2d_model_caveat": None,
        "control_id": "NC-ISO",
        "control_name": "Self-Contained Battery & Wireless Telemetry Isolation",
        "h0_prediction": (
            "Eliminates external wire Lorentz/electrostatic forces crossing Boundary A; isolated "
            "DUT net force equals remaining chamber, radiation, or outgassing coupling only."
        ),
        "h1_prediction": (
            "True propellantless thrust must persist without external HV or power leads crossing "
            "Boundary A."
        ),
        "h2_confounder_signature": (
            "Force disappearance when external HV feedthroughs are removed exposes lead-wire "
            "Lorentz, electrostatic, or mechanical stiffness artifacts (H2-WIRE)."
        ),
        "linked_missing_parameters": ["wiring_geometry"],
        "non_unique_inference_qualification": (
            "Force disappearance upon lead removal is consistent with, not uniquely diagnostic of, "
            "H2-WIRE feedthrough artifacts; persistence under self-contained battery/wireless "
            "isolation does not eliminate chamber-wall image coupling (H2-WALL), thermal "
            "radiation, or on-board battery thermal drift (H2-DRIFT), so NC-ISO alone is not "
            "uniquely diagnostic."
        ),
        "observable_and_units": (
            "Isolated balance force F_isolated ± sigma_F (µN) with zero external HV/power leads "
            "crossing Boundary A"
        ),
        "pre_test_evidence_requirement": (
            "Optical/RF telemetry link verification, on-board thermal monitoring, and recalibrated "
            "balance sensitivity under added mass."
        ),
        "primary_confounders": ["H2-WIRE"],
        "required_co_controls": ["NC-DUMMY", "NC-FLIP", "NC-VAC", "NC-WALL"],
        "uncertainty_requirement": (
            "Must account for added on-board mass (reduced balance sensitivity), internal battery "
            "heat dissipation, and full combined uncertainty ± sigma_F."
        ),
        "unresolved_question": (
            "Does any candidate signal survive complete removal of external HV/power leads "
            "crossing Boundary A beyond ± sigma_F?"
        ),
    },
]

_RESEARCH_READINESS_CHECKLIST: list[dict[str, Any]] = [
    {
        "blocks_experimental_interpretation": False,
        "charter_category": "ESTABLISHED MODEL",
        "evidence_realm": "THEORETICAL_PREDICTION_ESTABLISHED_MODEL",
        "item_id": "RR-01",
        "linked_control_ids": ["NC-POL", "NC-WALL"],
        "linked_symbols": ["V"],
        "readiness_status": "REFERENCE_ONLY_NOT_DUT_MEASUREMENT",
        "summary": (
            "Accepted P0/P1 Maxwell stress accounting establishes closed-system momentum "
            "conservation (1D N and 2D N/m benchmarks strictly segregated from 3D apparatus)."
        ),
        "title": "Conventional Electrostatics Conservation Law (H0)",
    },
    {
        "blocks_experimental_interpretation": True,
        "charter_category": "UNVERIFIED NUMERICAL OUTPUT",
        "evidence_realm": "SCOPED_NUMERICAL_BASELINE_UNRESOLVED",
        "item_id": "RR-02",
        "linked_control_ids": ["NC-WALL"],
        "linked_symbols": ["D_enclosure", "U", "W_base", "epsilon_r"],
        "readiness_status": "BLOCKED_BY_UNRESOLVED_COMPUTATIONAL_UNCERTAINTY",
        "summary": (
            "Merged P2 R18 computational baseline remains NOT RESOLVED with null combined "
            "RSS/linear uncertainty totals; computational outputs are excluded from Explorer V3."
        ),
        "title": "Scoped P2 Computational Resolution Status",
    },
    {
        "blocks_experimental_interpretation": True,
        "charter_category": "PUBLISHED HYPOTHESIS",
        "evidence_realm": "PUBLISHED_PATENT_HYPOTHESIS",
        "item_id": "RR-03",
        "linked_control_ids": ["NC-DUMMY", "NC-FLIP", "NC-POL"],
        "linked_symbols": ["M", "N", "P", "Q", "S", "S1", "T", "T1", "V", "W_gnd"],
        "readiness_status": "REQUIRED_BEFORE_ANY_PHYSICAL_TESTING",
        "summary": (
            "US11511891B2 Eqs. (4) and (11) carry unresolved proof obligations "
            "(docs/EXODUS_MODEL_CONTRACT.md); patent grant is not experimental validation."
        ),
        "title": "Published Patent Proposition & Contested Derivations (H1)",
    },
    {
        "blocks_experimental_interpretation": False,
        "charter_category": "EXPERIMENTAL MEASUREMENT",
        "evidence_realm": "PEER_REVIEWED_LITERATURE_MEASUREMENT",
        "item_id": "RR-04",
        "linked_control_ids": ["NC-VAC"],
        "linked_symbols": [],
        "readiness_status": "REFERENCE_ONLY_NOT_DUT_MEASUREMENT",
        "summary": (
            "Tajmar & Schreiber (2020, J. Electrostat. 107, 103477) reports null force bounds "
            "down to ±0.3 mg ≈ ±3 µN under studied high-vacuum configurations; not a measurement "
            "of the cited Exodus article."
        ),
        "title": "Peer-Reviewed Laboratory Null Benchmark",
    },
    {
        "blocks_experimental_interpretation": True,
        "charter_category": "WHAT-IF PARAMETER",
        "evidence_realm": "UNKNOWN_OMITTED_PARAMETER",
        "item_id": "RR-05",
        "linked_control_ids": [
            "NC-DUMMY",
            "NC-FLIP",
            "NC-ISO",
            "NC-POL",
            "NC-VAC",
            "NC-WALL",
        ],
        "linked_symbols": ["D_enclosure", "r_tip", "tan_delta", "wiring_geometry"],
        "readiness_status": "BLOCKED_BY_OMITTED_PHYSICAL_PARAMETERS",
        "summary": (
            "r_tip, tan_delta, D_enclosure, and wiring_geometry are omitted in US11511891B2 "
            "(planner_value_si = null), blocking any closed physical specification or confounder bound."
        ),
        "title": "Four Patent-Omitted Physical Parameters",
    },
    {
        "blocks_experimental_interpretation": True,
        "charter_category": "UNVERIFIED NUMERICAL OUTPUT",
        "evidence_realm": "PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED",
        "item_id": "RR-06",
        "linked_control_ids": [
            "NC-DUMMY",
            "NC-FLIP",
            "NC-ISO",
            "NC-POL",
            "NC-VAC",
            "NC-WALL",
        ],
        "linked_symbols": ["D_enclosure", "r_tip", "tan_delta", "wiring_geometry"],
        "readiness_status": "NOT_AUTHORIZED_PROVISIONAL_PLAN_ONLY",
        "summary": (
            "All six null controls (NC-VAC through NC-ISO) with combined uncertainty ± sigma_F "
            "and independent HV/laboratory safety review remain unexecuted and unauthorized."
        ),
        "title": "Proposed Discriminating Null-Control Campaign (Unexecuted)",
    },
]

_EPISTEMIC_CLASSIFICATIONS: dict[str, Any] = {
    "charter_categories": [
        "ESTABLISHED MODEL",
        "EXPERIMENTAL MEASUREMENT",
        "PUBLISHED HYPOTHESIS",
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER",
    ],
    "chatgpt_review_is_not_independent_solver_execution": True,
    "computational_acceptance_is_not_experimental_validation": True,
    "p3_scalar_and_nuclear_hypotheses_excluded": True,
    "provenance_categories": [
        "DERIVED_FROM_PATENT",
        "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
        "MODELING_ASSUMPTION",
        "PATENT_EXPLICIT_VALUE",
        "PATENT_OMITTED_UNKNOWN",
    ],
    "whole_body_propulsion_not_established": True,
}

_GOVERNANCE_AND_SCIENTIFIC_DISCLOSURES: dict[str, Any] = {
    "combined_uncertainty_rss_n": None,
    "conservative_uncertainty_linear_n": None,
    "contested_derivation_proof_obligations": [
        {
            "audit_summary": (
                "Stationary action (delta integral L dt = 0) yields dynamical equations of motion "
                "along time trajectories; it does not establish pointwise spatial energy "
                "invariance d(U_t) = 0 across configuration displacements and omits power-supply "
                "electrical work (dW = V dQ) and structural reaction forces."
            ),
            "disposition": "CONTESTED_DERIVATION_PROOF_OBLIGATION",
            "equation_ref": "US11511891B2_EQ_4",
            "source_contract": "docs/EXODUS_MODEL_CONTRACT.md",
        },
        {
            "audit_summary": (
                "Claimed force F = epsilon_0 (E_2^2 A_2 - E_1^2 A_1) omits the standard Maxwell "
                "stress factor of 1/2 in T_n = (1/2) epsilon_0 E_n^2 and evaluates only two "
                "opposed electrode faces while omitting lateral/rear surfaces, feedthroughs, "
                "solid dielectric polarization stress, structural mount reactions, and return "
                "flux to external grounded boundaries."
            ),
            "disposition": "PUBLISHED_HYPOTHESIS",
            "equation_ref": "US11511891B2_EQ_11",
            "source_contract": "docs/EXODUS_MODEL_CONTRACT.md",
        },
    ],
    "covariance_exception_enabled": False,
    "eq4_eq11_proof_obligations_preserved": True,
    "explorer_p2_computational_integration_status": "NOT_AUTHORIZED",
    "p2_computational_resolution_code": "NOT_RESOLVED",
    "p2_computational_resolution_display": "P2 Computational Resolution: NOT RESOLVED",
    "physical_propulsion_validation_established": False,
    "qualification_mode": "PRODUCTION_STRICT_REGISTRY_CERTIFICATION",
    "v2_ui_3d_exodus_literal_preserved": "PENDING_SCIENTIFIC_ACCEPTANCE",
    "whole_body_thrust_code": "NOT_MEASURED_NOT_ESTABLISHED",
    "whole_body_thrust_display": "WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED",
}


def _inverse_planner_categories_by_symbol() -> dict[str, list[str]]:
    by_sym: dict[str, list[str]] = {sym: [] for sym in CANONICAL_SYMBOL_ORDER}
    for cat in _PLANNER_CATEGORIES:
        cid = cat["category_id"]
        for sym in cat["linked_symbols"]:
            by_sym[sym].append(cid)
    return {sym: sorted(cids) for sym, cids in by_sym.items()}


def _clean_json_number(val: float) -> int | float:
    f = float(val)
    if f == 0.0:
        return 0
    if f.is_integer() and abs(f) < 1e21:
        return int(f)
    return f


def build_authoritative_v3_planner_asset(
    embodiment_id: str,
    *,
    source_commit_sha: str = PINNED_SOURCE_COMMIT_SHA,
    v3_spec_blob_sha1: str = PINNED_V3_SPEC_BLOB_SHA1,
    engine: V3Nfc16Engine | None = None,
) -> dict[str, Any]:
    """Deterministically project one authoritative V3PlannerAsset from frozen exodus_patent_geometry.py."""
    if embodiment_id == EMBODIMENT_FIG21:
        params = epg.ExodusPatentParameters.fig_21_nine_blade_article()
    elif embodiment_id == EMBODIMENT_FIGS48:
        params = epg.ExodusPatentParameters.figs_4_to_8_schematic()
    else:
        raise ValueError(f"Unknown embodiment_id: {embodiment_id!r}")

    ledger = epg.get_patent_parameter_ledger(params)
    if len(ledger) != 19:
        raise RuntimeError(f"Expected 19 ledger records, got {len(ledger)}")

    cats_by_sym = _inverse_planner_categories_by_symbol()
    projected_params: list[dict[str, Any]] = []
    for rec in ledger:
        sym = rec.symbol
        prov = rec.status
        is_omitted = prov == "PATENT_OMITTED_UNKNOWN"
        if is_omitted:
            source_ref_nom = None
            patent_nom = None
            model_consumed = None
            planner_val = None
            is_override = False
            override_ctx = None
        else:
            source_ref_nom = _clean_json_number(rec.nominal_value_si)
            patent_nom = (
                source_ref_nom
                if prov in ("PATENT_EXPLICIT_VALUE", "DERIVED_FROM_PATENT")
                else None
            )
            model_consumed = _clean_json_number(rec.consumed_value_si)
            planner_val = model_consumed
            is_override = float(rec.consumed_value_si) != float(rec.nominal_value_si)
            if is_override:
                override_ctx = {
                    "consumed_value_si": model_consumed,
                    "embodiment_id": embodiment_id,
                    "override_reason": _OVERRIDE_REASONS[(embodiment_id, sym)],
                    "source_reference_nominal_si": source_ref_nom,
                }
            else:
                override_ctx = None

        display_val = (
            _EMBODIMENT_DISPLAY_VALUE_OVERRIDES[embodiment_id][sym]
            if sym in _EMBODIMENT_DISPLAY_VALUE_OVERRIDES[embodiment_id]
            else _COMMON_DISPLAY_VALUE_BY_SYMBOL[sym]
        )
        surrogate_disc = (
            json.loads(json.dumps(_D_ENCLOSURE_SURROGATE_DISCLOSURE))
            if sym == "D_enclosure"
            else None
        )

        projected_params.append(
            {
                "blocks_physical_specification": is_omitted,
                "charter_categories": list(_CHARTER_BY_PROVENANCE[prov]),
                "display_value": display_val,
                "is_override_from_source_reference_nominal": is_override,
                "known_limitations": rec.notes,
                "missing_info_status": _MISSING_INFO_STATUS_BY_SYMBOL[sym],
                "model_consumed_si": model_consumed,
                "modeling_surrogate_disclosure": surrogate_disc,
                "name": rec.name,
                "override_context": override_ctx,
                "patent_nominal_si": patent_nom,
                "planner_categories": list(cats_by_sym[sym]),
                "planner_value_si": planner_val,
                "provenance_category": prov,
                "source_citation": rec.patent_reference,
                "source_reference_nominal_si": source_ref_nom,
                "symbol": sym,
                "units": rec.units,
            }
        )

    asset: dict[str, Any] = {
        "asset_kind": "V3_PLANNER_CANONICAL_ASSET",
        "embodiment_id": embodiment_id,
        "epistemic_classifications": json.loads(json.dumps(_EPISTEMIC_CLASSIFICATIONS)),
        "governance_and_scientific_disclosures": json.loads(
            json.dumps(_GOVERNANCE_AND_SCIENTIFIC_DISCLOSURES)
        ),
        "mandatory_safety_and_non_construction_disclaimer": (
            MANDATORY_SAFETY_AND_NON_CONSTRUCTION_DISCLAIMER
        ),
        "null_control_requirements": json.loads(json.dumps(_NULL_CONTROL_REQUIREMENTS)),
        "num_blades": int(params.num_blades),
        "overall_readiness_status": "NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION",
        "parameters": projected_params,
        "planner_categories": json.loads(json.dumps(_PLANNER_CATEGORIES)),
        "research_readiness_checklist": json.loads(json.dumps(_RESEARCH_READINESS_CHECKLIST)),
        "schema_version": "v3.0",
        "source_provenance": {
            "computational_outputs_ingested": False,
            "frozen_kernel_blobs": dict(FROZEN_KERNEL_BLOBS),
            "p2_r18_documentary_citation": dict(P2_R18_DOCUMENTARY_CITATION),
            "patent_geometry_source_blob_sha1": PINNED_PATENT_GEOMETRY_BLOB_SHA1,
            "patent_geometry_source_path": PATENT_GEOMETRY_SOURCE_PATH,
            "repository": REPOSITORY_SLUG,
            "source_commit_sha": source_commit_sha,
            "v3_spec_blob_sha1": v3_spec_blob_sha1,
            "v3_spec_path": V3_SPEC_PATH,
        },
    }
    asset["projection_payload_sha256"] = compute_v3_asset_preimage_sha256(
        asset, engine=engine
    )
    return asset


def build_authoritative_v3_planner_bundle(
    *,
    source_commit_sha: str = PINNED_SOURCE_COMMIT_SHA,
    v3_spec_blob_sha1: str = PINNED_V3_SPEC_BLOB_SHA1,
    engine: V3Nfc16Engine | None = None,
) -> dict[str, Any]:
    """Build the canonical dual-embodiment V3PlannerBundle (§2.5)."""
    return {
        "assets_by_embodiment": {
            EMBODIMENT_FIG21: build_authoritative_v3_planner_asset(
                EMBODIMENT_FIG21,
                source_commit_sha=source_commit_sha,
                v3_spec_blob_sha1=v3_spec_blob_sha1,
                engine=engine,
            ),
            EMBODIMENT_FIGS48: build_authoritative_v3_planner_asset(
                EMBODIMENT_FIGS48,
                source_commit_sha=source_commit_sha,
                v3_spec_blob_sha1=v3_spec_blob_sha1,
                engine=engine,
            ),
        },
        "bundle_kind": "V3_PLANNER_DUAL_EMBODIMENT_BUNDLE",
        "default_embodiment_id": EMBODIMENT_FIG21,
        "schema_version": "v3.0",
    }


# ---------------------------------------------------------------------------
# Closed Schema Descriptors & Recursive projectClosed (§2.5, §2.6.0(7))
# ---------------------------------------------------------------------------

_SCHEMA_CONTESTED_OBLIGATION = {
    "kind": "object",
    "fields": {
        "audit_summary": "string",
        "disposition": "string",
        "equation_ref": "string",
        "source_contract": "string",
    },
}

_SCHEMA_EPISTEMIC = {
    "kind": "object",
    "fields": {
        "charter_categories": "string[]",
        "chatgpt_review_is_not_independent_solver_execution": "boolean",
        "computational_acceptance_is_not_experimental_validation": "boolean",
        "p3_scalar_and_nuclear_hypotheses_excluded": "boolean",
        "provenance_categories": "string[]",
        "whole_body_propulsion_not_established": "boolean",
    },
}

_SCHEMA_GOVERNANCE = {
    "kind": "object",
    "fields": {
        "combined_uncertainty_rss_n": "number|null",
        "conservative_uncertainty_linear_n": "number|null",
        "contested_derivation_proof_obligations": ("array", _SCHEMA_CONTESTED_OBLIGATION),
        "covariance_exception_enabled": "boolean",
        "eq4_eq11_proof_obligations_preserved": "boolean",
        "explorer_p2_computational_integration_status": "string",
        "p2_computational_resolution_code": "string",
        "p2_computational_resolution_display": "string",
        "physical_propulsion_validation_established": "boolean",
        "qualification_mode": "string",
        "v2_ui_3d_exodus_literal_preserved": "string",
        "whole_body_thrust_code": "string",
        "whole_body_thrust_display": "string",
    },
}

_SCHEMA_FROZEN_BLOBS = {
    "kind": "object",
    "fields": {
        "docs/V1_SOLVER_INTEGRATION_SPEC.md": "string",
        "docs/V2_FORCE_STORY_SPEC.md": "string",
        "electrostatics_baseline.py": "string",
        "electrostatics_numerics.py": "string",
    },
}

_SCHEMA_P2_CITATION = {
    "kind": "object",
    "fields": {
        "canonical_payload_sha256": "string",
        "evidence_path": "string",
        "raw_file_sha256": "string",
        "review_url": "string",
    },
}

_SCHEMA_SOURCE_PROVENANCE = {
    "kind": "object",
    "fields": {
        "computational_outputs_ingested": "boolean",
        "frozen_kernel_blobs": _SCHEMA_FROZEN_BLOBS,
        "p2_r18_documentary_citation": _SCHEMA_P2_CITATION,
        "patent_geometry_source_blob_sha1": "string",
        "patent_geometry_source_path": "string",
        "repository": "string",
        "source_commit_sha": "string",
        "v3_spec_blob_sha1": "string",
        "v3_spec_path": "string",
    },
}

_SCHEMA_OVERRIDE_CONTEXT = {
    "kind": "object",
    "fields": {
        "consumed_value_si": "number",
        "embodiment_id": "string",
        "override_reason": "string",
        "source_reference_nominal_si": "number",
    },
}

_SCHEMA_SURROGATE_DISCLOSURE = {
    "kind": "object",
    "fields": {
        "note": "string",
        "surrogate_scope": "string",
        "surrogate_value_si": "number",
        "units": "string",
    },
}

_SCHEMA_PARAMETER = {
    "kind": "object",
    "fields": {
        "blocks_physical_specification": "boolean",
        "charter_categories": "string[]",
        "display_value": "string",
        "is_override_from_source_reference_nominal": "boolean",
        "known_limitations": "string",
        "missing_info_status": "string",
        "model_consumed_si": "number|null",
        "modeling_surrogate_disclosure": ("nullable_object", _SCHEMA_SURROGATE_DISCLOSURE),
        "name": "string",
        "override_context": ("nullable_object", _SCHEMA_OVERRIDE_CONTEXT),
        "patent_nominal_si": "number|null",
        "planner_categories": "string[]",
        "planner_value_si": "number|null",
        "provenance_category": "string",
        "source_citation": "string",
        "source_reference_nominal_si": "number|null",
        "symbol": "string",
        "units": "string",
    },
}

_SCHEMA_PLANNER_CATEGORY = {
    "kind": "object",
    "fields": {
        "category_id": "string",
        "category_label": "string",
        "linked_control_ids": "string[]",
        "linked_symbols": "string[]",
        "missing_input_and_safety_boundary": "string",
        "recorded_scope_summary": "string",
    },
}

_SCHEMA_NULL_CONTROL = {
    "kind": "object",
    "fields": {
        "case_specific_2d_model_caveat": "string|null",
        "control_id": "string",
        "control_name": "string",
        "h0_prediction": "string",
        "h1_prediction": "string",
        "h2_confounder_signature": "string",
        "linked_missing_parameters": "string[]",
        "non_unique_inference_qualification": "string",
        "observable_and_units": "string",
        "pre_test_evidence_requirement": "string",
        "primary_confounders": "string[]",
        "required_co_controls": "string[]",
        "uncertainty_requirement": "string",
        "unresolved_question": "string",
    },
}

_SCHEMA_READINESS_ITEM = {
    "kind": "object",
    "fields": {
        "blocks_experimental_interpretation": "boolean",
        "charter_category": "string",
        "evidence_realm": "string",
        "item_id": "string",
        "linked_control_ids": "string[]",
        "linked_symbols": "string[]",
        "readiness_status": "string",
        "summary": "string",
        "title": "string",
    },
}

_SCHEMA_ASSET = {
    "kind": "object",
    "fields": {
        "asset_kind": "string",
        "embodiment_id": "string",
        "epistemic_classifications": _SCHEMA_EPISTEMIC,
        "governance_and_scientific_disclosures": _SCHEMA_GOVERNANCE,
        "mandatory_safety_and_non_construction_disclaimer": "string",
        "null_control_requirements": ("array", _SCHEMA_NULL_CONTROL),
        "num_blades": "integer",
        "overall_readiness_status": "string",
        "parameters": ("array", _SCHEMA_PARAMETER),
        "planner_categories": ("array", _SCHEMA_PLANNER_CATEGORY),
        "projection_payload_sha256": "hex64",
        "research_readiness_checklist": ("array", _SCHEMA_READINESS_ITEM),
        "schema_version": "string",
        "source_provenance": _SCHEMA_SOURCE_PROVENANCE,
    },
}


def _is_lower_hex64(val: Any, eng: V3Nfc16Engine) -> bool:
    if not isinstance(val, str):
        return False
    nv = eng.normalize(val)
    if len(nv) != 64:
        return False
    return all(("0" <= c <= "9") or ("a" <= c <= "f") for c in nv)


def _is_json_number(val: Any) -> bool:
    if isinstance(val, bool):
        return False
    if isinstance(val, int):
        return _validate_binary64_int_exact(val) is not None
    if isinstance(val, float):
        return math.isfinite(val)
    return False


def _is_json_integer(val: Any) -> bool:
    if not _is_json_number(val):
        return False
    return float(val).is_integer()


def _check_structural_schema(val: Any, spec: Any, eng: V3Nfc16Engine) -> bool:
    if isinstance(spec, str):
        if spec == "string":
            return isinstance(val, str)
        if spec == "string|null":
            return val is None or isinstance(val, str)
        if spec == "boolean":
            return isinstance(val, bool)
        if spec == "number":
            return _is_json_number(val)
        if spec == "number|null":
            return val is None or _is_json_number(val)
        if spec == "integer":
            return _is_json_integer(val)
        if spec == "hex64":
            return _is_lower_hex64(val, eng)
        if spec == "string[]":
            return isinstance(val, list) and all(isinstance(x, str) for x in val)
        raise AssertionError(f"Unknown primitive schema spec: {spec}")

    if isinstance(spec, tuple):
        kind, sub = spec
        if kind == "array":
            return isinstance(val, list) and all(
                _check_structural_schema(item, sub, eng) for item in val
            )
        if kind == "nullable_object":
            return val is None or _check_structural_schema(val, sub, eng)
        raise AssertionError(f"Unknown tuple schema spec: {spec}")

    if isinstance(spec, dict) and spec.get("kind") == "object":
        if not isinstance(val, dict):
            return False
        nmap = _nfc_dict_map(val, eng)
        for req_k, field_spec in spec["fields"].items():
            if req_k not in nmap:
                return False
            if not _check_structural_schema(nmap[req_k], field_spec, eng):
                return False
        return True

    raise AssertionError(f"Unknown schema spec: {spec!r}")


def project_closed(val: Any, spec: Any, *, engine: V3Nfc16Engine | None = None) -> Any:
    """Recursively project a Phase-0-valid value onto closed §2.5 schema keys (§2.6.0(7))."""
    eng = engine if engine is not None else get_default_nfc_engine()
    if isinstance(spec, str):
        return val
    if isinstance(spec, tuple):
        kind, sub = spec
        if kind == "array":
            return [project_closed(item, sub, engine=eng) for item in val]
        if kind == "nullable_object":
            if val is None:
                return None
            return project_closed(val, sub, engine=eng)
        raise AssertionError(f"Unknown tuple schema spec: {spec}")
    if isinstance(spec, dict) and spec.get("kind") == "object":
        nmap = _nfc_dict_map(val, eng)
        return {
            req_k: project_closed(nmap[req_k], field_spec, engine=eng)
            for req_k, field_spec in spec["fields"].items()
        }
    raise AssertionError(f"Unknown schema spec: {spec!r}")


# ---------------------------------------------------------------------------
# Three-Phase Single-Asset & Total Bundle Validation (§2.6.2, §2.6.3, §2.6.4)
# ---------------------------------------------------------------------------


def _select_primary_error(errors: Sequence[str]) -> str | None:
    if not errors:
        return None
    return min(errors, key=lambda c: ERROR_PRECEDENCE_RANK[c])


def _scan_forbidden_p2_keys(val: Any, eng: V3Nfc16Engine) -> bool:
    if isinstance(val, dict):
        for k, v in val.items():
            if eng.normalize(k) in FORBIDDEN_P2_COMPUTATIONAL_KEYS:
                return True
            if _scan_forbidden_p2_keys(v, eng):
                return True
    elif isinstance(val, list):
        for item in val:
            if _scan_forbidden_p2_keys(item, eng):
                return True
    return False


def _scan_unexpected_extra_keys(val: Any, spec: Any, eng: V3Nfc16Engine) -> bool:
    """Check schema-governed objects for extra keys NOT in FORBIDDEN_P2_COMPUTATIONAL_KEYS (Rule S1)."""
    if isinstance(spec, str):
        return False
    if isinstance(spec, tuple):
        kind, sub = spec
        if kind == "array":
            return any(_scan_unexpected_extra_keys(item, sub, eng) for item in val)
        if kind == "nullable_object":
            if val is None:
                return False
            return _scan_unexpected_extra_keys(val, sub, eng)
        return False
    if isinstance(spec, dict) and spec.get("kind") == "object":
        allowed = spec["fields"]
        nmap = _nfc_dict_map(val, eng)
        for nk, sub_val in nmap.items():
            if nk not in allowed:
                if nk not in FORBIDDEN_P2_COMPUTATIONAL_KEYS:
                    return True
            else:
                if _scan_unexpected_extra_keys(sub_val, allowed[nk], eng):
                    return True
        return False
    return False


def _phase0_fail(code: str) -> dict[str, Any]:
    return {
        "ok": False,
        "digest_computable": False,
        "primary_error_code": code,
        "errors": [code],
    }


def _validate_asset_after_parse(
    asset: Any,
    *,
    trust_root: V3TrustRoot,
    engine: V3Nfc16Engine,
) -> dict[str, Any]:
    # Phase 0 Steps 5-7 (Steps 1-4 already passed before this helper)
    if not isinstance(asset, dict):
        return _phase0_fail("INVALID_NON_FINITE_OR_TYPE")

    nmap = _nfc_dict_map(asset, engine)

    # Step 5: UNSUPPORTED_SCHEMA_VERSION
    sv = nmap.get("schema_version")
    if not isinstance(sv, str) or engine.normalize(sv) != "v3.0":
        return _phase0_fail("UNSUPPORTED_SCHEMA_VERSION")

    # Step 6: UNKNOWN_EMBODIMENT_ID
    emb_raw = nmap.get("embodiment_id")
    if not isinstance(emb_raw, str):
        return _phase0_fail("UNKNOWN_EMBODIMENT_ID")
    emb_id = engine.normalize(emb_raw)
    if emb_id not in CANONICAL_EMBODIMENTS:
        return _phase0_fail("UNKNOWN_EMBODIMENT_ID")

    # Step 7: ASSET_STRUCTURAL_SHAPE_INVALID (complete recursive structural verification)
    if not _check_structural_schema(asset, _SCHEMA_ASSET, engine):
        return _phase0_fail("ASSET_STRUCTURAL_SHAPE_INVALID")

    # Build authoritative reference projections for this trust root
    auth = build_authoritative_v3_planner_asset(
        emb_id,
        source_commit_sha=trust_root.source_commit_sha,
        v3_spec_blob_sha1=trust_root.v3_spec_blob_sha1,
        engine=engine,
    )
    other_emb_id = EMBODIMENT_FIGS48 if emb_id == EMBODIMENT_FIG21 else EMBODIMENT_FIG21
    other_auth = build_authoritative_v3_planner_asset(
        other_emb_id,
        source_commit_sha=trust_root.source_commit_sha,
        v3_spec_blob_sha1=trust_root.v3_spec_blob_sha1,
        engine=engine,
    )
    auth_param_by_sym = {p["symbol"]: p for p in auth["parameters"]}
    other_param_by_sym = {p["symbol"]: p for p in other_auth["parameters"]}

    # Phase 1 — Non-short-circuiting authoritative semantic predicates (P1, P0_EXTRA, P2-P7)
    errors: set[str] = set()

    # P1: UNAUTHORIZED_P2_COMPUTATIONAL_FIELD
    if _scan_forbidden_p2_keys(asset, engine):
        errors.add("UNAUTHORIZED_P2_COMPUTATIONAL_FIELD")

    # P0_EXTRA: UNEXPECTED_EXTRA_KEY (Rule S1 suppresses forbidden P2 keys)
    if _scan_unexpected_extra_keys(asset, _SCHEMA_ASSET, engine):
        errors.add("UNEXPECTED_EXTRA_KEY")

    # P2: BLADE_COUNT_MISMATCH
    if not v3_structurally_equal(nmap["num_blades"], auth["num_blades"], engine=engine):
        errors.add("BLADE_COUNT_MISMATCH")

    # P3: SOURCE_PROVENANCE_MISMATCH
    proj_prov = project_closed(nmap["source_provenance"], _SCHEMA_SOURCE_PROVENANCE, engine=engine)
    if not v3_structurally_equal(proj_prov, auth["source_provenance"], engine=engine):
        errors.add("SOURCE_PROVENANCE_MISMATCH")

    # P4: Authoritative 19-record parameter table (6 sub-predicates P4a-P4f)
    params_list = nmap["parameters"]
    actual_syms = [engine.normalize(_nfc_dict_map(p, engine)["symbol"]) for p in params_list]

    # P4a: PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID
    p4a_fired = (len(actual_syms) != 19) or (
        not v3_normalized_string_set_equals(actual_syms, CANONICAL_SYMBOL_ORDER, engine=engine)
    )
    if p4a_fired:
        errors.add("PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID")

    # P4b: ARRAY_ORDER_OR_SET_INVALID
    p4b_fired = False
    if not p4a_fired and not v3_structurally_equal(
        actual_syms, list(CANONICAL_SYMBOL_ORDER), engine=engine
    ):
        p4b_fired = True

    # Fixed-order top-level arrays (planner_categories, null_control_requirements, research_readiness_checklist)
    fixed_order_checks = (
        ("planner_categories", "category_id", CANONICAL_PLANNER_CATEGORY_IDS),
        ("null_control_requirements", "control_id", CANONICAL_NULL_CONTROL_IDS),
        ("research_readiness_checklist", "item_id", CANONICAL_READINESS_ITEM_IDS),
    )
    for arr_key, id_key, canonical_ids in fixed_order_checks:
        actual_ids = [
            engine.normalize(_nfc_dict_map(item, engine)[id_key]) for item in nmap[arr_key]
        ]
        if (
            len(actual_ids) == len(canonical_ids)
            and v3_normalized_string_set_equals(actual_ids, canonical_ids, engine=engine)
            and not v3_structurally_equal(actual_ids, list(canonical_ids), engine=engine)
        ):
            p4b_fired = True

    # Set-valued string arrays across all Phase-0-validated records
    ep_map = _nfc_dict_map(nmap["epistemic_classifications"], engine)
    set_valued_arrays: list[list[str]] = [
        ep_map["charter_categories"],
        ep_map["provenance_categories"],
    ]
    for p in params_list:
        pm = _nfc_dict_map(p, engine)
        set_valued_arrays.append(pm["charter_categories"])
        set_valued_arrays.append(pm["planner_categories"])
    for c in nmap["planner_categories"]:
        cm = _nfc_dict_map(c, engine)
        set_valued_arrays.append(cm["linked_symbols"])
        set_valued_arrays.append(cm["linked_control_ids"])
    for nc in nmap["null_control_requirements"]:
        ncm = _nfc_dict_map(nc, engine)
        set_valued_arrays.append(ncm["primary_confounders"])
        set_valued_arrays.append(ncm["linked_missing_parameters"])
        set_valued_arrays.append(ncm["required_co_controls"])
    for rr in nmap["research_readiness_checklist"]:
        rrm = _nfc_dict_map(rr, engine)
        set_valued_arrays.append(rrm["linked_symbols"])
        set_valued_arrays.append(rrm["linked_control_ids"])

    for arr in set_valued_arrays:
        if not v3_is_strictly_ascii_sorted_unique(arr, engine=engine):
            p4b_fired = True

    if p4b_fired:
        errors.add("ARRAY_ORDER_OR_SET_INVALID")

    # Per-record parameter checks: P4c, P4d, P4e, and residual P4f
    p4c_fired_syms: set[str] = set()
    p4e_fired_syms: set[str] = set()
    projected_params_with_sym: list[tuple[str, dict[str, Any]]] = []

    for p in params_list:
        pc = project_closed(p, _SCHEMA_PARAMETER, engine=engine)
        sym = engine.normalize(pc["symbol"])
        projected_params_with_sym.append((sym, pc))

        # P4c: UNKNOWN_PARAMETER_COERCED
        if sym in OMITTED_SYMBOLS:
            auth_rec = auth_param_by_sym[sym]
            for k in P4C_OWNED_FIELDS:
                if not v3_structurally_equal(pc[k], auth_rec[k], engine=engine):
                    errors.add("UNKNOWN_PARAMETER_COERCED")
                    p4c_fired_syms.add(sym)
                    break

        # P4d: OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION
        if sym in auth_param_by_sym:
            is_ovr = pc["is_override_from_source_reference_nominal"]
            if is_ovr is True and (
                v3_structurally_equal(pc["provenance_category"], "PATENT_EXPLICIT_VALUE", engine=engine)
                or not any(engine.normalize(c) == "WHAT-IF PARAMETER" for c in pc["charter_categories"])
                or pc["override_context"] is None
            ):
                errors.add("OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION")
            if is_ovr is False and pc["override_context"] is not None:
                errors.add("OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION")
            if (
                sym not in OMITTED_SYMBOLS
                and not v3_structurally_equal(
                    pc["model_consumed_si"], pc["source_reference_nominal_si"], engine=engine
                )
                and is_ovr is not True
            ):
                errors.add("OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION")

        # P4e: EMBODIMENT_PARAMETER_MISMATCH
        if sym in EMBODIMENT_DIFF_SYMBOLS:
            auth_rec = auth_param_by_sym[sym]
            other_rec = other_param_by_sym[sym]
            if not v3_structurally_equal(pc, auth_rec, engine=engine):
                ovr_ctx = pc["override_context"]
                cond_emb = (
                    v3_structurally_equal(
                        pc["planner_value_si"], other_rec["planner_value_si"], engine=engine
                    )
                    or v3_structurally_equal(
                        pc["model_consumed_si"], other_rec["model_consumed_si"], engine=engine
                    )
                    or (
                        ovr_ctx is not None
                        and not v3_structurally_equal(
                            ovr_ctx["embodiment_id"], emb_id, engine=engine
                        )
                    )
                    or (
                        pc["is_override_from_source_reference_nominal"]
                        is other_rec["is_override_from_source_reference_nominal"]
                        and pc["is_override_from_source_reference_nominal"]
                        is not auth_rec["is_override_from_source_reference_nominal"]
                    )
                )
                if cond_emb:
                    errors.add("EMBODIMENT_PARAMETER_MISMATCH")
                    p4e_fired_syms.add(sym)

    # P4f: PARAMETER_TABLE_TAMPERED (Category-count drift [Rule S4] + Residual field tampering [Rule S3])
    if not p4a_fired:
        actual_counts: dict[str, int] = {}
        for _, pc in projected_params_with_sym:
            cat = engine.normalize(pc["provenance_category"])
            actual_counts[cat] = actual_counts.get(cat, 0) + 1
        if not v3_structurally_equal(
            actual_counts, EXPECTED_PROVENANCE_CATEGORY_COUNTS, engine=engine
        ):
            errors.add("PARAMETER_TABLE_TAMPERED")

    for sym, pc in projected_params_with_sym:
        if sym not in auth_param_by_sym:
            continue
        auth_rec = auth_param_by_sym[sym]
        owned: set[str] = set()
        if sym in p4c_fired_syms:
            owned |= P4C_OWNED_FIELDS
        if sym in p4e_fired_syms:
            owned |= P4E_OWNED_FIELDS
        for k in _SCHEMA_PARAMETER["fields"]:
            if k in owned:
                continue
            if not v3_structurally_equal(pc[k], auth_rec[k], engine=engine):
                errors.add("PARAMETER_TABLE_TAMPERED")
                break

    # P5: GOVERNANCE_DISCLOSURE_TAMPERED
    proj_gov = project_closed(
        nmap["governance_and_scientific_disclosures"], _SCHEMA_GOVERNANCE, engine=engine
    )
    if not v3_structurally_equal(
        proj_gov, auth["governance_and_scientific_disclosures"], engine=engine
    ):
        errors.add("GOVERNANCE_DISCLOSURE_TAMPERED")

    # P6: NULL_CONTROL_LINKAGE_TAMPERED
    proj_nc = project_closed(
        nmap["null_control_requirements"], ("array", _SCHEMA_NULL_CONTROL), engine=engine
    )
    if not v3_structurally_equal(proj_nc, auth["null_control_requirements"], engine=engine):
        errors.add("NULL_CONTROL_LINKAGE_TAMPERED")

    # P7: MANDATORY_DISCLAIMER_OR_EPISTEMIC_TAMPERED
    proj_ep = project_closed(nmap["epistemic_classifications"], _SCHEMA_EPISTEMIC, engine=engine)
    proj_cats = project_closed(
        nmap["planner_categories"], ("array", _SCHEMA_PLANNER_CATEGORY), engine=engine
    )
    proj_rr = project_closed(
        nmap["research_readiness_checklist"], ("array", _SCHEMA_READINESS_ITEM), engine=engine
    )
    if (
        not v3_structurally_equal(nmap["asset_kind"], auth["asset_kind"], engine=engine)
        or not v3_structurally_equal(
            nmap["overall_readiness_status"], auth["overall_readiness_status"], engine=engine
        )
        or not v3_structurally_equal(
            nmap["mandatory_safety_and_non_construction_disclaimer"],
            MANDATORY_SAFETY_AND_NON_CONSTRUCTION_DISCLAIMER,
            engine=engine,
        )
        or not v3_structurally_equal(proj_ep, auth["epistemic_classifications"], engine=engine)
        or not v3_structurally_equal(proj_cats, auth["planner_categories"], engine=engine)
        or not v3_structurally_equal(proj_rr, auth["research_readiness_checklist"], engine=engine)
    ):
        errors.add("MANDATORY_DISCLAIMER_OR_EPISTEMIC_TAMPERED")

    # Phase 2 — Non-short-circuiting pinned embodiment digest check (P8; digest_computable: true)
    computed_sha = compute_v3_asset_preimage_sha256(asset, engine=engine)
    claimed_sha = engine.normalize(nmap["projection_payload_sha256"])
    pinned_sha = trust_root.payload_sha256_by_embodiment.get(emb_id)
    if computed_sha != claimed_sha or computed_sha != pinned_sha:
        errors.add("PROJECTION_DIGEST_MISMATCH")

    sorted_errors = sorted(errors)
    return {
        "ok": len(sorted_errors) == 0,
        "digest_computable": True,
        "primary_error_code": _select_primary_error(sorted_errors),
        "errors": sorted_errors,
    }


def validate_v3_planner_asset_json_text(
    raw_text: str,
    *,
    trust_root: V3TrustRoot | None = None,
    engine: V3Nfc16Engine | None = None,
) -> dict[str, Any]:
    """Primary raw-JSON-text single-asset validator (§2.6.2)."""
    eng = engine if engine is not None else get_default_nfc_engine()
    tr = trust_root if trust_root is not None else get_production_trust_root()
    parsed, parse_err = parse_strict_v3_json_text(
        raw_text, engine=eng, require_object_root=True
    )
    if parse_err is not None:
        return _phase0_fail(parse_err)
    return _validate_asset_after_parse(parsed, trust_root=tr, engine=eng)


def validate_v3_planner_asset_object(
    obj: Any,
    *,
    trust_root: V3TrustRoot | None = None,
    engine: V3Nfc16Engine | None = None,
) -> dict[str, Any]:
    """In-memory object single-asset validator (§2.1(3), §2.6.2)."""
    eng = engine if engine is not None else get_default_nfc_engine()
    tr = trust_root if trust_root is not None else get_production_trust_root()
    mem_err = validate_in_memory_json_value(obj, engine=eng, require_object_root=True)
    if mem_err is not None:
        return _phase0_fail(mem_err)
    return _validate_asset_after_parse(obj, trust_root=tr, engine=eng)


def validate_v3_planner_bundle_json_text(
    raw_text: Any,
    *,
    trust_root: V3TrustRoot | None = None,
    engine: V3Nfc16Engine | None = None,
) -> dict[str, Any]:
    """Total bundle-level raw-JSON-text validator (§2.6.3) — zero throws, zero partial acceptance."""
    eng = engine if engine is not None else get_default_nfc_engine()
    tr = trust_root if trust_root is not None else get_production_trust_root()

    # Step 1: Missing / non-string / empty / whitespace-only -> BUNDLE_UNAVAILABLE
    if raw_text is None or not isinstance(raw_text, str) or raw_text.strip() == "":
        return {
            "ok": False,
            "primary_error_code": "BUNDLE_UNAVAILABLE",
            "errors": ["BUNDLE_UNAVAILABLE"],
            "assets": {},
        }

    # Step 2: Phase-0 strict JSON text parser
    parsed, parse_err = parse_strict_v3_json_text(
        raw_text, engine=eng, require_object_root=True
    )
    if parse_err is not None:
        return {
            "ok": False,
            "primary_error_code": parse_err,
            "errors": [parse_err],
            "assets": {},
        }

    b_map = _nfc_dict_map(parsed, eng)

    # Step 3: Total Schema-Version Gate (key presence & string type BEFORE v3_nfc)
    if (
        "schema_version" not in b_map
        or not isinstance(b_map["schema_version"], str)
        or eng.normalize(b_map["schema_version"]) != "v3.0"
    ):
        return {
            "ok": False,
            "primary_error_code": "UNSUPPORTED_SCHEMA_VERSION",
            "errors": ["UNSUPPORTED_SCHEMA_VERSION"],
            "assets": {},
        }

    # Step 4: Total Closed 4-Key Bundle Envelope Gate
    bundle_req_keys = [
        "assets_by_embodiment",
        "bundle_kind",
        "default_embodiment_id",
        "schema_version",
    ]
    envelope_ok = (
        v3_normalized_string_set_equals(list(b_map.keys()), bundle_req_keys, engine=eng)
        and isinstance(b_map["assets_by_embodiment"], dict)
        and isinstance(b_map["bundle_kind"], str)
        and eng.normalize(b_map["bundle_kind"]) == "V3_PLANNER_DUAL_EMBODIMENT_BUNDLE"
        and isinstance(b_map["default_embodiment_id"], str)
        and eng.normalize(b_map["default_embodiment_id"]) == EMBODIMENT_FIG21
    )
    if not envelope_ok:
        return {
            "ok": False,
            "primary_error_code": "BUNDLE_STRUCTURAL_SHAPE_INVALID",
            "errors": ["BUNDLE_STRUCTURAL_SHAPE_INVALID"],
            "assets": {},
        }

    # Step 5: Required embodiment key set + child validation (non-short-circuiting)
    a_map = _nfc_dict_map(b_map["assets_by_embodiment"], eng)
    req_embs = sorted(CANONICAL_EMBODIMENTS)
    bundle_errors: set[str] = set()
    assets_results: dict[str, dict[str, Any]] = {}

    for r in req_embs:
        if r not in a_map:
            bundle_errors.add("BUNDLE_REQUIRED_EMBODIMENT_MISSING")
    for k in a_map:
        if k not in req_embs:
            bundle_errors.add("BUNDLE_UNEXPECTED_EMBODIMENT_KEY")

    for k in req_embs:
        if k not in a_map:
            continue
        child = a_map[k]
        if isinstance(child, dict):
            c_map = _nfc_dict_map(child, eng)
            if (
                "embodiment_id" in c_map
                and isinstance(c_map["embodiment_id"], str)
                and eng.normalize(c_map["embodiment_id"]) != k
            ):
                bundle_errors.add("BUNDLE_EMBODIMENT_KEY_MISMATCH")
        child_res = validate_v3_planner_asset_object(child, trust_root=tr, engine=eng)
        assets_results[k] = child_res
        bundle_errors.update(child_res["errors"])

    sorted_errors = sorted(bundle_errors)
    ok = len(sorted_errors) == 0
    return {
        "ok": ok,
        "primary_error_code": _select_primary_error(sorted_errors),
        "errors": sorted_errors,
        # Zero Partial Acceptance Rule (§2.6.3 Step 6)
        "assets": assets_results if ok else {},
    }
