"""Regression & fail-closed negative tests for P2 R18 CI reproducibility remediation (Issue #41).

Verifies:
1. All 4 TRACKED_SCIENTIFIC_FILES, frozen P0/P1/V1/V2 blobs, progress SVG, and committed R18
   evidence remain completely untouched (zero scientific changes).
2. CI wheel hash manifest and workflow configuration enforce pinned ubuntu-24.04, exact Python
   patch version, hash-verified binary wheels, deterministic OpenBLAS HASWELL/4-thread settings,
   unmodified R18 full regeneration gate, and >=3-slot fail-fast=false verification matrix.
3. Unmodified frozen comparator (compare_stripped_payloads) still fails closed on real force,
   GCI, and exact-reference discrepancies, and the read-only margin auditor reports accurate
   normalized diffs and remaining margins.
4. Runtime environment validator fails closed on unsupported architecture, missing AVX2/FMA,
   missing/wrong BLAS env vars, mismatched Python/package versions, non-manylinux builds,
   missing BLAS libraries, or mismatched live OpenBLAS architecture/thread counts (proving
   environment-variable presence alone is insufficient).
"""

from __future__ import annotations

from contextlib import contextmanager
import copy
import hashlib
import importlib
import json
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path

from scripts.check_p2_r18_repro_env import (
    EXPECTED_ENV_VARS,
    EXPECTED_PACKAGES,
    compute_payload_margin_audit,
    validate_pre_import_environment,
    validate_runtime_environment,
)
from scripts.run_p2_r18_full_article_study import (
    EXPECTED_FROZEN_BLOBS,
    REGEN_ATOL,
    REGEN_RTOL,
    R18_EVIDENCE_PATH,
    TRACKED_SCIENTIFIC_FILES,
    _propagated_observed_order_p_atol,
    compare_stripped_payloads,
    strip_nondeterministic_metadata,
)
try:
    from tests.test_p2_exodus_patent import (
        HISTORICAL_P2_R18_ACCEPTANCE_REVIEW_SHA256,
        HISTORICAL_P2_R18_PR11_ACCEPTED_TEST_COUNT,
        HISTORICAL_P2_R18_PR11_DESCRIPTION_SHA256,
        load_immutable_historical_p2_r18_test_count,
        validate_historical_p2_pr_description_metadata,
    )
except ModuleNotFoundError:
    from test_p2_exodus_patent import (
        HISTORICAL_P2_R18_ACCEPTANCE_REVIEW_SHA256,
        HISTORICAL_P2_R18_PR11_ACCEPTED_TEST_COUNT,
        HISTORICAL_P2_R18_PR11_DESCRIPTION_SHA256,
        load_immutable_historical_p2_r18_test_count,
        validate_historical_p2_pr_description_metadata,
    )

REPO_ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_PATH = REPO_ROOT / ".github" / "workflows" / "physics-tests.yml"
WHEEL_LOCK_PATH = REPO_ROOT / "ci" / "numerical-wheels-linux-x86_64-py312.txt"


CONTROLLED_DISCOVERY_TEMP_MODULES = (
    "test_controlled_baseline_alpha",
    "test_controlled_baseline_beta",
    "test_controlled_future_addition",
)
_SYS_MODULES_ABSENT = object()


@contextmanager
def _isolated_controlled_discovery_env(
    module_names: tuple[str, ...] = CONTROLLED_DISCOVERY_TEMP_MODULES,
):
    """Isolate temporary discovery module names in sys.modules and sys.path with exact restoration.

    Distinguishes pre-existing sys.modules entries (restored by object identity) from initially
    absent entries (removed cleanly on exit), including on exceptional exit.
    """
    saved_modules = {name: sys.modules.get(name, _SYS_MODULES_ABSENT) for name in module_names}
    orig_sys_path = list(sys.path)
    try:
        for mod_name in module_names:
            sys.modules.pop(mod_name, None)
        importlib.invalidate_caches()
        yield
    finally:
        for mod_name, previous in saved_modules.items():
            if previous is _SYS_MODULES_ABSENT:
                sys.modules.pop(mod_name, None)
            else:
                sys.modules[mod_name] = previous
        sys.path[:] = orig_sys_path
        importlib.invalidate_caches()


