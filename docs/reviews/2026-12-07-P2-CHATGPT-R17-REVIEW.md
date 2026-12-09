# Canonical Independent ChatGPT P2 R17 Review (Verbatim Archive)

- **Repository:** `aguacatero/scalar-wave-viz`
- **Draft PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11)
- **Governing Issue:** [#7](https://github.com/aguacatero/scalar-wave-viz/issues/7)
- **Review URL:** https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6234194662
- **Review ID:** `6234194662`
- **GitHub Review Event (transport only):** `COMMENTED` (self-PR GitHub API restriction; NOT approval or independent reviewer identity attestation)
- **Reviewed Commit SHA:** `08ac69eaefceb41e4ce133c14ccb601f453819b2`
- **Reviewed Scientific Implementation SHA:** `752173952df22910808e9235eba07974df414a1e`
- **Submitted At (UTC):** `2026-12-08T04:12:03Z`
- **Verdict:** `CHANGES REQUIRED — P2 SCIENTIFIC BASELINE NOT ACCEPTED` (`0 HIGH, 1 MEDIUM/BLOCKING, 0 LOW` — `P2-R17-F1`)

---

## Verbatim Review Body

# P2 R17 — Independent scientific re-review
VERDICT: CHANGES REQUIRED — P2 SCIENTIFIC BASELINE NOT ACCEPTED
0 HIGH, 1 MEDIUM/BLOCKING, 0 LOW. Exact candidate HEAD 08ac69eaefceb41e4ce133c14ccb601f453819b2; scientific implementation 752173952df22910808e9235eba07974df414a1e; base a14b804a45a2e30fd29e23d61a5a53fd3efc9f52. Live PR open/draft/unmerged, push 47979053856 and PR 47979056399 success verified via GitHub. Source reviewed, not independently executed; reported 353 tests, artifact regeneration and physical invariance are submitter/CI evidence, not independent reproduction.

R16 named counterexamples addressed in scoped source: short <3 typed tuple now preserves nonzero residual; mixed caller residual scan continues after invalid values; both-side maximum and partial label retained. R15 false-certification fix preserved in inspected path (invalid verifier cannot certify). 

**P2-R17-F1 — MEDIUM/BLOCKING: internally valid but cardinality-incomplete applicability is reported as complete.** exodus_conforming_3d.py L185–230, L697–725, L1335–1418. Helper completeness checks tuple length >=3 and valid residuals, not expected caller cardinality. Count mismatch rejection explicitly propagates res_complete=app_res_complete. Metrics then treats that flag plus nonnull max as complete and emits numeric comparison error (including 0.0) with nonpartial classification. Source-derived counterexample: tests/test_p2_r17_remediation.py _make_r17_sym_ctx(hs=(.008,.004,.002), vals=(0.,)*3, res=(0.,)*3) creates a valid digest for three levels; use caller hs=(.008,.004,.002,.001), values=(0.,)*4, residuals=(0.,)*4, _sym_prov(), symmetric_net_force_x, certified synthetic classification, literal True. Verifier rejects per_level_solve_count_mismatch but returns completeness=True and max=0.0; metrics fails closed yet total_reference_comparison_error_n=0.0 instead of null. With first applicability residual eps in {5e-16,1e-17,1e-30}, max is retained but classification is OBSERVED_ZERO_VARIATION_UNVERIFIED_REFERENCE_OR_APPLICABILITY instead of PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND. Existing R17 short tuple tests use two levels and do not exercise >=3 mismatched cardinality. This does not establish false qualification or change physical output. Keep local container validity distinct from coverage of evaluated solve series; on insufficient/mismatched count (including earlier rejection before count check), propagate effective completeness false, observed positive max retained exactly, incomplete all-zero max/total null. Check 3 vs 4, 4 vs 5, extra levels, nonzero either/both sides; recompute digests to isolate count mismatch. Test early tolerance/mode rejection with incomplete all-zero context so no alternate path reports 0.0 as complete diagnostic. Keep explicit strict count rejection, no ordinary Richardson changes, no trust registry relaxation. Execute RED on R17 and GREEN on R18 with exact live artifact tamper checks. Do not change already accepted matching-count positive controls.

R18 narrow remediation only; archive review, preserve R10–R17 artifacts and frozen blobs, FIG.21 invariance, all prior safeguards, full CI and deterministic regeneration exact SHA, sync README/AGENTS/roadmap/model contract/PR body/Issue #7. Track B 2/5 (40%). Whole-device discrimination NOT RESOLVED against 23.7 µN; combined RSS/linear null; WHOLE-BODY THRUST NOT MEASURED / NOT ESTABLISHED. No merge, P3–P4/V3–V4, or physical construction authorized. COMMENT event if self-review restriction; explicit verdict governs, not native approval or identity attestation.
