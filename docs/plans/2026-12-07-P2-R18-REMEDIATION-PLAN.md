# Predeclared P2 R18 Scoped Scientific Remediation Plan (`P2-R17-F1` ONLY)

- **Date:** `2026-12-07`
- **Repository:** `aguacatero/scalar-wave-viz`
- **Draft PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11) (`OPEN / DRAFT / UNMERGED`, branch `p2-patent-geometry-exodus-2026-10-25`)
- **Governing Issue:** [#7](https://github.com/aguacatero/scalar-wave-viz/issues/7) (`OPEN`)
- **Governing Independent Review:** [ChatGPT Independent P2 R17 Review #6234194662](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6234194662) (archived verbatim in `docs/reviews/2026-12-07-P2-CHATGPT-R17-REVIEW.md`; reviewed HEAD `08ac69eaefceb41e4ce133c14ccb601f453819b2`, scientific implementation SHA `752173952df22910808e9235eba07974df414a1e`)
- **Verdict:** `CHANGES REQUIRED — P2 SCIENTIFIC BASELINE NOT ACCEPTED` (`0 HIGH, 1 MEDIUM/BLOCKING, 0 LOW` — `P2-R17-F1`)
- **Authorized Scope:** Remediate **`P2-R17-F1` ONLY**. Preserve all closed R12–R17 protections, ordinary finest-triplet Richardson mathematics, all four frozen Git blobs, all eight historical evidence artifacts (`R10`–`R17`), and unchanged FIG. 21 physical solver observables (`Δ = 0.0`).
- **Operating Mode:** `MANUAL-ONLY` (stop cleanly at `P2_R18=AWAITING_INDEPENDENT_SCIENTIFIC_REVIEW`; no merge, no self-approval, no P3–P4/V3–V4 advancement, no physical construction authorization).

---

## 1. Executed Phase 3 RED Reproductions Against Untouched R17 (`752173952df22910808e9235eba07974df414a1e`)

All counterexamples were executed live against untouched R17 before any code modifications:

| # | Counterexample Executed Against Untouched R17 | Executed Live RED Output | Defect Confirmed |
| --- | --- | --- | --- |
| **RED-1 (3 vs 4 all-zero)** | Canonically hashed 3-level applicability ctx `(0.008, 0.004, 0.002)` all-zero vs 4-level caller `(0.008, 0.004, 0.002, 0.001)` all-zero, literal `True` | Verifier: `reject_reason=per_level_solve_count_mismatch`, `complete=True`, `max_res=0.0`; Metrics: `UNQUALIFIED_UNVERIFIED_REFERENCE_APPLICABILITY`, `validated=False`, `total_err=0.0`, `err_cls=OBSERVED_ZERO_VARIATION_UNVERIFIED_REFERENCE_OR_APPLICABILITY` | Cardinality-mismatched 3-of-4 applicability incorrectly reported as complete (`complete=True`) and emitted `max_res=0.0` & `total_err=0.0` instead of `None`! |
| **RED-2 (3 vs 4 nonzero `5e-16`, `1e-17`, `1e-30`)** | Canonically hashed 3-level ctx with first residual `eps ∈ {5e-16, 1e-17, 1e-30}` vs 4-level all-zero caller | All 3: Verifier `complete=True, max_res=eps`; Metrics `total_err=eps`, `err_cls=OBSERVED_ZERO_VARIATION_UNVERIFIED_REFERENCE_OR_APPLICABILITY` | Magnitude survived, but cardinality-mismatched applicability was misclassified as complete instead of `PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND`! |
| **RED-3 (Early mode rejection, 3 vs 4 all-zero)** | 3-level all-zero ctx vs 4-level all-zero caller with `allow_synthetic_exact_reference_fixture="false"` | `UNQUALIFIED_INVALID_VERIFICATION_MODE`, `total_err=0.0`, `err_cls=MALFORMED_VERIFICATION_MODE_REJECTED_FAIL_CLOSED` | Early mode rejection emitted `total_err=0.0` despite cardinality-incomplete applicability! |
| **RED-4 (Early tolerance rejection, 3 vs 4 all-zero)** | 3-level all-zero ctx vs 4-level all-zero caller with `exact_reference_tol_n=1.0` | `UNQUALIFIED_INVALID_OR_EXCESSIVE_REFERENCE_TOLERANCE`, `total_err=0.0`, `err_cls=OBSERVED_ZERO_VARIATION_INVALID_OR_EXCESSIVE_TOLERANCE` | Early tolerance rejection emitted `total_err=0.0` despite cardinality-incomplete applicability! |

---

## 2. Minimal Generalized Implementation Design (`P2-R17-F1` ONLY)

### 2.1 `exodus_conforming_3d.py`

1. **Distinguish three concepts inside `_extract_applicability_residual_diagnostics(per_level_solves, expected_num_levels=None)`:**
   - **Concept 1 — Local structural validity:** `isinstance(per_level_solves, tuple)` AND `len >= 3` AND all entries are `PerLevelSolveEvidence` AND all residuals are finite non-negative floats.
   - **Concept 2 — Complete coverage of the evaluated solve sequence (`has_complete_coverage`):** `local_structurally_valid` AND `expected_num_levels is not None` AND `expected_num_levels >= 3` AND `len(per_level_solves) == expected_num_levels`. Never infer completeness from `len >= 3` alone!
   - **Concept 3 — Observed valid residual maximum (`diagnostic_max_res`):**
     - When `has_complete_coverage` is `True`: `float(max(valid_residuals))` (`0.0` or `> 0.0`).
     - When `has_complete_coverage` is `False` AND any valid residual `> 0.0`: `float(max(valid_residuals))` (exact positive observation preserved!).
     - When `has_complete_coverage` is `False` AND all observed valid residuals are `0.0` or none valid: `None` (unknown/null semantics preserved!).
2. **In `verify_trusted_exact_reference(...)`:**
   - Compute `expected_num_levels` from `(grid_spacings_m, values_n, solver_residual_forces_n)` ONLY when all three caller sequences are complete matching lists/tuples of length `>= 3`; otherwise `expected_num_levels = None`.
   - Call `_extract_applicability_residual_diagnostics(ctx.per_level_solves, expected_num_levels=expected_num_levels)` up front so EVERY early rejection path (including `per_level_solve_count_mismatch`, `missing_or_partial_evaluated_solve_sequences`, `insufficient_per_level_solve_evidence`, digest mismatch, metadata mismatch, mode error) propagates accurate `per_level_residual_evidence_complete = False` on ANY cardinality mismatch (`2 vs 4`, `3 vs 4`, `4 vs 5`, `4 vs 3`, etc.) while retaining exact positive residuals and returning `None` for incomplete all-zero evidence.
3. **In `compute_multilevel_convergence_metrics(...)`:**
   - Compute applicability coverage up front against `expected_num_levels = len(v_arr)` for ALL early rejection paths:
     - `solver_residual_forces_n is None` (missing caller residuals),
     - `invalid_caller_indices` (invalid caller entries before/after positive residuals),
     - `ref_val is None` (invalid reference value),
     - `not tol_valid or tol_val is None` (early tolerance rejection),
     - `not mode_valid` (early malformed mode rejection),
     - Post-verifier rejection path.
   - On EVERY path where coverage is incomplete or mismatched:
     - Incomplete all-zero evidence (zero bias, zero caller residual, no positive applicability residual) retains `total_reference_comparison_error_n = None` (never emits `0.0`!).
     - Any positive residual observation on caller side, applicability side, or both retains exact `max(caller_valid, app_valid)` and carries `error_estimate_classification = "PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND"` with explicit partial-diagnostic notes.
   - Preserve matching-cardinality 3/4/5-level synthetic positive controls, default production-strict rejection, ordinary finest-triplet Richardson convergence (`p_obs = 2.0`), and downstream synthetic isolation completely unchanged.

### 2.2 Governing Review, Tests, Evidence & CI

1. Update `CURRENT_GOVERNING_REVIEW = "P2_R17_REMEDIATION"` in `exodus_hypothesis_evaluator.py`, historical test assertions, and `.github/workflows/physics-tests.yml` (R10–R17 immutability + mandatory R18 `--verify-full-regeneration`).
2. Create `tests/test_p2_r18_remediation.py` covering every single case in Section 5 with exact `rtol=0.0, atol=0.0` assertions.
3. Create `scripts/run_p2_r18_full_article_study.py` and generate `docs/evidence/p2_r18_full_article_evidence.json` from Commit 1 with dual-SHA provenance, 46+ live exact-reference adversarial cases checked at `rtol=0.0, atol=0.0`, tamper rejection (nonzero-to-null, nonzero-to-zero, older SHA), R10–R17 immutability, R17-to-R18 physical invariance (`Δ = 0.0`), and all 4 frozen blobs unchanged.
