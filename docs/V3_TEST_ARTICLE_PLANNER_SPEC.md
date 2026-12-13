# V3 Design Specification — Provisional Test-Article & Experiment Planner (Revision R4 — Draft for Independent Re-Review)

- **Status:** **IN PROGRESS — DRAFT R4 SPECIFICATION FOR INDEPENDENT RE-REVIEW (NOT YET INDEPENDENTLY ACCEPTED, NOT IMPLEMENTED, NOT MERGED).**
- **Operating Mode:** `MANUAL-ONLY`
- **Tracking Issue:** [Issue #39](https://github.com/aguacatero/scalar-wave-viz/issues/39) (`V3 — Provisional Test-Article & Experiment Planner`)
- **Draft PR:** [PR #38](https://github.com/aguacatero/scalar-wave-viz/pull/38) (`OPEN / DRAFT / UNMERGED`)
- **Specification Branch:** `docs/v3-test-article-planner-spec`
- **Prior Reviewed SHAs & Governing Independent Reviews:**
  - R3 SHA `24129341b235d2a3991bba661b2f7c17f5929f3c` — [ChatGPT Independent V3-Spec R3 Review #6321153348](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6321153348) (archived verbatim in [2026-12-13-V3-SPEC-CHATGPT-R3-REVIEW.md](reviews/2026-12-13-V3-SPEC-CHATGPT-R3-REVIEW.md); `VERDICT: REQUEST CHANGES — V3-Spec only`, `0 HIGH, 2 MEDIUM/BLOCKING [V3S-R3-F1, V3S-R3-F2], 0 LOW`; `V3S-R1-F2`, `V3S-R1-F4`, `V3S-R1-L1` preserved **`CLOSED_IN_SCOPED_REVIEW`**; Owner P2 computational-output exclusion preserved at specification level; GitHub `COMMENT` event treated as transport-only, not native approval or independently authenticated reviewer identity; both R3 findings are remediated below and **awaiting independent ChatGPT R4 verification**, not self-closed).
  - R2 SHA `736c64bf9313bb34a838b9311eafb60691628740` — [ChatGPT Independent V3-Spec R2 Review #6320530124](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6320530124) (archived verbatim in [2026-12-13-V3-SPEC-CHATGPT-R2-REVIEW.md](reviews/2026-12-13-V3-SPEC-CHATGPT-R2-REVIEW.md)).
  - R1 SHA `dc36e6b99d593965912e2231cf3b87a10b518ffb` — [ChatGPT Independent V3-Spec R1 Review #6317142618](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6317142618) (archived verbatim in [2026-12-13-V3-SPEC-CHATGPT-R1-REVIEW.md](reviews/2026-12-13-V3-SPEC-CHATGPT-R1-REVIEW.md)).
- **Authorization Scope:** **`V3-Spec` Specification Development ONLY.** All four future implementation slices (`V3-A`, `V3-B`, `V3-C`, `V3-D`), `V4`, `P3`/`P4` research, P2 R19, Explorer P2 computational-output integration, physical construction, and high-voltage operational execution remain **NOT AUTHORIZED**.
- **Owner Scope Direction (Preserved):** **All P2 computational diagnostic figures** (R18 diagnostic force values, solver resolution thresholds, partial uncertainty RSS/linear totals, and computed force-accounting results) remain **excluded** from proposed V3 planner views, runtime assets, export previews, and research-plan exports. Both documented US11511891B2 embodiments (`FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE` and `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`) and the four-slice architecture (`V3-A`, `V3-B`, `V3-C`, `V3-D`) are preserved.
- **Locally Installed Skills Applied (Specification & Contract Analysis Only):** `to-spec`, `domain-modeling`, `systematic-debugging`, `uncertainty-and-units`, `verification-before-completion` (verified installed under `~/.agents/skills/`; zero unauthorized skill installations; zero runtime code implementation).
- **Verified `main` Baseline:** `d435789507e77f55c6b3980575f017ab513875bb` (post-PR [#37](https://github.com/aguacatero/scalar-wave-viz/pull/37) P2 documentation closeout merge; integrated `main` CI [Run 48904923002](https://github.com/aguacatero/scalar-wave-viz/actions/runs/48904923002) `success`, `357` tests passing + V1 `--check-committed` + manifest provenance `P2_R17_REMEDIATION` + R10–R17 immutability `PASS` + mandatory R18 deterministic regeneration `PASS`).
- **Documentation-Only Complete Normative Golden Fixtures (6 Files, §6.5):**
  - [fig21_complete_planner_asset.json](fixtures/v3_spec_r4_golden/fig21_complete_planner_asset.json)
  - [figs48_complete_planner_asset.json](fixtures/v3_spec_r4_golden/figs48_complete_planner_asset.json)
  - [fig21_complete_research_plan_export.json](fixtures/v3_spec_r4_golden/fig21_complete_research_plan_export.json)
  - [figs48_complete_research_plan_export.json](fixtures/v3_spec_r4_golden/figs48_complete_research_plan_export.json)
  - [fig21_complete_research_plan_export.md](fixtures/v3_spec_r4_golden/fig21_complete_research_plan_export.md)
  - [figs48_complete_research_plan_export.md](fixtures/v3_spec_r4_golden/figs48_complete_research_plan_export.md)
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

**Implementation Gate:** **Do NOT begin any V3 implementation slice (`V3-A`, `V3-B`, `V3-C`, or `V3-D`) until this specification receives independent ChatGPT acceptance (`0 HIGH, 0 MEDIUM/BLOCKING`), owner-authorized merge of PR #38, AND separate explicit owner kickoff authorization for that slice.**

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

## 2. Dual-Embodiment Authoritative Registry, Parameter Provenance & Deterministic Production Validation (`V3S-R3-F1` & `V3S-R3-F2` Remediated)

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

### 2.6 Single Deterministic Production Validation Pipeline (`V3-PROV-06`, `V3S-R3-F1` Remediated)

**Core Rule:** Copying source SHA-256 strings into a projected asset NEVER independently establishes projection integrity. Every positive and negative acceptance fixture in §2.7 executes through the **exact same single production pipeline** below with **ZERO test-only schema bypasses**.

#### 2.6.1 Per-Embodiment Independently Pinned Trust Roots (Production vs. Documentation Fixtures)

1. **Production Trust Root (compiled into future Slice `V3-A` read-only validators `explorer/v3_planner_validator.js` & `v3_planner_validator.py`, strictly separate from the untrusted JSON data file):**
   - `PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT["FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"]` (64-hex digest of the production FIG. 21 preimage),
   - `PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT["FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"]` (64-hex digest of the production FIGS. 4–8 preimage),
   - `PINNED_SOURCE_COMMIT_SHA` (real 40-hex commit SHA at `V3-A` generation),
   - `PINNED_V3_SPEC_BLOB_SHA1` (real 40-hex Git blob SHA-1 of the accepted `docs/V3_TEST_ARTICLE_PLANNER_SPEC.md`).
2. **Documentation-Only Fixture Trust Root (strictly isolated from production):**
   - Used ONLY to verify the 6 complete documentation-only golden fixtures in §6.5 (`DOC_FIXTURE_SOURCE_COMMIT_SHA = "1111111111111111111111111111111111111111"`, `DOC_FIXTURE_V3_SPEC_BLOB_SHA1 = "2222222222222222222222222222222222222222"`, `DOC_FIXTURE_PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT`). Future production validators MUST reject any asset carrying those documentary anchor SHAs (`SOURCE_PROVENANCE_MISMATCH` + `PROJECTION_DIGEST_MISMATCH`).

#### 2.6.2 Three-Phase Single-Asset Production Validation Algorithm (`validateV3PlannerAsset`)

- **Phase 0 — Fatal Short-Circuit Parse, Encoding, Version & Structural Container-Type Gate (`digest_computable: false` on failure):**
  Executes strictly in the order below and **returns immediately** on the first violation because malformed syntax, invalid Unicode, non-finite numbers, unknown schema/embodiment identity, or missing/wrong-typed structural containers cannot be safely traversed or canonically hashed:
  1. `RAW_DUPLICATE_JSON_KEY`: (JSON text entrypoint only) any JSON object contains duplicate raw keys.
  2. `NORMALIZED_KEY_COLLISION`: any object contains two keys whose Unicode NFC forms collide.
  3. `INVALID_UNICODE_SURROGATE`: invalid UTF-8 bytes or any lone UTF-16 surrogate (`U+D800..U+DFFF`) in any key or string value at any depth.
  4. `INVALID_NON_FINITE_OR_TYPE`: invalid JSON syntax, non-object root, `NaN`/`±Infinity`, binary64 overflow literal (e.g., `1e400`), `BigInt` / unsafe integer `|n| > 2^53 - 1`, `undefined`/function/symbol/circular reference, or boolean in a numeric slot.
  5. `UNSUPPORTED_SCHEMA_VERSION`: `asset.schema_version !== "v3.0"`.
  6. `UNKNOWN_EMBODIMENT_ID`: `typeof asset.embodiment_id !== "string"` OR `asset.embodiment_id` not in `{"FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE", "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"}`.
  7. `ASSET_STRUCTURAL_SHAPE_INVALID`: **Strictly structural container and primitive-type verification ONLY** — confirms all 14 required top-level keys exist with their required structural JSON type (`string` for string/enum/literal slots, `integer` [non-boolean] for `num_blades`, 64-hex lowercase string for `projection_payload_sha256`, plain `object` for `epistemic_classifications`, `governance_and_scientific_disclosures`, `source_provenance`, and `array` of plain objects for `parameters`, `planner_categories`, `null_control_requirements`, `research_readiness_checklist`; on each `parameters[i]`, verifies all 18 required keys exist with structural types: `string` for the 8 text/enum slots, `boolean` for the 2 boolean slots, finite `number | null` for the 4 numeric value slots, `string[]` for `charter_categories` & `planner_categories`, and `object | null` for `override_context` & `modeling_surrogate_disclosure`).
  - **Explicit Phase-0 Boundary (Eliminates R3 Short-Circuit Conflict):** Phase 0 does **NOT** reject unexpected extra keys (including injected P2 keys) and does **NOT** reject tampered semantic constant literals (such as `combined_uncertainty_rss_n: 0`, `p2_computational_resolution_code: "RESOLVED"`, or `num_blades: 1` on `FIG_21`). Consequently, **whenever Phase 0 passes, the input is mathematically guaranteed to be canonically serializable under `V3-CANON-JSON-1.0` (`digest_computable === true`), has a validated `embodiment_id`, and is safe for full non-short-circuiting Phase-1 and Phase-2 inspection.**

- **Phase 1 — Non-Short-Circuiting Authoritative Semantic Predicates (`P1`, `P0_EXTRA`, `P2`–`P7`; `digest_computable: true`):**
  Let `AUTH = AUTH_BY_EMBODIMENT[asset.embodiment_id]` and `OTHER_AUTH = AUTH_BY_EMBODIMENT[other_embodiment_id]`. ALL predicates below execute unconditionally without early return and insert every triggered code into set `E`:
  - **`P1` (`UNAUTHORIZED_P2_COMPUTATIONAL_FIELD`):** Recursively traverses every object at every nesting depth in `asset`; fires iff any object contains a key whose NFC form is in `FORBIDDEN_P2_COMPUTATIONAL_KEYS` (exact 21-key deny-list: `partial_diagnostic_rss_n`, `partial_diagnostic_linear_n`, `partial_diagnostic_components_n`, `partial_diagnostic_rss_display`, `partial_diagnostic_linear_display`, `partial_budget_status`, `physical_discrimination_target_n`, `blade_force_n`, `ground_force_n`, `dielectric_force_n`, `wall_reaction_n`, `h1_force_n`, `solver_residual_n`, `mesh_discretization_n`, `domain_clearance_n`, `axial_grid_sensitivity_estimate_n`, `discrete_momentum_closure_n`, `solver_linear_algebra_n`, `force_budget`, `convergence_metrics`, `p2_solver_results`).
  - **`P0_EXTRA` (`UNEXPECTED_EXTRA_KEY`):** Traverses every schema-governed object in `asset`; fires iff any object contains a key `k` NOT in that interface's closed allowed-key set (§2.5) **AND** `NFC(k) ∉ FORBIDDEN_P2_COMPUTATIONAL_KEYS`.
    - **Suppression Rule S1:** Keys in `FORBIDDEN_P2_COMPUTATIONAL_KEYS` are owned exclusively by `P1` and NEVER also trigger `UNEXPECTED_EXTRA_KEY`. All subsequent semantic predicates (`P3`, `P4`, `P5`, `P6`, `P7`) project each object onto its closed allowed-key set before field comparison so an injected extra key never spuriously triggers a content-tampering code.
  - **`P2` (`BLADE_COUNT_MISMATCH`):** Fires iff `asset.num_blades !== AUTH.num_blades`.
  - **`P3` (`SOURCE_PROVENANCE_MISMATCH`):** Fires iff closed projection of `asset.source_provenance` does not deep-equal `AUTH.source_provenance` (including exact `repository`, pinned `source_commit_sha`, pinned `v3_spec_blob_sha1`, `patent_geometry_source_blob_sha1 === "18ae4dc40c59dbaaa6a985c6260f9435daa4e272"`, `computational_outputs_ingested === false`, documentary R18 hashes, and all 4 frozen kernel/spec blobs).
  - **`P4` (Authoritative 19-Record Parameter Table — 6 Sub-Predicates with Explicit Overlap & Suppression Rules):**
    Let `SYM_ORDER` be the 19 canonical symbols (§2.4), `OMITTED_SYMS = {"r_tip", "tan_delta", "D_enclosure", "wiring_geometry"}`, and `EMBODIMENT_DIFF_SYMS = {"W_base", "epsilon_r"}`.
    - **`P4a` (`PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID`):** Fires iff `asset.parameters.length !== 19` OR `set(p.symbol) !== set(SYM_ORDER)` (missing, duplicate, or unknown symbol).
    - **`P4b` (`ARRAY_ORDER_OR_SET_INVALID`):** Fires iff:
      1. `P4a` did NOT fire AND `[p.symbol for p in asset.parameters] !== SYM_ORDER` (**Suppression Rule S2:** parameter-order check is suppressed whenever `P4a` fires because symbol identity is already broken); OR
      2. Any fixed-order top-level array (`planner_categories`, `null_control_requirements`, `research_readiness_checklist`) has the exact required ID set in the wrong canonical order; OR
      3. Any set-valued string array (`charter_categories`, `planner_categories`, `linked_symbols`, `linked_control_ids`, `primary_confounders`, `linked_missing_parameters`, `required_co_controls`) is not strictly ASCII-sorted and duplicate-free.
    - **`P4c` (`UNKNOWN_PARAMETER_COERCED`):** Evaluates each record `p` with `p.symbol ∈ OMITTED_SYMS`. Fires iff ANY of the 9 omitted-unknown fields (`P4c_OWNED = {provenance_category, planner_value_si, source_reference_nominal_si, patent_nominal_si, model_consumed_si, display_value, missing_info_status, blocks_physical_specification, modeling_surrogate_disclosure}`) differs from `AUTH[p.symbol]`.
    - **`P4d` (`OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION`):** Evaluates each record `p` with `p.symbol ∈ SYM_ORDER`. Fires iff:
      - (`p.is_override_from_source_reference_nominal === true` AND (`p.provenance_category === "PATENT_EXPLICIT_VALUE"` OR `"WHAT-IF PARAMETER" ∉ p.charter_categories` OR `p.override_context === null`)), OR
      - (`p.is_override_from_source_reference_nominal === false` AND `p.override_context !== null`), OR
      - (`p.symbol ∉ OMITTED_SYMS` AND `p.model_consumed_si !== p.source_reference_nominal_si` AND `p.is_override_from_source_reference_nominal !== true`).
    - **`P4e` (`EMBODIMENT_PARAMETER_MISMATCH`):** Evaluates each record `p` with `p.symbol ∈ EMBODIMENT_DIFF_SYMS` (`W_base`, `epsilon_r`). Fires iff `p` (closed projection) differs from `AUTH[p.symbol]` AND ANY of: `p.planner_value_si === OTHER_AUTH[p.symbol].planner_value_si`, `p.model_consumed_si === OTHER_AUTH[p.symbol].model_consumed_si`, `(p.override_context !== null && p.override_context.embodiment_id !== asset.embodiment_id)`, or `(p.is_override_from_source_reference_nominal === OTHER_AUTH[p.symbol].is_override_from_source_reference_nominal && p.is_override_from_source_reference_nominal !== AUTH[p.symbol].is_override_from_source_reference_nominal)`. Owns the 5 embodiment-differing fields `P4e_OWNED = {planner_value_si, model_consumed_si, display_value, is_override_from_source_reference_nominal, override_context}`.
    - **`P4f` (`PARAMETER_TABLE_TAMPERED`):** Fires iff EITHER:
      1. **Category-Count Drift:** `P4a` did NOT fire (**Suppression Rule S4:** suppressed when `P4a` fires so pure missing/duplicate/extra-symbol mutations do not also emit spurious `PARAMETER_TABLE_TAMPERED`) AND provenance-category counts across `asset.parameters` do not equal `(7 PATENT_EXPLICIT_VALUE, 3 DERIVED_FROM_PATENT, 2 EXTERNAL_ESTIMATE_FOR_UNSPECIFIED, 3 MODELING_ASSUMPTION, 4 PATENT_OMITTED_UNKNOWN)`; OR
      2. **Residual Per-Record Field Tampering (**Suppression Rule S3**):** For some `p` with `p.symbol ∈ SYM_ORDER`, there exists a closed field `k` NOT in `owned(p)` where `p[k] !== AUTH[p.symbol][k]`, where `owned(p)` is the union of `P4c_OWNED` (iff `P4c` fired on `p`) and `P4e_OWNED` (iff `P4e` fired on `p`). *(Note: `P4d` does NOT suppress `P4f`, so tampering `V` into an illegal patent-explicit override deterministically reports BOTH `OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION` AND `PARAMETER_TABLE_TAMPERED`.)*
  - **`P5` (`GOVERNANCE_DISCLOSURE_TAMPERED`):** Fires iff closed projection of `asset.governance_and_scientific_disclosures` (including the 2-item `contested_derivation_proof_obligations` array for Eq. 4 & Eq. 11) does not deep-equal `AUTH.governance_and_scientific_disclosures`.
  - **`P6` (`NULL_CONTROL_LINKAGE_TAMPERED`):** Fires iff closed projection of `asset.null_control_requirements` (all 6 records, 14 fields each, including `NC-WALL` caveats and non-unique inference qualifications) does not deep-equal `AUTH.null_control_requirements`.
  - **`P7` (`MANDATORY_DISCLAIMER_OR_EPISTEMIC_TAMPERED`):** Fires iff any of `asset_kind`, `overall_readiness_status`, `mandatory_safety_and_non_construction_disclaimer`, closed `epistemic_classifications`, closed `planner_categories` (9 records), or closed `research_readiness_checklist` (6 records) differs from `AUTH`.

- **Phase 2 — Non-Short-Circuiting Pinned Embodiment Digest Check (`P8`; `digest_computable: true`):**
  Constructs the preimage object by omitting ONLY top-level `projection_payload_sha256` (preserving all other keys including any injected extra keys or tampered values), serializes with `V3-CANON-JSON-1.0`, computes lowercase 64-hex SHA-256 (`computed_sha`), and emits `PROJECTION_DIGEST_MISMATCH` iff `computed_sha !== asset.projection_payload_sha256` OR `computed_sha !== PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT[asset.embodiment_id]`.

#### 2.6.3 Bundle-Level Validation Algorithm (`validateV3PlannerBundleJsonText`)

1. If `rawText` is `null`, `undefined`, non-string, or empty/whitespace-only: short-circuit with `primary_error_code = "BUNDLE_UNAVAILABLE"`, `errors = ["BUNDLE_UNAVAILABLE"]` (maps UI to `UNAVAILABLE` state).
2. Run Phase-0 strict JSON text parser (`RAW_DUPLICATE_JSON_KEY`, `NORMALIZED_KEY_COLLISION`, `INVALID_UNICODE_SURROGATE`, `INVALID_NON_FINITE_OR_TYPE`). Short-circuit on failure.
3. Verify `schema_version === "v3.0"` (`UNSUPPORTED_SCHEMA_VERSION`).
4. Verify exact closed 4-key bundle envelope (`assets_by_embodiment` plain object, `bundle_kind === "V3_PLANNER_DUAL_EMBODIMENT_BUNDLE"`, `default_embodiment_id === "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"`, `schema_version === "v3.0"`); short-circuit on mismatch with `BUNDLE_STRUCTURAL_SHAPE_INVALID`.
5. Check required embodiment key set `REQ = {"FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE", "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"}` (non-short-circuiting):
   - If `REQ` is not a subset of `keys(assets_by_embodiment)`: add `BUNDLE_REQUIRED_EMBODIMENT_MISSING`.
   - If `keys(assets_by_embodiment)` is not a subset of `REQ`: add `BUNDLE_UNEXPECTED_EMBODIMENT_KEY`.
   - For each valid key `K ∈ keys(assets_by_embodiment) ∩ REQ`:
     - If `assets_by_embodiment[K]` is a plain object AND `assets_by_embodiment[K].embodiment_id !== K`: add `BUNDLE_EMBODIMENT_KEY_MISMATCH`.
     - Run `validateV3PlannerAssetObject(assets_by_embodiment[K])`, record under `result.assets[K]`, and union its `errors` into bundle `errors`.
6. Compute `ok = (errors.length === 0)`, sort `errors` in ASCII order, and select `primary_error_code` by the single total precedence rank below.

#### 2.6.4 Single Total Error Precedence Rank (All 26 Error Codes — Phase 0 + Bundle + Phase 1 + Phase 2)

`1. BUNDLE_UNAVAILABLE` > `2. RAW_DUPLICATE_JSON_KEY` > `3. NORMALIZED_KEY_COLLISION` > `4. INVALID_UNICODE_SURROGATE` > `5. INVALID_NON_FINITE_OR_TYPE` > `6. UNSUPPORTED_SCHEMA_VERSION` > `7. BUNDLE_STRUCTURAL_SHAPE_INVALID` > `8. BUNDLE_REQUIRED_EMBODIMENT_MISSING` > `9. BUNDLE_UNEXPECTED_EMBODIMENT_KEY` > `10. BUNDLE_EMBODIMENT_KEY_MISMATCH` > `11. UNKNOWN_EMBODIMENT_ID` > `12. ASSET_STRUCTURAL_SHAPE_INVALID` > `13. UNAUTHORIZED_P2_COMPUTATIONAL_FIELD` > `14. UNEXPECTED_EXTRA_KEY` > `15. BLADE_COUNT_MISMATCH` > `16. SOURCE_PROVENANCE_MISMATCH` > `17. EMBODIMENT_PARAMETER_MISMATCH` > `18. PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID` > `19. ARRAY_ORDER_OR_SET_INVALID` > `20. UNKNOWN_PARAMETER_COERCED` > `21. OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION` > `22. PARAMETER_TABLE_TAMPERED` > `23. GOVERNANCE_DISCLOSURE_TAMPERED` > `24. NULL_CONTROL_LINKAGE_TAMPERED` > `25. MANDATORY_DISCLAIMER_OR_EPISTEMIC_TAMPERED` > `26. PROJECTION_DIGEST_MISMATCH`.

### 2.7 Audited Concrete Asset & Bundle Acceptance Fixtures (`V3S-R3-F1` Remediated; Future Slice `V3-A`)

Every fixture below represents a **single concrete mutation** (all compound R3 mutations split into separate fixtures) evaluated through the **exact same single production algorithm (§2.6.2–§2.6.3)** with **ZERO test-only bypasses**:

#### Table 2.7A — Single-Asset Fixtures (`28` Concrete Cases: `2` Positive + `26` Negative)

| Fixture ID | Concrete Input / Mutation (Baseline = Valid Complete `FIG_21` Asset Unless Noted) | `ok` | `digest_computable` | Exact `primary_error_code` | Exact `errors` Set (ASCII-Sorted) |
| --- | --- | --- | --- | --- | --- |
| **`F1-POS-FIG21`** | Complete canonical `FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE` asset (`num_blades=9`, `W_base=0.05715`, `epsilon_r=3.8`) | `true` | `true` | `null` | `[]` |
| **`F1-POS-FIGS48`** | Complete canonical `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC` asset (`num_blades=1`, `W_base=0.03`, `epsilon_r=1`) | `true` | `true` | `null` | `[]` |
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

#### Table 2.7B — Bundle-Level Fixtures (`6` Concrete Cases: `1` Positive + `5` Negative)

| Fixture ID | Concrete Bundle Input / Mutation | `ok` | Exact `primary_error_code` | Exact `errors` Set (ASCII-Sorted) |
| --- | --- | --- | --- | --- |
| **`B-POS-01`** | Complete `V3PlannerBundle` JSON text containing both valid `FIG_21` and `FIGS_4_TO_8` assets under matching keys | `true` | `null` | `[]` |
| **`B-NEG-01`** | Omit `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC` from `assets_by_embodiment` | `false` | `BUNDLE_REQUIRED_EMBODIMENT_MISSING` | `["BUNDLE_REQUIRED_EMBODIMENT_MISSING"]` |
| **`B-NEG-02`** | Add extra unknown key `"FIG_99"` to `assets_by_embodiment` | `false` | `BUNDLE_UNEXPECTED_EMBODIMENT_KEY` | `["BUNDLE_UNEXPECTED_EMBODIMENT_KEY"]` |
| **`B-NEG-03`** | Key-to-inner mismatch: store valid `FIGS_4_TO_8` asset under key `assets_by_embodiment["FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"]` | `false` | `BUNDLE_EMBODIMENT_KEY_MISMATCH` | `["BUNDLE_EMBODIMENT_KEY_MISMATCH"]` |
| **`B-NEG-04`** | Wrong `bundle_kind: "WRONG_KIND"` | `false` | `BUNDLE_STRUCTURAL_SHAPE_INVALID` | `["BUNDLE_STRUCTURAL_SHAPE_INVALID"]` |
| **`B-NEG-05`** | Missing / `null` / empty bundle text (`window.V3_PLANNER_DATA_RAW_JSON` absent) | `false` | `BUNDLE_UNAVAILABLE` | `["BUNDLE_UNAVAILABLE"]` |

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

## 6. Named Serialization Profiles (`V3-CANON-JSON-1.0` & `V3-CANON-MD-1.0`), Complete Export Mapping & Six Complete Golden Fixtures (`V3S-R3-F2` Remediated)

*Specification only — actual production serializers, validators, and exporters are **NOT implemented** during `V3-Spec`. Independent temporary, uncommitted Python 3.12.2 and Node.js v22.23.1 scripts verified byte-for-byte parity of all 6 complete golden fixtures and 4 edge vectors below and were deleted prior to commit.*

### 6.1 Named Canonical JSON Serialization Profile: `V3-CANON-JSON-1.0` (`V3-CANON-01`, `V3S-R3-F2`)

**Profile Identity:** **`V3-CANON-JSON-1.0`** is a **project-specific canonical JSON profile** built on RFC 8785 (JCS) number-formatting (`ECMA-262 §6.1.6.1.20`) and string-escaping primitives, extended with mandatory Unicode NFC normalization, 2-space pretty-printing, single space after `:`, Unix LF (`\n`), and a single trailing LF (`\n`). **It is explicitly NOT unmodified compact RFC 8785.**

1. **Pre-Serialization Strict Input Gate (Phase 0 — Fail-Closed Before Canonicalization):**
   - **Raw Duplicate-Key Rejection (`RAW_DUPLICATE_JSON_KEY`):** Raw JSON text MUST be parsed with a duplicate-key-detecting parser (Python `object_pairs_hook` tracking seen raw keys; JS strict token pre-scanner before `JSON.parse`) — rejecting any object containing duplicate raw keys (e.g., `{"a": 1, "a": 2}`).
   - **NFC-Normalized Key-Collision Rejection (`NORMALIZED_KEY_COLLISION`):** Normalize every object key to Unicode **NFC** (`unicodedata.normalize("NFC", k)` in Python; `k.normalize("NFC")` in JS). If two distinct raw keys normalize to the same NFC string (e.g., `"\u00e9"` and `"e\u0301"`), reject fail-closed (`NORMALIZED_KEY_COLLISION`).
   - **Lone-Surrogate & Invalid-Unicode Rejection (`INVALID_UNICODE_SURROGATE`):** Reject any invalid UTF-8 byte sequence and any lone UTF-16 surrogate code point (`U+D800..U+DFFF`, e.g., `"\ud800"`, `"\udfff"`) in any object key or string value.
   - **IEEE-754 Binary64 Input Conversion & Finite Range Domain (`INVALID_NON_FINITE_OR_TYPE`):**
     - All numeric values belong strictly to the finite IEEE-754 binary64 floating-point domain (`|x| <= 1.7976931348623157e+308`, excluding `NaN`, `+Infinity`, `-Infinity`).
     - When parsing JSON text, decimal numeric literals are converted to IEEE-754 binary64 using **round-to-nearest, ties-to-even** (`strtod` / Python `float()` / ECMAScript `Number()`). Any literal whose magnitude overflows binary64 to `±Infinity` (e.g., `1e400`) MUST be rejected fail-closed (`INVALID_NON_FINITE_OR_TYPE`).
     - Finite subnormal binary64 values (down to `5e-324`) and negative zero (`-0.0`) are valid finite inputs.
     - Exact integers passed programmatically MUST lie within exact binary64 safe-integer bounds `|n| <= 2^53 - 1` (`9007199254740991`); `BigInt`, unbounded Python `int` with `|n| > 9007199254740991`, and booleans in numeric slots MUST be rejected fail-closed (`INVALID_NON_FINITE_OR_TYPE`).
2. **Exact String Escaping & UTF-8 Encoding:**
   - Normalize every string key and string value to Unicode **NFC**; encode as **UTF-8 without BOM**.
   - Escape **ONLY**: `U+0022` (`"`) → `\"`, `U+005C` (`\`) → `\\`, `U+0008` → `\b`, `U+000C` → `\f`, `U+000A` → `\n`, `U+000D` → `\r`, `U+0009` → `\t`, and all remaining control characters `U+0000..U+001F` → lowercase `\u00xx`. Emit ALL printable NFC code points `>= U+0020` (excluding `"` and `\`) as raw UTF-8 characters (`ensure_ascii=False`).
3. **Exact Number & Exponent Formatting (`ECMA-262 §6.1.6.1.20` / `RFC 8785 §3.2.2.3` — Zero Leading Exponent Zeros):**
   - Normalize `-0.0` and `+0.0` strictly to `"0"`.
   - For every finite nonzero IEEE-754 binary64 value $x$, compute its shortest round-trip decimal significand (`s`, $k$ digits, no trailing zeros, decimal exponent $n$ such that $x = \pm \text{int}(s) \cdot 10^{n-k}$):
     - If $k \le n \le 21$: `sign + s + ("0" * (n - k))` (e.g., `25000.0 → "25000"`, `1e20 → "100000000000000000000"`, `9007199254740991 → "9007199254740991"`).
     - Else if $0 < n \le 21$: `sign + s[0:n] + "." + s[n:k]`.
     - Else if $-6 < n \le 0$: `sign + "0." + ("0" * (-n)) + s` (e.g., `1e-6 → "0.000001"`).
     - Otherwise ($n \le -6$ or $n > 21$, i.e., $|x| < 10^{-6}$ or $|x| \ge 10^{21}$): emit significand (`s` if $k = 1$, else `s[0] + "." + s[1:]`), followed by lowercase `'e'`, mandatory explicit sign (`'+'` if $n - 1 \ge 0$, `'-'` if $n - 1 < 0$), and the decimal integer $|n - 1|$ with **ZERO leading zeros** (e.g., `1e-7 → "1e-7"`, `-1e-9 → "-1e-9"`, `5e-10 → "5e-10"`, `5e-324 → "5e-324"`, `1e21 → "1e+21"`, `1.7976931348623157e+308 → "1.7976931348623157e+308"` — NEVER `"1e-07"` or `"1e+021"`).
   - Python implementations MUST use an explicit ECMA-262 formatter (never raw `json.dumps` or `repr(float)` which zero-pad single-digit exponents).
4. **Object-Key Ordering, Whitespace & Array Rules:**
   - Sort object keys in ascending **UTF-16 code-unit order** (`key=lambda s: s.encode("utf-16-be")` in Python; standard UTF-16 `<` in JS).
   - Indentation: `2` ASCII spaces per nesting level; `": "` between key and value; empty arrays `[]`, empty objects `{}`; Unix LF (`\n`, `0x0A`); zero trailing spaces; exactly one trailing `\n` at EOF.
   - Fixed-order arrays (`parameters` [19], `null_control_requirements` [6], `planner_categories` [9], `research_readiness_checklist` [6], `contested_derivation_proof_obligations` [2]) preserve exact canonical index order. Set-valued string arrays are strictly ASCII-sorted and duplicate-free.
5. **Exact Digest Preimage & Schema Version Migration (`V3-CANON-03`):**
   - `V3PlannerAsset.projection_payload_sha256` = lowercase 64-hex SHA-256 of the `V3-CANON-JSON-1.0` UTF-8 bytes of the complete 14-key asset **with top-level `projection_payload_sha256` omitted** (13-key preimage).
   - `V3ResearchPlanExport.export_payload_sha256` = lowercase 64-hex SHA-256 of the `V3-CANON-JSON-1.0` UTF-8 bytes of the complete 14-key export **with top-level `export_payload_sha256` omitted** (13-key preimage).
   - `schema_version` (`"v3.0"`) fails closed (`UNSUPPORTED_SCHEMA_VERSION`) on any unknown or unrecognized version string.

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
   - **Typed Scalar Rendering:** `null` → `null`; `boolean` → `true` / `false`; `number` → exact `V3-CANON-JSON-1.0` ECMA-262 shortest-roundtrip string; `string[]` → items joined with `", "` (comma + single ASCII space), or literal `none` iff empty (`[]`).
   - **Table Cell Escaping (`escapeMdCell(v)`):** Render scalar/list per above, normalize to NFC, replace `\r\n|\r|\n` with `" "`, trim leading/trailing ASCII spaces, escape `\` → `\\`, then escape `|` → `\|`.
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

### 6.5 Six Complete Schema-Valid Normative Golden Fixtures (`V3-CANON-02`, `V3S-R3-F2` Remediated)

All **six complete normative golden fixtures** below satisfy their complete closed schemas (§2.5) with all 14 top-level keys, all 19 parameters (18 fields each), all 9 planner categories, all 6 null controls (14 fields each), all 6 research-readiness items, complete `epistemic_classifications`, complete Eq. 4/11 obligations, zero P2 computational outputs, and **100% verified Python 3.12.2 == Node.js v22.23.1 UTF-8 byte & SHA-256 parity**.

**Isolated Documentation-Only Fixture Trust Root (Preventing Cryptographic Self-Reference):**
- `DOC_FIXTURE_SOURCE_COMMIT_SHA`: `"1111111111111111111111111111111111111111"`
- `DOC_FIXTURE_V3_SPEC_BLOB_SHA1`: `"2222222222222222222222222222222222222222"`
- `DOC_FIXTURE_PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT["FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"]`: `"9d0857d5c8386c4e9b85d4207f6b0805b98a80cc2dab7560c41631e64d7d30c4"`
- `DOC_FIXTURE_PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT["FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"]`: `"4d9973ca1f09ffe225680a79af8e6b88777f81ef09b670e62b7084d857afbd1d"`
- *(All frozen source/kernel blobs and P2 R18 documentary hashes inside all 6 fixtures match live `main@d435789507e77f55c6b3980575f017ab513875bb` verbatim. Production Slice `V3-A` stamps real production commit/spec SHAs and rejects documentary anchors.)*

| # | Golden Fixture ID | Documentation-Only Fixture File | Schema / Profile | Preimage UTF-8 Bytes & SHA-256 (`projection_payload_sha256` / `export_payload_sha256`) | Full Serialized File UTF-8 Bytes & SHA-256 |
| --- | --- | --- | --- | --- | --- |
| 1 | **`G-FULL-FIG21-ASSET`** | [fig21_complete_planner_asset.json](fixtures/v3_spec_r4_golden/fig21_complete_planner_asset.json) | `V3PlannerAsset` (14 keys, 19 params, `num_blades=9`) / `V3-CANON-JSON-1.0` | `48323` bytes — `9d0857d5c8386c4e9b85d4207f6b0805b98a80cc2dab7560c41631e64d7d30c4` | `48422` bytes — `60e0b694a92bdc1d746ab40deb21bfb083d0896eeaf3ff7b394143c108332473` |
| 2 | **`G-FULL-FIGS48-ASSET`** | [figs48_complete_planner_asset.json](fixtures/v3_spec_r4_golden/figs48_complete_planner_asset.json) | `V3PlannerAsset` (14 keys, 19 params, `num_blades=1`) / `V3-CANON-JSON-1.0` | `48304` bytes — `4d9973ca1f09ffe225680a79af8e6b88777f81ef09b670e62b7084d857afbd1d` | `48403` bytes — `55837585f1a84a3599f87382946ab6766691fa697bb71813845060d1e699aa96` |
| 3 | **`G-FULL-FIG21-EXPORT-JSON`** | [fig21_complete_research_plan_export.json](fixtures/v3_spec_r4_golden/fig21_complete_research_plan_export.json) | `V3ResearchPlanExport` (14 keys, derived from #1) / `V3-CANON-JSON-1.0` | `48453` bytes — `8d7483d3c184b44c5f0061e4a157ac0d50b75c59ed2da66b33b751ed5f7ebd7c` | `48548` bytes — `4fa8dfa340d88ff2e01f480a5495bba86267fb30a02e9410adb4e02f9f21da3b` |
| 4 | **`G-FULL-FIGS48-EXPORT-JSON`** | [figs48_complete_research_plan_export.json](fixtures/v3_spec_r4_golden/figs48_complete_research_plan_export.json) | `V3ResearchPlanExport` (14 keys, derived from #2) / `V3-CANON-JSON-1.0` | `48434` bytes — `3dc9f94a674df93a428b9814107a129591f78799e79de19bbdf7a0b101f76989` | `48529` bytes — `1c8c6820141d4d579f921981947db7ad1047e6b1e93b28c4a12e5daab42bc867` |
| 5 | **`G-FULL-FIG21-EXPORT-MD`** | [fig21_complete_research_plan_export.md](fixtures/v3_spec_r4_golden/fig21_complete_research_plan_export.md) | `V3-CANON-MD-1.0` (lossless, rendered from #3) | *(deterministic full Markdown output)* | `33550` bytes — `6d19da1e51b416e65c6b799708c94e94c1f6101525a3fdf086f1edb94ca743fe` |
| 6 | **`G-FULL-FIGS48-EXPORT-MD`** | [figs48_complete_research_plan_export.md](fixtures/v3_spec_r4_golden/figs48_complete_research_plan_export.md) | `V3-CANON-MD-1.0` (lossless, rendered from #4) | *(deterministic full Markdown output)* | `33528` bytes — `ffda96ee1eef7b64114a4fee24ee08b464a33e0c20297ca8f59c42b015804728` |

**Mandatory Acceptance Requirement:** Future Slices `V3-A` and `V3-D` MUST enforce **complete schema validation AND bit-for-bit full asset/export/Markdown parity** against all 6 complete golden fixtures above (not merely excerpt parity).

*Supplementary Note on R3 Minimal Excerpts:* The 4 minimal illustration excerpts from R3 (`G-EMB-FIG21-JSON`, `G-EMB-FIGS48-JSON`, `G-EMB-FIG21-MD`, `G-EMB-FIGS48-MD`) are superseded as normative schema acceptance fixtures by the **6 complete schema-valid golden fixtures** above; `G-EDGE-01` through `G-EDGE-04` (§6.4) remain mandatory supplementary serializer edge-case fixtures.

### 6.6 Mandatory Negative Serialization & Export Invariance Fixtures (`V3S-R3-F2`)

| Fixture ID | Adversarial Input / Scenario | Required Outcome & Exact Error Code |
| --- | --- | --- |
| **`G-NEG-DUP-RAW`** | Raw JSON text `{"a": 1, "a": 2}` | Reject fail-closed (`RAW_DUPLICATE_JSON_KEY`, `digest_computable: false`) |
| **`G-NEG-DUP-NFC`** | Raw JSON text `{"\u00e9": 1, "e\u0301": 2}` (distinct raw keys colliding after NFC) | Reject fail-closed (`NORMALIZED_KEY_COLLISION`, `digest_computable: false`) |
| **`G-NEG-SURROGATE`** | Key or string value containing lone UTF-16 surrogate `"\ud800"` or `"\udfff"` | Reject fail-closed (`INVALID_UNICODE_SURROGATE`, `digest_computable: false`) |
| **`G-NEG-NONFINITE`** | `NaN`, `+Infinity`, `-Infinity`, `BigInt` / unsafe int `9007199254740993`, or boolean in numeric slot | Reject fail-closed (`INVALID_NON_FINITE_OR_TYPE`, `digest_computable: false`) |
| **`G-NEG-OVERFLOW`** | Decimal JSON literal overflowing IEEE-754 binary64 (e.g., `1e400`) | Reject fail-closed (`INVALID_NON_FINITE_OR_TYPE`, `digest_computable: false`) |
| **`G-NEG-ORDER-PARAMS`** | Swap indices of `V` and `P` in `parameters` (same 19 symbols, non-canonical order) | Reject fail-closed (`primary_error_code: "ARRAY_ORDER_OR_SET_INVALID"`, `errors: ["ARRAY_ORDER_OR_SET_INVALID", "PROJECTION_DIGEST_MISMATCH"]`) |
| **`G-NEG-ORDER-CONTROLS`** | Swap indices of `NC-VAC` and `NC-POL` in `null_control_requirements` (same 6 IDs, non-canonical order) | Reject fail-closed (`primary_error_code: "ARRAY_ORDER_OR_SET_INVALID"`, `errors: ["ARRAY_ORDER_OR_SET_INVALID", "NULL_CONTROL_LINKAGE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]`) |
| **`G-NEG-ORDER-SET`** | Set `r_tip.charter_categories` to unsorted `["WHAT-IF PARAMETER", "UNVERIFIED NUMERICAL OUTPUT"]` | Reject fail-closed (`primary_error_code: "ARRAY_ORDER_OR_SET_INVALID"`, `errors: ["ARRAY_ORDER_OR_SET_INVALID", "PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]`) |
| **`G-NEG-P2`** | Any object at any depth containing `partial_diagnostic_rss_n`, `blade_force_n`, or `physical_discrimination_target_n` | Reject fail-closed (`UNAUTHORIZED_P2_COMPUTATIONAL_FIELD` + `PROJECTION_DIGEST_MISMATCH`) |
| **`G-INV-FILTER`** | Export triggered while UI filter shows only `PATENT_OMITTED_UNKNOWN` (4 rows) vs. unfiltered view (19 rows) | Exported JSON & Markdown bytes and SHA-256 digests MUST be **bit-for-bit identical** (all 19 parameters, 6 controls, 9 categories, 6 readiness items, epistemic classifications, and disclaimers retained) |

---

## 7. Four-Slice Future Implementation Architecture & Verification Contract (`V3S-R1-L1` Preserved)

*Describing these four future slices does **NOT** authorize implementing any of them. Each slice requires: (1) independent ChatGPT acceptance (`0 HIGH, 0 MEDIUM/BLOCKING`) of this `V3-Spec` and owner-authorized merge of PR #38, AND (2) separate explicit owner kickoff authorization for that slice.*

### 7.1 Four Separately Gated Future Implementation Slices *(ALL NOT AUTHORIZED)*

1. **`V3-A` — Parameter Provenance, Missing-Input Data Model, Dual-Embodiment Read-Only Projection & Integrity Validation:**
   - **Deliverables:** `scripts/generate_v3_planner_data.py` (`--check-committed`), `v3_planner_validator.py`, `explorer/v3_planner_data.json` & `.js` (`window.V3_PLANNER_DATA_RAW_JSON` encoding exact `V3PlannerBundle` covering BOTH `FIG_21` and `FIGS_4_TO_8`), `explorer/v3_planner_validator.js` (with `PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT` + pure-JS SHA-256 + `V3-CANON-JSON-1.0` serializer), `tests/test_v3_planner_contracts.py`, CI `--check-committed` hook.
   - **Exclusions:** Zero UI components, zero HTML/CSS edits, zero exporters, zero P2 computational-output ingestion, zero frozen baseline edits.
   - **Acceptance & Gate:** Passes ALL 28 single-asset fixtures (`F1-POS-*`, `F1-NEG-01`..`18`), ALL 6 bundle fixtures (`B-POS-01`, `B-NEG-01`..`05`), `G-EDGE-01`..`04`, `G-FULL-FIG21-ASSET` & `G-FULL-FIGS48-ASSET` schema/digest parity under isolated fixture trust root, `G-NEG-*`, and exact Python-vs-JS canonical byte parity; independent ChatGPT review (`0 HIGH, 0 MEDIUM/BLOCKING`) + owner merge authorization required before `V3-B`.
2. **`V3-B` — Interactive 3D Educational Planner, Component Inspector, Provenance Presentation & Interface Acceptance Tests:**
   - **Deliverables:** `explorer/v3_planner_ui.js`, minimal additive tab/panel wiring in `explorer/index.html` & `explorer/explorer.css`, `tests/test_v3_browser_smoke.py`.
   - **Exclusions:** Sub-view 3 renders `READINESS_PLANNER_UNAVAILABLE_PENDING_V3_C`; Sub-view 4 renders `EXPORT_UNAVAILABLE_PENDING_V3_D` (zero premature readiness or exporter code); zero P2 computational figures; zero new HTTP endpoints.
   - **Acceptance & Gate:** Both embodiments selectable, 4-state machine (`INITIAL`, `VALID`, `INVALID`, `UNAVAILABLE`) verified including `VALID → INVALID` synchronous clearing, `<= 1 px` mobile/desktop overflow, offline `file://` verification, Chapter 5 isolation, frozen V2 `PENDING_SCIENTIFIC_ACCEPTANCE` preserved; independent ChatGPT review + owner merge authorization required before `V3-C`.
3. **`V3-C` — Research-Readiness Assessment, Missing-Information Identification, Hypothesis Distinctions & Null-Control Research Planning:**
   - **Deliverables:** Additive readiness (`RR-01`..`RR-06`) & 6-control Null-Control Planner (`NC-VAC`..`NC-ISO`) UI wiring, extended contract & browser tests in `tests/test_v3_planner_contracts.py` & `tests/test_v3_browser_smoke.py`.
   - **Exclusions:** Sub-view 4 MUST STILL remain non-functional `EXPORT_UNAVAILABLE_PENDING_V3_D` placeholder; zero exporter implementation; zero P2 computational outputs; zero construction/HV operational steps.
   - **Acceptance & Gate:** Verbatim V2 §5 `NC-WALL` excerpts & qualification-preserving synthesis verified in DOM, all 6 evidence realms separated, `NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION` invariant; independent ChatGPT review + owner merge authorization required before `V3-D`.
4. **`V3-D` — Deterministic JSON & Markdown Research-Plan Exporters, Canonical Serialization & Cross-Language Parity Verification:**
   - **Deliverables:** `v3_research_plan_export.py`, `explorer/v3_planner_export.js`, Sub-view 4 validated preview & download wiring, `tests/test_v3_research_plan_exports.py`, extended browser invalidation/export-blocking tests in `tests/test_v3_browser_smoke.py`.
   - **Exclusions:** Zero P2 computational diagnostic numbers in previews or exports; zero wall-clock timestamps; zero manufacturing/HV operational guidance.
   - **Acceptance & Gate:** Bit-for-bit Python 3.12 vs. Chromium JS parity on BOTH embodiments (`FIG_21` & `FIGS_4_TO_8`) across `V3-CANON-JSON-1.0` and `V3-CANON-MD-1.0` including full parity against all 4 complete golden export fixtures (`G-FULL-FIG21-EXPORT-{JSON,MD}`, `G-FULL-FIGS48-EXPORT-{JSON,MD}`), lossless 17-column ledger & 14-field null controls, `G-INV-FILTER` invariance, `EXPORT_BLOCKED_INVALID_OR_UNAVAILABLE_STATE` after invalidation; independent ChatGPT review + owner merge authorization required before marking V3 complete.

### 7.2 Required Fail-Closed Future Acceptance Matrix & Proposed Test Identifiers (`V3-VER-01`)

*(Specification only — zero frozen tests modified and zero new test files implemented during `V3-Spec`.)*

| # | Verification Domain | Proposed Test File | Proposed Test Identifier(s) |
| --- | --- | --- | --- |
| 1 | Dual-embodiment positive controls, bundle validation & pinned digest map | `tests/test_v3_planner_contracts.py` | `test_v3a_dual_embodiment_and_bundle_positive_and_negative_controls` |
| 2 | All 26 single-asset negative fixtures (`F1-NEG-01`..`18`) & single production pipeline | `tests/test_v3_planner_contracts.py` | `test_v3a_single_production_pipeline_all_26_negative_fixtures_and_precedence` |
| 3 | All 4 omitted parameters incl. nonzero `D_enclosure` surrogate | `tests/test_v3_planner_contracts.py` | `test_v3a_enforces_null_for_all_four_omitted_parameters_and_isolated_surrogate` |
| 4 | Source-ref nominal vs. patent nominal vs. consumed overrides | `tests/test_v3_planner_contracts.py` | `test_v3a_distinguishes_source_ref_patent_nominal_and_override_non_inheritance` |
| 5 | Unauthorized P2 computational fields vs. generic extra keys | `tests/test_v3_planner_contracts.py`, `tests/test_v3_research_plan_exports.py` | `test_v3a_rejects_unauthorized_p2_computational_fields`, `test_v3d_exports_zero_p2_computational_figures` |
| 6 | `V3-CANON-JSON-1.0` edge cases (`G-EDGE-01`..`04`, binary64 overflow, duplicates, NFC, surrogates) | `tests/test_v3_planner_contracts.py`, `tests/test_v3_research_plan_exports.py` | `test_v3a_canon_json_edge_vectors_binary64_and_duplicate_surrogate_rejection` |
| 7 | Full 6-fixture schema-valid golden asset/export/Markdown Python==JS parity | `tests/test_v3_planner_contracts.py`, `tests/test_v3_research_plan_exports.py` | `test_v3_complete_dual_embodiment_golden_assets_exports_and_markdown_parity` |
| 8 | Lossless 17-column Markdown ledger, Eq. 4/11 & 14-field `NC-WALL` caveats | `tests/test_v3_research_plan_exports.py`, `tests/test_v3_browser_smoke.py` | `test_v3d_markdown_lossless_fields_and_python_js_parity`, `test_v3c_nc_wall_non_unique_inference_and_2d_caveat_parity` |
| 9 | Filtered export invariance & anti-construction/anti-certification policy | `tests/test_v3_research_plan_exports.py` | `test_v3d_filtered_export_digest_invariance_and_anti_construction_policy` |
| 10 | 4-state machine, stale clearing, offline `file://`, accessibility & frozen baselines | `tests/test_v3_browser_smoke.py`, `tests/test_v3_planner_contracts.py` | `test_v3b_four_state_machine_and_valid_to_invalid_synchronous_clear`, `test_v3b_offline_responsive_keyboard_aria_chapter5_isolation`, `test_v3_preserves_frozen_blobs_v2_pending_literal_and_v1_bridge_allowlist` |

### 7.3 Explicit Separation from Subsequent `P3` Research

Track B **P3 (Physical Scalar-Field & Nuclear Hypotheses)** remains strictly outside V3-Spec (`mc_stability.ipynb`, `wave_3d.ipynb`, exotic material wave speeds, and superheavy nuclear stability claims are excluded).

---

## 8. Internal Pre-Submission Remediation Traceability Matrix (R4 — Not Self-Closed)

*Disclaimer: Internal pre-submission audit against [Review #6321153348](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6321153348). Does **NOT** self-close independent findings or claim independent ChatGPT acceptance.*

| Governing Finding / Preserved Gate | Disposition in R3 `#6321153348` | R4 Specification Remediation & Evidence | Current Status |
| --- | --- | --- | --- |
| **`V3S-R3-F1`** (MEDIUM / BLOCKING — Production validation pipeline & fixture conflicts) | OPEN in R3 | §2.1 (JSON/JS loading boundary using raw JSON string `window.V3_PLANNER_DATA_RAW_JSON`), §2.5 (`V3AssetValidationResult` with `digest_computable`, `V3BundleValidationResult`), §2.6 (single zero-bypass Three-Phase production validator separating Phase-0 fatal structural typing from Phase-1 extra-key/semantic predicates & Phase-2 digest check; explicit Suppression Rules S1–S4; bundle validation incl. `BUNDLE_EMBODIMENT_KEY_MISMATCH`; single 26-code total precedence), §2.7 (28 split concrete asset fixtures `F1-POS-*`, `F1-NEG-01`..`18` + 6 bundle fixtures `B-POS-01`, `B-NEG-01`..`05`, all independently executed through one uncommitted Python production reference implementation with 100% match). | Remediated in R4; **awaiting independent ChatGPT R4 review (not self-closed).** |
| **`V3S-R3-F2`** (MEDIUM / BLOCKING — Closed schemas, complete golden fixtures, Markdown completeness & binary64/exponent rules) | OPEN in R3 | §1.5 (independent normative `MANDATORY_SAFETY_AND_NON_CONSTRUCTION_DISCLAIMER` constant), §2.3–§2.4 (authoritative per-record metadata projection rules & complete 19-row `display_value` table; inverse-index `planner_categories`), §2.5 (closed 6-key `EpistemicClassifications`, `overall_readiness_status` reconciled on BOTH 14-key `V3PlannerAsset` and 14-key `V3ResearchPlanExport`), §6.1 (binary64 round-to-nearest ties-to-even, finite range, overflow rejection, safe-int bounds, zero-leading-zero exponents), §6.2 (14-to-14 export map), §6.3 (Header + 7 numbered sections, 15 bullets + 4 sub-bullets, exact §3.1 display literals, lossless 17-column parameter table rendering ALL 18 fields incl. `charter_categories`, `planner_categories`, `missing_info_status`, `blocks_physical_specification`, `override_context.embodiment_id`, all 14 null-control fields, all 6 epistemic fields), §6.4 (`G-EDGE-01`..`04`), §6.5 (**6 complete schema-valid golden fixture files** in `docs/fixtures/v3_spec_r4_golden/` with isolated documentary trust root, preimage/full byte lengths & SHA-256 digests, verified 100% Python 3.12.2 == Node.js v22.23.1). | Remediated in R4; **awaiting independent ChatGPT R4 review (not self-closed).** |
| **`V3S-R1-F2`, `V3S-R1-F4`, `V3S-R1-L1`, Owner P2 Exclusion** | `CLOSED_IN_SCOPED_REVIEW` / Preserved at spec level | §1.3, §1.4, §4.1–§4.2, §5.1–§5.2, §7.1: `NC-WALL` verbatim excerpts & caveats, 4-state machine, 4-slice architecture (`V3-A`..`V3-D`), historical vision note, and complete exclusion of P2 computational diagnostic figures preserved untouched (audited zero P2 numeric leaks across spec and all 6 golden files). | Preserved; **awaiting independent ChatGPT R4 confirmation.** |
| **Issue #39 Body & Status Reconciliation** | Noted in R3 review | Reconciled [Issue #39](https://github.com/aguacatero/scalar-wave-viz/issues/39) body (updating stale R1/R2 reference to R4 remediation) + posted R4 status comment; synchronized `README.md`, `AGENTS.md`, and `docs/ROADMAP.md` at `60%` (`3/5` Track A, `3/5` Track B, `6/10` overall). | Synchronized; **awaiting independent ChatGPT R4 verification.** |

---

## 9. Independent Review Acceptance Criteria (V3-Spec R4)

This R4 specification is ready for independent ChatGPT acceptance (`V3-Spec`) when:

1. Independent ChatGPT R4 review verifies that both blocking R3 findings (`V3S-R3-F1` and `V3S-R3-F2`) are fully resolved while preserving all closed R1 findings (`V3S-R1-F2`, `V3S-R1-F4`, `V3S-R1-L1`) and complete exclusion of P2 computational diagnostic figures from V3.
2. All 6 complete schema-valid golden fixtures under `docs/fixtures/v3_spec_r4_golden/` conform to their closed schemas, satisfy exact preimage/full-file byte & SHA-256 digests under the isolated documentation-only trust root, and remain strictly docs-only (zero runtime serializers/validators/exporters/tests committed).
3. All frozen baselines (`electrostatics_baseline.py` `97f65dfa...`, `electrostatics_numerics.py` `a29f1f3a...`, `docs/V1_SOLVER_INTEGRATION_SPEC.md` `3ccf8ae0...`, `docs/V2_FORCE_STORY_SPEC.md` `7d4b66be...`), `exodus_patent_geometry.py` (`18ae4dc4...`), active P2 R18 evidence (`e0058a78...` / `993ca4a6...`), all 8 historical R10–R17 artifacts, `assets/research-progress.svg`, and all `357` existing regression tests remain completely untouched; Track A remains `3/5 (60%)`, Track B `3/5 (60%)`, overall `6/10 (60%)`; `V3-A`/`V3-B`/`V3-C`/`V3-D`, `V4`, `P3`/`P4`, Explorer P2 computational-output integration, and physical construction remain explicitly `NOT AUTHORIZED`.
4. **Required Independent Acceptance Gate:** **`0 HIGH` and `0 MEDIUM/BLOCKING` findings** from independent ChatGPT R4 review before requesting a separate explicit owner merge decision.
