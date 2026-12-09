# P2 R15 Scoped Scientific Remediation Plan (`P2-R14-F1`)

- **Execution Date:** `2026-12-06`
- **Repository:** `aguacatero/scalar-wave-viz`
- **Branch:** `p2-patent-geometry-exodus-2026-10-25`
- **Draft PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11) (`OPEN / DRAFT / UNMERGED`, base `main@a14b804a45a2e30fd29e23d61a5a53fd3efc9f52`)
- **Governing Issue:** [#7](https://github.com/aguacatero/scalar-wave-viz/issues/7) (`OPEN`)
- **Governing Independent Review:** [ChatGPT Independent P2 R14 Review #6214782859](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6214782859), archived verbatim in [docs/reviews/2026-12-06-P2-CHATGPT-R14-REVIEW.md](../reviews/2026-12-06-P2-CHATGPT-R14-REVIEW.md)
- **Exact R14 Reviewed Candidate HEAD:** `c900f128478ca2e87cf795933de37b4022fe3c08`
- **Exact R14 Scientific Implementation SHA:** `4afe364725be3e0424694c65870676716c002e65`
- **Verdict Consumed:** `CHANGES REQUIRED — P2 SCIENTIFIC BASELINE NOT ACCEPTED` (`1 HIGH / BLOCKING`, `0 MEDIUM`, `0 LOW`)
- **Previously Closed Findings Preserved Untouched:** `P2-R12-F1`, `P2-R12-F2`, `P2-R12-F4`, and R13 canonical derived-reference bias (`5e-13 N` vs `0 N`)
- **Operating Mode:** `MANUAL-ONLY`

---

## 1. Executed Phase 1 RED Reproductions Against Untouched R14 (`4afe364725be3e0424694c65870676716c002e65`)

All six Phase 1 defects were executed live against untouched R14 before modifying any scientific code:

1. **Malformed truthy `allow_synthetic_exact_reference_fixture="false"`:**
   - Executed output: `qualification_status='SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED'`, `reference_verification_mode='PRODUCTION_STRICT_APPLICABILITY_REGISTRY'`, `is_validated_bound=True`, `is_asymptotic_qualified=True`, `gci_error_estimate_n=0.0` (contradictory production-strict mode paired with validated synthetic exact-zero bound).
2. **Malformed truthy integer `1`, `"true"`, `(1,)`:**
   - Executed output (all three): `qualification_status='SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED'`, `reference_verification_mode='PRODUCTION_STRICT_APPLICABILITY_REGISTRY'`, `is_validated_bound=True`, `is_asymptotic_qualified=True`, `gci_error_estimate_n=0.0`.
3. **Nonzero per-level residual evidence `(5e-16, 5e-16, 5e-16) N` paired with all-zero caller residuals `(0.0, 0.0, 0.0) N`:**
   - Executed output: `qualification_status='SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED'`, `reference_verification_mode='SYNTHETIC_UNIT_TEST_FIXTURE_ONLY'`, `is_validated_bound=True`, `is_asymptotic_qualified=True`, `gci_error_estimate_n=0.0` (the `1e-15` floor in `_scale_close` erased nonzero residual evidence).
4. **Unrecognized residual classifications (`"UNKNOWN"`, `""`, `"ARBITRARY_STRING"`):**
   - Executed output (all three): `qualification_status='SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED'`, `reference_verification_mode='SYNTHETIC_UNIT_TEST_FIXTURE_ONLY'`, `is_validated_bound=True`, `is_asymptotic_qualified=True`, `gci_error_estimate_n=0.0` (substring exclusion accepted unrecognized strings).
5. **Direct `verify_trusted_exact_reference(...)` with missing or partially supplied evaluated solve sequences:**
   - All sequences omitted (`None`): `is_valid=True, is_applicability_verified=True, reject_reason=None`.
   - Partial (`grid_spacings_m=hs, values_n=zeros, solver_residual_forces_n=None`): `is_valid=True, is_applicability_verified=True, reject_reason=None`.

---

## 2. Predeclared Technical Remediation Plan (`P2-R14-F1`)

1. **Single Strictly Typed Production-vs-Synthetic Mode Resolver (`exodus_conforming_3d.py`):**
   - Add `_resolve_exact_reference_mode(allow_synthetic_exact_reference_fixture)` returning `(mode_valid, is_synthetic_literal_true, verification_mode, reject_reason)`:
     - Literal `False` -> `(True, False, "PRODUCTION_STRICT_APPLICABILITY_REGISTRY", None)`
     - Literal `True` -> `(True, True, "SYNTHETIC_UNIT_TEST_FIXTURE_ONLY", None)`
     - Any non-`bool` value (`"false"`, `"true"`, `1`, `0`, `None`, `(1,)`, etc.) -> `(False, False, "INVALID_VERIFICATION_MODE_REJECTED", "malformed_non_boolean_synthetic_fixture_flag")`, failing closed immediately in BOTH `verify_trusted_exact_reference()` AND `compute_multilevel_convergence_metrics()` with `qualification_status="UNQUALIFIED_INVALID_VERIFICATION_MODE"`, `is_validated_bound=False`, `is_asymptotic_qualified=False`, `gci_error_estimate_n=None`.
   - Use this exact single resolved boolean (`is_synthetic_literal_true`) throughout verification, registry enforcement, qualification, and returned records — eliminating all truthiness divergence.
   - Keep `TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY = {}` empty and fail-closed in production.
2. **Strict Per-Level Solve Sequence Binding & Zero/Nonzero Residual Consistency (`exodus_conforming_3d.py`):**
   - Require ALL THREE evaluated sequences (`grid_spacings_m`, `values_n`, `solver_residual_forces_n`) to be non-`None` sequences matching `len(ctx.per_level_solves) >= 3` inside `verify_trusted_exact_reference()` (never silently skipping parity when missing or partial).
   - Add `_exact_zero_preserving_close(a, b)`: if EITHER `a == 0.0` OR `b == 0.0`, require **exact** `a == b` (`0.0 == 0.0`) so NO nonzero value (`5e-16 N`, `1e-300 N`) can EVER match `0.0 N` in either direction! For nonzero values, use strict relative matching (`abs(a - b) <= 1e-12 * max(abs(a), abs(b))`, NO `1e-15` absolute floor that could erase sub-femto-Newton discrepancies!).
   - Apply `_exact_zero_preserving_close` to BOTH `evaluated_value_n` vs `values_n` AND `solver_residual_force_n` vs `solver_residual_forces_n` AND `grid_spacing_m` vs `grid_spacings_m`.
   - Compute `effective_max_res_triplet = max(max_res_triplet, max_per_level_residual)` so nonzero per-level residual evidence can never be discarded.
   - Guard malformed applicability metadata safely (e.g., non-tuple `per_level_solves`, non-finite / overflowing numbers, non-string fields, tampered digests).
3. **Positive Allowlist for Certified Residual Classifications Bound to Configuration & Mode (`exodus_conforming_3d.py`):**
   - Replace substring exclusion with explicit positive allowlists:
     - `CERTIFIED_PRODUCTION_RESIDUAL_BOUND_CLASSIFICATIONS = frozenset({"CERTIFIED_A_POSTERIORI_FORCE_ERROR_BOUND_PRODUCTION"})`
     - `CERTIFIED_SYNTHETIC_RESIDUAL_BOUND_CLASSIFICATIONS = frozenset({"CERTIFIED_EXACT_RESIDUAL_BOUND_SYNTHETIC_FIXTURE"})`
   - Require `solver_residual_classification` to be a literal `str` belonging to the mode-compatible positive allowlist AND require `ctx.solver_force_error_is_certified_bound is True` AND require `ctx.certified_residual_classification == solver_residual_classification` (if provided on context, or explicitly matched when bound on context; default `None` rejected unless explicitly matching or bound cleanly — let's bind `certified_residual_classification: Optional[str] = None` in `EvaluatedReferenceApplicabilityContext` and canonical digest!).
   - Reject `"UNKNOWN"`, `""`, `None`, `"ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND"`, arbitrary strings, and mode-mismatched classifications (e.g. synthetic classification in production mode or production classification in synthetic mode!).
4. **Downstream Production Consumer Protection (`exodus_conforming_3d.py`, `exodus_hypothesis_evaluator.py`):**
   - Mark synthetic records explicitly (`is_synthetic_fixture_record: bool = False` on `MultilevelBodyConvergenceRecord`, set `True` on `SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED`).
   - Guard all production study aggregators in `exodus_conforming_3d.py` (`is_asymptotic_qualified and not is_synthetic_fixture_record`) AND `exodus_hypothesis_evaluator.py` (`evaluate_physical_scale_discrimination_gate` rejecting any synthetic record or `qualification_scope != "production"` in production mode) so synthetic records can NEVER qualify a production uncertainty budget.
5. **Adversarial Regression Suite (`tests/test_p2_r15_remediation.py`), Immutable R10–R14 Evidence, & New Versioned R15 Evidence (`scripts/run_p2_r15_full_article_study.py`):**
   - Preserve R10, R11, R12, R13, AND R14 (`payload_sha256=373e868dc8064539ffc70fb1bb3124e88326a2de89028c0e6e2d4f2e984a409e`, `file_sha256=74e41913b93f4a4457719ac4db29de76d3d7a6d1b3c739f56a4398f591fef30f`) artifacts byte-for-byte untouched.
   - Create `scripts/run_p2_r15_full_article_study.py` with strict zero/nonzero exact-comparison checks (`rtol=0.0, atol=0.0` on adversarial regression verdicts and certification-critical zero/nonzero fields!) and generate `docs/evidence/p2_r15_full_article_evidence.json` directly from the clean committed R15 scientific implementation SHA.
   - Update `CURRENT_GOVERNING_REVIEW = "P2_R14_REMEDIATION"` and `.github/workflows/physics-tests.yml` for R10–R14 historical immutability and mandatory R15 `--verify-full-regeneration`.

---

## 3. Governance & Preserved Baselines

- Four frozen Git blobs remain byte-for-byte unchanged (`electrostatics_baseline.py`, `electrostatics_numerics.py`, `docs/V1_SOLVER_INTEGRATION_SPEC.md`, `docs/V2_FORCE_STORY_SPEC.md`).
- R14-to-R15 physical solver invariance (`Δ = 0.0` across all FIG. 21 PDE/quadrature/VW observables).
- Draft PR #11 remains `OPEN / DRAFT / UNMERGED`, Issue #7 remains `OPEN`, Track B stays `2 of 5` (40%), whole-device discrimination remains `NOT RESOLVED`, `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`, and P2 acceptance/merge, P3–P4, V3–V4, and physical construction remain `NOT AUTHORIZED`.
