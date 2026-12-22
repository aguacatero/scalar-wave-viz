#!/usr/bin/env python3
"""Read-only fail-closed CI execution-environment verification & supplemental R18 margin audit.

Scoped strictly to Issue #41 (P2 R18 recurring cross-runner numerical reproducibility
technical debt). Does NOT modify any scientific solver, frozen evidence artifact, or
acceptance tolerance.
"""

from __future__ import annotations

import argparse
import importlib.metadata as importlib_metadata
import json
import math
import os
import platform
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

REPO_ROOT = Path(__file__).resolve().parents[1]

EXPECTED_ENV_VARS: Dict[str, str] = {
    "OPENBLAS_CORETYPE": "HASWELL",
    "OPENBLAS_NUM_THREADS": "4",
    "OMP_NUM_THREADS": "1",
    "MKL_NUM_THREADS": "1",
    "NUMEXPR_NUM_THREADS": "1",
}

EXPECTED_PACKAGES: Dict[str, str] = {
    "numpy": "1.26.4",
    "scipy": "1.13.1",
    "threadpoolctl": "3.5.0",
}

REQUIRED_CPU_FLAGS: Tuple[str, ...] = ("avx2", "fma")
EXPECTED_OPENBLAS_ARCH = "haswell"
EXPECTED_OPENBLAS_THREADS = 4


def collect_cpu_info() -> Dict[str, Any]:
    """Collect host architecture, CPU model, flags, core count, and scheduler affinity."""
    arch = platform.machine()
    system = platform.system()
    model_name: Optional[str] = None
    flags: List[str] = []

    if system == "Linux":
        cpuinfo_path = Path("/proc/cpuinfo")
        if cpuinfo_path.exists():
            text = cpuinfo_path.read_text(encoding="utf-8", errors="replace")
            for line in text.splitlines():
                if line.startswith("model name") and model_name is None:
                    _, _, rhs = line.partition(":")
                    model_name = rhs.strip()
                elif line.startswith("flags") and not flags:
                    _, _, rhs = line.partition(":")
                    flags = sorted({tok.strip().lower() for tok in rhs.split() if tok.strip()})
                if model_name is not None and flags:
                    break
    elif system == "Darwin":
        try:
            model_name = subprocess.check_output(
                ["sysctl", "-n", "machdep.cpu.brand_string"], text=True
            ).strip()
        except Exception:
            model_name = None
        flag_set = set()
        for key in ("machdep.cpu.features", "machdep.cpu.leaf7_features"):
            try:
                out = subprocess.check_output(["sysctl", "-n", key], text=True).strip()
                flag_set.update(tok.strip().lower() for tok in out.split() if tok.strip())
            except Exception:
                pass
        flags = sorted(flag_set)

    affinity: Optional[List[int]] = None
    if hasattr(os, "sched_getaffinity"):
        try:
            affinity = sorted(os.sched_getaffinity(0))
        except Exception:
            affinity = None

    return {
        "architecture": arch,
        "system": system,
        "platform": platform.platform(),
        "model_name": model_name,
        "cpu_count_logical": os.cpu_count(),
        "cpu_affinity": affinity,
        "cpu_affinity_count": len(affinity) if affinity is not None else None,
        "has_avx2": "avx2" in flags,
        "has_fma": "fma" in flags,
        "required_flags_present": {f: (f in flags) for f in REQUIRED_CPU_FLAGS},
        "flag_count": len(flags),
    }


def collect_runner_metadata(env: Optional[Mapping[str, str]] = None) -> Dict[str, Any]:
    """Collect non-secret GitHub Actions / host runner metadata from environment."""
    e = os.environ if env is None else env
    keys = (
        "ImageOS",
        "ImageVersion",
        "RUNNER_OS",
        "RUNNER_ARCH",
        "RUNNER_NAME",
        "GITHUB_RUN_ID",
        "GITHUB_RUN_ATTEMPT",
        "GITHUB_JOB",
        "GITHUB_SHA",
        "GITHUB_EVENT_NAME",
        "OPENBLAS_CORETYPE",
        "OPENBLAS_NUM_THREADS",
        "OMP_NUM_THREADS",
        "MKL_NUM_THREADS",
        "NUMEXPR_NUM_THREADS",
        "OPENBLAS_VERBOSE",
    )
    return {k: e.get(k) for k in keys}