def _collect_unittest_ids(suite: unittest.TestSuite) -> list[str]:
    ids: list[str] = []
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            ids.extend(_collect_unittest_ids(item))
        else:
            ids.append(item.id())
    return ids


def _run_controlled_discovery_fixture_check(
    test_case: unittest.TestCase,
    pr_text: str,
) -> tuple[int, int, set[str], set[str]]:
    """Run controlled 3 -> 5 isolated discovery check with historical 357-test validation before & after."""
    expected_before_ids = {
        "test_controlled_baseline_alpha.ControlledBaselineAlphaTests.test_baseline_one",
        "test_controlled_baseline_alpha.ControlledBaselineAlphaTests.test_baseline_two",
        "test_controlled_baseline_beta.ControlledBaselineBetaTests.test_baseline_three",
    }
    expected_new_ids = {
        "test_controlled_future_addition.ControlledFutureAdditionTests.test_future_addition_a",
        "test_controlled_future_addition.ControlledFutureAdditionTests.test_future_addition_b",
    }
    with _isolated_controlled_discovery_env(CONTROLLED_DISCOVERY_TEMP_MODULES):
        with tempfile.TemporaryDirectory(prefix="p2_r18_controlled_discovery_") as td:
            td_path = Path(td)
            (td_path / "test_controlled_baseline_alpha.py").write_text(
                "import unittest\n"
                "class ControlledBaselineAlphaTests(unittest.TestCase):\n"
                "    def test_baseline_one(self): pass\n"
                "    def test_baseline_two(self): pass\n",
                encoding="utf-8",
            )
            (td_path / "test_controlled_baseline_beta.py").write_text(
                "import unittest\n"
                "class ControlledBaselineBetaTests(unittest.TestCase):\n"
                "    def test_baseline_three(self): pass\n",
                encoding="utf-8",
            )

            # Before addition: discover controlled baseline population (3 tests)
            for mod_name in CONTROLLED_DISCOVERY_TEMP_MODULES:
                sys.modules.pop(mod_name, None)
            importlib.invalidate_caches()
            before_suite = unittest.TestLoader().discover(
                td, pattern="test_*.py", top_level_dir=td
            )
            before_ids = set(_collect_unittest_ids(before_suite))
            before_count = before_suite.countTestCases()
            test_case.assertEqual(before_count, 3)
            test_case.assertEqual(before_ids, expected_before_ids)

            # Historical metadata validation passes BEFORE adding future tests
            hist_count_before = load_immutable_historical_p2_r18_test_count(str(REPO_ROOT))
            test_case.assertEqual(hist_count_before, HISTORICAL_P2_R18_PR11_ACCEPTED_TEST_COUNT)
            validate_historical_p2_pr_description_metadata(
                pr_text, expected_historical_test_count=hist_count_before
            )

            # Add a new discoverable module containing two additional tests
            (td_path / "test_controlled_future_addition.py").write_text(
                "import unittest\n"
                "class ControlledFutureAdditionTests(unittest.TestCase):\n"
                "    def test_future_addition_a(self): pass\n"
                "    def test_future_addition_b(self): pass\n",
                encoding="utf-8",
            )

            # After addition: clear cached temporary modules and rediscover with a fresh loader
            for mod_name in CONTROLLED_DISCOVERY_TEMP_MODULES:
                sys.modules.pop(mod_name, None)
            importlib.invalidate_caches()
            after_suite = unittest.TestLoader().discover(
                td, pattern="test_*.py", top_level_dir=td
            )
            after_ids = set(_collect_unittest_ids(after_suite))
            after_count = after_suite.countTestCases()
            test_case.assertEqual(after_count, before_count + 2)
            test_case.assertTrue(before_ids.issubset(after_ids))
            test_case.assertEqual(after_ids - before_ids, expected_new_ids)

            # Historical metadata validation still passes AFTER adding future tests
            hist_count_after = load_immutable_historical_p2_r18_test_count(str(REPO_ROOT))
            test_case.assertEqual(hist_count_after, HISTORICAL_P2_R18_PR11_ACCEPTED_TEST_COUNT)
            validate_historical_p2_pr_description_metadata(
                pr_text, expected_historical_test_count=hist_count_after
            )
            return before_count, after_count, before_ids, after_ids


