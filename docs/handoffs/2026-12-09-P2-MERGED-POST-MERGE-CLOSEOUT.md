# P2 R18 POST-MERGE CLOSEOUT & READ-ONLY NEXT-MILESTONE READINESS ASSESSMENT (P3 vs. V3)

**Terminal State:** `TERMINAL_STATUS=P2_POST_MERGE_DOCS_CLOSEOUT_READY_FOR_INDEPENDENT_REVIEW_R2`
**Operating Mode:** `MANUAL-ONLY`
**Next Authorized Milestone:** **NONE**
**Governing PR #37 R1 Review Remediated:** [#pullrequestreview-6273814135](https://github.com/aguacatero/scalar-wave-viz/pull/37#pullrequestreview-6273814135) (`REQUEST CHANGES — PR #37 DOCUMENTATION CLOSEOUT ONLY`; `0 HIGH, 1 MEDIUM/BLOCKING [P2-CLOSEOUT-R1-F1], 1 LOW/NONBLOCKING [P2-CLOSEOUT-R1-L1]`; awaiting independent ChatGPT R2 verification, not self-closed)

---

## 1. Owner-Authorized Merge & Provenance Record

- **Repository:** `aguacatero/scalar-wave-viz`
- **Merged PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11) (`MERGED` via standard merge commit preserving full ancestry and source branch `p2-patent-geometry-exodus-2026-10-25`)
- **Owner Authorization Comment on PR #11:** [issuecomment-7568367654](https://github.com/aguacatero/scalar-wave-viz/pull/11#issuecomment-7568367654)
- **Canonical Independent R18 Acceptance Review:** [#pullrequestreview-6265903736](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6265903736) (`VERDICT: ACCEPTED FOR P2 SCIENTIFIC BASELINE (SCOPED COMPUTATIONAL BASELINE ONLY)`, `0 HIGH, 0 MEDIUM/BLOCKING, 0 LOW`, `P2-R17-F1=CLOSED_IN_SCOPED_REVIEW`, verbatim archive `docs/reviews/2026-12-09-P2-CHATGPT-R18-ACCEPTANCE-REVIEW.md`)
- **Merge Timestamps (P2-CLOSEOUT-R1-L1 precision):**
  - **Authoritative GitHub `mergedAt` (Pacific):** `2026-12-09 14:45:09 PST -0800`
  - **Authoritative GitHub `mergedAt` (UTC):** `2026-12-09T22:45:09Z`
  - **Local CLI post-call observation (Pacific / UTC):** `2026-12-09 14:45:10 PST -0800` / `2026-12-09T22:45:10Z` (distinct from authoritative GitHub event timestamp above; historical PR comments and archived artifacts are preserved untouched)
- **Exact Merged `main` SHA:** `548065d10b59d75a114df51b85a36cf52554526b`
- **Verified Ancestors of Merged `main` (`548065d10b59d75a114df51b85a36cf52554526b`):**
  - Prior `main` baseline (P0/P1/V0–V2): `a14b804a45a2e30fd29e23d61a5a53fd3efc9f52`
  - Exact Accepted P2 R18 Scientific Implementation SHA (Commit 1): `f2bccf1c2d4a79732cf23682afe538cb6ac34d3a`
  - Exact Accepted P2 R18 Reviewed Candidate SHA (Commit 2): `04e3fae49eae7888894d68f27a21a290d19611a5`
  - Pre-Merge Docs-Only Closeout HEAD: `8a15da0af66ad6e6f4b8b82f87ea13ad3bfe6025`
- **Preserved Source Branch:** `origin/p2-patent-geometry-exodus-2026-10-25` at `8a15da0af66ad6e6f4b8b82f87ea13ad3bfe6025` (retained, not deleted)

---

## 2. Post-Merge Scientific Verification on Merged `main` (`548065d10b59d75a114df51b85a36cf52554526b`)

- **Integrated `main` GitHub Actions CI:** [Run 48423536711](https://github.com/aguacatero/scalar-wave-viz/actions/runs/48423536711) — **`success`** (`15m37s`, completed `2026-12-09T23:01:07Z`):
  - `Ran 357 tests in 692.832s` — `OK`
  - `Committed V1 reference snapshots fidelity gate passed.`
  - `Manifest provenance and semantic integrity gates passed successfully.` (`governing_review: P2_R17_REMEDIATION`)
  - `HISTORICAL_ARTIFACTS_IMMUTABILITY_GATE: PASS` (all 8 historical R10–R17 artifacts verified byte-for-byte untouched)
  - `FULL_DETERMINISTIC_REGENERATION_GATE: PASS` (`docs/evidence/p2_r18_full_article_evidence.json`)
- **Local Post-Merge Full Verification (completed `2026-12-09T23:09:37Z` on `548065d10b59d75a114df51b85a36cf52554526b`):**
  - `Ran 357 tests` — `OK`
  - `Committed V1 reference snapshots fidelity gate passed.`
  - `LOCAL_MANIFEST_PROVENANCE_GATE: PASS` (`tested_checkout_sha = 548065d10b59d75a114df51b85a36cf52554526b`, `governing_review = P2_R17_REMEDIATION`)
  - `HISTORICAL_ARTIFACTS_IMMUTABILITY_GATE: PASS` (R10–R17)
  - `FULL_DETERMINISTIC_REGENERATION_GATE: PASS` (`324.28s`)
- **Frozen Active R18 Evidence Artifact (Untouched / Not Retroactively Rewritten):**
  - `docs/evidence/p2_r18_full_article_evidence.json`
  - Canonical payload SHA-256: `e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e`
  - Raw file SHA-256: `993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571`
- **All 4 Protected Frozen Git Blobs Verified Byte-for-Byte Unchanged:**
  - `electrostatics_baseline.py`: `97f65dfa25db7730323edd5e52c98b17371fdeaa`
  - `electrostatics_numerics.py`: `a29f1f3a55946f33760179677dd3dbeb6a2ebde2`
  - `docs/V1_SOLVER_INTEGRATION_SPEC.md`: `3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`
  - `docs/V2_FORCE_STORY_SPEC.md`: `7d4b66be574b937f3750d135f351d3b1e6e3f142`
- **Nonblocking Technical Debt Recorded:**
  - A transient GitHub-runner Playwright `12000ms` timeout was observed in `tests/test_v1_browser_smoke.py:245` (`test_live_2d_presets_unbalanced_n41_banner_canvas_separation_and_study`) during pre-merge Push CI `48365145841` Attempt 1. Attempt 2 passed (`success`), PR CI `48365157543` passed (`success`), integrated `main` CI `48423536711` passed (`success`), and local post-merge verification passed (`OK`). Recorded as nonblocking technical debt for future triage; frozen tests and implementation were NOT altered during this closeout.

---

## 3. Reconciled Milestone Progress & Preserved Scientific Limitations

- **Track B (Scientific Acceptance Gates):** **3 of 5 formally completed (60%)** (`P0`, `P1`, `P2` accepted and merged; `P3`–`P4` pending & NOT AUTHORIZED).
- **Track A (Visual Explorer):** **3 of 5 primary milestones completed (60%)** (`V0` [incl. V0.1 & V0.2], `V1`, `V2` accepted and merged; unchanged; `V3`–`V4` pending & NOT AUTHORIZED).
- **Overall Primary Milestone Completion:** **6 of 10 (60%)** (`V0`, `V1`, `V2`, `P0`, `P1`, `P2`) — **explicitly NOT a measure of product completeness, scientific validity, or propulsion proof**.
- **Next Authorized Milestone:** **NONE**.
- **Explicit Five-Part Distinction (Frozen V2 UI Contract vs. Merged P2 Computational Baseline):**
  1. **Frozen V2 UI display contract:** Retains the literal `PENDING_SCIENTIFIC_ACCEPTANCE` placeholder (`value: null`) for 3D Exodus quantitative whole-device force; frozen UI code and specs are preserved untouched.
  2. **Merged P2 R18 baseline:** Accepted (`#6265903736`) and merged (`548065d10b59d75a114df51b85a36cf52554526b`) strictly as a **scoped computational baseline only**.
  3. **Physical discrimination:** Remains **`NOT RESOLVED`** against the `23.7 µN` target.
  4. **Whole-body thrust:** Remains **`NOT MEASURED / NOT ESTABLISHED`**.
  5. **Future Explorer integration:** Any future integration of merged P2 results into the Explorer requires separate explicit owner authorization.
- **Mandatory Scientific Limitations Preserved Verbatim:**
  - Acceptance is strictly **scoped computational baseline acceptance only** — NOT physical validation of the Exodus propulsion hypothesis.
  - ChatGPT independent review `#6265903736` is a source/regression review, NOT independent solver execution; `357` tests, deterministic regeneration, and reported `delta=0.0` R17-to-R18 invariance are submitter/CI execution evidence.
  - `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`
  - Physical discrimination against `23.7 µN`: **`NOT RESOLVED`**
  - Combined RSS uncertainty: **`null`**
  - Conservative linear uncertainty: **`null`**
  - Production qualification mode: **`PRODUCTION_STRICT_REGISTRY_CERTIFICATION`**
  - Covariance exception: **`COVARIANCE_EXCEPTION_ENABLED = False`**

---

## 4. Phase 5 — Read-Only Next-Milestone Readiness Assessment (`P3` vs. `V3`)

*Strictly read-only comparative assessment based on `docs/ROADMAP.md`, `docs/PROPULSION_EXPLORER_VISION.md`, `docs/SCIENCE_CHARTER.md`, `docs/EXODUS_MODEL_CONTRACT.md`, `docs/V1_SOLVER_INTEGRATION_SPEC.md`, `docs/V2_FORCE_STORY_SPEC.md`, and current `main@548065d10b59d75a114df51b85a36cf52554526b`. No implementation, new milestone branch, or scientific modification is authorized.*

| Dimension | Track B — **P3** (Physical Scalar-Field & Nuclear Hypotheses) | Track A — **V3** (Test-Article Planner — Specification First) |
| --- | --- | --- |
| **Core Objective** | Audit and replace speculative isotope half-lives and mass-number-to-wave-speed extrapolations in `mc_stability.ipynb` and `wave_3d.ipynb` with traceable published nuclear data (e.g., NUBASE/AME/ENSDF) or explicitly labeled hypothetical inputs; require any proposed physical scalar-field coupling to declare a field equation/Lagrangian, established-physics limit, dimensional consistency, quantitative observable, and falsification test. | Deliver a beginner-friendly, provenance-aware *provisional experimental test-article specification & experiment planner* in the 3D Explorer: dimensions, tolerances, candidate materials, electrical inputs, missing/unknown specifications ledger, research BOM outline, measurement/instrumentation checklist, and discriminating null-control test plan — strictly NOT a proven thruster recipe or HV safety certification. |
| **Upstream Dependencies** | Depends on accepted `P0`/`P1` (`electrostatics_numerics.py` scalar-wave PDE checks) and `docs/SCIENCE_CHARTER.md`. Independent of `V3` and of `P2`'s electrostatic FIG. 21 unresolved `23.7 µN` discrimination. | Benefits directly from **newly merged `P2`** (`exodus_patent_geometry.py` 5-category provenance parameter ledger + missing-parameter audit + FIG. 21 `101.6 mm` dimensions + fail-closed `NOT RESOLVED` computational baseline) AND accepted **`V2`** (`v2_comparators.py`, 6-control Null-Control Laboratory, epistemic taxonomy crosswalk). |
| **Required Scientific / Visual Capabilities** | (1) Sourced, version-pinned nuclear data tables for superheavy isotopes (`Z=115`, Mc-287..290 measured vs. hypothetical Mc-291..299); (2) formal epistemic separation between mathematical 3D scalar wave PDE toys (`wave_3d.ipynb`) and physical scalar-field theories (Lagrangian/EOM + coupling constant bounds + standard-physics limit); (3) numerical resolution/dispersion/PML convergence audit for low-wave-speed presets (`0.15`, `0.04`); (4) reproducible script + evidence artifact + adversarial test suite. | (1) Spec-first design document (`docs/V3_TEST_ARTICLE_PLANNER_SPEC.md`) audited before code (following V1/V2 pattern); (2) strict mapping of P2's 5-category parameter provenance (`PATENT_EXPLICIT_VALUE`, `DERIVED_FROM_PATENT`, `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED`, `MODELING_ASSUMPTION`, `PATENT_OMITTED_UNKNOWN`) into interactive planner cards & JSON/Markdown export; (3) explicit `UNKNOWN` / `NOT_SPECIFIED` / HV-safety-review gates preventing silent fabrication of tolerances, tip radii, breakdown ratings, or BOM completeness; (4) browser smoke & contract tests preserving frozen P0/P1/V1/V2 baselines. |
| **Existing Reusable Implementation** | `electrostatics_numerics.py` (frozen P1 3D scalar-wave stability/absorption/energy checks), `wave_3d.ipynb` & `mc_stability.ipynb` (legacy notebooks to preserve until replaced), `docs/SCIENCE_CHARTER.md`. | `exodus_patent_geometry.py` (`get_patent_parameter_ledger`, 5-category provenance taxonomy — now merged on `main`!), `docs/evidence/p2_r18_full_article_evidence.json` (fail-closed computational bounds & missing-parameter disclosures), `v2_comparators.py` & `explorer/` V0–V2 UI/null-control framework (`NC-VAC`..`NC-ISO`), `docs/V2_FORCE_STORY_SPEC.md` 7-to-5 Charter crosswalk. |
| **Open Scientific Uncertainties** | (a) No established physical scalar-field propulsion Lagrangian or empirically validated coupling to Bismuth/Moscovium exists; (b) island-of-stability half-lives beyond measured Mc-290 are theoretical model extrapolations with orders-of-magnitude uncertainty; (c) legacy `wave_3d.ipynb` extreme presets (`0.15`, `0.04`) are severely under-resolved (`1.5` and `0.4` cells/wavelength) and lack true PML. | (a) P2 physical discrimination at `23.7 µN` remains `NOT RESOLVED` with unbounded patent-omitted parameters (`r_tip`, `tan δ`, shielding dimensions `U`, lead routing, adhesive/potting breakdown); (b) V3 must NOT over-claim engineering readiness or convert P2's scoped computational baseline into manufacturing instructions; (c) deciding whether V3 also surfaces read-only frozen P2 R18 computational summary cards (strictly segregated from V1/V2 `N` and `N/m` panels) requires explicit spec-first governance. |
| **Proposed Acceptance Criteria** | Zero hardcoded unattributed half-lives or mass-to-wave-speed claims presented as derived physics; sourced nuclear reference dataset with exact citations/uncertainties; formal falsifiability & dimensional-consistency gate for any hypothetical scalar-field model; converged/resolved numerical benchmark or explicit fail-closed under-resolution guard for extreme wave speeds; strict JSON evidence + adversarial tests + independent ChatGPT acceptance (`0 HIGH, 0 MEDIUM`). | Accepted `docs/V3_TEST_ARTICLE_PLANNER_SPEC.md` (`0 HIGH, 0 MEDIUM`) before implementation; every exported test-article spec/BOM item carries epistemic provenance, units, uncertainty/missing-spec status, required null controls, and mandatory HV/lab safety review disclaimer; zero fabrication of missing dimensions/properties (`null`/explicit `PATENT_OMITTED_UNKNOWN`); zero regression on frozen P0/P1/P2/V0–V2 baselines and `357+` tests; independent ChatGPT acceptance per slice. |
| **Estimated Complexity & Review Burden** | **Medium–High scientific scrutiny (est. 4–8 review rounds).** Physics claims around scalar fields and superheavy nuclear stability attract heavy adversarial scrutiny on epistemic framing, cited nuclear literature provenance, dimensional analysis, and PDE dispersion/PML numerics, though the code footprint is smaller than P2's 3D finite-volume solver. | **Medium architectural & UI/contract complexity (est. 3–5 review rounds for spec + 2–3 rounds per implementation slice, similar to V2).** High value to the owner's visual-first north star immediately after P2 merge, with well-established V1/V2 spec-first + contract-test + Playwright smoke patterns; main review risk is epistemic/safety boundary leakage or conflating P2's computational numbers with validated engineering specs. |

### Recommended Sequencing (Read-Only Recommendation — NOT Authorization)
*All effort, round-count, and complexity estimates above are planning judgments, not commitments. This recommendation is NOT authorization to begin any milestone.*

1. **Recommended Next Owner Decision: `V3-Spec` (Specification-Only First).**
   - When separately authorized by the owner, `V3-Spec` (`docs/V3_TEST_ARTICLE_PLANNER_SPEC.md`) must remain **specification-only** before any implementation, emphasizing provenance (`get_patent_parameter_ledger()` 5-category taxonomy), missing-parameter disclosures, educational visualization, and null-control research planning — with **no manufacturing instructions, high-voltage safety certification, or physical construction**.
2. **Subsequent Milestone / Alternative Sequencing: `P3` (Physical Scalar-Field & Nuclear Hypotheses).**
   - Recommended as the subsequent milestone following `V3-Spec` (or first if the owner prioritizes science-first Track B progression from `3/5` toward `4/5` and auditing legacy speculative claims in `mc_stability.ipynb` / `wave_3d.ipynb` before new UI specifications).
3. **Wait for Explicit Owner Selection:** Neither `V3-Spec` nor `P3` is authorized yet; await explicit owner authorization specifying which track/milestone to kick off next (and optionally whether to triage the nonblocking Playwright `12000ms` timeout tech debt separately).

---

## 5. PR #37 R1 Remediation Matrix (`#6273814135` — Awaiting Independent R2 Verification)

| Finding ID | Severity | Summary | Remediated Locations (7-File Scope Only) | Verification Status |
| --- | --- | --- | --- | --- |
| **`P2-CLOSEOUT-R1-F1`** | MEDIUM / BLOCKING | Reconcile stale current-state milestone descriptions across living docs; distinguish frozen V2 UI `PENDING_SCIENTIFIC_ACCEPTANCE` contract from merged P2 R18 computational baseline, unresolved `23.7 µN` discrimination, unestablished thrust, and separate authorization required for future Explorer P2 integration; retain completion-percentage non-validity caveat. | `README.md` (L68–72, L85–86, L89, L93, L97), `AGENTS.md` (L9, L41, L45, L51), `docs/ROADMAP.md` (L21, L28, L50–52, L65), `docs/EXODUS_MODEL_CONTRACT.md` (L3), `docs/PROPULSION_EXPLORER_VISION.md` (L70), `assets/research-progress.svg` (L3), `docs/handoffs/2026-12-09-P2-MERGED-POST-MERGE-CLOSEOUT.md` (header, §3, §4, §5). | Remediated in R2 commit; **awaiting independent ChatGPT R2 review** (not self-closed). |
| **`P2-CLOSEOUT-R1-L1`** | LOW / NONBLOCKING | Distinguish authoritative GitHub `mergedAt` (`2026-12-09T22:45:09Z` / `2026-12-09 14:45:09 PST -0800`) from local CLI observation (`2026-12-09T22:45:10Z`) in living closeout docs without rewriting archived artifacts or historical comments. | `README.md` (L93), `AGENTS.md` (L45), `docs/ROADMAP.md` (L50), `docs/EXODUS_MODEL_CONTRACT.md` (L3), `docs/PROPULSION_EXPLORER_VISION.md` (L70), `docs/handoffs/2026-12-09-P2-MERGED-POST-MERGE-CLOSEOUT.md` (§1). | Remediated in R2 commit; **awaiting independent ChatGPT R2 review** (not self-closed). |