def collect_wheel_provenance(packages: Sequence[str] = ("numpy", "scipy", "threadpoolctl")) -> Dict[str, Any]:
    """Inspect installed package versions, installers, and WHEEL tags via importlib.metadata."""
    info: Dict[str, Any] = {}
    for pkg in packages:
        try:
            dist = importlib_metadata.distribution(pkg)
            wheel_text = dist.read_text("WHEEL") or ""
            tags = [
                line.split(":", 1)[1].strip()
                for line in wheel_text.splitlines()
                if line.startswith("Tag:")
            ]
            installer = (dist.read_text("INSTALLER") or "").strip() or None
            direct_url_raw = dist.read_text("direct_url.json")
            info[pkg] = {
                "installed": True,
                "version": dist.version,
                "installer": installer,
                "wheel_tags": tags,
                "has_direct_url": direct_url_raw is not None,
            }
        except importlib_metadata.PackageNotFoundError:
            info[pkg] = {"installed": False, "version": None, "installer": None, "wheel_tags": [], "has_direct_url": False}
    return info


def validate_pre_import_environment(
    cpu_info: Mapping[str, Any],
    env: Mapping[str, str],
    python_version: str,
    expected_python: Optional[str] = None,
) -> List[str]:
    """Pure fail-closed validator for CPU architecture, AVX2+FMA flags, Python, and BLAS env vars."""
    errors: List[str] = []

    arch = str(cpu_info.get("architecture") or "")
    if arch.lower() not in ("x86_64", "amd64"):
        errors.append(f"Unsupported CPU architecture {arch!r}; x86_64 is required for pinned HASWELL kernel.")

    for flag in REQUIRED_CPU_FLAGS:
        flag_map = cpu_info.get("required_flags_present") or {}
        if not bool(flag_map.get(flag, False)):
            errors.append(f"Required CPU instruction flag {flag!r} not detected; refusing to force OPENBLAS_CORETYPE=HASWELL.")

    if expected_python is not None and python_version != expected_python:
        errors.append(f"Python patch version mismatch: actual={python_version!r} != expected={expected_python!r}.")

    for key, expected_val in EXPECTED_ENV_VARS.items():
        actual_val = env.get(key)
        if actual_val != expected_val:
            errors.append(f"Environment variable {key} mismatch: actual={actual_val!r} != expected={expected_val!r}.")

    cpu_count = cpu_info.get("cpu_count_logical")
    if not isinstance(cpu_count, int) or cpu_count < 1:
        errors.append(f"Unable to determine positive logical CPU count: {cpu_count!r}.")

    return errors


