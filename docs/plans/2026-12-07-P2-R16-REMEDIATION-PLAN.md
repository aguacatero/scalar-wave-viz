# Predeclared P2 R16 Scoped Scientific Remediation Plan (`P2-R15-F1` ONLY)

- **Date:** `2026-12-07`
- **Repository:** `aguacatero/scalar-wave-viz`
- **Draft PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11) (`OPEN / DRAFT / UNMERGED`, branch `p2-patent-geometry-exodus-2026-10-25`)
- **Governing Issue:** [#7](https://github.com/aguacatero/scalar-wave-viz/issues/7) (`OPEN`)
- **Governing Independent Review:** [ChatGPT Independent P2 R15 Review #6222050451](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6222050451) (archived verbatim in `docs/reviews/2026-12-07-P2-CHATGPT-R15-REVIEW.md`; reviewed HEAD `eef07c1d89c434bdd4cdedf6c786f66d11fa137e`, scientific code SHA `ac82633477b29d30df4ef9a36661a318fe5a17fc`)
- **Verdict:** `CHANGES REQUIRED — P2 SCIENTIFIC BASELINE NOT ACCEPTED` (`1 HIGH/BLOCKING, 0 MEDIUM, 0 LOW` — `P2-R15-F1`)
- **Authorized Scope:** Remediate **`P2-R15-F1` ONLY**. Preserve all closed R12–R15 protections, R13 canonical-reference bias behavior, ordinary finest-triplet Richardson mathematics, all four frozen Git blobs, all six historical evidence artifacts (`R10`–`R15`), and unchanged FIG. 21 physical solver observables (`Δ = 0.0`).
- **Operating Mode:** `MANUAL-ONLY` (stop cleanly at `P2_R16=AWAITING_INDEPENDENT_SCIENTIFIC_REVIEW`; no merge, no P3–P4/V3–V4 advancement, no physical construction authorization).

---

## 1. Executed Phase 1 RED Reproductions Against Untouched R15 (`ac82633477b29d30df4ef9a36661a318fe5a17fc`)

All five counterexamples were executed live against untouched R15 before any code modifications:

| # | Counterexample Executed Against Untouched R15 | Executed Live RED Output | Defect Confirmed |
| --- | --- | --- | --- |
| **RED-1** | 4-level matching sequences: `hs=(0.008, 0.004, 0.002, 0.001)`, `vals=(0.0, 0.0, 0.0, 0.0)`, `res=(5e-16, 0.0, 0.0, 0.0)`, matching applicability ctx, literal `True`, `_sym_prov()`, certified synthetic classification | Verifier: `is_valid=True, max_per_level_residual_n=0.0, reject_reason=None`; Metrics: `SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED, validated=True, asymp=True, gci=0.0, total_err=0.0` | `per_level_residuals[-3:]` and `max_res_triplet` silently drop coarsest level `5e-16 N` and certify exact zero! |
| **RED-2** | 5-level matching sequences: `hs=(0.016, 0.008, 0.004, 0.002, 0.001)`, `vals=(0.0,)*5`, `res=(1e-17, 5e-16, 0.0, 0.0, 0.0)` | Metrics: `SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED, validated=True, asymp=True, gci=0.0, total_err=0.0` | Nonzero residuals at levels 0 and 1 outside finest triplet are silently discarded! |
| **RED-3** | Earlier-level applicability nonzero vs caller zero: `ctx` res `(5e-16, 0.0, 0.0, 0.0)` vs caller `(0.0, 0.0, 0.0, 0.0)` | `reject_reason=per_level_solve_evidence_contradicts_evaluated_series:0`, `vr_max_res=0.0`, `status=UNQUALIFIED_UNVERIFIED_REFERENCE_APPLICABILITY`, `total_err=0.0` | Rejected on parity, but `vr_max_res=0.0` and `total_err=0.0` lose the nonzero `5e-16 N` residual from failure diagnostics! |
| **RED-4** | Reverse earlier-level mismatch: `ctx` res `(0.0, 0.0, 0.0, 0.0)` vs caller `(5e-16, 0.0, 0.0, 0.0)` | `reject_reason=per_level_solve_evidence_contradicts_evaluated_series:0`, `vr_max_res=0.0`, `status=UNQUALIFIED_UNVERIFIED_REFERENCE_APPLICABILITY`, `total_err=0.0` | Rejected on parity, but `total_err=0.0` loses caller's nonzero `5e-16 N` residual from failure diagnostics! |
| **RED-5** | Malformed `per_level_solves` entries: `replace(ctx4_z, per_level_solves=('bad0', 'bad1', 'bad2', 'bad3'))` | Raised unhandled `AttributeError: 'str' object has no attribute 'solve_id'` | `compute_canonical_reference_applicability_sha256` accessed `.solve_id` before validating `per_level_solves` shape/types! |

---

## 2. Scoped Implementation Design (`P2-R15-F1` ONLY)

### 2.1 `exodus_conforming_3d.py`

1. **Validate `per_level_solves` shape & entry types BEFORE canonicalization (no `AttributeError`):**
   - In `compute_canonical_reference_applicability_sha256(ctx)`: validate `isinstance(ctx, EvaluatedReferenceApplicabilityContext)`, `isinstance(ctx.per_level_solves, tuple)`, and every entry `isinstance(lvl, PerLevelSolveEvidence)` (raising `TypeError` rather than `AttributeError`).
   - In `verify_trusted_exact_reference(...)`: validate `isinstance(ctx.per_level_solves, tuple)` and `len(ctx.per_level_solves) >= 3` and every entry `isinstance(lvl, PerLevelSolveEvidence)` BEFORE computing `compute_canonical_reference_applicability_sha256(ctx)` so malformed containers or entries fail closed with structured `TrustedExactReferenceVerificationResult(is_valid=False, ...)` and never leak `AttributeError`. Also catch `AttributeError` defensively alongside `(TypeError, ValueError, OverflowError)`.
2. **Complete all-level residual accounting in `verify_trusted_exact_reference(...)`:**
   - Remove the `[-3:]` slice completely (`max(per_level_residuals[-3:])` -> all supplied levels).
   - Inspect ALL entries of `ctx.per_level_solves`: collect every valid finite non-negative residual `lr_pre` (`>= 0.0`) into `per_level_residuals`.
   - Track `all_app_residuals_valid = (len(per_level_residuals) == len(ctx.per_level_solves))` and `max_valid_app_res = float(max(per_level_residuals)) if per_level_residuals else None`.
   - If ALL applicability residuals are valid, `max_lvl_res_observed = max_valid_app_res`.
   - If applicability residual evidence is incomplete/invalid (some entries invalid/negative/non-finite/malformed):
     - If ANY valid residual is strictly `> 0.0`, preserve `max_lvl_res_observed = max_valid_app_res` in failure diagnostics so nonzero residual evidence is never lost;
     - Otherwise set `max_lvl_res_observed = None` (NEVER silently substitute `0.0` for incomplete/invalid residual evidence!).
   - Propagate `max_lvl_res=max_lvl_res_observed` across ALL failure returns (`_fail(...)`) once `ctx.per_level_solves` has been parsed (including solve-count mismatch, missing/partial caller sequences, per-level mismatches, applicability failure, and supplied-vs-derived contradiction).
3. **Complete all-level caller + applicability residual accounting in `compute_multilevel_convergence_metrics(...)`:**
   - Preserve `max_res_triplet = max(abs(res_arr[-3]), abs(res_arr[-2]), abs(res_arr[-1]))` UNCHANGED for ordinary finest-triplet Richardson convergence calculations.
   - Add a separate all-supplied-level caller residual maximum: `max_res_all_caller = float(max(abs(r) for r in res_arr))` for exact-reference comparison and failure diagnostics.
   - Combine both complete residual sequences WITHOUT silently substituting `0.0` for missing/incomplete per-level residual evidence:
     - `v_res_max = v_res.max_per_level_residual_n`
     - `effective_max_res = float(max(max_res_all_caller, v_res_max)) if v_res_max is not None else max_res_all_caller` (used for diagnostics when at least one valid residual is present; when `v_res_max is None`, residual completeness flag `has_complete_per_level_residuals = False`).
     - When `v_res` fails AND `v_res_max is None` AND `max_res_all_caller == 0.0` AND `actual_bias == 0.0` AND `(v_res.verified_reference_uncertainty_n or 0.0) == 0.0`: report `total_reference_comparison_error_n = None` (and `diagnostic_finest_envelope_n = None` is not allowed by float field — wait: `diagnostic_finest_envelope_n` is `float`, keep `diagnostic_finest_envelope_n = float(max(actual_bias, max_res_all_caller))` while setting `total_reference_comparison_error_n = None` so incomplete/invalid applicability residual evidence NEVER reports `total_reference_comparison_error_n = 0.0`!).
     - When `v_res` fails AND any nonzero valid residual (`v_res_max > 0.0` or `max_res_all_caller > 0.0`) or nonzero `actual_bias` or nonzero `verified_reference_uncertainty_n` is observed: `total_reference_comparison_error_n = float(actual_bias + (v_res.verified_reference_uncertainty_n or 0.0) + effective_max_res)` retains the full nonzero error!
     - On `is_true_exact_zero`: strictly require `v_res.max_per_level_residual_n is not None and v_res.max_per_level_residual_n == 0.0 and max_res_all_caller == 0.0 and effective_max_res == 0.0` in addition to `is_closed_form`, `actual_bias == 0.0`, `discrep_val == 0.0`, `ref_u == 0.0`.
   - Correct diagnostic notes in `MACHINE_SCALE_NONZERO_BIAS_OR_RESIDUAL_NOT_EXACT_ZERO` and `TOLERANCE_AGREEMENT_NONZERO_BIAS_NOT_EXACT_ZERO` to report `effective_max_res={effective_max_res:.3e} N` (all supplied levels) rather than the truncated `max_res_triplet`.

### 2.2 `exodus_hypothesis_evaluator.py`, Tests, Evidence Script & CI

1. Update `CURRENT_GOVERNING_REVIEW = "P2_R15_REMEDIATION"` in `exodus_hypothesis_evaluator.py` and synchronize CI workflow `.github/workflows/physics-tests.yml` (R10–R15 immutability gate + mandatory R16 `--verify-full-regeneration` gate) and historical test assertions.
2. Create `tests/test_p2_r16_remediation.py` covering all 10 required test categories with exact zero/nonzero assertions (`rtol=0.0, atol=0.0`).
3. Create `scripts/run_p2_r16_full_article_study.py` and generate `docs/evidence/p2_r16_full_article_evidence.json` from exact Commit 1 scientific code SHA, verifying:
   - Live recomputation of all R16 (4-level, 5-level, sub-femto-Newton, malformed container/entry, plus all R15 3-level & R13 canonical-bias) adversarial verdicts at strict `rtol=0.0, atol=0.0`,
   - Strict zero/nonzero tamper detection (e.g., `5e-16` vs `0.0` and `1e-17` vs `0.0`),
   - Historical R10–R15 artifact immutability,
   - R15-to-R16 physical solver observable invariance (`Δ = 0.0`),
   - Dual-SHA Git-tree binding and mandatory `--verify-full-regeneration`.

---

## 3. Quantitative Acceptance Criteria

1. All 5 Phase 1 RED counterexamples transition to GREEN:
   - Matching 4-level `(5e-16, 0, 0, 0)` and 5-level `(1e-17, 5e-16, 0, 0, 0)` fail exact-zero certification (`is_validated_bound=False`, `is_asymptotic_qualified=False`, `gci_error_estimate_n=None`, `total_reference_comparison_error_n == 5e-16`, `max_per_level_residual_n == 5e-16`, diagnostic notes report `effective_max_res=5.000e-16 N`).
   - Earlier-level mismatches in BOTH directions fail closed AND retain `total_reference_comparison_error_n == 5e-16` (never `0.0`).
   - Sub-femto-Newton (`1e-17 N`) residual at coarsest level fails closed with `total_reference_comparison_error_n == 1e-17`.
   - Incomplete/invalid applicability residual evidence with zero caller residuals NEVER reports `total_reference_comparison_error_n == 0.0` (`None` instead).
   - Malformed `per_level_solves` containers and entries fail closed cleanly without raising `AttributeError`.
   - All-zero 4-level and 5-level synthetic positive controls pass ONLY under literal `True`, and default production mode fails closed.
2. Full test suite passes locally AND on exact candidate Push CI and PR CI (`345 + N` tests, `0` failures).
3. V1 reference snapshots `--check-committed`, manifest provenance (`P2_R15_REMEDIATION`), R10–R15 immutability, mandatory R16 `--verify-full-regeneration`, all 4 frozen blobs, and R15→R16 physical observable invariance (`Δ = 0.0`) all pass.
4. Track B remains `2 of 5` (40%), whole-device discrimination remains `NOT RESOLVED`, complete RSS/linear budgets remain `null`, `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`, PR #11 stays `OPEN / DRAFT / UNMERGED`, Issue #7 stays `OPEN`.
