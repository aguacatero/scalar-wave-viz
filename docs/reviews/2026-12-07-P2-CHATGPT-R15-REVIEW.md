# Canonical Independent ChatGPT P2 R15 Review (Verbatim Archive)

- **Repository:** `aguacatero/scalar-wave-viz`
- **Draft PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11)
- **Governing Issue:** [#7](https://github.com/aguacatero/scalar-wave-viz/issues/7)
- **Review URL:** https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6222050451
- **Review ID:** `6222050451`
- **GitHub Review Event (transport only):** `COMMENTED` (self-PR GitHub API restriction; NOT acceptance or merge authorization)
- **Reviewed Commit SHA:** `eef07c1d89c434bdd4cdedf6c786f66d11fa137e`
- **Reviewed Scientific Implementation SHA:** `ac82633477b29d30df4ef9a36661a318fe5a17fc`
- **Submitted At (UTC):** `2026-12-07T13:26:03Z`
- **Verdict:** `CHANGES REQUIRED — P2 SCIENTIFIC BASELINE NOT ACCEPTED` (`1 HIGH/BLOCKING, 0 MEDIUM, 0 LOW` — `P2-R15-F1`)

---

## Verbatim Review Body

# P2 R15 independent scientific re-review — CHANGES REQUIRED
P2 SCIENTIFIC BASELINE NOT ACCEPTED. 1 HIGH/BLOCKING, 0 MEDIUM, 0 LOW. Exact reviewed PR HEAD eef07c1d89c434bdd4cdedf6c786f66d11fa137e; scientific implementation ac82633477b29d30df4ef9a36661a318fe5a17fc; governing R14 review #6214782859. COMMENT transport only (previously documented self-PR restriction); explicit verdict CHANGES REQUIRED, not approval or merge authorization.

Independent static review verified live open/draft/unmerged PR with base main a14b804a45a2e30fd29e23d61a5a53fd3efc9f52, one intervening docs/evidence commit, exact candidate push and PR workflow conclusions success (47751622189, 47751626174), all four protected frozen blob IDs, no R10–R14 artifact modifications in R15 commit scope, and mandatory regeneration/historical workflow changes. 345 tests and full regeneration are reported passed; did not independently run full suite/solver, recompute all artifact hashes or inspect complete CI logs. Counterexample is source-derived, not executed.

Original R14 three-level malformed mode, zero/nonzero pairing, missing sequences, classification allowlist and exact synthetic record production isolation have targeted corrections; original R13 canonical-bias regression preserved in scoped review. P2-R14-F1 remains partially open.

**P2-R15-F1 HIGH/BLOCKING — complete per-level residual certification silently drops earlier levels.** exodus_conforming_3d.py L580–622 accepts >=3 matched levels, but L602 computes max(per_level_residuals[-3:]); L1002 independently takes max of only the last three caller residuals; L1142 combines those two truncated maxima, and L1297–1304 uses their zero value for exact-zero qualification. L1422–1452 then returns validated exact-zero synthetic GCI and zero total error. This contradicts the R15 declared requirement that nonzero per-level evidence can never be discarded. Reproducer using existing tests/test_p2_r15_remediation.py helper _make_r15_sym_ctx and _sym_prov: hs=(.008,.004,.002,.001); vals=(0.,0.,0.,0.); res=(5e-16,0.,0.,0.); build context with these same hs, vals and res, pass all three matching sequences, quantity_name='symmetric_net_force_x', independent_exact_reference_n=0., certified synthetic classification and literal True flag. All per-level parity checks pass, but verifier max_per_level_residual_n=0.0, effective_max_res=0.0, qualification_status=SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED, is_validated_bound=True, is_asymptotic_qualified=True, GCI=0.0, total_reference_comparison_error_n=0.0 (predicted from source). A first-level mismatch versus zero is rejected but also loses that nonzero residual from diagnostics. This is not a claim that current production FIG.21 results are false: registry remains empty and synthetic positive is isolated; it is a false exact-certification contract. Keep finest-triplet Richardson math unchanged; use a separate all-supplied-level max for exact-reference comparison and failure diagnostics, retain all valid nonzero residuals on both sides and do not report zero for incomplete invalid evidence. Add live four-/five-level tests with residual only on earlier levels on both matching and mismatching sides, all-zero positive synthetic control, default production negative, and existing three-level cases. Include exact live adversarial artifact verification, no tolerance relaxation. Also check malformed per_level_solves shape before canonicalization so the documented fail-closed contract is not undermined by AttributeError (same boundary, no separate severity). 

Scientific status remains as reported: whole-device discrimination NOT RESOLVED against 23.7 uN, complete RSS and linear budgets null, WHOLE-BODY THRUST NOT MEASURED / NOT ESTABLISHED; no P2 acceptance/merge, no later phase authorization. Predeclare narrowly scoped R16 remediation, archive R15 review, reproduce RED on untouched R15, preserve R10–R15 historical artifacts and four frozen blobs; generate new versioned R16 evidence with unchanged FIG.21 physical observables and exact adversarial verification. Full suite, V1 fidelity, historical gate and mandatory deterministic regeneration on exact candidate. Sync README/AGENTS/roadmap/model contract/PR description/issue7, keep Track B 2/5 and PR11 draft/open/unmerged. Return exact implementation and candidate SHAs and persistent readiness handoff.