def validate_runtime_environment(
    cpu_info: Mapping[str, Any],
    env: Mapping[str, str],
    python_version: str,
    package_provenance: Mapping[str, Mapping[str, Any]],
    threadpool_entries: Sequence[Mapping[str, Any]],
    expected_python: Optional[str] = None,
    require_manylinux_wheels: bool = False,
    expected_openblas_arch: str = EXPECTED_OPENBLAS_ARCH,
    expected_openblas_threads: int = EXPECTED_OPENBLAS_THREADS,
) -> List[str]:
    """Pure fail-closed runtime validator verifying live BLAS libraries, architecture, threads, and wheels."""
    errors = validate_pre_import_environment(
        cpu_info=cpu_info,
        env=env,
        python_version=python_version,
        expected_python=expected_python,
    )

    for pkg, exp_ver in EXPECTED_PACKAGES.items():
        rec = package_provenance.get(pkg) or {}
        if not rec.get("installed"):
            errors.append(f"Required package {pkg!r} is not installed.")
            continue
        if rec.get("version") != exp_ver:
            errors.append(f"Package {pkg!r} version mismatch: actual={rec.get('version')!r} != expected={exp_ver!r}.")
        if require_manylinux_wheels and pkg in ("numpy", "scipy"):
            tags = list(rec.get("wheel_tags") or [])
            if not any(("manylinux" in t and "x86_64" in t) for t in tags):
                errors.append(
                    f"Package {pkg!r} missing verified Linux x86_64 manylinux binary wheel tag (tags={tags!r}); "
                    "possible unintended source build or wheel substitution."
                )

    blas_entries = [e for e in threadpool_entries if e.get("user_api") == "blas"]
    if not blas_entries:
        errors.append("No active BLAS runtime library detected via threadpoolctl.threadpool_info().")
        return errors

    for idx, entry in enumerate(blas_entries):
        internal_api = str(entry.get("internal_api") or "")
        arch = str(entry.get("architecture") or "")
        n_threads = entry.get("num_threads")
        filepath = str(entry.get("filepath") or "")
        version = str(entry.get("version") or "")

        if internal_api.lower() != "openblas":
            errors.append(
                f"Active BLAS library [{idx}] ({filepath!r}) uses unsupported internal_api={internal_api!r}; "
                "expected 'openblas'."
            )
        if arch.lower() != expected_openblas_arch.lower():
            errors.append(
                f"Active OpenBLAS library [{idx}] ({filepath!r}) dispatched architecture={arch!r} != "
                f"expected={expected_openblas_arch!r} (environment variable alone is insufficient)."
            )
        if n_threads != expected_openblas_threads:
            errors.append(
                f"Active OpenBLAS library [{idx}] ({filepath!r}) num_threads={n_threads!r} != "
                f"expected={expected_openblas_threads!r}."
            )
        if not filepath or not version:
            errors.append(
                f"Active OpenBLAS library [{idx}] missing filepath ({filepath!r}) or version ({version!r})."
            )

    return errors


def compute_payload_margin_audit(
    expected_stripped: Any,
    actual_stripped: Any,
    rtol: float,
    atol: float,
    propagated_p_tol_fn: Any,
) -> Dict[str, Any]:
    """Read-only recursive margin audit over all float fields without altering the frozen comparator."""
    records: List[Dict[str, Any]] = []

    def _walk(exp: Any, act: Any, path: str, child_atol: float) -> None:
        if isinstance(exp, dict) and isinstance(act, dict):
            for k in sorted(set(exp.keys()) & set(act.keys())):
                next_atol = atol
                if (
                    k == "observed_order_p"
                    and isinstance(exp[k], (int, float))
                    and isinstance(act[k], (int, float))
                    and not isinstance(exp[k], bool)
                    and not isinstance(act[k], bool)
                ):
                    next_atol = float(propagated_p_tol_fn(exp, act, rtol, atol))
                _walk(exp[k], act[k], f"{path}.{k}", next_atol)
            return
        if isinstance(exp, (list, tuple)) and isinstance(act, (list, tuple)):
            for i, (ei, ai) in enumerate(zip(exp, act)):
                _walk(ei, ai, f"{path}[{i}]", atol)
            return
        if isinstance(exp, bool) or isinstance(act, bool):
            return
        if isinstance(exp, (int, float)) and isinstance(act, (int, float)):
            fe, fa = float(exp), float(act)
            if not (math.isfinite(fe) and math.isfinite(fa)):
                records.append({
                    "path": path,
                    "expected": fe,
                    "actual": fa,
                    "abs_diff": float("inf"),
                    "effective_tol": child_atol,
                    "normalized_diff": float("inf"),
                    "remaining_margin_fraction": float("-inf"),
                })
                return
            abs_diff = abs(fe - fa)
            eff_tol = max(rtol * max(abs(fe), abs(fa)), child_atol)
            norm_diff = (abs_diff / eff_tol) if eff_tol > 0.0 else (0.0 if abs_diff == 0.0 else float("inf"))
            records.append({
                "path": path,
                "expected": fe,
                "actual": fa,
                "abs_diff": abs_diff,
                "effective_tol": eff_tol,
                "normalized_diff": norm_diff,
                "remaining_margin_fraction": 1.0 - norm_diff,
            })

    _walk(expected_stripped, actual_stripped, "full_regeneration", atol)
    records.sort(key=lambda r: (-r["normalized_diff"], r["path"]))
    max_rec = records[0] if records else None
    nonzero_count = sum(1 for r in records if r["abs_diff"] > 0.0)
    failing_count = sum(1 for r in records if r["normalized_diff"] > 1.0)
    return {
        "total_numeric_fields_audited": len(records),
        "nonzero_diff_fields": nonzero_count,
        "failing_fields_count": failing_count,
        "max_normalized_diff": max_rec["normalized_diff"] if max_rec else 0.0,
        "min_remaining_margin_fraction": max_rec["remaining_margin_fraction"] if max_rec else 1.0,
        "tightest_field": max_rec,
        "top_15_tightest_fields": records[:15],
    }


