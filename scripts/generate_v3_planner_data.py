"""Deterministic generator & offline CI verifier for V3-A Planner Data & Unicode 16.0.0 Tables.

Generates and/or verifies:
1. explorer/v3_nfc_16_0_0_tables.json (58,493 bytes, SHA-256 7ff52849...) and
   explorer/v3_nfc_16_0_0_tables.js (offline <script> wrapper per §6.1(1)(h)).
2. explorer/v3_planner_data.json (V3-CANON-JSON-1.0 dual-embodiment V3PlannerBundle)
   and explorer/v3_planner_data.js (window.V3_PLANNER_DATA_RAW_JSON exact raw UTF-8 JSON).

Usage:
  # Regenerate UCD 16.0.0 tables from local verified Unicode 16.0.0 UCD files + planner data:
  python scripts/generate_v3_planner_data.py --ucd-dir /path/to/ucd_16_0_0

  # Regenerate planner data using committed verified explorer/v3_nfc_16_0_0_tables.json:
  python scripts/generate_v3_planner_data.py

  # Offline CI verification gate (zero network access):
  python scripts/generate_v3_planner_data.py --check-committed
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import v3_planner_validator as v3v  # noqa: E402

EXPLORER_DIR = REPO_ROOT / "explorer"
NFC_TABLES_JSON_PATH = EXPLORER_DIR / "v3_nfc_16_0_0_tables.json"
NFC_TABLES_JS_PATH = EXPLORER_DIR / "v3_nfc_16_0_0_tables.js"
PLANNER_DATA_JSON_PATH = EXPLORER_DIR / "v3_planner_data.json"
PLANNER_DATA_JS_PATH = EXPLORER_DIR / "v3_planner_data.js"
PLANNER_VALIDATOR_JS_PATH = EXPLORER_DIR / "v3_planner_validator.js"


def git_blob_sha1(path: Path) -> str:
    raw = path.read_bytes()
    header = f"blob {len(raw)}\0".encode("ascii")
    return hashlib.sha1(header + raw).hexdigest()


def verify_frozen_repository_blobs() -> None:
    expected: dict[str, str] = dict(v3v.FROZEN_KERNEL_BLOBS)
    expected[v3v.PATENT_GEOMETRY_SOURCE_PATH] = v3v.PINNED_PATENT_GEOMETRY_BLOB_SHA1
    expected[v3v.V3_SPEC_PATH] = v3v.PINNED_V3_SPEC_BLOB_SHA1
    for rel_path, exp_sha1 in sorted(expected.items()):
        actual = git_blob_sha1(REPO_ROOT / rel_path)
        if actual != exp_sha1:
            raise RuntimeError(
                f"Frozen/pinned Git blob mismatch for {rel_path}: {actual} != {exp_sha1}"
            )


def build_v3_nfc_16_0_0_tables_from_ucd_dir(ucd_dir: Path) -> bytes:
    """Deterministically generate exact 58,493-byte V3-NFC-16.0.0 JSON from verified UCD files (§6.1(1)(h))."""
    ud_path = ucd_dir / "UnicodeData.txt"
    ce_path = ucd_dir / "CompositionExclusions.txt"

    ud_bytes = ud_path.read_bytes()
    ce_bytes = ce_path.read_bytes()

    if len(ud_bytes) != v3v.PINNED_UCD_UNICODE_DATA_BYTES:
        raise RuntimeError(
            f"UnicodeData.txt length {len(ud_bytes)} != {v3v.PINNED_UCD_UNICODE_DATA_BYTES}"
        )
    ud_sha = hashlib.sha256(ud_bytes).hexdigest()
    if ud_sha != v3v.PINNED_UCD_UNICODE_DATA_SHA256:
        raise RuntimeError(
            f"UnicodeData.txt SHA-256 {ud_sha} != {v3v.PINNED_UCD_UNICODE_DATA_SHA256}"
        )

    if len(ce_bytes) != v3v.PINNED_UCD_COMP_EXCL_BYTES:
        raise RuntimeError(
            f"CompositionExclusions.txt length {len(ce_bytes)} != {v3v.PINNED_UCD_COMP_EXCL_BYTES}"
        )
    ce_sha = hashlib.sha256(ce_bytes).hexdigest()
    if ce_sha != v3v.PINNED_UCD_COMP_EXCL_SHA256:
        raise RuntimeError(
            f"CompositionExclusions.txt SHA-256 {ce_sha} != {v3v.PINNED_UCD_COMP_EXCL_SHA256}"
        )

    # Parse CompositionExclusions.txt
    excl: set[int] = set()
    for line in ce_bytes.decode("utf-8").splitlines():
        body = line.split("#", 1)[0].strip()
        if not body:
            continue
        if ".." in body:
            lo_s, hi_s = body.split("..", 1)
            for cp in range(int(lo_s.strip(), 16), int(hi_s.strip(), 16) + 1):
                excl.add(cp)
        else:
            excl.add(int(body, 16))
    if len(excl) != 81:
        raise RuntimeError(f"Expected 81 CompositionExclusions entries, got {len(excl)}")

    # Parse UnicodeData.txt
    ccc_int: dict[int, int] = {}
    decomp_int: dict[int, list[int]] = {}
    for line in ud_bytes.decode("utf-8").splitlines():
        if not line.strip():
            continue
        fields = line.split(";")
        cp = int(fields[0], 16)
        c = int(fields[3], 10)
        if c != 0:
            ccc_int[cp] = c
        d = fields[5].strip()
        if d and not d.startswith("<"):
            decomp_int[cp] = [int(tok, 16) for tok in d.split()]

    # Derive primary canonical composition table (comp)
    comp_wire: dict[str, int] = {}
    for cp, seq in decomp_int.items():
        if len(seq) == 2 and cp not in excl and ccc_int.get(seq[0], 0) == 0:
            comp_wire[f"{seq[0]:X},{seq[1]:X}"] = cp

    ccc_wire = {f"{cp:X}": val for cp, val in ccc_int.items()}
    decomp_wire = {f"{cp:X}": seq for cp, seq in decomp_int.items()}

    table_obj: dict[str, Any] = {
        "ccc": ccc_wire,
        "comp": comp_wire,
        "decomp": decomp_wire,
        "source_sha256": {
            "CompositionExclusions.txt": v3v.PINNED_UCD_COMP_EXCL_SHA256,
            "UnicodeData.txt": v3v.PINNED_UCD_UNICODE_DATA_SHA256,
        },
        "unicode_version": v3v.PINNED_UNICODE_VERSION,
    }
    raw_text = v3v.serialize_compact_nfc_table_json(table_obj)
    raw_bytes = raw_text.encode("utf-8")

    # Fail-closed pin verification (§6.1(1)(h))
    if len(raw_bytes) != v3v.PINNED_V3_NFC_TABLE_BYTE_LENGTH:
        raise RuntimeError(
            f"Generated NFC table byte length {len(raw_bytes)} != {v3v.PINNED_V3_NFC_TABLE_BYTE_LENGTH}"
        )
    digest = hashlib.sha256(raw_bytes).hexdigest()
    if digest != v3v.PINNED_V3_NFC_TABLE_SHA256:
        raise RuntimeError(
            f"Generated NFC table SHA-256 {digest} != {v3v.PINNED_V3_NFC_TABLE_SHA256}"
        )
    return raw_bytes


def render_nfc_tables_js(raw_json_text: str) -> str:
    """Derive exact explorer/v3_nfc_16_0_0_tables.js per §6.1(1)(h)."""
    raw_literal = json.dumps(raw_json_text, ensure_ascii=False)
    return (
        "/* Auto-generated from pinned Unicode 16.0.0 UCD tables — DO NOT EDIT */\n"
        f"window.V3_NFC_16_0_0_TABLES_RAW_JSON = {raw_literal};\n"
        "window.V3_NFC_16_0_0_TABLES = JSON.parse(window.V3_NFC_16_0_0_TABLES_RAW_JSON);\n"
    )


def render_planner_data_js(raw_json_text: str) -> str:
    """Derive exact explorer/v3_planner_data.js exporting raw UTF-8 JSON string (§2.1)."""
    raw_literal = json.dumps(raw_json_text, ensure_ascii=False)
    return (
        "/* Auto-generated by scripts/generate_v3_planner_data.py — DO NOT EDIT MANUALLY.\n"
        " * Dual-embodiment V3PlannerBundle raw UTF-8 JSON string (V3-CANON-JSON-1.0).\n"
        " * Epistemic boundary: PROVISIONAL RESEARCH PLAN ONLY — ZERO P2 COMPUTATIONAL OUTPUTS.\n"
        " * WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED.\n"
        " */\n"
        f"window.V3_PLANNER_DATA_RAW_JSON = {raw_literal};\n"
    )


def generate_all(*, ucd_dir: Path | None = None) -> dict[str, str]:
    verify_frozen_repository_blobs()
    EXPLORER_DIR.mkdir(parents=True, exist_ok=True)

    if ucd_dir is not None:
        nfc_raw_bytes = build_v3_nfc_16_0_0_tables_from_ucd_dir(ucd_dir)
        NFC_TABLES_JSON_PATH.write_bytes(nfc_raw_bytes)
        nfc_raw_text = nfc_raw_bytes.decode("utf-8")
        NFC_TABLES_JS_PATH.write_text(render_nfc_tables_js(nfc_raw_text), encoding="utf-8")
    else:
        nfc_raw_bytes = NFC_TABLES_JSON_PATH.read_bytes()
        # Verify committed table before using it
        v3v.V3Nfc16Engine(raw_bytes=nfc_raw_bytes)
        nfc_raw_text = nfc_raw_bytes.decode("utf-8")

    engine = v3v.V3Nfc16Engine(raw_bytes=nfc_raw_bytes)
    bundle = v3v.build_authoritative_v3_planner_bundle(
        source_commit_sha=v3v.PINNED_SOURCE_COMMIT_SHA,
        v3_spec_blob_sha1=v3v.PINNED_V3_SPEC_BLOB_SHA1,
        engine=engine,
    )
    bundle_json_text = v3v.serialize_v3_canon_json(bundle, engine=engine)
    PLANNER_DATA_JSON_PATH.write_text(bundle_json_text, encoding="utf-8")
    PLANNER_DATA_JS_PATH.write_text(render_planner_data_js(bundle_json_text), encoding="utf-8")

    fig21_sha = bundle["assets_by_embodiment"][v3v.EMBODIMENT_FIG21][
        "projection_payload_sha256"
    ]
    figs48_sha = bundle["assets_by_embodiment"][v3v.EMBODIMENT_FIGS48][
        "projection_payload_sha256"
    ]
    return {
        "nfc_table_sha256": hashlib.sha256(nfc_raw_bytes).hexdigest(),
        "fig21_projection_payload_sha256": fig21_sha,
        "figs48_projection_payload_sha256": figs48_sha,
        "bundle_file_sha256": hashlib.sha256(bundle_json_text.encode("utf-8")).hexdigest(),
    }


def check_committed() -> None:
    """Offline CI verification gate: exact byte parity, pinned hashes, and Production Trust Root validation."""
    verify_frozen_repository_blobs()

    # 1. Verify committed V3-NFC-16.0.0 table JSON & JS wrapper
    nfc_raw_bytes = NFC_TABLES_JSON_PATH.read_bytes()
    engine = v3v.V3Nfc16Engine(raw_bytes=nfc_raw_bytes)
    nfc_raw_text = nfc_raw_bytes.decode("utf-8")
    expected_nfc_js = render_nfc_tables_js(nfc_raw_text)
    actual_nfc_js = NFC_TABLES_JS_PATH.read_text(encoding="utf-8")
    if actual_nfc_js != expected_nfc_js:
        raise RuntimeError(
            "Committed explorer/v3_nfc_16_0_0_tables.js drifted from explorer/v3_nfc_16_0_0_tables.json."
        )

    # 2. Deterministically rebuild dual-embodiment V3PlannerBundle and compare byte-for-byte
    bundle = v3v.build_authoritative_v3_planner_bundle(
        source_commit_sha=v3v.PINNED_SOURCE_COMMIT_SHA,
        v3_spec_blob_sha1=v3v.PINNED_V3_SPEC_BLOB_SHA1,
        engine=engine,
    )
    expected_bundle_json = v3v.serialize_v3_canon_json(bundle, engine=engine)
    actual_bundle_json = PLANNER_DATA_JSON_PATH.read_text(encoding="utf-8")
    if actual_bundle_json != expected_bundle_json:
        raise RuntimeError(
            "Committed explorer/v3_planner_data.json does not match deterministic projection."
        )

    expected_bundle_js = render_planner_data_js(expected_bundle_json)
    actual_bundle_js = PLANNER_DATA_JS_PATH.read_text(encoding="utf-8")
    if actual_bundle_js != expected_bundle_js:
        raise RuntimeError(
            "Committed explorer/v3_planner_data.js does not match explorer/v3_planner_data.json."
        )

    # 3. Validate committed bundle under Production Trust Root (fail-closed)
    res = v3v.validate_v3_planner_bundle_json_text(
        actual_bundle_json,
        trust_root=v3v.get_production_trust_root(),
        engine=engine,
    )
    if not res["ok"] or res["errors"]:
        raise RuntimeError(
            f"Committed V3PlannerBundle failed Production Trust Root validation: {res}"
        )

    # 4. Verify explorer/v3_planner_validator.js pins identical production trust-root constants
    js_src = PLANNER_VALIDATOR_JS_PATH.read_text(encoding="utf-8")
    for label, token in (
        ("PINNED_V3_NFC_TABLE_SHA256", v3v.PINNED_V3_NFC_TABLE_SHA256),
        ("PINNED_SOURCE_COMMIT_SHA", v3v.PINNED_SOURCE_COMMIT_SHA),
        ("PINNED_V3_SPEC_BLOB_SHA1", v3v.PINNED_V3_SPEC_BLOB_SHA1),
        (
            "FIG_21 payload SHA-256",
            v3v.PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT[v3v.EMBODIMENT_FIG21],
        ),
        (
            "FIGS_4_TO_8 payload SHA-256",
            v3v.PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT[v3v.EMBODIMENT_FIGS48],
        ),
    ):
        if token not in js_src:
            raise RuntimeError(
                f"explorer/v3_planner_validator.js missing pinned constant {label} ({token})"
            )

    print(
        "V3-A --check-committed PASSED: "
        f"v3_nfc_16_0_0_tables.json ({len(nfc_raw_bytes)} B, {v3v.PINNED_V3_NFC_TABLE_SHA256[:12]}...), "
        f"v3_planner_data.json ({len(actual_bundle_json.encode('utf-8'))} B), "
        f"FIG_21={v3v.PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT[v3v.EMBODIMENT_FIG21][:12]}..., "
        f"FIGS_4_TO_8={v3v.PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT[v3v.EMBODIMENT_FIGS48][:12]}..."
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate or verify committed V3-A planner data and pinned Unicode 16.0.0 NFC tables."
    )
    parser.add_argument(
        "--ucd-dir",
        type=Path,
        default=None,
        help="Optional directory containing verified Unicode 16.0.0 UnicodeData.txt and CompositionExclusions.txt.",
    )
    parser.add_argument(
        "--check-committed",
        action="store_true",
        help="Offline CI verification gate (zero network access; does not modify files).",
    )
    args = parser.parse_args(argv)

    if args.check_committed:
        check_committed()
        return 0

    summary = generate_all(ucd_dir=args.ucd_dir)
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
