# Predeclared P2 R17 Scoped Scientific Remediation Plan (`P2-R16-F1` ONLY)

- **Date:** `2026-12-07`
- **Repository:** `aguacatero/scalar-wave-viz`
- **Draft PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11) (`OPEN / DRAFT / UNMERGED`, branch `p2-patent-geometry-exodus-2026-10-25`)
- **Governing Issue:** [#7](https://github.com/aguacatero/scalar-wave-viz/issues/7) (`OPEN`)
- **Governing Independent Review:** [ChatGPT Independent P2 R16 Review #6233676603](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6233676603) (archived verbatim in `docs/reviews/2026-12-07-P2-CHATGPT-R16-REVIEW.md`; reviewed HEAD `fd3bf4cc89c7d55552cfb796d3b00c3a45b52d5f`, scientific code SHA `e85b62bc85f3f10488cd5e3d0753f4d57f365756`)
- **Verdict:** `CHANGES REQUIRED — P2 SCIENTIFIC BASELINE NOT ACCEPTED` (`0 HIGH, 1 MEDIUM/BLOCKING, 0 LOW` — `P2-R16-F1`)
- **Authorized Scope:** Remediate **`P2-R16-F1` ONLY**. Preserve all closed R12–R16 protections (including the R15 false exact-zero fix), ordinary finest-triplet Richardson mathematics, all four frozen Git blobs, all seven historical evidence artifacts (`R10`–`R16`), and unchanged FIG. 21 physical solver observables (`Δ = 0.0`).
- **Operating Mode:** `MANUAL-ONLY` (stop cleanly at `P2_R17=AWAITING_INDEPENDENT_SCIENTIFIC_REVIEW`; no merge, no P3–P4/V3–V4 advancement, no physical construction authorization).

---

## 1. Executed Phase 1 RED Reproductions Against Untouched R16 (`e85b62bc85f3f10488cd5e3d0753f4d57f365756`)

All counterexamples and negative controls were executed live against untouched R16 before any code changes:

| # | Counterexample Executed Against Untouched R16 | Executed Live RED Output | Defect Confirmed |
| --- | --- | --- | --- |
| **RED-1 (`5e-16`)** | Short typed applicability tuple `per_level_solves[:2]` with `(5e-16, 0.0)` vs complete 4-level zero caller sequence | `vr_reject=insufficient_per_level_solve_evidence`, `vr_max=None`, `status=UNQUALIFIED_UNVERIFIED_REFERENCE_APPLICABILITY`, `total_err=None`, `diag_env=0.0` | Early count guard returns `max_lvl_res=None` before scanning typed entries, discarding `5e-16 N`! |
| **RED-2 (`5e-16`)** | Caller residual sequence `(None, 5e-16, 0.0, 0.0)` with complete zero applicability context | `status=UNQUALIFIED_INVALID_SOLVER_RESIDUAL_EVIDENCE`, `total_err=None`, `diag_env=0.0` | Caller validation stops at `None` (`break`), losing `5e-16 N` from both `total_err` and `diag_env`! |
| **RED-3 (`5e-16`)** | Caller residual sequence `(5e-16, None, 0.0, 0.0)` with complete zero applicability context | `status=UNQUALIFIED_INVALID_SOLVER_RESIDUAL_EVIDENCE`, `total_err=None`, `diag_env=0.0` | Invalid-evidence return discards collected `5e-16 N` from both `total_err` and `diag_env`! |
| **RED-4 (`1e-17` & `1e-30`)** | Sub-femto-Newton equivalents (`1e-17 N`, `1e-30 N`) across short applicability tuple, `(None, eps, 0, 0)`, and `(eps, None, 0, 0)` | All 6 cases return `vr_max=None` (short tuple) and `total_err=None`, `diag_env=0.0` | Same diagnostic loss on sub-femto-Newton `1e-17 N` and `1e-30 N`! |
| **Control (all-zero incomplete)** | Short all-zero tuple `(0.0, 0.0)` and caller `(None, 0.0, 0.0, 0.0)` | `vr_max=None`, `total_err=None`, `validated=False` | Null/unknown semantics for incomplete all-zero evidence (must be preserved!). |

---

## 2. Scoped Implementation Design (`P2-R16-F1` ONLY)

### 2.1 `exodus_conforming_3d.py`

1. **Separate completeness from observed residual maximum via `_extract_applicability_residual_diagnostics(per_level_solves)`:**
   - Scan recognizable `PerLevelSolveEvidence` entries whenever `per_level_solves` is a `tuple` or `list` — even when `len < 3`, even when container is a `list`, and even when other entries are malformed or invalid!
   - Collect every valid finite non-negative residual (`_safe_finite_float(lvl.solver_residual_force_n) >= 0.0`).
   - Track two separate values:
     - `per_level_residual_evidence_complete: bool` (`True` ONLY when `isinstance(per_level_solves, tuple)` AND `len >= 3` AND all entries are `PerLevelSolveEvidence` AND all residuals are valid finite `>= 0.0`).
     - `max_per_level_residual_n: Optional[float]`:
       - When complete: `float(max(valid_residuals))` (`0.0` or `> 0.0`).
       - When incomplete AND any valid residual `> 0.0`: `float(max(valid_residuals))` (preserves valid nonzero observation!).
       - When incomplete AND all valid residuals are `0.0` (or none valid): `None` (never fabricates `0.0` for incomplete all-zero evidence!).
   - Add `per_level_residual_evidence_complete: bool = False` to `TrustedExactReferenceVerificationResult`.
   - Run `_extract_applicability_residual_diagnostics(ctx.per_level_solves)` immediately upon validating `isinstance(ctx, EvaluatedReferenceApplicabilityContext)` so ALL early rejection paths (including `insufficient_per_level_solve_evidence`, `malformed_per_level_solve`, and metadata mismatches) retain both `max_lvl_res` and `res_complete`.
2. **Scan ALL caller residuals without stopping at the first invalid entry in `compute_multilevel_convergence_metrics(...)`:**
   - Iterate through every entry of `solver_residual_forces_n` (NO early `break`), collecting all valid finite non-negative residuals into `valid_caller_residuals` and recording all invalid positions in `invalid_caller_indices`.
   - Separate `caller_res_complete = (len(invalid_caller_indices) == 0)` from `max_valid_caller_res = float(max(valid_caller_residuals)) if valid_caller_residuals else None`.
   - When `not caller_res_complete` (and also when `solver_residual_forces_n is None`):
     - Also inspect `evaluated_applicability_context.per_level_solves` (if typed) via `_extract_applicability_residual_diagnostics(...)` so valid nonzero residuals on EITHER side (or max across BOTH sides!) are preserved.
     - Compute `partial_observed_max_res` from strictly positive (`> 0.0`) valid observations across caller and applicability sides; keep `None` if all valid observations are `0.0` or absent.
     - When `partial_observed_max_res is not None`:
       - Retain `diagnostic_finest_envelope_n = float(max(diag_envelope, bias_preview, partial_observed_max_res))`.
       - When `independent_exact_reference_n is not None`: retain `total_reference_comparison_error_n = float(bias_preview + partial_observed_max_res)`.
       - Label explicitly: `error_estimate_classification = "PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND"` and notes prefix `"PARTIAL OBSERVED DIAGNOSTIC ONLY (NOT A COMPLETE VALIDATED ERROR BOUND): ..."`.
     - When `partial_observed_max_res is None` (incomplete all-zero evidence):
       - Retain `total_reference_comparison_error_n = None` (unknown/null semantics), `is_validated_bound = False`, `is_asymptotic_qualified = False`, `gci_error_estimate_n = None`.
3. **In `compute_multilevel_convergence_metrics(...)` exact-reference failure path (complete caller, incomplete applicability):**
   - Use `has_complete_app_residual = bool(v_res.per_level_residual_evidence_complete)` strictly separated from `v_res.max_per_level_residual_n`.
   - When `not has_complete_app_residual` and a valid nonzero observation exists on either side (or nonzero bias/ref uncertainty): preserve exact `total_reference_comparison_error_n` AND tag `error_estimate_classification = "PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND"` and partial-diagnostic notes; when incomplete all-zero, keep `total_reference_comparison_error_n = None`.
   - Keep `is_true_exact_zero` strictly requiring `has_complete_app_residual is True` AND `app_max_res == 0.0` AND `max_res_all_caller == 0.0` AND `effective_max_res == 0.0`.
   - Preserve ordinary finest-triplet Richardson mathematics completely unchanged.

### 2.2 Governing Review, Tests, Evidence & CI

1. Update `CURRENT_GOVERNING_REVIEW = "P2_R16_REMEDIATION"` in `exodus_hypothesis_evaluator.py`, historical test assertions, and `.github/workflows/physics-tests.yml` (R10–R16 immutability + mandatory R17 `--verify-full-regeneration`).
2. Create `tests/test_p2_r17_remediation.py` with exact `rtol=0.0, atol=0.0` assertions covering all Phase 3 requirements.
3. Create `scripts/run_p2_r17_full_article_study.py` and generate `docs/evidence/p2_r17_full_article_evidence.json` directly from Commit 1, verifying live exact adversarial regression cases (including `5e-16`, `1e-17`, `1e-30`, both-side maxima, and strict tamper checks), R10–R16 immutability, R16-to-R17 physical invariance (`Δ = 0.0`), and all 4 frozen blobs.