def _valid_cpu_info() -> dict:
    return {
        "architecture": "x86_64",
        "system": "Linux",
        "model_name": "Synthetic x86_64 AVX2+FMA CPU",
        "cpu_count_logical": 4,
        "cpu_affinity": [0, 1, 2, 3],
        "cpu_affinity_count": 4,
        "has_avx2": True,
        "has_fma": True,
        "required_flags_present": {"avx2": True, "fma": True},
        "flag_count": 42,
    }


def _valid_env() -> dict:
    env = dict(EXPECTED_ENV_VARS)
    env["OPENBLAS_VERBOSE"] = "2"
    return env


def _valid_package_provenance() -> dict:
    return {
        "numpy": {
            "installed": True,
            "version": "1.26.4",
            "installer": "pip",
            "wheel_tags": ["cp312-cp312-manylinux_2_17_x86_64", "cp312-cp312-manylinux2014_x86_64"],
            "has_direct_url": False,
        },
        "scipy": {
            "installed": True,
            "version": "1.13.1",
            "installer": "pip",
            "wheel_tags": ["cp312-cp312-manylinux_2_17_x86_64", "cp312-cp312-manylinux2014_x86_64"],
            "has_direct_url": False,
        },
        "threadpoolctl": {
            "installed": True,
            "version": "3.5.0",
            "installer": "pip",
            "wheel_tags": ["py3-none-any"],
            "has_direct_url": False,
        },
    }


def _valid_threadpool_entries() -> list:
    return [
        {
            "user_api": "blas",
            "internal_api": "openblas",
            "num_threads": 4,
            "prefix": "libopenblas",
            "filepath": "/opt/venv/lib/python3.12/site-packages/numpy.libs/libopenblas64_p.so",
            "version": "0.3.23.dev",
            "threading_layer": "pthreads",
            "architecture": "Haswell",
        },
        {
            "user_api": "blas",
            "internal_api": "openblas",
            "num_threads": 4,
            "prefix": "libopenblas",
            "filepath": "/opt/venv/lib/python3.12/site-packages/scipy.libs/libopenblas.so",
            "version": "0.3.26.dev",
            "threading_layer": "pthreads",
            "architecture": "Haswell",
        },
    ]


