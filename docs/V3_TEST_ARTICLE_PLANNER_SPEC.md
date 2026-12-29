# V3 Design Specification — Provisional Test-Article & Experiment Planner (R8 Accepted & Merged; Post-Merge Documentation Closeout R1 — Draft Pending Independent Closeout Review)

- **Status:** **`V3-Spec` Revision R8 INDEPENDENTLY ACCEPTED (`#6430631219`, exact accepted SHA `12eda279e8e9b1818898e6e1814b46447c030811`, accepted spec blob `2a0456415733ef77ffd99adfa6ad61e368409592`) AND MERGED INTO `main` AT `7c2e971dbd1a4276e9b582efabbbbdc44e9107d2` (`mergedAt 2026-12-20T23:10:25Z`). THIS POST-MERGE DOCUMENTATION CLOSEOUT REVISION (`docs/v3-spec-merge-closeout`) RECONCILES NONBLOCKING LOW NOTES `V3S-R8-L1`, `V3S-R8-L2`, AND `V3S-R8-L3` AND IS PENDING INDEPENDENT CLOSEOUT R1 REVIEW (THIS EDITED SPEC BLOB IS NOT YET INDEPENDENTLY ACCEPTED; ALL `V3` IMPLEMENTATION REMAINS NOT AUTHORIZED).**
- **Operating Mode:** `MANUAL-ONLY`
- **Tracking Issue:** [Issue #39](https://github.com/aguacatero/scalar-wave-viz/issues/39) (`V3 — Provisional Test-Article & Experiment Planner`, remains `OPEN` pending separately authorized future slices)
- **Merged Specification PR:** [PR #38](https://github.com/aguacatero/scalar-wave-viz/pull/38) (`MERGED` into `main` at `7c2e971dbd1a4276e9b582efabbbbdc44e9107d2`, authoritative `mergedAt 2026-12-20T23:10:25Z` / `2026-12-20 15:10:25 PST -0800`; source branch `docs/v3-test-article-planner-spec` preserved at `12eda279e8e9b1818898e6e1814b46447c030811`; integrated `main` CI [Run 50692978868](https://github.com/aguacatero/scalar-wave-viz/actions/runs/50692978868) `success` on Attempt 2 after Attempt 1 hit the recorded transient `3.946e-10 N` cross-runner floating-point difference on frozen R18 `--verify-full-regeneration`)
- **Post-Merge Closeout Branch:** `docs/v3-spec-merge-closeout` (separate Draft PR; Owner Authorization B 5-file maximum docs-only allowlist)
- **Canonical Independent Acceptance & Review History:**
  - **R8 Acceptance SHA `12eda279e8e9b1818898e6e1814b46447c030811` (accepted spec blob `2a0456415733ef77ffd99adfa6ad61e368409592`)** — [ChatGPT Independent V3-Spec R8 Acceptance Review #6430631219](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6430631219) (`PRR_kwDOOa0pb88AAAABf0ulMw`, submitted `2026-12-20T14:15:28Z`, archived verbatim in [2026-12-20-V3-SPEC-CHATGPT-R8-ACCEPTANCE-REVIEW.md](reviews/2026-12-20-V3-SPEC-CHATGPT-R8-ACCEPTANCE-REVIEW.md); **`VERDICT: ACCEPTED FOR V3-SPEC SCOPED DOCUMENTATION BASELINE ONLY`**, `0 HIGH, 0 MEDIUM/BLOCKING, 3 nonblocking LOW [V3S-R8-L1, V3S-R8-L2, V3S-R8-L3]`; **`V3S-R7-F1`**, **`V3S-R7-F2`**, and **`V3S-R6-F1`** independently closed as **`CLOSED_IN_SCOPED_REVIEW`**, preserving **`V3S-R5-F1`**, **`V3S-R5-F2`**, **`V3S-R1-F2`**, **`V3S-R1-F4`**, and **`V3S-R1-L1`** `CLOSED_IN_SCOPED_REVIEW`; GitHub `COMMENT` event is transport-only, not native approval or independently authenticated reviewer identity).
  - R7 SHA `1d6423f516636eeeaa3255e0ce077e3fbe968637` — [ChatGPT Independent V3-Spec R7 Review #6351976009](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6351976009) (`PRR_kwDOOa0pb88AAAABept2SQ`, archived verbatim in [2026-12-15-V3-SPEC-CHATGPT-R7-REVIEW.md](reviews/2026-12-15-V3-SPEC-CHATGPT-R7-REVIEW.md)).
  - R6 SHA `8c9678729441b3052c382c27cf3d4ffa521a0dd7` — [ChatGPT Independent V3-Spec R6 Review #6344127833](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6344127833) (archived verbatim in [2026-12-15-V3-SPEC-CHATGPT-R6-REVIEW.md](reviews/2026-12-15-V3-SPEC-CHATGPT-R6-REVIEW.md)).
  - R5 SHA `28ebf1f7340e672d1d0d4295b83c7a863a7ac407` — [ChatGPT Independent V3-Spec R5 Review #6343617774](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6343617774) (archived verbatim in [2026-12-15-V3-SPEC-CHATGPT-R5-REVIEW.md](reviews/2026-12-15-V3-SPEC-CHATGPT-R5-REVIEW.md)).
  - R4 SHA `13766b9566fcc61550aeaf308eb9da8326d6abff` — [ChatGPT Independent V3-Spec R4 Review #6322539889](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6322539889) (archived verbatim in [2026-12-13-V3-SPEC-CHATGPT-R4-REVIEW.md](reviews/2026-12-13-V3-SPEC-CHATGPT-R4-REVIEW.md)).
  - R3 SHA `24129341b235d2a3991bba661b2f7c17f5929f3c` — [ChatGPT Independent V3-Spec R3 Review #6321153348](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6321153348) (archived verbatim in [2026-12-13-V3-SPEC-CHATGPT-R3-REVIEW.md](reviews/2026-12-13-V3-SPEC-CHATGPT-R3-REVIEW.md)).
  - R2 SHA `736c64bf9313bb34a838b9311eafb60691628740` — [ChatGPT Independent V3-Spec R2 Review #6320530124](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6320530124) (archived verbatim in [2026-12-13-V3-SPEC-CHATGPT-R2-REVIEW.md](reviews/2026-12-13-V3-SPEC-CHATGPT-R2-REVIEW.md)).
  - R1 SHA `dc36e6b99d593965912e2231cf3b87a10b518ffb` — [ChatGPT Independent V3-Spec R1 Review #6317142618](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6317142618) (archived verbatim in [2026-12-13-V3-SPEC-CHATGPT-R1-REVIEW.md](reviews/2026-12-13-V3-SPEC-CHATGPT-R1-REVIEW.md)).
- **Authorization Scope:** **`V3-Spec` Post-Merge Documentation Closeout ONLY (Owner Authorization B 5-file maximum docs-only allowlist: `README.md`, `AGENTS.md`, `docs/ROADMAP.md`, `docs/V3_TEST_ARTICLE_PLANNER_SPEC.md`, and `docs/reviews/2026-12-20-V3-SPEC-CHATGPT-R8-ACCEPTANCE-REVIEW.md`; zero standalone fixture files, standalone Unicode table artifacts, committed verification scripts, or production code/tests).** All four future implementation slices (`V3-A`, `V3-B`, `V3-C`, `V3-D`), `V4`, `P3`/`P4` research, P2 R19, Explorer P2 computational-output integration, physical construction, and high-voltage operational execution remain **NOT AUTHORIZED**.
- **Owner Scope Direction (Preserved):** **All P2 computational diagnostic figures** (R18 diagnostic force values, solver resolution thresholds, partial uncertainty RSS/linear totals, and computed force-accounting results) remain **excluded** from proposed V3 planner views, runtime assets, export previews, and research-plan exports. Both documented US11511891B2 embodiments (`FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE` and `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`) and the four-slice architecture (`V3-A`, `V3-B`, `V3-C`, `V3-D`) are preserved.
- **Verified Merged `main` Baseline:** `7c2e971dbd1a4276e9b582efabbbbdc44e9107d2` (post-PR [#38](https://github.com/aguacatero/scalar-wave-viz/pull/38) `V3-Spec` R8 merge; parent 1 = `d435789507e77f55c6b3980575f017ab513875bb`, parent 2 = `12eda279e8e9b1818898e6e1814b46447c030811`; integrated `main` CI [Run 50692978868](https://github.com/aguacatero/scalar-wave-viz/actions/runs/50692978868) `success` on Attempt 2 with `357` tests passing + V1 `--check-committed` + manifest provenance `P2_R17_REMEDIATION` + R10–R17 immutability `PASS` + mandatory R18 deterministic regeneration `PASS`).
- **Embedded Complete Normative Golden Fixtures (6 Complete Fixtures Embedded Verbatim in §6.5.1–§6.5.6 — Preserved Byte-for-Byte Unchanged Across All 10 Verified SHA-256 Digests; Zero Standalone Fixture Files):**
  - `G-FULL-FIG21-ASSET` (§6.5.1) & `G-FULL-FIGS48-ASSET` (§6.5.2) — owned by future Slice `V3-A`
  - `G-FULL-FIG21-EXPORT-JSON` (§6.5.3), `G-FULL-FIGS48-EXPORT-JSON` (§6.5.4), `G-FULL-FIG21-EXPORT-MD` (§6.5.5), & `G-FULL-FIGS48-EXPORT-MD` (§6.5.6) — owned by future Slice `V3-D` (with full 6-fixture end-to-end regression)
- **Governing Contracts & Frozen Baselines:**
  - [Scientific Charter](SCIENCE_CHARTER.md)
  - [Exodus Model Contract](EXODUS_MODEL_CONTRACT.md)
  - [Visual Product Vision](PROPULSION_EXPLORER_VISION.md) *(see dated historical status note in §1.4)*
  - [Dual-Track Roadmap](ROADMAP.md)
  - [Accepted V1 Solver Integration Spec R5](V1_SOLVER_INTEGRATION_SPEC.md) (frozen Git blob `3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`)
  - [Accepted V2 Force Story Spec R4](V2_FORCE_STORY_SPEC.md) (frozen Git blob `7d4b66be574b937f3750d135f351d3b1e6e3f142`)
  - Frozen P0 kernel `electrostatics_baseline.py` (Git blob `97f65dfa25db7730323edd5e52c98b17371fdeaa`)
  - Frozen P1 kernel `electrostatics_numerics.py` (Git blob `a29f1f3a55946f33760179677dd3dbeb6a2ebde2`)
  - Merged P2 R18 scoped computational baseline ([PR #11](https://github.com/aguacatero/scalar-wave-viz/pull/11) merged `548065d10b59d75a114df51b85a36cf52554526b`, canonical review [#6265903736](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6265903736); frozen `exodus_patent_geometry.py` Git blob `18ae4dc40c59dbaaa6a985c6260f9435daa4e272`; frozen active R18 evidence `docs/evidence/p2_r18_full_article_evidence.json`, canonical payload SHA-256 `e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e`, raw file SHA-256 `993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571`; all 8 historical R10–R17 artifacts preserved byte-for-byte).

**Implementation Gate:** **Do NOT begin any V3 implementation slice (`V3-A`, `V3-B`, `V3-C`, or `V3-D`) without separate explicit owner kickoff authorization for that slice (and after independent review and owner-authorized merge of this post-merge documentation closeout).**

---

## 1. Purpose, Product Vision Alignment & Strict P2 Computational-Output Exclusion

### 1.1 Educational Research-Planning Mission & Four North-Star Questions (`V3-SCOPE-01`)

V0–V2 delivered an interactive 3D Propulsion Explorer with a progressive Iceberg curriculum (`V0`–`V0.2`), validated 1D/2D P0/P1 electrostatic calculations (`V1`), and whole-device momentum ledgers, competing-mechanism comparators, and a 6-control Null-Control Laboratory (`V2`). **V3 — Provisional Test-Article & Experiment Planner** specifies a beginner-friendly, provenance-aware educational research planner extending the existing nonblocking three-panel Explorer architecture.

Every V3 surface MUST directly answer the four north-star product questions from [docs/PROPULSION_EXPLORER_VISION.md](PROPULSION_EXPLORER_VISION.md):

1. **What am I seeing?** Identify every part of the selected cited Exodus patent electrode embodiment (`FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE` [`num_blades = 9`] or `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC` [`num_blades = 1`]), its exact provenance category, SI units, and epistemic classification.
2. **Why does it happen?** Distinguish conventional electrostatic principles (`H0`), the published patent proposition (`H1` paired with substantive `US11511891B2` Eq. 4 & Eq. 11 contested-derivation proof obligations from [docs/EXODUS_MODEL_CONTRACT.md](EXODUS_MODEL_CONTRACT.md)), and competing ordinary laboratory confounders (`H2-ION`, `H2-WIRE`, `H2-WALL`, `H2-DRIFT`).
3. **What changes it?** Show which parameters are stated in the patent, which are algebraically derived, which are external engineering estimates or modeling assumptions (strictly distinguishing frozen source reference nominals from patent nominals and model-consumed values), and which four critical physical parameters are omitted entirely by the patent (`r_tip`, `tan_delta`, `D_enclosure`, `wiring_geometry`).
4. **How could we test it?** Present a provenance-aware research-readiness checklist and discriminating 6-control null-control planning matrix (`NC-VAC`, `NC-POL`, `NC-FLIP`, `NC-WALL`, `NC-DUMMY`, `NC-ISO`) explaining required co-controls, uncertainty bounds, and why no single control uniquely identifies a physical mechanism — without generating build blueprints or operational high-voltage procedures.

### 1.2 Coverage of All Nine Product-Vision Planner Categories (`V3-SCOPE-02`)

Per [docs/PROPULSION_EXPLORER_VISION.md](PROPULSION_EXPLORER_VISION.md) (*Preliminary experimental test-article specification*), V3 MUST include the exact 9-element canonical `planner_categories` array (`1..9` below, exact schema in §2.5). Every `PlannerParameterRecord.planner_categories` array (§2.4) is **deterministically defined** as the ASCII-sorted inverse index of `linked_symbols` across these 9 rows:

| # | `category_id` | `category_label` | `linked_symbols` (ASCII-Sorted) | `linked_control_ids` (ASCII-Sorted) | `recorded_scope_summary` | `missing_input_and_safety_boundary` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `geometry` | `Geometry` | `["M", "N", "O", "P", "Q", "S", "S1", "T", "T1", "W_base", "W_gnd", "r_tip"]` | `["NC-DUMMY", "NC-FLIP"]` | Patent/figure reference, nominal SI dimensions, derived relations (S1, T, M), blade count (num_blades), explicit tolerance omissions, and uncertain/omitted geometry. | r_tip strictly null (UNKNOWN / OMITTED IN PATENT); zero machining tolerances or CAD/STEP fabrication drawings. |
| 2 | `electrode_assembly` | `Electrode assembly` | `["N", "P", "Q", "T1", "T2", "W_base", "W_gnd", "r_tip"]` | `["NC-DUMMY", "NC-POL"]` | Conductor roles (proximal tips 100a, distal base 101a, ground 102a), embodiment blade count (9 in FIG. 21; 1 in FIGS. 4-8), and unspecified finish, mounts, and connections. | Copper-tape thickness T2 flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); no assembly sequence or fabrication recipe. |
| 3 | `dielectric` | `Dielectric` | `["epsilon_r", "tan_delta"]` | `["NC-DUMMY", "NC-POL"]` | Cited potting medium ('high voltage epoxy' in FIG. 21; vacuum schematic in FIGS. 4-8), external permittivity estimate (epsilon_r), and omitted loss tangent, conductivity, and breakdown properties. | tan_delta strictly null; epsilon_r flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); zero epoxy mixing, potting, or curing instructions. |
| 4 | `electrical_input` | `Electrical input` | `["V", "wiring_geometry"]` | `["NC-ISO", "NC-POL"]` | Cited nominal DC test potential (V = 25000 V; supply up to +40 kVDC) and omitted ripple, ramp rate, polarity dwell, and leakage current limits. | Patent nominal +25 kV is PUBLISHED HYPOTHESIS claim, not calibrated test telemetry; zero HV supply hookup or energization procedures. |
| 5 | `environment` | `Environment` | `["D_enclosure", "U"]` | `["NC-VAC", "NC-WALL"]` | Atmospheric air versus high-vacuum regime distinction, grounded conductive ITO/chamber walls, clearances, and ground paths. | D_enclosure strictly null (UNKNOWN / OMITTED IN PATENT; 0.025 m modeling surrogate strictly segregated); U flagged MODELING_ASSUMPTION; zero vacuum-chamber fabrication plans. |
| 6 | `instrumentation` | `Instrumentation` | `[]` | `["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-POL", "NC-VAC", "NC-WALL"]` | Required observable types (balance force µN, leakage current µA, pressure Torr/Pa, temperature), combined uncertainty ± sigma_F requirement, and peer-reviewed benchmark (Tajmar & Schreiber 2020 ±0.3 mg ≈ ±3 µN under studied configurations). | Peer-reviewed literature benchmarks tagged EXPERIMENTAL MEASUREMENT; apparatus-specific calibration remains PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED. |
| 7 | `confounders` | `Confounders` | `["D_enclosure", "r_tip", "tan_delta", "wiring_geometry"]` | `["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-POL", "NC-VAC", "NC-WALL"]` | All four competing ordinary mechanisms (H2-ION, H2-WIRE, H2-WALL, H2-DRIFT) mapped to all six null controls (NC-VAC through NC-ISO). | Preserves non-unique inference qualification on every control and frozen V2 §5 NC-WALL caveats (§4.1-§4.2). |
| 8 | `evidence_grade` | `Evidence grade` | `["D_enclosure", "M", "N", "O", "P", "Q", "S", "S1", "T", "T1", "T2", "U", "V", "W_base", "W_gnd", "epsilon_r", "r_tip", "tan_delta", "wiring_geometry"]` | `["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-POL", "NC-VAC", "NC-WALL"]` | Canonical 5-category Scientific Charter epistemic labels, 5-category parameter provenance taxonomy, and qualitative fail-closed governance statuses. | Distinguishes established models, patent hypotheses, external estimates/assumptions, literature measurements, omitted unknowns, and unexecuted future observations. |
| 9 | `safety` | `Safety` | `["V", "wiring_geometry"]` | `["NC-ISO", "NC-POL", "NC-VAC"]` | Mandatory non-removable high-voltage and experimental-laboratory safety review disclaimer across all views and exports. | Explicitly requires independent qualified HV, electrical, mechanical, and institutional laboratory safety review; zero safety certification claims. |

### 1.3 Mandatory Owner Direction — Complete Exclusion of P2 Computational Outputs (`V3-SCOPE-03`)

**OWNER DIRECTION (NORMATIVE — ZERO EXCEPTIONS):** **No P2 computational output integration into the Explorer is authorized.**

1. **Strictly Excluded from ALL V3 Surfaces, Runtime Assets, Export Previews, and Exports:**
   - **Zero** P2 R18 solver-generated diagnostic force values (blade, ground, dielectric, outer-wall, virtual-work, or H1 computed Newton/milli-Newton/micro-Newton values).
   - **Zero** P2 numerical resolution thresholds or solver target comparison numbers.
   - **Zero** P2 partial uncertainty totals (neither partial diagnostic RSS nor partial diagnostic linear totals, nor any of the 5 partial diagnostic component breakdowns).
   - **Zero** P2 computed force-accounting residuals, mesh/axial/domain sensitivity swings, or solver grid spacings (`dx`, `dy`, `dz`).
   - These excluded computational figures MUST NOT be transferred into any V3 sub-view, tooltip, expandable `<details>`, hidden DOM attribute, runtime JSON/JS asset, export preview, downloadable JSON/Markdown report, or alternative export field.
2. **Permitted Documentary Citations & Fail-Closed Governance Disclosures (Non-Computational):**
   - V3 MAY cite frozen P2 governance artifacts strictly as **documentary references** (`docs/evidence/p2_r18_full_article_evidence.json` path, canonical payload SHA-256 `e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e`, raw file SHA-256 `993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571`, PR `#11` merge SHA `548065d10b59d75a114df51b85a36cf52554526b`, canonical review `#6265903736`) without ingesting solver computational results (`computational_outputs_ingested: false`).
   - V3 MUST preserve and display the qualitative/fail-closed scientific governance status statements:
     - P2 acceptance is **scoped computational baseline acceptance only** (not experimental validation; ChatGPT review is source/regression review, not independent solver execution).
     - P2 physical discrimination status remains **`NOT RESOLVED`**.
     - **`WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`**.
     - Combined uncertainty totals remain **`null`** (`combined_uncertainty_rss_n: null`, `conservative_uncertainty_linear_n: null`).
     - Qualification regime remains **`PRODUCTION_STRICT_REGISTRY_CERTIFICATION`** with **`COVARIANCE_EXCEPTION_ENABLED = False`**.
     - Frozen V2 UI literal **`PENDING_SCIENTIFIC_ACCEPTANCE`** (`value: null`) remains unchanged wherever required by frozen V2 contracts.
     - No physical propulsion validation has been established.
3. **Clean Distinction Between Parameter Provenance and Solver Outputs:**
   - The 19-record patent parameter ledger defined in frozen `exodus_patent_geometry.py::get_patent_parameter_ledger()` (`blob 18ae4dc40c59dbaaa6a985c6260f9435daa4e272`) records *input geometry, patent citations, algebraic derivations, external estimates, modeling assumptions, and patent omissions* — NOT solver-generated force or uncertainty outputs. V3 projects ONLY this parameter provenance ledger and research-planning metadata, never P2 solver outputs.
   - Frozen P2 code, active R18 evidence, and all 8 historical R10–R17 evidence artifacts MUST remain preserved byte-for-byte.

### 1.4 Traceability to Accepted Baselines & Historical Product Vision Note (`V3-SCOPE-04`, `V3S-R1-L1` Preserved)

| Accepted Baseline | Governing Reference | Authoritative Anchor on `main@d435789507e7` | Role & Preservation Boundary in V3-Spec |
| --- | --- | --- | --- |
| **P0** | [PR #5](https://github.com/aguacatero/scalar-wave-viz/pull/5) | `electrostatics_baseline.py` blob `97f65dfa25db7730323edd5e52c98b17371fdeaa` | Frozen 1D (`N`) / 2D (`N/m`) conventional electrostatics kernel; untouched by V3. |
| **P1** | [PR #10](https://github.com/aguacatero/scalar-wave-viz/pull/10) | `electrostatics_numerics.py` blob `a29f1f3a55946f33760179677dd3dbeb6a2ebde2` | Frozen 2D force accounting & 3D mathematical scalar-wave checks; untouched by V3. |
| **P2 (R18)** | [PR #11](https://github.com/aguacatero/scalar-wave-viz/pull/11) / [PR #37](https://github.com/aguacatero/scalar-wave-viz/pull/37) | Merge `548065d10b59d75a114df51b85a36cf52554526b`; Review `#6265903736`; `exodus_patent_geometry.py` blob `18ae4dc40c59dbaaa6a985c6260f9435daa4e272`; `p2_r18_full_article_evidence.json` (`e0058a78...` / `993ca4a6...`) | Source of the frozen 19-record 5-category parameter provenance ledger (`get_patent_parameter_ledger()`) and documentary governance citations; **zero P2 solver computational outputs ingested into V3**; solver code and all R10–R18 evidence untouched. |
| **V0 / V0.1 / V0.2** | PRs `#14`, `#15`, `#18` | Merged on `main` (`3e1be18cf930eaba9b1f325d70fbf323365b7792`) | 3-panel nonblocking Iceberg UI, accessibility, responsive layout, isolated Chapter 5 scalar-wave contrast; preserved without regression. |
| **V1 (A + B1–B3 + Polish)** | PRs `#20`–`#29` | `V1_SOLVER_INTEGRATION_SPEC.md` blob `3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`; merged `8d3f36fc510fabdb0b0724ce9b241733a83657be` | 1D/2D live/offline solver transport, snapshot fidelity gate, V1 bridge dependency allowlist (`run_explorer.py` / V1 adapter import zero P2 modules); preserved without regression. |
| **V2 (Spec + V2-A + V2-B)** | PRs `#31`–`#36` | `V2_FORCE_STORY_SPEC.md` blob `7d4b66be574b937f3750d135f351d3b1e6e3f142`; merged `a0ccbd83ace7e2054619813f58ba513eb6291256` | Frozen V2 UI literal `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`), `H0`/`H1`/`H2` comparators, and 6-control Null-Control Lab (`NC-VAC`..`NC-ISO`) with §5 `NC-WALL` qualifications; preserved without regression. |

**Historical Product Vision Status Note (`V3S-R1-L1`):** [docs/PROPULSION_EXPLORER_VISION.md](PROPULSION_EXPLORER_VISION.md) (line 70) records the dated `2026-12-11` post-P2 closeout snapshot (`Next authorized milestone: NONE`) immediately prior to owner authorization of `V3-Spec`. Current live authorization (`2026-12-13`, synchronized in [README.md](../README.md), [AGENTS.md](../AGENTS.md), [docs/ROADMAP.md](ROADMAP.md), and [Issue #39](https://github.com/aguacatero/scalar-wave-viz/issues/39)) is strictly **`V3-Spec` ONLY**. All four future V3 implementation slices (`V3-A`, `V3-B`, `V3-C`, `V3-D`), `V4`, `P3`/`P4`, Explorer P2 computational-output integration, and physical construction remain **NOT AUTHORIZED**. Frozen V1/V2 specifications and historical records are preserved without retroactive rewrite.

### 1.5 Hard Exclusions, Safety Boundaries & Normative Safety Disclaimer Constant (`V3-SCOPE-05`, `V3S-R3-F2`)

V3-Spec and every future V3 implementation slice are **strictly prohibited** from:
1. Claiming, implying, or forecasting net propellantless thrust, anomalous propulsion, electrogravitics, or physical validation (`WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED` is invariant).
2. Generating or publishing physical construction instructions, machining tolerances, epoxy potting/curing recipes, CAD/STL/STEP fabrication drawings, circuit schematics, high-voltage power-supply wiring guides, vendor build-ready BOMs, or operational energization procedures.
3. Claiming or implying high-voltage electrical safety certification, laboratory compliance, or readiness for energized physical experimentation.
4. Importing or asserting P3 physical scalar-field Lagrangians, exotic-material wave-speed responses, or superheavy nuclear stability claims (`wave_3d.ipynb`, `mc_stability.ipynb`).
5. Integrating ANY P2 computational diagnostic figure or force calculation into V3 planner views, runtime assets, export previews, exports, V1/V2 solver panels, or 3D viewport arrows, or altering V2's frozen `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) contract.
6. Modifying the V1 solver bridge dependency boundary (`run_explorer.py`, `v1_worker_bridge.py`, `v1_solver_adapter.py` MUST maintain zero P2 imports) or mixing `1D (N)`, `2D (N/m)`, and `3D (N)` unit domains.

**Independent Normative Constant — `MANDATORY_SAFETY_AND_NON_CONSTRUCTION_DISCLAIMER`:**
Every `V3PlannerAsset.mandatory_safety_and_non_construction_disclaimer`, every `V3ResearchPlanExport.mandatory_safety_and_non_construction_disclaimer`, every `V3-CANON-MD-1.0` opening blockquote, and every V3 UI surface MUST equal the exact Unicode NFC string literal below character-for-character (`MANDATORY_DISCLAIMER_OR_EPISTEMIC_TAMPERED` on any deviation):

```text
PROVISIONAL RESEARCH PLAN ONLY — NOT A MANUFACTURING SPECIFICATION, FABRICATION DRAWING, OPERATIONAL HIGH-VOLTAGE PROCEDURE, OR SAFETY CERTIFICATION. High-voltage electrostatic apparatuses (e.g., 25–40 kVDC) present severe lethal shock, arc-flash, stored-energy capacitor discharge, X-ray/corona ozone, and dielectric-breakdown hazards. Any future physical laboratory evaluation requires independent qualified electrical-engineering, mechanical, and institutional laboratory/high-voltage safety review and approval. P2 computational resolution remains NOT RESOLVED, and whole-body thrust is NOT MEASURED / NOT ESTABLISHED.
```

---

## 2. Dual-Embodiment Authoritative Registry, Parameter Provenance & Deterministic Production Validation (`V3S-R4-F1` & `V3S-R4-F2` Remediated)

### 2.1 Authoritative Dual-Embodiment Registry (`V3-EMB-01`)

Both embodiments defined as distinct factory methods in frozen `exodus_patent_geometry.py` (`blob 18ae4dc40c59dbaaa6a985c6260f9435daa4e272`, lines 101–127) are preserved as **two independent, first-class authoritative projections** with independent pinned SHA-256 trust roots, independent blade-count metadata (`num_blades`), independent parameter tables, and embodiment-specific export identities:

| Embodiment ID (`embodiment_id`) | Frozen Python Factory | Authoritative `num_blades` | `export_slug` | Canonical Export JSON Filename | Canonical Export Markdown Filename | Canonical Markdown Document Heading (`# ...`) |
| --- | --- | --- | --- | --- | --- | --- |
| `"FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"` *(default planner view)* | `ExodusPatentParameters.fig_21_nine_blade_article()` | `9` | `"fig21_nine_blade"` | `v3_exodus_fig21_nine_blade_research_plan.json` | `v3_exodus_fig21_nine_blade_research_plan.md` | `# V3 Provisional Research Plan — US11511891B2 FIG. 21 Nine-Blade Epoxy Test Article (NOT A MANUFACTURING SPECIFICATION)` |
| `"FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"` | `ExodusPatentParameters.figs_4_to_8_schematic()` | `1` | `"figs4_to_8_single_stage"` | `v3_exodus_figs4_to_8_single_stage_research_plan.json` | `v3_exodus_figs4_to_8_single_stage_research_plan.md` | `# V3 Provisional Research Plan — US11511891B2 FIGS. 4–8 Single-Stage Schematic (NOT A MANUFACTURING SPECIFICATION)` |

**Dual-Embodiment Packaging & JSON/JS Loading Boundary Contract (`V3S-R3-F1`):**
1. Future Slice `V3-A` generates one committed static canonical JSON bundle (`explorer/v3_planner_data.json`, serialized with `V3-CANON-JSON-1.0`, `bundle_kind: "V3_PLANNER_DUAL_EMBODIMENT_BUNDLE"`) containing `assets_by_embodiment` with **both** self-contained `V3PlannerAsset` objects (`FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE` and `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`).
2. To enable serverless `file://` browser operation WITHOUT bypassing raw-JSON Phase-0 parsing checks, `explorer/v3_planner_data.js` MUST export the **exact raw UTF-8 JSON text string** as `window.V3_PLANNER_DATA_RAW_JSON = "<exact JSON text of explorer/v3_planner_data.json>";` (NOT a pre-parsed JS object literal). CI `--check-committed` verifies that `window.V3_PLANNER_DATA_RAW_JSON` decodes byte-for-byte identically to `explorer/v3_planner_data.json`.
3. **Production Loading Entrypoint Boundary:**
   - **Primary production entrypoint (`validateV3PlannerBundleJsonText(rawText)` / `validateV3PlannerAssetJsonText(rawText)`):** Used by Python CLI/CI reading `explorer/v3_planner_data.json` AND by browser runtime reading `window.V3_PLANNER_DATA_RAW_JSON`. Executes the complete Phase-0 raw-JSON-text scanner (including `RAW_DUPLICATE_JSON_KEY`, `NORMALIZED_KEY_COLLISION`, `INVALID_UNICODE_SURROGATE`, `INVALID_NON_FINITE_OR_TYPE`), followed by bundle validation and per-asset validation.
   - **In-memory object entrypoint (`validateV3PlannerAssetObject(obj)`):** Used when callers already hold a parsed JS/Python object (e.g., programmatic revalidation prior to export). Executes identical NFC key-collision, lone-surrogate, finite-binary64, structural, semantic, and pinned-digest validation; raw-source duplicate JSON keys (`RAW_DUPLICATE_JSON_KEY`) are inherently observable only at the raw-JSON-text boundary (`*JsonText` entrypoints).

### 2.2 Five-Category Provenance Taxonomy & Scientific Charter Crosswalk (`V3-PROV-01`)

V3 deterministically ingests and classifies all **five** provenance categories from frozen `exodus_patent_geometry.py::get_patent_parameter_ledger()` (`19` `SourcedParameterRecord` entries for BOTH embodiments, directly reverified on `main@d435789507e77f55c6b3980575f017ab513875bb`), preserving all five canonical [docs/SCIENCE_CHARTER.md](SCIENCE_CHARTER.md) categories and the frozen [docs/V2_FORCE_STORY_SPEC.md](V2_FORCE_STORY_SPEC.md) §2.1 crosswalk without semantic conflation:

| # | P2 `ParameterStatus` Category | Exact Record Count | Mandatory V3 UI Badge | Exact Canonical `charter_categories` (ASCII-Sorted) | Allowed Planner Value Behavior | Mandatory Disclosure |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `PATENT_EXPLICIT_VALUE` | `7` | `PATENT EXPLICIT` | `["PUBLISHED HYPOTHESIS"]` | Displays patent-stated SI value + exact patent citation (Col./FIG.). | Explicitly qualified as a *patent-stated nominal claim*, NOT an independently calibrated tolerance or experimental measurement. |
| 2 | `DERIVED_FROM_PATENT` | `3` | `DERIVED FROM PATENT` | `["PUBLISHED HYPOTHESIS"]` | Displays algebraically derived SI value + exact derivation formula (`S1 = S + P`, `T = S1 + T1`, `M = T1`). | Inherits all upstream patent-claim and idealized-profile assumptions (e.g., untapered rectangular blade assumption for `M = T1`). |
| 3 | `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` | `2` | `EXTERNAL ESTIMATE (WHAT-IF)` | `["WHAT-IF PARAMETER"]` | Displays external engineering estimate SI value (`T2`, `epsilon_r`); `patent_nominal_si: null`. | Mandatory `WHAT-IF PARAMETER` badge; explicitly flagged as **not specified in patent text** and unmeasured for any physical test article. |
| 4 | `MODELING_ASSUMPTION` | `3` | `MODELING ASSUMPTION (WHAT-IF)` | `["WHAT-IF PARAMETER"]` | Displays modeling assumption SI value (`O`, `U`, `W_base`); `patent_nominal_si: null`. | Mandatory `WHAT-IF PARAMETER` badge; explicitly flagged as a computational-domain assumption, NOT a physical apparatus specification. |
| 5 | `PATENT_OMITTED_UNKNOWN` | `4` | `OMITTED / UNKNOWN` | `["UNVERIFIED NUMERICAL OUTPUT", "WHAT-IF PARAMETER"]` | **`planner_value_si: null` STRICTLY ENFORCED.** Rendered strictly as `UNKNOWN / OMITTED IN PATENT`. | **NEVER** displays numeric `0`, `0.0`, or nonzero modeling surrogates (`0.025 m`) as a physical parameter; sets `missing_info_status: "OMITTED_IN_PATENT_UNKNOWN"` and `blocks_physical_specification: true`. |

**Total verified ledger count per embodiment:** `7 + 3 + 2 + 3 + 4 = 19` records (`V3-PRE-F1`).

### 2.3 Reconciled Value Semantics, Zero Optional Projection Branches & Override Non-Inheritance (`V3-PROV-02`, `V3-PROV-03`)

Frozen `exodus_patent_geometry.py` (`SourcedParameterRecord`) records a `nominal_value_si` and `consumed_value_si` on every row, including external estimates (`T2 = 0.00025`, `epsilon_r = 3.8`), modeling assumptions (`O = 0.0`, `U = 0.025`, `W_base = 0.03`), and omitted unknowns (`r_tip = 0.0`, `tan_delta = 0.0`, `D_enclosure = 0.025`, `wiring_geometry = 0.0`). **Source nominal assumptions/estimates are NOT patent nominals.** Frozen `exodus_patent_geometry.py` MUST NOT be modified. Every projected `PlannerParameterRecord` deterministically separates four value fields and metadata fields with **ZERO optional projection branches**:

1. **`V3-PROV-02` (Exact Four-Field Value Separation & Ironclad Unknown Preservation):**
   - `source_reference_nominal_si: number | null`: Exact `SourcedParameterRecord.nominal_value_si` on the 15 non-omitted symbols; strictly **`null`** on the 4 `PATENT_OMITTED_UNKNOWN` symbols (`r_tip`, `tan_delta`, `D_enclosure`, `wiring_geometry`).
   - `patent_nominal_si: number | null`: Equal to `source_reference_nominal_si` ONLY on `PATENT_EXPLICIT_VALUE` (7) and `DERIVED_FROM_PATENT` (3); strictly **`null`** on `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` (2), `MODELING_ASSUMPTION` (3), and `PATENT_OMITTED_UNKNOWN` (4).
   - `model_consumed_si: number | null`: Exact `SourcedParameterRecord.consumed_value_si` from the active embodiment factory on the 15 non-omitted symbols; strictly **`null`** on the 4 `PATENT_OMITTED_UNKNOWN` symbols.
   - `planner_value_si: number | null`: Equal to `model_consumed_si` on the 15 non-omitted symbols; strictly **`null`** on the 4 `PATENT_OMITTED_UNKNOWN` symbols (`display_value: "UNKNOWN / OMITTED IN PATENT"`, `missing_info_status: "OMITTED_IN_PATENT_UNKNOWN"`, `blocks_physical_specification: true`).
2. **Exact Authoritative Metadata Projection Rules (`V3S-R3-F2`):**
   - `name`: Verbatim `SourcedParameterRecord.name` from frozen `exodus_patent_geometry.py` (`blob 18ae4dc40c59dbaaa6a985c6260f9435daa4e272`).
   - `source_citation`: Verbatim `SourcedParameterRecord.patent_reference` from frozen `exodus_patent_geometry.py`.
   - `known_limitations`: Verbatim `SourcedParameterRecord.notes` from frozen `exodus_patent_geometry.py`.
   - `units`: Verbatim `SourcedParameterRecord.units` from frozen `exodus_patent_geometry.py`.
   - `display_value`: Exact deterministic per-symbol/per-embodiment string fixed in §2.4 below.
   - `planner_categories`: Exact ASCII-sorted list of every `category_id` in §1.2 whose `linked_symbols` contains `symbol`.
   - `charter_categories`: Exact ASCII-sorted list from §2.2 keyed by `provenance_category`.
   - `missing_info_status`: Exact enum value per symbol fixed in §2.4 below.
   - `blocks_physical_specification`: `true` iff `provenance_category === "PATENT_OMITTED_UNKNOWN"`; `false` otherwise.
3. **Zero Optional Branches for `modeling_surrogate_disclosure`:**
   - On **`D_enclosure` ONLY**: Mandatory non-null object:
     ```json
     {
       "note": "Frozen exodus_patent_geometry.py assigns a 0.025 m default enclosure margin surrogate solely for domain construction; exact physical ITO-lined box dimensions and stand clearances are omitted in US11511891B2.",
       "surrogate_scope": "NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC",
       "surrogate_value_si": 0.025,
       "units": "m"
     }
     ```
   - On **ALL OTHER 18 symbols** (including `r_tip`, `tan_delta`, `wiring_geometry`): strictly **`null`**.
4. **`V3-PROV-03` (Source-Reference Override Separation & Epistemic Non-Inheritance):**
   - `is_override_from_source_reference_nominal: boolean` is `true` **iff** the symbol is non-omitted AND `model_consumed_si !== source_reference_nominal_si`; `override_context` is non-null **iff** `is_override_from_source_reference_nominal === true`.
   - Exact authoritative overrides across the two embodiments (all other 18 records have `is_override_from_source_reference_nominal: false` and `override_context: null`):
     - **`FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE` → `W_base`:**
       `{ "consumed_value_si": 0.05715, "embodiment_id": "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE", "override_reason": "9-blade FIG. 21 span (9 x 0.25 in = 57.15 mm) overrides single-stage schematic 0.03 m assumption", "source_reference_nominal_si": 0.03 }`
     - **`FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC` → `epsilon_r`:**
       `{ "consumed_value_si": 1, "embodiment_id": "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC", "override_reason": "Single-stage FIGS. 4-8 schematic uses vacuum baseline (1) overriding FIG. 21 epoxy estimate (3.8)", "source_reference_nominal_si": 3.8 }`
   - **Epistemic Non-Inheritance Invariant:** Whenever `is_override_from_source_reference_nominal === true`, `charter_categories` MUST include `"WHAT-IF PARAMETER"` and `provenance_category` MUST NOT remain `"PATENT_EXPLICIT_VALUE"` (`OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION`).

### 2.4 Complete 19-Record Authoritative Dual-Embodiment Table (Canonical Order `1..19`) (`V3-PROV-04`, `V3S-R3-F2`)

Directly verified against frozen `exodus_patent_geometry.py` (`blob 18ae4dc40c59dbaaa6a985c6260f9435daa4e272`). Rows `1..19` define the exact fixed canonical order of `parameters` and authoritative `display_value` strings for BOTH embodiments (`name`, `source_citation`, and `known_limitations` project verbatim from `SourcedParameterRecord.{name, patent_reference, notes}` — also materialized verbatim in both complete golden asset fixtures in §6.5):

| # | `symbol` | `units` | `provenance_category` | `source_reference_nominal_si` | `patent_nominal_si` | FIG. 21 `planner_value_si` (`num_blades=9`) | FIGS. 4–8 `planner_value_si` (`num_blades=1`) | `missing_info_status` | Exact Authoritative `display_value` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `V` | `V` | `PATENT_EXPLICIT_VALUE` | `25000` | `25000` | `25000` | `25000` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | `25000 V (+25 kVDC patent nominal; supply up to +40 kVDC)` |
| 2 | `P` | `m` | `PATENT_EXPLICIT_VALUE` | `0.00635` | `0.00635` | `0.00635` | `0.00635` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | `6.35 mm (0.25 in patent nominal)` |
| 3 | `N` | `m` | `PATENT_EXPLICIT_VALUE` | `0.00635` | `0.00635` | `0.00635` | `0.00635` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | `6.35 mm (0.25 in patent nominal)` |
| 4 | `T1` | `m` | `PATENT_EXPLICIT_VALUE` | `0.00127` | `0.00127` | `0.00127` | `0.00127` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | `1.27 mm (0.05 in patent nominal)` |
| 5 | `Q` | `m` | `PATENT_EXPLICIT_VALUE` | `0.1016` | `0.1016` | `0.1016` | `0.1016` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | `101.6 mm (4.0 in patent nominal)` |
| 6 | `S` | `m` | `PATENT_EXPLICIT_VALUE` | `0.00635` | `0.00635` | `0.00635` | `0.00635` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | `6.35 mm (0.25 in patent nominal)` |
| 7 | `S1` | `m` | `DERIVED_FROM_PATENT` | `0.0127` | `0.0127` | `0.0127` | `0.0127` | `DERIVED_FROM_PATENT_NOMINALS` | `12.7 mm (0.50 in derived S + P)` |
| 8 | `T` | `m` | `DERIVED_FROM_PATENT` | `0.01397` | `0.01397` | `0.01397` | `0.01397` | `DERIVED_FROM_PATENT_NOMINALS` | `13.97 mm (0.55 in derived S1 + T1)` |
| 9 | `T2` | `m` | `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` | `0.00025` | `null` | `0.00025` | `0.00025` | `UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE` | `0.25 mm (external copper-tape thickness estimate)` |
| 10 | `M` | `m` | `DERIVED_FROM_PATENT` | `0.00127` | `0.00127` | `0.00127` | `0.00127` | `DERIVED_ASSUMES_UNTAPERED_PROFILE` | `1.27 mm (derived M = T1, untapered rectangular assumption)` |
| 11 | `O` | `m` | `MODELING_ASSUMPTION` | `0` | `null` | `0` | `0` | `MODELING_ASSUMPTION_UNBOUNDED` | `0 m (centered baseline modeling assumption)` |
| 12 | `W_gnd` | `m` | `PATENT_EXPLICIT_VALUE` | `0.0508` | `0.0508` | `0.0508` | `0.0508` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | `50.8 mm (2.0 in initial copper tape patent nominal)` |
| 13 | `U` | `m` | `MODELING_ASSUMPTION` | `0.025` | `null` | `0.025` | `0.025` | `MODELING_ASSUMPTION_UNBOUNDED` | `25 mm (enclosure clearance modeling assumption)` |
| 14 | `W_base` | `m` | `MODELING_ASSUMPTION` | `0.03` | `null` | `0.05715` *(override)* | `0.03` | `MODELING_ASSUMPTION_UNBOUNDED` | FIG. 21: `57.15 mm (2.25 in; 9-blade FIG. 21 span override)` / FIGS. 4–8: `30 mm (single-stage FIGS. 4-8 schematic modeling assumption)` |
| 15 | `epsilon_r` | `dimensionless` | `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` | `3.8` | `null` | `3.8` | `1` *(override)* | `UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE` | FIG. 21: `3.8 (generic HV potting epoxy external estimate)` / FIGS. 4–8: `1 (vacuum schematic baseline override)` |
| 16 | `r_tip` | `m` | `PATENT_OMITTED_UNKNOWN` | `null` | `null` | **`null`** | **`null`** | `OMITTED_IN_PATENT_UNKNOWN` | `UNKNOWN / OMITTED IN PATENT` |
| 17 | `tan_delta` | `dimensionless` | `PATENT_OMITTED_UNKNOWN` | `null` | `null` | **`null`** | **`null`** | `OMITTED_IN_PATENT_UNKNOWN` | `UNKNOWN / OMITTED IN PATENT` |
| 18 | `D_enclosure` | `m` | `PATENT_OMITTED_UNKNOWN` | `null` | `null` | **`null`** *(surrogate `0.025` segregated)* | **`null`** *(surrogate `0.025` segregated)* | `OMITTED_IN_PATENT_UNKNOWN` | `UNKNOWN / OMITTED IN PATENT` |
| 19 | `wiring_geometry` | `m` | `PATENT_OMITTED_UNKNOWN` | `null` | `null` | **`null`** | **`null`** | `OMITTED_IN_PATENT_UNKNOWN` | `UNKNOWN / OMITTED IN PATENT` |

### 2.5 Complete Closed TypeScript Schemas (`additionalProperties: false`) (`V3-PROV-05`, `V3S-R3-F2`)

Every interface below is **completely closed** (exact key sets listed in UTF-16 sorted order; zero undefined referenced interfaces; `overall_readiness_status` reconciled on BOTH `V3PlannerAsset` [14 top-level keys] and `V3ResearchPlanExport` [14 top-level keys]):

```ts
type EmbodimentId =
  | "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"
  | "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC";

type P2ProvenanceCategory =
  | "PATENT_EXPLICIT_VALUE"
  | "DERIVED_FROM_PATENT"
  | "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED"
  | "MODELING_ASSUMPTION"
  | "PATENT_OMITTED_UNKNOWN";

type CharterCategory =
  | "ESTABLISHED MODEL"
  | "EXPERIMENTAL MEASUREMENT"
  | "PUBLISHED HYPOTHESIS"
  | "UNVERIFIED NUMERICAL OUTPUT"
  | "WHAT-IF PARAMETER";

type MissingInfoStatus =
  | "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED"
  | "DERIVED_FROM_PATENT_NOMINALS"
  | "DERIVED_ASSUMES_UNTAPERED_PROFILE"
  | "UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE"
  | "MODELING_ASSUMPTION_UNBOUNDED"
  | "OMITTED_IN_PATENT_UNKNOWN";

type PlannerCategoryId =
  | "geometry"
  | "electrode_assembly"
  | "dielectric"
  | "electrical_input"
  | "environment"
  | "instrumentation"
  | "confounders"
  | "evidence_grade"
  | "safety";

type NullControlId = "NC-VAC" | "NC-POL" | "NC-FLIP" | "NC-WALL" | "NC-DUMMY" | "NC-ISO";
type ConfounderId = "H2-DRIFT" | "H2-ION" | "H2-WALL" | "H2-WIRE";

type ReadinessEvidenceRealm =
  | "THEORETICAL_PREDICTION_ESTABLISHED_MODEL"
  | "SCOPED_NUMERICAL_BASELINE_UNRESOLVED"
  | "PUBLISHED_PATENT_HYPOTHESIS"
  | "PEER_REVIEWED_LITERATURE_MEASUREMENT"
  | "UNKNOWN_OMITTED_PARAMETER"
  | "PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED";

type ReadinessStatus =
  | "BLOCKED_BY_OMITTED_PHYSICAL_PARAMETERS"
  | "BLOCKED_BY_UNRESOLVED_COMPUTATIONAL_UNCERTAINTY"
  | "REQUIRED_BEFORE_ANY_PHYSICAL_TESTING"
  | "REFERENCE_ONLY_NOT_DUT_MEASUREMENT"
  | "NOT_AUTHORIZED_PROVISIONAL_PLAN_ONLY";

interface EpistemicClassifications {             // Exact 6 keys (UTF-16 sorted)
  charter_categories: [
    "ESTABLISHED MODEL",
    "EXPERIMENTAL MEASUREMENT",
    "PUBLISHED HYPOTHESIS",
    "UNVERIFIED NUMERICAL OUTPUT",
    "WHAT-IF PARAMETER"
  ];
  chatgpt_review_is_not_independent_solver_execution: true;
  computational_acceptance_is_not_experimental_validation: true;
  p3_scalar_and_nuclear_hypotheses_excluded: true;
  provenance_categories: [
    "DERIVED_FROM_PATENT",
    "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
    "MODELING_ASSUMPTION",
    "PATENT_EXPLICIT_VALUE",
    "PATENT_OMITTED_UNKNOWN"
  ];
  whole_body_propulsion_not_established: true;
}

interface ModelingSurrogateDisclosure {          // Exact 4 keys
  note: string;
  surrogate_scope: "NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC";
  surrogate_value_si: 0.025;
  units: "m";
}

interface OverrideContext {                      // Exact 4 keys
  consumed_value_si: number;
  embodiment_id: EmbodimentId;
  override_reason: string;
  source_reference_nominal_si: number;
}

interface PlannerParameterRecord {               // Exact 18 keys
  blocks_physical_specification: boolean;
  charter_categories: CharterCategory[];         // ASCII-sorted, unique, exact per §2.2
  display_value: string;                         // "UNKNOWN / OMITTED IN PATENT" iff planner_value_si === null
  is_override_from_source_reference_nominal: boolean;
  known_limitations: string;                     // Exact SourcedParameterRecord.notes
  missing_info_status: MissingInfoStatus;
  model_consumed_si: number | null;              // Strictly null for PATENT_OMITTED_UNKNOWN
  modeling_surrogate_disclosure: ModelingSurrogateDisclosure | null; // Non-null ONLY on D_enclosure
  name: string;                                  // Exact SourcedParameterRecord.name
  override_context: OverrideContext | null;      // Non-null iff is_override_from_source_reference_nominal === true
  patent_nominal_si: number | null;              // Non-null ONLY on PATENT_EXPLICIT_VALUE & DERIVED_FROM_PATENT
  planner_categories: PlannerCategoryId[];       // ASCII-sorted inverse index of §1.2 linked_symbols
  planner_value_si: number | null;               // Strictly null iff provenance_category === "PATENT_OMITTED_UNKNOWN"
  provenance_category: P2ProvenanceCategory;
  source_citation: string;                       // Exact SourcedParameterRecord.patent_reference
  source_reference_nominal_si: number | null;    // Frozen SourcedParameterRecord.nominal_value_si; null on 4 omitted
  symbol: string;
  units: string;
}

interface PlannerCategoryRecord {                // Exact 6 keys
  category_id: PlannerCategoryId;
  category_label: string;
  linked_control_ids: NullControlId[];           // ASCII-sorted, unique
  linked_symbols: string[];                      // ASCII-sorted, unique
  missing_input_and_safety_boundary: string;
  recorded_scope_summary: string;
}

interface ContestedDerivationObligation {        // Exact 4 keys
  audit_summary: string;
  disposition: "CONTESTED_DERIVATION_PROOF_OBLIGATION" | "PUBLISHED_HYPOTHESIS";
  equation_ref: "US11511891B2_EQ_4" | "US11511891B2_EQ_11";
  source_contract: "docs/EXODUS_MODEL_CONTRACT.md";
}

interface GovernanceAndScientificDisclosures {   // Exact 13 keys
  combined_uncertainty_rss_n: null;
  conservative_uncertainty_linear_n: null;
  contested_derivation_proof_obligations: ContestedDerivationObligation[]; // Exact 2-item array: Eq. 4 then Eq. 11
  covariance_exception_enabled: false;
  eq4_eq11_proof_obligations_preserved: true;
  explorer_p2_computational_integration_status: "NOT_AUTHORIZED";
  p2_computational_resolution_code: "NOT_RESOLVED";
  p2_computational_resolution_display: "P2 Computational Resolution: NOT RESOLVED";
  physical_propulsion_validation_established: false;
  qualification_mode: "PRODUCTION_STRICT_REGISTRY_CERTIFICATION";
  v2_ui_3d_exodus_literal_preserved: "PENDING_SCIENTIFIC_ACCEPTANCE";
  whole_body_thrust_code: "NOT_MEASURED_NOT_ESTABLISHED";
  whole_body_thrust_display: "WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED";
}

interface NullControlPlanRecord {                // Exact 14 keys
  case_specific_2d_model_caveat: string | null;  // Mandatory non-null on NC-WALL; null on other 5
  control_id: NullControlId;
  control_name: string;
  h0_prediction: string;
  h1_prediction: string;
  h2_confounder_signature: string;
  linked_missing_parameters: string[];           // ASCII-sorted subset of the 4 omitted symbols
  non_unique_inference_qualification: string;    // Mandatory non-empty on ALL 6 controls
  observable_and_units: string;
  pre_test_evidence_requirement: string;
  primary_confounders: ConfounderId[];           // ASCII-sorted, unique, exact per §4.2
  required_co_controls: NullControlId[];         // ASCII-sorted, unique, non-empty
  uncertainty_requirement: string;               // Mandatory combined measurement uncertainty ± sigma_F requirement
  unresolved_question: string;
}

interface ResearchReadinessItem {                // Exact 9 keys
  blocks_experimental_interpretation: boolean;
  charter_category: CharterCategory;
  evidence_realm: ReadinessEvidenceRealm;
  item_id: "RR-01" | "RR-02" | "RR-03" | "RR-04" | "RR-05" | "RR-06";
  linked_control_ids: NullControlId[];           // ASCII-sorted
  linked_symbols: string[];                      // ASCII-sorted
  readiness_status: ReadinessStatus;
  summary: string;
  title: string;
}

interface SourceProvenanceAsset {                // Exact 9 keys
  computational_outputs_ingested: false;
  frozen_kernel_blobs: {
    "docs/V1_SOLVER_INTEGRATION_SPEC.md": "3ccf8ae0e8caa4d367d93eddd173dda98a13f00a";
    "docs/V2_FORCE_STORY_SPEC.md": "7d4b66be574b937f3750d135f351d3b1e6e3f142";
    "electrostatics_baseline.py": "97f65dfa25db7730323edd5e52c98b17371fdeaa";
    "electrostatics_numerics.py": "a29f1f3a55946f33760179677dd3dbeb6a2ebde2";
  };
  p2_r18_documentary_citation: {
    canonical_payload_sha256: "e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e";
    evidence_path: "docs/evidence/p2_r18_full_article_evidence.json";
    raw_file_sha256: "993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571";
    review_url: "https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6265903736";
  };
  patent_geometry_source_blob_sha1: "18ae4dc40c59dbaaa6a985c6260f9435daa4e272";
  patent_geometry_source_path: "exodus_patent_geometry.py";
  repository: "aguacatero/scalar-wave-viz";
  source_commit_sha: string;                     // 40-hex lowercase pinned at V3-A generation
  v3_spec_blob_sha1: string;                     // 40-hex lowercase pinned at V3-A generation
  v3_spec_path: "docs/V3_TEST_ARTICLE_PLANNER_SPEC.md";
}

interface SourceProvenanceExport extends SourceProvenanceAsset { // Exact 10 keys
  planner_asset_projection_sha256: string;       // 64-hex lowercase matching validated asset
}

interface V3PlannerAsset {                       // Exact 14 top-level keys (UTF-16 sorted)
  asset_kind: "V3_PLANNER_CANONICAL_ASSET";
  embodiment_id: EmbodimentId;
  epistemic_classifications: EpistemicClassifications;
  governance_and_scientific_disclosures: GovernanceAndScientificDisclosures;
  mandatory_safety_and_non_construction_disclaimer: string; // Exact constant from §1.5
  null_control_requirements: NullControlPlanRecord[]; // Exact 6 records
  num_blades: 1 | 9;                             // 9 for FIG_21; 1 for FIGS_4_TO_8
  overall_readiness_status: "NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION";
  parameters: PlannerParameterRecord[];          // Exact 19 records
  planner_categories: PlannerCategoryRecord[];   // Exact 9 records
  projection_payload_sha256: string;             // 64-hex lowercase
  research_readiness_checklist: ResearchReadinessItem[]; // Exact 6 records
  schema_version: "v3.0";
  source_provenance: SourceProvenanceAsset;
}

interface V3PlannerBundle {                      // Exact 4 top-level keys (UTF-16 sorted)
  assets_by_embodiment: {
    FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE: V3PlannerAsset;
    FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC: V3PlannerAsset;
  };
  bundle_kind: "V3_PLANNER_DUAL_EMBODIMENT_BUNDLE";
  default_embodiment_id: "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE";
  schema_version: "v3.0";
}

interface V3ResearchPlanExport {                 // Exact 14 top-level keys (UTF-16 sorted)
  embodiment_id: EmbodimentId;
  epistemic_classifications: EpistemicClassifications;
  export_kind: "PROVISIONAL_RESEARCH_PLAN_NOT_MANUFACTURING_SPEC";
  export_payload_sha256: string;                 // 64-hex lowercase
  governance_and_scientific_disclosures: GovernanceAndScientificDisclosures;
  mandatory_safety_and_non_construction_disclaimer: string; // Exact constant from §1.5
  null_control_requirements: NullControlPlanRecord[]; // Exact 6 typed records
  num_blades: 1 | 9;                             // 9 for FIG_21; 1 for FIGS_4_TO_8
  overall_readiness_status: "NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION";
  parameters: PlannerParameterRecord[];          // Exact 19 records
  planner_categories: PlannerCategoryRecord[];   // Exact 9 records
  research_readiness_checklist: ResearchReadinessItem[]; // Exact 6 records
  schema_version: "v3.0";
  source_provenance: SourceProvenanceExport;
}

interface V3AssetValidationResult {
  digest_computable: boolean;                    // false iff Phase 0 failed; true iff Phase 0 passed
  errors: ValidationErrorCode[];                 // Complete ASCII-sorted deduplicated list
  ok: boolean;                                   // true iff errors.length === 0
  primary_error_code: ValidationErrorCode | null; // Highest-precedence code per §2.6.4, or null iff ok
}

interface V3BundleValidationResult {
  assets: Partial<Record<EmbodimentId, V3AssetValidationResult>>;
  errors: ValidationErrorCode[];                 // Complete ASCII-sorted union of bundle + per-asset errors
  ok: boolean;                                   // true iff errors.length === 0
  primary_error_code: ValidationErrorCode | null;
}
```

### 2.6 Single Deterministic Production Validation Pipeline (`V3-PROV-06`, `V3S-R5-F1` Closed; `V3S-R6-F1` Remediated)

**Core Rule:** Copying source SHA-256 strings into a projected asset NEVER independently establishes projection integrity. Every positive and negative acceptance fixture in §2.7 executes through the **exact same single production pipeline** below with **ZERO test-only schema bypasses**.

#### 2.6.0 Normative Pinned Unicode 16.0.0 NFC (`v3Nfc`), Recursive Typed Structural Equality (`v3StructurallyEqual`), Normalized Set Equality (`v3NormalizedStringSetEquals`), Strict Set-Array Ordering (`v3IsStrictlyAsciiSortedUnique`) & Recursive Closed Projection (`projectClosed`) (`V3S-R6-F1`)

JavaScript strict inequality (`!==`) compares arrays, sets, and objects by memory reference rather than value, and unversioned host built-in Unicode normalizers (`unicodedata.normalize("NFC", s)` in Python vs. `s.normalize("NFC")` in Node.js/browsers) diverge across Unicode versions (e.g., `U+0897` between Unicode `15.0.0`/`15.1.0` and `16.0.0`; `U+1E6E3` between `16.0.0` and `17.0.0`). **ALL** string normalizations and structured comparisons across **every** predicate (`P0`–`P8` — including `P2`, `P3`, `P4a`, `P4b`, `P4c`, `P4d`, `P4e`, `P4f`, `P5`, `P6`, `P7`, `P8`, §2.6.3 bundle validation, and §6.1/§6.3 serialization) in Python, Node.js, and future offline browsers MUST exclusively use the normative primitives below — NEVER collection reference equality (`===`/`!==` on arrays, sets, or objects) and NEVER unversioned host built-in `unicodedata.normalize("NFC", ...)` or `String.prototype.normalize("NFC")`:

0. **Pinned Unicode `16.0.0` NFC Function (`v3Nfc(s)` — Option A, `V3-NFC-16.0.0`; Complete Normative Artifact & Algorithm Spec in §6.1(1)(h)):** Every `v3Nfc(s)` call across §2.6–§6.6 invokes ONE self-contained, zero-dependency, offline-compatible UAX #15 NFC engine backed by the single pinned Unicode Standard **`16.0.0`** normalization dataset (`ccc` [934], `decomp` [2,081], `comp` [961], `58,493`-byte artifact SHA-256 `7ff52849...` + algorithmic Hangul `U+AC00..U+D7A3` & Hangul Jamo `L+V`/`LV+T`). It preserves the **entire** valid Unicode scalar domain (`1,112,064` scalars: `U+0000..U+10FFFF` excluding lone UTF-16 surrogates `U+D800..U+DFFF`) without narrowing accepted scalars; any valid scalar absent from the pinned `16.0.0` tables deterministically carries `ccc = 0`, identity decomposition, and zero table compositions **except** the algorithmic Hangul syllable and Jamo ranges defined in Unicode `16.0.0` UAX #15 §12 / §6.1(1)(h).
1. **Independence from Object & Collection Identity:** `v3StructurallyEqual(a, b)`, `v3NormalizedStringSetEquals(a, b)`, and `v3IsStrictlyAsciiSortedUnique(arr)` depend solely on JSON value structure, types, and `v3Nfc` code points — NEVER on JS reference identity (`===`/`!==`/`Object.is` on arrays, sets, or objects) or Python identity (`is`). Two separately allocated or separately parsed JSON collections representing the same logical structure MUST compare `true`.
2. **Unsupported Value Guard (Fail-Closed):** Neither operand may be `undefined`, a `function`, a `symbol`, a JS `BigInt`, a non-plain object/class instance, a circular reference, a non-finite float (`NaN`, `+Infinity`, `-Infinity`), a string containing a lone UTF-16 surrogate (`U+D800..U+DFFF`), or an object with `v3Nfc`-colliding keys. Phase 0 rejects all of these before these helpers are reached; if invoked defensively on any unsupported value, every helper MUST fail closed (`throw` / reject).
3. **Strict JSON Kind Discrimination (Zero Coercion):** Classify every value into exactly one of six mutually exclusive kinds:
   - `null` (`x === null` in JS; `x is None` in Python),
   - `boolean` (`typeof x === "boolean"` in JS; `isinstance(x, bool)` in Python — checked **before** `int`!),
   - `number` (`typeof x === "number" && Number.isFinite(x)` in JS; `isinstance(x, (int, float)) and not isinstance(x, bool)` after §6.1 binary64 representability check in Python),
   - `string` (`typeof x === "string"` in JS; `isinstance(x, str)` in Python),
   - `array` (`Array.isArray(x)` in JS; `isinstance(x, list)` in Python),
   - `plain_object` (non-null, non-array object whose prototype is `Object.prototype` or `null` in JS; `isinstance(x, dict)` with `str` keys in Python).
   If `kind(a) !== kind(b)`, immediately return `false` (`true !== 1`, `false !== 0`, `null !== 0`, `null !== ""`, `null !== false`, `[] !== {}`, `"1" !== 1`).
4. **Kind-Specific Recursive Comparison (`v3StructurallyEqual(a, b)`):**
   - `null`: return `true`.
   - `boolean`: return `a === b`.
   - `number` (IEEE-754 binary64 value semantics): convert both finite numeric operands to IEEE-754 binary64 (`Number(a)` / `float(a)` — after §6.1 exact-representability validation on Python `int`) and return `a_f64 === b_f64` (`-0.0` equals `+0.0`, `1` equals `1.0`, `25000` equals `25000.0`).
   - `string` (Pinned Unicode `16.0.0` NFC code-point identity): return `v3Nfc(a) === v3Nfc(b)` (NEVER unversioned host `a.normalize("NFC")` or `unicodedata.normalize("NFC", a)`).
   - `array` (exact length & element-order recursion): return `a.length === b.length` AND for every index `0 <= i < a.length`, `v3StructurallyEqual(a[i], b[i])` is `true`.
   - `plain_object` (exact `v3Nfc` key-set & recursive value comparison; key insertion order ignored): construct `v3Nfc`-keyed maps `Ma`, `Mb` (Phase 0 already guaranteed no `v3Nfc` key collisions); return `keys(Ma).size === keys(Mb).size` AND for every `v3Nfc` key `k ∈ keys(Ma)`, `k ∈ keys(Mb)` AND `v3StructurallyEqual(Ma[k], Mb[k])` is `true`.
5. **Explicit Normalized String-Set Equality (`v3NormalizedStringSetEquals(actualArr, expectedArr)`):** Given two validated string arrays (`string[]`), construct `v3Nfc`-normalized element sets `Sa = { v3Nfc(s) | s ∈ actualArr }` and `Sb = { v3Nfc(s) | s ∈ expectedArr }` (rejecting any non-string element or lone surrogate fail-closed). Return `true` iff `Sa.size === Sb.size` AND for every `s ∈ Sa`, `Sb.has(s)` (Python: `len(Sa) == len(Sb) and all(s in Sb for s in Sa)`). This explicitly replaces set-reference inequality (`new Set(a) !== new Set(b)`) across `P4a`, `P4b`, and §2.6.3 bundle key-set validation.
6. **Canonical Set-Valued Array Normalization, Strict Ordering & Uniqueness (`v3IsStrictlyAsciiSortedUnique(arr)`):** Given any Phase-0-validated set-valued `string[]`, first normalize every element with pinned `V3-NFC-16.0.0`: `N = [v3Nfc(s) for s in arr]` (rejecting any non-string element or lone surrogate fail-closed). Return `true` iff for every adjacent pair `0 <= i < N.length - 1`, `N[i] < N[i + 1]` under strict unsigned UTF-16 code-unit order (JavaScript `<` on strings; Python `<` on UTF-16-BE-encoded bytes `N[i].encode("utf-16-be") < N[i+1].encode("utf-16-be")`, which coincides identically with ASCII code-point order on all ASCII strings). Because strict `<` is applied **after** `v3Nfc`, BOTH unsorted elements AND raw or `V3-NFC-16.0.0`-equivalent duplicate elements (including `"e\u0301"` / `"\u00e9"` AND cross-version `"a\u0345\u0897"` / `"a\u0897\u0345"`) fail deterministically across every runtime.
7. **Recursive Closed Projection (`projectClosed(val, schemaNode)`):** Given any Phase-0-valid value `val` and its §2.5 schema node, recursively constructs a projection containing **only** the `v3Nfc`-normalized keys in `schemaNode.allowedKeys`, applying `projectClosed` recursively to every nested schema-governed object, nullable schema-governed object (preserving `null` when `null`), and element of every array of schema-governed objects. Extra keys (whether in `FORBIDDEN_P2_COMPUTATIONAL_KEYS` or generic extra keys) are already captured deterministically by `P1` and `P0_EXTRA`, so projecting onto closed allowed keys before `P3`, `P4c`, `P4e`, `P4f`, `P5`, `P6`, `P7` guarantees that extra keys never cause spurious semantic tampering codes while preserving every required field intact.

#### 2.6.1 Per-Embodiment Independently Pinned Trust Roots (Production vs. Documentation Fixtures)

1. **Production Trust Root (compiled into future Slice `V3-A` read-only validators `explorer/v3_planner_validator.js` & `v3_planner_validator.py`, strictly separate from the untrusted JSON data file):**
   - `PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT["FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"]` (64-hex digest of the production FIG. 21 preimage),
   - `PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT["FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"]` (64-hex digest of the production FIGS. 4–8 preimage),
   - `PINNED_SOURCE_COMMIT_SHA` (real 40-hex commit SHA at `V3-A` generation),
   - `PINNED_V3_SPEC_BLOB_SHA1` (real 40-hex Git blob SHA-1 of the accepted `docs/V3_TEST_ARTICLE_PLANNER_SPEC.md`).
2. **Documentation-Only Fixture Trust Root (strictly isolated from production):**
   - Used ONLY to verify the 6 complete documentation-only golden fixtures embedded in §6.5 (`DOC_FIXTURE_SOURCE_COMMIT_SHA = "1111111111111111111111111111111111111111"`, `DOC_FIXTURE_V3_SPEC_BLOB_SHA1 = "2222222222222222222222222222222222222222"`, `DOC_FIXTURE_PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT`). Future production validators MUST reject any asset carrying those documentary anchor SHAs (`SOURCE_PROVENANCE_MISMATCH` + `PROJECTION_DIGEST_MISMATCH`).

#### 2.6.2 Three-Phase Single-Asset Production Validation Algorithm (`validateV3PlannerAsset`)

- **Phase 0 — Fatal Short-Circuit Parse, Encoding, Binary64-Domain, Version & Complete Recursive Structural Schema Gate (`digest_computable: false` on failure):**
  Executes strictly in order `1 → 7` below and **returns immediately** on the FIRST failing step `s` with `{ ok: false, digest_computable: false, primary_error_code: code(s), errors: [code(s)] }`. Compound fatal inputs containing multiple Phase-0 violations (or a Phase-0 violation combined with Phase-1/Phase-2 violations) therefore deterministically return ONLY the earliest Phase-0 gate code in order `1 → 7` without executing Phase 1 or Phase 2 and without attempting digest computation:
  1. `RAW_DUPLICATE_JSON_KEY`: (raw JSON text entrypoint only) any JSON object at any nesting depth contains duplicate raw keys.
  2. `NORMALIZED_KEY_COLLISION`: any object at any nesting depth contains two distinct keys whose pinned Unicode `16.0.0` `v3Nfc(k)` forms (§6.1(1)(h)) are equal (e.g., `"\u00e9"` and `"e\u0301"`, OR `"a\u0345\u0897"` and `"a\u0897\u0345"`).
  3. `INVALID_UNICODE_SURROGATE`: invalid UTF-8 bytes or any lone UTF-16 surrogate (`U+D800..U+DFFF`, e.g., unpaired `"\uD800"`, `"\uD839"`, `"\uDEE3"`, or reversed `"\uDEE3\uD839"`) in any key or string value at any nesting depth. **Strict RFC 8259 §7 Paired-Surrogate Decoding Order (`V3S-R7-F1`):** At raw JSON text entrypoints, strict RFC 8259 JSON string decoding MUST pair adjacent valid UTF-16 surrogate escape sequences (`\uD800..\uDBFF` immediately followed by `\uDC00..\uDFFF`, e.g., `\uD839\uDEE3` → `U+1E6E3` or `\uD835\uDC38` → `U+1D438`) into their single supplementary Unicode scalar value **BEFORE** running this lone-surrogate rejection gate. Valid supplementary scalars encoded either as RFC 8259 surrogate-pair escapes (`\uD839\uDEE3`) or as literal UTF-8 bytes (`0xF0 0x9E 0x9B 0xA3`) MUST NOT trigger `INVALID_UNICODE_SURROGATE`.
  4. `INVALID_NON_FINITE_OR_TYPE`: invalid RFC 8259 JSON syntax (explicitly including JavaScript-only braced Unicode escapes such as `\u{1E6E3}` on the raw JSON wire, which violate RFC 8259 §7's mandatory four-hex-digit `\uXXXX` grammar — `V3S-R7-F1`), non-plain-object root, `undefined`/function/symbol/circular reference, `NaN`/`±Infinity`, JS `BigInt`, binary64 overflow literal (e.g., `1e400`), nonzero-mantissa underflow to zero (e.g., `1e-400`), raw JSON Class A integer token or programmatic Python `int` not exactly representable in IEEE-754 binary64 (e.g., `9007199254740993`, `10^20 + 1`; exact §6.1 binary64 domain contract), or boolean passed where a JSON number is required. *(Note: raw JSON syntax errors cannot construct a JSON AST and therefore fail immediately with `INVALID_NON_FINITE_OR_TYPE`, `digest_computable: false`.)*
  5. `UNSUPPORTED_SCHEMA_VERSION`: `typeof asset.schema_version !== "string"` OR `v3Nfc(asset.schema_version) !== "v3.0"`.
  6. `UNKNOWN_EMBODIMENT_ID`: `typeof asset.embodiment_id !== "string"` OR `v3Nfc(asset.embodiment_id)` not in `{"FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE", "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"}`.
  7. `ASSET_STRUCTURAL_SHAPE_INVALID`: **Complete recursive structural container & primitive-type verification across EVERY schema-governed node in §2.5 (extra keys ALLOWED at every node during Phase 0 so `P1`/`P0_EXTRA` evaluate in Phase 1; semantic constant values checked in Phase 1):**
     - **Top-level `V3PlannerAsset` (14 required NFC keys):** `asset_kind: string`, `embodiment_id: string` (already validated in step 6), `epistemic_classifications: plain_object`, `governance_and_scientific_disclosures: plain_object`, `mandatory_safety_and_non_construction_disclaimer: string`, `null_control_requirements: plain_object[]`, `num_blades: finite integer number (non-boolean, Number.isInteger)`, `overall_readiness_status: string`, `parameters: plain_object[]`, `planner_categories: plain_object[]`, `projection_payload_sha256: 64-char lowercase hex string (/^[0-9a-f]{64}$/)`, `research_readiness_checklist: plain_object[]`, `schema_version: "v3.0"` (step 5), `source_provenance: plain_object`.
     - **`EpistemicClassifications` (6 required keys):** `charter_categories: string[]`, `provenance_categories: string[]`, and all 4 boolean flags (`chatgpt_review_is_not_independent_solver_execution`, `computational_acceptance_is_not_experimental_validation`, `p3_scalar_and_nuclear_hypotheses_excluded`, `whole_body_propulsion_not_established`): `boolean`.
     - **`GovernanceAndScientificDisclosures` (13 required keys):** `combined_uncertainty_rss_n: number | null`, `conservative_uncertainty_linear_n: number | null` *(structural `number | null` so `F1-NEG-14A` `null → 0` passes Phase 0 and is caught semantically by Phase 1 `P5`, whereas `"0"` or missing fails Phase 0)*, `contested_derivation_proof_obligations: plain_object[]` (each element recursively requiring 4 `string` keys: `audit_summary`, `disposition`, `equation_ref`, `source_contract`), 3 `boolean` flags (`covariance_exception_enabled`, `eq4_eq11_proof_obligations_preserved`, `physical_propulsion_validation_established`), and 7 `string` fields (`explorer_p2_computational_integration_status`, `p2_computational_resolution_code`, `p2_computational_resolution_display`, `qualification_mode`, `v2_ui_3d_exodus_literal_preserved`, `whole_body_thrust_code`, `whole_body_thrust_display`).
     - **`SourceProvenanceAsset` (9 required keys):** `computational_outputs_ingested: boolean`, `frozen_kernel_blobs: plain_object` (recursively requiring all 4 frozen blob keys as `string`), `p2_r18_documentary_citation: plain_object` (recursively requiring 4 `string` keys: `canonical_payload_sha256`, `evidence_path`, `raw_file_sha256`, `review_url`), and 6 `string` fields (`patent_geometry_source_blob_sha1`, `patent_geometry_source_path`, `repository`, `source_commit_sha`, `v3_spec_blob_sha1`, `v3_spec_path`). *(For `V3ResearchPlanExport` validation in `V3-D`, `SourceProvenanceExport` additionally requires 10th key `planner_asset_projection_sha256: 64-hex lowercase string`.)*
     - **Every `parameters[i]` (`PlannerParameterRecord`, 18 required keys):** 8 `string` keys (`display_value`, `known_limitations`, `missing_info_status`, `name`, `provenance_category`, `source_citation`, `symbol`, `units`), 2 `boolean` keys (`blocks_physical_specification`, `is_override_from_source_reference_nominal`), 4 `number | null` keys (`model_consumed_si`, `patent_nominal_si`, `planner_value_si`, `source_reference_nominal_si`), 2 `string[]` keys (`charter_categories`, `planner_categories`), and 2 nullable nested plain objects:
       - `override_context`: `null` OR `plain_object` recursively requiring 4 keys (`consumed_value_si: number`, `embodiment_id: string`, `override_reason: string`, `source_reference_nominal_si: number`),
       - `modeling_surrogate_disclosure`: `null` OR `plain_object` recursively requiring 4 keys (`note: string`, `surrogate_scope: string`, `surrogate_value_si: number`, `units: string`).
     - **Every `planner_categories[i]` (`PlannerCategoryRecord`, 6 required keys):** 4 `string` keys (`category_id`, `category_label`, `missing_input_and_safety_boundary`, `recorded_scope_summary`) and 2 `string[]` keys (`linked_control_ids`, `linked_symbols`).
     - **Every `null_control_requirements[i]` (`NullControlPlanRecord`, 14 required keys):** 1 `string | null` key (`case_specific_2d_model_caveat`), 10 `string` keys (`control_id`, `control_name`, `h0_prediction`, `h1_prediction`, `h2_confounder_signature`, `non_unique_inference_qualification`, `observable_and_units`, `pre_test_evidence_requirement`, `uncertainty_requirement`, `unresolved_question`), and 3 `string[]` keys (`linked_missing_parameters`, `primary_confounders`, `required_co_controls`). *(Consequently, `NC-VAC.primary_confounders = null` fails safely here with `ASSET_STRUCTURAL_SHAPE_INVALID` and `digest_computable: false` before Phase 1 ever touches `primary_confounders`!)*
     - **Every `research_readiness_checklist[i]` (`ResearchReadinessItem`, 9 required keys):** 1 `boolean` key (`blocks_experimental_interpretation`), 6 `string` keys (`charter_category`, `evidence_realm`, `item_id`, `readiness_status`, `summary`, `title`), and 2 `string[]` keys (`linked_control_ids`, `linked_symbols`).
  - **Explicit Phase-0 Safety & Continuation Guarantee:** Phase 0 verifies every required key and recursive container/primitive type across the entire asset without rejecting unexpected extra keys or tampered semantic constant literals (`combined_uncertainty_rss_n: 0`, `p2_computational_resolution_code: "RESOLVED"`, `num_blades: 1` on `FIG_21`). Consequently, **whenever Phase 0 passes, (a) the entire asset is guaranteed safely traversable by every Phase-1 predicate with ZERO null-dereference or type errors, (b) `embodiment_id` is validated, and (c) the asset is guaranteed canonically serializable under `V3-CANON-JSON-1.0` (`digest_computable === true`).**

- **Phase 1 — Non-Short-Circuiting Authoritative Semantic Predicates (`P1`, `P0_EXTRA`, `P2`–`P7`; `digest_computable: true`):**
  Let `AUTH = AUTH_BY_EMBODIMENT[v3Nfc(asset.embodiment_id)]` and `OTHER_AUTH = AUTH_BY_EMBODIMENT[other_embodiment_id]`. ALL predicates below execute unconditionally without early return, use **exclusively** `v3Nfc` (`V3-NFC-16.0.0`), `v3StructurallyEqual`, `v3NormalizedStringSetEquals`, `v3IsStrictlyAsciiSortedUnique`, `projectClosed`, explicit `v3Nfc` string/set membership, and primitive `boolean`/`null`/`v3Nfc`-`string` equality (ZERO collection reference equality and ZERO unversioned host NFC calls anywhere across `P0`–`P8`), and insert every triggered code into set `E`:
  - **`P1` (`UNAUTHORIZED_P2_COMPUTATIONAL_FIELD`):** Recursively traverses every plain object (and array element) at every nesting depth in `asset`; fires iff any object contains a key whose `v3Nfc` form is in `FORBIDDEN_P2_COMPUTATIONAL_KEYS` (exact 21-key deny-list: `partial_diagnostic_rss_n`, `partial_diagnostic_linear_n`, `partial_diagnostic_components_n`, `partial_diagnostic_rss_display`, `partial_diagnostic_linear_display`, `partial_budget_status`, `physical_discrimination_target_n`, `blade_force_n`, `ground_force_n`, `dielectric_force_n`, `wall_reaction_n`, `h1_force_n`, `solver_residual_n`, `mesh_discretization_n`, `domain_clearance_n`, `axial_grid_sensitivity_estimate_n`, `discrete_momentum_closure_n`, `solver_linear_algebra_n`, `force_budget`, `convergence_metrics`, `p2_solver_results`).
  - **`P0_EXTRA` (`UNEXPECTED_EXTRA_KEY`):** Recursively traverses every schema-governed object in `asset` (top-level asset, `epistemic_classifications`, `governance_and_scientific_disclosures`, every `contested_derivation_proof_obligations[i]`, `source_provenance`, `frozen_kernel_blobs`, `p2_r18_documentary_citation`, every `parameters[i]`, non-null `override_context`, non-null `modeling_surrogate_disclosure`, every `planner_categories[i]`, every `null_control_requirements[i]`, every `research_readiness_checklist[i]`); fires iff any schema-governed object contains a key `k` whose `v3Nfc` form is NOT in that interface's closed allowed-key set (§2.5) **AND** `v3Nfc(k) ∉ FORBIDDEN_P2_COMPUTATIONAL_KEYS`.
    - **Suppression Rule S1:** Keys in `FORBIDDEN_P2_COMPUTATIONAL_KEYS` are owned exclusively by `P1` and NEVER also trigger `UNEXPECTED_EXTRA_KEY`. All subsequent semantic predicates (`P3`, `P4`, `P5`, `P6`, `P7`) apply recursive `projectClosed` (§2.6.0) before field comparison so an injected extra key never spuriously triggers a content-tampering code.
  - **`P2` (`BLADE_COUNT_MISMATCH`):** Fires iff `not v3StructurallyEqual(asset.num_blades, AUTH.num_blades)`.
  - **`P3` (`SOURCE_PROVENANCE_MISMATCH`):** Fires iff `not v3StructurallyEqual(projectClosed(asset.source_provenance, SourceProvenanceAsset), AUTH.source_provenance)` (verifying exact `repository`, pinned `source_commit_sha`, pinned `v3_spec_blob_sha1`, `patent_geometry_source_blob_sha1 === "18ae4dc40c59dbaaa6a985c6260f9435daa4e272"`, `computational_outputs_ingested === false`, documentary R18 hashes, and all 4 frozen kernel/spec blobs).
  - **`P4` (Authoritative 19-Record Parameter Table — 6 Sub-Predicates with Explicit Set/Ordered Structural Equality & Overlap/Suppression Rules):**
    Let `SYM_ORDER` be the 19 canonical symbols (§2.4), `actual_syms = [v3Nfc(p.symbol) for p in asset.parameters]`, `OMITTED_SYMS = {"r_tip", "tan_delta", "D_enclosure", "wiring_geometry"}`, `EMBODIMENT_DIFF_SYMS = {"W_base", "epsilon_r"}`, and `EXPECTED_PROVENANCE_CATEGORY_COUNTS = {"DERIVED_FROM_PATENT": 3, "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED": 2, "MODELING_ASSUMPTION": 3, "PATENT_EXPLICIT_VALUE": 7, "PATENT_OMITTED_UNKNOWN": 4}`. All string symbols/arrays are normalized via `v3Nfc` (`V3-NFC-16.0.0`) and guaranteed safe `string`/`string[]` by Phase 0:
    - **`P4a` (`PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID`):** Fires iff `actual_syms.length !== 19` OR `not v3NormalizedStringSetEquals(actual_syms, SYM_ORDER)` *(explicit normalized cardinality + membership check — NEVER collection reference inequality; because `SYM_ORDER` contains 19 distinct `v3Nfc` strings, `actual_syms.length === 19` AND `v3NormalizedStringSetEquals(actual_syms, SYM_ORDER)` holds iff zero symbols are missing, duplicated, or unknown)*.
    - **`P4b` (`ARRAY_ORDER_OR_SET_INVALID`):** Fires iff:
      1. `P4a` did NOT fire AND `not v3StructurallyEqual(actual_syms, SYM_ORDER)` (**Suppression Rule S2:** parameter-order check is suppressed whenever `P4a` fires because symbol identity is already broken; uses recursive ordered `v3StructurallyEqual`, NEVER array reference inequality); OR
      2. Any fixed-order top-level array (`planner_categories` [9 canonical `category_id`s], `null_control_requirements` [6 canonical `control_id`s], `research_readiness_checklist` [6 canonical `item_id`s]) satisfies `actual_ids.length === CANONICAL_IDS.length` AND `v3NormalizedStringSetEquals(actual_ids, CANONICAL_IDS)` AND `not v3StructurallyEqual(actual_ids, CANONICAL_IDS)` (safe even if missing/duplicate/extra records exist, because those fail `P6`/`P7` rather than crashing `P4b`); OR
      3. Any set-valued string array across all Phase-0-validated records (`epistemic_classifications.charter_categories`, `epistemic_classifications.provenance_categories`, `parameters[*].charter_categories`, `parameters[*].planner_categories`, `planner_categories[*].linked_symbols`, `planner_categories[*].linked_control_ids`, `null_control_requirements[*].primary_confounders`, `null_control_requirements[*].linked_missing_parameters`, `null_control_requirements[*].required_co_controls`, `research_readiness_checklist[*].linked_symbols`, `research_readiness_checklist[*].linked_control_ids`) fails `v3IsStrictlyAsciiSortedUnique(arr)` (`v3Nfc`-normalized first under pinned Unicode `16.0.0`, then strict ascending UTF-16 code-unit order `N[i] < N[i+1]`, rejecting both unsorted items and raw or `V3-NFC-16.0.0`-equivalent duplicates).
    - **`P4c` (`UNKNOWN_PARAMETER_COERCED`):** For each `p` with `v3Nfc(p.symbol) ∈ OMITTED_SYMS`, let `pc = projectClosed(p, PlannerParameterRecord)`. Fires iff for ANY field `k ∈ P4c_OWNED = {provenance_category, planner_value_si, source_reference_nominal_si, patent_nominal_si, model_consumed_si, display_value, missing_info_status, blocks_physical_specification, modeling_surrogate_disclosure}`, `not v3StructurallyEqual(pc[k], AUTH[sym][k])`.
    - **`P4d` (`OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION`):** For each `p` with `v3Nfc(p.symbol) ∈ SYM_ORDER`, let `pc = projectClosed(p, PlannerParameterRecord)`. Fires iff:
      - (`pc.is_override_from_source_reference_nominal === true` AND (`v3StructurallyEqual(pc.provenance_category, "PATENT_EXPLICIT_VALUE")` OR `not any(v3Nfc(c) === "WHAT-IF PARAMETER" for c in pc.charter_categories)` OR `pc.override_context === null`)), OR
      - (`pc.is_override_from_source_reference_nominal === false` AND `pc.override_context !== null`), OR
      - (`sym ∉ OMITTED_SYMS` AND `not v3StructurallyEqual(pc.model_consumed_si, pc.source_reference_nominal_si)` AND `pc.is_override_from_source_reference_nominal !== true`).
    - **`P4e` (`EMBODIMENT_PARAMETER_MISMATCH`):** For each `p` with `v3Nfc(p.symbol) ∈ EMBODIMENT_DIFF_SYMS` (`W_base`, `epsilon_r`), let `pc = projectClosed(p, PlannerParameterRecord)`. Fires iff `not v3StructurallyEqual(pc, AUTH[sym])` AND ANY of: `v3StructurallyEqual(pc.planner_value_si, OTHER_AUTH[sym].planner_value_si)`, `v3StructurallyEqual(pc.model_consumed_si, OTHER_AUTH[sym].model_consumed_si)`, `(pc.override_context !== null && not v3StructurallyEqual(pc.override_context.embodiment_id, asset.embodiment_id))`, or `(pc.is_override_from_source_reference_nominal === OTHER_AUTH[sym].is_override_from_source_reference_nominal && pc.is_override_from_source_reference_nominal !== AUTH[sym].is_override_from_source_reference_nominal)`. Owns the 5 embodiment-differing fields `P4e_OWNED = {planner_value_si, model_consumed_si, display_value, is_override_from_source_reference_nominal, override_context}`.
    - **`P4f` (`PARAMETER_TABLE_TAMPERED`):** Fires iff EITHER:
      1. **Category-Count Drift:** `P4a` did NOT fire (**Suppression Rule S4:** suppressed when `P4a` fires so pure missing/duplicate/extra-symbol mutations do not also emit spurious `PARAMETER_TABLE_TAMPERED`) AND `not v3StructurallyEqual(actual_category_counts, EXPECTED_PROVENANCE_CATEGORY_COUNTS)` where `actual_category_counts` maps each distinct `v3Nfc(p.provenance_category)` to its integer count across `asset.parameters`; OR
      2. **Residual Per-Record Field Tampering (Suppression Rule S3 — Recursive Structural Equality):** For some `p` with `sym = v3Nfc(p.symbol) ∈ SYM_ORDER`, let `pc = projectClosed(p, PlannerParameterRecord)`. There exists a closed `PlannerParameterRecord` key `k` NOT in `owned(p)` such that **`not v3StructurallyEqual(pc[k], AUTH[sym][k])`**, where `owned(p)` is the union of `P4c_OWNED` (iff `P4c` fired on `p`) and `P4e_OWNED` (iff `P4e` fired on `p`). *(Separately allocated/parsed collections with equal contents compare `true` on all 19/19 records. Note: `P4d` does NOT suppress `P4f`, so tampering `V` into an illegal patent-explicit override deterministically reports BOTH `OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION` AND `PARAMETER_TABLE_TAMPERED`.)*
  - **`P5` (`GOVERNANCE_DISCLOSURE_TAMPERED`):** Fires iff `not v3StructurallyEqual(projectClosed(asset.governance_and_scientific_disclosures, GovernanceAndScientificDisclosures), AUTH.governance_and_scientific_disclosures)` (including the 2-item `contested_derivation_proof_obligations` array for Eq. 4 & Eq. 11).
  - **`P6` (`NULL_CONTROL_LINKAGE_TAMPERED`):** Fires iff `not v3StructurallyEqual(projectClosed(asset.null_control_requirements, NullControlPlanRecord[]), AUTH.null_control_requirements)` (all 6 records, 14 fields each, including `NC-WALL` caveats and non-unique inference qualifications).
  - **`P7` (`MANDATORY_DISCLAIMER_OR_EPISTEMIC_TAMPERED`):** Fires iff ANY of: `not v3StructurallyEqual(asset.asset_kind, AUTH.asset_kind)`, `not v3StructurallyEqual(asset.overall_readiness_status, AUTH.overall_readiness_status)`, `not v3StructurallyEqual(asset.mandatory_safety_and_non_construction_disclaimer, MANDATORY_SAFETY_AND_NON_CONSTRUCTION_DISCLAIMER)` (compared against the independently normative §1.5 constant, NEVER read from the untrusted payload), `not v3StructurallyEqual(projectClosed(asset.epistemic_classifications, EpistemicClassifications), AUTH.epistemic_classifications)`, `not v3StructurallyEqual(projectClosed(asset.planner_categories, PlannerCategoryRecord[]), AUTH.planner_categories)`, or `not v3StructurallyEqual(projectClosed(asset.research_readiness_checklist, ResearchReadinessItem[]), AUTH.research_readiness_checklist)`.

- **Phase 2 — Non-Short-Circuiting Pinned Embodiment Digest Check (`P8`; `digest_computable: true`):**
  Constructs the preimage object by omitting ONLY top-level `projection_payload_sha256` (preserving all other keys including any injected extra keys or tampered values), serializes with `V3-CANON-JSON-1.0` (applying `v3Nfc` to every key and string value and sorting object keys in UTF-16 code-unit order while **strictly preserving input array element order and duplicate elements verbatim** — Phase-2 serialization MUST NEVER silently sort, deduplicate, drop, or repair malformed arrays on Phase-0-valid / Phase-1-invalid assets, and MUST NEVER refuse digest computation on them), computes lowercase 64-hex SHA-256 (`computed_sha`), and emits `PROJECTION_DIGEST_MISMATCH` iff `computed_sha !== v3Nfc(asset.projection_payload_sha256)` OR `computed_sha !== PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT[v3Nfc(asset.embodiment_id)]` *(both operands are guaranteed primitive strings by Phase 0)*.

#### 2.6.3 Total Bundle-Level Validation Algorithm (`validateV3PlannerBundleJsonText`) — Zero Uncaught Throws & Zero Partial Acceptance (`V3S-R5-F1` Closed; `V3S-R6-F1` Remediated)

1. If `rawText` is `null`, `undefined`, non-string, or empty/whitespace-only: short-circuit with `{ ok: false, primary_error_code: "BUNDLE_UNAVAILABLE", errors: ["BUNDLE_UNAVAILABLE"], assets: {} }` (maps UI to `UNAVAILABLE` state).
2. Run Phase-0 strict JSON text parser (`RAW_DUPLICATE_JSON_KEY`, `NORMALIZED_KEY_COLLISION` using pinned `v3Nfc` [`V3-NFC-16.0.0`], `INVALID_UNICODE_SURROGATE`, `INVALID_NON_FINITE_OR_TYPE`, verifying root value is a `plain_object`). Short-circuit on failure with `assets: {}`. Let `B` be the `v3Nfc`-keyed map of top-level keys of `bundle` (guaranteed collision-free by Step 2).
3. **Total Schema-Version Gate (Key Presence & String Type Checked BEFORE `v3Nfc`):** Verify `("schema_version" ∈ keys(B))` AND `(typeof B["schema_version"] === "string")` AND `(v3Nfc(B["schema_version"]) === "v3.0")`. If ANY check fails (including missing, `null`, numeric, boolean, array, object, or wrong string), short-circuit deterministically without throwing: `{ ok: false, primary_error_code: "UNSUPPORTED_SCHEMA_VERSION", errors: ["UNSUPPORTED_SCHEMA_VERSION"], assets: {} }`.
4. **Total Closed 4-Key Bundle Envelope Gate (Key Presence & Primitive Types Checked BEFORE `v3Nfc`):** Let `BUNDLE_REQ_KEYS = ["assets_by_embodiment", "bundle_kind", "default_embodiment_id", "schema_version"]`. Verify ALL FOUR conditions in order WITHOUT invoking `v3Nfc(...)` on any missing or non-string field:
   - `v3NormalizedStringSetEquals(keys(B), BUNDLE_REQ_KEYS)` (rejects missing `bundle_kind`, missing `default_embodiment_id`, missing `assets_by_embodiment`, or any unexpected extra top-level bundle key);
   - `isPlainObject(B["assets_by_embodiment"])` (rejects `null`, array, string, number, boolean);
   - `typeof B["bundle_kind"] === "string"` AND `v3Nfc(B["bundle_kind"]) === "V3_PLANNER_DUAL_EMBODIMENT_BUNDLE"` (rejects `null`, number, boolean, array, object, or wrong string without ever calling `v3Nfc` on a non-string);
   - `typeof B["default_embodiment_id"] === "string"` AND `v3Nfc(B["default_embodiment_id"]) === "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"` (rejects `null`, number, boolean, array, object, or wrong string without ever calling `v3Nfc` on a non-string).
   If ANY condition fails, short-circuit deterministically (never throwing `TypeError`/`AttributeError` and never partially evaluating or returning any child asset) with `{ ok: false, primary_error_code: "BUNDLE_STRUCTURAL_SHAPE_INVALID", errors: ["BUNDLE_STRUCTURAL_SHAPE_INVALID"], assets: {} }`.
5. Check required embodiment key set `REQ = ["FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE", "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"]` using `v3Nfc` key map `A` of `B["assets_by_embodiment"]` (non-short-circuiting):
   - If any `r ∈ REQ` is absent from `keys(A)`: add `BUNDLE_REQUIRED_EMBODIMENT_MISSING`.
   - If any `k ∈ keys(A)` is absent from `REQ`: add `BUNDLE_UNEXPECTED_EMBODIMENT_KEY`.
   - For each valid key `K ∈ REQ` (in sorted ASCII order) present in `keys(A)`:
     - Let `child = A[K]`. If `isPlainObject(child)`: let `C` be its `v3Nfc` key map; if `("embodiment_id" ∈ keys(C))` AND `(typeof C["embodiment_id"] === "string")` AND `(v3Nfc(C["embodiment_id"]) !== K)`: add `BUNDLE_EMBODIMENT_KEY_MISMATCH`.
     - Run `validateV3PlannerAssetObject(child)`, record under `result.assets[K]`, and union its `errors` into bundle `errors`.
6. Compute `ok = (errors.length === 0)`, sort `errors` in ASCII order, and select `primary_error_code` by the single total precedence rank below. **Zero Partial Acceptance Rule:** If `ok === false` (even when one embodiment passes and the other fails, or when the envelope fails Step 3/4), the **entire bundle is rejected fail-closed**, the UI MUST enter `INVALID` state (clearing all numeric content and disabling exports), and NO asset from the invalid bundle may be rendered, exported, or consumed.

#### 2.6.4 Single Total Error Precedence Rank (All 26 Error Codes — Phase 0 + Bundle + Phase 1 + Phase 2)

`1. BUNDLE_UNAVAILABLE` > `2. RAW_DUPLICATE_JSON_KEY` > `3. NORMALIZED_KEY_COLLISION` > `4. INVALID_UNICODE_SURROGATE` > `5. INVALID_NON_FINITE_OR_TYPE` > `6. UNSUPPORTED_SCHEMA_VERSION` > `7. BUNDLE_STRUCTURAL_SHAPE_INVALID` > `8. BUNDLE_REQUIRED_EMBODIMENT_MISSING` > `9. BUNDLE_UNEXPECTED_EMBODIMENT_KEY` > `10. BUNDLE_EMBODIMENT_KEY_MISMATCH` > `11. UNKNOWN_EMBODIMENT_ID` > `12. ASSET_STRUCTURAL_SHAPE_INVALID` > `13. UNAUTHORIZED_P2_COMPUTATIONAL_FIELD` > `14. UNEXPECTED_EXTRA_KEY` > `15. BLADE_COUNT_MISMATCH` > `16. SOURCE_PROVENANCE_MISMATCH` > `17. EMBODIMENT_PARAMETER_MISMATCH` > `18. PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID` > `19. ARRAY_ORDER_OR_SET_INVALID` > `20. UNKNOWN_PARAMETER_COERCED` > `21. OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION` > `22. PARAMETER_TABLE_TAMPERED` > `23. GOVERNANCE_DISCLOSURE_TAMPERED` > `24. NULL_CONTROL_LINKAGE_TAMPERED` > `25. MANDATORY_DISCLAIMER_OR_EPISTEMIC_TAMPERED` > `26. PROJECTION_DIGEST_MISMATCH`.

### 2.7 Audited Concrete Asset & Bundle Acceptance Fixtures (`V3S-R5-F1` Closed; `V3S-R7-F1` Remediated; Future Slice `V3-A`)

Every fixture below represents a concrete **actual raw JSON wire text** input or mutation evaluated through the **exact same single production algorithm (§2.6.0–§2.6.3)** with **ZERO test-only bypasses** and pinned **`V3-NFC-16.0.0`** normalization (§6.1(1)(h)), independently reproduced identically in Python 3.12.2 (`unicodedata 15.0.0` host), Node.js v22.23.1 (`Unicode 17.0` / `ICU 78.2` host), and Playwright Chromium `153.0.8010.12` (offline `<script>` wrapper, `Unicode 17.0` host) (`66` total concrete fixtures: `48` single-asset + `18` bundle-level). **Wire-Syntax Convention (`V3S-R7-F1`):** All raw JSON examples below are strict **RFC 8259** JSON wire strings (`\uXXXX` four-hex-digit escapes or UTF-16 surrogate pairs `\uD839\uDEE3` for supplementary scalars, or equivalent literal UTF-8 bytes) — strictly distinct from JavaScript source-language `\u{...}` notation (whose literal presence on the JSON wire is explicitly tested as a syntax-failure negative in `F1-NEG-22E`, `B-NEG-13`, and `G-NEG-JSON-BRACED-ESCAPE`):

#### Table 2.7A — Single-Asset Fixtures (`48` Concrete Cases: `5` Positive + `43` Negative)

| Fixture ID | Concrete Input / Mutation (Baseline = Valid Complete `FIG_21` Asset Unless Noted) | `ok` | `digest_computable` | Exact `primary_error_code` | Exact `errors` Set (ASCII-Sorted) |
| --- | --- | --- | --- | --- | --- |
| **`F1-POS-FIG21`** | Complete canonical `FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE` asset (`num_blades=9`, `W_base=0.05715`, `epsilon_r=3.8`) | `true` | `true` | `null` | `[]` |
| **`F1-POS-FIGS48`** | Complete canonical `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC` asset (`num_blades=1`, `W_base=0.03`, `epsilon_r=1`) | `true` | `true` | `null` | `[]` |
| **`F1-POS-FIG21-PARSED`** | Separately parsed deep copy (`JSON.parse(JSON.stringify(FIG_21))` / `json.loads(json.dumps(FIG_21))`) with distinct array/object references across all 19/19 parameters (`V3S-R4-F1`) | `true` | `true` | `null` | `[]` |
| **`F1-POS-FIGS48-PARSED`** | Separately parsed deep copy of `FIGS_4_TO_8` with distinct array/object references and reordered non-canonical object key insertion order (`V3S-R4-F1`) | `true` | `true` | `null` | `[]` |
| **`F1-POS-FIG21-SEP-COLL`** | Freshly allocated `parameters`, `planner_categories`, `null_control_requirements`, `research_readiness_checklist`, and all nested string arrays/sets constructed independently from separate array/set allocations with identical canonical symbols and order (`V3S-R5-F1`; directly exercises `P4a`/`P4b`/`P4f` without collection reference equality) | `true` | `true` | `null` | `[]` |
| **`F1-NEG-01`** | Alter `V.planner_value_si` (`25000 → 30000`), copied hashes unchanged | `false` | `true` | `PARAMETER_TABLE_TAMPERED` | `["PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-02`** | Reclassify `r_tip` to `MODELING_ASSUMPTION`, numeric `0` (`planner_value_si`, `model_consumed_si`, `source_reference_nominal_si`), `display_value: "0 m"`, `missing_info_status: "MODELING_ASSUMPTION_UNBOUNDED"`, `blocks_physical_specification: false`, `charter_categories: ["WHAT-IF PARAMETER"]` *(changes category counts 7/3/2/3/4→7/3/2/4/3 & charter)* | `false` | `true` | `UNKNOWN_PARAMETER_COERCED` | `["PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH", "UNKNOWN_PARAMETER_COERCED"]` |
| **`F1-NEG-03`** | Coerce ONLY `D_enclosure.planner_value_si` from `null` to `0.025` *(all non-P4c fields & category counts intact; Rule S3)* | `false` | `true` | `UNKNOWN_PARAMETER_COERCED` | `["PROJECTION_DIGEST_MISMATCH", "UNKNOWN_PARAMETER_COERCED"]` |
| **`F1-NEG-04A`** | Alter ONLY `S.units` (`"m" → "mm"`) | `false` | `true` | `PARAMETER_TABLE_TAMPERED` | `["PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-04B`** | Alter ONLY `W_gnd.source_citation` (`→ "Forged citation"`) | `false` | `true` | `PARAMETER_TABLE_TAMPERED` | `["PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-05A`** | Append duplicate `V` record (20 records; Rules S2 & S4) | `false` | `true` | `PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID` | `["PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-05B`** | Omit `wiring_geometry` record (18 records; Rules S2 & S4) | `false` | `true` | `PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID` | `["PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-05C`** | Append extra 20th symbol `"X_extra"` (20 records; Rules S2 & S4) | `false` | `true` | `PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID` | `["PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-06A`** | Swap `primary_confounders` between `NC-VAC` and `NC-WALL` | `false` | `true` | `NULL_CONTROL_LINKAGE_TAMPERED` | `["NULL_CONTROL_LINKAGE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-06B`** | Swap `linked_missing_parameters` between `NC-VAC` and `NC-WALL` | `false` | `true` | `NULL_CONTROL_LINKAGE_TAMPERED` | `["NULL_CONTROL_LINKAGE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-07`** | Forged digest: alter `V.planner_value_si = 30000` AND recompute `asset.projection_payload_sha256` to match tampered bytes *(fails pinned trust root)* | `false` | `true` | `PARAMETER_TABLE_TAMPERED` | `["PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-08`** | Swapped embodiment ID ONLY: take valid `FIG_21` asset and change ONLY `embodiment_id` to `"FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"` *(Rule S3)* | `false` | `true` | `BLADE_COUNT_MISMATCH` | `["BLADE_COUNT_MISMATCH", "EMBODIMENT_PARAMETER_MISMATCH", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-09`** | Wrong trusted digest: valid `FIG_21` body stamped with `FIGS_4_TO_8`'s pinned digest | `false` | `true` | `PROJECTION_DIGEST_MISMATCH` | `["PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-10A`** | Mixed-embodiment `W_base`: substitute complete `FIGS_4_TO_8` `W_base` record into `FIG_21` *(Rule S3)* | `false` | `true` | `EMBODIMENT_PARAMETER_MISMATCH` | `["EMBODIMENT_PARAMETER_MISMATCH", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-10B`** | Mixed-embodiment `epsilon_r`: substitute complete `FIGS_4_TO_8` `epsilon_r` record into `FIG_21` *(Rule S3)* | `false` | `true` | `EMBODIMENT_PARAMETER_MISMATCH` | `["EMBODIMENT_PARAMETER_MISMATCH", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-11`** | Incorrect blade count: valid `FIG_21` asset with `num_blades = 1` | `false` | `true` | `BLADE_COUNT_MISMATCH` | `["BLADE_COUNT_MISMATCH", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-12`** | Override epistemic inheritance: set `V.model_consumed_si = 30000`, `V.planner_value_si = 30000`, `is_override_from_source_reference_nominal: true`, valid `override_context`, while keeping `PATENT_EXPLICIT_VALUE` & `["PUBLISHED HYPOTHESIS"]` | `false` | `true` | `OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION` | `["OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION", "PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-13A`** | Inject forbidden P2 key `"partial_diagnostic_rss_n": 0.001` inside `governance_and_scientific_disclosures` *(Rule S1)* | `false` | `true` | `UNAUTHORIZED_P2_COMPUTATIONAL_FIELD` | `["PROJECTION_DIGEST_MISMATCH", "UNAUTHORIZED_P2_COMPUTATIONAL_FIELD"]` |
| **`F1-NEG-13B`** | Inject forbidden P2 key `"blade_force_n": -0.5` at top level of `V3PlannerAsset` *(Rule S1)* | `false` | `true` | `UNAUTHORIZED_P2_COMPUTATIONAL_FIELD` | `["PROJECTION_DIGEST_MISMATCH", "UNAUTHORIZED_P2_COMPUTATIONAL_FIELD"]` |
| **`F1-NEG-13C`** | Inject non-P2 unknown extra key `"custom_note": "unexpected"` at top level | `false` | `true` | `UNEXPECTED_EXTRA_KEY` | `["PROJECTION_DIGEST_MISMATCH", "UNEXPECTED_EXTRA_KEY"]` |
| **`F1-NEG-14A`** | Coerce `governance_and_scientific_disclosures.combined_uncertainty_rss_n` from `null` to `0` | `false` | `true` | `GOVERNANCE_DISCLOSURE_TAMPERED` | `["GOVERNANCE_DISCLOSURE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-14B`** | Change `governance_and_scientific_disclosures.p2_computational_resolution_code` from `"NOT_RESOLVED"` to `"RESOLVED"` | `false` | `true` | `GOVERNANCE_DISCLOSURE_TAMPERED` | `["GOVERNANCE_DISCLOSURE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-15`** | Multi-failure: top-level `"blade_force_n": -0.5` + `num_blades = 1` + `D_enclosure.planner_value_si = 0.025` + swap `NC-VAC`/`NC-WALL` `linked_missing_parameters` | `false` | `true` | `UNAUTHORIZED_P2_COMPUTATIONAL_FIELD` | `["BLADE_COUNT_MISMATCH", "NULL_CONTROL_LINKAGE_TAMPERED", "PROJECTION_DIGEST_MISMATCH", "UNAUTHORIZED_P2_COMPUTATIONAL_FIELD", "UNKNOWN_PARAMETER_COERCED"]` |
| **`F1-NEG-16`** | Phase-0 structural failure: delete top-level `parameters` key | `false` | `false` | `ASSET_STRUCTURAL_SHAPE_INVALID` | `["ASSET_STRUCTURAL_SHAPE_INVALID"]` |
| **`F1-NEG-17`** | Phase-0 unknown embodiment: set `embodiment_id = "FIG_99_UNKNOWN"` | `false` | `false` | `UNKNOWN_EMBODIMENT_ID` | `["UNKNOWN_EMBODIMENT_ID"]` |
| **`F1-NEG-18`** | Phase-0 unsupported schema: set `schema_version = "v9.0"` | `false` | `false` | `UNSUPPORTED_SCHEMA_VERSION` | `["UNSUPPORTED_SCHEMA_VERSION"]` |
| **`F1-NEG-19A`** | Nested null array (`V3S-R4-F1`): set `NC-VAC.primary_confounders = null` *(fails safely in Phase 0 before `P4b`)* | `false` | `false` | `ASSET_STRUCTURAL_SHAPE_INVALID` | `["ASSET_STRUCTURAL_SHAPE_INVALID"]` |
| **`F1-NEG-19B`** | Nested missing key (`V3S-R4-F1`): delete `source_provenance.p2_r18_documentary_citation.review_url` | `false` | `false` | `ASSET_STRUCTURAL_SHAPE_INVALID` | `["ASSET_STRUCTURAL_SHAPE_INVALID"]` |
| **`F1-NEG-19C`** | Nested wrong-typed nullable object field (`V3S-R4-F1`): set `W_base.override_context.consumed_value_si = "0.05715"` | `false` | `false` | `ASSET_STRUCTURAL_SHAPE_INVALID` | `["ASSET_STRUCTURAL_SHAPE_INVALID"]` |
| **`F1-NEG-19D`** | Nested wrong-typed epistemic field (`V3S-R4-F1`): set `epistemic_classifications.whole_body_propulsion_not_established = "true"` | `false` | `false` | `ASSET_STRUCTURAL_SHAPE_INVALID` | `["ASSET_STRUCTURAL_SHAPE_INVALID"]` |
| **`F1-NEG-19E`** | Nested wrong-typed governance field (`V3S-R4-F1`): set `governance_and_scientific_disclosures.combined_uncertainty_rss_n = "0"` | `false` | `false` | `ASSET_STRUCTURAL_SHAPE_INVALID` | `["ASSET_STRUCTURAL_SHAPE_INVALID"]` |
| **`F1-NEG-19F`** | Nested null readiness array (`V3S-R4-F1`): set `research_readiness_checklist[0].linked_control_ids = null` | `false` | `false` | `ASSET_STRUCTURAL_SHAPE_INVALID` | `["ASSET_STRUCTURAL_SHAPE_INVALID"]` |
| **`F1-NEG-19G`** | Nested wrong-typed surrogate field (`V3S-R4-F1`): set `D_enclosure.modeling_surrogate_disclosure.surrogate_value_si = "0.025"` | `false` | `false` | `ASSET_STRUCTURAL_SHAPE_INVALID` | `["ASSET_STRUCTURAL_SHAPE_INVALID"]` |
| **`F1-NEG-20A`** | Compound fatal Phase-0 (`V3S-R4-F1`): `schema_version = "v9.0"` + `embodiment_id = "FIG_99_UNKNOWN"` + delete `parameters` *(deterministic earliest Phase-0 gate)* | `false` | `false` | `UNSUPPORTED_SCHEMA_VERSION` | `["UNSUPPORTED_SCHEMA_VERSION"]` |
| **`F1-NEG-20B`** | Compound fatal Phase-0 + Phase-1/2 (`V3S-R4-F1`): `NC-VAC.primary_confounders = null` + top-level `"blade_force_n": -0.5` + `num_blades = 1` *(Phase 0 short-circuits safely)* | `false` | `false` | `ASSET_STRUCTURAL_SHAPE_INVALID` | `["ASSET_STRUCTURAL_SHAPE_INVALID"]` |
| **`F1-NEG-20C`** | Compound fatal raw JSON duplicate key + nested null array (`V3S-R4-F1`): raw duplicate top-level `"num_blades"` key + `NC-VAC.primary_confounders = null` *(JSON text entrypoint)* | `false` | `false` | `RAW_DUPLICATE_JSON_KEY` | `["RAW_DUPLICATE_JSON_KEY"]` |
| **`F1-NEG-21A`** | NFC-equivalent duplicate in set-valued array (`V3S-R5-F1`): set `r_tip.charter_categories = ["UNVERIFIED NUMERICAL OUTPUT", "e\u0301", "\u00e9"]` *(distinct raw strings that collide after `v3Nfc` in `v3IsStrictlyAsciiSortedUnique`; P8 preserves input duplicates verbatim without repair)* | `false` | `true` | `ARRAY_ORDER_OR_SET_INVALID` | `["ARRAY_ORDER_OR_SET_INVALID", "PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-21B`** | Cross-version `U+0897` `V3-NFC-16.0.0`-equivalent duplicate in set-valued array (`V3S-R6-F1`): set `r_tip.charter_categories = ["UNVERIFIED NUMERICAL OUTPUT", "a\u0345\u0897", "a\u0897\u0345"]` *(both normalize via pinned `V3-NFC-16.0.0` to `"a\u0897\u0345"` even on Python 15.0/15.1 hosts; P8 preserves input duplicates verbatim)* | `false` | `true` | `ARRAY_ORDER_OR_SET_INVALID` | `["ARRAY_ORDER_OR_SET_INVALID", "PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-22A`** | Cross-version `U+0897` nested extra-key normalized collision + Phase-1 failure (`V3S-R6-F1`): raw JSON with nested extra keys `"a\u0345\u0897": 1` and `"a\u0897\u0345": 2` in `governance_and_scientific_disclosures` + `num_blades = 1` *(Phase 0 Step 2 short-circuits identically across Python 15.0/15.1 & Node 16.0/17.0)* | `false` | `false` | `NORMALIZED_KEY_COLLISION` | `["NORMALIZED_KEY_COLLISION"]` |
| **`F1-NEG-22B`** | Cross-version `U+0897` single-string canonical byte & preimage SHA-256 parity (`V3S-R6-F1`): set `W_gnd.source_citation = "a\u0345\u0897"` *(valid scalar; `V3-NFC-16.0.0` normalizes to UTF-8 `61 e0 a2 97 cd 85` [`"a\u0897\u0345"`] with identical computed preimage SHA-256 in Python & Node)* | `false` | `true` | `PARAMETER_TABLE_TAMPERED` | `["PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-22C`** | Post-16.0.0 Unicode `17.0` `U+1E6E3` bidirectional immunity (`V3S-R6-F1`, `V3S-R7-F1`): strict RFC 8259 raw JSON wire text with nested extra keys `"a\u0345\uD839\uDEE3": 1, "a\uD839\uDEE3\u0345": 2` (and equivalent literal UTF-8 scalar wire form `U+1E6E3` = `0xF0 0x9E 0x9B 0xA3`) in `governance_and_scientific_disclosures` *(valid paired surrogate decodes to `[0061, 0345, 1E6E3]` and `[0061, 1E6E3, 0345]` before lone-surrogate check; under pinned `V3-NFC-16.0.0`, `U+1E6E3` has `ccc=0` so keys do NOT collide even on Node 22.23 / Chromium 153 `Unicode 17.0` hosts; both escaped and literal UTF-8 variants pass Phase 0 and produce identical `computed_sha = 02d2b885867cbb18aaaf831c204d44f2767d8d5f5129952e55bffa00267cac08`)* | `false` | `true` | `UNEXPECTED_EXTRA_KEY` | `["PROJECTION_DIGEST_MISMATCH", "UNEXPECTED_EXTRA_KEY"]` |
| **`F1-NEG-22D`** | Compound Phase-0 precedence with `U+0897` key collision + schema/structural failures (`V3S-R6-F1`): raw JSON with `schema_version = "v9.0"` + nested `"a\u0345\u0897"`/`"a\u0897\u0345"` collision + `NC-VAC.primary_confounders = null` *(Phase 0 Step 2 strictly precedes Steps 5 & 7)* | `false` | `false` | `NORMALIZED_KEY_COLLISION` | `["NORMALIZED_KEY_COLLISION"]` |
| **`F1-NEG-22E`** | Invalid raw JSON wire braced Unicode escape (`V3S-R7-F1`): literal raw JSON wire bytes containing JS-only escape syntax `"a\u0345\u{1E6E3}": 1, "a\u{1E6E3}\u0345": 2` inside `governance_and_scientific_disclosures` + `num_blades = 1` *(invalid under RFC 8259 §7; strict text parser fails syntax before Phase 1/2)* | `false` | `false` | `INVALID_NON_FINITE_OR_TYPE` | `["INVALID_NON_FINITE_OR_TYPE"]` |

#### Table 2.7B — Bundle-Level Fixtures (`18` Concrete Cases: `1` Positive + `17` Negative; `assets: {}` on All Envelope & Phase-0 Failures)

| Fixture ID | Concrete Bundle Input / Mutation | `ok` | Exact `primary_error_code` | Exact `errors` Set (ASCII-Sorted) |
| --- | --- | --- | --- | --- |
| **`B-POS-01`** | Complete `V3PlannerBundle` JSON text containing both valid `FIG_21` and `FIGS_4_TO_8` assets under matching keys (separately parsed) | `true` | `null` | `[]` |
| **`B-NEG-01`** | Omit `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC` from `assets_by_embodiment` | `false` | `BUNDLE_REQUIRED_EMBODIMENT_MISSING` | `["BUNDLE_REQUIRED_EMBODIMENT_MISSING"]` |
| **`B-NEG-02`** | Add extra unknown key `"FIG_99"` to `assets_by_embodiment` | `false` | `BUNDLE_UNEXPECTED_EMBODIMENT_KEY` | `["BUNDLE_UNEXPECTED_EMBODIMENT_KEY"]` |
| **`B-NEG-03`** | Key-to-inner mismatch: store valid `FIGS_4_TO_8` asset under key `assets_by_embodiment["FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"]` | `false` | `BUNDLE_EMBODIMENT_KEY_MISMATCH` | `["BUNDLE_EMBODIMENT_KEY_MISMATCH"]` |
| **`B-NEG-04`** | Wrong `bundle_kind: "WRONG_KIND"` (`assets: {}`) | `false` | `BUNDLE_STRUCTURAL_SHAPE_INVALID` | `["BUNDLE_STRUCTURAL_SHAPE_INVALID"]` |
| **`B-NEG-05`** | Missing / `null` / empty bundle text (`window.V3_PLANNER_DATA_RAW_JSON` absent; `assets: {}`) | `false` | `BUNDLE_UNAVAILABLE` | `["BUNDLE_UNAVAILABLE"]` |
| **`B-NEG-06`** | Compound partial-bundle failure (`V3S-R4-F1`): valid `FIGS_4_TO_8` + malformed `FIG_21` (`NC-VAC.primary_confounders = null`) — **zero partial acceptance** | `false` | `ASSET_STRUCTURAL_SHAPE_INVALID` | `["ASSET_STRUCTURAL_SHAPE_INVALID"]` |
| **`B-NEG-07A`** | Malformed `bundle_kind: null` (`V3S-R5-F1`; no uncaught throw, `assets: {}`) | `false` | `BUNDLE_STRUCTURAL_SHAPE_INVALID` | `["BUNDLE_STRUCTURAL_SHAPE_INVALID"]` |
| **`B-NEG-07B`** | Missing `bundle_kind` top-level key (`V3S-R5-F1`; no uncaught throw, `assets: {}`) | `false` | `BUNDLE_STRUCTURAL_SHAPE_INVALID` | `["BUNDLE_STRUCTURAL_SHAPE_INVALID"]` |
| **`B-NEG-07C`** | Numeric `bundle_kind: 123` (`V3S-R5-F1`; no uncaught throw, `assets: {}`) | `false` | `BUNDLE_STRUCTURAL_SHAPE_INVALID` | `["BUNDLE_STRUCTURAL_SHAPE_INVALID"]` |
| **`B-NEG-08A`** | Malformed `default_embodiment_id: null` (`V3S-R5-F1`; no uncaught throw, `assets: {}`) | `false` | `BUNDLE_STRUCTURAL_SHAPE_INVALID` | `["BUNDLE_STRUCTURAL_SHAPE_INVALID"]` |
| **`B-NEG-08B`** | Missing `default_embodiment_id` top-level key (`V3S-R5-F1`; no uncaught throw, `assets: {}`) | `false` | `BUNDLE_STRUCTURAL_SHAPE_INVALID` | `["BUNDLE_STRUCTURAL_SHAPE_INVALID"]` |
| **`B-NEG-08C`** | Numeric `default_embodiment_id: 21` (`V3S-R5-F1`; no uncaught throw, `assets: {}`) | `false` | `BUNDLE_STRUCTURAL_SHAPE_INVALID` | `["BUNDLE_STRUCTURAL_SHAPE_INVALID"]` |
| **`B-NEG-09`** | Non-object `assets_by_embodiment: null` (`V3S-R5-F1`; no uncaught throw, `assets: {}`) | `false` | `BUNDLE_STRUCTURAL_SHAPE_INVALID` | `["BUNDLE_STRUCTURAL_SHAPE_INVALID"]` |
| **`B-NEG-10`** | Compound malformed envelope + mixed child assets (`V3S-R5-F1`): `default_embodiment_id: null` + valid `FIGS_4_TO_8` + malformed `FIG_21` (`NC-VAC.primary_confounders = null`) — short-circuits at §2.6.3 Step 4 with `assets: {}` and **zero partial acceptance** | `false` | `BUNDLE_STRUCTURAL_SHAPE_INVALID` | `["BUNDLE_STRUCTURAL_SHAPE_INVALID"]` |
| **`B-NEG-11`** | Compound cross-version `U+0897` collision inside `FIG_21` + malformed envelope `default_embodiment_id: null` + valid `FIGS_4_TO_8` (`V3S-R6-F1`) — §2.6.3 Step 2 (`NORMALIZED_KEY_COLLISION`) strictly precedes Step 4 (`BUNDLE_STRUCTURAL_SHAPE_INVALID`) with `assets: {}` and **zero partial acceptance** | `false` | `NORMALIZED_KEY_COLLISION` | `["NORMALIZED_KEY_COLLISION"]` |
| **`B-NEG-12`** | Compound post-16.0.0 `U+1E6E3` non-colliding nested extra keys (`"a\u0345\uD839\uDEE3": 1, "a\uD839\uDEE3\u0345": 2` or equivalent literal UTF-8 wire bytes) inside `FIG_21` + valid `FIGS_4_TO_8` (`V3S-R6-F1`, `V3S-R7-F1`) — valid RFC 8259 surrogate pairs decode before lone-surrogate check, pass §2.6.3 Step 2 identically on Python `15.0.0`, Node `17.0`, and Chromium `17.0` hosts, evaluate both embodiments, and reject entire bundle fail-closed with `assets: {}` and **zero partial acceptance** | `false` | `UNEXPECTED_EXTRA_KEY` | `["PROJECTION_DIGEST_MISMATCH", "UNEXPECTED_EXTRA_KEY"]` |
| **`B-NEG-13`** | Compound invalid raw JSON wire braced escape `\u{1E6E3}` (`"a\u0345\u{1E6E3}": 1, "a\u{1E6E3}\u0345": 2`) inside `FIG_21` + malformed envelope `default_embodiment_id: null` + valid `FIGS_4_TO_8` (`V3S-R7-F1`) — fails strict RFC 8259 JSON syntax parsing at §2.6.3 Step 2 BEFORE Step 4 envelope validation, returning `assets: {}` with **zero partial acceptance** | `false` | `INVALID_NON_FINITE_OR_TYPE` | `["INVALID_NON_FINITE_OR_TYPE"]` |

---

## 3. Scientific Governance Disclosures, Substantive Contested Derivations & Missing-Input Impact

### 3.1 Authoritative Governance & Uncertainty Status Block (Zero P2 Computational Outputs) (`V3-UNC-01`)

| Field (`governance_and_scientific_disclosures.*`) | Exact Canonical Machine Value | Exact Authoritative Markdown Display / Status Literal (§6.3 `### 2.1`) |
| --- | --- | --- |
| `p2_computational_resolution_code` | `"NOT_RESOLVED"` | `P2 Computational Resolution: NOT RESOLVED` |
| `whole_body_thrust_code` | `"NOT_MEASURED_NOT_ESTABLISHED"` | `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED` |
| `combined_uncertainty_rss_n` | `null` | `Fail-closed null (never coerced to 0 or replaced by partial diagnostics)` |
| `conservative_uncertainty_linear_n` | `null` | `Fail-closed null (never coerced to 0 or replaced by partial diagnostics)` |
| `qualification_mode` | `"PRODUCTION_STRICT_REGISTRY_CERTIFICATION"` | `Strict fail-closed registry qualification preserved untouched` |
| `covariance_exception_enabled` | `false` | `COVARIANCE_EXCEPTION_ENABLED = False` |
| `v2_ui_3d_exodus_literal_preserved` | `"PENDING_SCIENTIFIC_ACCEPTANCE"` | `Frozen V2 UI literal preserved untouched` |
| `explorer_p2_computational_integration_status` | `"NOT_AUTHORIZED"` | `Owner prohibition against P2 computational output integration into Explorer` |
| `physical_propulsion_validation_established` | `false` | `Computational acceptance and patent grants are not experimental validation` |
| `eq4_eq11_proof_obligations_preserved` | `true` | `Paired with substantive Eq. 4 and Eq. 11 contested-derivation obligations below` |

### 3.2 Authoritative Substantive Eq. (4) & Eq. (11) Proof Obligations (`V3-UNC-02`)

Both JSON exports (`governance_and_scientific_disclosures.contested_derivation_proof_obligations`) and Markdown exports (§6.3 `### 2.2`) MUST carry the exact 2-element ordered array below (anchored in [docs/EXODUS_MODEL_CONTRACT.md](EXODUS_MODEL_CONTRACT.md)):

1. **`US11511891B2_EQ_4`** (`disposition: "CONTESTED_DERIVATION_PROOF_OBLIGATION"`, `source_contract: "docs/EXODUS_MODEL_CONTRACT.md"`):
   - `audit_summary`: `"Stationary action (delta integral L dt = 0) yields dynamical equations of motion along time trajectories; it does not establish pointwise spatial energy invariance d(U_t) = 0 across configuration displacements and omits power-supply electrical work (dW = V dQ) and structural reaction forces."`
2. **`US11511891B2_EQ_11`** (`disposition: "PUBLISHED_HYPOTHESIS"`, `source_contract: "docs/EXODUS_MODEL_CONTRACT.md"`):
   - `audit_summary`: `"Claimed force F = epsilon_0 (E_2^2 A_2 - E_1^2 A_1) omits the standard Maxwell stress factor of 1/2 in T_n = (1/2) epsilon_0 E_n^2 and evaluates only two opposed electrode faces while omitting lateral/rear surfaces, feedthroughs, solid dielectric polarization stress, structural mount reactions, and return flux to external grounded boundaries."`

### 3.3 Qualitative Physical Impact of the Four Omitted Parameters (`V3-UNC-03`)

- **`r_tip`** (`null`): Governs local peak field enhancement, partial-discharge / corona inception (`H2-ION`), and edge stress concentration.
- **`tan_delta`** (`null`): Governs space-charge trapping, polarization hysteresis (`NC-POL`), leakage current, and Joule heating (`H2-DRIFT` / `NC-DUMMY`).
- **`D_enclosure`** (`null`; non-physical `0.025 m` surrogate strictly isolated): Governs Boundary A ↔ B capacitive image-charge coupling (`H2-WALL`, `NC-WALL`).
- **`wiring_geometry`** (`null`): Governs geomagnetic Lorentz lead force (`H2-WIRE`), electrostatic pull, and cable stiffness hysteresis (`NC-ISO`).

---

## 4. Discriminating Null-Control Research Planning & Authoritative Readiness Checklist (`V3S-R1-F2` Preserved)

### 4.1 Exact Frozen V2 §5 `NC-WALL` Source Excerpts & Qualification-Preserving Synthesis (`V3-NC-01`)

To maintain exact source accuracy, V3 cites the **exact verbatim excerpts** from frozen V2 contracts and explicitly identifies its structured `NC-WALL` fields as a **qualification-preserving synthesis anchored to these verbatim frozen V2 excerpts**:

- **Verbatim Excerpt A ([docs/V2_FORCE_STORY_SPEC.md](V2_FORCE_STORY_SPEC.md) §5, L170, frozen blob `7d4b66be574b937f3750d135f351d3b1e6e3f142`):**
  > `"A measured reduction in µN force as grounded chamber walls move farther away — after controlling radiative thermal view factors, pumping conductance, and cable routing and exceeding measurement uncertainty — is consistent with Boundary A <-> B capacitive image-charge coupling (not uniquely diagnostic by itself)."`
  > `"this is a case-specific 2D numerical trend, not a universal monotonicity theorem across arbitrary 3D geometries."`
  > `"Moving walls can simultaneously alter thermal radiation view factors, vacuum pumping conductance, stray magnetic shielding, and feedthrough geometry; wall-sweep evidence must be combined with thermal/dummy/isolation controls (NC-DUMMY, NC-ISO) and full uncertainty propagation. Never equate 2D N/m sweep values with 3D µN apparatus measurements."`
- **Verbatim Excerpt B ([explorer/v2_force_story_data.js](explorer/v2_force_story_data.js) L2163–2168 & V2 DOM Gate [tests/test_v2_browser_smoke.py](tests/test_v2_browser_smoke.py) L1144, L1709–1711):**
  > `"consistent with, not uniquely diagnostic of"`
  > `"NOT a universal monotonicity theorem"`
  > `"does NOT establish universal monotonicity"`

**Non-Unique Inference Principle:** **No single null control by itself uniquely identifies or rules out every competing confounder or validates `H1`.** Every `NullControlPlanRecord` carries mandatory non-empty `non_unique_inference_qualification`, `required_co_controls`, and `uncertainty_requirement` (`± sigma_F`).

### 4.2 Complete Authoritative Six-Control Records (`null_control_requirements`, Canonical Order `1..6`) (`V3-NC-02`)

Every field (all 14 typed fields) of all 6 `NullControlPlanRecord` objects is completely and deterministically fixed below (matching the 6 golden fixtures in §6.5 verbatim):

#### 1. `NC-VAC` — `Vacuum Pressure Sweep`
- `primary_confounders`: `["H2-DRIFT", "H2-ION"]` | `linked_missing_parameters`: `["r_tip", "tan_delta"]` | `required_co_controls`: `["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-WALL"]`
- `observable_and_units`: `"Balance force F_x(P) ± sigma_F (µN), leakage current I(P) (µA), pressure P (Torr / Pa)"`
- `h0_prediction`: `"F_propellantless = 0 µN; atmospheric corona/ion-wind artifacts vanish as gas density drops ~7.9 orders of magnitude from 760 Torr to < 1e-5 Torr; residual wall or lead forces persist if unshielded."`
- `h1_prediction`: `"Purported vacuum electrostatic effect should persist at < 1e-5 Torr (exact pressure dependence is not derived in US11511891B2)."`
- `h2_confounder_signature`: `"Corona ion wind (H2-ION, strictly atmospheric collisional regime only; never extrapolated into vacuum via mu ~ 1/P) and air convection collapse sharply below Paschen/rarefied transition; transient outgassing jets may spike during pumpdown (H2-DRIFT)."`
- `non_unique_inference_qualification`: `"Signal collapse from 760 Torr to < 1e-5 Torr is consistent with, not uniquely diagnostic of, atmospheric ion wind (H2-ION) and gas convection; persistence in high vacuum does not eliminate chamber image charges (H2-WALL), HV cable forces (H2-WIRE), thermal radiation recoil, or outgassing bursts (H2-DRIFT)."`
- `uncertainty_requirement`: `"Any residual vacuum signal or pressure-sweep delta must exceed full combined experimental measurement uncertainty ± sigma_F after pumpdown outgassing stabilization."`
- `pre_test_evidence_requirement`: `"Calibrated pressure gauge trace, simultaneous HV leakage current log I(P), and stabilized baseline drift characterization in vacuum."`
- `unresolved_question`: `"Does any statistically significant force persist below 1e-5 Torr once gas collisions are suppressed and leakage current is bounded?"`
- `case_specific_2d_model_caveat`: `null`

#### 2. `NC-POL` — `Voltage Polarity Inversion`
- `primary_confounders`: `["H2-DRIFT", "H2-ION", "H2-WIRE"]` | `linked_missing_parameters`: `["r_tip", "tan_delta"]` | `required_co_controls`: `["NC-DUMMY", "NC-ISO", "NC-VAC", "NC-WALL"]`
- `observable_and_units`: `"Polarity asymmetry Delta_F = F(+V) - F(-V) ± sigma_DeltaF (µN), 0 V null, F(V) vs V^2 fit"`
- `h0_prediction`: `"Pure Maxwell electrostatic traction is strictly even in voltage (F ~ V^2, Delta_F = 0 µN); 0 V baseline yields 0 µN."`
- `h1_prediction`: `"US11511891B2 Eq. (11) scales with E^2 ~ V^2 (even in V, Delta_F = 0 µN); polarity-odd net shifts contradict pure E^2 scaling."`
- `h2_confounder_signature`: `"Unipolar corona onset asymmetry (H2-ION), trapped dielectric space charge (H2-DRIFT), and DC Lorentz wire force F ~ I x B (H2-WIRE) shift magnitude or sign under polarity inversion."`
- `non_unique_inference_qualification`: `"Polarity-odd shifts are consistent with, not uniquely diagnostic of, asymmetric corona onset (H2-ION), DC wire Lorentz force (H2-WIRE), or trapped dielectric charge (H2-DRIFT); polarity-even scaling (F ~ V^2) is shared by conventional H0 wall/lead attraction and H1, so evenness alone is never uniquely diagnostic of H1."`
- `uncertainty_requirement`: `"Requires matched |+V| = |-V| supply stability, full dielectric discharge rest periods, and statistical significance exceeding combined uncertainty ± sigma_DeltaF."`
- `pre_test_evidence_requirement`: `"Symmetric bipolar HV calibration log, dielectric discharge relaxation schedule, and 0 V zero-drift baseline runs."`
- `unresolved_question`: `"Is any observed force strictly even in V with zero trapped-charge hysteresis across alternating polarity cycles?"`
- `case_specific_2d_model_caveat`: `null`

#### 3. `NC-FLIP` — `180° Physical Orientation Flip`
- `primary_confounders`: `["H2-DRIFT", "H2-WALL"]` | `linked_missing_parameters`: `["D_enclosure", "wiring_geometry"]` | `required_co_controls`: `["NC-DUMMY", "NC-ISO", "NC-VAC", "NC-WALL"]`
- `observable_and_units`: `"Lab-frame force F_lab(0°) vs F_lab(180°) ± sigma_F (µN)"`
- `h0_prediction`: `"Zero true device-fixed thrust (F_device = 0 µN); lab-fixed environmental drifts remain invariant under DUT reversal."`
- `h1_prediction`: `"Genuine device-fixed force must invert cleanly in lab coordinates: F_lab(180°) = -F_lab(0°)."`
- `h2_confounder_signature`: `"Thermal room gradients, floor tilt, pump vibration, and fixed feedthrough drag do not invert cleanly; off-center wall asymmetry changes if DUT position shifts."`
- `non_unique_inference_qualification`: `"Clean sign inversion F_lab(180°) = -F_lab(0°) is a necessary but not sufficient condition for a device-fixed force; off-center wall asymmetry (H2-WALL), device-attached cable stiffness (H2-WIRE), or directional thermal outgassing (H2-DRIFT) can rotate partially or fully with the test article, so NC-FLIP alone is not uniquely diagnostic."`
- `uncertainty_requirement`: `"Requires identical center-of-mass, cable routing, and wall clearances before and after 180° rotation, evaluated against combined uncertainty ± sigma_F."`
- `pre_test_evidence_requirement`: `"Verified symmetric mounting fixture preserving center-of-mass and wall clearances at both 0° and 180° orientations."`
- `unresolved_question`: `"Does any candidate force invert cleanly in lab coordinates without shifting chamber-wall or cable geometry?"`
- `case_specific_2d_model_caveat`: `null`

#### 4. `NC-WALL` — `Chamber Wall Clearance Sweep`
- `primary_confounders`: `["H2-WALL"]` | `linked_missing_parameters`: `["D_enclosure"]` | `required_co_controls`: `["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-VAC"]`
- `observable_and_units`: `"Measured balance force F_x(d_wall) ± sigma_F (µN) vs grounded enclosure clearance d_wall (m) (strictly separate from 2D N/m benchmark analogue)"`
- `h0_prediction`: `"In the distant-wall limit (d_wall -> infinity), external electrostatic wall coupling vanishes (F_wall -> 0 µN). Separate 2D P1 benchmark analogue is strictly case-specific and never equated to 3D µN balance measurements."`
- `h1_prediction`: `"Internal-only claimed thrust should remain invariant within combined experimental uncertainty ± sigma_F once grounded walls are far enough away that external field coupling is negligible."`
- `h2_confounder_signature`: `"Qualification-preserving synthesis of frozen V2 §5 (L170) & explorer/v2_force_story_data.js (L2165): a measured reduction in µN balance force as grounded chamber walls move farther away — after controlling radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and cable routing and exceeding combined measurement uncertainty ± sigma_F — is consistent with, not uniquely diagnostic of, Boundary A <-> B capacitive image-charge coupling."`
- `non_unique_inference_qualification`: `"Moving grounded walls can simultaneously alter radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and feedthrough geometry; observed force reduction is consistent with, not uniquely diagnostic of, H2-WALL image-charge coupling and must be combined with NC-DUMMY and NC-ISO and full uncertainty propagation before attributing the mechanism."`
- `uncertainty_requirement`: `"Any wall-clearance force dependence must exceed full combined experimental measurement uncertainty ± sigma_F with thermal view factors, pumping conductance, stray magnetic shielding, and cable routing controlled."`
- `pre_test_evidence_requirement`: `"Calibrated enclosure-clearance metrology, simultaneous thermal/pumping/magnetic shielding controls, and companion NC-DUMMY and NC-ISO measurements."`
- `unresolved_question`: `"Does observed force vary with grounded-enclosure clearance beyond ± sigma_F once thermal, pumping, magnetic, and routing confounders are controlled?"`
- `case_specific_2d_model_caveat`: `"Qualification-preserving synthesis anchored to frozen V2 §5 (L170) and V2 DOM gate (tests/test_v2_browser_smoke.py L1144, L1709-1711): any modeled 2D N/m wall-clearance trend (including the separate accepted P1/V2 2D asymmetric_hv_80mm_bench n = 101 benchmark) is a case-specific 2D numerical trend, NOT a universal monotonicity theorem across arbitrary 3D geometries, does NOT establish universal monotonicity, and is NEVER equated with 3D µN balance measurements."`

#### 5. `NC-DUMMY` — `Symmetrical Zero-Asymmetry Dummy Load Control`
- `primary_confounders`: `["H2-DRIFT", "H2-WIRE"]` | `linked_missing_parameters`: `["tan_delta", "wiring_geometry"]` | `required_co_controls`: `["NC-FLIP", "NC-ISO", "NC-VAC", "NC-WALL"]`
- `observable_and_units`: `"Differential force F_asym - F_dummy ± sigma_DeltaF (µN) at matched mass, voltage, power dissipation, and capacitance"`
- `h0_prediction`: `"Both symmetric dummy and isolated asymmetric DUT produce zero propellantless thrust; any shared residual reflects common thermal, wire, or EMI systematics."`
- `h1_prediction`: `"Symmetric dummy has E_1^2 A_1 = E_2^2 A_2 -> F_H1_dummy = 0 µN, whereas asymmetric DUT should depart above combined uncertainty ± sigma_DeltaF."`
- `h2_confounder_signature`: `"Nonzero force on a symmetric dummy exposes Joule heating, thermal convection/outgassing, HV lead pull, or balance EMI pickup (H2-DRIFT / H2-WIRE)."`
- `non_unique_inference_qualification`: `"Nonzero force on a symmetric dummy is consistent with, not uniquely diagnostic of, shared thermal, wire, or EMI artifacts; conversely, F_asym != F_dummy can still arise from geometry-dependent wall coupling (H2-WALL) or sharp-tip corona (H2-ION), so NC-DUMMY alone is not uniquely diagnostic of H1."`
- `uncertainty_requirement`: `"Dummy must match spatial heat dissipation, total HV capacitance, and surface area; differential F_asym - F_dummy must exceed combined uncertainty ± sigma_DeltaF."`
- `pre_test_evidence_requirement`: `"Calibrated mass, capacitance, thermal-dissipation, and surface-area parity between asymmetric DUT and symmetric dummy article."`
- `unresolved_question`: `"Does any asymmetric DUT signal exceed a thermally and electrically matched symmetric dummy control beyond ± sigma_DeltaF?"`
- `case_specific_2d_model_caveat`: `null`

#### 6. `NC-ISO` — `Self-Contained Battery & Wireless Telemetry Isolation`
- `primary_confounders`: `["H2-WIRE"]` | `linked_missing_parameters`: `["wiring_geometry"]` | `required_co_controls`: `["NC-DUMMY", "NC-FLIP", "NC-VAC", "NC-WALL"]`
- `observable_and_units`: `"Isolated balance force F_isolated ± sigma_F (µN) with zero external HV/power leads crossing Boundary A"`
- `h0_prediction`: `"Eliminates external wire Lorentz/electrostatic forces crossing Boundary A; isolated DUT net force equals remaining chamber, radiation, or outgassing coupling only."`
- `h1_prediction`: `"True propellantless thrust must persist without external HV or power leads crossing Boundary A."`
- `h2_confounder_signature`: `"Force disappearance when external HV feedthroughs are removed exposes lead-wire Lorentz, electrostatic, or mechanical stiffness artifacts (H2-WIRE)."`
- `non_unique_inference_qualification`: `"Force disappearance upon lead removal is consistent with, not uniquely diagnostic of, H2-WIRE feedthrough artifacts; persistence under self-contained battery/wireless isolation does not eliminate chamber-wall image coupling (H2-WALL), thermal radiation, or on-board battery thermal drift (H2-DRIFT), so NC-ISO alone is not uniquely diagnostic."`
- `uncertainty_requirement`: `"Must account for added on-board mass (reduced balance sensitivity), internal battery heat dissipation, and full combined uncertainty ± sigma_F."`
- `pre_test_evidence_requirement`: `"Optical/RF telemetry link verification, on-board thermal monitoring, and recalibrated balance sensitivity under added mass."`
- `unresolved_question`: `"Does any candidate signal survive complete removal of external HV/power leads crossing Boundary A beyond ± sigma_F?"`
- `case_specific_2d_model_caveat`: `null`

### 4.3 Complete Authoritative Six-Item Research-Readiness Checklist (`research_readiness_checklist`, Canonical Order `RR-01`..`RR-06`) (`V3-NC-03`)

Every `V3PlannerAsset` and every `V3ResearchPlanExport` carries top-level `overall_readiness_status: "NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION"` (§2.5) and the exact 6-item ordered `research_readiness_checklist`:

| `item_id` | `title` | `evidence_realm` | `charter_category` | `readiness_status` | `blocks_experimental_interpretation` | `linked_symbols` | `linked_control_ids` | `summary` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `RR-01` | `Conventional Electrostatics Conservation Law (H0)` | `THEORETICAL_PREDICTION_ESTABLISHED_MODEL` | `ESTABLISHED MODEL` | `REFERENCE_ONLY_NOT_DUT_MEASUREMENT` | `false` | `["V"]` | `["NC-POL", "NC-WALL"]` | Accepted P0/P1 Maxwell stress accounting establishes closed-system momentum conservation (1D N and 2D N/m benchmarks strictly segregated from 3D apparatus). |
| `RR-02` | `Scoped P2 Computational Resolution Status` | `SCOPED_NUMERICAL_BASELINE_UNRESOLVED` | `UNVERIFIED NUMERICAL OUTPUT` | `BLOCKED_BY_UNRESOLVED_COMPUTATIONAL_UNCERTAINTY` | `true` | `["D_enclosure", "U", "W_base", "epsilon_r"]` | `["NC-WALL"]` | Merged P2 R18 computational baseline remains NOT RESOLVED with null combined RSS/linear uncertainty totals; computational outputs are excluded from Explorer V3. |
| `RR-03` | `Published Patent Proposition & Contested Derivations (H1)` | `PUBLISHED_PATENT_HYPOTHESIS` | `PUBLISHED HYPOTHESIS` | `REQUIRED_BEFORE_ANY_PHYSICAL_TESTING` | `true` | `["M", "N", "P", "Q", "S", "S1", "T", "T1", "V", "W_gnd"]` | `["NC-DUMMY", "NC-FLIP", "NC-POL"]` | US11511891B2 Eqs. (4) and (11) carry unresolved proof obligations (docs/EXODUS_MODEL_CONTRACT.md); patent grant is not experimental validation. |
| `RR-04` | `Peer-Reviewed Laboratory Null Benchmark` | `PEER_REVIEWED_LITERATURE_MEASUREMENT` | `EXPERIMENTAL MEASUREMENT` | `REFERENCE_ONLY_NOT_DUT_MEASUREMENT` | `false` | `[]` | `["NC-VAC"]` | Tajmar & Schreiber (2020, J. Electrostat. 107, 103477) reports null force bounds down to ±0.3 mg ≈ ±3 µN under studied high-vacuum configurations; not a measurement of the cited Exodus article. |
| `RR-05` | `Four Patent-Omitted Physical Parameters` | `UNKNOWN_OMITTED_PARAMETER` | `WHAT-IF PARAMETER` | `BLOCKED_BY_OMITTED_PHYSICAL_PARAMETERS` | `true` | `["D_enclosure", "r_tip", "tan_delta", "wiring_geometry"]` | `["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-POL", "NC-VAC", "NC-WALL"]` | r_tip, tan_delta, D_enclosure, and wiring_geometry are omitted in US11511891B2 (planner_value_si = null), blocking any closed physical specification or confounder bound. |
| `RR-06` | `Proposed Discriminating Null-Control Campaign (Unexecuted)` | `PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED` | `UNVERIFIED NUMERICAL OUTPUT` | `NOT_AUTHORIZED_PROVISIONAL_PLAN_ONLY` | `true` | `["D_enclosure", "r_tip", "tan_delta", "wiring_geometry"]` | `["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-POL", "NC-VAC", "NC-WALL"]` | All six null controls (NC-VAC through NC-ISO) with combined uncertainty ± sigma_F and independent HV/laboratory safety review remain unexecuted and unauthorized. |

---

## 5. Educational 3D Planner Interface & Explicit Four-State Machine (`V3S-R1-F4` & `V3S-R1-L1` Preserved)

### 5.1 Three-Panel Explorer Integration, Embodiment Selector & Slice `V3-B`/`V3-C`/`V3-D` Boundaries (`V3-UI-01`)

V3 extends the existing V0.2–V2 nonblocking three-panel Iceberg Explorer additively by introducing a dedicated **`Test-Article Planner (V3)`** top-level tab with an explicit embodiment switcher (`FIG. 21 Nine-Blade` [`num_blades = 9`] vs. `FIGS. 4–8 Single-Stage` [`num_blades = 1`]) and four keyboard-accessible sub-views (`role="tablist"`):

1. **Sub-view 1 — Component Inspector & Parameter Provenance Ledger (`V3-B`):** Interactive 3D component picking linked to all 19 validated parameter records, 5 provenance badges, 9 planner categories, explicit `UNKNOWN / OMITTED IN PATENT` badges for all 4 `null` parameters, `source_reference_nominal_si` vs. `patent_nominal_si` vs. `model_consumed_si` distinction, and separate expandable `<details>` for `D_enclosure`'s non-physical `0.025 m` `modeling_surrogate_disclosure`.
2. **Sub-view 2 — Missing-Input, Contested-Derivation & Governance Disclosures (`V3-B` / extended in `V3-C`):** Read-only summary of all 4 omitted physical parameters, substantive Eq. 4 & Eq. 11 contested-derivation proof obligations (§3.2), and qualitative governance status disclosures (§3.1) — with **zero** P2 computational diagnostic numbers.
3. **Sub-view 3 — Research Readiness & Null-Control Planner (`V3-C`):** 6-realm `research_readiness_checklist` (`RR-01`..`RR-06`), `overall_readiness_status: NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION`, `H0`/`H1`/`H2` distinctions, and complete 6-control Null-Control Research Planner (`NC-VAC`..`NC-ISO`) preserving all non-unique inference qualifications and frozen V2 §5 `NC-WALL` caveats. *(In `V3-B` prior to separately authorized `V3-C`, Sub-view 3 renders static placeholder `READINESS_PLANNER_UNAVAILABLE_PENDING_V3_C`.)*
4. **Sub-view 4 — Research-Plan Export (`V3-D` ONLY):**
   - **In future Slices `V3-B` and `V3-C`:** Static non-functional placeholder ONLY (`status: "EXPORT_UNAVAILABLE_PENDING_V3_D"`, disabled controls `disabled`, `aria-disabled="true"`, zero exporter code or download handlers).
   - **In future separately authorized Slice `V3-D`:** Validated embodiment-specific JSON (`V3-CANON-JSON-1.0`) and Markdown (`V3-CANON-MD-1.0`) preview and download controls active **strictly** in `VALID` state.

### 5.2 Explicit Four-State Runtime State Machine (`INITIAL`, `VALID`, `INVALID`, `UNAVAILABLE`) (`V3-UI-02`)

| State (`data-planner-state`) | Entry Condition | Projected Parameter / Table / Preview Content | Export Controls (`V3-D`) | Mandatory Hardcoded Static Scientific Limitations (NEVER Read From Payload) |
| --- | --- | --- | --- | --- |
| **`INITIAL`** | Initial DOM mount before synchronous validation completes | Empty / loading placeholder — zero parameter numbers, zero tables, zero export previews | Disabled (`EXPORT_BLOCKED_NOT_VALID`) | Visible: `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`; `P2 COMPUTATIONAL RESOLUTION: NOT RESOLVED`; `COMPUTATIONAL ACCEPTANCE IS NOT EXPERIMENTAL VALIDATION`; `EXPLORER P2 COMPUTATIONAL INTEGRATION: NOT AUTHORIZED` |
| **`VALID`** | Bundle validation + Phase 0 + ALL Phase-1 (`P1`, `P0_EXTRA`, `P2`–`P7`) + Phase-2 (`P8`) predicates pass for selected `embodiment_id` | Renders ONLY validated & authorized planner data (19 provenance records, 4 explicit `null` unknowns, 9 categories, substantive Eq. 4/11 & qualitative governance disclosures with **zero P2 computational diagnostics**, readiness & 6 null controls in `V3-C+`, preview in `V3-D`) | Enabled **only** in separately authorized `V3-D` (after full re-validation immediately before export); disabled placeholder in `V3-B`/`V3-C` | Persistent non-collapsible, non-dismissible governance banner across all 4 V3 sub-views + verbatim §1.5 safety disclaimer |
| **`INVALID`** | Loaded bundle or asset fails ANY Phase 0 / Bundle / Phase 1 / Phase 2 predicate at startup OR during runtime revalidation | **SYNCHRONOUSLY CLEARED** — all stale parameter numbers, tables, readiness items, null-control tables, and export previews removed from DOM; **zero** numbers read from invalid payload; never displays `0` as substitute for invalid/missing data | Disabled (`EXPORT_BLOCKED_INVALID_OR_UNAVAILABLE_STATE`) | Hardcoded static warnings remain visible + non-dismissible `PLANNER PROVENANCE INVALID` banner displaying `primary_error_code` and `errors` |
| **`UNAVAILABLE`** | Static planner bundle is absent, unreadable, `null`/`undefined`, empty (`BUNDLE_UNAVAILABLE`), or fails load | **SYNCHRONOUSLY CLEARED** — all stale parameter values, tables, and export previews removed; explicitly distinguishes unavailable asset from numerical zero (`0`) | Disabled (`EXPORT_BLOCKED_INVALID_OR_UNAVAILABLE_STATE`) | Hardcoded static warnings remain visible + non-dismissible `PLANNER PROVENANCE UNAVAILABLE` banner (`BUNDLE_UNAVAILABLE`) |

Allowed transitions (`INITIAL → VALID/INVALID/UNAVAILABLE`, `VALID → INVALID`, `VALID → UNAVAILABLE`, `INVALID → VALID`, `UNAVAILABLE → VALID`) MUST ensure zero previously valid numerical content survives an integrity or availability failure.

### 5.3 Unit Segregation, Offline Operation, Accessibility & V0–V2 Preservation (`V3-UI-03`–`V3-UI-06`)

- Frozen V2 UI literal `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) untouched; `1D (N)`, `2D (N/m)`, and `3D (N)` strictly segregated; zero new HTTP endpoints; offline `file://` pure-JS SHA-256 support; Chapter 5 scalar-wave isolation (zero `/api/v1/*` traffic in wave mode); desktop (`1280×860`) & mobile (`375×812`, `390×844`) `<= 1 px` horizontal overflow; full keyboard/ARIA accessibility; zero raw LaTeX delimiters in rendered DOM.

---

## 6. Named Serialization Profiles (`V3-CANON-JSON-1.0` & `V3-CANON-MD-1.0`), Pinned Unicode 16.0.0 NFC (`V3-NFC-16.0.0`), Binary64 Input-Domain Contract, Complete Export Mapping & Embedded Golden Fixtures (`V3S-R5-F2` Closed; `V3S-R7-F1` / `V3S-R7-F2` Remediated)

*Specification only — actual production serializers, validators, Unicode tables, and exporters are **NOT implemented** during `V3-Spec`. Independent temporary, uncommitted harnesses (outside the tracked repository) executed across **Python 3.12.2 (`unicodedata 15.0.0` host)**, **Node.js v22.23.1 (`Unicode 17.0` / `ICU 78.2` host)**, and **Playwright Chromium `153.0.8010.12` (offline `<script>` wrapper, `Unicode 17.0` host)** verified byte-for-byte parity of: independent Python & Node.js regeneration of the exact `58,493`-byte `V3-NFC-16.0.0` table artifact (`SHA-256 7ff52849...`) from official Unicode `16.0.0` UCD files, all `19,965` official `NormalizationTest.txt` NFC rows + all `1,112,064` valid Unicode scalars (`SHA-256 6e0aaa17...`), all `6` complete embedded golden fixtures (`10/10` SHA-256 digests unchanged), both full Markdown golden regenerations (`33,550` B & `33,528` B), all `4` edge vectors, raw-wire `U+0897` / `U+1E6E3` (`\uD839\uDEE3` & literal UTF-8) / invalid `\u{1E6E3}` braced-escape tests, Table 6.1A binary64 matrix + `4,115`-value binary64 corpus across all `2,047` finite biased exponents, and all `66` asset/bundle validation fixtures below.*

### 6.1 Named Canonical JSON Serialization Profile, Pinned Unicode 16.0.0 NFC (`V3-NFC-16.0.0`) & Binary64 Input-Domain Contract: `V3-CANON-JSON-1.0` (`V3-CANON-01`, `V3S-R5-F2` Closed; `V3S-R7-F1` / `V3S-R7-F2`)

**Profile Identity & Documented Deviations from Unmodified `ECMA-262 §6.1.6.1.20` / `RFC 8785`:** **`V3-CANON-JSON-1.0`** is a **project-specific canonical JSON profile** with mandatory **pinned Unicode `16.0.0` NFC normalization (`V3-NFC-16.0.0`)**, 2-space pretty-printing, single space after `:`, Unix LF (`\n`), and a single trailing LF (`\n`). **It is explicitly NOT unmodified compact RFC 8785 (JCS).** In particular, **`V3-CANON-JSON-1.0` introduces TWO intentional, explicitly specified normative deviations from unmodified host defaults**:
- **Exact Binary64 Integer Case 2 (`V3S-R5-F2` Closed):** For exact integer-valued IEEE-754 binary64 numbers in `2^53 < |x| < 10^21` (e.g., `1000000000000000128` or `nextafter(1e21, 0) = 999999999999999868928`), `V3-CANON-JSON-1.0` preserves strict Class (a) rejection of precision-losing raw integer tokens AND emits the **exact mathematical base-10 integer string** (`str(int(x))` / `BigInt(x).toString(10)`) rather than unmodified `ECMA-262 §6.1.6.1.20` rounded integer strings (`"1000000000000000100"`, `"999999999999999900000"`). For all finite binary64 integers with `|x| <= 2^53`, non-integer finite binary64 values (`|x| < 2^52`), exact powers of 10 up to `10^20` (`1e20 = 100000000000000000000`), and `|x| >= 10^21` (`1e21 → "1e+21"`), `V3-CANON-JSON-1.0` matches `ECMA-262 §6.1.6.1.20` byte-for-byte.
- **Pinned Unicode `16.0.0` NFC Engine (`V3-NFC-16.0.0`, Option A — `V3S-R6-F1`, `V3S-R7-F1`, `V3S-R7-F2`):** Instead of delegating to unversioned host built-in normalizers (`unicodedata.normalize("NFC", s)` or `String.prototype.normalize("NFC")`), which diverge across Python 3.12 (`15.0.0`), Python 3.13 (`15.1.0`), Node 22.16 (`16.0`), Node 22.23 (`17.0` / ICU `78.2`), and offline browsers (e.g., RFC 8259 raw JSON `"a\u0345\u0897"` vs `"a\u0897\u0345"` for `U+0897`, and `"a\u0345\uD839\uDEE3"` vs `"a\uD839\uDEE3\u0345"` for supplementary `U+1E6E3`, never JS-only `\u{1E6E3}` on the JSON wire), ALL string normalizations in Python, Node.js, and future offline browsers MUST use the single self-contained, zero-dependency UAX #15 engine `v3Nfc(s)` backed by pinned **Unicode Standard `16.0.0`** normalization tables (§6.1(1)(h)). All 6 embedded golden fixtures (`10/10` SHA-256 digests) and `G-EDGE-01`..`G-EDGE-04` remain **100% byte-for-byte unchanged**.

1. **Pre-Serialization Strict Input Gate (Phase 0 — Fail-Closed Before Canonicalization):**
   - **Raw Duplicate-Key Rejection (`RAW_DUPLICATE_JSON_KEY`):** Raw JSON text MUST be parsed with a duplicate-key-detecting parser (Python `object_pairs_hook` tracking seen raw keys; JS strict token pre-scanner before `JSON.parse`) — rejecting any object containing duplicate raw keys (e.g., `{"a": 1, "a": 2}`).
   - **Pinned `V3-NFC-16.0.0` Normalized Key-Collision Rejection (`NORMALIZED_KEY_COLLISION`, `V3S-R6-F1`):** Normalize every object key using the pinned Unicode `16.0.0` engine **`v3Nfc(k)`** (§6.1(1)(h)) — NEVER unversioned host `unicodedata.normalize("NFC", k)` or `k.normalize("NFC")`. If two distinct raw keys normalize to the same `v3Nfc` string (e.g., `"\u00e9"` and `"e\u0301"`, OR `"a\u0345\u0897"` and `"a\u0897\u0345"`), reject fail-closed (`NORMALIZED_KEY_COLLISION`).
   - **Lone-Surrogate & Invalid-Unicode Rejection (`INVALID_UNICODE_SURROGATE`):** Reject any invalid UTF-8 byte sequence and any lone UTF-16 surrogate code point (`U+D800..U+DFFF`, e.g., `"\ud800"`, `"\udfff"`) in any object key or string value. All `1,112,064` remaining Unicode scalar values (`U+0000..U+D7FF` and `U+E000..U+10FFFF`) remain accepted without repertoire narrowing.
   - **Complete IEEE-754 Binary64 Input-Domain & Representability Contract (`INVALID_NON_FINITE_OR_TYPE`, `V3S-R5-F2` Closed):**
     All logical numeric values belong strictly to the **finite IEEE-754 binary64 floating-point domain** (`|x| <= 1.7976931348623157e+308`, excluding `NaN`, `+Infinity`, `-Infinity`). Input handling preserves strict precision-loss rejection on raw integer tokens and explicitly distinguishes raw JSON tokens from programmatic values without claiming impossible lexical-origin recovery in JavaScript:
     - **(a) Raw JSON Integer Token (`*JsonText` boundary — matches `/^-?(0|[1-9][0-9]*)$/`, no `.` and no `e`/`E`):** Parse exact mathematical integer $N$ (Python `int(tok)`; JS `BigInt(tok)` during lexical pre-scan) and binary64 value $f = \text{float64}(\text{tok})$. **ACCEPT iff** $f$ is finite AND $N$ is **exactly representable in IEEE-754 binary64 with zero rounding loss** (`int(f) == N` in Python; `Number.isFinite(f) && BigInt(f) === N` in JS — mathematically $N = 0$ or $N = \pm m \cdot 2^e$ with odd significand $1 \le m < 2^{53}, 0 \le e \le 971$).
       - *Consequence:* Accepts `0`, `-0` (`→ "0"`), `±9007199254740991` (`±(2^53 - 1)`), `9007199254740992` (`2^53`), **`±1000000000000000128`** (`±7812500000000001 \cdot 2^7`), **`100000000000000000000`** (`10^20 = 5^{20} \cdot 2^{20}`), **`±999999999999999868928`** (`±\text{nextafter}(10^{21}, 0)`), and `10000000000000000000000` (`10^22`). **Strictly REJECTS** precision-losing raw integer tokens including `±9007199254740993` (`±(2^53 + 1)`), **`±1000000000000000100`** (unmodified ECMAScript output for `1000000000000000128`), `100000000000000000001` (`10^20 + 1`), `999999999999999900000`, `100000000000000000000000` (`10^23`), and overflowing integers (`10^309`) with `INVALID_NON_FINITE_OR_TYPE`.
     - **(b) Raw JSON Decimal or Exponent Token (`*JsonText` boundary — contains `.` and/or `e`/`E`):** Convert to IEEE-754 binary64 via standard round-to-nearest, ties-to-even (`float(tok)` in Python; `Number(tok)` in JS).
       - **Overflow (`±Infinity`, e.g., `1e400`, `1.7976931348623159e+308`):** REJECT fail-closed (`INVALID_NON_FINITE_OR_TYPE`).
       - **Subnormal (`5e-324` through `2.225073858507201e-308`), Negative Zero (`-0.0`, `-0e0`), & Rounded Decimal/Exponent Inputs (`1000000000000000100.0`, `1.0000000000000001e18`):** Finite binary64 → **ACCEPT** (`-0.0` normalizes to `"0"`; `5e-324` serializes to `"5e-324"`; `1000000000000000100.0` and `1.0000000000000001e18` parse to exact binary64 `1000000000000000128` and canonicalize via Case 2 to `"1000000000000000128"`).
       - **Nonzero-Mantissa Underflow to Zero (e.g., `1e-400`, `1e-324`):** If the mantissa before `e`/`E` contains at least one nonzero digit `1..9` yet converts to `±0.0` in binary64, REJECT fail-closed (`INVALID_NON_FINITE_OR_TYPE`) to prevent silent total magnitude loss; explicit zero mantissas (`0.0`, `-0.0`, `0e0`, `-0.0e+10`) are accepted and normalize to `"0"`.
     - **(c) Programmatic Python `int` (non-`bool`):** Apply the **exact same binary64 exact-representability rule as Class (a)** — convert `f = float(n)` (catching `OverflowError` → `INVALID_NON_FINITE_OR_TYPE`) and require `math.isfinite(f) and int(f) == n`. Rejects `±9007199254740993`, `±1000000000000000100`, `10**20 + 1`, `999999999999999900000`, `10**23`, `10**400`; accepts `±9007199254740991`, `9007199254740992`, `±1000000000000000128`, `10**20`, `±999999999999999868928`. Booleans (`True`/`False`) in numeric slots are strictly rejected (`INVALID_NON_FINITE_OR_TYPE`).
     - **(d) Programmatic Python `float`:** ACCEPT iff `math.isfinite(x)` (`NaN`, `+inf`, `-inf` rejected with `INVALID_NON_FINITE_OR_TYPE`).
     - **(e) Programmatic JavaScript `Number` (Honesty Clause — Zero Impossible Lexical-Origin Claims):** ACCEPT iff `typeof x === "number" && Number.isFinite(x)` (`NaN`, `+Infinity`, `-Infinity` rejected with `INVALID_NON_FINITE_OR_TYPE`). Because ECMAScript evaluates all `Number` values into IEEE-754 binary64 *before* a callee receives them, an in-memory JS function **cannot** recover whether a caller wrote `9007199254740993` (already rounded by JS to `9007199254740992`) or `1000000000000000100` (already rounded by JS to `1000000000000000128`). Unrounded raw-integer precision-loss rejection is therefore **normatively enforced at the raw JSON text boundary (`*JsonText`, including browser `window.V3_PLANNER_DATA_RAW_JSON`) and on programmatic Python `int` inputs**, and is explicitly NOT claimed for already-rounded in-memory JS `Number` values.
     - **(f) Programmatic JavaScript `BigInt` (`typeof x === "bigint"`):** Strictly **REJECTED** fail-closed (`INVALID_NON_FINITE_OR_TYPE`) in all contexts.
     - **(g) Complete 3-Case Proof of Universal Canonical `serialize → parse → serialize` Closure (`V3S-R5-F2`):**
       Let $x$ be ANY finite IEEE-754 binary64 value, and let $t = \text{serialize}(x)$ under §6.1(3). Exactly one of the following four exhaustive, mutually exclusive cases holds:
       - **Case 1 ($x = \pm 0.0$):** $t = \text{"0"}$ (Class (a)). Parsing yields $N = 0$, $f = 0.0$, $\text{int}(f) = 0 = N$ → **ACCEPTED** by Class (a), parses to $+0.0$, and re-serializes to `"0"`.
       - **Case 2 ($x \ne 0$, $x$ is an exact mathematical integer, and $|x| < 10^{21}$):** By §6.1(3) Case 2, $t$ is the exact signed base-10 expansion of the mathematical integer $N = \text{int}(x)$ (strictly Class (a), no `.` and no `e`). Because $N$ IS the exact mathematical value of the finite binary64 $x$, IEEE-754 conversion of $t$ recovers $f = x$ with zero rounding loss, so $\text{isfinite}(f)$ and $\text{int}(f) = \text{int}(x) = N$ hold identically → **ACCEPTED** by Class (a), parses to exact $x$, and re-serializes via Case 2 to exact $t$ (resolving `±1000000000000000128 → "±1000000000000000128"` and `±999999999999999868928 → "±999999999999999868928"`).
       - **Case 3a ($x$ is NOT a mathematical integer, which implies $0 < |x| < 2^{52}$):** By §6.1(3) Case 3, $t$ is the `ECMA-262 §6.1.6.1.20` shortest round-trip decimal representation $(s, k, n)$. Because $x \notin \mathbb{Z}$, $k \le n$ is impossible (any decimal string with $k \le n$ represents an integer, contradicting that $t$ rounds to the non-integer binary64 $x$ — indeed every integer $\le 2^{52}$ is already exact in binary64, so no integer string can round to a non-integer $x$). Thus $k > n$ ALWAYS holds, so $t$ ALWAYS contains `.` and/or `e` (strictly **Class (b)**, NEVER Class (a)). By `ECMA-262 §6.1.6.1.20` round-trip correctness, round-to-nearest ties-to-even parsing of $t$ recovers the exact finite nonzero binary64 $x$ (no overflow to $\pm\infty$, no underflow to $\pm 0.0$) → **ACCEPTED** by Class (b), parses to exact $x$, and re-serializes via Case 3a to exact $t$.
       - **Case 3b ($|x| \ge 10^{21}$, i.e., $n \ge 22$):** By §6.1(3) Case 3, $t$ is emitted in `ECMA-262 §6.1.6.1.20` scientific notation containing `"e+"` (strictly **Class (b)**, NEVER Class (a); e.g., `1e21 → "1e+21"`, `nextafter(1e21, inf) → "1.0000000000000001e+21"`, `1.7976931348623157e+308`). By `ECMA-262 §6.1.6.1.20` round-trip correctness, parsing $t$ recovers the exact finite nonzero binary64 $x$ (no overflow, no underflow) → **ACCEPTED** by Class (b), parses to exact $x$, and re-serializes via Case 3b to exact $t$.
       - **Closure Theorem:** Cases 1, 2, 3a, and 3b exhaustively partition the entire finite IEEE-754 binary64 domain. Every emitted canonical token $t = \text{serialize}(x)$ is unconditionally accepted by the strict §6.1(1) parser and round-trips bit-identically to $x$ (up to `-0.0 → +0.0`), so **`serialize(parse(serialize(x))) === serialize(x)` holds universally for EVERY finite IEEE-754 binary64 value $x$** in both Python and JavaScript.
     - **(h) Pinned Unicode `16.0.0` Normalization Contract & Deterministic Table Artifact Recipe (`V3-NFC-16.0.0` — Option A; Portable Python, Node.js & Offline Browser Strategy, `V3S-R6-F1`, `V3S-R7-F2`):**
       - **Normative Policy Choice (Option A — Zero Repertoire Narrowing):** Preserve the complete valid Unicode scalar input domain (`1,112,064` scalar values: `U+0000..U+D7FF` and `U+E000..U+10FFFF`; lone UTF-16 surrogates remain rejected via `INVALID_UNICODE_SURROGATE`) and pin ONE shared immutable Unicode normalization dataset: **Unicode Standard `16.0.0`**.
       - **Authoritative Pinned Unicode `16.0.0` UCD Sources (`https://www.unicode.org/Public/16.0.0/ucd/`, Immutable SHA-256 Pins):**
         - `UnicodeData.txt` (`2,175,362` bytes): SHA-256 `ff58e5823bd095166564a006e47d111130813dcf8bf234ef79fa51a870edb48f`
         - `CompositionExclusions.txt` (`9,007` bytes): SHA-256 `89e83cf9cc8bef6c1f8bf77e42cf6f0341dfa42e66261f4dbe9b492e7a23c8ee`
         - `NormalizationTest.txt` (conformance test suite only — NOT embedded in `source_sha256`, `2,798,671` bytes): SHA-256 `d811971453e7075e1ad56fb1b301eece5aa80757b81f6156e74a1bfb3ae5ceb1`
       - **Deterministic UCD Field Extraction & Full Composition-Exclusion Rules (Generated & Committed ONLY in Future Slice `V3-A`, Zero Runtime Network/npm Dependency):**
         1. **Verify Source Integrity First:** Read exact raw bytes of `UnicodeData.txt` and `CompositionExclusions.txt` and assert exact byte lengths and SHA-256 digests above before extracting any record; fail closed on mismatch.
         2. **Parse `CompositionExclusions.txt` (`excl` set, `81` excluded code points in Unicode `16.0.0`):** For every line, strip any `#` comment and leading/trailing ASCII whitespace; skip blank lines; parse either a single hex code point `XXXX` or an inclusive hex range `XXXX..YYYY` into `excl`.
         3. **Parse `UnicodeData.txt` (`ccc` [`934` entries] and `decomp` [`2,081` entries]):** Split each non-empty line on `';'`:
            - Field `0`: scalar code point `cp = int(field[0], 16)`. *(Range sentinel lines `... First>` / `... Last>` have `field[3] == "0"` and `field[5] == ""` and contribute zero entries.)*
            - Field `3`: base-10 integer Canonical Combining Class `c = int(field[3], 10)`. Insert `cp → c` into `ccc` **iff** `c != 0` (`1 <= c <= 254`; e.g., `U+0345 → 240`, `U+0897 → 230`, `U+1E4EC → 232`).
            - Field `5` (`d = field[5].strip()`): **Canonical decomposition is defined strictly as a non-empty field 5 that does NOT begin with `'<'`** (untagged field 5 — excluding ALL compatibility formatting tags `<font>`, `<noBreak>`, `<initial>`, `<medial>`, `<final>`, `<isolated>`, `<circle>`, `<super>`, `<sub>`, `<vertical>`, `<wide>`, `<narrow>`, `<small>`, `<square>`, `<fraction>`, and `<compat>`, NEVER merely literal `<compat>`). Parse whitespace-separated hex tokens into `[int(tok, 16) for tok in d.split()]` (single-step canonical decomposition of length `1` or `2`) and insert `cp → seq` into `decomp`.
         4. **Derive Primary Canonical Composition Table (`comp`, `961` entries — UAX #15 Full Composition Exclusion):** Iterate over every `(cp, seq)` in `decomp`; include `(seq[0], seq[1]) → cp` in `comp` **iff ALL THREE** hold: (a) `len(seq) == 2` (excludes all singleton decompositions of length `1`), (b) `cp ∉ excl` (excludes all `81` explicit script-specific & post-composition-version exclusions from `CompositionExclusions.txt`), AND (c) `ccc.get(seq[0], 0) == 0` (excludes all non-starter decompositions whose first code point has `ccc > 0`).
       - **Exact Compact JSON Wire Schema, Key Formatting, Lexical Sorting & Byte Pin (`explorer/v3_nfc_16_0_0_tables.json` — Distinct from Pretty-Printed `V3-CANON-JSON-1.0`):**
         - **Top-Level Object — Exactly 5 Keys in Strict Ascending ASCII / UTF-16 Code-Unit Lexical Order:**
           1. `"ccc"`: JSON object mapping **unpadded uppercase hexadecimal string** keys (`format(cp, "X")` in Python; `cp.toString(16).toUpperCase()` in JS — e.g., `"300"`, `"345"`, `"897"`, `"101FD"`, NEVER zero-padded `"0300"` or decimal `"768"`) to base-10 JSON integer values (`1..254`; `934` entries).
           2. `"comp"`: JSON object mapping **comma-joined unpadded uppercase hexadecimal string** pair keys (`f"{first:X},{second:X}"`, e.g., `"41,300"`, `"65,301"`, `"102,300"`) to base-10 JSON integer composed scalar values (e.g., `192`, `233`, `7856`; `961` entries).
           3. `"decomp"`: JSON object mapping **unpadded uppercase hexadecimal string** keys (`format(cp, "X")`, e.g., `"C0"`, `"E9"`, `"212B"`) to JSON arrays of base-10 JSON integer scalar code points (`[int]` or `[int, int]`, e.g., `[65,768]`, `[197]`; `2,081` entries).
           4. `"source_sha256"`: JSON object with exactly 2 ASCII-sorted keys: `"CompositionExclusions.txt": "89e83cf9cc8bef6c1f8bf77e42cf6f0341dfa42e66261f4dbe9b492e7a23c8ee"` and `"UnicodeData.txt": "ff58e5823bd095166564a006e47d111130813dcf8bf234ef79fa51a870edb48f"`.
           5. `"unicode_version"`: exact string `"16.0.0"`.
         - **Key Sorting, Encoding, Whitespace, BOM & Terminal Newline (Normative — Explicit JS `OrdinaryOwnPropertyKeys` Guard):**
           - ALL object keys at EVERY nesting level (`top-level`, `ccc`, `comp`, `decomp`, `source_sha256`) MUST be sorted in **strict ascending ASCII / UTF-16 code-unit lexical order** (NOT numeric code-point order: e.g., in `ccc`, `"101FD"` < `"102E0"` < `"1037"` < `"10A0D"` < `"300"`). Keys are unique by construction (no tie-breaking beyond lexical order). **Mandatory JavaScript Generator Guard:** Because `ECMA-262 §10.1.11.1 OrdinaryOwnPropertyKeys` enumerates decimal-integer property keys (`"1037"`, `"300"`) in ascending numeric order *before* non-index hex keys (`"101FD"`, `"10A0D"`), JavaScript serializers MUST explicitly sort `[key, value]` entry pairs with `(a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0)` and emit `"{" + entries.map(...).join(",") + "}"` — NEVER `JSON.stringify(plainObject)`.
           - Compact UTF-8 without BOM (strictly 7-bit ASCII), key-value separator `":"`, item separator `","`, zero spaces or internal newlines, and **exactly ONE trailing Unix LF (`0x0A`) at EOF** (`json.dumps(obj, separators=(",", ":"), sort_keys=True, ensure_ascii=False) + "\n"` in Python).
         - **Verified Exact Artifact Pin (Independently Reproduced Bit-for-Bit in Python 3.12.2 AND Node.js v22.23.1):**
           - Exact byte length: **`58,493` bytes** (`58,492` compact JSON bytes + `1` trailing `0x0A` byte).
           - Exact SHA-256: **`7ff52849c26136ffd7c4488cdbac73b6c11e7b260367b8107255e1b9c504ca1d`**.
         - **Literal Normative Serialized-Byte Excerpts (Verbatim Slices of the `58,493`-Byte Artifact):**
           - *Opening bytes (`0..119`):* `{"ccc":{"101FD":220,"102E0":220,"1037":7,"10376":230,"10377":230,"10378":230,"10379":230,"1037A":230,"1039":9,"103A":9,"`
           - *`comp` section opening:* `"comp":{"102,300":7856,"102,301":7854,"102,303":7860,"102,309":7858,"1025,102E":4134,"103,300":7857,"103,301":7855,"103,`
           - *`decomp` section opening:* `"decomp":{"100":[65,772],"101":[97,772],"102":[65,774],"1026":[4133,4142],"103":[97,774],"104":[65,808],"105":[97,808],"`
           - *Closing bytes (including trailing `\n`):* `"source_sha256":{"CompositionExclusions.txt":"89e83cf9cc8bef6c1f8bf77e42cf6f0341dfa42e66261f4dbe9b492e7a23c8ee","UnicodeData.txt":"ff58e5823bd095166564a006e47d111130813dcf8bf234ef79fa51a870edb48f"},"unicode_version":"16.0.0"}\n`
       - **Offline JavaScript `<script>` Wrapper Derivation & Fail-Closed Table Integrity Verification (`explorer/v3_nfc_16_0_0_tables.js` — Future Slice `V3-A`):**
         - Deterministically derived verbatim from the exact `58,493`-byte `explorer/v3_nfc_16_0_0_tables.json` UTF-8 text (`raw_text`):
           ```js
           /* Auto-generated from pinned Unicode 16.0.0 UCD tables — DO NOT EDIT */
           window.V3_NFC_16_0_0_TABLES_RAW_JSON = <JSON-stringified exact 58,493-byte raw_text>;
           window.V3_NFC_16_0_0_TABLES = JSON.parse(window.V3_NFC_16_0_0_TABLES_RAW_JSON);
           ```
         - **Exact Bytes Verified & Private Runtime Table Consumption at Validator Initialization (Python, Node.js, & Offline Browser; `V3S-R8-L3` Clarified):**
           1. **Raw-Text / Raw-Bytes Path (Preferred):** When raw JSON text/bytes are supplied (Python/Node reading `explorer/v3_nfc_16_0_0_tables.json`, or offline browser reading `window.V3_NFC_16_0_0_TABLES_RAW_JSON`), compute UTF-8 byte length and SHA-256 over those exact raw bytes and require `byteLength === 58493` AND `sha256 === "7ff52849c26136ffd7c4488cdbac73b6c11e7b260367b8107255e1b9c504ca1d"`, then parse strictly from those verified raw bytes and verify `unicode_version === "16.0.0"`, exact `source_sha256` values, and exact entry counts (`ccc: 934`, `decomp: 2,081`, `comp: 961`). **If BOTH `window.V3_NFC_16_0_0_TABLES_RAW_JSON` AND `window.V3_NFC_16_0_0_TABLES` are present in a browser/JS host**, validator initialization MUST ALSO independently re-serialize `window.V3_NFC_16_0_0_TABLES` via the exact compact lexical serializer above (`+ "\n"`) and fail closed immediately if it does not match the exact `58,493`-byte / `7ff52849...` pin (preventing silent divergence between present globals).
           2. **Parsed-Only Path:** When an already-parsed object (`window.V3_NFC_16_0_0_TABLES`) is supplied directly without raw JSON text, deterministically re-serialize it using the exact compact lexical serializer above (`+ "\n"`) and verify `byteLength === 58493`, `sha256 === "7ff52849c26136ffd7c4488cdbac73b6c11e7b260367b8107255e1b9c504ca1d"`, and exact schema/counts before accepting it.
           3. **Mandatory Private Runtime Table Materialization (Zero Unverified Mutable Global Reads):** Immediately after passing step 1 or step 2, validator initialization MUST construct private, immutable internal lookup tables derived **EXCLUSIVELY** from the verified parsed wire object — NEVER reading from an unverified or independently mutable `window.V3_NFC_16_0_0_TABLES` global at normalization time. Implementations MUST choose one of two explicitly equivalent private runtime representations (both using zero host-built-in NFC):
              - **Representation A (Private Numeric-Code-Point Maps — Recommended):** Convert wire keys once at verified initialization into private integer-keyed maps: `decompByCp` (`dict[int, tuple[int, ...]]` in Python; `Map<number, readonly number[]>` in JS, parsing each uppercase hex wire key `k` via `int(k, 16)` / `parseInt(k, 16)`), `cccByCp` (`dict[int, int]` / `Map<number, number>`), and `compByPair` (`dict[tuple[int, int], int]` / nested `Map<number, Map<number, number>>` or `Map<string, number>` keyed by `f"{starter:X},{cp:X}"`).
              - **Representation B (Private Verified Wire-Key Maps with Consistent Uppercase-Hex Accessors):** Clone the verified wire maps into private null-prototype/frozen objects (`wireDecomp`, `wireCcc`, `wireComp`) and perform EVERY lookup using the exact uppercase-hex key helpers `cpHex(cp)` (`format(cp, "X")` in Python; `cp.toString(16).toUpperCase()` in JS) and `pairHex(starter, cp)` (`f"{starter:X},{cp:X}"` in Python; `` `${starter.toString(16).toUpperCase()},${cp.toString(16).toUpperCase()}` `` in JS) — NEVER indexing a hex-keyed wire map with a raw integer code point (e.g., `wireDecomp[0xC0]` is `undefined` in JS because the wire key is `"C0"`).
         - **Fail-Closed Behavior on Missing, Corrupted, or Mismatched Table Data:** If the table file or `window.V3_NFC_16_0_0_TABLES*` global is missing, unreadable, malformed JSON, fails schema/count verification, fails the `58,493`-byte / `7ff52849...` SHA-256 pin, OR has mismatched `V3_NFC_16_0_0_TABLES_RAW_JSON` vs. `V3_NFC_16_0_0_TABLES` globals, validator initialization MUST **fail closed immediately** (throwing a fatal integrity error in Python/Node; entering `UNAVAILABLE` / `INVALID` with zero rendered numbers and disabled exports in browser UI). Implementations MUST **NEVER** fall back to host `unicodedata.normalize("NFC", ...)` or `String.prototype.normalize("NFC")`.
       - **Normative Portable UAX #15 Algorithm (`v3Nfc(s)`) — Explicit Key-Space Separation (`V3S-R8-L3`), Hangul Exceptions & UAX #15 D115/D117 State-Update Semantics:** Implemented identically (~60 lines, zero external packages) in both `v3_planner_validator.py` (Python) and `explorer/v3_planner_validator.js` (Node.js AND offline `file://` browser) using the private verified runtime lookup accessors `lookupDecomp(cp)` (`decompByCp.get(cp)` ≡ `wireDecomp[cpHex(cp)]`), `lookupCcc(cp)` (`cccByCp.get(cp) ?? 0` ≡ `wireCcc[cpHex(cp)] ?? 0`), and `lookupComp(starter, cp)` (`compByPair.get(starter)?.get(cp)` for nested JS `Map`, `compByPair.get(pairHex(starter, cp))` for flat string-key JS `Map`, or `compByPair.get((starter, cp))` for Python tuple-key `dict` ≡ `wireComp[pairHex(starter, cp)]`):
         1. *Recursive Canonical Decomposition (NFD) & Algorithmic Hangul Exception:* For each numeric Unicode scalar code point `cp` in `s`:
            - **Algorithmic Hangul Syllable Exception (Unicode `16.0.0` UAX #15 §12 / Ch. 3 §3.12):** If `0xAC00 <= cp <= 0xD7A3` (`11,172` syllables, intentionally absent from `decomp`), decompose algorithmically using `SBase=0xAC00, LBase=0x1100, VBase=0x1161, TBase=0x11A7, LCount=19, VCount=21, TCount=28, NCount=588`: `SIndex = cp - 0xAC00`, `L = 0x1100 + floor(SIndex / 588)`, `V = 0x1161 + floor((SIndex % 588) / 28)`, `T = 0x11A7 + (SIndex % 28)`; emit `[L, V]` if `T === 0x11A7` else `[L, V, T]`.
            - Else if `seq = lookupDecomp(cp)` is present (i.e., `cp` is in `decompByCp`, equivalently `cpHex(cp)` is an own key of `wireDecomp`): recursively decompose each numeric code point element of `seq`.
            - Else (absent from `decomp` and outside `U+AC00..U+D7A3`): emit `[cp]` unchanged.
         2. *Canonical Ordering Algorithm (UAX #15):* Stable-sort every contiguous run of combining marks (`lookupCcc(cp) > 0`; code points absent from `ccc` carry `lookupCcc(cp) === 0`) in ascending order of pinned `lookupCcc(cp)`.
         3. *Canonical Composition Algorithm (Unicode `16.0.0` UAX #15 D115/D117 Blocking & State-Update Rules):* Maintain output array `out = []`, `starterIdx = -1`, and `lastCcc = 0`. Scan each numeric code point `cp` in the ordered NFD array left-to-right with `cc = lookupCcc(cp)`:
            - **Unblocked Check (`UAX #15 D115`):** `cp` is unblocked from `out[starterIdx]` iff `starterIdx >= 0` AND (`lastCcc === 0` OR `lastCcc < cc`).
            - **Primary Composition Lookup (Including Algorithmic Hangul Jamo Exception):** When unblocked, attempt primary composition of `(starter = out[starterIdx], cp)` in order: (a) Hangul `L + V → LV` (`0x1100 <= starter <= 0x1112` and `0x1161 <= cp <= 0x1175`, returning `0xAC00 + ((starter - 0x1100) * 21 + (cp - 0x1161)) * 28`), (b) Hangul `LV + T → LVT` (`0xAC00 <= starter <= 0xD7A3`, `(starter - 0xAC00) % 28 === 0`, and `0x11A8 <= cp <= 0x11C2`, returning `starter + (cp - 0x11A7)`), or (c) pinned table lookup `lookupComp(starter, cp)` (i.e., `compByPair` lookup ≡ `wireComp[pairHex(starter, cp)]`).
            - **State Update on Successful Composition:** Replace `out[starterIdx] = composed`, do NOT append `cp`, and **LEAVE `lastCcc` UNCHANGED** (preserving blocking against any earlier intervening non-starters before `cp`).
            - **State Update When Blocked or No Composite Exists:** If `cc === 0`, set `starterIdx = out.length` and `lastCcc = 0` (opening a new composition sequence); else (`cc > 0`), leave `starterIdx` unchanged and set `lastCcc = cc` (blocking any later mark with `ccc <= cc` and any later starter until it resets `starterIdx`). Append `cp` to `out`.
       - **Explicit Prohibition on Host Built-Ins & Bidirectional Version Immunity:** Implementations MUST NEVER call unversioned `unicodedata.normalize("NFC", s)` or `String.prototype.normalize("NFC")` on untrusted or canonicalized strings (an optional fast-path may short-circuit strictly pure-ASCII strings `code <= 0x7F`, since every ASCII character has `ccc = 0`, no decomposition, and no composition with ASCII). Every valid Unicode scalar absent from the pinned `16.0.0` tables (other than the algorithmic Hangul ranges above — including post-16.0.0 additions such as Unicode `17.0` `U+1E6E3`) deterministically carries `ccc = 0`, identity decomposition, and zero compositions — guaranteeing **identical behavior on older host runtimes** (e.g., Python 3.12 `15.0.0` & Python 3.13 `15.1.0` on `U+0897`) **and newer host runtimes** (e.g., Node.js 22.23 & Chromium `153` `Unicode 17.0` hosts on `U+1E6E3`), as well as across arbitrary offline `file://` browser engines (`Chromium`, `Firefox`, `WebKit`).
       - **Mandatory Future Slice `V3-A` Conformance Verification:** Both Python and JS (Node.js + Playwright Chromium browser) implementations of `v3Nfc(s)` MUST pass 100% of all **`19,965`** official Unicode `16.0.0` `NormalizationTest.txt` NFC rows (`c2 == v3Nfc(c1) == v3Nfc(c2) == v3Nfc(c3)` and `c4 == v3Nfc(c4) == v3Nfc(c5)`), unlisted-scalar identity across all **`1,112,064`** valid Unicode scalar values, exact `58,493`-byte / `7ff52849...` table regeneration & fail-closed corruption rejection (explicitly testing BOTH raw-byte corruption AND present-but-mismatched `V3_NFC_16_0_0_TABLES_RAW_JSON` vs. `V3_NFC_16_0_0_TABLES` globals, as well as post-init global mutation immunity per `V3S-R8-L3`), PLUS exact cross-runtime parity on `U+0897`, `U+1E6E3` (`\uD839\uDEE3` & literal UTF-8), and `\u{1E6E3}` syntax rejection.
2. **Exact String Escaping & UTF-8 Encoding:**
   - Normalize every string key and string value using pinned **`v3Nfc(s)` (`V3-NFC-16.0.0`)**; encode as **UTF-8 without BOM**.
   - Escape **ONLY**: `U+0022` (`"`) → `\"`, `U+005C` (`\`) → `\\`, `U+0008` → `\b`, `U+000C` → `\f`, `U+000A` → `\n`, `U+000D` → `\r`, `U+0009` → `\t`, and all remaining control characters `U+0000..U+001F` → lowercase `\u00xx`. Emit ALL printable `v3Nfc` code points `>= U+0020` (excluding `"` and `\`) as raw UTF-8 characters (`ensure_ascii=False`).
3. **Exact 3-Case Number & Exponent Formatting (`V3-CANON-JSON-1.0` — Exact Integer Case 2 + `ECMA-262 §6.1.6.1.20` Case 3 with Zero Leading Exponent Zeros; `V3S-R5-F2`):**
   - **Case 1 (Zero):** If `x == 0` (`-0.0` or `+0.0`), emit `"0"`.
   - **Case 2 (Exact Binary64 Integer with `1 <= |x| < 10^21` — Normative Deviation from Unmodified `ECMA-262` / `RFC 8785` for `2^53 < |x| < 10^21`):**
     If `x != 0`, `x` is a mathematical integer (`float(x).is_integer()` in Python; `Number.isInteger(x)` in JS), AND `|x| < 1e21` *(note: $10^{21} = 5^{21} \cdot 2^{21}$ is exact in binary64, so `abs(x) < 1e21` is an exact IEEE-754 comparison whose largest included binary64 integer is `nextafter(1e21, 0) = 999999999999999868928`)*:
     - Emit the **exact mathematical integer** decimal string: `str(int(x))` in Python; `BigInt(x).toString(10)` in JavaScript (optional `"-"` followed by base-10 digits, no `.`, no `e`, no leading zeros).
     - *Examples:* `25000.0 → "25000"`, `9007199254740991 → "9007199254740991"`, `9007199254740992 → "9007199254740992"`, **`1000000000000000128 → "1000000000000000128"`** *(NEVER `"1000000000000000100"`)*, **`-1000000000000000128 → "-1000000000000000128"`**, `1e20 → "100000000000000000000"`, **`nextafter(1e21, 0) → "999999999999999868928"`** *(NEVER `"999999999999999900000"`)*.
     - **Mandatory Implementation Guard:** JavaScript implementations MUST NOT delegate Case 2 to `JSON.stringify(x)` or `String(x)` when `|x| > 2^53`; they MUST branch on `Number.isInteger(x) && Math.abs(x) < 1e21` and emit `BigInt(x).toString(10)`. Python implementations MUST branch on `float(x).is_integer() and abs(x) < 1e21` and emit `str(int(x))`.
   - **Case 3 (Non-Integer `x` OR `|x| >= 10^21` — Exact `ECMA-262 §6.1.6.1.20` Shortest Round-Trip with Zero Leading Exponent Zeros):**
     Compute the `ECMA-262 §6.1.6.1.20` shortest round-trip decimal significand (`s`, $k$ digits, no trailing zeros, decimal exponent $n$ such that $x = \pm \text{int}(s) \cdot 10^{n-k}$):
     - If `x` is non-integer and $0 < n < k$: `sign + s[0:n] + "." + s[n:k]` (e.g., `0.00635`, `3.8`, `12.5`).
     - Else if `x` is non-integer and $-6 < n \le 0$: `sign + "0." + ("0" * (-n)) + s` (e.g., `1e-6 → "0.000001"`).
     - Otherwise (`x` is non-integer with $n \le -6$, OR $|x| \ge 10^{21}$ which has $n \ge 22$): emit significand (`s` if $k = 1$, else `s[0] + "." + s[1:]`), followed by lowercase `'e'`, mandatory explicit sign (`'+'` if $n - 1 \ge 0$, `'-'` if $n - 1 < 0$), and the decimal integer $|n - 1|$ with **ZERO leading zeros** (e.g., `1e-7 → "1e-7"`, `-1e-9 → "-1e-9"`, `5e-10 → "5e-10"`, `5e-324 → "5e-324"`, `1e21 → "1e+21"`, `nextafter(1e21, inf) → "1.0000000000000001e+21"`, `1.7976931348623157e+308 → "1.7976931348623157e+308"` — NEVER `"1e-07"` or `"1e+021"`).
     - Python implementations MUST use an explicit ECMA-262 Case 3 formatter (never raw `json.dumps` or `repr(float)` which zero-pad single-digit exponents); JavaScript `String(x)` implements Case 3 identically once Case 1 and Case 2 have been dispatched.
4. **Object-Key Ordering, Whitespace & Array Preservation Rules (`V3S-R6-F1` Clarified):**
   - Sort `v3Nfc`-normalized object keys in ascending **UTF-16 code-unit order** (`key=lambda s: s.encode("utf-16-be")` in Python; standard UTF-16 `<` in JS).
   - Indentation: `2` ASCII spaces per nesting level; `": "` between key and value; empty arrays `[]`, empty objects `{}`; Unix LF (`\n`, `0x0A`); zero trailing spaces; exactly one trailing `\n` at EOF.
   - **Exact Array Preservation During Serialization (Including Phase-2 `P8` Digest Computation on Phase-1-Invalid Inputs):** `V3-CANON-JSON-1.0` serialization ALWAYS preserves the exact input array element order and duplicate elements verbatim (applying `v3Nfc` to each string element without reordering, deduplicating, dropping, or repairing array entries). On canonical valid assets, fixed-order arrays (`parameters` [19], `null_control_requirements` [6], `planner_categories` [9], `research_readiness_checklist` [6], `contested_derivation_proof_obligations` [2]) are already in canonical index order and set-valued string arrays already satisfy `v3IsStrictlyAsciiSortedUnique`; on Phase-0-valid but Phase-1-invalid assets (such as unsorted or duplicate-containing arrays like `F1-NEG-21A`, `F1-NEG-21B`, `G-NEG-ORDER-*`), Phase-2 `P8` MUST compute the digest over the exact preserved input array bytes without silently repairing the array and without refusing digest computation (`digest_computable: true`).
5. **Exact Digest Preimage & Schema Version Migration (`V3-CANON-03`):**
   - `V3PlannerAsset.projection_payload_sha256` = lowercase 64-hex SHA-256 of the `V3-CANON-JSON-1.0` UTF-8 bytes of the complete 14-key asset **with top-level `projection_payload_sha256` omitted** (13-key preimage).
   - `V3ResearchPlanExport.export_payload_sha256` = lowercase 64-hex SHA-256 of the `V3-CANON-JSON-1.0` UTF-8 bytes of the complete 14-key export **with top-level `export_payload_sha256` omitted** (13-key preimage).
   - `schema_version` (`"v3.0"`) fails closed (`UNSUPPORTED_SCHEMA_VERSION`) on any unknown or unrecognized version string.

#### Table 6.1A — Normative Binary64 Input-Domain & Round-Trip Verification Matrix (`V3S-R5-F2`, Python 3.12.2 == Node.js v22.23.1)

| Case ID | Input Form & Value | Raw JSON Text (`*JsonText`) | Programmatic Python (`int`/`float`) | Programmatic JS (`Number`/`BigInt`) | Canonical Output & Re-Parse Round-Trip (`serialize(parse(serialize(x)))`) |
| --- | --- | --- | --- | --- | --- |
| **`B64-01`** | Negative zero `-0.0` / `-0` | ACCEPT | ACCEPT (`-0.0`) | ACCEPT (`-0`) | `"0"` → re-parses to `0` → `"0"` |
| **`B64-02`** | `1e20` (Class B exponent) | ACCEPT | ACCEPT (`1e20`) | ACCEPT (`1e20`) | `"100000000000000000000"` → re-parses via Class A (`int(float(10^20)) == 10^20`) → `"100000000000000000000"` |
| **`B64-03`** | `100000000000000000000` (Class A integer `10^20`) | ACCEPT (exact binary64) | ACCEPT (`10**20`) | ACCEPT (`1e20`) | `"100000000000000000000"` → identical round-trip |
| **`B64-04`** | `±1e21` (upper fixed-integer cutoff `|x| >= 1e21`) | ACCEPT | ACCEPT (`±1e21`) | ACCEPT (`±1e21`) | `"1e+21"` / `"-1e+21"` (Case 3b) → re-parses via Class B → identical round-trip |
| **`B64-05`** | `1e-6` / `1e-7` (negative exponent threshold) | ACCEPT | ACCEPT | ACCEPT | `"0.000001"` / `"1e-7"` (no leading zero) → identical round-trip |
| **`B64-06`** | `±9007199254740991` (`±(2^53 - 1)`) | ACCEPT (exact) | ACCEPT | ACCEPT | `"9007199254740991"` / `"-9007199254740991"` → identical round-trip |
| **`B64-07`** | `9007199254740992` (`2^53`, exact binary64 power of 2) | ACCEPT (exact) | ACCEPT (`2**53`) | ACCEPT (`9007199254740992`) | `"9007199254740992"` → identical round-trip |
| **`B64-08`** | `±9007199254740993` (`±(2^53 + 1)`, non-representable int) | **REJECT** (`INVALID_NON_FINITE_OR_TYPE`) | **REJECT** (`INVALID_NON_FINITE_OR_TYPE`) | *(N/A for `Number` — JS rounds literal before call; rejected as JSON text or `BigInt`)* | Rejected at `*JsonText` and Python `int` |
| **`B64-09`** | `100000000000000000001` (`10^20 + 1`, non-representable int) | **REJECT** (`INVALID_NON_FINITE_OR_TYPE`) | **REJECT** (`INVALID_NON_FINITE_OR_TYPE`) | *(N/A for `Number`; rejected as JSON text or `BigInt`)* | Rejected at `*JsonText` and Python `int` |
| **`B64-10`** | `100000000000000000000000` (`10^23` raw int) vs `1e+23` (exponent) | Raw int **REJECT**; `1e+23` **ACCEPT** | `10**23` **REJECT**; `1e23` **ACCEPT** | `1e23` **ACCEPT** | `1e+23` → `"1e+23"` → identical round-trip |
| **`B64-11`** | `1.7976931348623157e+308` (max finite binary64) | ACCEPT | ACCEPT | ACCEPT | `"1.7976931348623157e+308"` → identical round-trip |
| **`B64-12`** | `2.2250738585072014e-308` (min normal) & `5e-324` (min subnormal) | ACCEPT | ACCEPT | ACCEPT | `"2.2250738585072014e-308"` / `"5e-324"` → identical round-trip |
| **`B64-13`** | `1e400` / `1.7976931348623159e+308` (binary64 overflow) | **REJECT** (`INVALID_NON_FINITE_OR_TYPE`) | **REJECT** (`inf` / `OverflowError`) | **REJECT** (`Infinity`) | Fail-closed rejection |
| **`B64-14`** | `1e-400` / `1e-324` (nonzero-mantissa underflow to `0.0`) | **REJECT** (`INVALID_NON_FINITE_OR_TYPE`) | *(Explicit zero `0.0` accepted; raw token rejected at `*JsonText`)* | *(Raw token rejected at `*JsonText`)* | Fail-closed rejection at `*JsonText`; `0e0`/`-0.0e+10` → `"0"` |
| **`B64-15`** | `NaN`, `+Infinity`, `-Infinity`, JS `BigInt(1)`, bool in numeric slot | **REJECT** (`INVALID_NON_FINITE_OR_TYPE`) | **REJECT** (`INVALID_NON_FINITE_OR_TYPE`) | **REJECT** (`INVALID_NON_FINITE_OR_TYPE`) | Fail-closed rejection |
| **`B64-16`** | **R5 Counterexample (`V3S-R5-F2`):** `±1000000000000000128` (exact binary64 integer `±7812500000000001 * 2^7`) | ACCEPT (exact binary64) | ACCEPT (`int` & `float`) | ACCEPT (`Number`) | **`"1000000000000000128"` / `"-1000000000000000128"`** *(Case 2 exact integer — NEVER unmodified ECMA-262 `"±1000000000000000100"`)* → re-parses via Class A → identical round-trip |
| **`B64-17`** | **Unmodified ECMA-262 Output & Decimal/Exponent Equivalents (`V3S-R5-F2`):** raw int `±1000000000000000100` vs decimal/exponent `±1000000000000000100.0`, `±1.0000000000000001e18` | Raw int **REJECT** (`INVALID_NON_FINITE_OR_TYPE`); decimal/exponent **ACCEPT** (Class B) | `±1000000000000000100` `int` **REJECT**; `float("±1000000000000000100.0")` **ACCEPT** | `Number("±1.0000000000000001e18")` **ACCEPT**; raw int rejected at `*JsonText` / `BigInt` | Accepted Class B / `float` / `Number` rounds to `±1000000000000000128` → emits `"1000000000000000128"` / `"-1000000000000000128"` → re-parses via Class A → identical round-trip |
| **`B64-18`** | **Adjacent `10^18` Spacing (ULP `128`) & Power-of-Two Boundaries (`V3S-R5-F2`):** `±1000000000000000000`, `±1000000000000000128`, `±1000000000000000256`, `2^52`, `2^53`, `2^53 + 2`, `2^54`, `2^60`, `2^69` vs unrepresentable midpoints `1000000000000000064`, `1000000000000000192`, `2^53 + 3` | Exact integers **ACCEPT**; unrepresentable midpoints **REJECT** | Exact `int`/`float` **ACCEPT**; midpoints `int` **REJECT** | Exact `Number` **ACCEPT**; midpoints rejected at `*JsonText` / `BigInt` | All exact integers emit exact base-10 integers via Case 2 → identical round-trip (`Python === Node.js`) |
| **`B64-19`** | **Upper Case-2 / Case-3b Transition (`V3S-R5-F2`):** `±nextafter(1e21, 0) = ±999999999999999868928` vs `±999999999999999900000` (raw int) vs `±nextafter(1e21, inf)` | `±999999999999999868928` **ACCEPT**; `±999999999999999900000` raw int **REJECT**; `±1.0000000000000001e+21` **ACCEPT** | `±999999999999999868928` **ACCEPT**; `±999999999999999900000` `int` **REJECT**; `nextafter(1e21, inf)` **ACCEPT** | `Number` **ACCEPT**; `±999999999999999900000` raw int rejected at `*JsonText` / `BigInt` | `±999999999999999868928` → **`"±999999999999999868928"`** (Case 2, NEVER `"±999999999999999900000"`); `±nextafter(1e21, inf)` → `"±1.0000000000000001e+21"` (Case 3b) → identical round-trip |
| **`B64-20`** | **Broad Deterministic Binary64 Corpus Sampling (`V3S-R5-F2`):** `>= 2,000` finite binary64 values spanning ALL IEEE-754 biased exponents `e ∈ [-1074..1023]`, subnormals, normals, negative mirrors, powers of 2 & 10 with ULP neighbors, and dense integer-valued binary64 values across `2^53 < |x| < 10^21` | ACCEPT (every emitted token) | ACCEPT (`float`) | ACCEPT (`Number`) | `100%` byte-for-byte `Python 3.12.2 === Node.js v22.23.1` AND `serialize(parse(serialize(x))) === serialize(x)` with zero mismatches |

### 6.2 Complete 14-to-14 `V3PlannerAsset` → `V3ResearchPlanExport` Deterministic Mapping (`V3-EXP-01`, `V3S-R3-F2`)

| # | `V3PlannerAsset` Source Field (14 Keys) | `V3ResearchPlanExport` Target Field (14 Keys) | Deterministic Transform Rule |
| --- | --- | --- | --- |
| 1 | `asset_kind` (`"V3_PLANNER_CANONICAL_ASSET"`) | `export_kind` | Constant `"PROVISIONAL_RESEARCH_PLAN_NOT_MANUFACTURING_SPEC"` |
| 2 | `embodiment_id` | `embodiment_id` | Exact copy (`"FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"` or `"FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"`) |
| 3 | `epistemic_classifications` | `epistemic_classifications` | Exact deep copy (all 6 keys of `EpistemicClassifications`) |
| 4 | `governance_and_scientific_disclosures` | `governance_and_scientific_disclosures` | Exact deep copy (all 13 keys incl. 2-element Eq. 4 & Eq. 11 `contested_derivation_proof_obligations`; zero P2 computational numbers) |
| 5 | `mandatory_safety_and_non_construction_disclaimer` | `mandatory_safety_and_non_construction_disclaimer` | Exact verbatim copy of §1.5 normative constant |
| 6 | `null_control_requirements` | `null_control_requirements` | Exact deep copy (6 ordered typed `NullControlPlanRecord` objects, 14 fields each) |
| 7 | `num_blades` | `num_blades` | Exact copy (`9` or `1`) |
| 8 | `overall_readiness_status` | `overall_readiness_status` | Exact copy (`"NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION"`) |
| 9 | `parameters` | `parameters` | Exact deep copy (19 ordered `PlannerParameterRecord` objects, 18 fields each; UI filters NEVER subset this array) |
| 10 | `planner_categories` | `planner_categories` | Exact deep copy (9 ordered `PlannerCategoryRecord` objects, 6 fields each) |
| 11 | `research_readiness_checklist` | `research_readiness_checklist` | Exact deep copy (6 ordered `ResearchReadinessItem` objects, 9 fields each) |
| 12 | `schema_version` | `schema_version` | Exact copy (`"v3.0"`) |
| 13 | `source_provenance` + `projection_payload_sha256` | `source_provenance` | Copy all 9 keys of `asset.source_provenance` verbatim AND add 10th key `planner_asset_projection_sha256: asset.projection_payload_sha256` |
| 14 | *(computed over 13-key export preimage)* | `export_payload_sha256` | Lowercase 64-hex SHA-256 of `V3-CANON-JSON-1.0` bytes of `V3ResearchPlanExport` with `export_payload_sha256` omitted |

### 6.3 Named Deterministic Lossless Markdown Profile: `V3-CANON-MD-1.0` (`V3-EXP-02`, `V3S-R3-F2`)

`V3-CANON-MD-1.0` renders an embodiment-specific Markdown research plan (`v3_exodus_<export_slug>_research_plan.md`) exclusively from a validated `V3ResearchPlanExport` object with **ZERO omitted fields and ZERO formatting ambiguity**:

1. **Encoding, Whitespace, Escaping & Scalar Rules:**
   - UTF-8 without BOM; Unix LF (`\n`, `0x0A`) only; zero trailing ASCII spaces on any line; blocks separated by exact double LF (`\n\n`); exactly ONE trailing `\n` at EOF; zero wall-clock timestamps.
   - **Typed Scalar Rendering:** `null` → `null`; `boolean` → `true` / `false`; `number` → exact `V3-CANON-JSON-1.0` canonical number string (§6.1(3)); `string[]` → items joined with `", "` (comma + single ASCII space), or literal `none` iff empty (`[]`).
   - **Table Cell Escaping (`escapeMdCell(v)`):** Render scalar/list per above, normalize via pinned `v3Nfc` (`V3-NFC-16.0.0`, §6.1(1)(h)), replace `\r\n|\r|\n` with `" "`, trim leading/trailing ASCII spaces, escape `\` → `\\`, then escape `|` → `\|`.
   - **Pipe Table Syntax:** `| Col1 | Col2 | ... |`, separator `| --- | --- | ... |`, data rows `| val1 | val2 | ... |`.
2. **Exact Document Structure — Document Header + 7 Numbered Sections (`## 1.` through `## 7.`):**
   - **Document Header (2 blocks):**
     1. Exact embodiment-specific H1 from §2.1 (`# V3 Provisional Research Plan — US11511891B2 ... (NOT A MANUFACTURING SPECIFICATION)`).
     2. Blockquote `> <mandatory_safety_and_non_construction_disclaimer>` (exact verbatim §1.5 constant).
   - **`## 1. Source & Governance Provenance` (15 top-level bullets + 4 two-space-indented sub-bullets under bullet 15):**
     Exact bullet format `- **<Label>:** \`<value>\`` (and `  - \`<path>\`: \`<sha1>\`` for the 4 sub-bullets) in exact order:
     1. `Export Kind` (`export_kind`)
     2. `Repository` (`source_provenance.repository`)
     3. `Embodiment ID` (`embodiment_id`)
     4. `Blade Count` (`num_blades`)
     5. `Schema Version` (`schema_version`)
     6. `Source Commit SHA` (`source_provenance.source_commit_sha`)
     7. `V3-Spec Path` (`source_provenance.v3_spec_path`)
     8. `V3-Spec Blob SHA-1` (`source_provenance.v3_spec_blob_sha1`)
     9. `Patent Geometry Source` (`source_provenance.patent_geometry_source_path`)
     10. `Patent Geometry Blob SHA-1` (`source_provenance.patent_geometry_source_blob_sha1`)
     11. `Computational Outputs Ingested` (`source_provenance.computational_outputs_ingested`)
     12. `Planner Asset Projection SHA-256` (`source_provenance.planner_asset_projection_sha256`)
     13. `Export Payload SHA-256` (`export_payload_sha256`)
     14. `P2 R18 Documentary Citation` (`<evidence_path> | payload <canonical_payload_sha256> | raw <raw_file_sha256> | <review_url>`)
     15. `- **Frozen Kernel & Spec Blobs:**` followed by 4 indented sub-bullets in UTF-16 sorted key order (`docs/V1_SOLVER_INTEGRATION_SPEC.md`, `docs/V2_FORCE_STORY_SPEC.md`, `electrostatics_baseline.py`, `electrostatics_numerics.py`).
   - **`## 2. Scientific Limitations, Governance Disclosures & Contested Derivations`:**
     - `### 2.1 Governance Disclosures` — 10-row pipe table `| Field | Machine Value | Display / Status |` in exact §3.1 order using the exact authoritative Display/Status literals from §3.1.
     - `### 2.2 Contested-Derivation Proof Obligations (Eq. 4 & Eq. 11)` — 2-row pipe table `| Equation | Disposition | Source Contract | Substantive Proof-Obligation Summary |` mapping `contested_derivation_proof_obligations[0..1]` (`US11511891B2_EQ_4`, `US11511891B2_EQ_11`).
   - **`## 3. Nine-Category Provisional Planner Coverage`:** 9-row, 6-column pipe table `| Category ID | Label | Linked Symbols | Linked Controls | Recorded Scope Summary | Missing-Input & Safety Boundary |` mapping `planner_categories[0..8]`.
   - **`## 4. Parameter Provenance Ledger (19 Parameters)`:** Lossless 19-row, **17-column** pipe table mapping **ALL 18 fields** of `PlannerParameterRecord` (zero omitted fields):
     `| Symbol | Name | SI Units | Provenance Category | Charter Categories | Planner Categories | Source Ref Nominal (SI) | Patent Nominal (SI) | Model Consumed (SI) | Planner Value (SI) | Display Value | Missing-Info Status | Blocks Physical Spec | Override | Modeling Surrogate | Source Citation | Known Limitations |`
     - `Override` cell renders `"false"` when `is_override_from_source_reference_nominal === false`, or exact `"true (embodiment=<override_context.embodiment_id>; <source_reference_nominal_si> -> <consumed_value_si>: <override_reason>)"` when `true` (explicitly preserving `override_context.embodiment_id`).
     - `Modeling Surrogate` cell renders `"null"` when `modeling_surrogate_disclosure === null`, or exact `"<surrogate_value_si> <units> (<surrogate_scope>): <note>"` on `D_enclosure`.
   - **`## 5. Research-Readiness Checklist (6 Epistemic Realms)`:** Paragraph `**Overall Readiness Status:** \`NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION\`` followed by 6-row, 9-column pipe table `| Item ID | Title | Evidence Realm | Charter Category | Readiness Status | Blocks Interpretation | Linked Symbols | Linked Controls | Summary |` mapping `research_readiness_checklist[0..5]`.
   - **`## 6. Discriminating Null-Control Research Plan (6 Controls)`:** Six subsections `### 6.1 NC-VAC — Vacuum Pressure Sweep` through `### 6.6 NC-ISO — Self-Contained Battery & Wireless Telemetry Isolation`, each containing a lossless 14-row 2-column pipe table `| Field | Value |` mapping ALL 14 fields of `NullControlPlanRecord` in exact order (`control_id`, `control_name`, `primary_confounders`, `linked_missing_parameters`, `required_co_controls`, `observable_and_units`, `h0_prediction`, `h1_prediction`, `h2_confounder_signature`, `non_unique_inference_qualification`, `uncertainty_requirement`, `pre_test_evidence_requirement`, `unresolved_question`, `case_specific_2d_model_caveat`).
   - **`## 7. Epistemic Classifications & Non-Construction Safety Boundary`:** Exact 6-bullet list rendering ALL 6 fields of `epistemic_classifications` (`Charter Categories`, `Provenance Categories`, `Computational Acceptance Is Not Experimental Validation`, `ChatGPT Review Is Not Independent Solver Execution`, `P3 Scalar and Nuclear Hypotheses Excluded`, `Whole-Body Propulsion Not Established`), followed by a blank line and the exact closing paragraph:
     `This exported provisional research plan does NOT authorize physical construction, manufacturing, safe high-voltage operation, experimental execution, or P3 scalar/nuclear hypothesis claims, and does NOT establish anomalous propulsion.`

### 6.4 Supplementary Cross-Language Golden Edge Vectors (Verified Python 3.12.2 == Node.js v22.23.1) (`V3-CANON-02`)

*(Supplementary serialization edge vectors — distinct from the 6 complete schema-valid golden fixtures in §6.5. All four edge blocks below include the single trailing `\n` and were verified byte-for-byte identical in Python 3.12.2 and Node.js v22.23.1.)*

#### `G-EDGE-01` — Zero, `-0.0`, Integer Floats & Exponent Thresholds (`269` UTF-8 bytes)
- **Expected SHA-256:** `b542d8ba3c7d716ce766007328f3f8f06af8b03f26ab3f92e8aa6829bb9accff`
```json
{
  "exp_neg_threshold_high": 0.000001,
  "exp_neg_threshold_low": 1e-7,
  "exp_pos_threshold_high": 1e+21,
  "exp_pos_threshold_low": 100000000000000000000,
  "fixed_decimal": 0.00635,
  "integer_float": 25000,
  "neg_zero": 0,
  "pos_zero": 0,
  "small_sci": 5e-10
}
```

#### `G-EDGE-02` — Control Characters, Quote/Backslash Escaping & Unicode NFD→NFC Raw UTF-8 (`136` UTF-8 bytes)
- **Expected SHA-256:** `4d620d46a2b7ef4f291a9d8fbdc97fdbcca6b223b446918876e03b0f8c1c2f39`
- *(Input `unicode_nfc` contained NFD `"e\u0301"`, normalized to NFC `"é"`, UTF-8 `0xC3 0xA9`.)*
```json
{
  "controls": "\u0000\b\t\n\f\r\u001b\u001f",
  "quotes_and_slash": "\"\\",
  "unicode_nfc": "±3 µN — 180° — A ↔ B — é"
}
```

#### `G-EDGE-03` — UTF-16 Code-Unit Key Ordering (`U+1D438` Surrogate Pair Sorts Before `U+E000`) (`74` UTF-8 bytes)
- **Expected SHA-256:** `42018feb57c346d64501c0a0884316bb545b0397d1fe8fa184aaa47bd8f64d71`
```json
{
  "𝐸": "non_bmp_math_E_U+1D438",
  "": "bmp_private_use_U+E000"
}
```

#### `G-EDGE-04` — IEEE-754 Binary64 Range, Subnormal, Safe-Integer & No-Leading-Zero Exponents (`238` UTF-8 bytes)
- **Expected SHA-256:** `fb3cb9342411484969d866b3be642a35ad910c944d0eb99d7eb2fd99eac1a060`
```json
{
  "max_binary64": 1.7976931348623157e+308,
  "max_safe_int": 9007199254740991,
  "min_normal_binary64": 2.2250738585072014e-308,
  "min_subnormal_binary64": 5e-324,
  "neg_exp_single_digit": -1e-9,
  "neg_safe_int": -9007199254740991
}
```

### 6.5 Six Complete Schema-Valid Normative Golden Fixtures (Embedded Verbatim — Zero Standalone Fixture Files) (`V3-CANON-02`, `V3S-R4-F2` Remediated)

All **six complete normative golden fixtures** below satisfy their complete closed schemas (§2.5) with all 14 top-level keys, all 19 parameters (18 fields each), all 9 planner categories, all 6 null controls (14 fields each), all 6 research-readiness items, complete `epistemic_classifications`, complete Eq. 4/11 obligations, zero P2 computational outputs, and **100% verified Python 3.12.2 == Node.js v22.23.1 UTF-8 byte & SHA-256 parity**. All 10 verified SHA-256 digests (`6` full payloads + `4` JSON preimages) are **preserved byte-for-byte unchanged** from R4 (`13766b95...`), R5 (`28ebf1f7...`), and R6 (`8c967872...`) under the embedded golden fixture layout (zero standalone fixture files).

**Exact Normative Extraction Rule:** Each complete fixture in §6.5.1–§6.5.6 is delimited by `<!-- BEGIN_NORMATIVE_FIXTURE: <ID> -->` and `<!-- END_NORMATIVE_FIXTURE: <ID> -->` wrapping a single four-backtick fenced block (` ````json ` or ` ````markdown `). The exact normative UTF-8 byte buffer of fixture `<ID>` is the verbatim byte slice strictly after the opening fence line's `\n` up to and including the single trailing `\n` immediately preceding the closing ` ```` ` fence line.

**Isolated Documentation-Only Fixture Trust Root (Preventing Cryptographic Self-Reference):**
- `DOC_FIXTURE_SOURCE_COMMIT_SHA`: `"1111111111111111111111111111111111111111"`
- `DOC_FIXTURE_V3_SPEC_BLOB_SHA1`: `"2222222222222222222222222222222222222222"`
- `DOC_FIXTURE_PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT["FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"]`: `"9d0857d5c8386c4e9b85d4207f6b0805b98a80cc2dab7560c41631e64d7d30c4"`
- `DOC_FIXTURE_PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT["FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"]`: `"4d9973ca1f09ffe225680a79af8e6b88777f81ef09b670e62b7084d857afbd1d"`
- *(All frozen source/kernel blobs and P2 R18 documentary hashes inside all 6 fixtures match live `main@d435789507e77f55c6b3980575f017ab513875bb` verbatim. Production Slice `V3-A` stamps real production commit/spec SHAs and rejects documentary anchors.)*

| # | Golden Fixture ID | Embedded Location | Owning Slice | Schema / Profile | Preimage UTF-8 Bytes & SHA-256 (`projection_payload_sha256` / `export_payload_sha256`) | Full Serialized UTF-8 Bytes & SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **`G-FULL-FIG21-ASSET`** | §6.5.1 | `V3-A` (+ `V3-D` E2E) | `V3PlannerAsset` (14 keys, 19 params, `num_blades=9`) / `V3-CANON-JSON-1.0` | `48323` bytes — `9d0857d5c8386c4e9b85d4207f6b0805b98a80cc2dab7560c41631e64d7d30c4` | `48422` bytes — `60e0b694a92bdc1d746ab40deb21bfb083d0896eeaf3ff7b394143c108332473` |
| 2 | **`G-FULL-FIGS48-ASSET`** | §6.5.2 | `V3-A` (+ `V3-D` E2E) | `V3PlannerAsset` (14 keys, 19 params, `num_blades=1`) / `V3-CANON-JSON-1.0` | `48304` bytes — `4d9973ca1f09ffe225680a79af8e6b88777f81ef09b670e62b7084d857afbd1d` | `48403` bytes — `55837585f1a84a3599f87382946ab6766691fa697bb71813845060d1e699aa96` |
| 3 | **`G-FULL-FIG21-EXPORT-JSON`** | §6.5.3 | `V3-D` ONLY | `V3ResearchPlanExport` (14 keys, derived from #1) / `V3-CANON-JSON-1.0` | `48453` bytes — `8d7483d3c184b44c5f0061e4a157ac0d50b75c59ed2da66b33b751ed5f7ebd7c` | `48548` bytes — `4fa8dfa340d88ff2e01f480a5495bba86267fb30a02e9410adb4e02f9f21da3b` |
| 4 | **`G-FULL-FIGS48-EXPORT-JSON`** | §6.5.4 | `V3-D` ONLY | `V3ResearchPlanExport` (14 keys, derived from #2) / `V3-CANON-JSON-1.0` | `48434` bytes — `3dc9f94a674df93a428b9814107a129591f78799e79de19bbdf7a0b101f76989` | `48529` bytes — `1c8c6820141d4d579f921981947db7ad1047e6b1e93b28c4a12e5daab42bc867` |
| 5 | **`G-FULL-FIG21-EXPORT-MD`** | §6.5.5 | `V3-D` ONLY | `V3-CANON-MD-1.0` (lossless, rendered from #3) | *(deterministic full Markdown output)* | `33550` bytes — `6d19da1e51b416e65c6b799708c94e94c1f6101525a3fdf086f1edb94ca743fe` |
| 6 | **`G-FULL-FIGS48-EXPORT-MD`** | §6.5.6 | `V3-D` ONLY | `V3-CANON-MD-1.0` (lossless, rendered from #4) | *(deterministic full Markdown output)* | `33528` bytes — `ffda96ee1eef7b64114a4fee24ee08b464a33e0c20297ca8f59c42b015804728` |

**Slice-Scoped Acceptance Ownership (`V3S-R4-F2` Reconciled — Zero Earlier-Slice Dependency on Later Slices):**
- **Future Slice `V3-A` (zero exporters):** Owns complete schema validation, pinned `V3-NFC-16.0.0` normalization tables & portable UAX #15 engine (with verified private runtime table materialization & consistent lookup key-space per §6.1(1)(h)), recursive structural equality, normalized set equality, total bundle validation, and bit-for-bit full canonical parity against the **2 complete planner asset golden fixtures** (`G-FULL-FIG21-ASSET`, `G-FULL-FIGS48-ASSET`) under the isolated documentary trust root, plus all **66** §2.7 asset/bundle fixtures (`48` asset + `18` bundle, all mandatory) and §6.1/§6.4/§6.6 JSON serialization & Unicode conformance tests. `V3-A` does **NOT** implement or test exporters.
- **Future Slice `V3-B` (planner UI only):** Interactive 3D component inspector and provenance UI only; Sub-view 3 renders `READINESS_PLANNER_UNAVAILABLE_PENDING_V3_C`; Sub-view 4 renders non-functional placeholder `EXPORT_UNAVAILABLE_PENDING_V3_D`; zero exporter code.
- **Future Slice `V3-C` (readiness & null-control planner UI):** Activates Sub-view 3 readiness checklist & 6-control Null-Control Planner UI; Sub-view 4 remains non-functional `EXPORT_UNAVAILABLE_PENDING_V3_D` placeholder; zero exporter code.
- **Future Slice `V3-D` (separately authorized exporter implementation & end-to-end acceptance):** Owns the JSON/Markdown exporter implementations, Sub-view 4 validated preview/download UI, bit-for-bit cross-language parity against all **4 complete export golden fixtures** (`G-FULL-FIG21-EXPORT-JSON`, `G-FULL-FIGS48-EXPORT-JSON`, `G-FULL-FIG21-EXPORT-MD`, `G-FULL-FIGS48-EXPORT-MD`), AND full **6-fixture end-to-end acceptance regression** (asset → export JSON → Markdown).

*Supplementary Note on R3 Minimal Excerpts:* The 4 minimal illustration excerpts from R3 (`G-EMB-FIG21-JSON`, `G-EMB-FIGS48-JSON`, `G-EMB-FIG21-MD`, `G-EMB-FIGS48-MD`) are superseded as normative schema acceptance fixtures by the **6 complete schema-valid embedded golden fixtures** in §6.5.1–§6.5.6 below; `G-EDGE-01` through `G-EDGE-04` (§6.4) and Table 6.1A remain mandatory supplementary serializer edge-case fixtures.

#### 6.5.1 `G-FULL-FIG21-ASSET` — Complete `V3PlannerAsset` (`FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE`, `num_blades=9`)

- **Preimage:** `48323` UTF-8 bytes — SHA-256 `9d0857d5c8386c4e9b85d4207f6b0805b98a80cc2dab7560c41631e64d7d30c4`
- **Full Serialized Payload:** `48422` UTF-8 bytes — SHA-256 `60e0b694a92bdc1d746ab40deb21bfb083d0896eeaf3ff7b394143c108332473`

<!-- BEGIN_NORMATIVE_FIXTURE: G-FULL-FIG21-ASSET -->
````json
{
  "asset_kind": "V3_PLANNER_CANONICAL_ASSET",
  "embodiment_id": "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE",
  "epistemic_classifications": {
    "charter_categories": [
      "ESTABLISHED MODEL",
      "EXPERIMENTAL MEASUREMENT",
      "PUBLISHED HYPOTHESIS",
      "UNVERIFIED NUMERICAL OUTPUT",
      "WHAT-IF PARAMETER"
    ],
    "chatgpt_review_is_not_independent_solver_execution": true,
    "computational_acceptance_is_not_experimental_validation": true,
    "p3_scalar_and_nuclear_hypotheses_excluded": true,
    "provenance_categories": [
      "DERIVED_FROM_PATENT",
      "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
      "MODELING_ASSUMPTION",
      "PATENT_EXPLICIT_VALUE",
      "PATENT_OMITTED_UNKNOWN"
    ],
    "whole_body_propulsion_not_established": true
  },
  "governance_and_scientific_disclosures": {
    "combined_uncertainty_rss_n": null,
    "conservative_uncertainty_linear_n": null,
    "contested_derivation_proof_obligations": [
      {
        "audit_summary": "Stationary action (delta integral L dt = 0) yields dynamical equations of motion along time trajectories; it does not establish pointwise spatial energy invariance d(U_t) = 0 across configuration displacements and omits power-supply electrical work (dW = V dQ) and structural reaction forces.",
        "disposition": "CONTESTED_DERIVATION_PROOF_OBLIGATION",
        "equation_ref": "US11511891B2_EQ_4",
        "source_contract": "docs/EXODUS_MODEL_CONTRACT.md"
      },
      {
        "audit_summary": "Claimed force F = epsilon_0 (E_2^2 A_2 - E_1^2 A_1) omits the standard Maxwell stress factor of 1/2 in T_n = (1/2) epsilon_0 E_n^2 and evaluates only two opposed electrode faces while omitting lateral/rear surfaces, feedthroughs, solid dielectric polarization stress, structural mount reactions, and return flux to external grounded boundaries.",
        "disposition": "PUBLISHED_HYPOTHESIS",
        "equation_ref": "US11511891B2_EQ_11",
        "source_contract": "docs/EXODUS_MODEL_CONTRACT.md"
      }
    ],
    "covariance_exception_enabled": false,
    "eq4_eq11_proof_obligations_preserved": true,
    "explorer_p2_computational_integration_status": "NOT_AUTHORIZED",
    "p2_computational_resolution_code": "NOT_RESOLVED",
    "p2_computational_resolution_display": "P2 Computational Resolution: NOT RESOLVED",
    "physical_propulsion_validation_established": false,
    "qualification_mode": "PRODUCTION_STRICT_REGISTRY_CERTIFICATION",
    "v2_ui_3d_exodus_literal_preserved": "PENDING_SCIENTIFIC_ACCEPTANCE",
    "whole_body_thrust_code": "NOT_MEASURED_NOT_ESTABLISHED",
    "whole_body_thrust_display": "WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED"
  },
  "mandatory_safety_and_non_construction_disclaimer": "PROVISIONAL RESEARCH PLAN ONLY — NOT A MANUFACTURING SPECIFICATION, FABRICATION DRAWING, OPERATIONAL HIGH-VOLTAGE PROCEDURE, OR SAFETY CERTIFICATION. High-voltage electrostatic apparatuses (e.g., 25–40 kVDC) present severe lethal shock, arc-flash, stored-energy capacitor discharge, X-ray/corona ozone, and dielectric-breakdown hazards. Any future physical laboratory evaluation requires independent qualified electrical-engineering, mechanical, and institutional laboratory/high-voltage safety review and approval. P2 computational resolution remains NOT RESOLVED, and whole-body thrust is NOT MEASURED / NOT ESTABLISHED.",
  "null_control_requirements": [
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-VAC",
      "control_name": "Vacuum Pressure Sweep",
      "h0_prediction": "F_propellantless = 0 µN; atmospheric corona/ion-wind artifacts vanish as gas density drops ~7.9 orders of magnitude from 760 Torr to < 1e-5 Torr; residual wall or lead forces persist if unshielded.",
      "h1_prediction": "Purported vacuum electrostatic effect should persist at < 1e-5 Torr (exact pressure dependence is not derived in US11511891B2).",
      "h2_confounder_signature": "Corona ion wind (H2-ION, strictly atmospheric collisional regime only; never extrapolated into vacuum via mu ~ 1/P) and air convection collapse sharply below Paschen/rarefied transition; transient outgassing jets may spike during pumpdown (H2-DRIFT).",
      "linked_missing_parameters": [
        "r_tip",
        "tan_delta"
      ],
      "non_unique_inference_qualification": "Signal collapse from 760 Torr to < 1e-5 Torr is consistent with, not uniquely diagnostic of, atmospheric ion wind (H2-ION) and gas convection; persistence in high vacuum does not eliminate chamber image charges (H2-WALL), HV cable forces (H2-WIRE), thermal radiation recoil, or outgassing bursts (H2-DRIFT).",
      "observable_and_units": "Balance force F_x(P) ± sigma_F (µN), leakage current I(P) (µA), pressure P (Torr / Pa)",
      "pre_test_evidence_requirement": "Calibrated pressure gauge trace, simultaneous HV leakage current log I(P), and stabilized baseline drift characterization in vacuum.",
      "primary_confounders": [
        "H2-DRIFT",
        "H2-ION"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Any residual vacuum signal or pressure-sweep delta must exceed full combined experimental measurement uncertainty ± sigma_F after pumpdown outgassing stabilization.",
      "unresolved_question": "Does any statistically significant force persist below 1e-5 Torr once gas collisions are suppressed and leakage current is bounded?"
    },
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-POL",
      "control_name": "Voltage Polarity Inversion",
      "h0_prediction": "Pure Maxwell electrostatic traction is strictly even in voltage (F ~ V^2, Delta_F = 0 µN); 0 V baseline yields 0 µN.",
      "h1_prediction": "US11511891B2 Eq. (11) scales with E^2 ~ V^2 (even in V, Delta_F = 0 µN); polarity-odd net shifts contradict pure E^2 scaling.",
      "h2_confounder_signature": "Unipolar corona onset asymmetry (H2-ION), trapped dielectric space charge (H2-DRIFT), and DC Lorentz wire force F ~ I x B (H2-WIRE) shift magnitude or sign under polarity inversion.",
      "linked_missing_parameters": [
        "r_tip",
        "tan_delta"
      ],
      "non_unique_inference_qualification": "Polarity-odd shifts are consistent with, not uniquely diagnostic of, asymmetric corona onset (H2-ION), DC wire Lorentz force (H2-WIRE), or trapped dielectric charge (H2-DRIFT); polarity-even scaling (F ~ V^2) is shared by conventional H0 wall/lead attraction and H1, so evenness alone is never uniquely diagnostic of H1.",
      "observable_and_units": "Polarity asymmetry Delta_F = F(+V) - F(-V) ± sigma_DeltaF (µN), 0 V null, F(V) vs V^2 fit",
      "pre_test_evidence_requirement": "Symmetric bipolar HV calibration log, dielectric discharge relaxation schedule, and 0 V zero-drift baseline runs.",
      "primary_confounders": [
        "H2-DRIFT",
        "H2-ION",
        "H2-WIRE"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-ISO",
        "NC-VAC",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Requires matched |+V| = |-V| supply stability, full dielectric discharge rest periods, and statistical significance exceeding combined uncertainty ± sigma_DeltaF.",
      "unresolved_question": "Is any observed force strictly even in V with zero trapped-charge hysteresis across alternating polarity cycles?"
    },
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-FLIP",
      "control_name": "180° Physical Orientation Flip",
      "h0_prediction": "Zero true device-fixed thrust (F_device = 0 µN); lab-fixed environmental drifts remain invariant under DUT reversal.",
      "h1_prediction": "Genuine device-fixed force must invert cleanly in lab coordinates: F_lab(180°) = -F_lab(0°).",
      "h2_confounder_signature": "Thermal room gradients, floor tilt, pump vibration, and fixed feedthrough drag do not invert cleanly; off-center wall asymmetry changes if DUT position shifts.",
      "linked_missing_parameters": [
        "D_enclosure",
        "wiring_geometry"
      ],
      "non_unique_inference_qualification": "Clean sign inversion F_lab(180°) = -F_lab(0°) is a necessary but not sufficient condition for a device-fixed force; off-center wall asymmetry (H2-WALL), device-attached cable stiffness (H2-WIRE), or directional thermal outgassing (H2-DRIFT) can rotate partially or fully with the test article, so NC-FLIP alone is not uniquely diagnostic.",
      "observable_and_units": "Lab-frame force F_lab(0°) vs F_lab(180°) ± sigma_F (µN)",
      "pre_test_evidence_requirement": "Verified symmetric mounting fixture preserving center-of-mass and wall clearances at both 0° and 180° orientations.",
      "primary_confounders": [
        "H2-DRIFT",
        "H2-WALL"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-ISO",
        "NC-VAC",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Requires identical center-of-mass, cable routing, and wall clearances before and after 180° rotation, evaluated against combined uncertainty ± sigma_F.",
      "unresolved_question": "Does any candidate force invert cleanly in lab coordinates without shifting chamber-wall or cable geometry?"
    },
    {
      "case_specific_2d_model_caveat": "Qualification-preserving synthesis anchored to frozen V2 §5 (L170) and V2 DOM gate (tests/test_v2_browser_smoke.py L1144, L1709-1711): any modeled 2D N/m wall-clearance trend (including the separate accepted P1/V2 2D asymmetric_hv_80mm_bench n = 101 benchmark) is a case-specific 2D numerical trend, NOT a universal monotonicity theorem across arbitrary 3D geometries, does NOT establish universal monotonicity, and is NEVER equated with 3D µN balance measurements.",
      "control_id": "NC-WALL",
      "control_name": "Chamber Wall Clearance Sweep",
      "h0_prediction": "In the distant-wall limit (d_wall -> infinity), external electrostatic wall coupling vanishes (F_wall -> 0 µN). Separate 2D P1 benchmark analogue is strictly case-specific and never equated to 3D µN balance measurements.",
      "h1_prediction": "Internal-only claimed thrust should remain invariant within combined experimental uncertainty ± sigma_F once grounded walls are far enough away that external field coupling is negligible.",
      "h2_confounder_signature": "Qualification-preserving synthesis of frozen V2 §5 (L170) & explorer/v2_force_story_data.js (L2165): a measured reduction in µN balance force as grounded chamber walls move farther away — after controlling radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and cable routing and exceeding combined measurement uncertainty ± sigma_F — is consistent with, not uniquely diagnostic of, Boundary A <-> B capacitive image-charge coupling.",
      "linked_missing_parameters": [
        "D_enclosure"
      ],
      "non_unique_inference_qualification": "Moving grounded walls can simultaneously alter radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and feedthrough geometry; observed force reduction is consistent with, not uniquely diagnostic of, H2-WALL image-charge coupling and must be combined with NC-DUMMY and NC-ISO and full uncertainty propagation before attributing the mechanism.",
      "observable_and_units": "Measured balance force F_x(d_wall) ± sigma_F (µN) vs grounded enclosure clearance d_wall (m) (strictly separate from 2D N/m benchmark analogue)",
      "pre_test_evidence_requirement": "Calibrated enclosure-clearance metrology, simultaneous thermal/pumping/magnetic shielding controls, and companion NC-DUMMY and NC-ISO measurements.",
      "primary_confounders": [
        "H2-WALL"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-VAC"
      ],
      "uncertainty_requirement": "Any wall-clearance force dependence must exceed full combined experimental measurement uncertainty ± sigma_F with thermal view factors, pumping conductance, stray magnetic shielding, and cable routing controlled.",
      "unresolved_question": "Does observed force vary with grounded-enclosure clearance beyond ± sigma_F once thermal, pumping, magnetic, and routing confounders are controlled?"
    },
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-DUMMY",
      "control_name": "Symmetrical Zero-Asymmetry Dummy Load Control",
      "h0_prediction": "Both symmetric dummy and isolated asymmetric DUT produce zero propellantless thrust; any shared residual reflects common thermal, wire, or EMI systematics.",
      "h1_prediction": "Symmetric dummy has E_1^2 A_1 = E_2^2 A_2 -> F_H1_dummy = 0 µN, whereas asymmetric DUT should depart above combined uncertainty ± sigma_DeltaF.",
      "h2_confounder_signature": "Nonzero force on a symmetric dummy exposes Joule heating, thermal convection/outgassing, HV lead pull, or balance EMI pickup (H2-DRIFT / H2-WIRE).",
      "linked_missing_parameters": [
        "tan_delta",
        "wiring_geometry"
      ],
      "non_unique_inference_qualification": "Nonzero force on a symmetric dummy is consistent with, not uniquely diagnostic of, shared thermal, wire, or EMI artifacts; conversely, F_asym != F_dummy can still arise from geometry-dependent wall coupling (H2-WALL) or sharp-tip corona (H2-ION), so NC-DUMMY alone is not uniquely diagnostic of H1.",
      "observable_and_units": "Differential force F_asym - F_dummy ± sigma_DeltaF (µN) at matched mass, voltage, power dissipation, and capacitance",
      "pre_test_evidence_requirement": "Calibrated mass, capacitance, thermal-dissipation, and surface-area parity between asymmetric DUT and symmetric dummy article.",
      "primary_confounders": [
        "H2-DRIFT",
        "H2-WIRE"
      ],
      "required_co_controls": [
        "NC-FLIP",
        "NC-ISO",
        "NC-VAC",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Dummy must match spatial heat dissipation, total HV capacitance, and surface area; differential F_asym - F_dummy must exceed combined uncertainty ± sigma_DeltaF.",
      "unresolved_question": "Does any asymmetric DUT signal exceed a thermally and electrically matched symmetric dummy control beyond ± sigma_DeltaF?"
    },
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-ISO",
      "control_name": "Self-Contained Battery & Wireless Telemetry Isolation",
      "h0_prediction": "Eliminates external wire Lorentz/electrostatic forces crossing Boundary A; isolated DUT net force equals remaining chamber, radiation, or outgassing coupling only.",
      "h1_prediction": "True propellantless thrust must persist without external HV or power leads crossing Boundary A.",
      "h2_confounder_signature": "Force disappearance when external HV feedthroughs are removed exposes lead-wire Lorentz, electrostatic, or mechanical stiffness artifacts (H2-WIRE).",
      "linked_missing_parameters": [
        "wiring_geometry"
      ],
      "non_unique_inference_qualification": "Force disappearance upon lead removal is consistent with, not uniquely diagnostic of, H2-WIRE feedthrough artifacts; persistence under self-contained battery/wireless isolation does not eliminate chamber-wall image coupling (H2-WALL), thermal radiation, or on-board battery thermal drift (H2-DRIFT), so NC-ISO alone is not uniquely diagnostic.",
      "observable_and_units": "Isolated balance force F_isolated ± sigma_F (µN) with zero external HV/power leads crossing Boundary A",
      "pre_test_evidence_requirement": "Optical/RF telemetry link verification, on-board thermal monitoring, and recalibrated balance sensitivity under added mass.",
      "primary_confounders": [
        "H2-WIRE"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-VAC",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Must account for added on-board mass (reduced balance sensitivity), internal battery heat dissipation, and full combined uncertainty ± sigma_F.",
      "unresolved_question": "Does any candidate signal survive complete removal of external HV/power leads crossing Boundary A beyond ± sigma_F?"
    }
  ],
  "num_blades": 9,
  "overall_readiness_status": "NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION",
  "parameters": [
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "25000 V (+25 kVDC patent nominal; supply up to +40 kVDC)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Nominal test voltage is +25 kVDC; power supply capability up to +40 kVDC.",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 25000,
      "modeling_surrogate_disclosure": null,
      "name": "Applied voltage difference Delta_V",
      "override_context": null,
      "patent_nominal_si": 25000,
      "planner_categories": [
        "electrical_input",
        "evidence_grade",
        "safety"
      ],
      "planner_value_si": 25000,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "Col. 14 / FIGS. 21-22 ('up to +40 kVDC', '+25 kV' test)",
      "source_reference_nominal_si": 25000,
      "symbol": "V",
      "units": "V"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "6.35 mm (0.25 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade height 0.25 in (6.35 mm).",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.00635,
      "modeling_surrogate_disclosure": null,
      "name": "Blade height (protrusion from distal base to proximal tip 100a)",
      "override_context": null,
      "patent_nominal_si": 0.00635,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00635,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('each blade being substantially 0.25 inches in height')",
      "source_reference_nominal_si": 0.00635,
      "symbol": "P",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "6.35 mm (0.25 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade spacing 0.25 in (6.35 mm) in multi-blade embodiment.",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.00635,
      "modeling_surrogate_disclosure": null,
      "name": "Blade pitch / inter-blade spacing",
      "override_context": null,
      "patent_nominal_si": 0.00635,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00635,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('spaced 0.25 inches apart')",
      "source_reference_nominal_si": 0.00635,
      "symbol": "N",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "1.27 mm (0.05 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade conductive thickness 0.05 in (1.27 mm).",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.00127,
      "modeling_surrogate_disclosure": null,
      "name": "Blade thickness / first electrode thickness",
      "override_context": null,
      "patent_nominal_si": 0.00127,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00127,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('The 0.05 inch thick blades 100')",
      "source_reference_nominal_si": 0.00127,
      "symbol": "T1",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "101.6 mm (4.0 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade length 4.0 in (101.6 mm).",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.1016,
      "modeling_surrogate_disclosure": null,
      "name": "Blade length along z (extrusion dimension Lz)",
      "override_context": null,
      "patent_nominal_si": 0.1016,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.1016,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('each blade being substantially four inches in length')",
      "source_reference_nominal_si": 0.1016,
      "symbol": "Q",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "6.35 mm (0.25 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Minimum inter-electrode gap 0.25 in (6.35 mm).",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.00635,
      "modeling_surrogate_disclosure": null,
      "name": "Inter-electrode gap spacing (proximal 100a to ground 102a)",
      "override_context": null,
      "patent_nominal_si": 0.00635,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00635,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('gap between surfaces 100a and 102a was 0.25 inches')",
      "source_reference_nominal_si": 0.00635,
      "symbol": "S",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "12.7 mm (0.50 in derived S + P)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Derived sum of gap S (0.25 in) and blade height P (0.25 in) = 0.50 in (12.7 mm).",
      "missing_info_status": "DERIVED_FROM_PATENT_NOMINALS",
      "model_consumed_si": 0.0127,
      "modeling_surrogate_disclosure": null,
      "name": "Distal separation distance (distal base front to ground 102a)",
      "override_context": null,
      "patent_nominal_si": 0.0127,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.0127,
      "provenance_category": "DERIVED_FROM_PATENT",
      "source_citation": "FIGS. 2, 3, 5, 21 (Derived relation S1 = S + P = 0.50 inches)",
      "source_reference_nominal_si": 0.0127,
      "symbol": "S1",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "13.97 mm (0.55 in derived S1 + T1)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Derived core depth S + P + T1 = 0.55 in (13.97 mm).",
      "missing_info_status": "DERIVED_FROM_PATENT_NOMINALS",
      "model_consumed_si": 0.01397,
      "modeling_surrogate_disclosure": null,
      "name": "Total electrode assembly core depth along x",
      "override_context": null,
      "patent_nominal_si": 0.01397,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.01397,
      "provenance_category": "DERIVED_FROM_PATENT",
      "source_citation": "FIGS. 2, 3, 5 (Derived relation T = S1 + T1 = 0.55 inches)",
      "source_reference_nominal_si": 0.01397,
      "symbol": "T",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "0.25 mm (external copper-tape thickness estimate)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Copper tape thickness not quantified in patent text; external engineering estimate 0.25 mm.",
      "missing_info_status": "UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE",
      "model_consumed_si": 0.00025,
      "modeling_surrogate_disclosure": null,
      "name": "Second electrode (ground plane) thickness",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade"
      ],
      "planner_value_si": 0.00025,
      "provenance_category": "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
      "source_citation": "FIG. 21 ('copper tape that only covered the electrode area')",
      "source_reference_nominal_si": 0.00025,
      "symbol": "T2",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "1.27 mm (derived M = T1, untapered rectangular assumption)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "For rectangular blade profile without taper, proximal tip width M equals T1 = 1.27 mm.",
      "missing_info_status": "DERIVED_ASSUMES_UNTAPERED_PROFILE",
      "model_consumed_si": 0.00127,
      "modeling_surrogate_disclosure": null,
      "name": "Width of proximal electrode tip 100a",
      "override_context": null,
      "patent_nominal_si": 0.00127,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00127,
      "provenance_category": "DERIVED_FROM_PATENT",
      "source_citation": "FIGS. 2, 3, 5 (Derived from rectangular blade thickness M = T1)",
      "source_reference_nominal_si": 0.00127,
      "symbol": "M",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "0 m (centered baseline modeling assumption)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Lateral electrode offset/overlap between 100a and 102a edges; symmetric centered alignment assumed in baseline (O = 0.0 m). Distinct from ground plane width W_gnd = 2.0 in.",
      "missing_info_status": "MODELING_ASSUMPTION_UNBOUNDED",
      "model_consumed_si": 0,
      "modeling_surrogate_disclosure": null,
      "name": "Lateral electrode offset / overlap",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0,
      "provenance_category": "MODELING_ASSUMPTION",
      "source_citation": "FIGS. 2, 3, 5 (Symbol O: lateral offset between electrode edges)",
      "source_reference_nominal_si": 0,
      "symbol": "O",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "50.8 mm (2.0 in initial copper tape patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Second electrode 102a width 2.0 inches (50.8 mm) initial copper tape in FIG. 21 (tested up to 3.0 in). Distinct from electrode offset O.",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.0508,
      "modeling_surrogate_disclosure": null,
      "name": "Ground plane (second electrode 102a) lateral width",
      "override_context": null,
      "patent_nominal_si": 0.0508,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.0508,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "Col. 14 / FIG. 21 ('two inches wide copper tape')",
      "source_reference_nominal_si": 0.0508,
      "symbol": "W_gnd",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "25 mm (enclosure clearance modeling assumption)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Clearance from electrodes to outer grounded shield box; modeled at 25 mm (and swept in sensitivity studies).",
      "missing_info_status": "MODELING_ASSUMPTION_UNBOUNDED",
      "model_consumed_si": 0.025,
      "modeling_surrogate_disclosure": null,
      "name": "Dielectric extent / enclosure clearance margin",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "environment",
        "evidence_grade"
      ],
      "planner_value_si": 0.025,
      "provenance_category": "MODELING_ASSUMPTION",
      "source_citation": "FIGS. 2, 3, 5, 21 (Symbol U margin)",
      "source_reference_nominal_si": 0.025,
      "symbol": "U",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "57.15 mm (2.25 in; 9-blade FIG. 21 span override)",
      "is_override_from_source_reference_nominal": true,
      "known_limitations": "30 mm width assumed for single-blade FIGS. 4-8 schematic; 57.15 mm (2.25 in) for 9-blade FIG. 21 article.",
      "missing_info_status": "MODELING_ASSUMPTION_UNBOUNDED",
      "model_consumed_si": 0.05715,
      "modeling_surrogate_disclosure": null,
      "name": "Base plate lateral width (distal electrode 101a width)",
      "override_context": {
        "consumed_value_si": 0.05715,
        "embodiment_id": "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE",
        "override_reason": "9-blade FIG. 21 span (9 x 0.25 in = 57.15 mm) overrides single-stage schematic 0.03 m assumption",
        "source_reference_nominal_si": 0.03
      },
      "patent_nominal_si": null,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.05715,
      "provenance_category": "MODELING_ASSUMPTION",
      "source_citation": "FIGS. 4-8 single-stage schematic / FIG. 21 9-blade span",
      "source_reference_nominal_si": 0.03,
      "symbol": "W_base",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "3.8 (generic HV potting epoxy external estimate)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Specific epoxy formulation omitted in patent; generic high-voltage potting epoxy is ~3.5-4.5 (1.0 in vacuum schematic).",
      "missing_info_status": "UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE",
      "model_consumed_si": 3.8,
      "modeling_surrogate_disclosure": null,
      "name": "Dielectric material relative permittivity",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "dielectric",
        "evidence_grade"
      ],
      "planner_value_si": 3.8,
      "provenance_category": "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
      "source_citation": "Col. 14 / FIG. 21 ('filled with high voltage epoxy dielectric')",
      "source_reference_nominal_si": 3.8,
      "symbol": "epsilon_r",
      "units": "dimensionless"
    },
    {
      "blocks_physical_specification": true,
      "charter_categories": [
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER"
      ],
      "display_value": "UNKNOWN / OMITTED IN PATENT",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade tip sharpness / curvature radius omitted in patent; modeled as rectangular grid cells.",
      "missing_info_status": "OMITTED_IN_PATENT_UNKNOWN",
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": null,
      "name": "Blade tip edge fillet radius",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "confounders",
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_citation": "Not specified in patent text (omitted)",
      "source_reference_nominal_si": null,
      "symbol": "r_tip",
      "units": "m"
    },
    {
      "blocks_physical_specification": true,
      "charter_categories": [
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER"
      ],
      "display_value": "UNKNOWN / OMITTED IN PATENT",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Dielectric loss factor and volume/surface conductivity omitted in patent specification.",
      "missing_info_status": "OMITTED_IN_PATENT_UNKNOWN",
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": null,
      "name": "Dielectric loss tangent / bulk DC leakage conductivity",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "confounders",
        "dielectric",
        "evidence_grade"
      ],
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_citation": "Not specified in patent text (omitted)",
      "source_reference_nominal_si": null,
      "symbol": "tan_delta",
      "units": "dimensionless"
    },
    {
      "blocks_physical_specification": true,
      "charter_categories": [
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER"
      ],
      "display_value": "UNKNOWN / OMITTED IN PATENT",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Exact dimensions and clearances of ITO-coated PET box and plastic bag omitted in patent.",
      "missing_info_status": "OMITTED_IN_PATENT_UNKNOWN",
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": {
        "note": "Frozen exodus_patent_geometry.py assigns a 0.025 m default enclosure margin surrogate solely for domain construction; exact physical ITO-lined box dimensions and stand clearances are omitted in US11511891B2.",
        "surrogate_scope": "NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC",
        "surrogate_value_si": 0.025,
        "units": "m"
      },
      "name": "ITO-lined box dimensions and pendulum stand clearances",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "confounders",
        "environment",
        "evidence_grade"
      ],
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_citation": "FIG. 21 ('transparent box lined with ITO-coated PET film that was grounded')",
      "source_reference_nominal_si": null,
      "symbol": "D_enclosure",
      "units": "m"
    },
    {
      "blocks_physical_specification": true,
      "charter_categories": [
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER"
      ],
      "display_value": "UNKNOWN / OMITTED IN PATENT",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Lead wire diameter, stiffness, insulation, and routing omitted in patent.",
      "missing_info_status": "OMITTED_IN_PATENT_UNKNOWN",
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": null,
      "name": "High voltage lead wire routing and feedthroughs",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "confounders",
        "electrical_input",
        "evidence_grade",
        "safety"
      ],
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_citation": "FIG. 21 ('wire carrying V+ was connected... through the back of the device')",
      "source_reference_nominal_si": null,
      "symbol": "wiring_geometry",
      "units": "m"
    }
  ],
  "planner_categories": [
    {
      "category_id": "geometry",
      "category_label": "Geometry",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP"
      ],
      "linked_symbols": [
        "M",
        "N",
        "O",
        "P",
        "Q",
        "S",
        "S1",
        "T",
        "T1",
        "W_base",
        "W_gnd",
        "r_tip"
      ],
      "missing_input_and_safety_boundary": "r_tip strictly null (UNKNOWN / OMITTED IN PATENT); zero machining tolerances or CAD/STEP fabrication drawings.",
      "recorded_scope_summary": "Patent/figure reference, nominal SI dimensions, derived relations (S1, T, M), blade count (num_blades), explicit tolerance omissions, and uncertain/omitted geometry."
    },
    {
      "category_id": "electrode_assembly",
      "category_label": "Electrode assembly",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-POL"
      ],
      "linked_symbols": [
        "N",
        "P",
        "Q",
        "T1",
        "T2",
        "W_base",
        "W_gnd",
        "r_tip"
      ],
      "missing_input_and_safety_boundary": "Copper-tape thickness T2 flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); no assembly sequence or fabrication recipe.",
      "recorded_scope_summary": "Conductor roles (proximal tips 100a, distal base 101a, ground 102a), embodiment blade count (9 in FIG. 21; 1 in FIGS. 4-8), and unspecified finish, mounts, and connections."
    },
    {
      "category_id": "dielectric",
      "category_label": "Dielectric",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-POL"
      ],
      "linked_symbols": [
        "epsilon_r",
        "tan_delta"
      ],
      "missing_input_and_safety_boundary": "tan_delta strictly null; epsilon_r flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); zero epoxy mixing, potting, or curing instructions.",
      "recorded_scope_summary": "Cited potting medium ('high voltage epoxy' in FIG. 21; vacuum schematic in FIGS. 4-8), external permittivity estimate (epsilon_r), and omitted loss tangent, conductivity, and breakdown properties."
    },
    {
      "category_id": "electrical_input",
      "category_label": "Electrical input",
      "linked_control_ids": [
        "NC-ISO",
        "NC-POL"
      ],
      "linked_symbols": [
        "V",
        "wiring_geometry"
      ],
      "missing_input_and_safety_boundary": "Patent nominal +25 kV is PUBLISHED HYPOTHESIS claim, not calibrated test telemetry; zero HV supply hookup or energization procedures.",
      "recorded_scope_summary": "Cited nominal DC test potential (V = 25000 V; supply up to +40 kVDC) and omitted ripple, ramp rate, polarity dwell, and leakage current limits."
    },
    {
      "category_id": "environment",
      "category_label": "Environment",
      "linked_control_ids": [
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "U"
      ],
      "missing_input_and_safety_boundary": "D_enclosure strictly null (UNKNOWN / OMITTED IN PATENT; 0.025 m modeling surrogate strictly segregated); U flagged MODELING_ASSUMPTION; zero vacuum-chamber fabrication plans.",
      "recorded_scope_summary": "Atmospheric air versus high-vacuum regime distinction, grounded conductive ITO/chamber walls, clearances, and ground paths."
    },
    {
      "category_id": "instrumentation",
      "category_label": "Instrumentation",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [],
      "missing_input_and_safety_boundary": "Peer-reviewed literature benchmarks tagged EXPERIMENTAL MEASUREMENT; apparatus-specific calibration remains PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED.",
      "recorded_scope_summary": "Required observable types (balance force µN, leakage current µA, pressure Torr/Pa, temperature), combined uncertainty ± sigma_F requirement, and peer-reviewed benchmark (Tajmar & Schreiber 2020 ±0.3 mg ≈ ±3 µN under studied configurations)."
    },
    {
      "category_id": "confounders",
      "category_label": "Confounders",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "r_tip",
        "tan_delta",
        "wiring_geometry"
      ],
      "missing_input_and_safety_boundary": "Preserves non-unique inference qualification on every control and frozen V2 §5 NC-WALL caveats (§4.1-§4.2).",
      "recorded_scope_summary": "All four competing ordinary mechanisms (H2-ION, H2-WIRE, H2-WALL, H2-DRIFT) mapped to all six null controls (NC-VAC through NC-ISO)."
    },
    {
      "category_id": "evidence_grade",
      "category_label": "Evidence grade",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "M",
        "N",
        "O",
        "P",
        "Q",
        "S",
        "S1",
        "T",
        "T1",
        "T2",
        "U",
        "V",
        "W_base",
        "W_gnd",
        "epsilon_r",
        "r_tip",
        "tan_delta",
        "wiring_geometry"
      ],
      "missing_input_and_safety_boundary": "Distinguishes established models, patent hypotheses, external estimates/assumptions, literature measurements, omitted unknowns, and unexecuted future observations.",
      "recorded_scope_summary": "Canonical 5-category Scientific Charter epistemic labels, 5-category parameter provenance taxonomy, and qualitative fail-closed governance statuses."
    },
    {
      "category_id": "safety",
      "category_label": "Safety",
      "linked_control_ids": [
        "NC-ISO",
        "NC-POL",
        "NC-VAC"
      ],
      "linked_symbols": [
        "V",
        "wiring_geometry"
      ],
      "missing_input_and_safety_boundary": "Explicitly requires independent qualified HV, electrical, mechanical, and institutional laboratory safety review; zero safety certification claims.",
      "recorded_scope_summary": "Mandatory non-removable high-voltage and experimental-laboratory safety review disclaimer across all views and exports."
    }
  ],
  "projection_payload_sha256": "9d0857d5c8386c4e9b85d4207f6b0805b98a80cc2dab7560c41631e64d7d30c4",
  "research_readiness_checklist": [
    {
      "blocks_experimental_interpretation": false,
      "charter_category": "ESTABLISHED MODEL",
      "evidence_realm": "THEORETICAL_PREDICTION_ESTABLISHED_MODEL",
      "item_id": "RR-01",
      "linked_control_ids": [
        "NC-POL",
        "NC-WALL"
      ],
      "linked_symbols": [
        "V"
      ],
      "readiness_status": "REFERENCE_ONLY_NOT_DUT_MEASUREMENT",
      "summary": "Accepted P0/P1 Maxwell stress accounting establishes closed-system momentum conservation (1D N and 2D N/m benchmarks strictly segregated from 3D apparatus).",
      "title": "Conventional Electrostatics Conservation Law (H0)"
    },
    {
      "blocks_experimental_interpretation": true,
      "charter_category": "UNVERIFIED NUMERICAL OUTPUT",
      "evidence_realm": "SCOPED_NUMERICAL_BASELINE_UNRESOLVED",
      "item_id": "RR-02",
      "linked_control_ids": [
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "U",
        "W_base",
        "epsilon_r"
      ],
      "readiness_status": "BLOCKED_BY_UNRESOLVED_COMPUTATIONAL_UNCERTAINTY",
      "summary": "Merged P2 R18 computational baseline remains NOT RESOLVED with null combined RSS/linear uncertainty totals; computational outputs are excluded from Explorer V3.",
      "title": "Scoped P2 Computational Resolution Status"
    },
    {
      "blocks_experimental_interpretation": true,
      "charter_category": "PUBLISHED HYPOTHESIS",
      "evidence_realm": "PUBLISHED_PATENT_HYPOTHESIS",
      "item_id": "RR-03",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-POL"
      ],
      "linked_symbols": [
        "M",
        "N",
        "P",
        "Q",
        "S",
        "S1",
        "T",
        "T1",
        "V",
        "W_gnd"
      ],
      "readiness_status": "REQUIRED_BEFORE_ANY_PHYSICAL_TESTING",
      "summary": "US11511891B2 Eqs. (4) and (11) carry unresolved proof obligations (docs/EXODUS_MODEL_CONTRACT.md); patent grant is not experimental validation.",
      "title": "Published Patent Proposition & Contested Derivations (H1)"
    },
    {
      "blocks_experimental_interpretation": false,
      "charter_category": "EXPERIMENTAL MEASUREMENT",
      "evidence_realm": "PEER_REVIEWED_LITERATURE_MEASUREMENT",
      "item_id": "RR-04",
      "linked_control_ids": [
        "NC-VAC"
      ],
      "linked_symbols": [],
      "readiness_status": "REFERENCE_ONLY_NOT_DUT_MEASUREMENT",
      "summary": "Tajmar & Schreiber (2020, J. Electrostat. 107, 103477) reports null force bounds down to ±0.3 mg ≈ ±3 µN under studied high-vacuum configurations; not a measurement of the cited Exodus article.",
      "title": "Peer-Reviewed Laboratory Null Benchmark"
    },
    {
      "blocks_experimental_interpretation": true,
      "charter_category": "WHAT-IF PARAMETER",
      "evidence_realm": "UNKNOWN_OMITTED_PARAMETER",
      "item_id": "RR-05",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "r_tip",
        "tan_delta",
        "wiring_geometry"
      ],
      "readiness_status": "BLOCKED_BY_OMITTED_PHYSICAL_PARAMETERS",
      "summary": "r_tip, tan_delta, D_enclosure, and wiring_geometry are omitted in US11511891B2 (planner_value_si = null), blocking any closed physical specification or confounder bound.",
      "title": "Four Patent-Omitted Physical Parameters"
    },
    {
      "blocks_experimental_interpretation": true,
      "charter_category": "UNVERIFIED NUMERICAL OUTPUT",
      "evidence_realm": "PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED",
      "item_id": "RR-06",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "r_tip",
        "tan_delta",
        "wiring_geometry"
      ],
      "readiness_status": "NOT_AUTHORIZED_PROVISIONAL_PLAN_ONLY",
      "summary": "All six null controls (NC-VAC through NC-ISO) with combined uncertainty ± sigma_F and independent HV/laboratory safety review remain unexecuted and unauthorized.",
      "title": "Proposed Discriminating Null-Control Campaign (Unexecuted)"
    }
  ],
  "schema_version": "v3.0",
  "source_provenance": {
    "computational_outputs_ingested": false,
    "frozen_kernel_blobs": {
      "docs/V1_SOLVER_INTEGRATION_SPEC.md": "3ccf8ae0e8caa4d367d93eddd173dda98a13f00a",
      "docs/V2_FORCE_STORY_SPEC.md": "7d4b66be574b937f3750d135f351d3b1e6e3f142",
      "electrostatics_baseline.py": "97f65dfa25db7730323edd5e52c98b17371fdeaa",
      "electrostatics_numerics.py": "a29f1f3a55946f33760179677dd3dbeb6a2ebde2"
    },
    "p2_r18_documentary_citation": {
      "canonical_payload_sha256": "e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e",
      "evidence_path": "docs/evidence/p2_r18_full_article_evidence.json",
      "raw_file_sha256": "993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571",
      "review_url": "https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6265903736"
    },
    "patent_geometry_source_blob_sha1": "18ae4dc40c59dbaaa6a985c6260f9435daa4e272",
    "patent_geometry_source_path": "exodus_patent_geometry.py",
    "repository": "aguacatero/scalar-wave-viz",
    "source_commit_sha": "1111111111111111111111111111111111111111",
    "v3_spec_blob_sha1": "2222222222222222222222222222222222222222",
    "v3_spec_path": "docs/V3_TEST_ARTICLE_PLANNER_SPEC.md"
  }
}
````
<!-- END_NORMATIVE_FIXTURE: G-FULL-FIG21-ASSET -->

#### 6.5.2 `G-FULL-FIGS48-ASSET` — Complete `V3PlannerAsset` (`FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`, `num_blades=1`)

- **Preimage:** `48304` UTF-8 bytes — SHA-256 `4d9973ca1f09ffe225680a79af8e6b88777f81ef09b670e62b7084d857afbd1d`
- **Full Serialized Payload:** `48403` UTF-8 bytes — SHA-256 `55837585f1a84a3599f87382946ab6766691fa697bb71813845060d1e699aa96`

<!-- BEGIN_NORMATIVE_FIXTURE: G-FULL-FIGS48-ASSET -->
````json
{
  "asset_kind": "V3_PLANNER_CANONICAL_ASSET",
  "embodiment_id": "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC",
  "epistemic_classifications": {
    "charter_categories": [
      "ESTABLISHED MODEL",
      "EXPERIMENTAL MEASUREMENT",
      "PUBLISHED HYPOTHESIS",
      "UNVERIFIED NUMERICAL OUTPUT",
      "WHAT-IF PARAMETER"
    ],
    "chatgpt_review_is_not_independent_solver_execution": true,
    "computational_acceptance_is_not_experimental_validation": true,
    "p3_scalar_and_nuclear_hypotheses_excluded": true,
    "provenance_categories": [
      "DERIVED_FROM_PATENT",
      "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
      "MODELING_ASSUMPTION",
      "PATENT_EXPLICIT_VALUE",
      "PATENT_OMITTED_UNKNOWN"
    ],
    "whole_body_propulsion_not_established": true
  },
  "governance_and_scientific_disclosures": {
    "combined_uncertainty_rss_n": null,
    "conservative_uncertainty_linear_n": null,
    "contested_derivation_proof_obligations": [
      {
        "audit_summary": "Stationary action (delta integral L dt = 0) yields dynamical equations of motion along time trajectories; it does not establish pointwise spatial energy invariance d(U_t) = 0 across configuration displacements and omits power-supply electrical work (dW = V dQ) and structural reaction forces.",
        "disposition": "CONTESTED_DERIVATION_PROOF_OBLIGATION",
        "equation_ref": "US11511891B2_EQ_4",
        "source_contract": "docs/EXODUS_MODEL_CONTRACT.md"
      },
      {
        "audit_summary": "Claimed force F = epsilon_0 (E_2^2 A_2 - E_1^2 A_1) omits the standard Maxwell stress factor of 1/2 in T_n = (1/2) epsilon_0 E_n^2 and evaluates only two opposed electrode faces while omitting lateral/rear surfaces, feedthroughs, solid dielectric polarization stress, structural mount reactions, and return flux to external grounded boundaries.",
        "disposition": "PUBLISHED_HYPOTHESIS",
        "equation_ref": "US11511891B2_EQ_11",
        "source_contract": "docs/EXODUS_MODEL_CONTRACT.md"
      }
    ],
    "covariance_exception_enabled": false,
    "eq4_eq11_proof_obligations_preserved": true,
    "explorer_p2_computational_integration_status": "NOT_AUTHORIZED",
    "p2_computational_resolution_code": "NOT_RESOLVED",
    "p2_computational_resolution_display": "P2 Computational Resolution: NOT RESOLVED",
    "physical_propulsion_validation_established": false,
    "qualification_mode": "PRODUCTION_STRICT_REGISTRY_CERTIFICATION",
    "v2_ui_3d_exodus_literal_preserved": "PENDING_SCIENTIFIC_ACCEPTANCE",
    "whole_body_thrust_code": "NOT_MEASURED_NOT_ESTABLISHED",
    "whole_body_thrust_display": "WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED"
  },
  "mandatory_safety_and_non_construction_disclaimer": "PROVISIONAL RESEARCH PLAN ONLY — NOT A MANUFACTURING SPECIFICATION, FABRICATION DRAWING, OPERATIONAL HIGH-VOLTAGE PROCEDURE, OR SAFETY CERTIFICATION. High-voltage electrostatic apparatuses (e.g., 25–40 kVDC) present severe lethal shock, arc-flash, stored-energy capacitor discharge, X-ray/corona ozone, and dielectric-breakdown hazards. Any future physical laboratory evaluation requires independent qualified electrical-engineering, mechanical, and institutional laboratory/high-voltage safety review and approval. P2 computational resolution remains NOT RESOLVED, and whole-body thrust is NOT MEASURED / NOT ESTABLISHED.",
  "null_control_requirements": [
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-VAC",
      "control_name": "Vacuum Pressure Sweep",
      "h0_prediction": "F_propellantless = 0 µN; atmospheric corona/ion-wind artifacts vanish as gas density drops ~7.9 orders of magnitude from 760 Torr to < 1e-5 Torr; residual wall or lead forces persist if unshielded.",
      "h1_prediction": "Purported vacuum electrostatic effect should persist at < 1e-5 Torr (exact pressure dependence is not derived in US11511891B2).",
      "h2_confounder_signature": "Corona ion wind (H2-ION, strictly atmospheric collisional regime only; never extrapolated into vacuum via mu ~ 1/P) and air convection collapse sharply below Paschen/rarefied transition; transient outgassing jets may spike during pumpdown (H2-DRIFT).",
      "linked_missing_parameters": [
        "r_tip",
        "tan_delta"
      ],
      "non_unique_inference_qualification": "Signal collapse from 760 Torr to < 1e-5 Torr is consistent with, not uniquely diagnostic of, atmospheric ion wind (H2-ION) and gas convection; persistence in high vacuum does not eliminate chamber image charges (H2-WALL), HV cable forces (H2-WIRE), thermal radiation recoil, or outgassing bursts (H2-DRIFT).",
      "observable_and_units": "Balance force F_x(P) ± sigma_F (µN), leakage current I(P) (µA), pressure P (Torr / Pa)",
      "pre_test_evidence_requirement": "Calibrated pressure gauge trace, simultaneous HV leakage current log I(P), and stabilized baseline drift characterization in vacuum.",
      "primary_confounders": [
        "H2-DRIFT",
        "H2-ION"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Any residual vacuum signal or pressure-sweep delta must exceed full combined experimental measurement uncertainty ± sigma_F after pumpdown outgassing stabilization.",
      "unresolved_question": "Does any statistically significant force persist below 1e-5 Torr once gas collisions are suppressed and leakage current is bounded?"
    },
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-POL",
      "control_name": "Voltage Polarity Inversion",
      "h0_prediction": "Pure Maxwell electrostatic traction is strictly even in voltage (F ~ V^2, Delta_F = 0 µN); 0 V baseline yields 0 µN.",
      "h1_prediction": "US11511891B2 Eq. (11) scales with E^2 ~ V^2 (even in V, Delta_F = 0 µN); polarity-odd net shifts contradict pure E^2 scaling.",
      "h2_confounder_signature": "Unipolar corona onset asymmetry (H2-ION), trapped dielectric space charge (H2-DRIFT), and DC Lorentz wire force F ~ I x B (H2-WIRE) shift magnitude or sign under polarity inversion.",
      "linked_missing_parameters": [
        "r_tip",
        "tan_delta"
      ],
      "non_unique_inference_qualification": "Polarity-odd shifts are consistent with, not uniquely diagnostic of, asymmetric corona onset (H2-ION), DC wire Lorentz force (H2-WIRE), or trapped dielectric charge (H2-DRIFT); polarity-even scaling (F ~ V^2) is shared by conventional H0 wall/lead attraction and H1, so evenness alone is never uniquely diagnostic of H1.",
      "observable_and_units": "Polarity asymmetry Delta_F = F(+V) - F(-V) ± sigma_DeltaF (µN), 0 V null, F(V) vs V^2 fit",
      "pre_test_evidence_requirement": "Symmetric bipolar HV calibration log, dielectric discharge relaxation schedule, and 0 V zero-drift baseline runs.",
      "primary_confounders": [
        "H2-DRIFT",
        "H2-ION",
        "H2-WIRE"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-ISO",
        "NC-VAC",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Requires matched |+V| = |-V| supply stability, full dielectric discharge rest periods, and statistical significance exceeding combined uncertainty ± sigma_DeltaF.",
      "unresolved_question": "Is any observed force strictly even in V with zero trapped-charge hysteresis across alternating polarity cycles?"
    },
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-FLIP",
      "control_name": "180° Physical Orientation Flip",
      "h0_prediction": "Zero true device-fixed thrust (F_device = 0 µN); lab-fixed environmental drifts remain invariant under DUT reversal.",
      "h1_prediction": "Genuine device-fixed force must invert cleanly in lab coordinates: F_lab(180°) = -F_lab(0°).",
      "h2_confounder_signature": "Thermal room gradients, floor tilt, pump vibration, and fixed feedthrough drag do not invert cleanly; off-center wall asymmetry changes if DUT position shifts.",
      "linked_missing_parameters": [
        "D_enclosure",
        "wiring_geometry"
      ],
      "non_unique_inference_qualification": "Clean sign inversion F_lab(180°) = -F_lab(0°) is a necessary but not sufficient condition for a device-fixed force; off-center wall asymmetry (H2-WALL), device-attached cable stiffness (H2-WIRE), or directional thermal outgassing (H2-DRIFT) can rotate partially or fully with the test article, so NC-FLIP alone is not uniquely diagnostic.",
      "observable_and_units": "Lab-frame force F_lab(0°) vs F_lab(180°) ± sigma_F (µN)",
      "pre_test_evidence_requirement": "Verified symmetric mounting fixture preserving center-of-mass and wall clearances at both 0° and 180° orientations.",
      "primary_confounders": [
        "H2-DRIFT",
        "H2-WALL"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-ISO",
        "NC-VAC",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Requires identical center-of-mass, cable routing, and wall clearances before and after 180° rotation, evaluated against combined uncertainty ± sigma_F.",
      "unresolved_question": "Does any candidate force invert cleanly in lab coordinates without shifting chamber-wall or cable geometry?"
    },
    {
      "case_specific_2d_model_caveat": "Qualification-preserving synthesis anchored to frozen V2 §5 (L170) and V2 DOM gate (tests/test_v2_browser_smoke.py L1144, L1709-1711): any modeled 2D N/m wall-clearance trend (including the separate accepted P1/V2 2D asymmetric_hv_80mm_bench n = 101 benchmark) is a case-specific 2D numerical trend, NOT a universal monotonicity theorem across arbitrary 3D geometries, does NOT establish universal monotonicity, and is NEVER equated with 3D µN balance measurements.",
      "control_id": "NC-WALL",
      "control_name": "Chamber Wall Clearance Sweep",
      "h0_prediction": "In the distant-wall limit (d_wall -> infinity), external electrostatic wall coupling vanishes (F_wall -> 0 µN). Separate 2D P1 benchmark analogue is strictly case-specific and never equated to 3D µN balance measurements.",
      "h1_prediction": "Internal-only claimed thrust should remain invariant within combined experimental uncertainty ± sigma_F once grounded walls are far enough away that external field coupling is negligible.",
      "h2_confounder_signature": "Qualification-preserving synthesis of frozen V2 §5 (L170) & explorer/v2_force_story_data.js (L2165): a measured reduction in µN balance force as grounded chamber walls move farther away — after controlling radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and cable routing and exceeding combined measurement uncertainty ± sigma_F — is consistent with, not uniquely diagnostic of, Boundary A <-> B capacitive image-charge coupling.",
      "linked_missing_parameters": [
        "D_enclosure"
      ],
      "non_unique_inference_qualification": "Moving grounded walls can simultaneously alter radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and feedthrough geometry; observed force reduction is consistent with, not uniquely diagnostic of, H2-WALL image-charge coupling and must be combined with NC-DUMMY and NC-ISO and full uncertainty propagation before attributing the mechanism.",
      "observable_and_units": "Measured balance force F_x(d_wall) ± sigma_F (µN) vs grounded enclosure clearance d_wall (m) (strictly separate from 2D N/m benchmark analogue)",
      "pre_test_evidence_requirement": "Calibrated enclosure-clearance metrology, simultaneous thermal/pumping/magnetic shielding controls, and companion NC-DUMMY and NC-ISO measurements.",
      "primary_confounders": [
        "H2-WALL"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-VAC"
      ],
      "uncertainty_requirement": "Any wall-clearance force dependence must exceed full combined experimental measurement uncertainty ± sigma_F with thermal view factors, pumping conductance, stray magnetic shielding, and cable routing controlled.",
      "unresolved_question": "Does observed force vary with grounded-enclosure clearance beyond ± sigma_F once thermal, pumping, magnetic, and routing confounders are controlled?"
    },
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-DUMMY",
      "control_name": "Symmetrical Zero-Asymmetry Dummy Load Control",
      "h0_prediction": "Both symmetric dummy and isolated asymmetric DUT produce zero propellantless thrust; any shared residual reflects common thermal, wire, or EMI systematics.",
      "h1_prediction": "Symmetric dummy has E_1^2 A_1 = E_2^2 A_2 -> F_H1_dummy = 0 µN, whereas asymmetric DUT should depart above combined uncertainty ± sigma_DeltaF.",
      "h2_confounder_signature": "Nonzero force on a symmetric dummy exposes Joule heating, thermal convection/outgassing, HV lead pull, or balance EMI pickup (H2-DRIFT / H2-WIRE).",
      "linked_missing_parameters": [
        "tan_delta",
        "wiring_geometry"
      ],
      "non_unique_inference_qualification": "Nonzero force on a symmetric dummy is consistent with, not uniquely diagnostic of, shared thermal, wire, or EMI artifacts; conversely, F_asym != F_dummy can still arise from geometry-dependent wall coupling (H2-WALL) or sharp-tip corona (H2-ION), so NC-DUMMY alone is not uniquely diagnostic of H1.",
      "observable_and_units": "Differential force F_asym - F_dummy ± sigma_DeltaF (µN) at matched mass, voltage, power dissipation, and capacitance",
      "pre_test_evidence_requirement": "Calibrated mass, capacitance, thermal-dissipation, and surface-area parity between asymmetric DUT and symmetric dummy article.",
      "primary_confounders": [
        "H2-DRIFT",
        "H2-WIRE"
      ],
      "required_co_controls": [
        "NC-FLIP",
        "NC-ISO",
        "NC-VAC",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Dummy must match spatial heat dissipation, total HV capacitance, and surface area; differential F_asym - F_dummy must exceed combined uncertainty ± sigma_DeltaF.",
      "unresolved_question": "Does any asymmetric DUT signal exceed a thermally and electrically matched symmetric dummy control beyond ± sigma_DeltaF?"
    },
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-ISO",
      "control_name": "Self-Contained Battery & Wireless Telemetry Isolation",
      "h0_prediction": "Eliminates external wire Lorentz/electrostatic forces crossing Boundary A; isolated DUT net force equals remaining chamber, radiation, or outgassing coupling only.",
      "h1_prediction": "True propellantless thrust must persist without external HV or power leads crossing Boundary A.",
      "h2_confounder_signature": "Force disappearance when external HV feedthroughs are removed exposes lead-wire Lorentz, electrostatic, or mechanical stiffness artifacts (H2-WIRE).",
      "linked_missing_parameters": [
        "wiring_geometry"
      ],
      "non_unique_inference_qualification": "Force disappearance upon lead removal is consistent with, not uniquely diagnostic of, H2-WIRE feedthrough artifacts; persistence under self-contained battery/wireless isolation does not eliminate chamber-wall image coupling (H2-WALL), thermal radiation, or on-board battery thermal drift (H2-DRIFT), so NC-ISO alone is not uniquely diagnostic.",
      "observable_and_units": "Isolated balance force F_isolated ± sigma_F (µN) with zero external HV/power leads crossing Boundary A",
      "pre_test_evidence_requirement": "Optical/RF telemetry link verification, on-board thermal monitoring, and recalibrated balance sensitivity under added mass.",
      "primary_confounders": [
        "H2-WIRE"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-VAC",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Must account for added on-board mass (reduced balance sensitivity), internal battery heat dissipation, and full combined uncertainty ± sigma_F.",
      "unresolved_question": "Does any candidate signal survive complete removal of external HV/power leads crossing Boundary A beyond ± sigma_F?"
    }
  ],
  "num_blades": 1,
  "overall_readiness_status": "NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION",
  "parameters": [
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "25000 V (+25 kVDC patent nominal; supply up to +40 kVDC)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Nominal test voltage is +25 kVDC; power supply capability up to +40 kVDC.",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 25000,
      "modeling_surrogate_disclosure": null,
      "name": "Applied voltage difference Delta_V",
      "override_context": null,
      "patent_nominal_si": 25000,
      "planner_categories": [
        "electrical_input",
        "evidence_grade",
        "safety"
      ],
      "planner_value_si": 25000,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "Col. 14 / FIGS. 21-22 ('up to +40 kVDC', '+25 kV' test)",
      "source_reference_nominal_si": 25000,
      "symbol": "V",
      "units": "V"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "6.35 mm (0.25 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade height 0.25 in (6.35 mm).",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.00635,
      "modeling_surrogate_disclosure": null,
      "name": "Blade height (protrusion from distal base to proximal tip 100a)",
      "override_context": null,
      "patent_nominal_si": 0.00635,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00635,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('each blade being substantially 0.25 inches in height')",
      "source_reference_nominal_si": 0.00635,
      "symbol": "P",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "6.35 mm (0.25 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade spacing 0.25 in (6.35 mm) in multi-blade embodiment.",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.00635,
      "modeling_surrogate_disclosure": null,
      "name": "Blade pitch / inter-blade spacing",
      "override_context": null,
      "patent_nominal_si": 0.00635,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00635,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('spaced 0.25 inches apart')",
      "source_reference_nominal_si": 0.00635,
      "symbol": "N",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "1.27 mm (0.05 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade conductive thickness 0.05 in (1.27 mm).",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.00127,
      "modeling_surrogate_disclosure": null,
      "name": "Blade thickness / first electrode thickness",
      "override_context": null,
      "patent_nominal_si": 0.00127,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00127,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('The 0.05 inch thick blades 100')",
      "source_reference_nominal_si": 0.00127,
      "symbol": "T1",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "101.6 mm (4.0 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade length 4.0 in (101.6 mm).",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.1016,
      "modeling_surrogate_disclosure": null,
      "name": "Blade length along z (extrusion dimension Lz)",
      "override_context": null,
      "patent_nominal_si": 0.1016,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.1016,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('each blade being substantially four inches in length')",
      "source_reference_nominal_si": 0.1016,
      "symbol": "Q",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "6.35 mm (0.25 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Minimum inter-electrode gap 0.25 in (6.35 mm).",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.00635,
      "modeling_surrogate_disclosure": null,
      "name": "Inter-electrode gap spacing (proximal 100a to ground 102a)",
      "override_context": null,
      "patent_nominal_si": 0.00635,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00635,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('gap between surfaces 100a and 102a was 0.25 inches')",
      "source_reference_nominal_si": 0.00635,
      "symbol": "S",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "12.7 mm (0.50 in derived S + P)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Derived sum of gap S (0.25 in) and blade height P (0.25 in) = 0.50 in (12.7 mm).",
      "missing_info_status": "DERIVED_FROM_PATENT_NOMINALS",
      "model_consumed_si": 0.0127,
      "modeling_surrogate_disclosure": null,
      "name": "Distal separation distance (distal base front to ground 102a)",
      "override_context": null,
      "patent_nominal_si": 0.0127,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.0127,
      "provenance_category": "DERIVED_FROM_PATENT",
      "source_citation": "FIGS. 2, 3, 5, 21 (Derived relation S1 = S + P = 0.50 inches)",
      "source_reference_nominal_si": 0.0127,
      "symbol": "S1",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "13.97 mm (0.55 in derived S1 + T1)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Derived core depth S + P + T1 = 0.55 in (13.97 mm).",
      "missing_info_status": "DERIVED_FROM_PATENT_NOMINALS",
      "model_consumed_si": 0.01397,
      "modeling_surrogate_disclosure": null,
      "name": "Total electrode assembly core depth along x",
      "override_context": null,
      "patent_nominal_si": 0.01397,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.01397,
      "provenance_category": "DERIVED_FROM_PATENT",
      "source_citation": "FIGS. 2, 3, 5 (Derived relation T = S1 + T1 = 0.55 inches)",
      "source_reference_nominal_si": 0.01397,
      "symbol": "T",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "0.25 mm (external copper-tape thickness estimate)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Copper tape thickness not quantified in patent text; external engineering estimate 0.25 mm.",
      "missing_info_status": "UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE",
      "model_consumed_si": 0.00025,
      "modeling_surrogate_disclosure": null,
      "name": "Second electrode (ground plane) thickness",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade"
      ],
      "planner_value_si": 0.00025,
      "provenance_category": "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
      "source_citation": "FIG. 21 ('copper tape that only covered the electrode area')",
      "source_reference_nominal_si": 0.00025,
      "symbol": "T2",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "1.27 mm (derived M = T1, untapered rectangular assumption)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "For rectangular blade profile without taper, proximal tip width M equals T1 = 1.27 mm.",
      "missing_info_status": "DERIVED_ASSUMES_UNTAPERED_PROFILE",
      "model_consumed_si": 0.00127,
      "modeling_surrogate_disclosure": null,
      "name": "Width of proximal electrode tip 100a",
      "override_context": null,
      "patent_nominal_si": 0.00127,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00127,
      "provenance_category": "DERIVED_FROM_PATENT",
      "source_citation": "FIGS. 2, 3, 5 (Derived from rectangular blade thickness M = T1)",
      "source_reference_nominal_si": 0.00127,
      "symbol": "M",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "0 m (centered baseline modeling assumption)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Lateral electrode offset/overlap between 100a and 102a edges; symmetric centered alignment assumed in baseline (O = 0.0 m). Distinct from ground plane width W_gnd = 2.0 in.",
      "missing_info_status": "MODELING_ASSUMPTION_UNBOUNDED",
      "model_consumed_si": 0,
      "modeling_surrogate_disclosure": null,
      "name": "Lateral electrode offset / overlap",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0,
      "provenance_category": "MODELING_ASSUMPTION",
      "source_citation": "FIGS. 2, 3, 5 (Symbol O: lateral offset between electrode edges)",
      "source_reference_nominal_si": 0,
      "symbol": "O",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "50.8 mm (2.0 in initial copper tape patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Second electrode 102a width 2.0 inches (50.8 mm) initial copper tape in FIG. 21 (tested up to 3.0 in). Distinct from electrode offset O.",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.0508,
      "modeling_surrogate_disclosure": null,
      "name": "Ground plane (second electrode 102a) lateral width",
      "override_context": null,
      "patent_nominal_si": 0.0508,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.0508,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "Col. 14 / FIG. 21 ('two inches wide copper tape')",
      "source_reference_nominal_si": 0.0508,
      "symbol": "W_gnd",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "25 mm (enclosure clearance modeling assumption)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Clearance from electrodes to outer grounded shield box; modeled at 25 mm (and swept in sensitivity studies).",
      "missing_info_status": "MODELING_ASSUMPTION_UNBOUNDED",
      "model_consumed_si": 0.025,
      "modeling_surrogate_disclosure": null,
      "name": "Dielectric extent / enclosure clearance margin",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "environment",
        "evidence_grade"
      ],
      "planner_value_si": 0.025,
      "provenance_category": "MODELING_ASSUMPTION",
      "source_citation": "FIGS. 2, 3, 5, 21 (Symbol U margin)",
      "source_reference_nominal_si": 0.025,
      "symbol": "U",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "30 mm (single-stage FIGS. 4-8 schematic modeling assumption)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "30 mm width assumed for single-blade FIGS. 4-8 schematic; 57.15 mm (2.25 in) for 9-blade FIG. 21 article.",
      "missing_info_status": "MODELING_ASSUMPTION_UNBOUNDED",
      "model_consumed_si": 0.03,
      "modeling_surrogate_disclosure": null,
      "name": "Base plate lateral width (distal electrode 101a width)",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.03,
      "provenance_category": "MODELING_ASSUMPTION",
      "source_citation": "FIGS. 4-8 single-stage schematic / FIG. 21 9-blade span",
      "source_reference_nominal_si": 0.03,
      "symbol": "W_base",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "1 (vacuum schematic baseline override)",
      "is_override_from_source_reference_nominal": true,
      "known_limitations": "Specific epoxy formulation omitted in patent; generic high-voltage potting epoxy is ~3.5-4.5 (1.0 in vacuum schematic).",
      "missing_info_status": "UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE",
      "model_consumed_si": 1,
      "modeling_surrogate_disclosure": null,
      "name": "Dielectric material relative permittivity",
      "override_context": {
        "consumed_value_si": 1,
        "embodiment_id": "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC",
        "override_reason": "Single-stage FIGS. 4-8 schematic uses vacuum baseline (1) overriding FIG. 21 epoxy estimate (3.8)",
        "source_reference_nominal_si": 3.8
      },
      "patent_nominal_si": null,
      "planner_categories": [
        "dielectric",
        "evidence_grade"
      ],
      "planner_value_si": 1,
      "provenance_category": "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
      "source_citation": "Col. 14 / FIG. 21 ('filled with high voltage epoxy dielectric')",
      "source_reference_nominal_si": 3.8,
      "symbol": "epsilon_r",
      "units": "dimensionless"
    },
    {
      "blocks_physical_specification": true,
      "charter_categories": [
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER"
      ],
      "display_value": "UNKNOWN / OMITTED IN PATENT",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade tip sharpness / curvature radius omitted in patent; modeled as rectangular grid cells.",
      "missing_info_status": "OMITTED_IN_PATENT_UNKNOWN",
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": null,
      "name": "Blade tip edge fillet radius",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "confounders",
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_citation": "Not specified in patent text (omitted)",
      "source_reference_nominal_si": null,
      "symbol": "r_tip",
      "units": "m"
    },
    {
      "blocks_physical_specification": true,
      "charter_categories": [
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER"
      ],
      "display_value": "UNKNOWN / OMITTED IN PATENT",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Dielectric loss factor and volume/surface conductivity omitted in patent specification.",
      "missing_info_status": "OMITTED_IN_PATENT_UNKNOWN",
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": null,
      "name": "Dielectric loss tangent / bulk DC leakage conductivity",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "confounders",
        "dielectric",
        "evidence_grade"
      ],
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_citation": "Not specified in patent text (omitted)",
      "source_reference_nominal_si": null,
      "symbol": "tan_delta",
      "units": "dimensionless"
    },
    {
      "blocks_physical_specification": true,
      "charter_categories": [
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER"
      ],
      "display_value": "UNKNOWN / OMITTED IN PATENT",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Exact dimensions and clearances of ITO-coated PET box and plastic bag omitted in patent.",
      "missing_info_status": "OMITTED_IN_PATENT_UNKNOWN",
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": {
        "note": "Frozen exodus_patent_geometry.py assigns a 0.025 m default enclosure margin surrogate solely for domain construction; exact physical ITO-lined box dimensions and stand clearances are omitted in US11511891B2.",
        "surrogate_scope": "NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC",
        "surrogate_value_si": 0.025,
        "units": "m"
      },
      "name": "ITO-lined box dimensions and pendulum stand clearances",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "confounders",
        "environment",
        "evidence_grade"
      ],
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_citation": "FIG. 21 ('transparent box lined with ITO-coated PET film that was grounded')",
      "source_reference_nominal_si": null,
      "symbol": "D_enclosure",
      "units": "m"
    },
    {
      "blocks_physical_specification": true,
      "charter_categories": [
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER"
      ],
      "display_value": "UNKNOWN / OMITTED IN PATENT",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Lead wire diameter, stiffness, insulation, and routing omitted in patent.",
      "missing_info_status": "OMITTED_IN_PATENT_UNKNOWN",
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": null,
      "name": "High voltage lead wire routing and feedthroughs",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "confounders",
        "electrical_input",
        "evidence_grade",
        "safety"
      ],
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_citation": "FIG. 21 ('wire carrying V+ was connected... through the back of the device')",
      "source_reference_nominal_si": null,
      "symbol": "wiring_geometry",
      "units": "m"
    }
  ],
  "planner_categories": [
    {
      "category_id": "geometry",
      "category_label": "Geometry",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP"
      ],
      "linked_symbols": [
        "M",
        "N",
        "O",
        "P",
        "Q",
        "S",
        "S1",
        "T",
        "T1",
        "W_base",
        "W_gnd",
        "r_tip"
      ],
      "missing_input_and_safety_boundary": "r_tip strictly null (UNKNOWN / OMITTED IN PATENT); zero machining tolerances or CAD/STEP fabrication drawings.",
      "recorded_scope_summary": "Patent/figure reference, nominal SI dimensions, derived relations (S1, T, M), blade count (num_blades), explicit tolerance omissions, and uncertain/omitted geometry."
    },
    {
      "category_id": "electrode_assembly",
      "category_label": "Electrode assembly",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-POL"
      ],
      "linked_symbols": [
        "N",
        "P",
        "Q",
        "T1",
        "T2",
        "W_base",
        "W_gnd",
        "r_tip"
      ],
      "missing_input_and_safety_boundary": "Copper-tape thickness T2 flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); no assembly sequence or fabrication recipe.",
      "recorded_scope_summary": "Conductor roles (proximal tips 100a, distal base 101a, ground 102a), embodiment blade count (9 in FIG. 21; 1 in FIGS. 4-8), and unspecified finish, mounts, and connections."
    },
    {
      "category_id": "dielectric",
      "category_label": "Dielectric",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-POL"
      ],
      "linked_symbols": [
        "epsilon_r",
        "tan_delta"
      ],
      "missing_input_and_safety_boundary": "tan_delta strictly null; epsilon_r flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); zero epoxy mixing, potting, or curing instructions.",
      "recorded_scope_summary": "Cited potting medium ('high voltage epoxy' in FIG. 21; vacuum schematic in FIGS. 4-8), external permittivity estimate (epsilon_r), and omitted loss tangent, conductivity, and breakdown properties."
    },
    {
      "category_id": "electrical_input",
      "category_label": "Electrical input",
      "linked_control_ids": [
        "NC-ISO",
        "NC-POL"
      ],
      "linked_symbols": [
        "V",
        "wiring_geometry"
      ],
      "missing_input_and_safety_boundary": "Patent nominal +25 kV is PUBLISHED HYPOTHESIS claim, not calibrated test telemetry; zero HV supply hookup or energization procedures.",
      "recorded_scope_summary": "Cited nominal DC test potential (V = 25000 V; supply up to +40 kVDC) and omitted ripple, ramp rate, polarity dwell, and leakage current limits."
    },
    {
      "category_id": "environment",
      "category_label": "Environment",
      "linked_control_ids": [
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "U"
      ],
      "missing_input_and_safety_boundary": "D_enclosure strictly null (UNKNOWN / OMITTED IN PATENT; 0.025 m modeling surrogate strictly segregated); U flagged MODELING_ASSUMPTION; zero vacuum-chamber fabrication plans.",
      "recorded_scope_summary": "Atmospheric air versus high-vacuum regime distinction, grounded conductive ITO/chamber walls, clearances, and ground paths."
    },
    {
      "category_id": "instrumentation",
      "category_label": "Instrumentation",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [],
      "missing_input_and_safety_boundary": "Peer-reviewed literature benchmarks tagged EXPERIMENTAL MEASUREMENT; apparatus-specific calibration remains PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED.",
      "recorded_scope_summary": "Required observable types (balance force µN, leakage current µA, pressure Torr/Pa, temperature), combined uncertainty ± sigma_F requirement, and peer-reviewed benchmark (Tajmar & Schreiber 2020 ±0.3 mg ≈ ±3 µN under studied configurations)."
    },
    {
      "category_id": "confounders",
      "category_label": "Confounders",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "r_tip",
        "tan_delta",
        "wiring_geometry"
      ],
      "missing_input_and_safety_boundary": "Preserves non-unique inference qualification on every control and frozen V2 §5 NC-WALL caveats (§4.1-§4.2).",
      "recorded_scope_summary": "All four competing ordinary mechanisms (H2-ION, H2-WIRE, H2-WALL, H2-DRIFT) mapped to all six null controls (NC-VAC through NC-ISO)."
    },
    {
      "category_id": "evidence_grade",
      "category_label": "Evidence grade",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "M",
        "N",
        "O",
        "P",
        "Q",
        "S",
        "S1",
        "T",
        "T1",
        "T2",
        "U",
        "V",
        "W_base",
        "W_gnd",
        "epsilon_r",
        "r_tip",
        "tan_delta",
        "wiring_geometry"
      ],
      "missing_input_and_safety_boundary": "Distinguishes established models, patent hypotheses, external estimates/assumptions, literature measurements, omitted unknowns, and unexecuted future observations.",
      "recorded_scope_summary": "Canonical 5-category Scientific Charter epistemic labels, 5-category parameter provenance taxonomy, and qualitative fail-closed governance statuses."
    },
    {
      "category_id": "safety",
      "category_label": "Safety",
      "linked_control_ids": [
        "NC-ISO",
        "NC-POL",
        "NC-VAC"
      ],
      "linked_symbols": [
        "V",
        "wiring_geometry"
      ],
      "missing_input_and_safety_boundary": "Explicitly requires independent qualified HV, electrical, mechanical, and institutional laboratory safety review; zero safety certification claims.",
      "recorded_scope_summary": "Mandatory non-removable high-voltage and experimental-laboratory safety review disclaimer across all views and exports."
    }
  ],
  "projection_payload_sha256": "4d9973ca1f09ffe225680a79af8e6b88777f81ef09b670e62b7084d857afbd1d",
  "research_readiness_checklist": [
    {
      "blocks_experimental_interpretation": false,
      "charter_category": "ESTABLISHED MODEL",
      "evidence_realm": "THEORETICAL_PREDICTION_ESTABLISHED_MODEL",
      "item_id": "RR-01",
      "linked_control_ids": [
        "NC-POL",
        "NC-WALL"
      ],
      "linked_symbols": [
        "V"
      ],
      "readiness_status": "REFERENCE_ONLY_NOT_DUT_MEASUREMENT",
      "summary": "Accepted P0/P1 Maxwell stress accounting establishes closed-system momentum conservation (1D N and 2D N/m benchmarks strictly segregated from 3D apparatus).",
      "title": "Conventional Electrostatics Conservation Law (H0)"
    },
    {
      "blocks_experimental_interpretation": true,
      "charter_category": "UNVERIFIED NUMERICAL OUTPUT",
      "evidence_realm": "SCOPED_NUMERICAL_BASELINE_UNRESOLVED",
      "item_id": "RR-02",
      "linked_control_ids": [
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "U",
        "W_base",
        "epsilon_r"
      ],
      "readiness_status": "BLOCKED_BY_UNRESOLVED_COMPUTATIONAL_UNCERTAINTY",
      "summary": "Merged P2 R18 computational baseline remains NOT RESOLVED with null combined RSS/linear uncertainty totals; computational outputs are excluded from Explorer V3.",
      "title": "Scoped P2 Computational Resolution Status"
    },
    {
      "blocks_experimental_interpretation": true,
      "charter_category": "PUBLISHED HYPOTHESIS",
      "evidence_realm": "PUBLISHED_PATENT_HYPOTHESIS",
      "item_id": "RR-03",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-POL"
      ],
      "linked_symbols": [
        "M",
        "N",
        "P",
        "Q",
        "S",
        "S1",
        "T",
        "T1",
        "V",
        "W_gnd"
      ],
      "readiness_status": "REQUIRED_BEFORE_ANY_PHYSICAL_TESTING",
      "summary": "US11511891B2 Eqs. (4) and (11) carry unresolved proof obligations (docs/EXODUS_MODEL_CONTRACT.md); patent grant is not experimental validation.",
      "title": "Published Patent Proposition & Contested Derivations (H1)"
    },
    {
      "blocks_experimental_interpretation": false,
      "charter_category": "EXPERIMENTAL MEASUREMENT",
      "evidence_realm": "PEER_REVIEWED_LITERATURE_MEASUREMENT",
      "item_id": "RR-04",
      "linked_control_ids": [
        "NC-VAC"
      ],
      "linked_symbols": [],
      "readiness_status": "REFERENCE_ONLY_NOT_DUT_MEASUREMENT",
      "summary": "Tajmar & Schreiber (2020, J. Electrostat. 107, 103477) reports null force bounds down to ±0.3 mg ≈ ±3 µN under studied high-vacuum configurations; not a measurement of the cited Exodus article.",
      "title": "Peer-Reviewed Laboratory Null Benchmark"
    },
    {
      "blocks_experimental_interpretation": true,
      "charter_category": "WHAT-IF PARAMETER",
      "evidence_realm": "UNKNOWN_OMITTED_PARAMETER",
      "item_id": "RR-05",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "r_tip",
        "tan_delta",
        "wiring_geometry"
      ],
      "readiness_status": "BLOCKED_BY_OMITTED_PHYSICAL_PARAMETERS",
      "summary": "r_tip, tan_delta, D_enclosure, and wiring_geometry are omitted in US11511891B2 (planner_value_si = null), blocking any closed physical specification or confounder bound.",
      "title": "Four Patent-Omitted Physical Parameters"
    },
    {
      "blocks_experimental_interpretation": true,
      "charter_category": "UNVERIFIED NUMERICAL OUTPUT",
      "evidence_realm": "PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED",
      "item_id": "RR-06",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "r_tip",
        "tan_delta",
        "wiring_geometry"
      ],
      "readiness_status": "NOT_AUTHORIZED_PROVISIONAL_PLAN_ONLY",
      "summary": "All six null controls (NC-VAC through NC-ISO) with combined uncertainty ± sigma_F and independent HV/laboratory safety review remain unexecuted and unauthorized.",
      "title": "Proposed Discriminating Null-Control Campaign (Unexecuted)"
    }
  ],
  "schema_version": "v3.0",
  "source_provenance": {
    "computational_outputs_ingested": false,
    "frozen_kernel_blobs": {
      "docs/V1_SOLVER_INTEGRATION_SPEC.md": "3ccf8ae0e8caa4d367d93eddd173dda98a13f00a",
      "docs/V2_FORCE_STORY_SPEC.md": "7d4b66be574b937f3750d135f351d3b1e6e3f142",
      "electrostatics_baseline.py": "97f65dfa25db7730323edd5e52c98b17371fdeaa",
      "electrostatics_numerics.py": "a29f1f3a55946f33760179677dd3dbeb6a2ebde2"
    },
    "p2_r18_documentary_citation": {
      "canonical_payload_sha256": "e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e",
      "evidence_path": "docs/evidence/p2_r18_full_article_evidence.json",
      "raw_file_sha256": "993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571",
      "review_url": "https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6265903736"
    },
    "patent_geometry_source_blob_sha1": "18ae4dc40c59dbaaa6a985c6260f9435daa4e272",
    "patent_geometry_source_path": "exodus_patent_geometry.py",
    "repository": "aguacatero/scalar-wave-viz",
    "source_commit_sha": "1111111111111111111111111111111111111111",
    "v3_spec_blob_sha1": "2222222222222222222222222222222222222222",
    "v3_spec_path": "docs/V3_TEST_ARTICLE_PLANNER_SPEC.md"
  }
}
````
<!-- END_NORMATIVE_FIXTURE: G-FULL-FIGS48-ASSET -->

#### 6.5.3 `G-FULL-FIG21-EXPORT-JSON` — Complete `V3ResearchPlanExport` (`FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE`, derived from §6.5.1)

- **Preimage:** `48453` UTF-8 bytes — SHA-256 `8d7483d3c184b44c5f0061e4a157ac0d50b75c59ed2da66b33b751ed5f7ebd7c`
- **Full Serialized Payload:** `48548` UTF-8 bytes — SHA-256 `4fa8dfa340d88ff2e01f480a5495bba86267fb30a02e9410adb4e02f9f21da3b`

<!-- BEGIN_NORMATIVE_FIXTURE: G-FULL-FIG21-EXPORT-JSON -->
````json
{
  "embodiment_id": "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE",
  "epistemic_classifications": {
    "charter_categories": [
      "ESTABLISHED MODEL",
      "EXPERIMENTAL MEASUREMENT",
      "PUBLISHED HYPOTHESIS",
      "UNVERIFIED NUMERICAL OUTPUT",
      "WHAT-IF PARAMETER"
    ],
    "chatgpt_review_is_not_independent_solver_execution": true,
    "computational_acceptance_is_not_experimental_validation": true,
    "p3_scalar_and_nuclear_hypotheses_excluded": true,
    "provenance_categories": [
      "DERIVED_FROM_PATENT",
      "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
      "MODELING_ASSUMPTION",
      "PATENT_EXPLICIT_VALUE",
      "PATENT_OMITTED_UNKNOWN"
    ],
    "whole_body_propulsion_not_established": true
  },
  "export_kind": "PROVISIONAL_RESEARCH_PLAN_NOT_MANUFACTURING_SPEC",
  "export_payload_sha256": "8d7483d3c184b44c5f0061e4a157ac0d50b75c59ed2da66b33b751ed5f7ebd7c",
  "governance_and_scientific_disclosures": {
    "combined_uncertainty_rss_n": null,
    "conservative_uncertainty_linear_n": null,
    "contested_derivation_proof_obligations": [
      {
        "audit_summary": "Stationary action (delta integral L dt = 0) yields dynamical equations of motion along time trajectories; it does not establish pointwise spatial energy invariance d(U_t) = 0 across configuration displacements and omits power-supply electrical work (dW = V dQ) and structural reaction forces.",
        "disposition": "CONTESTED_DERIVATION_PROOF_OBLIGATION",
        "equation_ref": "US11511891B2_EQ_4",
        "source_contract": "docs/EXODUS_MODEL_CONTRACT.md"
      },
      {
        "audit_summary": "Claimed force F = epsilon_0 (E_2^2 A_2 - E_1^2 A_1) omits the standard Maxwell stress factor of 1/2 in T_n = (1/2) epsilon_0 E_n^2 and evaluates only two opposed electrode faces while omitting lateral/rear surfaces, feedthroughs, solid dielectric polarization stress, structural mount reactions, and return flux to external grounded boundaries.",
        "disposition": "PUBLISHED_HYPOTHESIS",
        "equation_ref": "US11511891B2_EQ_11",
        "source_contract": "docs/EXODUS_MODEL_CONTRACT.md"
      }
    ],
    "covariance_exception_enabled": false,
    "eq4_eq11_proof_obligations_preserved": true,
    "explorer_p2_computational_integration_status": "NOT_AUTHORIZED",
    "p2_computational_resolution_code": "NOT_RESOLVED",
    "p2_computational_resolution_display": "P2 Computational Resolution: NOT RESOLVED",
    "physical_propulsion_validation_established": false,
    "qualification_mode": "PRODUCTION_STRICT_REGISTRY_CERTIFICATION",
    "v2_ui_3d_exodus_literal_preserved": "PENDING_SCIENTIFIC_ACCEPTANCE",
    "whole_body_thrust_code": "NOT_MEASURED_NOT_ESTABLISHED",
    "whole_body_thrust_display": "WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED"
  },
  "mandatory_safety_and_non_construction_disclaimer": "PROVISIONAL RESEARCH PLAN ONLY — NOT A MANUFACTURING SPECIFICATION, FABRICATION DRAWING, OPERATIONAL HIGH-VOLTAGE PROCEDURE, OR SAFETY CERTIFICATION. High-voltage electrostatic apparatuses (e.g., 25–40 kVDC) present severe lethal shock, arc-flash, stored-energy capacitor discharge, X-ray/corona ozone, and dielectric-breakdown hazards. Any future physical laboratory evaluation requires independent qualified electrical-engineering, mechanical, and institutional laboratory/high-voltage safety review and approval. P2 computational resolution remains NOT RESOLVED, and whole-body thrust is NOT MEASURED / NOT ESTABLISHED.",
  "null_control_requirements": [
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-VAC",
      "control_name": "Vacuum Pressure Sweep",
      "h0_prediction": "F_propellantless = 0 µN; atmospheric corona/ion-wind artifacts vanish as gas density drops ~7.9 orders of magnitude from 760 Torr to < 1e-5 Torr; residual wall or lead forces persist if unshielded.",
      "h1_prediction": "Purported vacuum electrostatic effect should persist at < 1e-5 Torr (exact pressure dependence is not derived in US11511891B2).",
      "h2_confounder_signature": "Corona ion wind (H2-ION, strictly atmospheric collisional regime only; never extrapolated into vacuum via mu ~ 1/P) and air convection collapse sharply below Paschen/rarefied transition; transient outgassing jets may spike during pumpdown (H2-DRIFT).",
      "linked_missing_parameters": [
        "r_tip",
        "tan_delta"
      ],
      "non_unique_inference_qualification": "Signal collapse from 760 Torr to < 1e-5 Torr is consistent with, not uniquely diagnostic of, atmospheric ion wind (H2-ION) and gas convection; persistence in high vacuum does not eliminate chamber image charges (H2-WALL), HV cable forces (H2-WIRE), thermal radiation recoil, or outgassing bursts (H2-DRIFT).",
      "observable_and_units": "Balance force F_x(P) ± sigma_F (µN), leakage current I(P) (µA), pressure P (Torr / Pa)",
      "pre_test_evidence_requirement": "Calibrated pressure gauge trace, simultaneous HV leakage current log I(P), and stabilized baseline drift characterization in vacuum.",
      "primary_confounders": [
        "H2-DRIFT",
        "H2-ION"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Any residual vacuum signal or pressure-sweep delta must exceed full combined experimental measurement uncertainty ± sigma_F after pumpdown outgassing stabilization.",
      "unresolved_question": "Does any statistically significant force persist below 1e-5 Torr once gas collisions are suppressed and leakage current is bounded?"
    },
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-POL",
      "control_name": "Voltage Polarity Inversion",
      "h0_prediction": "Pure Maxwell electrostatic traction is strictly even in voltage (F ~ V^2, Delta_F = 0 µN); 0 V baseline yields 0 µN.",
      "h1_prediction": "US11511891B2 Eq. (11) scales with E^2 ~ V^2 (even in V, Delta_F = 0 µN); polarity-odd net shifts contradict pure E^2 scaling.",
      "h2_confounder_signature": "Unipolar corona onset asymmetry (H2-ION), trapped dielectric space charge (H2-DRIFT), and DC Lorentz wire force F ~ I x B (H2-WIRE) shift magnitude or sign under polarity inversion.",
      "linked_missing_parameters": [
        "r_tip",
        "tan_delta"
      ],
      "non_unique_inference_qualification": "Polarity-odd shifts are consistent with, not uniquely diagnostic of, asymmetric corona onset (H2-ION), DC wire Lorentz force (H2-WIRE), or trapped dielectric charge (H2-DRIFT); polarity-even scaling (F ~ V^2) is shared by conventional H0 wall/lead attraction and H1, so evenness alone is never uniquely diagnostic of H1.",
      "observable_and_units": "Polarity asymmetry Delta_F = F(+V) - F(-V) ± sigma_DeltaF (µN), 0 V null, F(V) vs V^2 fit",
      "pre_test_evidence_requirement": "Symmetric bipolar HV calibration log, dielectric discharge relaxation schedule, and 0 V zero-drift baseline runs.",
      "primary_confounders": [
        "H2-DRIFT",
        "H2-ION",
        "H2-WIRE"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-ISO",
        "NC-VAC",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Requires matched |+V| = |-V| supply stability, full dielectric discharge rest periods, and statistical significance exceeding combined uncertainty ± sigma_DeltaF.",
      "unresolved_question": "Is any observed force strictly even in V with zero trapped-charge hysteresis across alternating polarity cycles?"
    },
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-FLIP",
      "control_name": "180° Physical Orientation Flip",
      "h0_prediction": "Zero true device-fixed thrust (F_device = 0 µN); lab-fixed environmental drifts remain invariant under DUT reversal.",
      "h1_prediction": "Genuine device-fixed force must invert cleanly in lab coordinates: F_lab(180°) = -F_lab(0°).",
      "h2_confounder_signature": "Thermal room gradients, floor tilt, pump vibration, and fixed feedthrough drag do not invert cleanly; off-center wall asymmetry changes if DUT position shifts.",
      "linked_missing_parameters": [
        "D_enclosure",
        "wiring_geometry"
      ],
      "non_unique_inference_qualification": "Clean sign inversion F_lab(180°) = -F_lab(0°) is a necessary but not sufficient condition for a device-fixed force; off-center wall asymmetry (H2-WALL), device-attached cable stiffness (H2-WIRE), or directional thermal outgassing (H2-DRIFT) can rotate partially or fully with the test article, so NC-FLIP alone is not uniquely diagnostic.",
      "observable_and_units": "Lab-frame force F_lab(0°) vs F_lab(180°) ± sigma_F (µN)",
      "pre_test_evidence_requirement": "Verified symmetric mounting fixture preserving center-of-mass and wall clearances at both 0° and 180° orientations.",
      "primary_confounders": [
        "H2-DRIFT",
        "H2-WALL"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-ISO",
        "NC-VAC",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Requires identical center-of-mass, cable routing, and wall clearances before and after 180° rotation, evaluated against combined uncertainty ± sigma_F.",
      "unresolved_question": "Does any candidate force invert cleanly in lab coordinates without shifting chamber-wall or cable geometry?"
    },
    {
      "case_specific_2d_model_caveat": "Qualification-preserving synthesis anchored to frozen V2 §5 (L170) and V2 DOM gate (tests/test_v2_browser_smoke.py L1144, L1709-1711): any modeled 2D N/m wall-clearance trend (including the separate accepted P1/V2 2D asymmetric_hv_80mm_bench n = 101 benchmark) is a case-specific 2D numerical trend, NOT a universal monotonicity theorem across arbitrary 3D geometries, does NOT establish universal monotonicity, and is NEVER equated with 3D µN balance measurements.",
      "control_id": "NC-WALL",
      "control_name": "Chamber Wall Clearance Sweep",
      "h0_prediction": "In the distant-wall limit (d_wall -> infinity), external electrostatic wall coupling vanishes (F_wall -> 0 µN). Separate 2D P1 benchmark analogue is strictly case-specific and never equated to 3D µN balance measurements.",
      "h1_prediction": "Internal-only claimed thrust should remain invariant within combined experimental uncertainty ± sigma_F once grounded walls are far enough away that external field coupling is negligible.",
      "h2_confounder_signature": "Qualification-preserving synthesis of frozen V2 §5 (L170) & explorer/v2_force_story_data.js (L2165): a measured reduction in µN balance force as grounded chamber walls move farther away — after controlling radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and cable routing and exceeding combined measurement uncertainty ± sigma_F — is consistent with, not uniquely diagnostic of, Boundary A <-> B capacitive image-charge coupling.",
      "linked_missing_parameters": [
        "D_enclosure"
      ],
      "non_unique_inference_qualification": "Moving grounded walls can simultaneously alter radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and feedthrough geometry; observed force reduction is consistent with, not uniquely diagnostic of, H2-WALL image-charge coupling and must be combined with NC-DUMMY and NC-ISO and full uncertainty propagation before attributing the mechanism.",
      "observable_and_units": "Measured balance force F_x(d_wall) ± sigma_F (µN) vs grounded enclosure clearance d_wall (m) (strictly separate from 2D N/m benchmark analogue)",
      "pre_test_evidence_requirement": "Calibrated enclosure-clearance metrology, simultaneous thermal/pumping/magnetic shielding controls, and companion NC-DUMMY and NC-ISO measurements.",
      "primary_confounders": [
        "H2-WALL"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-VAC"
      ],
      "uncertainty_requirement": "Any wall-clearance force dependence must exceed full combined experimental measurement uncertainty ± sigma_F with thermal view factors, pumping conductance, stray magnetic shielding, and cable routing controlled.",
      "unresolved_question": "Does observed force vary with grounded-enclosure clearance beyond ± sigma_F once thermal, pumping, magnetic, and routing confounders are controlled?"
    },
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-DUMMY",
      "control_name": "Symmetrical Zero-Asymmetry Dummy Load Control",
      "h0_prediction": "Both symmetric dummy and isolated asymmetric DUT produce zero propellantless thrust; any shared residual reflects common thermal, wire, or EMI systematics.",
      "h1_prediction": "Symmetric dummy has E_1^2 A_1 = E_2^2 A_2 -> F_H1_dummy = 0 µN, whereas asymmetric DUT should depart above combined uncertainty ± sigma_DeltaF.",
      "h2_confounder_signature": "Nonzero force on a symmetric dummy exposes Joule heating, thermal convection/outgassing, HV lead pull, or balance EMI pickup (H2-DRIFT / H2-WIRE).",
      "linked_missing_parameters": [
        "tan_delta",
        "wiring_geometry"
      ],
      "non_unique_inference_qualification": "Nonzero force on a symmetric dummy is consistent with, not uniquely diagnostic of, shared thermal, wire, or EMI artifacts; conversely, F_asym != F_dummy can still arise from geometry-dependent wall coupling (H2-WALL) or sharp-tip corona (H2-ION), so NC-DUMMY alone is not uniquely diagnostic of H1.",
      "observable_and_units": "Differential force F_asym - F_dummy ± sigma_DeltaF (µN) at matched mass, voltage, power dissipation, and capacitance",
      "pre_test_evidence_requirement": "Calibrated mass, capacitance, thermal-dissipation, and surface-area parity between asymmetric DUT and symmetric dummy article.",
      "primary_confounders": [
        "H2-DRIFT",
        "H2-WIRE"
      ],
      "required_co_controls": [
        "NC-FLIP",
        "NC-ISO",
        "NC-VAC",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Dummy must match spatial heat dissipation, total HV capacitance, and surface area; differential F_asym - F_dummy must exceed combined uncertainty ± sigma_DeltaF.",
      "unresolved_question": "Does any asymmetric DUT signal exceed a thermally and electrically matched symmetric dummy control beyond ± sigma_DeltaF?"
    },
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-ISO",
      "control_name": "Self-Contained Battery & Wireless Telemetry Isolation",
      "h0_prediction": "Eliminates external wire Lorentz/electrostatic forces crossing Boundary A; isolated DUT net force equals remaining chamber, radiation, or outgassing coupling only.",
      "h1_prediction": "True propellantless thrust must persist without external HV or power leads crossing Boundary A.",
      "h2_confounder_signature": "Force disappearance when external HV feedthroughs are removed exposes lead-wire Lorentz, electrostatic, or mechanical stiffness artifacts (H2-WIRE).",
      "linked_missing_parameters": [
        "wiring_geometry"
      ],
      "non_unique_inference_qualification": "Force disappearance upon lead removal is consistent with, not uniquely diagnostic of, H2-WIRE feedthrough artifacts; persistence under self-contained battery/wireless isolation does not eliminate chamber-wall image coupling (H2-WALL), thermal radiation, or on-board battery thermal drift (H2-DRIFT), so NC-ISO alone is not uniquely diagnostic.",
      "observable_and_units": "Isolated balance force F_isolated ± sigma_F (µN) with zero external HV/power leads crossing Boundary A",
      "pre_test_evidence_requirement": "Optical/RF telemetry link verification, on-board thermal monitoring, and recalibrated balance sensitivity under added mass.",
      "primary_confounders": [
        "H2-WIRE"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-VAC",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Must account for added on-board mass (reduced balance sensitivity), internal battery heat dissipation, and full combined uncertainty ± sigma_F.",
      "unresolved_question": "Does any candidate signal survive complete removal of external HV/power leads crossing Boundary A beyond ± sigma_F?"
    }
  ],
  "num_blades": 9,
  "overall_readiness_status": "NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION",
  "parameters": [
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "25000 V (+25 kVDC patent nominal; supply up to +40 kVDC)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Nominal test voltage is +25 kVDC; power supply capability up to +40 kVDC.",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 25000,
      "modeling_surrogate_disclosure": null,
      "name": "Applied voltage difference Delta_V",
      "override_context": null,
      "patent_nominal_si": 25000,
      "planner_categories": [
        "electrical_input",
        "evidence_grade",
        "safety"
      ],
      "planner_value_si": 25000,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "Col. 14 / FIGS. 21-22 ('up to +40 kVDC', '+25 kV' test)",
      "source_reference_nominal_si": 25000,
      "symbol": "V",
      "units": "V"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "6.35 mm (0.25 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade height 0.25 in (6.35 mm).",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.00635,
      "modeling_surrogate_disclosure": null,
      "name": "Blade height (protrusion from distal base to proximal tip 100a)",
      "override_context": null,
      "patent_nominal_si": 0.00635,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00635,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('each blade being substantially 0.25 inches in height')",
      "source_reference_nominal_si": 0.00635,
      "symbol": "P",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "6.35 mm (0.25 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade spacing 0.25 in (6.35 mm) in multi-blade embodiment.",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.00635,
      "modeling_surrogate_disclosure": null,
      "name": "Blade pitch / inter-blade spacing",
      "override_context": null,
      "patent_nominal_si": 0.00635,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00635,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('spaced 0.25 inches apart')",
      "source_reference_nominal_si": 0.00635,
      "symbol": "N",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "1.27 mm (0.05 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade conductive thickness 0.05 in (1.27 mm).",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.00127,
      "modeling_surrogate_disclosure": null,
      "name": "Blade thickness / first electrode thickness",
      "override_context": null,
      "patent_nominal_si": 0.00127,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00127,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('The 0.05 inch thick blades 100')",
      "source_reference_nominal_si": 0.00127,
      "symbol": "T1",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "101.6 mm (4.0 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade length 4.0 in (101.6 mm).",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.1016,
      "modeling_surrogate_disclosure": null,
      "name": "Blade length along z (extrusion dimension Lz)",
      "override_context": null,
      "patent_nominal_si": 0.1016,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.1016,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('each blade being substantially four inches in length')",
      "source_reference_nominal_si": 0.1016,
      "symbol": "Q",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "6.35 mm (0.25 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Minimum inter-electrode gap 0.25 in (6.35 mm).",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.00635,
      "modeling_surrogate_disclosure": null,
      "name": "Inter-electrode gap spacing (proximal 100a to ground 102a)",
      "override_context": null,
      "patent_nominal_si": 0.00635,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00635,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('gap between surfaces 100a and 102a was 0.25 inches')",
      "source_reference_nominal_si": 0.00635,
      "symbol": "S",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "12.7 mm (0.50 in derived S + P)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Derived sum of gap S (0.25 in) and blade height P (0.25 in) = 0.50 in (12.7 mm).",
      "missing_info_status": "DERIVED_FROM_PATENT_NOMINALS",
      "model_consumed_si": 0.0127,
      "modeling_surrogate_disclosure": null,
      "name": "Distal separation distance (distal base front to ground 102a)",
      "override_context": null,
      "patent_nominal_si": 0.0127,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.0127,
      "provenance_category": "DERIVED_FROM_PATENT",
      "source_citation": "FIGS. 2, 3, 5, 21 (Derived relation S1 = S + P = 0.50 inches)",
      "source_reference_nominal_si": 0.0127,
      "symbol": "S1",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "13.97 mm (0.55 in derived S1 + T1)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Derived core depth S + P + T1 = 0.55 in (13.97 mm).",
      "missing_info_status": "DERIVED_FROM_PATENT_NOMINALS",
      "model_consumed_si": 0.01397,
      "modeling_surrogate_disclosure": null,
      "name": "Total electrode assembly core depth along x",
      "override_context": null,
      "patent_nominal_si": 0.01397,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.01397,
      "provenance_category": "DERIVED_FROM_PATENT",
      "source_citation": "FIGS. 2, 3, 5 (Derived relation T = S1 + T1 = 0.55 inches)",
      "source_reference_nominal_si": 0.01397,
      "symbol": "T",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "0.25 mm (external copper-tape thickness estimate)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Copper tape thickness not quantified in patent text; external engineering estimate 0.25 mm.",
      "missing_info_status": "UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE",
      "model_consumed_si": 0.00025,
      "modeling_surrogate_disclosure": null,
      "name": "Second electrode (ground plane) thickness",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade"
      ],
      "planner_value_si": 0.00025,
      "provenance_category": "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
      "source_citation": "FIG. 21 ('copper tape that only covered the electrode area')",
      "source_reference_nominal_si": 0.00025,
      "symbol": "T2",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "1.27 mm (derived M = T1, untapered rectangular assumption)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "For rectangular blade profile without taper, proximal tip width M equals T1 = 1.27 mm.",
      "missing_info_status": "DERIVED_ASSUMES_UNTAPERED_PROFILE",
      "model_consumed_si": 0.00127,
      "modeling_surrogate_disclosure": null,
      "name": "Width of proximal electrode tip 100a",
      "override_context": null,
      "patent_nominal_si": 0.00127,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00127,
      "provenance_category": "DERIVED_FROM_PATENT",
      "source_citation": "FIGS. 2, 3, 5 (Derived from rectangular blade thickness M = T1)",
      "source_reference_nominal_si": 0.00127,
      "symbol": "M",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "0 m (centered baseline modeling assumption)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Lateral electrode offset/overlap between 100a and 102a edges; symmetric centered alignment assumed in baseline (O = 0.0 m). Distinct from ground plane width W_gnd = 2.0 in.",
      "missing_info_status": "MODELING_ASSUMPTION_UNBOUNDED",
      "model_consumed_si": 0,
      "modeling_surrogate_disclosure": null,
      "name": "Lateral electrode offset / overlap",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0,
      "provenance_category": "MODELING_ASSUMPTION",
      "source_citation": "FIGS. 2, 3, 5 (Symbol O: lateral offset between electrode edges)",
      "source_reference_nominal_si": 0,
      "symbol": "O",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "50.8 mm (2.0 in initial copper tape patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Second electrode 102a width 2.0 inches (50.8 mm) initial copper tape in FIG. 21 (tested up to 3.0 in). Distinct from electrode offset O.",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.0508,
      "modeling_surrogate_disclosure": null,
      "name": "Ground plane (second electrode 102a) lateral width",
      "override_context": null,
      "patent_nominal_si": 0.0508,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.0508,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "Col. 14 / FIG. 21 ('two inches wide copper tape')",
      "source_reference_nominal_si": 0.0508,
      "symbol": "W_gnd",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "25 mm (enclosure clearance modeling assumption)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Clearance from electrodes to outer grounded shield box; modeled at 25 mm (and swept in sensitivity studies).",
      "missing_info_status": "MODELING_ASSUMPTION_UNBOUNDED",
      "model_consumed_si": 0.025,
      "modeling_surrogate_disclosure": null,
      "name": "Dielectric extent / enclosure clearance margin",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "environment",
        "evidence_grade"
      ],
      "planner_value_si": 0.025,
      "provenance_category": "MODELING_ASSUMPTION",
      "source_citation": "FIGS. 2, 3, 5, 21 (Symbol U margin)",
      "source_reference_nominal_si": 0.025,
      "symbol": "U",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "57.15 mm (2.25 in; 9-blade FIG. 21 span override)",
      "is_override_from_source_reference_nominal": true,
      "known_limitations": "30 mm width assumed for single-blade FIGS. 4-8 schematic; 57.15 mm (2.25 in) for 9-blade FIG. 21 article.",
      "missing_info_status": "MODELING_ASSUMPTION_UNBOUNDED",
      "model_consumed_si": 0.05715,
      "modeling_surrogate_disclosure": null,
      "name": "Base plate lateral width (distal electrode 101a width)",
      "override_context": {
        "consumed_value_si": 0.05715,
        "embodiment_id": "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE",
        "override_reason": "9-blade FIG. 21 span (9 x 0.25 in = 57.15 mm) overrides single-stage schematic 0.03 m assumption",
        "source_reference_nominal_si": 0.03
      },
      "patent_nominal_si": null,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.05715,
      "provenance_category": "MODELING_ASSUMPTION",
      "source_citation": "FIGS. 4-8 single-stage schematic / FIG. 21 9-blade span",
      "source_reference_nominal_si": 0.03,
      "symbol": "W_base",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "3.8 (generic HV potting epoxy external estimate)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Specific epoxy formulation omitted in patent; generic high-voltage potting epoxy is ~3.5-4.5 (1.0 in vacuum schematic).",
      "missing_info_status": "UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE",
      "model_consumed_si": 3.8,
      "modeling_surrogate_disclosure": null,
      "name": "Dielectric material relative permittivity",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "dielectric",
        "evidence_grade"
      ],
      "planner_value_si": 3.8,
      "provenance_category": "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
      "source_citation": "Col. 14 / FIG. 21 ('filled with high voltage epoxy dielectric')",
      "source_reference_nominal_si": 3.8,
      "symbol": "epsilon_r",
      "units": "dimensionless"
    },
    {
      "blocks_physical_specification": true,
      "charter_categories": [
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER"
      ],
      "display_value": "UNKNOWN / OMITTED IN PATENT",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade tip sharpness / curvature radius omitted in patent; modeled as rectangular grid cells.",
      "missing_info_status": "OMITTED_IN_PATENT_UNKNOWN",
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": null,
      "name": "Blade tip edge fillet radius",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "confounders",
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_citation": "Not specified in patent text (omitted)",
      "source_reference_nominal_si": null,
      "symbol": "r_tip",
      "units": "m"
    },
    {
      "blocks_physical_specification": true,
      "charter_categories": [
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER"
      ],
      "display_value": "UNKNOWN / OMITTED IN PATENT",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Dielectric loss factor and volume/surface conductivity omitted in patent specification.",
      "missing_info_status": "OMITTED_IN_PATENT_UNKNOWN",
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": null,
      "name": "Dielectric loss tangent / bulk DC leakage conductivity",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "confounders",
        "dielectric",
        "evidence_grade"
      ],
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_citation": "Not specified in patent text (omitted)",
      "source_reference_nominal_si": null,
      "symbol": "tan_delta",
      "units": "dimensionless"
    },
    {
      "blocks_physical_specification": true,
      "charter_categories": [
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER"
      ],
      "display_value": "UNKNOWN / OMITTED IN PATENT",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Exact dimensions and clearances of ITO-coated PET box and plastic bag omitted in patent.",
      "missing_info_status": "OMITTED_IN_PATENT_UNKNOWN",
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": {
        "note": "Frozen exodus_patent_geometry.py assigns a 0.025 m default enclosure margin surrogate solely for domain construction; exact physical ITO-lined box dimensions and stand clearances are omitted in US11511891B2.",
        "surrogate_scope": "NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC",
        "surrogate_value_si": 0.025,
        "units": "m"
      },
      "name": "ITO-lined box dimensions and pendulum stand clearances",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "confounders",
        "environment",
        "evidence_grade"
      ],
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_citation": "FIG. 21 ('transparent box lined with ITO-coated PET film that was grounded')",
      "source_reference_nominal_si": null,
      "symbol": "D_enclosure",
      "units": "m"
    },
    {
      "blocks_physical_specification": true,
      "charter_categories": [
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER"
      ],
      "display_value": "UNKNOWN / OMITTED IN PATENT",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Lead wire diameter, stiffness, insulation, and routing omitted in patent.",
      "missing_info_status": "OMITTED_IN_PATENT_UNKNOWN",
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": null,
      "name": "High voltage lead wire routing and feedthroughs",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "confounders",
        "electrical_input",
        "evidence_grade",
        "safety"
      ],
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_citation": "FIG. 21 ('wire carrying V+ was connected... through the back of the device')",
      "source_reference_nominal_si": null,
      "symbol": "wiring_geometry",
      "units": "m"
    }
  ],
  "planner_categories": [
    {
      "category_id": "geometry",
      "category_label": "Geometry",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP"
      ],
      "linked_symbols": [
        "M",
        "N",
        "O",
        "P",
        "Q",
        "S",
        "S1",
        "T",
        "T1",
        "W_base",
        "W_gnd",
        "r_tip"
      ],
      "missing_input_and_safety_boundary": "r_tip strictly null (UNKNOWN / OMITTED IN PATENT); zero machining tolerances or CAD/STEP fabrication drawings.",
      "recorded_scope_summary": "Patent/figure reference, nominal SI dimensions, derived relations (S1, T, M), blade count (num_blades), explicit tolerance omissions, and uncertain/omitted geometry."
    },
    {
      "category_id": "electrode_assembly",
      "category_label": "Electrode assembly",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-POL"
      ],
      "linked_symbols": [
        "N",
        "P",
        "Q",
        "T1",
        "T2",
        "W_base",
        "W_gnd",
        "r_tip"
      ],
      "missing_input_and_safety_boundary": "Copper-tape thickness T2 flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); no assembly sequence or fabrication recipe.",
      "recorded_scope_summary": "Conductor roles (proximal tips 100a, distal base 101a, ground 102a), embodiment blade count (9 in FIG. 21; 1 in FIGS. 4-8), and unspecified finish, mounts, and connections."
    },
    {
      "category_id": "dielectric",
      "category_label": "Dielectric",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-POL"
      ],
      "linked_symbols": [
        "epsilon_r",
        "tan_delta"
      ],
      "missing_input_and_safety_boundary": "tan_delta strictly null; epsilon_r flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); zero epoxy mixing, potting, or curing instructions.",
      "recorded_scope_summary": "Cited potting medium ('high voltage epoxy' in FIG. 21; vacuum schematic in FIGS. 4-8), external permittivity estimate (epsilon_r), and omitted loss tangent, conductivity, and breakdown properties."
    },
    {
      "category_id": "electrical_input",
      "category_label": "Electrical input",
      "linked_control_ids": [
        "NC-ISO",
        "NC-POL"
      ],
      "linked_symbols": [
        "V",
        "wiring_geometry"
      ],
      "missing_input_and_safety_boundary": "Patent nominal +25 kV is PUBLISHED HYPOTHESIS claim, not calibrated test telemetry; zero HV supply hookup or energization procedures.",
      "recorded_scope_summary": "Cited nominal DC test potential (V = 25000 V; supply up to +40 kVDC) and omitted ripple, ramp rate, polarity dwell, and leakage current limits."
    },
    {
      "category_id": "environment",
      "category_label": "Environment",
      "linked_control_ids": [
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "U"
      ],
      "missing_input_and_safety_boundary": "D_enclosure strictly null (UNKNOWN / OMITTED IN PATENT; 0.025 m modeling surrogate strictly segregated); U flagged MODELING_ASSUMPTION; zero vacuum-chamber fabrication plans.",
      "recorded_scope_summary": "Atmospheric air versus high-vacuum regime distinction, grounded conductive ITO/chamber walls, clearances, and ground paths."
    },
    {
      "category_id": "instrumentation",
      "category_label": "Instrumentation",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [],
      "missing_input_and_safety_boundary": "Peer-reviewed literature benchmarks tagged EXPERIMENTAL MEASUREMENT; apparatus-specific calibration remains PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED.",
      "recorded_scope_summary": "Required observable types (balance force µN, leakage current µA, pressure Torr/Pa, temperature), combined uncertainty ± sigma_F requirement, and peer-reviewed benchmark (Tajmar & Schreiber 2020 ±0.3 mg ≈ ±3 µN under studied configurations)."
    },
    {
      "category_id": "confounders",
      "category_label": "Confounders",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "r_tip",
        "tan_delta",
        "wiring_geometry"
      ],
      "missing_input_and_safety_boundary": "Preserves non-unique inference qualification on every control and frozen V2 §5 NC-WALL caveats (§4.1-§4.2).",
      "recorded_scope_summary": "All four competing ordinary mechanisms (H2-ION, H2-WIRE, H2-WALL, H2-DRIFT) mapped to all six null controls (NC-VAC through NC-ISO)."
    },
    {
      "category_id": "evidence_grade",
      "category_label": "Evidence grade",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "M",
        "N",
        "O",
        "P",
        "Q",
        "S",
        "S1",
        "T",
        "T1",
        "T2",
        "U",
        "V",
        "W_base",
        "W_gnd",
        "epsilon_r",
        "r_tip",
        "tan_delta",
        "wiring_geometry"
      ],
      "missing_input_and_safety_boundary": "Distinguishes established models, patent hypotheses, external estimates/assumptions, literature measurements, omitted unknowns, and unexecuted future observations.",
      "recorded_scope_summary": "Canonical 5-category Scientific Charter epistemic labels, 5-category parameter provenance taxonomy, and qualitative fail-closed governance statuses."
    },
    {
      "category_id": "safety",
      "category_label": "Safety",
      "linked_control_ids": [
        "NC-ISO",
        "NC-POL",
        "NC-VAC"
      ],
      "linked_symbols": [
        "V",
        "wiring_geometry"
      ],
      "missing_input_and_safety_boundary": "Explicitly requires independent qualified HV, electrical, mechanical, and institutional laboratory safety review; zero safety certification claims.",
      "recorded_scope_summary": "Mandatory non-removable high-voltage and experimental-laboratory safety review disclaimer across all views and exports."
    }
  ],
  "research_readiness_checklist": [
    {
      "blocks_experimental_interpretation": false,
      "charter_category": "ESTABLISHED MODEL",
      "evidence_realm": "THEORETICAL_PREDICTION_ESTABLISHED_MODEL",
      "item_id": "RR-01",
      "linked_control_ids": [
        "NC-POL",
        "NC-WALL"
      ],
      "linked_symbols": [
        "V"
      ],
      "readiness_status": "REFERENCE_ONLY_NOT_DUT_MEASUREMENT",
      "summary": "Accepted P0/P1 Maxwell stress accounting establishes closed-system momentum conservation (1D N and 2D N/m benchmarks strictly segregated from 3D apparatus).",
      "title": "Conventional Electrostatics Conservation Law (H0)"
    },
    {
      "blocks_experimental_interpretation": true,
      "charter_category": "UNVERIFIED NUMERICAL OUTPUT",
      "evidence_realm": "SCOPED_NUMERICAL_BASELINE_UNRESOLVED",
      "item_id": "RR-02",
      "linked_control_ids": [
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "U",
        "W_base",
        "epsilon_r"
      ],
      "readiness_status": "BLOCKED_BY_UNRESOLVED_COMPUTATIONAL_UNCERTAINTY",
      "summary": "Merged P2 R18 computational baseline remains NOT RESOLVED with null combined RSS/linear uncertainty totals; computational outputs are excluded from Explorer V3.",
      "title": "Scoped P2 Computational Resolution Status"
    },
    {
      "blocks_experimental_interpretation": true,
      "charter_category": "PUBLISHED HYPOTHESIS",
      "evidence_realm": "PUBLISHED_PATENT_HYPOTHESIS",
      "item_id": "RR-03",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-POL"
      ],
      "linked_symbols": [
        "M",
        "N",
        "P",
        "Q",
        "S",
        "S1",
        "T",
        "T1",
        "V",
        "W_gnd"
      ],
      "readiness_status": "REQUIRED_BEFORE_ANY_PHYSICAL_TESTING",
      "summary": "US11511891B2 Eqs. (4) and (11) carry unresolved proof obligations (docs/EXODUS_MODEL_CONTRACT.md); patent grant is not experimental validation.",
      "title": "Published Patent Proposition & Contested Derivations (H1)"
    },
    {
      "blocks_experimental_interpretation": false,
      "charter_category": "EXPERIMENTAL MEASUREMENT",
      "evidence_realm": "PEER_REVIEWED_LITERATURE_MEASUREMENT",
      "item_id": "RR-04",
      "linked_control_ids": [
        "NC-VAC"
      ],
      "linked_symbols": [],
      "readiness_status": "REFERENCE_ONLY_NOT_DUT_MEASUREMENT",
      "summary": "Tajmar & Schreiber (2020, J. Electrostat. 107, 103477) reports null force bounds down to ±0.3 mg ≈ ±3 µN under studied high-vacuum configurations; not a measurement of the cited Exodus article.",
      "title": "Peer-Reviewed Laboratory Null Benchmark"
    },
    {
      "blocks_experimental_interpretation": true,
      "charter_category": "WHAT-IF PARAMETER",
      "evidence_realm": "UNKNOWN_OMITTED_PARAMETER",
      "item_id": "RR-05",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "r_tip",
        "tan_delta",
        "wiring_geometry"
      ],
      "readiness_status": "BLOCKED_BY_OMITTED_PHYSICAL_PARAMETERS",
      "summary": "r_tip, tan_delta, D_enclosure, and wiring_geometry are omitted in US11511891B2 (planner_value_si = null), blocking any closed physical specification or confounder bound.",
      "title": "Four Patent-Omitted Physical Parameters"
    },
    {
      "blocks_experimental_interpretation": true,
      "charter_category": "UNVERIFIED NUMERICAL OUTPUT",
      "evidence_realm": "PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED",
      "item_id": "RR-06",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "r_tip",
        "tan_delta",
        "wiring_geometry"
      ],
      "readiness_status": "NOT_AUTHORIZED_PROVISIONAL_PLAN_ONLY",
      "summary": "All six null controls (NC-VAC through NC-ISO) with combined uncertainty ± sigma_F and independent HV/laboratory safety review remain unexecuted and unauthorized.",
      "title": "Proposed Discriminating Null-Control Campaign (Unexecuted)"
    }
  ],
  "schema_version": "v3.0",
  "source_provenance": {
    "computational_outputs_ingested": false,
    "frozen_kernel_blobs": {
      "docs/V1_SOLVER_INTEGRATION_SPEC.md": "3ccf8ae0e8caa4d367d93eddd173dda98a13f00a",
      "docs/V2_FORCE_STORY_SPEC.md": "7d4b66be574b937f3750d135f351d3b1e6e3f142",
      "electrostatics_baseline.py": "97f65dfa25db7730323edd5e52c98b17371fdeaa",
      "electrostatics_numerics.py": "a29f1f3a55946f33760179677dd3dbeb6a2ebde2"
    },
    "p2_r18_documentary_citation": {
      "canonical_payload_sha256": "e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e",
      "evidence_path": "docs/evidence/p2_r18_full_article_evidence.json",
      "raw_file_sha256": "993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571",
      "review_url": "https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6265903736"
    },
    "patent_geometry_source_blob_sha1": "18ae4dc40c59dbaaa6a985c6260f9435daa4e272",
    "patent_geometry_source_path": "exodus_patent_geometry.py",
    "planner_asset_projection_sha256": "9d0857d5c8386c4e9b85d4207f6b0805b98a80cc2dab7560c41631e64d7d30c4",
    "repository": "aguacatero/scalar-wave-viz",
    "source_commit_sha": "1111111111111111111111111111111111111111",
    "v3_spec_blob_sha1": "2222222222222222222222222222222222222222",
    "v3_spec_path": "docs/V3_TEST_ARTICLE_PLANNER_SPEC.md"
  }
}
````
<!-- END_NORMATIVE_FIXTURE: G-FULL-FIG21-EXPORT-JSON -->

#### 6.5.4 `G-FULL-FIGS48-EXPORT-JSON` — Complete `V3ResearchPlanExport` (`FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`, derived from §6.5.2)

- **Preimage:** `48434` UTF-8 bytes — SHA-256 `3dc9f94a674df93a428b9814107a129591f78799e79de19bbdf7a0b101f76989`
- **Full Serialized Payload:** `48529` UTF-8 bytes — SHA-256 `1c8c6820141d4d579f921981947db7ad1047e6b1e93b28c4a12e5daab42bc867`

<!-- BEGIN_NORMATIVE_FIXTURE: G-FULL-FIGS48-EXPORT-JSON -->
````json
{
  "embodiment_id": "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC",
  "epistemic_classifications": {
    "charter_categories": [
      "ESTABLISHED MODEL",
      "EXPERIMENTAL MEASUREMENT",
      "PUBLISHED HYPOTHESIS",
      "UNVERIFIED NUMERICAL OUTPUT",
      "WHAT-IF PARAMETER"
    ],
    "chatgpt_review_is_not_independent_solver_execution": true,
    "computational_acceptance_is_not_experimental_validation": true,
    "p3_scalar_and_nuclear_hypotheses_excluded": true,
    "provenance_categories": [
      "DERIVED_FROM_PATENT",
      "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
      "MODELING_ASSUMPTION",
      "PATENT_EXPLICIT_VALUE",
      "PATENT_OMITTED_UNKNOWN"
    ],
    "whole_body_propulsion_not_established": true
  },
  "export_kind": "PROVISIONAL_RESEARCH_PLAN_NOT_MANUFACTURING_SPEC",
  "export_payload_sha256": "3dc9f94a674df93a428b9814107a129591f78799e79de19bbdf7a0b101f76989",
  "governance_and_scientific_disclosures": {
    "combined_uncertainty_rss_n": null,
    "conservative_uncertainty_linear_n": null,
    "contested_derivation_proof_obligations": [
      {
        "audit_summary": "Stationary action (delta integral L dt = 0) yields dynamical equations of motion along time trajectories; it does not establish pointwise spatial energy invariance d(U_t) = 0 across configuration displacements and omits power-supply electrical work (dW = V dQ) and structural reaction forces.",
        "disposition": "CONTESTED_DERIVATION_PROOF_OBLIGATION",
        "equation_ref": "US11511891B2_EQ_4",
        "source_contract": "docs/EXODUS_MODEL_CONTRACT.md"
      },
      {
        "audit_summary": "Claimed force F = epsilon_0 (E_2^2 A_2 - E_1^2 A_1) omits the standard Maxwell stress factor of 1/2 in T_n = (1/2) epsilon_0 E_n^2 and evaluates only two opposed electrode faces while omitting lateral/rear surfaces, feedthroughs, solid dielectric polarization stress, structural mount reactions, and return flux to external grounded boundaries.",
        "disposition": "PUBLISHED_HYPOTHESIS",
        "equation_ref": "US11511891B2_EQ_11",
        "source_contract": "docs/EXODUS_MODEL_CONTRACT.md"
      }
    ],
    "covariance_exception_enabled": false,
    "eq4_eq11_proof_obligations_preserved": true,
    "explorer_p2_computational_integration_status": "NOT_AUTHORIZED",
    "p2_computational_resolution_code": "NOT_RESOLVED",
    "p2_computational_resolution_display": "P2 Computational Resolution: NOT RESOLVED",
    "physical_propulsion_validation_established": false,
    "qualification_mode": "PRODUCTION_STRICT_REGISTRY_CERTIFICATION",
    "v2_ui_3d_exodus_literal_preserved": "PENDING_SCIENTIFIC_ACCEPTANCE",
    "whole_body_thrust_code": "NOT_MEASURED_NOT_ESTABLISHED",
    "whole_body_thrust_display": "WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED"
  },
  "mandatory_safety_and_non_construction_disclaimer": "PROVISIONAL RESEARCH PLAN ONLY — NOT A MANUFACTURING SPECIFICATION, FABRICATION DRAWING, OPERATIONAL HIGH-VOLTAGE PROCEDURE, OR SAFETY CERTIFICATION. High-voltage electrostatic apparatuses (e.g., 25–40 kVDC) present severe lethal shock, arc-flash, stored-energy capacitor discharge, X-ray/corona ozone, and dielectric-breakdown hazards. Any future physical laboratory evaluation requires independent qualified electrical-engineering, mechanical, and institutional laboratory/high-voltage safety review and approval. P2 computational resolution remains NOT RESOLVED, and whole-body thrust is NOT MEASURED / NOT ESTABLISHED.",
  "null_control_requirements": [
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-VAC",
      "control_name": "Vacuum Pressure Sweep",
      "h0_prediction": "F_propellantless = 0 µN; atmospheric corona/ion-wind artifacts vanish as gas density drops ~7.9 orders of magnitude from 760 Torr to < 1e-5 Torr; residual wall or lead forces persist if unshielded.",
      "h1_prediction": "Purported vacuum electrostatic effect should persist at < 1e-5 Torr (exact pressure dependence is not derived in US11511891B2).",
      "h2_confounder_signature": "Corona ion wind (H2-ION, strictly atmospheric collisional regime only; never extrapolated into vacuum via mu ~ 1/P) and air convection collapse sharply below Paschen/rarefied transition; transient outgassing jets may spike during pumpdown (H2-DRIFT).",
      "linked_missing_parameters": [
        "r_tip",
        "tan_delta"
      ],
      "non_unique_inference_qualification": "Signal collapse from 760 Torr to < 1e-5 Torr is consistent with, not uniquely diagnostic of, atmospheric ion wind (H2-ION) and gas convection; persistence in high vacuum does not eliminate chamber image charges (H2-WALL), HV cable forces (H2-WIRE), thermal radiation recoil, or outgassing bursts (H2-DRIFT).",
      "observable_and_units": "Balance force F_x(P) ± sigma_F (µN), leakage current I(P) (µA), pressure P (Torr / Pa)",
      "pre_test_evidence_requirement": "Calibrated pressure gauge trace, simultaneous HV leakage current log I(P), and stabilized baseline drift characterization in vacuum.",
      "primary_confounders": [
        "H2-DRIFT",
        "H2-ION"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Any residual vacuum signal or pressure-sweep delta must exceed full combined experimental measurement uncertainty ± sigma_F after pumpdown outgassing stabilization.",
      "unresolved_question": "Does any statistically significant force persist below 1e-5 Torr once gas collisions are suppressed and leakage current is bounded?"
    },
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-POL",
      "control_name": "Voltage Polarity Inversion",
      "h0_prediction": "Pure Maxwell electrostatic traction is strictly even in voltage (F ~ V^2, Delta_F = 0 µN); 0 V baseline yields 0 µN.",
      "h1_prediction": "US11511891B2 Eq. (11) scales with E^2 ~ V^2 (even in V, Delta_F = 0 µN); polarity-odd net shifts contradict pure E^2 scaling.",
      "h2_confounder_signature": "Unipolar corona onset asymmetry (H2-ION), trapped dielectric space charge (H2-DRIFT), and DC Lorentz wire force F ~ I x B (H2-WIRE) shift magnitude or sign under polarity inversion.",
      "linked_missing_parameters": [
        "r_tip",
        "tan_delta"
      ],
      "non_unique_inference_qualification": "Polarity-odd shifts are consistent with, not uniquely diagnostic of, asymmetric corona onset (H2-ION), DC wire Lorentz force (H2-WIRE), or trapped dielectric charge (H2-DRIFT); polarity-even scaling (F ~ V^2) is shared by conventional H0 wall/lead attraction and H1, so evenness alone is never uniquely diagnostic of H1.",
      "observable_and_units": "Polarity asymmetry Delta_F = F(+V) - F(-V) ± sigma_DeltaF (µN), 0 V null, F(V) vs V^2 fit",
      "pre_test_evidence_requirement": "Symmetric bipolar HV calibration log, dielectric discharge relaxation schedule, and 0 V zero-drift baseline runs.",
      "primary_confounders": [
        "H2-DRIFT",
        "H2-ION",
        "H2-WIRE"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-ISO",
        "NC-VAC",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Requires matched |+V| = |-V| supply stability, full dielectric discharge rest periods, and statistical significance exceeding combined uncertainty ± sigma_DeltaF.",
      "unresolved_question": "Is any observed force strictly even in V with zero trapped-charge hysteresis across alternating polarity cycles?"
    },
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-FLIP",
      "control_name": "180° Physical Orientation Flip",
      "h0_prediction": "Zero true device-fixed thrust (F_device = 0 µN); lab-fixed environmental drifts remain invariant under DUT reversal.",
      "h1_prediction": "Genuine device-fixed force must invert cleanly in lab coordinates: F_lab(180°) = -F_lab(0°).",
      "h2_confounder_signature": "Thermal room gradients, floor tilt, pump vibration, and fixed feedthrough drag do not invert cleanly; off-center wall asymmetry changes if DUT position shifts.",
      "linked_missing_parameters": [
        "D_enclosure",
        "wiring_geometry"
      ],
      "non_unique_inference_qualification": "Clean sign inversion F_lab(180°) = -F_lab(0°) is a necessary but not sufficient condition for a device-fixed force; off-center wall asymmetry (H2-WALL), device-attached cable stiffness (H2-WIRE), or directional thermal outgassing (H2-DRIFT) can rotate partially or fully with the test article, so NC-FLIP alone is not uniquely diagnostic.",
      "observable_and_units": "Lab-frame force F_lab(0°) vs F_lab(180°) ± sigma_F (µN)",
      "pre_test_evidence_requirement": "Verified symmetric mounting fixture preserving center-of-mass and wall clearances at both 0° and 180° orientations.",
      "primary_confounders": [
        "H2-DRIFT",
        "H2-WALL"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-ISO",
        "NC-VAC",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Requires identical center-of-mass, cable routing, and wall clearances before and after 180° rotation, evaluated against combined uncertainty ± sigma_F.",
      "unresolved_question": "Does any candidate force invert cleanly in lab coordinates without shifting chamber-wall or cable geometry?"
    },
    {
      "case_specific_2d_model_caveat": "Qualification-preserving synthesis anchored to frozen V2 §5 (L170) and V2 DOM gate (tests/test_v2_browser_smoke.py L1144, L1709-1711): any modeled 2D N/m wall-clearance trend (including the separate accepted P1/V2 2D asymmetric_hv_80mm_bench n = 101 benchmark) is a case-specific 2D numerical trend, NOT a universal monotonicity theorem across arbitrary 3D geometries, does NOT establish universal monotonicity, and is NEVER equated with 3D µN balance measurements.",
      "control_id": "NC-WALL",
      "control_name": "Chamber Wall Clearance Sweep",
      "h0_prediction": "In the distant-wall limit (d_wall -> infinity), external electrostatic wall coupling vanishes (F_wall -> 0 µN). Separate 2D P1 benchmark analogue is strictly case-specific and never equated to 3D µN balance measurements.",
      "h1_prediction": "Internal-only claimed thrust should remain invariant within combined experimental uncertainty ± sigma_F once grounded walls are far enough away that external field coupling is negligible.",
      "h2_confounder_signature": "Qualification-preserving synthesis of frozen V2 §5 (L170) & explorer/v2_force_story_data.js (L2165): a measured reduction in µN balance force as grounded chamber walls move farther away — after controlling radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and cable routing and exceeding combined measurement uncertainty ± sigma_F — is consistent with, not uniquely diagnostic of, Boundary A <-> B capacitive image-charge coupling.",
      "linked_missing_parameters": [
        "D_enclosure"
      ],
      "non_unique_inference_qualification": "Moving grounded walls can simultaneously alter radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and feedthrough geometry; observed force reduction is consistent with, not uniquely diagnostic of, H2-WALL image-charge coupling and must be combined with NC-DUMMY and NC-ISO and full uncertainty propagation before attributing the mechanism.",
      "observable_and_units": "Measured balance force F_x(d_wall) ± sigma_F (µN) vs grounded enclosure clearance d_wall (m) (strictly separate from 2D N/m benchmark analogue)",
      "pre_test_evidence_requirement": "Calibrated enclosure-clearance metrology, simultaneous thermal/pumping/magnetic shielding controls, and companion NC-DUMMY and NC-ISO measurements.",
      "primary_confounders": [
        "H2-WALL"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-VAC"
      ],
      "uncertainty_requirement": "Any wall-clearance force dependence must exceed full combined experimental measurement uncertainty ± sigma_F with thermal view factors, pumping conductance, stray magnetic shielding, and cable routing controlled.",
      "unresolved_question": "Does observed force vary with grounded-enclosure clearance beyond ± sigma_F once thermal, pumping, magnetic, and routing confounders are controlled?"
    },
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-DUMMY",
      "control_name": "Symmetrical Zero-Asymmetry Dummy Load Control",
      "h0_prediction": "Both symmetric dummy and isolated asymmetric DUT produce zero propellantless thrust; any shared residual reflects common thermal, wire, or EMI systematics.",
      "h1_prediction": "Symmetric dummy has E_1^2 A_1 = E_2^2 A_2 -> F_H1_dummy = 0 µN, whereas asymmetric DUT should depart above combined uncertainty ± sigma_DeltaF.",
      "h2_confounder_signature": "Nonzero force on a symmetric dummy exposes Joule heating, thermal convection/outgassing, HV lead pull, or balance EMI pickup (H2-DRIFT / H2-WIRE).",
      "linked_missing_parameters": [
        "tan_delta",
        "wiring_geometry"
      ],
      "non_unique_inference_qualification": "Nonzero force on a symmetric dummy is consistent with, not uniquely diagnostic of, shared thermal, wire, or EMI artifacts; conversely, F_asym != F_dummy can still arise from geometry-dependent wall coupling (H2-WALL) or sharp-tip corona (H2-ION), so NC-DUMMY alone is not uniquely diagnostic of H1.",
      "observable_and_units": "Differential force F_asym - F_dummy ± sigma_DeltaF (µN) at matched mass, voltage, power dissipation, and capacitance",
      "pre_test_evidence_requirement": "Calibrated mass, capacitance, thermal-dissipation, and surface-area parity between asymmetric DUT and symmetric dummy article.",
      "primary_confounders": [
        "H2-DRIFT",
        "H2-WIRE"
      ],
      "required_co_controls": [
        "NC-FLIP",
        "NC-ISO",
        "NC-VAC",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Dummy must match spatial heat dissipation, total HV capacitance, and surface area; differential F_asym - F_dummy must exceed combined uncertainty ± sigma_DeltaF.",
      "unresolved_question": "Does any asymmetric DUT signal exceed a thermally and electrically matched symmetric dummy control beyond ± sigma_DeltaF?"
    },
    {
      "case_specific_2d_model_caveat": null,
      "control_id": "NC-ISO",
      "control_name": "Self-Contained Battery & Wireless Telemetry Isolation",
      "h0_prediction": "Eliminates external wire Lorentz/electrostatic forces crossing Boundary A; isolated DUT net force equals remaining chamber, radiation, or outgassing coupling only.",
      "h1_prediction": "True propellantless thrust must persist without external HV or power leads crossing Boundary A.",
      "h2_confounder_signature": "Force disappearance when external HV feedthroughs are removed exposes lead-wire Lorentz, electrostatic, or mechanical stiffness artifacts (H2-WIRE).",
      "linked_missing_parameters": [
        "wiring_geometry"
      ],
      "non_unique_inference_qualification": "Force disappearance upon lead removal is consistent with, not uniquely diagnostic of, H2-WIRE feedthrough artifacts; persistence under self-contained battery/wireless isolation does not eliminate chamber-wall image coupling (H2-WALL), thermal radiation, or on-board battery thermal drift (H2-DRIFT), so NC-ISO alone is not uniquely diagnostic.",
      "observable_and_units": "Isolated balance force F_isolated ± sigma_F (µN) with zero external HV/power leads crossing Boundary A",
      "pre_test_evidence_requirement": "Optical/RF telemetry link verification, on-board thermal monitoring, and recalibrated balance sensitivity under added mass.",
      "primary_confounders": [
        "H2-WIRE"
      ],
      "required_co_controls": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-VAC",
        "NC-WALL"
      ],
      "uncertainty_requirement": "Must account for added on-board mass (reduced balance sensitivity), internal battery heat dissipation, and full combined uncertainty ± sigma_F.",
      "unresolved_question": "Does any candidate signal survive complete removal of external HV/power leads crossing Boundary A beyond ± sigma_F?"
    }
  ],
  "num_blades": 1,
  "overall_readiness_status": "NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION",
  "parameters": [
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "25000 V (+25 kVDC patent nominal; supply up to +40 kVDC)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Nominal test voltage is +25 kVDC; power supply capability up to +40 kVDC.",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 25000,
      "modeling_surrogate_disclosure": null,
      "name": "Applied voltage difference Delta_V",
      "override_context": null,
      "patent_nominal_si": 25000,
      "planner_categories": [
        "electrical_input",
        "evidence_grade",
        "safety"
      ],
      "planner_value_si": 25000,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "Col. 14 / FIGS. 21-22 ('up to +40 kVDC', '+25 kV' test)",
      "source_reference_nominal_si": 25000,
      "symbol": "V",
      "units": "V"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "6.35 mm (0.25 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade height 0.25 in (6.35 mm).",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.00635,
      "modeling_surrogate_disclosure": null,
      "name": "Blade height (protrusion from distal base to proximal tip 100a)",
      "override_context": null,
      "patent_nominal_si": 0.00635,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00635,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('each blade being substantially 0.25 inches in height')",
      "source_reference_nominal_si": 0.00635,
      "symbol": "P",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "6.35 mm (0.25 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade spacing 0.25 in (6.35 mm) in multi-blade embodiment.",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.00635,
      "modeling_surrogate_disclosure": null,
      "name": "Blade pitch / inter-blade spacing",
      "override_context": null,
      "patent_nominal_si": 0.00635,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00635,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('spaced 0.25 inches apart')",
      "source_reference_nominal_si": 0.00635,
      "symbol": "N",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "1.27 mm (0.05 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade conductive thickness 0.05 in (1.27 mm).",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.00127,
      "modeling_surrogate_disclosure": null,
      "name": "Blade thickness / first electrode thickness",
      "override_context": null,
      "patent_nominal_si": 0.00127,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00127,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('The 0.05 inch thick blades 100')",
      "source_reference_nominal_si": 0.00127,
      "symbol": "T1",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "101.6 mm (4.0 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade length 4.0 in (101.6 mm).",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.1016,
      "modeling_surrogate_disclosure": null,
      "name": "Blade length along z (extrusion dimension Lz)",
      "override_context": null,
      "patent_nominal_si": 0.1016,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.1016,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('each blade being substantially four inches in length')",
      "source_reference_nominal_si": 0.1016,
      "symbol": "Q",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "6.35 mm (0.25 in patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Minimum inter-electrode gap 0.25 in (6.35 mm).",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.00635,
      "modeling_surrogate_disclosure": null,
      "name": "Inter-electrode gap spacing (proximal 100a to ground 102a)",
      "override_context": null,
      "patent_nominal_si": 0.00635,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00635,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "FIG. 5 / FIG. 21 ('gap between surfaces 100a and 102a was 0.25 inches')",
      "source_reference_nominal_si": 0.00635,
      "symbol": "S",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "12.7 mm (0.50 in derived S + P)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Derived sum of gap S (0.25 in) and blade height P (0.25 in) = 0.50 in (12.7 mm).",
      "missing_info_status": "DERIVED_FROM_PATENT_NOMINALS",
      "model_consumed_si": 0.0127,
      "modeling_surrogate_disclosure": null,
      "name": "Distal separation distance (distal base front to ground 102a)",
      "override_context": null,
      "patent_nominal_si": 0.0127,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.0127,
      "provenance_category": "DERIVED_FROM_PATENT",
      "source_citation": "FIGS. 2, 3, 5, 21 (Derived relation S1 = S + P = 0.50 inches)",
      "source_reference_nominal_si": 0.0127,
      "symbol": "S1",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "13.97 mm (0.55 in derived S1 + T1)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Derived core depth S + P + T1 = 0.55 in (13.97 mm).",
      "missing_info_status": "DERIVED_FROM_PATENT_NOMINALS",
      "model_consumed_si": 0.01397,
      "modeling_surrogate_disclosure": null,
      "name": "Total electrode assembly core depth along x",
      "override_context": null,
      "patent_nominal_si": 0.01397,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.01397,
      "provenance_category": "DERIVED_FROM_PATENT",
      "source_citation": "FIGS. 2, 3, 5 (Derived relation T = S1 + T1 = 0.55 inches)",
      "source_reference_nominal_si": 0.01397,
      "symbol": "T",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "0.25 mm (external copper-tape thickness estimate)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Copper tape thickness not quantified in patent text; external engineering estimate 0.25 mm.",
      "missing_info_status": "UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE",
      "model_consumed_si": 0.00025,
      "modeling_surrogate_disclosure": null,
      "name": "Second electrode (ground plane) thickness",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade"
      ],
      "planner_value_si": 0.00025,
      "provenance_category": "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
      "source_citation": "FIG. 21 ('copper tape that only covered the electrode area')",
      "source_reference_nominal_si": 0.00025,
      "symbol": "T2",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "1.27 mm (derived M = T1, untapered rectangular assumption)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "For rectangular blade profile without taper, proximal tip width M equals T1 = 1.27 mm.",
      "missing_info_status": "DERIVED_ASSUMES_UNTAPERED_PROFILE",
      "model_consumed_si": 0.00127,
      "modeling_surrogate_disclosure": null,
      "name": "Width of proximal electrode tip 100a",
      "override_context": null,
      "patent_nominal_si": 0.00127,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.00127,
      "provenance_category": "DERIVED_FROM_PATENT",
      "source_citation": "FIGS. 2, 3, 5 (Derived from rectangular blade thickness M = T1)",
      "source_reference_nominal_si": 0.00127,
      "symbol": "M",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "0 m (centered baseline modeling assumption)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Lateral electrode offset/overlap between 100a and 102a edges; symmetric centered alignment assumed in baseline (O = 0.0 m). Distinct from ground plane width W_gnd = 2.0 in.",
      "missing_info_status": "MODELING_ASSUMPTION_UNBOUNDED",
      "model_consumed_si": 0,
      "modeling_surrogate_disclosure": null,
      "name": "Lateral electrode offset / overlap",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0,
      "provenance_category": "MODELING_ASSUMPTION",
      "source_citation": "FIGS. 2, 3, 5 (Symbol O: lateral offset between electrode edges)",
      "source_reference_nominal_si": 0,
      "symbol": "O",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "PUBLISHED HYPOTHESIS"
      ],
      "display_value": "50.8 mm (2.0 in initial copper tape patent nominal)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Second electrode 102a width 2.0 inches (50.8 mm) initial copper tape in FIG. 21 (tested up to 3.0 in). Distinct from electrode offset O.",
      "missing_info_status": "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED",
      "model_consumed_si": 0.0508,
      "modeling_surrogate_disclosure": null,
      "name": "Ground plane (second electrode 102a) lateral width",
      "override_context": null,
      "patent_nominal_si": 0.0508,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.0508,
      "provenance_category": "PATENT_EXPLICIT_VALUE",
      "source_citation": "Col. 14 / FIG. 21 ('two inches wide copper tape')",
      "source_reference_nominal_si": 0.0508,
      "symbol": "W_gnd",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "25 mm (enclosure clearance modeling assumption)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Clearance from electrodes to outer grounded shield box; modeled at 25 mm (and swept in sensitivity studies).",
      "missing_info_status": "MODELING_ASSUMPTION_UNBOUNDED",
      "model_consumed_si": 0.025,
      "modeling_surrogate_disclosure": null,
      "name": "Dielectric extent / enclosure clearance margin",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "environment",
        "evidence_grade"
      ],
      "planner_value_si": 0.025,
      "provenance_category": "MODELING_ASSUMPTION",
      "source_citation": "FIGS. 2, 3, 5, 21 (Symbol U margin)",
      "source_reference_nominal_si": 0.025,
      "symbol": "U",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "30 mm (single-stage FIGS. 4-8 schematic modeling assumption)",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "30 mm width assumed for single-blade FIGS. 4-8 schematic; 57.15 mm (2.25 in) for 9-blade FIG. 21 article.",
      "missing_info_status": "MODELING_ASSUMPTION_UNBOUNDED",
      "model_consumed_si": 0.03,
      "modeling_surrogate_disclosure": null,
      "name": "Base plate lateral width (distal electrode 101a width)",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": 0.03,
      "provenance_category": "MODELING_ASSUMPTION",
      "source_citation": "FIGS. 4-8 single-stage schematic / FIG. 21 9-blade span",
      "source_reference_nominal_si": 0.03,
      "symbol": "W_base",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "1 (vacuum schematic baseline override)",
      "is_override_from_source_reference_nominal": true,
      "known_limitations": "Specific epoxy formulation omitted in patent; generic high-voltage potting epoxy is ~3.5-4.5 (1.0 in vacuum schematic).",
      "missing_info_status": "UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE",
      "model_consumed_si": 1,
      "modeling_surrogate_disclosure": null,
      "name": "Dielectric material relative permittivity",
      "override_context": {
        "consumed_value_si": 1,
        "embodiment_id": "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC",
        "override_reason": "Single-stage FIGS. 4-8 schematic uses vacuum baseline (1) overriding FIG. 21 epoxy estimate (3.8)",
        "source_reference_nominal_si": 3.8
      },
      "patent_nominal_si": null,
      "planner_categories": [
        "dielectric",
        "evidence_grade"
      ],
      "planner_value_si": 1,
      "provenance_category": "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
      "source_citation": "Col. 14 / FIG. 21 ('filled with high voltage epoxy dielectric')",
      "source_reference_nominal_si": 3.8,
      "symbol": "epsilon_r",
      "units": "dimensionless"
    },
    {
      "blocks_physical_specification": true,
      "charter_categories": [
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER"
      ],
      "display_value": "UNKNOWN / OMITTED IN PATENT",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Blade tip sharpness / curvature radius omitted in patent; modeled as rectangular grid cells.",
      "missing_info_status": "OMITTED_IN_PATENT_UNKNOWN",
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": null,
      "name": "Blade tip edge fillet radius",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "confounders",
        "electrode_assembly",
        "evidence_grade",
        "geometry"
      ],
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_citation": "Not specified in patent text (omitted)",
      "source_reference_nominal_si": null,
      "symbol": "r_tip",
      "units": "m"
    },
    {
      "blocks_physical_specification": true,
      "charter_categories": [
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER"
      ],
      "display_value": "UNKNOWN / OMITTED IN PATENT",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Dielectric loss factor and volume/surface conductivity omitted in patent specification.",
      "missing_info_status": "OMITTED_IN_PATENT_UNKNOWN",
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": null,
      "name": "Dielectric loss tangent / bulk DC leakage conductivity",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "confounders",
        "dielectric",
        "evidence_grade"
      ],
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_citation": "Not specified in patent text (omitted)",
      "source_reference_nominal_si": null,
      "symbol": "tan_delta",
      "units": "dimensionless"
    },
    {
      "blocks_physical_specification": true,
      "charter_categories": [
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER"
      ],
      "display_value": "UNKNOWN / OMITTED IN PATENT",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Exact dimensions and clearances of ITO-coated PET box and plastic bag omitted in patent.",
      "missing_info_status": "OMITTED_IN_PATENT_UNKNOWN",
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": {
        "note": "Frozen exodus_patent_geometry.py assigns a 0.025 m default enclosure margin surrogate solely for domain construction; exact physical ITO-lined box dimensions and stand clearances are omitted in US11511891B2.",
        "surrogate_scope": "NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC",
        "surrogate_value_si": 0.025,
        "units": "m"
      },
      "name": "ITO-lined box dimensions and pendulum stand clearances",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "confounders",
        "environment",
        "evidence_grade"
      ],
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_citation": "FIG. 21 ('transparent box lined with ITO-coated PET film that was grounded')",
      "source_reference_nominal_si": null,
      "symbol": "D_enclosure",
      "units": "m"
    },
    {
      "blocks_physical_specification": true,
      "charter_categories": [
        "UNVERIFIED NUMERICAL OUTPUT",
        "WHAT-IF PARAMETER"
      ],
      "display_value": "UNKNOWN / OMITTED IN PATENT",
      "is_override_from_source_reference_nominal": false,
      "known_limitations": "Lead wire diameter, stiffness, insulation, and routing omitted in patent.",
      "missing_info_status": "OMITTED_IN_PATENT_UNKNOWN",
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": null,
      "name": "High voltage lead wire routing and feedthroughs",
      "override_context": null,
      "patent_nominal_si": null,
      "planner_categories": [
        "confounders",
        "electrical_input",
        "evidence_grade",
        "safety"
      ],
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_citation": "FIG. 21 ('wire carrying V+ was connected... through the back of the device')",
      "source_reference_nominal_si": null,
      "symbol": "wiring_geometry",
      "units": "m"
    }
  ],
  "planner_categories": [
    {
      "category_id": "geometry",
      "category_label": "Geometry",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP"
      ],
      "linked_symbols": [
        "M",
        "N",
        "O",
        "P",
        "Q",
        "S",
        "S1",
        "T",
        "T1",
        "W_base",
        "W_gnd",
        "r_tip"
      ],
      "missing_input_and_safety_boundary": "r_tip strictly null (UNKNOWN / OMITTED IN PATENT); zero machining tolerances or CAD/STEP fabrication drawings.",
      "recorded_scope_summary": "Patent/figure reference, nominal SI dimensions, derived relations (S1, T, M), blade count (num_blades), explicit tolerance omissions, and uncertain/omitted geometry."
    },
    {
      "category_id": "electrode_assembly",
      "category_label": "Electrode assembly",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-POL"
      ],
      "linked_symbols": [
        "N",
        "P",
        "Q",
        "T1",
        "T2",
        "W_base",
        "W_gnd",
        "r_tip"
      ],
      "missing_input_and_safety_boundary": "Copper-tape thickness T2 flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); no assembly sequence or fabrication recipe.",
      "recorded_scope_summary": "Conductor roles (proximal tips 100a, distal base 101a, ground 102a), embodiment blade count (9 in FIG. 21; 1 in FIGS. 4-8), and unspecified finish, mounts, and connections."
    },
    {
      "category_id": "dielectric",
      "category_label": "Dielectric",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-POL"
      ],
      "linked_symbols": [
        "epsilon_r",
        "tan_delta"
      ],
      "missing_input_and_safety_boundary": "tan_delta strictly null; epsilon_r flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); zero epoxy mixing, potting, or curing instructions.",
      "recorded_scope_summary": "Cited potting medium ('high voltage epoxy' in FIG. 21; vacuum schematic in FIGS. 4-8), external permittivity estimate (epsilon_r), and omitted loss tangent, conductivity, and breakdown properties."
    },
    {
      "category_id": "electrical_input",
      "category_label": "Electrical input",
      "linked_control_ids": [
        "NC-ISO",
        "NC-POL"
      ],
      "linked_symbols": [
        "V",
        "wiring_geometry"
      ],
      "missing_input_and_safety_boundary": "Patent nominal +25 kV is PUBLISHED HYPOTHESIS claim, not calibrated test telemetry; zero HV supply hookup or energization procedures.",
      "recorded_scope_summary": "Cited nominal DC test potential (V = 25000 V; supply up to +40 kVDC) and omitted ripple, ramp rate, polarity dwell, and leakage current limits."
    },
    {
      "category_id": "environment",
      "category_label": "Environment",
      "linked_control_ids": [
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "U"
      ],
      "missing_input_and_safety_boundary": "D_enclosure strictly null (UNKNOWN / OMITTED IN PATENT; 0.025 m modeling surrogate strictly segregated); U flagged MODELING_ASSUMPTION; zero vacuum-chamber fabrication plans.",
      "recorded_scope_summary": "Atmospheric air versus high-vacuum regime distinction, grounded conductive ITO/chamber walls, clearances, and ground paths."
    },
    {
      "category_id": "instrumentation",
      "category_label": "Instrumentation",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [],
      "missing_input_and_safety_boundary": "Peer-reviewed literature benchmarks tagged EXPERIMENTAL MEASUREMENT; apparatus-specific calibration remains PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED.",
      "recorded_scope_summary": "Required observable types (balance force µN, leakage current µA, pressure Torr/Pa, temperature), combined uncertainty ± sigma_F requirement, and peer-reviewed benchmark (Tajmar & Schreiber 2020 ±0.3 mg ≈ ±3 µN under studied configurations)."
    },
    {
      "category_id": "confounders",
      "category_label": "Confounders",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "r_tip",
        "tan_delta",
        "wiring_geometry"
      ],
      "missing_input_and_safety_boundary": "Preserves non-unique inference qualification on every control and frozen V2 §5 NC-WALL caveats (§4.1-§4.2).",
      "recorded_scope_summary": "All four competing ordinary mechanisms (H2-ION, H2-WIRE, H2-WALL, H2-DRIFT) mapped to all six null controls (NC-VAC through NC-ISO)."
    },
    {
      "category_id": "evidence_grade",
      "category_label": "Evidence grade",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "M",
        "N",
        "O",
        "P",
        "Q",
        "S",
        "S1",
        "T",
        "T1",
        "T2",
        "U",
        "V",
        "W_base",
        "W_gnd",
        "epsilon_r",
        "r_tip",
        "tan_delta",
        "wiring_geometry"
      ],
      "missing_input_and_safety_boundary": "Distinguishes established models, patent hypotheses, external estimates/assumptions, literature measurements, omitted unknowns, and unexecuted future observations.",
      "recorded_scope_summary": "Canonical 5-category Scientific Charter epistemic labels, 5-category parameter provenance taxonomy, and qualitative fail-closed governance statuses."
    },
    {
      "category_id": "safety",
      "category_label": "Safety",
      "linked_control_ids": [
        "NC-ISO",
        "NC-POL",
        "NC-VAC"
      ],
      "linked_symbols": [
        "V",
        "wiring_geometry"
      ],
      "missing_input_and_safety_boundary": "Explicitly requires independent qualified HV, electrical, mechanical, and institutional laboratory safety review; zero safety certification claims.",
      "recorded_scope_summary": "Mandatory non-removable high-voltage and experimental-laboratory safety review disclaimer across all views and exports."
    }
  ],
  "research_readiness_checklist": [
    {
      "blocks_experimental_interpretation": false,
      "charter_category": "ESTABLISHED MODEL",
      "evidence_realm": "THEORETICAL_PREDICTION_ESTABLISHED_MODEL",
      "item_id": "RR-01",
      "linked_control_ids": [
        "NC-POL",
        "NC-WALL"
      ],
      "linked_symbols": [
        "V"
      ],
      "readiness_status": "REFERENCE_ONLY_NOT_DUT_MEASUREMENT",
      "summary": "Accepted P0/P1 Maxwell stress accounting establishes closed-system momentum conservation (1D N and 2D N/m benchmarks strictly segregated from 3D apparatus).",
      "title": "Conventional Electrostatics Conservation Law (H0)"
    },
    {
      "blocks_experimental_interpretation": true,
      "charter_category": "UNVERIFIED NUMERICAL OUTPUT",
      "evidence_realm": "SCOPED_NUMERICAL_BASELINE_UNRESOLVED",
      "item_id": "RR-02",
      "linked_control_ids": [
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "U",
        "W_base",
        "epsilon_r"
      ],
      "readiness_status": "BLOCKED_BY_UNRESOLVED_COMPUTATIONAL_UNCERTAINTY",
      "summary": "Merged P2 R18 computational baseline remains NOT RESOLVED with null combined RSS/linear uncertainty totals; computational outputs are excluded from Explorer V3.",
      "title": "Scoped P2 Computational Resolution Status"
    },
    {
      "blocks_experimental_interpretation": true,
      "charter_category": "PUBLISHED HYPOTHESIS",
      "evidence_realm": "PUBLISHED_PATENT_HYPOTHESIS",
      "item_id": "RR-03",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-POL"
      ],
      "linked_symbols": [
        "M",
        "N",
        "P",
        "Q",
        "S",
        "S1",
        "T",
        "T1",
        "V",
        "W_gnd"
      ],
      "readiness_status": "REQUIRED_BEFORE_ANY_PHYSICAL_TESTING",
      "summary": "US11511891B2 Eqs. (4) and (11) carry unresolved proof obligations (docs/EXODUS_MODEL_CONTRACT.md); patent grant is not experimental validation.",
      "title": "Published Patent Proposition & Contested Derivations (H1)"
    },
    {
      "blocks_experimental_interpretation": false,
      "charter_category": "EXPERIMENTAL MEASUREMENT",
      "evidence_realm": "PEER_REVIEWED_LITERATURE_MEASUREMENT",
      "item_id": "RR-04",
      "linked_control_ids": [
        "NC-VAC"
      ],
      "linked_symbols": [],
      "readiness_status": "REFERENCE_ONLY_NOT_DUT_MEASUREMENT",
      "summary": "Tajmar & Schreiber (2020, J. Electrostat. 107, 103477) reports null force bounds down to ±0.3 mg ≈ ±3 µN under studied high-vacuum configurations; not a measurement of the cited Exodus article.",
      "title": "Peer-Reviewed Laboratory Null Benchmark"
    },
    {
      "blocks_experimental_interpretation": true,
      "charter_category": "WHAT-IF PARAMETER",
      "evidence_realm": "UNKNOWN_OMITTED_PARAMETER",
      "item_id": "RR-05",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "r_tip",
        "tan_delta",
        "wiring_geometry"
      ],
      "readiness_status": "BLOCKED_BY_OMITTED_PHYSICAL_PARAMETERS",
      "summary": "r_tip, tan_delta, D_enclosure, and wiring_geometry are omitted in US11511891B2 (planner_value_si = null), blocking any closed physical specification or confounder bound.",
      "title": "Four Patent-Omitted Physical Parameters"
    },
    {
      "blocks_experimental_interpretation": true,
      "charter_category": "UNVERIFIED NUMERICAL OUTPUT",
      "evidence_realm": "PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED",
      "item_id": "RR-06",
      "linked_control_ids": [
        "NC-DUMMY",
        "NC-FLIP",
        "NC-ISO",
        "NC-POL",
        "NC-VAC",
        "NC-WALL"
      ],
      "linked_symbols": [
        "D_enclosure",
        "r_tip",
        "tan_delta",
        "wiring_geometry"
      ],
      "readiness_status": "NOT_AUTHORIZED_PROVISIONAL_PLAN_ONLY",
      "summary": "All six null controls (NC-VAC through NC-ISO) with combined uncertainty ± sigma_F and independent HV/laboratory safety review remain unexecuted and unauthorized.",
      "title": "Proposed Discriminating Null-Control Campaign (Unexecuted)"
    }
  ],
  "schema_version": "v3.0",
  "source_provenance": {
    "computational_outputs_ingested": false,
    "frozen_kernel_blobs": {
      "docs/V1_SOLVER_INTEGRATION_SPEC.md": "3ccf8ae0e8caa4d367d93eddd173dda98a13f00a",
      "docs/V2_FORCE_STORY_SPEC.md": "7d4b66be574b937f3750d135f351d3b1e6e3f142",
      "electrostatics_baseline.py": "97f65dfa25db7730323edd5e52c98b17371fdeaa",
      "electrostatics_numerics.py": "a29f1f3a55946f33760179677dd3dbeb6a2ebde2"
    },
    "p2_r18_documentary_citation": {
      "canonical_payload_sha256": "e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e",
      "evidence_path": "docs/evidence/p2_r18_full_article_evidence.json",
      "raw_file_sha256": "993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571",
      "review_url": "https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6265903736"
    },
    "patent_geometry_source_blob_sha1": "18ae4dc40c59dbaaa6a985c6260f9435daa4e272",
    "patent_geometry_source_path": "exodus_patent_geometry.py",
    "planner_asset_projection_sha256": "4d9973ca1f09ffe225680a79af8e6b88777f81ef09b670e62b7084d857afbd1d",
    "repository": "aguacatero/scalar-wave-viz",
    "source_commit_sha": "1111111111111111111111111111111111111111",
    "v3_spec_blob_sha1": "2222222222222222222222222222222222222222",
    "v3_spec_path": "docs/V3_TEST_ARTICLE_PLANNER_SPEC.md"
  }
}
````
<!-- END_NORMATIVE_FIXTURE: G-FULL-FIGS48-EXPORT-JSON -->

#### 6.5.5 `G-FULL-FIG21-EXPORT-MD` — Complete `V3-CANON-MD-1.0` Markdown Research Plan (`FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE`, rendered from §6.5.3)

- **Full Serialized Payload:** `33550` UTF-8 bytes — SHA-256 `6d19da1e51b416e65c6b799708c94e94c1f6101525a3fdf086f1edb94ca743fe`

<!-- BEGIN_NORMATIVE_FIXTURE: G-FULL-FIG21-EXPORT-MD -->
````markdown
# V3 Provisional Research Plan — US11511891B2 FIG. 21 Nine-Blade Epoxy Test Article (NOT A MANUFACTURING SPECIFICATION)

> PROVISIONAL RESEARCH PLAN ONLY — NOT A MANUFACTURING SPECIFICATION, FABRICATION DRAWING, OPERATIONAL HIGH-VOLTAGE PROCEDURE, OR SAFETY CERTIFICATION. High-voltage electrostatic apparatuses (e.g., 25–40 kVDC) present severe lethal shock, arc-flash, stored-energy capacitor discharge, X-ray/corona ozone, and dielectric-breakdown hazards. Any future physical laboratory evaluation requires independent qualified electrical-engineering, mechanical, and institutional laboratory/high-voltage safety review and approval. P2 computational resolution remains NOT RESOLVED, and whole-body thrust is NOT MEASURED / NOT ESTABLISHED.

## 1. Source & Governance Provenance

- **Export Kind:** `PROVISIONAL_RESEARCH_PLAN_NOT_MANUFACTURING_SPEC`
- **Repository:** `aguacatero/scalar-wave-viz`
- **Embodiment ID:** `FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE`
- **Blade Count:** `9`
- **Schema Version:** `v3.0`
- **Source Commit SHA:** `1111111111111111111111111111111111111111`
- **V3-Spec Path:** `docs/V3_TEST_ARTICLE_PLANNER_SPEC.md`
- **V3-Spec Blob SHA-1:** `2222222222222222222222222222222222222222`
- **Patent Geometry Source:** `exodus_patent_geometry.py`
- **Patent Geometry Blob SHA-1:** `18ae4dc40c59dbaaa6a985c6260f9435daa4e272`
- **Computational Outputs Ingested:** `false`
- **Planner Asset Projection SHA-256:** `9d0857d5c8386c4e9b85d4207f6b0805b98a80cc2dab7560c41631e64d7d30c4`
- **Export Payload SHA-256:** `8d7483d3c184b44c5f0061e4a157ac0d50b75c59ed2da66b33b751ed5f7ebd7c`
- **P2 R18 Documentary Citation:** `docs/evidence/p2_r18_full_article_evidence.json | payload e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e | raw 993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571 | https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6265903736`
- **Frozen Kernel & Spec Blobs:**
  - `docs/V1_SOLVER_INTEGRATION_SPEC.md`: `3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`
  - `docs/V2_FORCE_STORY_SPEC.md`: `7d4b66be574b937f3750d135f351d3b1e6e3f142`
  - `electrostatics_baseline.py`: `97f65dfa25db7730323edd5e52c98b17371fdeaa`
  - `electrostatics_numerics.py`: `a29f1f3a55946f33760179677dd3dbeb6a2ebde2`

## 2. Scientific Limitations, Governance Disclosures & Contested Derivations

### 2.1 Governance Disclosures

| Field | Machine Value | Display / Status |
| --- | --- | --- |
| p2_computational_resolution_code | NOT_RESOLVED | P2 Computational Resolution: NOT RESOLVED |
| whole_body_thrust_code | NOT_MEASURED_NOT_ESTABLISHED | WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED |
| combined_uncertainty_rss_n | null | Fail-closed null (never coerced to 0 or replaced by partial diagnostics) |
| conservative_uncertainty_linear_n | null | Fail-closed null (never coerced to 0 or replaced by partial diagnostics) |
| qualification_mode | PRODUCTION_STRICT_REGISTRY_CERTIFICATION | Strict fail-closed registry qualification preserved untouched |
| covariance_exception_enabled | false | COVARIANCE_EXCEPTION_ENABLED = False |
| v2_ui_3d_exodus_literal_preserved | PENDING_SCIENTIFIC_ACCEPTANCE | Frozen V2 UI literal preserved untouched |
| explorer_p2_computational_integration_status | NOT_AUTHORIZED | Owner prohibition against P2 computational output integration into Explorer |
| physical_propulsion_validation_established | false | Computational acceptance and patent grants are not experimental validation |
| eq4_eq11_proof_obligations_preserved | true | Paired with substantive Eq. 4 and Eq. 11 contested-derivation obligations below |

### 2.2 Contested-Derivation Proof Obligations (Eq. 4 & Eq. 11)

| Equation | Disposition | Source Contract | Substantive Proof-Obligation Summary |
| --- | --- | --- | --- |
| US11511891B2_EQ_4 | CONTESTED_DERIVATION_PROOF_OBLIGATION | docs/EXODUS_MODEL_CONTRACT.md | Stationary action (delta integral L dt = 0) yields dynamical equations of motion along time trajectories; it does not establish pointwise spatial energy invariance d(U_t) = 0 across configuration displacements and omits power-supply electrical work (dW = V dQ) and structural reaction forces. |
| US11511891B2_EQ_11 | PUBLISHED_HYPOTHESIS | docs/EXODUS_MODEL_CONTRACT.md | Claimed force F = epsilon_0 (E_2^2 A_2 - E_1^2 A_1) omits the standard Maxwell stress factor of 1/2 in T_n = (1/2) epsilon_0 E_n^2 and evaluates only two opposed electrode faces while omitting lateral/rear surfaces, feedthroughs, solid dielectric polarization stress, structural mount reactions, and return flux to external grounded boundaries. |

## 3. Nine-Category Provisional Planner Coverage

| Category ID | Label | Linked Symbols | Linked Controls | Recorded Scope Summary | Missing-Input & Safety Boundary |
| --- | --- | --- | --- | --- | --- |
| geometry | Geometry | M, N, O, P, Q, S, S1, T, T1, W_base, W_gnd, r_tip | NC-DUMMY, NC-FLIP | Patent/figure reference, nominal SI dimensions, derived relations (S1, T, M), blade count (num_blades), explicit tolerance omissions, and uncertain/omitted geometry. | r_tip strictly null (UNKNOWN / OMITTED IN PATENT); zero machining tolerances or CAD/STEP fabrication drawings. |
| electrode_assembly | Electrode assembly | N, P, Q, T1, T2, W_base, W_gnd, r_tip | NC-DUMMY, NC-POL | Conductor roles (proximal tips 100a, distal base 101a, ground 102a), embodiment blade count (9 in FIG. 21; 1 in FIGS. 4-8), and unspecified finish, mounts, and connections. | Copper-tape thickness T2 flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); no assembly sequence or fabrication recipe. |
| dielectric | Dielectric | epsilon_r, tan_delta | NC-DUMMY, NC-POL | Cited potting medium ('high voltage epoxy' in FIG. 21; vacuum schematic in FIGS. 4-8), external permittivity estimate (epsilon_r), and omitted loss tangent, conductivity, and breakdown properties. | tan_delta strictly null; epsilon_r flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); zero epoxy mixing, potting, or curing instructions. |
| electrical_input | Electrical input | V, wiring_geometry | NC-ISO, NC-POL | Cited nominal DC test potential (V = 25000 V; supply up to +40 kVDC) and omitted ripple, ramp rate, polarity dwell, and leakage current limits. | Patent nominal +25 kV is PUBLISHED HYPOTHESIS claim, not calibrated test telemetry; zero HV supply hookup or energization procedures. |
| environment | Environment | D_enclosure, U | NC-VAC, NC-WALL | Atmospheric air versus high-vacuum regime distinction, grounded conductive ITO/chamber walls, clearances, and ground paths. | D_enclosure strictly null (UNKNOWN / OMITTED IN PATENT; 0.025 m modeling surrogate strictly segregated); U flagged MODELING_ASSUMPTION; zero vacuum-chamber fabrication plans. |
| instrumentation | Instrumentation | none | NC-DUMMY, NC-FLIP, NC-ISO, NC-POL, NC-VAC, NC-WALL | Required observable types (balance force µN, leakage current µA, pressure Torr/Pa, temperature), combined uncertainty ± sigma_F requirement, and peer-reviewed benchmark (Tajmar & Schreiber 2020 ±0.3 mg ≈ ±3 µN under studied configurations). | Peer-reviewed literature benchmarks tagged EXPERIMENTAL MEASUREMENT; apparatus-specific calibration remains PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED. |
| confounders | Confounders | D_enclosure, r_tip, tan_delta, wiring_geometry | NC-DUMMY, NC-FLIP, NC-ISO, NC-POL, NC-VAC, NC-WALL | All four competing ordinary mechanisms (H2-ION, H2-WIRE, H2-WALL, H2-DRIFT) mapped to all six null controls (NC-VAC through NC-ISO). | Preserves non-unique inference qualification on every control and frozen V2 §5 NC-WALL caveats (§4.1-§4.2). |
| evidence_grade | Evidence grade | D_enclosure, M, N, O, P, Q, S, S1, T, T1, T2, U, V, W_base, W_gnd, epsilon_r, r_tip, tan_delta, wiring_geometry | NC-DUMMY, NC-FLIP, NC-ISO, NC-POL, NC-VAC, NC-WALL | Canonical 5-category Scientific Charter epistemic labels, 5-category parameter provenance taxonomy, and qualitative fail-closed governance statuses. | Distinguishes established models, patent hypotheses, external estimates/assumptions, literature measurements, omitted unknowns, and unexecuted future observations. |
| safety | Safety | V, wiring_geometry | NC-ISO, NC-POL, NC-VAC | Mandatory non-removable high-voltage and experimental-laboratory safety review disclaimer across all views and exports. | Explicitly requires independent qualified HV, electrical, mechanical, and institutional laboratory safety review; zero safety certification claims. |

## 4. Parameter Provenance Ledger (19 Parameters)

| Symbol | Name | SI Units | Provenance Category | Charter Categories | Planner Categories | Source Ref Nominal (SI) | Patent Nominal (SI) | Model Consumed (SI) | Planner Value (SI) | Display Value | Missing-Info Status | Blocks Physical Spec | Override | Modeling Surrogate | Source Citation | Known Limitations |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| V | Applied voltage difference Delta_V | V | PATENT_EXPLICIT_VALUE | PUBLISHED HYPOTHESIS | electrical_input, evidence_grade, safety | 25000 | 25000 | 25000 | 25000 | 25000 V (+25 kVDC patent nominal; supply up to +40 kVDC) | PARTIALLY_SPECIFIED_TOLERANCES_OMITTED | false | false | null | Col. 14 / FIGS. 21-22 ('up to +40 kVDC', '+25 kV' test) | Nominal test voltage is +25 kVDC; power supply capability up to +40 kVDC. |
| P | Blade height (protrusion from distal base to proximal tip 100a) | m | PATENT_EXPLICIT_VALUE | PUBLISHED HYPOTHESIS | electrode_assembly, evidence_grade, geometry | 0.00635 | 0.00635 | 0.00635 | 0.00635 | 6.35 mm (0.25 in patent nominal) | PARTIALLY_SPECIFIED_TOLERANCES_OMITTED | false | false | null | FIG. 5 / FIG. 21 ('each blade being substantially 0.25 inches in height') | Blade height 0.25 in (6.35 mm). |
| N | Blade pitch / inter-blade spacing | m | PATENT_EXPLICIT_VALUE | PUBLISHED HYPOTHESIS | electrode_assembly, evidence_grade, geometry | 0.00635 | 0.00635 | 0.00635 | 0.00635 | 6.35 mm (0.25 in patent nominal) | PARTIALLY_SPECIFIED_TOLERANCES_OMITTED | false | false | null | FIG. 5 / FIG. 21 ('spaced 0.25 inches apart') | Blade spacing 0.25 in (6.35 mm) in multi-blade embodiment. |
| T1 | Blade thickness / first electrode thickness | m | PATENT_EXPLICIT_VALUE | PUBLISHED HYPOTHESIS | electrode_assembly, evidence_grade, geometry | 0.00127 | 0.00127 | 0.00127 | 0.00127 | 1.27 mm (0.05 in patent nominal) | PARTIALLY_SPECIFIED_TOLERANCES_OMITTED | false | false | null | FIG. 5 / FIG. 21 ('The 0.05 inch thick blades 100') | Blade conductive thickness 0.05 in (1.27 mm). |
| Q | Blade length along z (extrusion dimension Lz) | m | PATENT_EXPLICIT_VALUE | PUBLISHED HYPOTHESIS | electrode_assembly, evidence_grade, geometry | 0.1016 | 0.1016 | 0.1016 | 0.1016 | 101.6 mm (4.0 in patent nominal) | PARTIALLY_SPECIFIED_TOLERANCES_OMITTED | false | false | null | FIG. 5 / FIG. 21 ('each blade being substantially four inches in length') | Blade length 4.0 in (101.6 mm). |
| S | Inter-electrode gap spacing (proximal 100a to ground 102a) | m | PATENT_EXPLICIT_VALUE | PUBLISHED HYPOTHESIS | evidence_grade, geometry | 0.00635 | 0.00635 | 0.00635 | 0.00635 | 6.35 mm (0.25 in patent nominal) | PARTIALLY_SPECIFIED_TOLERANCES_OMITTED | false | false | null | FIG. 5 / FIG. 21 ('gap between surfaces 100a and 102a was 0.25 inches') | Minimum inter-electrode gap 0.25 in (6.35 mm). |
| S1 | Distal separation distance (distal base front to ground 102a) | m | DERIVED_FROM_PATENT | PUBLISHED HYPOTHESIS | evidence_grade, geometry | 0.0127 | 0.0127 | 0.0127 | 0.0127 | 12.7 mm (0.50 in derived S + P) | DERIVED_FROM_PATENT_NOMINALS | false | false | null | FIGS. 2, 3, 5, 21 (Derived relation S1 = S + P = 0.50 inches) | Derived sum of gap S (0.25 in) and blade height P (0.25 in) = 0.50 in (12.7 mm). |
| T | Total electrode assembly core depth along x | m | DERIVED_FROM_PATENT | PUBLISHED HYPOTHESIS | evidence_grade, geometry | 0.01397 | 0.01397 | 0.01397 | 0.01397 | 13.97 mm (0.55 in derived S1 + T1) | DERIVED_FROM_PATENT_NOMINALS | false | false | null | FIGS. 2, 3, 5 (Derived relation T = S1 + T1 = 0.55 inches) | Derived core depth S + P + T1 = 0.55 in (13.97 mm). |
| T2 | Second electrode (ground plane) thickness | m | EXTERNAL_ESTIMATE_FOR_UNSPECIFIED | WHAT-IF PARAMETER | electrode_assembly, evidence_grade | 0.00025 | null | 0.00025 | 0.00025 | 0.25 mm (external copper-tape thickness estimate) | UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE | false | false | null | FIG. 21 ('copper tape that only covered the electrode area') | Copper tape thickness not quantified in patent text; external engineering estimate 0.25 mm. |
| M | Width of proximal electrode tip 100a | m | DERIVED_FROM_PATENT | PUBLISHED HYPOTHESIS | evidence_grade, geometry | 0.00127 | 0.00127 | 0.00127 | 0.00127 | 1.27 mm (derived M = T1, untapered rectangular assumption) | DERIVED_ASSUMES_UNTAPERED_PROFILE | false | false | null | FIGS. 2, 3, 5 (Derived from rectangular blade thickness M = T1) | For rectangular blade profile without taper, proximal tip width M equals T1 = 1.27 mm. |
| O | Lateral electrode offset / overlap | m | MODELING_ASSUMPTION | WHAT-IF PARAMETER | evidence_grade, geometry | 0 | null | 0 | 0 | 0 m (centered baseline modeling assumption) | MODELING_ASSUMPTION_UNBOUNDED | false | false | null | FIGS. 2, 3, 5 (Symbol O: lateral offset between electrode edges) | Lateral electrode offset/overlap between 100a and 102a edges; symmetric centered alignment assumed in baseline (O = 0.0 m). Distinct from ground plane width W_gnd = 2.0 in. |
| W_gnd | Ground plane (second electrode 102a) lateral width | m | PATENT_EXPLICIT_VALUE | PUBLISHED HYPOTHESIS | electrode_assembly, evidence_grade, geometry | 0.0508 | 0.0508 | 0.0508 | 0.0508 | 50.8 mm (2.0 in initial copper tape patent nominal) | PARTIALLY_SPECIFIED_TOLERANCES_OMITTED | false | false | null | Col. 14 / FIG. 21 ('two inches wide copper tape') | Second electrode 102a width 2.0 inches (50.8 mm) initial copper tape in FIG. 21 (tested up to 3.0 in). Distinct from electrode offset O. |
| U | Dielectric extent / enclosure clearance margin | m | MODELING_ASSUMPTION | WHAT-IF PARAMETER | environment, evidence_grade | 0.025 | null | 0.025 | 0.025 | 25 mm (enclosure clearance modeling assumption) | MODELING_ASSUMPTION_UNBOUNDED | false | false | null | FIGS. 2, 3, 5, 21 (Symbol U margin) | Clearance from electrodes to outer grounded shield box; modeled at 25 mm (and swept in sensitivity studies). |
| W_base | Base plate lateral width (distal electrode 101a width) | m | MODELING_ASSUMPTION | WHAT-IF PARAMETER | electrode_assembly, evidence_grade, geometry | 0.03 | null | 0.05715 | 0.05715 | 57.15 mm (2.25 in; 9-blade FIG. 21 span override) | MODELING_ASSUMPTION_UNBOUNDED | false | true (embodiment=FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE; 0.03 -> 0.05715: 9-blade FIG. 21 span (9 x 0.25 in = 57.15 mm) overrides single-stage schematic 0.03 m assumption) | null | FIGS. 4-8 single-stage schematic / FIG. 21 9-blade span | 30 mm width assumed for single-blade FIGS. 4-8 schematic; 57.15 mm (2.25 in) for 9-blade FIG. 21 article. |
| epsilon_r | Dielectric material relative permittivity | dimensionless | EXTERNAL_ESTIMATE_FOR_UNSPECIFIED | WHAT-IF PARAMETER | dielectric, evidence_grade | 3.8 | null | 3.8 | 3.8 | 3.8 (generic HV potting epoxy external estimate) | UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE | false | false | null | Col. 14 / FIG. 21 ('filled with high voltage epoxy dielectric') | Specific epoxy formulation omitted in patent; generic high-voltage potting epoxy is ~3.5-4.5 (1.0 in vacuum schematic). |
| r_tip | Blade tip edge fillet radius | m | PATENT_OMITTED_UNKNOWN | UNVERIFIED NUMERICAL OUTPUT, WHAT-IF PARAMETER | confounders, electrode_assembly, evidence_grade, geometry | null | null | null | null | UNKNOWN / OMITTED IN PATENT | OMITTED_IN_PATENT_UNKNOWN | true | false | null | Not specified in patent text (omitted) | Blade tip sharpness / curvature radius omitted in patent; modeled as rectangular grid cells. |
| tan_delta | Dielectric loss tangent / bulk DC leakage conductivity | dimensionless | PATENT_OMITTED_UNKNOWN | UNVERIFIED NUMERICAL OUTPUT, WHAT-IF PARAMETER | confounders, dielectric, evidence_grade | null | null | null | null | UNKNOWN / OMITTED IN PATENT | OMITTED_IN_PATENT_UNKNOWN | true | false | null | Not specified in patent text (omitted) | Dielectric loss factor and volume/surface conductivity omitted in patent specification. |
| D_enclosure | ITO-lined box dimensions and pendulum stand clearances | m | PATENT_OMITTED_UNKNOWN | UNVERIFIED NUMERICAL OUTPUT, WHAT-IF PARAMETER | confounders, environment, evidence_grade | null | null | null | null | UNKNOWN / OMITTED IN PATENT | OMITTED_IN_PATENT_UNKNOWN | true | false | 0.025 m (NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC): Frozen exodus_patent_geometry.py assigns a 0.025 m default enclosure margin surrogate solely for domain construction; exact physical ITO-lined box dimensions and stand clearances are omitted in US11511891B2. | FIG. 21 ('transparent box lined with ITO-coated PET film that was grounded') | Exact dimensions and clearances of ITO-coated PET box and plastic bag omitted in patent. |
| wiring_geometry | High voltage lead wire routing and feedthroughs | m | PATENT_OMITTED_UNKNOWN | UNVERIFIED NUMERICAL OUTPUT, WHAT-IF PARAMETER | confounders, electrical_input, evidence_grade, safety | null | null | null | null | UNKNOWN / OMITTED IN PATENT | OMITTED_IN_PATENT_UNKNOWN | true | false | null | FIG. 21 ('wire carrying V+ was connected... through the back of the device') | Lead wire diameter, stiffness, insulation, and routing omitted in patent. |

## 5. Research-Readiness Checklist (6 Epistemic Realms)

**Overall Readiness Status:** `NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION`

| Item ID | Title | Evidence Realm | Charter Category | Readiness Status | Blocks Interpretation | Linked Symbols | Linked Controls | Summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RR-01 | Conventional Electrostatics Conservation Law (H0) | THEORETICAL_PREDICTION_ESTABLISHED_MODEL | ESTABLISHED MODEL | REFERENCE_ONLY_NOT_DUT_MEASUREMENT | false | V | NC-POL, NC-WALL | Accepted P0/P1 Maxwell stress accounting establishes closed-system momentum conservation (1D N and 2D N/m benchmarks strictly segregated from 3D apparatus). |
| RR-02 | Scoped P2 Computational Resolution Status | SCOPED_NUMERICAL_BASELINE_UNRESOLVED | UNVERIFIED NUMERICAL OUTPUT | BLOCKED_BY_UNRESOLVED_COMPUTATIONAL_UNCERTAINTY | true | D_enclosure, U, W_base, epsilon_r | NC-WALL | Merged P2 R18 computational baseline remains NOT RESOLVED with null combined RSS/linear uncertainty totals; computational outputs are excluded from Explorer V3. |
| RR-03 | Published Patent Proposition & Contested Derivations (H1) | PUBLISHED_PATENT_HYPOTHESIS | PUBLISHED HYPOTHESIS | REQUIRED_BEFORE_ANY_PHYSICAL_TESTING | true | M, N, P, Q, S, S1, T, T1, V, W_gnd | NC-DUMMY, NC-FLIP, NC-POL | US11511891B2 Eqs. (4) and (11) carry unresolved proof obligations (docs/EXODUS_MODEL_CONTRACT.md); patent grant is not experimental validation. |
| RR-04 | Peer-Reviewed Laboratory Null Benchmark | PEER_REVIEWED_LITERATURE_MEASUREMENT | EXPERIMENTAL MEASUREMENT | REFERENCE_ONLY_NOT_DUT_MEASUREMENT | false | none | NC-VAC | Tajmar & Schreiber (2020, J. Electrostat. 107, 103477) reports null force bounds down to ±0.3 mg ≈ ±3 µN under studied high-vacuum configurations; not a measurement of the cited Exodus article. |
| RR-05 | Four Patent-Omitted Physical Parameters | UNKNOWN_OMITTED_PARAMETER | WHAT-IF PARAMETER | BLOCKED_BY_OMITTED_PHYSICAL_PARAMETERS | true | D_enclosure, r_tip, tan_delta, wiring_geometry | NC-DUMMY, NC-FLIP, NC-ISO, NC-POL, NC-VAC, NC-WALL | r_tip, tan_delta, D_enclosure, and wiring_geometry are omitted in US11511891B2 (planner_value_si = null), blocking any closed physical specification or confounder bound. |
| RR-06 | Proposed Discriminating Null-Control Campaign (Unexecuted) | PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED | UNVERIFIED NUMERICAL OUTPUT | NOT_AUTHORIZED_PROVISIONAL_PLAN_ONLY | true | D_enclosure, r_tip, tan_delta, wiring_geometry | NC-DUMMY, NC-FLIP, NC-ISO, NC-POL, NC-VAC, NC-WALL | All six null controls (NC-VAC through NC-ISO) with combined uncertainty ± sigma_F and independent HV/laboratory safety review remain unexecuted and unauthorized. |

## 6. Discriminating Null-Control Research Plan (6 Controls)

### 6.1 NC-VAC — Vacuum Pressure Sweep

| Field | Value |
| --- | --- |
| control_id | NC-VAC |
| control_name | Vacuum Pressure Sweep |
| primary_confounders | H2-DRIFT, H2-ION |
| linked_missing_parameters | r_tip, tan_delta |
| required_co_controls | NC-DUMMY, NC-FLIP, NC-ISO, NC-WALL |
| observable_and_units | Balance force F_x(P) ± sigma_F (µN), leakage current I(P) (µA), pressure P (Torr / Pa) |
| h0_prediction | F_propellantless = 0 µN; atmospheric corona/ion-wind artifacts vanish as gas density drops ~7.9 orders of magnitude from 760 Torr to < 1e-5 Torr; residual wall or lead forces persist if unshielded. |
| h1_prediction | Purported vacuum electrostatic effect should persist at < 1e-5 Torr (exact pressure dependence is not derived in US11511891B2). |
| h2_confounder_signature | Corona ion wind (H2-ION, strictly atmospheric collisional regime only; never extrapolated into vacuum via mu ~ 1/P) and air convection collapse sharply below Paschen/rarefied transition; transient outgassing jets may spike during pumpdown (H2-DRIFT). |
| non_unique_inference_qualification | Signal collapse from 760 Torr to < 1e-5 Torr is consistent with, not uniquely diagnostic of, atmospheric ion wind (H2-ION) and gas convection; persistence in high vacuum does not eliminate chamber image charges (H2-WALL), HV cable forces (H2-WIRE), thermal radiation recoil, or outgassing bursts (H2-DRIFT). |
| uncertainty_requirement | Any residual vacuum signal or pressure-sweep delta must exceed full combined experimental measurement uncertainty ± sigma_F after pumpdown outgassing stabilization. |
| pre_test_evidence_requirement | Calibrated pressure gauge trace, simultaneous HV leakage current log I(P), and stabilized baseline drift characterization in vacuum. |
| unresolved_question | Does any statistically significant force persist below 1e-5 Torr once gas collisions are suppressed and leakage current is bounded? |
| case_specific_2d_model_caveat | null |

### 6.2 NC-POL — Voltage Polarity Inversion

| Field | Value |
| --- | --- |
| control_id | NC-POL |
| control_name | Voltage Polarity Inversion |
| primary_confounders | H2-DRIFT, H2-ION, H2-WIRE |
| linked_missing_parameters | r_tip, tan_delta |
| required_co_controls | NC-DUMMY, NC-ISO, NC-VAC, NC-WALL |
| observable_and_units | Polarity asymmetry Delta_F = F(+V) - F(-V) ± sigma_DeltaF (µN), 0 V null, F(V) vs V^2 fit |
| h0_prediction | Pure Maxwell electrostatic traction is strictly even in voltage (F ~ V^2, Delta_F = 0 µN); 0 V baseline yields 0 µN. |
| h1_prediction | US11511891B2 Eq. (11) scales with E^2 ~ V^2 (even in V, Delta_F = 0 µN); polarity-odd net shifts contradict pure E^2 scaling. |
| h2_confounder_signature | Unipolar corona onset asymmetry (H2-ION), trapped dielectric space charge (H2-DRIFT), and DC Lorentz wire force F ~ I x B (H2-WIRE) shift magnitude or sign under polarity inversion. |
| non_unique_inference_qualification | Polarity-odd shifts are consistent with, not uniquely diagnostic of, asymmetric corona onset (H2-ION), DC wire Lorentz force (H2-WIRE), or trapped dielectric charge (H2-DRIFT); polarity-even scaling (F ~ V^2) is shared by conventional H0 wall/lead attraction and H1, so evenness alone is never uniquely diagnostic of H1. |
| uncertainty_requirement | Requires matched \|+V\| = \|-V\| supply stability, full dielectric discharge rest periods, and statistical significance exceeding combined uncertainty ± sigma_DeltaF. |
| pre_test_evidence_requirement | Symmetric bipolar HV calibration log, dielectric discharge relaxation schedule, and 0 V zero-drift baseline runs. |
| unresolved_question | Is any observed force strictly even in V with zero trapped-charge hysteresis across alternating polarity cycles? |
| case_specific_2d_model_caveat | null |

### 6.3 NC-FLIP — 180° Physical Orientation Flip

| Field | Value |
| --- | --- |
| control_id | NC-FLIP |
| control_name | 180° Physical Orientation Flip |
| primary_confounders | H2-DRIFT, H2-WALL |
| linked_missing_parameters | D_enclosure, wiring_geometry |
| required_co_controls | NC-DUMMY, NC-ISO, NC-VAC, NC-WALL |
| observable_and_units | Lab-frame force F_lab(0°) vs F_lab(180°) ± sigma_F (µN) |
| h0_prediction | Zero true device-fixed thrust (F_device = 0 µN); lab-fixed environmental drifts remain invariant under DUT reversal. |
| h1_prediction | Genuine device-fixed force must invert cleanly in lab coordinates: F_lab(180°) = -F_lab(0°). |
| h2_confounder_signature | Thermal room gradients, floor tilt, pump vibration, and fixed feedthrough drag do not invert cleanly; off-center wall asymmetry changes if DUT position shifts. |
| non_unique_inference_qualification | Clean sign inversion F_lab(180°) = -F_lab(0°) is a necessary but not sufficient condition for a device-fixed force; off-center wall asymmetry (H2-WALL), device-attached cable stiffness (H2-WIRE), or directional thermal outgassing (H2-DRIFT) can rotate partially or fully with the test article, so NC-FLIP alone is not uniquely diagnostic. |
| uncertainty_requirement | Requires identical center-of-mass, cable routing, and wall clearances before and after 180° rotation, evaluated against combined uncertainty ± sigma_F. |
| pre_test_evidence_requirement | Verified symmetric mounting fixture preserving center-of-mass and wall clearances at both 0° and 180° orientations. |
| unresolved_question | Does any candidate force invert cleanly in lab coordinates without shifting chamber-wall or cable geometry? |
| case_specific_2d_model_caveat | null |

### 6.4 NC-WALL — Chamber Wall Clearance Sweep

| Field | Value |
| --- | --- |
| control_id | NC-WALL |
| control_name | Chamber Wall Clearance Sweep |
| primary_confounders | H2-WALL |
| linked_missing_parameters | D_enclosure |
| required_co_controls | NC-DUMMY, NC-FLIP, NC-ISO, NC-VAC |
| observable_and_units | Measured balance force F_x(d_wall) ± sigma_F (µN) vs grounded enclosure clearance d_wall (m) (strictly separate from 2D N/m benchmark analogue) |
| h0_prediction | In the distant-wall limit (d_wall -> infinity), external electrostatic wall coupling vanishes (F_wall -> 0 µN). Separate 2D P1 benchmark analogue is strictly case-specific and never equated to 3D µN balance measurements. |
| h1_prediction | Internal-only claimed thrust should remain invariant within combined experimental uncertainty ± sigma_F once grounded walls are far enough away that external field coupling is negligible. |
| h2_confounder_signature | Qualification-preserving synthesis of frozen V2 §5 (L170) & explorer/v2_force_story_data.js (L2165): a measured reduction in µN balance force as grounded chamber walls move farther away — after controlling radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and cable routing and exceeding combined measurement uncertainty ± sigma_F — is consistent with, not uniquely diagnostic of, Boundary A <-> B capacitive image-charge coupling. |
| non_unique_inference_qualification | Moving grounded walls can simultaneously alter radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and feedthrough geometry; observed force reduction is consistent with, not uniquely diagnostic of, H2-WALL image-charge coupling and must be combined with NC-DUMMY and NC-ISO and full uncertainty propagation before attributing the mechanism. |
| uncertainty_requirement | Any wall-clearance force dependence must exceed full combined experimental measurement uncertainty ± sigma_F with thermal view factors, pumping conductance, stray magnetic shielding, and cable routing controlled. |
| pre_test_evidence_requirement | Calibrated enclosure-clearance metrology, simultaneous thermal/pumping/magnetic shielding controls, and companion NC-DUMMY and NC-ISO measurements. |
| unresolved_question | Does observed force vary with grounded-enclosure clearance beyond ± sigma_F once thermal, pumping, magnetic, and routing confounders are controlled? |
| case_specific_2d_model_caveat | Qualification-preserving synthesis anchored to frozen V2 §5 (L170) and V2 DOM gate (tests/test_v2_browser_smoke.py L1144, L1709-1711): any modeled 2D N/m wall-clearance trend (including the separate accepted P1/V2 2D asymmetric_hv_80mm_bench n = 101 benchmark) is a case-specific 2D numerical trend, NOT a universal monotonicity theorem across arbitrary 3D geometries, does NOT establish universal monotonicity, and is NEVER equated with 3D µN balance measurements. |

### 6.5 NC-DUMMY — Symmetrical Zero-Asymmetry Dummy Load Control

| Field | Value |
| --- | --- |
| control_id | NC-DUMMY |
| control_name | Symmetrical Zero-Asymmetry Dummy Load Control |
| primary_confounders | H2-DRIFT, H2-WIRE |
| linked_missing_parameters | tan_delta, wiring_geometry |
| required_co_controls | NC-FLIP, NC-ISO, NC-VAC, NC-WALL |
| observable_and_units | Differential force F_asym - F_dummy ± sigma_DeltaF (µN) at matched mass, voltage, power dissipation, and capacitance |
| h0_prediction | Both symmetric dummy and isolated asymmetric DUT produce zero propellantless thrust; any shared residual reflects common thermal, wire, or EMI systematics. |
| h1_prediction | Symmetric dummy has E_1^2 A_1 = E_2^2 A_2 -> F_H1_dummy = 0 µN, whereas asymmetric DUT should depart above combined uncertainty ± sigma_DeltaF. |
| h2_confounder_signature | Nonzero force on a symmetric dummy exposes Joule heating, thermal convection/outgassing, HV lead pull, or balance EMI pickup (H2-DRIFT / H2-WIRE). |
| non_unique_inference_qualification | Nonzero force on a symmetric dummy is consistent with, not uniquely diagnostic of, shared thermal, wire, or EMI artifacts; conversely, F_asym != F_dummy can still arise from geometry-dependent wall coupling (H2-WALL) or sharp-tip corona (H2-ION), so NC-DUMMY alone is not uniquely diagnostic of H1. |
| uncertainty_requirement | Dummy must match spatial heat dissipation, total HV capacitance, and surface area; differential F_asym - F_dummy must exceed combined uncertainty ± sigma_DeltaF. |
| pre_test_evidence_requirement | Calibrated mass, capacitance, thermal-dissipation, and surface-area parity between asymmetric DUT and symmetric dummy article. |
| unresolved_question | Does any asymmetric DUT signal exceed a thermally and electrically matched symmetric dummy control beyond ± sigma_DeltaF? |
| case_specific_2d_model_caveat | null |

### 6.6 NC-ISO — Self-Contained Battery & Wireless Telemetry Isolation

| Field | Value |
| --- | --- |
| control_id | NC-ISO |
| control_name | Self-Contained Battery & Wireless Telemetry Isolation |
| primary_confounders | H2-WIRE |
| linked_missing_parameters | wiring_geometry |
| required_co_controls | NC-DUMMY, NC-FLIP, NC-VAC, NC-WALL |
| observable_and_units | Isolated balance force F_isolated ± sigma_F (µN) with zero external HV/power leads crossing Boundary A |
| h0_prediction | Eliminates external wire Lorentz/electrostatic forces crossing Boundary A; isolated DUT net force equals remaining chamber, radiation, or outgassing coupling only. |
| h1_prediction | True propellantless thrust must persist without external HV or power leads crossing Boundary A. |
| h2_confounder_signature | Force disappearance when external HV feedthroughs are removed exposes lead-wire Lorentz, electrostatic, or mechanical stiffness artifacts (H2-WIRE). |
| non_unique_inference_qualification | Force disappearance upon lead removal is consistent with, not uniquely diagnostic of, H2-WIRE feedthrough artifacts; persistence under self-contained battery/wireless isolation does not eliminate chamber-wall image coupling (H2-WALL), thermal radiation, or on-board battery thermal drift (H2-DRIFT), so NC-ISO alone is not uniquely diagnostic. |
| uncertainty_requirement | Must account for added on-board mass (reduced balance sensitivity), internal battery heat dissipation, and full combined uncertainty ± sigma_F. |
| pre_test_evidence_requirement | Optical/RF telemetry link verification, on-board thermal monitoring, and recalibrated balance sensitivity under added mass. |
| unresolved_question | Does any candidate signal survive complete removal of external HV/power leads crossing Boundary A beyond ± sigma_F? |
| case_specific_2d_model_caveat | null |

## 7. Epistemic Classifications & Non-Construction Safety Boundary

- **Charter Categories:** `ESTABLISHED MODEL, EXPERIMENTAL MEASUREMENT, PUBLISHED HYPOTHESIS, UNVERIFIED NUMERICAL OUTPUT, WHAT-IF PARAMETER`
- **Provenance Categories:** `DERIVED_FROM_PATENT, EXTERNAL_ESTIMATE_FOR_UNSPECIFIED, MODELING_ASSUMPTION, PATENT_EXPLICIT_VALUE, PATENT_OMITTED_UNKNOWN`
- **Computational Acceptance Is Not Experimental Validation:** `true`
- **ChatGPT Review Is Not Independent Solver Execution:** `true`
- **P3 Scalar and Nuclear Hypotheses Excluded:** `true`
- **Whole-Body Propulsion Not Established:** `true`

This exported provisional research plan does NOT authorize physical construction, manufacturing, safe high-voltage operation, experimental execution, or P3 scalar/nuclear hypothesis claims, and does NOT establish anomalous propulsion.
````
<!-- END_NORMATIVE_FIXTURE: G-FULL-FIG21-EXPORT-MD -->

#### 6.5.6 `G-FULL-FIGS48-EXPORT-MD` — Complete `V3-CANON-MD-1.0` Markdown Research Plan (`FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`, rendered from §6.5.4)

- **Full Serialized Payload:** `33528` UTF-8 bytes — SHA-256 `ffda96ee1eef7b64114a4fee24ee08b464a33e0c20297ca8f59c42b015804728`

<!-- BEGIN_NORMATIVE_FIXTURE: G-FULL-FIGS48-EXPORT-MD -->
````markdown
# V3 Provisional Research Plan — US11511891B2 FIGS. 4–8 Single-Stage Schematic (NOT A MANUFACTURING SPECIFICATION)

> PROVISIONAL RESEARCH PLAN ONLY — NOT A MANUFACTURING SPECIFICATION, FABRICATION DRAWING, OPERATIONAL HIGH-VOLTAGE PROCEDURE, OR SAFETY CERTIFICATION. High-voltage electrostatic apparatuses (e.g., 25–40 kVDC) present severe lethal shock, arc-flash, stored-energy capacitor discharge, X-ray/corona ozone, and dielectric-breakdown hazards. Any future physical laboratory evaluation requires independent qualified electrical-engineering, mechanical, and institutional laboratory/high-voltage safety review and approval. P2 computational resolution remains NOT RESOLVED, and whole-body thrust is NOT MEASURED / NOT ESTABLISHED.

## 1. Source & Governance Provenance

- **Export Kind:** `PROVISIONAL_RESEARCH_PLAN_NOT_MANUFACTURING_SPEC`
- **Repository:** `aguacatero/scalar-wave-viz`
- **Embodiment ID:** `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`
- **Blade Count:** `1`
- **Schema Version:** `v3.0`
- **Source Commit SHA:** `1111111111111111111111111111111111111111`
- **V3-Spec Path:** `docs/V3_TEST_ARTICLE_PLANNER_SPEC.md`
- **V3-Spec Blob SHA-1:** `2222222222222222222222222222222222222222`
- **Patent Geometry Source:** `exodus_patent_geometry.py`
- **Patent Geometry Blob SHA-1:** `18ae4dc40c59dbaaa6a985c6260f9435daa4e272`
- **Computational Outputs Ingested:** `false`
- **Planner Asset Projection SHA-256:** `4d9973ca1f09ffe225680a79af8e6b88777f81ef09b670e62b7084d857afbd1d`
- **Export Payload SHA-256:** `3dc9f94a674df93a428b9814107a129591f78799e79de19bbdf7a0b101f76989`
- **P2 R18 Documentary Citation:** `docs/evidence/p2_r18_full_article_evidence.json | payload e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e | raw 993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571 | https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6265903736`
- **Frozen Kernel & Spec Blobs:**
  - `docs/V1_SOLVER_INTEGRATION_SPEC.md`: `3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`
  - `docs/V2_FORCE_STORY_SPEC.md`: `7d4b66be574b937f3750d135f351d3b1e6e3f142`
  - `electrostatics_baseline.py`: `97f65dfa25db7730323edd5e52c98b17371fdeaa`
  - `electrostatics_numerics.py`: `a29f1f3a55946f33760179677dd3dbeb6a2ebde2`

## 2. Scientific Limitations, Governance Disclosures & Contested Derivations

### 2.1 Governance Disclosures

| Field | Machine Value | Display / Status |
| --- | --- | --- |
| p2_computational_resolution_code | NOT_RESOLVED | P2 Computational Resolution: NOT RESOLVED |
| whole_body_thrust_code | NOT_MEASURED_NOT_ESTABLISHED | WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED |
| combined_uncertainty_rss_n | null | Fail-closed null (never coerced to 0 or replaced by partial diagnostics) |
| conservative_uncertainty_linear_n | null | Fail-closed null (never coerced to 0 or replaced by partial diagnostics) |
| qualification_mode | PRODUCTION_STRICT_REGISTRY_CERTIFICATION | Strict fail-closed registry qualification preserved untouched |
| covariance_exception_enabled | false | COVARIANCE_EXCEPTION_ENABLED = False |
| v2_ui_3d_exodus_literal_preserved | PENDING_SCIENTIFIC_ACCEPTANCE | Frozen V2 UI literal preserved untouched |
| explorer_p2_computational_integration_status | NOT_AUTHORIZED | Owner prohibition against P2 computational output integration into Explorer |
| physical_propulsion_validation_established | false | Computational acceptance and patent grants are not experimental validation |
| eq4_eq11_proof_obligations_preserved | true | Paired with substantive Eq. 4 and Eq. 11 contested-derivation obligations below |

### 2.2 Contested-Derivation Proof Obligations (Eq. 4 & Eq. 11)

| Equation | Disposition | Source Contract | Substantive Proof-Obligation Summary |
| --- | --- | --- | --- |
| US11511891B2_EQ_4 | CONTESTED_DERIVATION_PROOF_OBLIGATION | docs/EXODUS_MODEL_CONTRACT.md | Stationary action (delta integral L dt = 0) yields dynamical equations of motion along time trajectories; it does not establish pointwise spatial energy invariance d(U_t) = 0 across configuration displacements and omits power-supply electrical work (dW = V dQ) and structural reaction forces. |
| US11511891B2_EQ_11 | PUBLISHED_HYPOTHESIS | docs/EXODUS_MODEL_CONTRACT.md | Claimed force F = epsilon_0 (E_2^2 A_2 - E_1^2 A_1) omits the standard Maxwell stress factor of 1/2 in T_n = (1/2) epsilon_0 E_n^2 and evaluates only two opposed electrode faces while omitting lateral/rear surfaces, feedthroughs, solid dielectric polarization stress, structural mount reactions, and return flux to external grounded boundaries. |

## 3. Nine-Category Provisional Planner Coverage

| Category ID | Label | Linked Symbols | Linked Controls | Recorded Scope Summary | Missing-Input & Safety Boundary |
| --- | --- | --- | --- | --- | --- |
| geometry | Geometry | M, N, O, P, Q, S, S1, T, T1, W_base, W_gnd, r_tip | NC-DUMMY, NC-FLIP | Patent/figure reference, nominal SI dimensions, derived relations (S1, T, M), blade count (num_blades), explicit tolerance omissions, and uncertain/omitted geometry. | r_tip strictly null (UNKNOWN / OMITTED IN PATENT); zero machining tolerances or CAD/STEP fabrication drawings. |
| electrode_assembly | Electrode assembly | N, P, Q, T1, T2, W_base, W_gnd, r_tip | NC-DUMMY, NC-POL | Conductor roles (proximal tips 100a, distal base 101a, ground 102a), embodiment blade count (9 in FIG. 21; 1 in FIGS. 4-8), and unspecified finish, mounts, and connections. | Copper-tape thickness T2 flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); no assembly sequence or fabrication recipe. |
| dielectric | Dielectric | epsilon_r, tan_delta | NC-DUMMY, NC-POL | Cited potting medium ('high voltage epoxy' in FIG. 21; vacuum schematic in FIGS. 4-8), external permittivity estimate (epsilon_r), and omitted loss tangent, conductivity, and breakdown properties. | tan_delta strictly null; epsilon_r flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); zero epoxy mixing, potting, or curing instructions. |
| electrical_input | Electrical input | V, wiring_geometry | NC-ISO, NC-POL | Cited nominal DC test potential (V = 25000 V; supply up to +40 kVDC) and omitted ripple, ramp rate, polarity dwell, and leakage current limits. | Patent nominal +25 kV is PUBLISHED HYPOTHESIS claim, not calibrated test telemetry; zero HV supply hookup or energization procedures. |
| environment | Environment | D_enclosure, U | NC-VAC, NC-WALL | Atmospheric air versus high-vacuum regime distinction, grounded conductive ITO/chamber walls, clearances, and ground paths. | D_enclosure strictly null (UNKNOWN / OMITTED IN PATENT; 0.025 m modeling surrogate strictly segregated); U flagged MODELING_ASSUMPTION; zero vacuum-chamber fabrication plans. |
| instrumentation | Instrumentation | none | NC-DUMMY, NC-FLIP, NC-ISO, NC-POL, NC-VAC, NC-WALL | Required observable types (balance force µN, leakage current µA, pressure Torr/Pa, temperature), combined uncertainty ± sigma_F requirement, and peer-reviewed benchmark (Tajmar & Schreiber 2020 ±0.3 mg ≈ ±3 µN under studied configurations). | Peer-reviewed literature benchmarks tagged EXPERIMENTAL MEASUREMENT; apparatus-specific calibration remains PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED. |
| confounders | Confounders | D_enclosure, r_tip, tan_delta, wiring_geometry | NC-DUMMY, NC-FLIP, NC-ISO, NC-POL, NC-VAC, NC-WALL | All four competing ordinary mechanisms (H2-ION, H2-WIRE, H2-WALL, H2-DRIFT) mapped to all six null controls (NC-VAC through NC-ISO). | Preserves non-unique inference qualification on every control and frozen V2 §5 NC-WALL caveats (§4.1-§4.2). |
| evidence_grade | Evidence grade | D_enclosure, M, N, O, P, Q, S, S1, T, T1, T2, U, V, W_base, W_gnd, epsilon_r, r_tip, tan_delta, wiring_geometry | NC-DUMMY, NC-FLIP, NC-ISO, NC-POL, NC-VAC, NC-WALL | Canonical 5-category Scientific Charter epistemic labels, 5-category parameter provenance taxonomy, and qualitative fail-closed governance statuses. | Distinguishes established models, patent hypotheses, external estimates/assumptions, literature measurements, omitted unknowns, and unexecuted future observations. |
| safety | Safety | V, wiring_geometry | NC-ISO, NC-POL, NC-VAC | Mandatory non-removable high-voltage and experimental-laboratory safety review disclaimer across all views and exports. | Explicitly requires independent qualified HV, electrical, mechanical, and institutional laboratory safety review; zero safety certification claims. |

## 4. Parameter Provenance Ledger (19 Parameters)

| Symbol | Name | SI Units | Provenance Category | Charter Categories | Planner Categories | Source Ref Nominal (SI) | Patent Nominal (SI) | Model Consumed (SI) | Planner Value (SI) | Display Value | Missing-Info Status | Blocks Physical Spec | Override | Modeling Surrogate | Source Citation | Known Limitations |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| V | Applied voltage difference Delta_V | V | PATENT_EXPLICIT_VALUE | PUBLISHED HYPOTHESIS | electrical_input, evidence_grade, safety | 25000 | 25000 | 25000 | 25000 | 25000 V (+25 kVDC patent nominal; supply up to +40 kVDC) | PARTIALLY_SPECIFIED_TOLERANCES_OMITTED | false | false | null | Col. 14 / FIGS. 21-22 ('up to +40 kVDC', '+25 kV' test) | Nominal test voltage is +25 kVDC; power supply capability up to +40 kVDC. |
| P | Blade height (protrusion from distal base to proximal tip 100a) | m | PATENT_EXPLICIT_VALUE | PUBLISHED HYPOTHESIS | electrode_assembly, evidence_grade, geometry | 0.00635 | 0.00635 | 0.00635 | 0.00635 | 6.35 mm (0.25 in patent nominal) | PARTIALLY_SPECIFIED_TOLERANCES_OMITTED | false | false | null | FIG. 5 / FIG. 21 ('each blade being substantially 0.25 inches in height') | Blade height 0.25 in (6.35 mm). |
| N | Blade pitch / inter-blade spacing | m | PATENT_EXPLICIT_VALUE | PUBLISHED HYPOTHESIS | electrode_assembly, evidence_grade, geometry | 0.00635 | 0.00635 | 0.00635 | 0.00635 | 6.35 mm (0.25 in patent nominal) | PARTIALLY_SPECIFIED_TOLERANCES_OMITTED | false | false | null | FIG. 5 / FIG. 21 ('spaced 0.25 inches apart') | Blade spacing 0.25 in (6.35 mm) in multi-blade embodiment. |
| T1 | Blade thickness / first electrode thickness | m | PATENT_EXPLICIT_VALUE | PUBLISHED HYPOTHESIS | electrode_assembly, evidence_grade, geometry | 0.00127 | 0.00127 | 0.00127 | 0.00127 | 1.27 mm (0.05 in patent nominal) | PARTIALLY_SPECIFIED_TOLERANCES_OMITTED | false | false | null | FIG. 5 / FIG. 21 ('The 0.05 inch thick blades 100') | Blade conductive thickness 0.05 in (1.27 mm). |
| Q | Blade length along z (extrusion dimension Lz) | m | PATENT_EXPLICIT_VALUE | PUBLISHED HYPOTHESIS | electrode_assembly, evidence_grade, geometry | 0.1016 | 0.1016 | 0.1016 | 0.1016 | 101.6 mm (4.0 in patent nominal) | PARTIALLY_SPECIFIED_TOLERANCES_OMITTED | false | false | null | FIG. 5 / FIG. 21 ('each blade being substantially four inches in length') | Blade length 4.0 in (101.6 mm). |
| S | Inter-electrode gap spacing (proximal 100a to ground 102a) | m | PATENT_EXPLICIT_VALUE | PUBLISHED HYPOTHESIS | evidence_grade, geometry | 0.00635 | 0.00635 | 0.00635 | 0.00635 | 6.35 mm (0.25 in patent nominal) | PARTIALLY_SPECIFIED_TOLERANCES_OMITTED | false | false | null | FIG. 5 / FIG. 21 ('gap between surfaces 100a and 102a was 0.25 inches') | Minimum inter-electrode gap 0.25 in (6.35 mm). |
| S1 | Distal separation distance (distal base front to ground 102a) | m | DERIVED_FROM_PATENT | PUBLISHED HYPOTHESIS | evidence_grade, geometry | 0.0127 | 0.0127 | 0.0127 | 0.0127 | 12.7 mm (0.50 in derived S + P) | DERIVED_FROM_PATENT_NOMINALS | false | false | null | FIGS. 2, 3, 5, 21 (Derived relation S1 = S + P = 0.50 inches) | Derived sum of gap S (0.25 in) and blade height P (0.25 in) = 0.50 in (12.7 mm). |
| T | Total electrode assembly core depth along x | m | DERIVED_FROM_PATENT | PUBLISHED HYPOTHESIS | evidence_grade, geometry | 0.01397 | 0.01397 | 0.01397 | 0.01397 | 13.97 mm (0.55 in derived S1 + T1) | DERIVED_FROM_PATENT_NOMINALS | false | false | null | FIGS. 2, 3, 5 (Derived relation T = S1 + T1 = 0.55 inches) | Derived core depth S + P + T1 = 0.55 in (13.97 mm). |
| T2 | Second electrode (ground plane) thickness | m | EXTERNAL_ESTIMATE_FOR_UNSPECIFIED | WHAT-IF PARAMETER | electrode_assembly, evidence_grade | 0.00025 | null | 0.00025 | 0.00025 | 0.25 mm (external copper-tape thickness estimate) | UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE | false | false | null | FIG. 21 ('copper tape that only covered the electrode area') | Copper tape thickness not quantified in patent text; external engineering estimate 0.25 mm. |
| M | Width of proximal electrode tip 100a | m | DERIVED_FROM_PATENT | PUBLISHED HYPOTHESIS | evidence_grade, geometry | 0.00127 | 0.00127 | 0.00127 | 0.00127 | 1.27 mm (derived M = T1, untapered rectangular assumption) | DERIVED_ASSUMES_UNTAPERED_PROFILE | false | false | null | FIGS. 2, 3, 5 (Derived from rectangular blade thickness M = T1) | For rectangular blade profile without taper, proximal tip width M equals T1 = 1.27 mm. |
| O | Lateral electrode offset / overlap | m | MODELING_ASSUMPTION | WHAT-IF PARAMETER | evidence_grade, geometry | 0 | null | 0 | 0 | 0 m (centered baseline modeling assumption) | MODELING_ASSUMPTION_UNBOUNDED | false | false | null | FIGS. 2, 3, 5 (Symbol O: lateral offset between electrode edges) | Lateral electrode offset/overlap between 100a and 102a edges; symmetric centered alignment assumed in baseline (O = 0.0 m). Distinct from ground plane width W_gnd = 2.0 in. |
| W_gnd | Ground plane (second electrode 102a) lateral width | m | PATENT_EXPLICIT_VALUE | PUBLISHED HYPOTHESIS | electrode_assembly, evidence_grade, geometry | 0.0508 | 0.0508 | 0.0508 | 0.0508 | 50.8 mm (2.0 in initial copper tape patent nominal) | PARTIALLY_SPECIFIED_TOLERANCES_OMITTED | false | false | null | Col. 14 / FIG. 21 ('two inches wide copper tape') | Second electrode 102a width 2.0 inches (50.8 mm) initial copper tape in FIG. 21 (tested up to 3.0 in). Distinct from electrode offset O. |
| U | Dielectric extent / enclosure clearance margin | m | MODELING_ASSUMPTION | WHAT-IF PARAMETER | environment, evidence_grade | 0.025 | null | 0.025 | 0.025 | 25 mm (enclosure clearance modeling assumption) | MODELING_ASSUMPTION_UNBOUNDED | false | false | null | FIGS. 2, 3, 5, 21 (Symbol U margin) | Clearance from electrodes to outer grounded shield box; modeled at 25 mm (and swept in sensitivity studies). |
| W_base | Base plate lateral width (distal electrode 101a width) | m | MODELING_ASSUMPTION | WHAT-IF PARAMETER | electrode_assembly, evidence_grade, geometry | 0.03 | null | 0.03 | 0.03 | 30 mm (single-stage FIGS. 4-8 schematic modeling assumption) | MODELING_ASSUMPTION_UNBOUNDED | false | false | null | FIGS. 4-8 single-stage schematic / FIG. 21 9-blade span | 30 mm width assumed for single-blade FIGS. 4-8 schematic; 57.15 mm (2.25 in) for 9-blade FIG. 21 article. |
| epsilon_r | Dielectric material relative permittivity | dimensionless | EXTERNAL_ESTIMATE_FOR_UNSPECIFIED | WHAT-IF PARAMETER | dielectric, evidence_grade | 3.8 | null | 1 | 1 | 1 (vacuum schematic baseline override) | UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE | false | true (embodiment=FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC; 3.8 -> 1: Single-stage FIGS. 4-8 schematic uses vacuum baseline (1) overriding FIG. 21 epoxy estimate (3.8)) | null | Col. 14 / FIG. 21 ('filled with high voltage epoxy dielectric') | Specific epoxy formulation omitted in patent; generic high-voltage potting epoxy is ~3.5-4.5 (1.0 in vacuum schematic). |
| r_tip | Blade tip edge fillet radius | m | PATENT_OMITTED_UNKNOWN | UNVERIFIED NUMERICAL OUTPUT, WHAT-IF PARAMETER | confounders, electrode_assembly, evidence_grade, geometry | null | null | null | null | UNKNOWN / OMITTED IN PATENT | OMITTED_IN_PATENT_UNKNOWN | true | false | null | Not specified in patent text (omitted) | Blade tip sharpness / curvature radius omitted in patent; modeled as rectangular grid cells. |
| tan_delta | Dielectric loss tangent / bulk DC leakage conductivity | dimensionless | PATENT_OMITTED_UNKNOWN | UNVERIFIED NUMERICAL OUTPUT, WHAT-IF PARAMETER | confounders, dielectric, evidence_grade | null | null | null | null | UNKNOWN / OMITTED IN PATENT | OMITTED_IN_PATENT_UNKNOWN | true | false | null | Not specified in patent text (omitted) | Dielectric loss factor and volume/surface conductivity omitted in patent specification. |
| D_enclosure | ITO-lined box dimensions and pendulum stand clearances | m | PATENT_OMITTED_UNKNOWN | UNVERIFIED NUMERICAL OUTPUT, WHAT-IF PARAMETER | confounders, environment, evidence_grade | null | null | null | null | UNKNOWN / OMITTED IN PATENT | OMITTED_IN_PATENT_UNKNOWN | true | false | 0.025 m (NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC): Frozen exodus_patent_geometry.py assigns a 0.025 m default enclosure margin surrogate solely for domain construction; exact physical ITO-lined box dimensions and stand clearances are omitted in US11511891B2. | FIG. 21 ('transparent box lined with ITO-coated PET film that was grounded') | Exact dimensions and clearances of ITO-coated PET box and plastic bag omitted in patent. |
| wiring_geometry | High voltage lead wire routing and feedthroughs | m | PATENT_OMITTED_UNKNOWN | UNVERIFIED NUMERICAL OUTPUT, WHAT-IF PARAMETER | confounders, electrical_input, evidence_grade, safety | null | null | null | null | UNKNOWN / OMITTED IN PATENT | OMITTED_IN_PATENT_UNKNOWN | true | false | null | FIG. 21 ('wire carrying V+ was connected... through the back of the device') | Lead wire diameter, stiffness, insulation, and routing omitted in patent. |

## 5. Research-Readiness Checklist (6 Epistemic Realms)

**Overall Readiness Status:** `NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION`

| Item ID | Title | Evidence Realm | Charter Category | Readiness Status | Blocks Interpretation | Linked Symbols | Linked Controls | Summary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RR-01 | Conventional Electrostatics Conservation Law (H0) | THEORETICAL_PREDICTION_ESTABLISHED_MODEL | ESTABLISHED MODEL | REFERENCE_ONLY_NOT_DUT_MEASUREMENT | false | V | NC-POL, NC-WALL | Accepted P0/P1 Maxwell stress accounting establishes closed-system momentum conservation (1D N and 2D N/m benchmarks strictly segregated from 3D apparatus). |
| RR-02 | Scoped P2 Computational Resolution Status | SCOPED_NUMERICAL_BASELINE_UNRESOLVED | UNVERIFIED NUMERICAL OUTPUT | BLOCKED_BY_UNRESOLVED_COMPUTATIONAL_UNCERTAINTY | true | D_enclosure, U, W_base, epsilon_r | NC-WALL | Merged P2 R18 computational baseline remains NOT RESOLVED with null combined RSS/linear uncertainty totals; computational outputs are excluded from Explorer V3. |
| RR-03 | Published Patent Proposition & Contested Derivations (H1) | PUBLISHED_PATENT_HYPOTHESIS | PUBLISHED HYPOTHESIS | REQUIRED_BEFORE_ANY_PHYSICAL_TESTING | true | M, N, P, Q, S, S1, T, T1, V, W_gnd | NC-DUMMY, NC-FLIP, NC-POL | US11511891B2 Eqs. (4) and (11) carry unresolved proof obligations (docs/EXODUS_MODEL_CONTRACT.md); patent grant is not experimental validation. |
| RR-04 | Peer-Reviewed Laboratory Null Benchmark | PEER_REVIEWED_LITERATURE_MEASUREMENT | EXPERIMENTAL MEASUREMENT | REFERENCE_ONLY_NOT_DUT_MEASUREMENT | false | none | NC-VAC | Tajmar & Schreiber (2020, J. Electrostat. 107, 103477) reports null force bounds down to ±0.3 mg ≈ ±3 µN under studied high-vacuum configurations; not a measurement of the cited Exodus article. |
| RR-05 | Four Patent-Omitted Physical Parameters | UNKNOWN_OMITTED_PARAMETER | WHAT-IF PARAMETER | BLOCKED_BY_OMITTED_PHYSICAL_PARAMETERS | true | D_enclosure, r_tip, tan_delta, wiring_geometry | NC-DUMMY, NC-FLIP, NC-ISO, NC-POL, NC-VAC, NC-WALL | r_tip, tan_delta, D_enclosure, and wiring_geometry are omitted in US11511891B2 (planner_value_si = null), blocking any closed physical specification or confounder bound. |
| RR-06 | Proposed Discriminating Null-Control Campaign (Unexecuted) | PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED | UNVERIFIED NUMERICAL OUTPUT | NOT_AUTHORIZED_PROVISIONAL_PLAN_ONLY | true | D_enclosure, r_tip, tan_delta, wiring_geometry | NC-DUMMY, NC-FLIP, NC-ISO, NC-POL, NC-VAC, NC-WALL | All six null controls (NC-VAC through NC-ISO) with combined uncertainty ± sigma_F and independent HV/laboratory safety review remain unexecuted and unauthorized. |

## 6. Discriminating Null-Control Research Plan (6 Controls)

### 6.1 NC-VAC — Vacuum Pressure Sweep

| Field | Value |
| --- | --- |
| control_id | NC-VAC |
| control_name | Vacuum Pressure Sweep |
| primary_confounders | H2-DRIFT, H2-ION |
| linked_missing_parameters | r_tip, tan_delta |
| required_co_controls | NC-DUMMY, NC-FLIP, NC-ISO, NC-WALL |
| observable_and_units | Balance force F_x(P) ± sigma_F (µN), leakage current I(P) (µA), pressure P (Torr / Pa) |
| h0_prediction | F_propellantless = 0 µN; atmospheric corona/ion-wind artifacts vanish as gas density drops ~7.9 orders of magnitude from 760 Torr to < 1e-5 Torr; residual wall or lead forces persist if unshielded. |
| h1_prediction | Purported vacuum electrostatic effect should persist at < 1e-5 Torr (exact pressure dependence is not derived in US11511891B2). |
| h2_confounder_signature | Corona ion wind (H2-ION, strictly atmospheric collisional regime only; never extrapolated into vacuum via mu ~ 1/P) and air convection collapse sharply below Paschen/rarefied transition; transient outgassing jets may spike during pumpdown (H2-DRIFT). |
| non_unique_inference_qualification | Signal collapse from 760 Torr to < 1e-5 Torr is consistent with, not uniquely diagnostic of, atmospheric ion wind (H2-ION) and gas convection; persistence in high vacuum does not eliminate chamber image charges (H2-WALL), HV cable forces (H2-WIRE), thermal radiation recoil, or outgassing bursts (H2-DRIFT). |
| uncertainty_requirement | Any residual vacuum signal or pressure-sweep delta must exceed full combined experimental measurement uncertainty ± sigma_F after pumpdown outgassing stabilization. |
| pre_test_evidence_requirement | Calibrated pressure gauge trace, simultaneous HV leakage current log I(P), and stabilized baseline drift characterization in vacuum. |
| unresolved_question | Does any statistically significant force persist below 1e-5 Torr once gas collisions are suppressed and leakage current is bounded? |
| case_specific_2d_model_caveat | null |

### 6.2 NC-POL — Voltage Polarity Inversion

| Field | Value |
| --- | --- |
| control_id | NC-POL |
| control_name | Voltage Polarity Inversion |
| primary_confounders | H2-DRIFT, H2-ION, H2-WIRE |
| linked_missing_parameters | r_tip, tan_delta |
| required_co_controls | NC-DUMMY, NC-ISO, NC-VAC, NC-WALL |
| observable_and_units | Polarity asymmetry Delta_F = F(+V) - F(-V) ± sigma_DeltaF (µN), 0 V null, F(V) vs V^2 fit |
| h0_prediction | Pure Maxwell electrostatic traction is strictly even in voltage (F ~ V^2, Delta_F = 0 µN); 0 V baseline yields 0 µN. |
| h1_prediction | US11511891B2 Eq. (11) scales with E^2 ~ V^2 (even in V, Delta_F = 0 µN); polarity-odd net shifts contradict pure E^2 scaling. |
| h2_confounder_signature | Unipolar corona onset asymmetry (H2-ION), trapped dielectric space charge (H2-DRIFT), and DC Lorentz wire force F ~ I x B (H2-WIRE) shift magnitude or sign under polarity inversion. |
| non_unique_inference_qualification | Polarity-odd shifts are consistent with, not uniquely diagnostic of, asymmetric corona onset (H2-ION), DC wire Lorentz force (H2-WIRE), or trapped dielectric charge (H2-DRIFT); polarity-even scaling (F ~ V^2) is shared by conventional H0 wall/lead attraction and H1, so evenness alone is never uniquely diagnostic of H1. |
| uncertainty_requirement | Requires matched \|+V\| = \|-V\| supply stability, full dielectric discharge rest periods, and statistical significance exceeding combined uncertainty ± sigma_DeltaF. |
| pre_test_evidence_requirement | Symmetric bipolar HV calibration log, dielectric discharge relaxation schedule, and 0 V zero-drift baseline runs. |
| unresolved_question | Is any observed force strictly even in V with zero trapped-charge hysteresis across alternating polarity cycles? |
| case_specific_2d_model_caveat | null |

### 6.3 NC-FLIP — 180° Physical Orientation Flip

| Field | Value |
| --- | --- |
| control_id | NC-FLIP |
| control_name | 180° Physical Orientation Flip |
| primary_confounders | H2-DRIFT, H2-WALL |
| linked_missing_parameters | D_enclosure, wiring_geometry |
| required_co_controls | NC-DUMMY, NC-ISO, NC-VAC, NC-WALL |
| observable_and_units | Lab-frame force F_lab(0°) vs F_lab(180°) ± sigma_F (µN) |
| h0_prediction | Zero true device-fixed thrust (F_device = 0 µN); lab-fixed environmental drifts remain invariant under DUT reversal. |
| h1_prediction | Genuine device-fixed force must invert cleanly in lab coordinates: F_lab(180°) = -F_lab(0°). |
| h2_confounder_signature | Thermal room gradients, floor tilt, pump vibration, and fixed feedthrough drag do not invert cleanly; off-center wall asymmetry changes if DUT position shifts. |
| non_unique_inference_qualification | Clean sign inversion F_lab(180°) = -F_lab(0°) is a necessary but not sufficient condition for a device-fixed force; off-center wall asymmetry (H2-WALL), device-attached cable stiffness (H2-WIRE), or directional thermal outgassing (H2-DRIFT) can rotate partially or fully with the test article, so NC-FLIP alone is not uniquely diagnostic. |
| uncertainty_requirement | Requires identical center-of-mass, cable routing, and wall clearances before and after 180° rotation, evaluated against combined uncertainty ± sigma_F. |
| pre_test_evidence_requirement | Verified symmetric mounting fixture preserving center-of-mass and wall clearances at both 0° and 180° orientations. |
| unresolved_question | Does any candidate force invert cleanly in lab coordinates without shifting chamber-wall or cable geometry? |
| case_specific_2d_model_caveat | null |

### 6.4 NC-WALL — Chamber Wall Clearance Sweep

| Field | Value |
| --- | --- |
| control_id | NC-WALL |
| control_name | Chamber Wall Clearance Sweep |
| primary_confounders | H2-WALL |
| linked_missing_parameters | D_enclosure |
| required_co_controls | NC-DUMMY, NC-FLIP, NC-ISO, NC-VAC |
| observable_and_units | Measured balance force F_x(d_wall) ± sigma_F (µN) vs grounded enclosure clearance d_wall (m) (strictly separate from 2D N/m benchmark analogue) |
| h0_prediction | In the distant-wall limit (d_wall -> infinity), external electrostatic wall coupling vanishes (F_wall -> 0 µN). Separate 2D P1 benchmark analogue is strictly case-specific and never equated to 3D µN balance measurements. |
| h1_prediction | Internal-only claimed thrust should remain invariant within combined experimental uncertainty ± sigma_F once grounded walls are far enough away that external field coupling is negligible. |
| h2_confounder_signature | Qualification-preserving synthesis of frozen V2 §5 (L170) & explorer/v2_force_story_data.js (L2165): a measured reduction in µN balance force as grounded chamber walls move farther away — after controlling radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and cable routing and exceeding combined measurement uncertainty ± sigma_F — is consistent with, not uniquely diagnostic of, Boundary A <-> B capacitive image-charge coupling. |
| non_unique_inference_qualification | Moving grounded walls can simultaneously alter radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and feedthrough geometry; observed force reduction is consistent with, not uniquely diagnostic of, H2-WALL image-charge coupling and must be combined with NC-DUMMY and NC-ISO and full uncertainty propagation before attributing the mechanism. |
| uncertainty_requirement | Any wall-clearance force dependence must exceed full combined experimental measurement uncertainty ± sigma_F with thermal view factors, pumping conductance, stray magnetic shielding, and cable routing controlled. |
| pre_test_evidence_requirement | Calibrated enclosure-clearance metrology, simultaneous thermal/pumping/magnetic shielding controls, and companion NC-DUMMY and NC-ISO measurements. |
| unresolved_question | Does observed force vary with grounded-enclosure clearance beyond ± sigma_F once thermal, pumping, magnetic, and routing confounders are controlled? |
| case_specific_2d_model_caveat | Qualification-preserving synthesis anchored to frozen V2 §5 (L170) and V2 DOM gate (tests/test_v2_browser_smoke.py L1144, L1709-1711): any modeled 2D N/m wall-clearance trend (including the separate accepted P1/V2 2D asymmetric_hv_80mm_bench n = 101 benchmark) is a case-specific 2D numerical trend, NOT a universal monotonicity theorem across arbitrary 3D geometries, does NOT establish universal monotonicity, and is NEVER equated with 3D µN balance measurements. |

### 6.5 NC-DUMMY — Symmetrical Zero-Asymmetry Dummy Load Control

| Field | Value |
| --- | --- |
| control_id | NC-DUMMY |
| control_name | Symmetrical Zero-Asymmetry Dummy Load Control |
| primary_confounders | H2-DRIFT, H2-WIRE |
| linked_missing_parameters | tan_delta, wiring_geometry |
| required_co_controls | NC-FLIP, NC-ISO, NC-VAC, NC-WALL |
| observable_and_units | Differential force F_asym - F_dummy ± sigma_DeltaF (µN) at matched mass, voltage, power dissipation, and capacitance |
| h0_prediction | Both symmetric dummy and isolated asymmetric DUT produce zero propellantless thrust; any shared residual reflects common thermal, wire, or EMI systematics. |
| h1_prediction | Symmetric dummy has E_1^2 A_1 = E_2^2 A_2 -> F_H1_dummy = 0 µN, whereas asymmetric DUT should depart above combined uncertainty ± sigma_DeltaF. |
| h2_confounder_signature | Nonzero force on a symmetric dummy exposes Joule heating, thermal convection/outgassing, HV lead pull, or balance EMI pickup (H2-DRIFT / H2-WIRE). |
| non_unique_inference_qualification | Nonzero force on a symmetric dummy is consistent with, not uniquely diagnostic of, shared thermal, wire, or EMI artifacts; conversely, F_asym != F_dummy can still arise from geometry-dependent wall coupling (H2-WALL) or sharp-tip corona (H2-ION), so NC-DUMMY alone is not uniquely diagnostic of H1. |
| uncertainty_requirement | Dummy must match spatial heat dissipation, total HV capacitance, and surface area; differential F_asym - F_dummy must exceed combined uncertainty ± sigma_DeltaF. |
| pre_test_evidence_requirement | Calibrated mass, capacitance, thermal-dissipation, and surface-area parity between asymmetric DUT and symmetric dummy article. |
| unresolved_question | Does any asymmetric DUT signal exceed a thermally and electrically matched symmetric dummy control beyond ± sigma_DeltaF? |
| case_specific_2d_model_caveat | null |

### 6.6 NC-ISO — Self-Contained Battery & Wireless Telemetry Isolation

| Field | Value |
| --- | --- |
| control_id | NC-ISO |
| control_name | Self-Contained Battery & Wireless Telemetry Isolation |
| primary_confounders | H2-WIRE |
| linked_missing_parameters | wiring_geometry |
| required_co_controls | NC-DUMMY, NC-FLIP, NC-VAC, NC-WALL |
| observable_and_units | Isolated balance force F_isolated ± sigma_F (µN) with zero external HV/power leads crossing Boundary A |
| h0_prediction | Eliminates external wire Lorentz/electrostatic forces crossing Boundary A; isolated DUT net force equals remaining chamber, radiation, or outgassing coupling only. |
| h1_prediction | True propellantless thrust must persist without external HV or power leads crossing Boundary A. |
| h2_confounder_signature | Force disappearance when external HV feedthroughs are removed exposes lead-wire Lorentz, electrostatic, or mechanical stiffness artifacts (H2-WIRE). |
| non_unique_inference_qualification | Force disappearance upon lead removal is consistent with, not uniquely diagnostic of, H2-WIRE feedthrough artifacts; persistence under self-contained battery/wireless isolation does not eliminate chamber-wall image coupling (H2-WALL), thermal radiation, or on-board battery thermal drift (H2-DRIFT), so NC-ISO alone is not uniquely diagnostic. |
| uncertainty_requirement | Must account for added on-board mass (reduced balance sensitivity), internal battery heat dissipation, and full combined uncertainty ± sigma_F. |
| pre_test_evidence_requirement | Optical/RF telemetry link verification, on-board thermal monitoring, and recalibrated balance sensitivity under added mass. |
| unresolved_question | Does any candidate signal survive complete removal of external HV/power leads crossing Boundary A beyond ± sigma_F? |
| case_specific_2d_model_caveat | null |

## 7. Epistemic Classifications & Non-Construction Safety Boundary

- **Charter Categories:** `ESTABLISHED MODEL, EXPERIMENTAL MEASUREMENT, PUBLISHED HYPOTHESIS, UNVERIFIED NUMERICAL OUTPUT, WHAT-IF PARAMETER`
- **Provenance Categories:** `DERIVED_FROM_PATENT, EXTERNAL_ESTIMATE_FOR_UNSPECIFIED, MODELING_ASSUMPTION, PATENT_EXPLICIT_VALUE, PATENT_OMITTED_UNKNOWN`
- **Computational Acceptance Is Not Experimental Validation:** `true`
- **ChatGPT Review Is Not Independent Solver Execution:** `true`
- **P3 Scalar and Nuclear Hypotheses Excluded:** `true`
- **Whole-Body Propulsion Not Established:** `true`

This exported provisional research plan does NOT authorize physical construction, manufacturing, safe high-voltage operation, experimental execution, or P3 scalar/nuclear hypothesis claims, and does NOT establish anomalous propulsion.
````
<!-- END_NORMATIVE_FIXTURE: G-FULL-FIGS48-EXPORT-MD -->

### 6.6 Mandatory Negative Serialization, Cross-Version Unicode, Binary64 & Export Invariance Fixtures (`V3S-R5-F2` Closed; `V3S-R7-F1` / `V3S-R7-F2` Remediated)

| Fixture ID | Adversarial Input / Scenario | Required Outcome & Exact Error Code |
| --- | --- | --- |
| **`G-NEG-DUP-RAW`** | Raw JSON text `{"a": 1, "a": 2}` | Reject fail-closed (`RAW_DUPLICATE_JSON_KEY`, `digest_computable: false`) |
| **`G-NEG-DUP-NFC`** | Raw JSON text `{"\u00e9": 1, "e\u0301": 2}` (distinct raw keys colliding after `v3Nfc`) | Reject fail-closed (`NORMALIZED_KEY_COLLISION`, `digest_computable: false`) |
| **`G-NFC-16-U0897`** | Cross-version R6 counterexample (`V3S-R6-F1`): (a) raw JSON `{"a\u0345\u0897": 1, "a\u0897\u0345": 2}` (key collision); (b) single-string `{"s": "a\u0345\u0897"}` vs `{"s": "a\u0897\u0345"}` | (a) Reject fail-closed (`NORMALIZED_KEY_COLLISION`, `digest_computable: false`) identically across Python (`15.0`/`15.1` host), Node (`16.0`/`17.0` host), and offline browsers; (b) both normalize via `V3-NFC-16.0.0` to identical UTF-8 bytes (`20` bytes, `"a\u0897\u0345"`, hex `61 e0 a2 97 cd 85`, SHA-256 `1e50984d73700ced7d656ce4e0f7e7c794f4b1ea1365aa4bb72b520ddd426461`) |
| **`G-NFC-16-U1E6E3`** | Post-16.0.0 Unicode `17.0` bidirectional immunity (`V3S-R6-F1`, `V3S-R7-F1`): strict RFC 8259 raw JSON `{"a\u0345\uD839\uDEE3":1,"a\uD839\uDEE3\u0345":2}` AND equivalent literal UTF-8 raw JSON (`U+1E6E3` = `0xF0 0x9E 0x9B 0xA3`) | Valid paired surrogates decode to `[0061, 0345, 1E6E3]` and `[0061, 1E6E3, 0345]` before lone-surrogate check; accepted by Phase 0 (no `NORMALIZED_KEY_COLLISION` even on Node `22.23` / Chromium `153` `Unicode 17.0` hosts) because `U+1E6E3` has `ccc = 0` under pinned `V3-NFC-16.0.0`; both variants serialize to identical `35` UTF-8 bytes & SHA-256 `5c1c51fcf05ec0aec2dd4779c3b8c18de910b4b6e0a2a2bdffc6a35ddd8c6126` across Python, Node.js, and Playwright Chromium |
| **`G-NEG-JSON-BRACED-ESCAPE`** | Invalid raw JSON wire syntax using JavaScript-only braced Unicode escape (`V3S-R7-F1`): literal raw JSON text `{"a\u0345\u{1E6E3}":1,"a\u{1E6E3}\u0345":2}` | Reject fail-closed at strict RFC 8259 JSON syntax parser (`INVALID_NON_FINITE_OR_TYPE`, `digest_computable: false`; verified identical across Python, Node.js, and Playwright Chromium) |
| **`G-NFC-16-UAX15-SUITE`** | Official Unicode `16.0.0` `NormalizationTest.txt` (SHA-256 `d8119714...`, `19,965` explicit NFC rows) + unlisted-scalar identity across all `1,112,064` valid Unicode scalars (`U+0000..U+10FFFF \ [U+D800..U+DFFF]`) + deterministic `58,493`-byte (`7ff52849...`) table regeneration & fail-closed corruption rejection | `100%` pass (`c2 == v3Nfc(c1) == v3Nfc(c2) == v3Nfc(c3)` & `c4 == v3Nfc(c4) == v3Nfc(c5)`; scalar corpus SHA-256 `6e0aaa17a82be5b6f410942f1f99ae77832fb630e98780c6eaf6779ab278235d`) in Python, Node.js, and offline Playwright Chromium |
| **`G-NEG-SURROGATE`** | Key or string value containing lone/unpaired UTF-16 surrogate (`"\ud800"`, `"\udfff"`, `"\uD839"`, `"\uDEE3"`, or reversed `"\uDEE3\uD839"`) — strictly distinct from valid paired surrogate `"\uD839\uDEE3"` which decodes to `U+1E6E3` before lone-surrogate checking | Reject fail-closed (`INVALID_UNICODE_SURROGATE`, `digest_computable: false`) |
| **`G-NEG-NONFINITE`** | `NaN`, `+Infinity`, `-Infinity`, JS `BigInt(1)`, boolean in numeric slot, or non-representable raw integer / Python `int` (`±9007199254740993`, **`±1000000000000000100`**, `100000000000000000001`, **`±999999999999999900000`**, `10^23` raw int) | Reject fail-closed (`INVALID_NON_FINITE_OR_TYPE`, `digest_computable: false`) |
| **`G-NEG-OVERFLOW`** | Decimal/exponent JSON literal or integer overflowing IEEE-754 binary64 (e.g., `1e400`, `1.7976931348623159e+308`) | Reject fail-closed (`INVALID_NON_FINITE_OR_TYPE`, `digest_computable: false`) |
| **`G-NEG-UNDERFLOW`** | Nonzero-mantissa decimal/exponent JSON literal underflowing to `±0.0` (e.g., `1e-400`, `1e-324`) at `*JsonText` boundary | Reject fail-closed (`INVALID_NON_FINITE_OR_TYPE`, `digest_computable: false`) |
| **`G-ROUNDTRIP-B64`** | Canonical `serialize → parse → serialize` round-trip over ALL accepted Table 6.1A vectors (`B64-01`..`B64-20`, including **`±1000000000000000128` → `"±1000000000000000128"`**, decimal/exponent `±1000000000000000100.0` & `±1.0000000000000001e18` → `"±1000000000000000128"`, adjacent `10^18` ULP neighbors `±1000000000000000000`/`±1000000000000000256`, **`±nextafter(1e21, 0) = ±999999999999999868928` → `"±999999999999999868928"`**, `±1e21 → "±1e+21"`, `±nextafter(1e21, inf) → "±1.0000000000000001e+21"`, power-of-two boundaries `2^52`/`2^53`/`2^53+2`/`2^54`/`2^60`/`2^69`, `-0.0 → 0`, `1e20 → 100000000000000000000`, `1e-6`, `1e-7`, `1.7976931348623157e+308`, `2.2250738585072014e-308`, `5e-324`, AND `>= 2,000` broad deterministic binary64 samples across all exponents `-1074..1023`) | Exact byte-for-byte invariance `serialize(parse(serialize(x))) === serialize(x)` AND `Python 3.12.2 === Node.js v22.23.1` |
| **`G-NEG-ORDER-PARAMS`** | Swap indices of `V` and `P` in `parameters` (same 19 symbols, non-canonical order) | Reject fail-closed (`primary_error_code: "ARRAY_ORDER_OR_SET_INVALID"`, `errors: ["ARRAY_ORDER_OR_SET_INVALID", "PROJECTION_DIGEST_MISMATCH"]`; P8 preserves input array order verbatim) |
| **`G-NEG-ORDER-CONTROLS`** | Swap indices of `NC-VAC` and `NC-POL` in `null_control_requirements` (same 6 IDs, non-canonical order) | Reject fail-closed (`primary_error_code: "ARRAY_ORDER_OR_SET_INVALID"`, `errors: ["ARRAY_ORDER_OR_SET_INVALID", "NULL_CONTROL_LINKAGE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]`; P8 preserves input array order verbatim) |
| **`G-NEG-ORDER-SET`** | Set `r_tip.charter_categories` to unsorted `["WHAT-IF PARAMETER", "UNVERIFIED NUMERICAL OUTPUT"]` | Reject fail-closed (`primary_error_code: "ARRAY_ORDER_OR_SET_INVALID"`, `errors: ["ARRAY_ORDER_OR_SET_INVALID", "PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]`; P8 preserves input array order verbatim) |
| **`G-NEG-P2`** | Any object at any depth containing `partial_diagnostic_rss_n`, `blade_force_n`, or `physical_discrimination_target_n` | Reject fail-closed (`UNAUTHORIZED_P2_COMPUTATIONAL_FIELD` + `PROJECTION_DIGEST_MISMATCH`) |
| **`G-INV-FILTER`** | Export triggered while UI filter shows only `PATENT_OMITTED_UNKNOWN` (4 rows) vs. unfiltered view (19 rows) | Exported JSON & Markdown bytes and SHA-256 digests MUST be **bit-for-bit identical** (all 19 parameters, 6 controls, 9 categories, 6 readiness items, epistemic classifications, and disclaimers retained) |

---

## 7. Four-Slice Future Implementation Architecture & Verification Contract (`V3S-R1-L1` Preserved; Slice Ownership Preserved from R5)

*Describing these four future slices does **NOT** authorize implementing any of them. Each slice requires: (1) independent ChatGPT acceptance (`0 HIGH, 0 MEDIUM/BLOCKING`) of this `V3-Spec` and owner-authorized merge of PR #38, AND (2) separate explicit owner kickoff authorization for that slice. No earlier slice requires implementation of any later slice.*

### 7.1 Four Separately Gated Future Implementation Slices *(ALL NOT AUTHORIZED)*

1. **`V3-A` — Parameter Provenance, Missing-Input Data Model, Dual-Embodiment Read-Only Projection & Integrity Validation:**
   - **Deliverables:** `scripts/generate_v3_planner_data.py` (`--check-committed`), `explorer/v3_nfc_16_0_0_tables.json` (`58,493` bytes, SHA-256 `7ff52849...`) & `.js` (`window.V3_NFC_16_0_0_TABLES_RAW_JSON` + `window.V3_NFC_16_0_0_TABLES`, pinned Unicode `16.0.0` `ccc`/`comp`/`decomp`/`source_sha256`/`unicode_version` tables generated per §6.1(1)(h)), `v3_planner_validator.py`, `explorer/v3_planner_data.json` & `.js` (`window.V3_PLANNER_DATA_RAW_JSON` encoding exact `V3PlannerBundle` covering BOTH `FIG_21` and `FIGS_4_TO_8`), `explorer/v3_planner_validator.js` (with `PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT`, portable zero-dependency UAX #15 `v3Nfc` engine using pinned `V3-NFC-16.0.0` with fail-closed table integrity check, recursive `v3StructurallyEqual`, `v3NormalizedStringSetEquals`, `v3IsStrictlyAsciiSortedUnique`, `projectClosed`, recursive Phase-0 structural validation, total §2.6.3 bundle envelope guards, pure-JS SHA-256, and `V3-CANON-JSON-1.0` serializer with exact mathematical integer Case 2 & array-order preservation), `tests/test_v3_planner_contracts.py`, CI `--check-committed` hook.
   - **Exclusions:** Zero UI components, zero HTML/CSS edits, zero exporters, zero export golden fixtures, zero P2 computational-output ingestion, zero frozen baseline edits.
   - **Acceptance & Gate:** Passes ALL 48 single-asset fixtures (`F1-POS-*` incl. separately parsed copies & `F1-POS-FIG21-SEP-COLL`, `F1-NEG-01`..`22E` incl. `U+0897`, `U+1E6E3` RFC 8259 surrogate-pair & literal UTF-8 variants, and `\u{1E6E3}` braced-escape syntax rejection), ALL 18 bundle fixtures (`B-POS-01`, `B-NEG-01`..`13`), `G-NFC-16-U0897`, `G-NFC-16-U1E6E3`, `G-NEG-JSON-BRACED-ESCAPE`, `G-NFC-16-UAX15-SUITE` (`19,965` official Unicode `16.0.0` vectors + `1,112,064` scalar identity + `58,493`-byte deterministic table regeneration, fail-closed corruption rejection, present/mismatched `V3_NFC_16_0_0_TABLES*` global rejection, and post-init global mutation immunity per §6.1(1)(h) `V3S-R8-L3`), `G-EDGE-01`..`04`, Table 6.1A (`B64-01`..`B64-20`) binary64 matrix + `G-ROUNDTRIP-B64`, **`G-FULL-FIG21-ASSET` (§6.5.1) & `G-FULL-FIGS48-ASSET` (§6.5.2)** schema/digest parity under isolated documentary trust root, `G-NEG-*`, and exact Python-vs-Node-vs-offline-browser canonical byte parity; independent ChatGPT review (`0 HIGH, 0 MEDIUM/BLOCKING`) + owner merge authorization required before `V3-B`.
2. **`V3-B` — Interactive 3D Educational Planner, Component Inspector, Provenance Presentation & Interface Acceptance Tests:**
   - **Deliverables:** `explorer/v3_planner_ui.js`, minimal additive tab/panel wiring in `explorer/index.html` & `explorer/explorer.css` (loading offline `explorer/v3_nfc_16_0_0_tables.js` before `explorer/v3_planner_validator.js`), `tests/test_v3_browser_smoke.py`.
   - **Exclusions:** Planner UI only; Sub-view 3 renders `READINESS_PLANNER_UNAVAILABLE_PENDING_V3_C`; Sub-view 4 renders non-functional placeholder `EXPORT_UNAVAILABLE_PENDING_V3_D` (zero premature readiness or exporter code); zero P2 computational figures; zero new HTTP endpoints.
   - **Acceptance & Gate:** Both embodiments selectable, 4-state machine (`INITIAL`, `VALID`, `INVALID`, `UNAVAILABLE`) verified including `VALID → INVALID` synchronous clearing, `<= 1 px` mobile/desktop overflow, offline `file://` verification (including `v3Nfc` browser parity on `U+0897` & `U+1E6E3`), Chapter 5 isolation, frozen V2 `PENDING_SCIENTIFIC_ACCEPTANCE` preserved; independent ChatGPT review + owner merge authorization required before `V3-C`.
3. **`V3-C` — Research-Readiness Assessment, Missing-Information Identification, Hypothesis Distinctions & Null-Control Research Planning:**
   - **Deliverables:** Additive readiness (`RR-01`..`RR-06`) & 6-control Null-Control Planner (`NC-VAC`..`NC-ISO`) UI wiring, extended contract & browser tests in `tests/test_v3_planner_contracts.py` & `tests/test_v3_browser_smoke.py`.
   - **Exclusions:** Sub-view 4 MUST STILL remain non-functional `EXPORT_UNAVAILABLE_PENDING_V3_D` placeholder; zero exporter implementation; zero P2 computational outputs; zero construction/HV operational steps.
   - **Acceptance & Gate:** Verbatim V2 §5 `NC-WALL` excerpts & qualification-preserving synthesis verified in DOM, all 6 evidence realms separated, `NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION` invariant; independent ChatGPT review + owner merge authorization required before `V3-D`.
4. **`V3-D` — Separately Authorized Deterministic JSON & Markdown Research-Plan Exporters, Canonical Serialization & End-to-End Acceptance Regression:**
   - **Deliverables:** `v3_research_plan_export.py`, `explorer/v3_planner_export.js`, Sub-view 4 validated preview & download wiring, `tests/test_v3_research_plan_exports.py`, extended browser invalidation/export-blocking tests in `tests/test_v3_browser_smoke.py`.
   - **Exclusions:** Zero P2 computational diagnostic numbers in previews or exports; zero wall-clock timestamps; zero manufacturing/HV operational guidance.
   - **Acceptance & Gate:** Bit-for-bit Python 3.12 vs. Chromium JS parity on BOTH embodiments (`FIG_21` & `FIGS_4_TO_8`) across `V3-CANON-JSON-1.0` and `V3-CANON-MD-1.0` owning all **4 complete export golden fixtures** (`G-FULL-FIG21-EXPORT-JSON` §6.5.3, `G-FULL-FIGS48-EXPORT-JSON` §6.5.4, `G-FULL-FIG21-EXPORT-MD` §6.5.5, `G-FULL-FIGS48-EXPORT-MD` §6.5.6) PLUS full **6-fixture end-to-end acceptance regression** (from §6.5.1–§6.5.2 assets through §6.5.3–§6.5.6 exports), lossless 17-column ledger & 14-field null controls, `G-INV-FILTER` invariance, and `EXPORT_BLOCKED_INVALID_OR_UNAVAILABLE_STATE` after invalidation; independent ChatGPT review + owner merge authorization required before marking V3 complete.

### 7.2 Required Fail-Closed Future Acceptance Matrix & Proposed Test Identifiers (`V3-VER-01`)

*(Specification only — zero frozen tests modified and zero new test files implemented during `V3-Spec`.)*

| # | Verification Domain | Owning Slice | Proposed Test File | Proposed Test Identifier(s) |
| --- | --- | --- | --- | --- |
| 1 | Dual-embodiment separately parsed & separately allocated positive controls (`F1-POS-FIG21-SEP-COLL`), total bundle validation (`B-POS-01`, `B-NEG-01`..`13` incl. malformed envelopes, cross-version `U+0897`/`U+1E6E3` & invalid `\u{1E6E3}` bundles) & pinned digest map | `V3-A` | `tests/test_v3_planner_contracts.py` | `test_v3a_dual_embodiment_separately_allocated_and_total_bundle_controls` |
| 2 | Pinned `V3-NFC-16.0.0` (`v3Nfc`), recursive `v3StructurallyEqual`, `v3NormalizedStringSetEquals`, `v3IsStrictlyAsciiSortedUnique`, recursive Phase-0 nested schema validation, all 43 negative asset fixtures (`F1-NEG-01`..`22E`), P8 array-order preservation & zero-bypass pipeline | `V3-A` | `tests/test_v3_planner_contracts.py` | `test_v3a_pinned_nfc16_recursive_structural_equality_nested_malformed_and_compound_fatal_fixtures` |
| 3 | All 4 omitted parameters incl. nonzero `D_enclosure` surrogate | `V3-A` | `tests/test_v3_planner_contracts.py` | `test_v3a_enforces_null_for_all_four_omitted_parameters_and_isolated_surrogate` |
| 4 | Source-ref nominal vs. patent nominal vs. consumed overrides | `V3-A` | `tests/test_v3_planner_contracts.py` | `test_v3a_distinguishes_source_ref_patent_nominal_and_override_non_inheritance` |
| 5 | Unauthorized P2 computational fields vs. generic extra keys | `V3-A`, `V3-D` | `tests/test_v3_planner_contracts.py`, `tests/test_v3_research_plan_exports.py` | `test_v3a_rejects_unauthorized_p2_computational_fields`, `test_v3d_exports_zero_p2_computational_figures` |
| 6 | `V3-NFC-16.0.0` deterministic `58,493`-byte (`7ff52849...`) table regeneration & fail-closed corruption rejection, UAX #15 conformance (`G-NFC-16-UAX15-SUITE`, `G-NFC-16-U0897`, `G-NFC-16-U1E6E3`, `G-NEG-JSON-BRACED-ESCAPE`), `V3-CANON-JSON-1.0` exact-integer Case 2 & `ECMA-262` Case 3 binary64 matrix (`B64-01`..`B64-20`), `G-ROUNDTRIP-B64`, `G-EDGE-01`..`04` & duplicate/surrogate rejection | `V3-A`, `V3-D` | `tests/test_v3_planner_contracts.py`, `tests/test_v3_research_plan_exports.py` | `test_v3a_pinned_nfc16_binary64_exact_integer_roundtrip_edge_vectors_and_duplicate_surrogate_rejection` |
| 7 | Embedded golden asset parity (`G-FULL-FIG21-ASSET`, `G-FULL-FIGS48-ASSET`) in `V3-A`; all 4 export golden fixtures & 6-fixture E2E parity in `V3-D` | `V3-A` (2 assets), `V3-D` (4 exports + 6 E2E) | `tests/test_v3_planner_contracts.py`, `tests/test_v3_research_plan_exports.py` | `test_v3a_embedded_golden_assets_parity`, `test_v3d_embedded_golden_exports_markdown_and_e2e_parity` |
| 8 | Lossless 17-column Markdown ledger, Eq. 4/11 & 14-field `NC-WALL` caveats | `V3-C`, `V3-D` | `tests/test_v3_research_plan_exports.py`, `tests/test_v3_browser_smoke.py` | `test_v3d_markdown_lossless_fields_and_python_js_parity`, `test_v3c_nc_wall_non_unique_inference_and_2d_caveat_parity` |
| 9 | Filtered export invariance & anti-construction/anti-certification policy | `V3-D` | `tests/test_v3_research_plan_exports.py` | `test_v3d_filtered_export_digest_invariance_and_anti_construction_policy` |
| 10 | 4-state machine, stale clearing, offline `file://` (incl. `v3Nfc` browser parity), accessibility & frozen baselines | `V3-B`, `V3-A` | `tests/test_v3_browser_smoke.py`, `tests/test_v3_planner_contracts.py` | `test_v3b_four_state_machine_and_valid_to_invalid_synchronous_clear`, `test_v3b_offline_responsive_keyboard_aria_chapter5_isolation`, `test_v3_preserves_frozen_blobs_v2_pending_literal_and_v1_bridge_allowlist` |

### 7.3 Explicit Separation from Subsequent `P3` Research

Track B **P3 (Physical Scalar-Field & Nuclear Hypotheses)** remains strictly outside V3-Spec (`mc_stability.ipynb`, `wave_3d.ipynb`, exotic material wave speeds, and superheavy nuclear stability claims are excluded).

---

## 8. Post-Merge Documentation Closeout Traceability Matrix (R8 Accepted & Merged; Closeout R1 — Not Self-Closed)

*Disclaimer: Records independent acceptance of `V3-Spec` R8 (`12eda279e8e9b1818898e6e1814b46447c030811`, accepted spec blob `2a0456415733ef77ffd99adfa6ad61e368409592`) via [Review #6430631219](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6430631219) (`PRR_kwDOOa0pb88AAAABf0ulMw`, archived verbatim in [2026-12-20-V3-SPEC-CHATGPT-R8-ACCEPTANCE-REVIEW.md](reviews/2026-12-20-V3-SPEC-CHATGPT-R8-ACCEPTANCE-REVIEW.md)), controlled merge of PR #38 into `main` at `7c2e971dbd1a4276e9b582efabbbbdc44e9107d2`, and post-merge closeout reconciliations for the three nonblocking LOW notes (`V3S-R8-L1`, `V3S-R8-L2`, `V3S-R8-L3`). Does **NOT** self-close the post-merge closeout items or represent the edited closeout spec blob as independently accepted before closeout review.*

| Governing Finding / Preserved Gate | Predecessor Traceability | Accepted / Closeout Verification Evidence | Current Status |
| --- | --- | --- | --- |
| **`V3S-R7-F1`, `V3S-R7-F2`, `V3S-R6-F1`** (Closed in R8 `#6430631219`) | R6 `#6344127833`, R7 `#6351976009`, independently verified & closed in R8 `#6430631219` | Independently verified and closed in [Review #6430631219](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6430631219) (`12eda279e8e9b1818898e6e1814b46447c030811`, spec blob `2a0456415733ef77ffd99adfa6ad61e368409592`); strict RFC 8259 `\uD839\uDEE3` + literal UTF-8 + braced-escape negatives, deterministic `58,493`-byte (`7ff52849...`) `V3-NFC-16.0.0` table recipe, full `1,112,064`-scalar repertoire, and P8 array preservation all preserved untouched. | **`CLOSED_IN_SCOPED_REVIEW`** *(R8 `#6430631219`)* |
| **`V3S-R8-L1`** (LOW / NONBLOCKING — Stale `64`-fixture text reference at `§6.5` line 1129) | R8 acceptance review `#6430631219` | Corrected `§6.5` line 1129 from `all 64 §2.7 asset/bundle fixtures` to `all 66 §2.7 asset/bundle fixtures (48 asset + 18 bundle, all mandatory)`, matching §2.7 and §7.1 with zero fixtures removed, relaxed, or deferred. | **`REMEDIATED_PENDING_INDEPENDENT_CLOSEOUT_REVIEW`** *(not self-closed)* |
| **`V3S-R8-L2`** (LOW / NONBLOCKING — Mutable PR #38 & Issue #39 metadata synchronization) | R8 acceptance review `#6430631219` | Reconciled mutable PR #38 description and Issue #39 body with exact R8 accepted & merged state (`7c2e971dbd1a4276e9b582efabbbbdc44e9107d2`, `mergedAt 2026-12-20T23:10:25Z`, integrated `main` CI `50692978868` `success` on Attempt 2) and linked the post-merge closeout Draft PR, without altering any historical comments or reviews; Issue #39 remains `OPEN`. | **`REMEDIATED_PENDING_INDEPENDENT_CLOSEOUT_REVIEW`** *(not self-closed)* |
| **`V3S-R8-L3`** (LOW / NONBLOCKING — Key-space lookup notation & verified private runtime table consumption in `§6.1(1)(h)`) | R8 acceptance review `#6430631219` | Clarified `§6.1(1)(h)` and `§7.1(1)` prose to unambiguously separate numeric Unicode code points (`cp`) from uppercase hexadecimal wire keys (`cpHex(cp)` / `pairHex(starter, cp)`), mandate private runtime table materialization (`decompByCp`/`cccByCp`/`compByPair` or consistent hex-key accessors on private verified clones) derived solely from verified raw bytes (`58,493` B / `7ff52849...`) or independently hash-checked parsed-only inputs, and require future `V3-A` tests for present/mismatched `V3_NFC_16_0_0_TABLES*` globals, raw-byte corruption, and post-init global mutation immunity — preserving the exact `58,493`-byte schema/pin and all 6 embedded golden fixtures byte-for-byte. | **`REMEDIATED_PENDING_INDEPENDENT_CLOSEOUT_REVIEW`** *(not self-closed)* |
| **Verbatim R8 Acceptance Review Archive & Owner Authorization B 5-File Allowlist** | Owner Authorization B (post-merge closeout) | Archived canonical R8 acceptance review `#6430631219` verbatim in [docs/reviews/2026-12-20-V3-SPEC-CHATGPT-R8-ACCEPTANCE-REVIEW.md](reviews/2026-12-20-V3-SPEC-CHATGPT-R8-ACCEPTANCE-REVIEW.md) (noting single trailing Unix LF `0x0A` added at EOF since live review body has no terminal LF), preserving R1–R7 archives byte-for-byte, all 6 embedded golden fixtures (`10/10` SHA-256 digests) byte-for-byte, and exact `<= 5`-file docs-only closeout diff against merged `main@7c2e971dbd1a4276e9b582efabbbbdc44e9107d2`. | **`PENDING_INDEPENDENT_CLOSEOUT_REVIEW`** |
| **`V3S-R5-F1`, `V3S-R5-F2`, `V3S-R1-F2`, `V3S-R1-F4`, `V3S-R1-L1`, Slice Ownership & Owner P2 Exclusion** | Independently closed in R1–R8 | Preserved value-based `v3StructurallyEqual`/`v3NormalizedStringSetEquals`/`v3IsStrictlyAsciiSortedUnique`, total §2.6.3 bundle guards, exact-integer binary64 Case 2 (`±1000000000000000128`), `NC-WALL` caveats, 4-state machine, 4-slice architecture (`V3-A`..`V3-D`) with resolved 2-asset vs 4-export ownership, and complete exclusion of P2 computational diagnostic figures untouched. | Preserved **`CLOSED_IN_SCOPED_REVIEW`** |
| **README, AGENTS, ROADMAP & Issue #39 Post-Merge Reconciliation** | Standing governance rule | Synchronized `README.md`, `AGENTS.md`, `docs/ROADMAP.md`, and [Issue #39](https://github.com/aguacatero/scalar-wave-viz/issues/39) to reflect `V3-Spec` R8 accepted & merged (`7c2e971d...`), post-merge closeout pending review, Track A `3/5 (60%)`, Track B `3/5 (60%)`, overall `6/10 (60%)`, `[ ] V3` unchecked, `assets/research-progress.svg` unchanged, and `V3-A`/`V3-B`/`V3-C`/`V3-D` NOT AUTHORIZED. | Synchronized; awaiting closeout R1 review |

---

## 9. Independent Review Acceptance Criteria (Post-Merge Documentation Closeout R1)

This post-merge documentation closeout Draft PR (`docs/v3-spec-merge-closeout`) is ready for independent ChatGPT closeout acceptance when:

1. Independent ChatGPT closeout R1 review verifies verbatim archival of canonical R8 acceptance review `#6430631219` in [docs/reviews/2026-12-20-V3-SPEC-CHATGPT-R8-ACCEPTANCE-REVIEW.md](reviews/2026-12-20-V3-SPEC-CHATGPT-R8-ACCEPTANCE-REVIEW.md) (with documented trailing-LF note) and accurate reconciliation of `V3S-R8-L1` (`66` fixtures), `V3S-R8-L2` (mutable PR #38 & Issue #39 metadata), and `V3S-R8-L3` (`§6.1(1)(h)` key-space separation & verified private runtime table consumption without altering the `58,493`-byte / `7ff52849...` table schema or pin).
2. All 6 complete schema-valid golden fixtures embedded verbatim in §6.5.1–§6.5.6 remain **100% byte-for-byte identical** to merged `main@7c2e971dbd1a4276e9b582efabbbbdc44e9107d2` (`10/10` verified SHA-256 digests unchanged), and the closeout diff strictly respects Owner Authorization B's **5-file maximum documentation-only allowlist** (`README.md`, `AGENTS.md`, `docs/ROADMAP.md`, `docs/V3_TEST_ARTICLE_PLANNER_SPEC.md`, `docs/reviews/2026-12-20-V3-SPEC-CHATGPT-R8-ACCEPTANCE-REVIEW.md`; zero production code, tests, runtime tables, or standalone fixtures).
3. All frozen baselines (`electrostatics_baseline.py` `97f65dfa...`, `electrostatics_numerics.py` `a29f1f3a...`, `docs/V1_SOLVER_INTEGRATION_SPEC.md` `3ccf8ae0...`, `docs/V2_FORCE_STORY_SPEC.md` `7d4b66be...`), `exodus_patent_geometry.py` (`18ae4dc4...`), active P2 R18 evidence (`e0058a78...` / `993ca4a6...`), all 8 historical R10–R17 artifacts, `assets/research-progress.svg` (`9f4c54ad...`), R1–R7 review archives, and all `357` existing regression tests remain completely untouched; Track A remains `3/5 (60%)`, Track B `3/5 (60%)`, overall `6/10 (60%)`, `[ ] V3` unchecked; `V3-A`/`V3-B`/`V3-C`/`V3-D`, `V4`, `P3`/`P4`, P2 R19, Explorer P2 computational-output integration, and physical construction remain explicitly `NOT AUTHORIZED`.
4. **Required Independent Acceptance Gate:** **`0 HIGH` and `0 MEDIUM/BLOCKING` findings** from independent ChatGPT closeout R1 review before requesting separate explicit owner merge authorization for the closeout Draft PR.