def run_pre_import(args: argparse.Namespace) -> int:
    cpu_info = collect_cpu_info()
    runner_meta = collect_runner_metadata()
    py_ver = platform.python_version()
    errors = validate_pre_import_environment(
        cpu_info=cpu_info,
        env=os.environ,
        python_version=py_ver,
        expected_python=args.expected_python,
    )
    report = {
        "mode": "pre_import",
        "python_version": py_ver,
        "cpu_info": cpu_info,
        "runner_metadata": runner_meta,
        "passed": len(errors) == 0,
        "errors": errors,
    }
    if args.output_json:
        Path(args.output_json).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    if errors:
        print(f"PRE_IMPORT_REPRO_ENV_GATE: FAIL ({len(errors)} error(s))", file=sys.stderr)
        return 1
    print("PRE_IMPORT_REPRO_ENV_GATE: PASS")
    return 0


def run_verify_runtime(args: argparse.Namespace) -> int:
    cpu_info = collect_cpu_info()
    runner_meta = collect_runner_metadata()
    py_ver = platform.python_version()

    import numpy as np
    import scipy
    import scipy.linalg
    import scipy.sparse as sp
    import scipy.sparse.linalg as spla
    import threadpoolctl

    # Warm up both NumPy and SciPy BLAS paths so all active OpenBLAS libraries are loaded
    _a = np.array([1.0, 2.0, 3.0, 4.0], dtype=float)
    _ = float(np.dot(_a, _a))
    _ = float(scipy.linalg.blas.ddot(_a, _a))
    _m = sp.csr_matrix(np.eye(2, dtype=float))
    _, _ = spla.cg(_m, np.array([1.0, 1.0], dtype=float), rtol=1e-12)

    tp_info = threadpoolctl.threadpool_info()
    pkg_prov = collect_wheel_provenance(("numpy", "scipy", "threadpoolctl", "matplotlib", "playwright"))

    try:
        np_cfg = np.show_config(mode="dicts")
    except Exception:
        np_cfg = None

    errors = validate_runtime_environment(
        cpu_info=cpu_info,
        env=os.environ,
        python_version=py_ver,
        package_provenance=pkg_prov,
        threadpool_entries=tp_info,
        expected_python=args.expected_python,
        require_manylinux_wheels=args.require_manylinux_wheels,
    )
    report = {
        "mode": "verify_runtime",
        "python_version": py_ver,
        "numpy_version": np.__version__,
        "scipy_version": scipy.__version__,
        "threadpoolctl_version": threadpoolctl.__version__,
        "cpu_info": cpu_info,
        "runner_metadata": runner_meta,
        "package_provenance": pkg_prov,
        "threadpool_info": tp_info,
        "numpy_blas_config": (np_cfg or {}).get("Build Dependencies", {}).get("blas") if isinstance(np_cfg, dict) else None,
        "passed": len(errors) == 0,
        "errors": errors,
    }
    if args.output_json:
        Path(args.output_json).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    if errors:
        print(f"RUNTIME_REPRO_ENV_GATE: FAIL ({len(errors)} error(s))", file=sys.stderr)
        return 1
    print("RUNTIME_REPRO_ENV_GATE: PASS")
    return 0


