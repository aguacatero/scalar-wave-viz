# Canonical Independent ChatGPT P2 R16 Review (Verbatim Archive)

- **Repository:** `aguacatero/scalar-wave-viz`
- **Draft PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11)
- **Governing Issue:** [#7](https://github.com/aguacatero/scalar-wave-viz/issues/7)
- **Review URL:** https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6233676603
- **Review ID:** `6233676603`
- **GitHub Review Event (transport only):** `COMMENTED` (self-PR GitHub API restriction; NOT acceptance or merge authorization)
- **Reviewed Commit SHA:** `fd3bf4cc89c7d55552cfb796d3b00c3a45b52d5f`
- **Reviewed Scientific Implementation SHA:** `e85b62bc85f3f10488cd5e3d0753f4d57f365756`
- **Submitted At (UTC):** `2026-12-08T03:07:43Z`
- **Verdict:** `CHANGES REQUIRED — P2 SCIENTIFIC BASELINE NOT ACCEPTED` (`0 HIGH, 1 MEDIUM/BLOCKING, 0 LOW` — `P2-R16-F1`)

---

## Verbatim Review Body

# P2 R16 independent scientific re-review — CHANGES REQUIRED
P2 SCIENTIFIC BASELINE NOT ACCEPTED. 0 HIGH, 1 MEDIUM/BLOCKING, 0 LOW (P2-R16-F1). Exact reviewed HEAD fd3bf4cc89c7d55552cfb796d3b00c3a45b52d5f; implementation e85b62bc85f3f10488cd5e3d0753f4d57f365756; governing R15 review #6222050451. COMMENT transport only, explicit verdict is CHANGES REQUIRED, not approval/merge authorization.

Scoped independent static review confirms original R15 false exact-zero certification on complete matching four/five-level sequences is corrected, both complete mismatch directions retain nonzero residuals in metrics, malformed entry pre-canonicalization validation is implemented, literal True synthetic controls and production registry isolation preserved in inspected scope, ordinary finest-triplet Richardson math preserved. Live PR open/draft/unmerged at exact HEAD, base main a14b804a45a2e30fd29e23d61a5a53fd3efc9f52, both exact candidate workflow conclusions success (47958331611, 47958339082), four frozen blob IDs verified, no R10–R15 artifact paths modified in the two inspected commits, mandatory historical and full regeneration CI commands present. 349 tests and full regeneration reported passed; not independently executed; complete CI logs and all artifact hashes not independently checked.

**P2-R16-F1 MEDIUM/BLOCKING — incomplete residual evidence still discards valid nonzero observations on early rejection paths.** exodus_conforming_3d.py L579–589 returns max_lvl_res=None before scanning a typed tuple shorter than three levels; L590 onward scans only after that guard. Reproducer using tests/test_p2_r16_remediation.py _make_r16_sym_ctx with hs=(.008,.004,.002,.001), values=(0.,)*4, residuals=(5e-16,0.,0.,0.), then replace(ctx, per_level_solves=ctx.per_level_solves[:2]); caller uses four zero residuals, _sym_prov(), symmetric_net_force_x, certified synthetic classification, literal True. Verifier returns insufficient_per_level_solve_evidence with max_per_level_residual_n=None; metrics returns UNQUALIFIED_UNVERIFIED_REFERENCE_APPLICABILITY, total_reference_comparison_error_n=None (L1215–1299), losing the known 5e-16 N. Existing too_short_tuple regression uses all-zero evidence only (test L305–345). Separately caller residual validation L1030–1073 stops at the first invalid value and returns an invalid-evidence record with default total_reference_comparison_error_n=None and finest-only diagnostic envelope, even for caller (None,5e-16,0.,0.) or (5e-16,None,0.,0.) with complete zero applicability. Both fail closed (no false certification); problem is failure diagnostic contract, not current physical solver results. Counterexamples are source-derived, not independently executed. R16 plan section 2.1 explicitly requires preserving ANY valid nonzero residual when evidence is incomplete/invalid. Fix only this residual diagnostic boundary: scan recognizable typed entries even when count insufficient, separately track completeness vs observed max, collect valid caller residuals without stopping at first invalid entry, retain valid nonzero observations on either side while keeping unknown/incomplete all-zero evidence null, and explicitly label incomplete diagnostics as partial/not a validated bound. Keep ordinary Richardson math and strict shape/count rejection. Cover too-short nonzero and all-zero controls, mixed invalid caller before/after nonzero and both-side residual maxima; exact artifact live verification including 5e-16 and 1e-30; do not relax tolerances or trust malformed evidence for qualification.

R17 narrowly scoped remediation only. Archive this review, execute RED on untouched R16, preserve R10–R16 artifacts and four frozen blobs, verify physical FIG.21 invariance and full CI/regeneration at exact candidate; sync README/AGENTS/roadmap/model contract/PR description/issue #7. Track B remains 2/5 (40%), P2 draft/unmerged. Whole-device discrimination NOT RESOLVED vs 23.7 µN; combined RSS/linear null; WHOLE-BODY THRUST NOT MEASURED / NOT ESTABLISHED. No P2 merge or later phases or physical construction authorized.