class TestP2R18ReproducibilityEnv(unittest.TestCase):
    """Fail-closed environment, integrity, and unmodified-comparator regression tests."""

    def test_frozen_scientific_files_and_evidence_untouched(self) -> None:
        raw_evidence = R18_EVIDENCE_PATH.read_bytes()
        self.assertEqual(
            hashlib.sha256(raw_evidence).hexdigest(),
            "993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571",
        )
        parsed = json.loads(raw_evidence.decode("utf-8"))
        self.assertEqual(
            parsed["artifact_sha256"],
            "e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e",
        )
        rec_sci = parsed["payload"]["provenance"]["scientific_code_files"]
        for rel in TRACKED_SCIENTIFIC_FILES:
            blob = subprocess.check_output(
                ["git", "hash-object", rel], cwd=str(REPO_ROOT), text=True
            ).strip()
            self.assertEqual(blob, rec_sci[rel]["git_blob_sha1"], f"Scientific file {rel} modified!")
        for rel, exp_blob in EXPECTED_FROZEN_BLOBS.items():
            blob = subprocess.check_output(
                ["git", "hash-object", rel], cwd=str(REPO_ROOT), text=True
            ).strip()
            self.assertEqual(blob, exp_blob, f"Frozen blob {rel} modified!")
        svg_blob = subprocess.check_output(
            ["git", "hash-object", "assets/research-progress.svg"], cwd=str(REPO_ROOT), text=True
        ).strip()
        self.assertEqual(svg_blob, "9f4c54ad0862a985af948c26b29f69e97f2ce0f6")

    def test_wheel_lockfile_and_workflow_reproducibility_controls(self) -> None:
        lock_text = WHEEL_LOCK_PATH.read_text(encoding="utf-8")
        self.assertIn("numpy==1.26.4", lock_text)
        self.assertIn("675d61ffbfa78604709862923189bad94014bef562cc35cf61d3a07bba02a7ed", lock_text)
        self.assertIn("scipy==1.13.1", lock_text)
        self.assertIn("de3ade0e53bc1f21358aa74ff4830235d716211d7d077e340c7349bc3542e884", lock_text)
        self.assertIn("threadpoolctl==3.5.0", lock_text)
        self.assertIn("56c1e26c150397e58c4926da8eeee87533b1e32bef131bd4bf6a2f45f3185467", lock_text)

        wf_text = WORKFLOW_PATH.read_text(encoding="utf-8")
        try:
            import yaml  # type: ignore

            parsed_wf = yaml.safe_load(wf_text)
            self.assertIsInstance(parsed_wf, dict)
            self.assertIn("baseline", parsed_wf["jobs"])
            self.assertIn("r18-reproducibility-matrix", parsed_wf["jobs"])
        except ImportError:
            pass
        self.assertNotIn("ubuntu-latest", wf_text)
        self.assertIn("runs-on: ubuntu-24.04", wf_text)
        self.assertIn("python-version: '3.12.16'", wf_text)
        self.assertIn("--require-hashes --only-binary=:all: --no-deps -r ci/numerical-wheels-linux-x86_64-py312.txt", wf_text)
        self.assertIn("OPENBLAS_CORETYPE: HASWELL", wf_text)
        self.assertIn("OPENBLAS_NUM_THREADS: '4'", wf_text)
        self.assertIn("OMP_NUM_THREADS: '1'", wf_text)
        self.assertIn("MKL_NUM_THREADS: '1'", wf_text)
        self.assertIn("NUMEXPR_NUM_THREADS: '1'", wf_text)
        self.assertIn("OPENBLAS_VERBOSE: '2'", wf_text)
        self.assertIn("fail-fast: false", wf_text)
        self.assertIn("slot: [1, 2, 3]", wf_text)
        self.assertIn("python scripts/run_p2_r18_full_article_study.py --verify-full-regeneration", wf_text)

    def test_valid_runtime_environment_passes(self) -> None:
        errors = validate_runtime_environment(
            cpu_info=_valid_cpu_info(),
            env=_valid_env(),
            python_version="3.12.16",
            package_provenance=_valid_package_provenance(),
            threadpool_entries=_valid_threadpool_entries(),
            expected_python="3.12.16",
            require_manylinux_wheels=True,
        )
        self.assertEqual(errors, [])

    def test_fail_closed_on_non_x86_64_or_missing_avx2_fma(self) -> None:
        arm_cpu = _valid_cpu_info()
        arm_cpu["architecture"] = "aarch64"
        errs_arm = validate_pre_import_environment(arm_cpu, _valid_env(), "3.12.16", "3.12.16")
        self.assertTrue(any("x86_64" in e for e in errs_arm))

        no_avx2 = _valid_cpu_info()
        no_avx2["required_flags_present"] = {"avx2": False, "fma": True}
        errs_avx2 = validate_pre_import_environment(no_avx2, _valid_env(), "3.12.16", "3.12.16")
        self.assertTrue(any("avx2" in e for e in errs_avx2))

        no_fma = _valid_cpu_info()
        no_fma["required_flags_present"] = {"avx2": True, "fma": False}
        errs_fma = validate_pre_import_environment(no_fma, _valid_env(), "3.12.16", "3.12.16")
        self.assertTrue(any("fma" in e for e in errs_fma))

    def test_fail_closed_on_env_var_and_python_mismatch(self) -> None:
        for key in EXPECTED_ENV_VARS:
            bad_env = _valid_env()
            bad_env.pop(key)
            errs = validate_pre_import_environment(_valid_cpu_info(), bad_env, "3.12.16", "3.12.16")
            self.assertTrue(any(key in e for e in errs), f"Missing {key} did not fail closed")

        errs_py = validate_pre_import_environment(_valid_cpu_info(), _valid_env(), "3.12.2", "3.12.16")
        self.assertTrue(any("Python patch version mismatch" in e for e in errs_py))

    def test_fail_closed_when_env_vars_set_but_runtime_blas_mismatches(self) -> None:
        """Env-var presence alone is insufficient: live dispatched architecture & threads must match."""
        # Case A: OpenBLAS silently fell back to Core2 despite OPENBLAS_CORETYPE=HASWELL
        core2_entries = copy.deepcopy(_valid_threadpool_entries())
        core2_entries[1]["architecture"] = "Core2"
        errs_arch = validate_runtime_environment(
            _valid_cpu_info(), _valid_env(), "3.12.16", _valid_package_provenance(), core2_entries, "3.12.16", True
        )
        self.assertTrue(any("Core2" in e and "architecture" in e for e in errs_arch))

        # Case B: Thread count mismatch (1 instead of 4)
        t1_entries = copy.deepcopy(_valid_threadpool_entries())
        t1_entries[0]["num_threads"] = 1
        errs_thr = validate_runtime_environment(
            _valid_cpu_info(), _valid_env(), "3.12.16", _valid_package_provenance(), t1_entries, "3.12.16", True
        )
        self.assertTrue(any("num_threads" in e for e in errs_thr))

        # Case C: Non-OpenBLAS backend (e.g. MKL / Accelerate)
        mkl_entries = copy.deepcopy(_valid_threadpool_entries())
        mkl_entries[0]["internal_api"] = "mkl"
        errs_api = validate_runtime_environment(
            _valid_cpu_info(), _valid_env(), "3.12.16", _valid_package_provenance(), mkl_entries, "3.12.16", True
        )
        self.assertTrue(any("openblas" in e for e in errs_api))

        # Case D: No BLAS libraries detected at all
        errs_empty = validate_runtime_environment(
            _valid_cpu_info(), _valid_env(), "3.12.16", _valid_package_provenance(), [], "3.12.16", True
        )
        self.assertTrue(any("No active BLAS" in e for e in errs_empty))

    def test_fail_closed_on_package_version_or_non_manylinux_source_build(self) -> None:
        bad_ver = _valid_package_provenance()
        bad_ver["numpy"]["version"] = "2.0.0"
        errs_ver = validate_runtime_environment(
            _valid_cpu_info(), _valid_env(), "3.12.16", bad_ver, _valid_threadpool_entries(), "3.12.16", True
        )
        self.assertTrue(any("numpy" in e and "version mismatch" in e for e in errs_ver))

        src_build = _valid_package_provenance()
        src_build["scipy"]["wheel_tags"] = ["cp312-cp312-linux_x86_64"]
        errs_src = validate_runtime_environment(
            _valid_cpu_info(), _valid_env(), "3.12.16", src_build, _valid_threadpool_entries(), "3.12.16", True
        )
        self.assertTrue(any("manylinux" in e for e in errs_src))

    def test_unmodified_frozen_comparator_rejects_real_force_and_gci_regressions(self) -> None:
        committed = json.loads(R18_EVIDENCE_PATH.read_text(encoding="utf-8"))
        exp = strip_nondeterministic_metadata(committed["payload"])

        # 1. Exact identity produces 0 diffs and 0.0 max normalized diff
        self.assertEqual(
            compare_stripped_payloads(exp, copy.deepcopy(exp), path="full_regeneration", allow_propagated_order_p_tol=True),
            [],
        )
        clean_audit = compute_payload_margin_audit(exp, copy.deepcopy(exp), REGEN_RTOL, REGEN_ATOL, _propagated_observed_order_p_atol)
        self.assertEqual(clean_audit["failing_fields_count"], 0)
        self.assertEqual(clean_audit["max_normalized_diff"], 0.0)
        self.assertEqual(clean_audit["min_remaining_margin_fraction"], 1.0)

        # 2. Real raw force perturbation (> REGEN_RTOL = 1e-7) MUST fail closed
        tampered_force = copy.deepcopy(exp)
        tampered_force["fig21_101p6mm_full_article_convergence"]["solves"][2]["blade_force_x_n"] += 1e-6
        diffs_force = compare_stripped_payloads(
            exp, tampered_force, path="full_regeneration", allow_propagated_order_p_tol=True
        )
        self.assertEqual(len(diffs_force), 1)
        self.assertIn("blade_force_x_n", diffs_force[0])

        # 3. Historical 3.946e-10 N GCI discrepancy MUST still fail closed on the unmodified comparator
        tampered_gci = copy.deepcopy(exp)
        tampered_gci["central_discrimination_gate_evaluation"]["uncertainty_budget_summary"]["axial_study_provenance"][
            "per_body_records"
        ]["blade_virtual_work"]["gci_error_estimate_n"] -= 3.9463206053663713e-10
        diffs_gci = compare_stripped_payloads(
            exp, tampered_gci, path="full_regeneration", allow_propagated_order_p_tol=True
        )
        self.assertEqual(len(diffs_gci), 1)
        self.assertIn("blade_virtual_work.gci_error_estimate_n", diffs_gci[0])

        audit_gci = compute_payload_margin_audit(
            exp, tampered_gci, REGEN_RTOL, REGEN_ATOL, _propagated_observed_order_p_atol
        )
        self.assertEqual(audit_gci["failing_fields_count"], 1)
        self.assertGreater(audit_gci["max_normalized_diff"], 1.07)
        self.assertLess(audit_gci["min_remaining_margin_fraction"], 0.0)

    def test_p2r18_rep_r1_f1_historical_pr_metadata_provenance_and_regressions(self) -> None:
        """P2R18-REP-R1-F1: Historical 357-test provenance passes, stale counts fail, future tests do not break it."""
        pr_desc_path = REPO_ROOT / "docs" / "PR_DESCRIPTION.md"
        raw_pr_bytes = pr_desc_path.read_bytes()
        self.assertEqual(
            hashlib.sha256(raw_pr_bytes).hexdigest(),
            HISTORICAL_P2_R18_PR11_DESCRIPTION_SHA256,
            "docs/PR_DESCRIPTION.md must remain untouched",
        )
        pr_text = raw_pr_bytes.decode("utf-8")

        # 1. Correct historical metadata passes against immutable R18 acceptance archive (357 tests)
        hist_count = load_immutable_historical_p2_r18_test_count(str(REPO_ROOT))
        self.assertEqual(hist_count, HISTORICAL_P2_R18_PR11_ACCEPTED_TEST_COUNT)
        self.assertEqual(hist_count, 357)
        validate_historical_p2_pr_description_metadata(
            pr_text, expected_historical_test_count=hist_count
        )

        # 2. Incorrect historical test-count metadata fails closed
        for bad_pr_text in (
            pr_text.replace("357 tests passed", "365 tests passed"),
            pr_text.replace("357 tests passed", "356 tests passed"),
            pr_text.replace("357 tests passed", "all tests passed"),
            pr_text + "\n- Conflicting duplicate claim: 365 tests passed\n",
        ):
            with self.assertRaises(AssertionError):
                validate_historical_p2_pr_description_metadata(
                    bad_pr_text, expected_historical_test_count=hist_count
                )

        # Tampered immutable archive also fails closed
        with tempfile.TemporaryDirectory() as td:
            fake_rev = Path(td) / "docs" / "reviews" / "2026-12-09-P2-CHATGPT-R18-ACCEPTANCE-REVIEW.md"
            fake_rev.parent.mkdir(parents=True, exist_ok=True)
            fake_rev.write_text("reported 365 tests", encoding="utf-8")
            self.assertNotEqual(
                hashlib.sha256(fake_rev.read_bytes()).hexdigest(),
                HISTORICAL_P2_R18_ACCEPTANCE_REVIEW_SHA256,
            )
            with self.assertRaises(AssertionError):
                load_immutable_historical_p2_r18_test_count(td)

        # 3. Controlled isolated discovery fixture (P2R18-REP-R2-F1, R2-F2, R3-F1):
        #    Demonstrates an exact 3 -> 5 (+2) increase in discovered test population inside an
        #    isolated temporary directory without touching tracked tests/, restoring pre-existing
        #    sys.modules entries by object identity, removing initially absent temporary entries,
        #    restoring sys.path, and never coupling immutable historical metadata to any repo floor.
        before_count, after_count, _before_ids, _after_ids = (
            _run_controlled_discovery_fixture_check(self, pr_text)
        )
        self.assertEqual((before_count, after_count), (3, 5))

        # 4. Existing unrelated adversarial metadata rejection behavior remains intact
        adversarial_mutations = (
            pr_text + "\nMeasured in high vacuum.\n",
            pr_text + "\nOverlap O = 2.0 in.\n",
            pr_text.replace("W_{\\text{gnd}} = 2.0", "W_width = 2.0"),
            pr_text.replace("O = 0.0", "O = unspecified"),
            pr_text.replace("NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION", "RESOLVED"),
        )
        for mutated in adversarial_mutations:
            with self.assertRaises(AssertionError):
                validate_historical_p2_pr_description_metadata(
                    mutated, expected_historical_test_count=hist_count
                )

    def test_p2r18_rep_r3_f1_controlled_discovery_restores_preexisting_modules_and_handles_exceptions(
        self,
    ) -> None:
        """P2R18-REP-R3-F1: Pre-existing sys.modules entries survive by identity, absent entries stay absent, and cleanup holds on exception."""
        pr_text = (REPO_ROOT / "docs" / "PR_DESCRIPTION.md").read_text(encoding="utf-8")
        sentinel = types.ModuleType("test_controlled_baseline_alpha")
        sentinel.sentinel_marker = "preexisting_owner_module"  # type: ignore[attr-defined]

        # Capture outer state cleanly in case anything was already loaded
        outer_saved = {
            name: sys.modules.get(name, _SYS_MODULES_ABSENT)
            for name in CONTROLLED_DISCOVERY_TEMP_MODULES
        }
        outer_path = list(sys.path)
        try:
            sys.modules["test_controlled_baseline_alpha"] = sentinel
            sys.modules.pop("test_controlled_baseline_beta", None)
            sys.modules.pop("test_controlled_future_addition", None)
            path_before_normal = list(sys.path)

            # 1. Normal execution: 3 -> 5 discovery & 357 historical check preserve pre-existing sentinel
            before_count, after_count, before_ids, after_ids = (
                _run_controlled_discovery_fixture_check(self, pr_text)
            )
            self.assertEqual(before_count, 3)
            self.assertEqual(after_count, 5)
            self.assertEqual(len(before_ids), 3)
            self.assertEqual(len(after_ids), 5)
            self.assertIn("test_controlled_baseline_alpha", sys.modules)
            self.assertIs(sys.modules["test_controlled_baseline_alpha"], sentinel)
            self.assertNotIn("test_controlled_baseline_beta", sys.modules)
            self.assertNotIn("test_controlled_future_addition", sys.modules)
            self.assertEqual(sys.path, path_before_normal)

            # 2. Exceptional exit: cleanup still restores pre-existing sentinel, removes absent modules, and restores sys.path
            path_before_exc = list(sys.path)
            with self.assertRaises(RuntimeError):
                with _isolated_controlled_discovery_env(CONTROLLED_DISCOVERY_TEMP_MODULES):
                    sys.path.insert(0, "/nonexistent/p2_r18_r4_temp_path")
                    sys.modules["test_controlled_baseline_alpha"] = types.ModuleType(
                        "test_controlled_baseline_alpha"
                    )
                    sys.modules["test_controlled_baseline_beta"] = types.ModuleType(
                        "test_controlled_baseline_beta"
                    )
                    sys.modules["test_controlled_future_addition"] = types.ModuleType(
                        "test_controlled_future_addition"
                    )
                    raise RuntimeError("simulated controlled discovery exception")

            self.assertIn("test_controlled_baseline_alpha", sys.modules)
            self.assertIs(sys.modules["test_controlled_baseline_alpha"], sentinel)
            self.assertNotIn("test_controlled_baseline_beta", sys.modules)
            self.assertNotIn("test_controlled_future_addition", sys.modules)
            self.assertEqual(sys.path, path_before_exc)
        finally:
            for mod_name, previous in outer_saved.items():
                if previous is _SYS_MODULES_ABSENT:
                    sys.modules.pop(mod_name, None)
                else:
                    sys.modules[mod_name] = previous
            sys.path[:] = outer_path
            importlib.invalidate_caches()


if __name__ == "__main__":
    unittest.main()