def run_audit_r18_margins(args: argparse.Namespace) -> int:
    if str(REPO_ROOT) not in sys.path:
        sys.path.insert(0, str(REPO_ROOT))
    from scripts.run_p2_r18_full_article_study import (
        REGEN_ATOL,
        REGEN_RTOL,
        R18_EVIDENCE_PATH,
        _propagated_observed_order_p_atol,
        compare_stripped_payloads,
        generate_r18_evidence,
        strip_nondeterministic_metadata,
    )

    committed = json.loads(R18_EVIDENCE_PATH.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as tmpd:
        regen = generate_r18_evidence(Path(tmpd) / "regen_r18_margin_audit.json")

    exp_stripped = strip_nondeterministic_metadata(committed["payload"])
    act_stripped = strip_nondeterministic_metadata(regen["payload"])
    exp_stripped["provenance"].pop("scientific_code_sha", None)
    act_stripped["provenance"].pop("scientific_code_sha", None)

    # Run unmodified frozen comparator first (fail closed!)
    unmodified_diffs = compare_stripped_payloads(
        exp_stripped,
        act_stripped,
        path="full_regeneration",
        rtol=REGEN_RTOL,
        atol=REGEN_ATOL,
        allow_propagated_order_p_tol=True,
    )
    margin_audit = compute_payload_margin_audit(
        expected_stripped=exp_stripped,
        actual_stripped=act_stripped,
        rtol=REGEN_RTOL,
        atol=REGEN_ATOL,
        propagated_p_tol_fn=_propagated_observed_order_p_atol,
    )
    report = {
        "mode": "audit_r18_margins",
        "runner_metadata": collect_runner_metadata(),
        "cpu_info": collect_cpu_info(),
        "unmodified_comparator_diff_count": len(unmodified_diffs),
        "unmodified_comparator_diffs": unmodified_diffs,
        "margin_audit": margin_audit,
        "passed": len(unmodified_diffs) == 0 and margin_audit["failing_fields_count"] == 0,
    }
    if args.output_json:
        Path(args.output_json).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    if not report["passed"]:
        print(
            f"R18_MARGIN_AUDIT_GATE: FAIL (unmodified_diffs={len(unmodified_diffs)})",
            file=sys.stderr,
        )
        return 1
    print(
        f"R18_MARGIN_AUDIT_GATE: PASS | max_normalized_diff={margin_audit['max_normalized_diff']:.4f} "
        f"| min_remaining_margin={margin_audit['min_remaining_margin_fraction']:.4f} "
        f"| tightest_field={margin_audit['tightest_field']['path']}"
    )
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Read-only fail-closed CI reproducibility environment & R18 margin verification."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--pre-import", action="store_true")
    group.add_argument("--verify-runtime", action="store_true")
    group.add_argument("--audit-r18-margins", action="store_true")
    parser.add_argument("--expected-python", type=str, default=None)
    parser.add_argument("--require-manylinux-wheels", action="store_true")
    parser.add_argument("--output-json", type=str, default=None)
    args = parser.parse_args()

    if args.pre_import:
        rc = run_pre_import(args)
    elif args.verify_runtime:
        rc = run_verify_runtime(args)
    else:
        rc = run_audit_r18_margins(args)
    sys.exit(rc)


if __name__ == "__main__":
    main()
