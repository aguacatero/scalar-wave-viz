# V3 Design Specification — Provisional Test-Article & Experiment Planner (Revision R3 — Draft for Independent Re-Review)

- **Status:** **IN PROGRESS — DRAFT R3 SPECIFICATION FOR INDEPENDENT RE-REVIEW (NOT YET INDEPENDENTLY ACCEPTED, NOT IMPLEMENTED, NOT MERGED).**
- **Operating Mode:** `MANUAL-ONLY`
- **Tracking Issue:** [Issue #39](https://github.com/aguacatero/scalar-wave-viz/issues/39) (`V3 — Provisional Test-Article & Experiment Planner`)
- **Draft PR:** [PR #38](https://github.com/aguacatero/scalar-wave-viz/pull/38) (`OPEN / DRAFT / UNMERGED`)
- **Specification Branch:** `docs/v3-test-article-planner-spec`
- **Prior Reviewed SHAs & Governing Independent Reviews:**
  - R2 SHA `736c64bf9313bb34a838b9311eafb60691628740` — [ChatGPT Independent V3-Spec R2 Review #6320530124](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6320530124) (archived verbatim in [2026-12-13-V3-SPEC-CHATGPT-R2-REVIEW.md](reviews/2026-12-13-V3-SPEC-CHATGPT-R2-REVIEW.md); `VERDICT: REQUEST CHANGES — V3-Spec only`, `0 HIGH, 2 MEDIUM/BLOCKING [V3S-R2-F1, V3S-R2-F2], 0 LOW`; `V3S-R1-F2`, `V3S-R1-F4`, `V3S-R1-L1` **`CLOSED_IN_SCOPED_REVIEW`**; Owner P2 exclusion satisfied at specification level; GitHub `COMMENT` event treated as transport-only, not native approval or independently authenticated reviewer identity; both R2 findings are remediated below and **awaiting independent ChatGPT R3 verification**, not self-closed).
  - R1 SHA `dc36e6b99d593965912e2231cf3b87a10b518ffb` — [ChatGPT Independent V3-Spec R1 Review #6317142618](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6317142618) (archived verbatim in [2026-12-13-V3-SPEC-CHATGPT-R1-REVIEW.md](reviews/2026-12-13-V3-SPEC-CHATGPT-R1-REVIEW.md)).
- **Authorization Scope:** **`V3-Spec` Specification Development ONLY.** All four future implementation slices (`V3-A`, `V3-B`, `V3-C`, `V3-D`), `V4`, `P3`/`P4` research, P2 R19, Explorer P2 computational-output integration, physical construction, and high-voltage operational execution remain **NOT AUTHORIZED**.
- **Owner Scope Direction (Preserved):** **All P2 computational diagnostic figures** (R18 diagnostic force values, solver resolution thresholds, partial uncertainty RSS/linear totals, and computed force-accounting results) remain **excluded** from proposed V3 planner views, runtime assets, export previews, and research-plan exports. Both documented US11511891B2 embodiments (`FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE` and `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`) and the four-slice architecture (`V3-A`, `V3-B`, `V3-C`, `V3-D`) are preserved.
- **Locally Installed Skills Applied (Specification & Contract Analysis Only):** `to-spec`, `domain-modeling`, `uncertainty-and-units`, `verification-before-completion` (no unauthorized skill installations; zero code implementation).
- **Verified `main` Baseline:** `d435789507e77f55c6b3980575f017ab513875bb` (post-PR [#37](https://github.com/aguacatero/scalar-wave-viz/pull/37) P2 documentation closeout merge; integrated `main` CI [Run 48904923002](https://github.com/aguacatero/scalar-wave-viz/actions/runs/48904923002) `success`, `357` tests passing + V1 `--check-committed` + manifest provenance `P2_R17_REMEDIATION` + R10–R17 immutability `PASS` + mandatory R18 deterministic regeneration `PASS`).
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

Per [docs/PROPULSION_EXPLORER_VISION.md](PROPULSION_EXPLORER_VISION.md) (*Preliminary experimental test-article specification*), V3 MUST include the exact 9-element canonical `planner_categories` array (`1..9` below, exact schema in §2.5):

| # | `category_id` | `category_label` | `linked_symbols` (ASCII-Sorted) | `linked_control_ids` (ASCII-Sorted) | `recorded_scope_summary` | `missing_input_and_safety_boundary` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `geometry` | `Geometry` | `["M", "N", "O", "P", "Q", "S", "S1", "T", "T1", "W_base", "W_gnd", "r_tip"]` | `["NC-DUMMY", "NC-FLIP"]` | Patent/figure reference, nominal SI dimensions, derived relations (S1, T, M), blade count (num_blades), explicit tolerance omissions, and uncertain/omitted geometry. | r_tip strictly null (UNKNOWN / OMITTED IN PATENT); zero machining tolerances or CAD/STEP fabrication drawings. |
| 2 | `electrode_assembly` | `Electrode assembly` | `["N", "P", "Q", "T1", "T2", "W_base", "W_gnd", "r_tip"]` | `["NC-DUMMY", "NC-POL"]` | Conductor roles (proximal tips 100a, distal base 101a, ground 102a), embodiment blade count (9 in FIG. 21; 1 in FIGS. 4-8), and unspecified finish, mounts, and connections. | Copper-tape thickness T2 flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); no assembly sequence or fabrication recipe. |
| 3 | `dielectric` | `Dielectric` | `["epsilon_r", "tan_delta"]` | `["NC-DUMMY", "NC-POL"]` | Cited potting medium ("high voltage epoxy" in FIG. 21; vacuum schematic in FIGS. 4-8), external permittivity estimate (epsilon_r), and omitted loss tangent, conductivity, and breakdown properties. | tan_delta strictly null; epsilon_r flagged EXTERNAL_ESTIMATE_FOR_UNSPECIFIED (WHAT-IF PARAMETER); zero epoxy mixing, potting, or curing instructions. |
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

### 1.5 Hard Exclusions & Safety Boundaries (`V3-SCOPE-05`)

V3-Spec and every future V3 implementation slice are **strictly prohibited** from:
1. Claiming, implying, or forecasting net propellantless thrust, anomalous propulsion, electrogravitics, or physical validation (`WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED` is invariant).
2. Generating or publishing physical construction instructions, machining tolerances, epoxy potting/curing recipes, CAD/STL/STEP fabrication drawings, circuit schematics, high-voltage power-supply wiring guides, vendor build-ready BOMs, or operational energization procedures.
3. Claiming or implying high-voltage electrical safety certification, laboratory compliance, or readiness for energized physical experimentation.
4. Importing or asserting P3 physical scalar-field Lagrangians, exotic-material wave-speed responses, or superheavy nuclear stability claims (`wave_3d.ipynb`, `mc_stability.ipynb`).
5. Integrating ANY P2 computational diagnostic figure or force calculation into V3 planner views, runtime assets, export previews, exports, V1/V2 solver panels, or 3D viewport arrows, or altering V2's frozen `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) contract.
6. Modifying the V1 solver bridge dependency boundary (`run_explorer.py`, `v1_worker_bridge.py`, `v1_solver_adapter.py` MUST maintain zero P2 imports) or mixing `1D (N)`, `2D (N/m)`, and `3D (N)` unit domains.

---

## 2. Dual-Embodiment Authoritative Registry, Parameter Provenance & Fail-Closed Integrity (`V3S-R2-F1` Remediated)

### 2.1 Authoritative Dual-Embodiment Registry (`V3-EMB-01`, `V3S-R2-F1`)

Both embodiments defined as distinct factory methods in frozen `exodus_patent_geometry.py` (`blob 18ae4dc40c59dbaaa6a985c6260f9435daa4e272`, lines 101–127) are preserved as **two independent, first-class authoritative projections** with independent pinned SHA-256 trust roots, independent blade-count metadata (`num_blades`), independent parameter tables, and embodiment-specific export identities:

| Embodiment ID (`embodiment_id`) | Frozen Python Factory | Authoritative `num_blades` | `export_slug` | Canonical Export JSON Filename | Canonical Export Markdown Filename | Canonical Markdown Document Heading (`# ...`) |
| --- | --- | --- | --- | --- | --- | --- |
| `"FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"` *(default planner view)* | `ExodusPatentParameters.fig_21_nine_blade_article()` | `9` | `"fig21_nine_blade"` | `v3_exodus_fig21_nine_blade_research_plan.json` | `v3_exodus_fig21_nine_blade_research_plan.md` | `# V3 Provisional Research Plan — US11511891B2 FIG. 21 Nine-Blade Epoxy Test Article (NOT A MANUFACTURING SPECIFICATION)` |
| `"FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"` | `ExodusPatentParameters.figs_4_to_8_schematic()` | `1` | `"figs4_to_8_single_stage"` | `v3_exodus_figs4_to_8_single_stage_research_plan.json` | `v3_exodus_figs4_to_8_single_stage_research_plan.md` | `# V3 Provisional Research Plan — US11511891B2 FIGS. 4–8 Single-Stage Schematic (NOT A MANUFACTURING SPECIFICATION)` |

**Dual-Embodiment Packaging Contract:** Future Slice `V3-A` generates one committed static bundle (`explorer/v3_planner_data.json` & `.js`, `bundle_kind: "V3_PLANNER_DUAL_EMBODIMENT_BUNDLE"`) containing `assets_by_embodiment` with **both** self-contained `V3PlannerAsset` objects (`FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE` and `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`). Each `V3PlannerAsset` carries its own top-level `embodiment_id`, `num_blades`, and `projection_payload_sha256` and is validated independently against its own entry in `PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT[embodiment_id]` AND its own per-embodiment expected 19-record table (§2.4).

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

### 2.3 Reconciled Value Semantics, Zero Optional Projection Branches & Override Non-Inheritance (`V3-PROV-02`, `V3-PROV-03`, `V3S-R2-F1`)

Frozen `exodus_patent_geometry.py` (`SourcedParameterRecord`) records a `nominal_value_si` and `consumed_value_si` on every row, including external estimates (`T2 = 0.00025`, `epsilon_r = 3.8`), modeling assumptions (`O = 0.0`, `U = 0.025`, `W_base = 0.03`), and omitted unknowns (`r_tip = 0.0`, `tan_delta = 0.0`, `D_enclosure = 0.025`, `wiring_geometry = 0.0`). **Source nominal assumptions/estimates are NOT patent nominals.** Frozen `exodus_patent_geometry.py` MUST NOT be modified. Instead, every projected `PlannerParameterRecord` deterministically separates four value fields with **ZERO optional projection branches**:

1. **`V3-PROV-02` (Exact Four-Field Value Separation & Ironclad Unknown Preservation):**
   - `source_reference_nominal_si: number | null`:
     - On the **15 non-omitted** symbols: exact `SourcedParameterRecord.nominal_value_si` from frozen `exodus_patent_geometry.py`.
     - On the **4 `PATENT_OMITTED_UNKNOWN`** symbols (`r_tip`, `tan_delta`, `D_enclosure`, `wiring_geometry`): strictly **`null`** (never `0` or `0.025`).
   - `patent_nominal_si: number | null`:
     - On **`PATENT_EXPLICIT_VALUE` (7)** and **`DERIVED_FROM_PATENT` (3)**: equal to `source_reference_nominal_si`.
     - On **`EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` (2)**, **`MODELING_ASSUMPTION` (3)**, and **`PATENT_OMITTED_UNKNOWN` (4)**: strictly **`null`** (source engineering estimates and modeling assumptions are NEVER promoted to `patent_nominal_si`).
   - `model_consumed_si: number | null`:
     - On the **15 non-omitted** symbols: exact `SourcedParameterRecord.consumed_value_si` returned by the active embodiment factory (`fig_21_nine_blade_article()` or `figs_4_to_8_schematic()`).
     - On the **4 `PATENT_OMITTED_UNKNOWN`** symbols: strictly **`null`**.
   - `planner_value_si: number | null`:
     - On the **15 non-omitted** symbols: equal to `model_consumed_si`.
     - On the **4 `PATENT_OMITTED_UNKNOWN`** symbols: strictly **`null`** (`display_value: "UNKNOWN / OMITTED IN PATENT"`, `missing_info_status: "OMITTED_IN_PATENT_UNKNOWN"`, `blocks_physical_specification: true`).
2. **Zero Optional Branches for `modeling_surrogate_disclosure` (Deterministic Single Mapping):**
   - On **`D_enclosure` ONLY**: `modeling_surrogate_disclosure` is **MANDATORY non-null** with exact fixed fields:
     ```json
     {
       "note": "Frozen exodus_patent_geometry.py assigns a 0.025 m default enclosure margin surrogate solely for domain construction; exact physical ITO-lined box dimensions and stand clearances are omitted in US11511891B2.",
       "surrogate_scope": "NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC",
       "surrogate_value_si": 0.025,
       "units": "m"
     }
     ```
   - On **ALL OTHER 18 symbols** (specifically including `r_tip`, `tan_delta`, and `wiring_geometry`): `modeling_surrogate_disclosure` MUST be strictly **`null`**. No optional alternative projection branch is permitted.
3. **`V3-PROV-03` (Source-Reference Override Separation & Epistemic Non-Inheritance):**
   - `is_override_from_source_reference_nominal: boolean` is `true` **iff** the record is non-omitted AND `model_consumed_si !== source_reference_nominal_si`; `override_context` is non-null **iff** `is_override_from_source_reference_nominal === true`.
   - Across the two frozen factories, exact overrides occur on **exactly one symbol per embodiment**:
     - In `FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE`: **`W_base`** (`source_reference_nominal_si: 0.03`, `model_consumed_si: 0.05715`, `is_override_from_source_reference_nominal: true`; `epsilon_r` has `source_reference_nominal_si: 3.8`, `model_consumed_si: 3.8`, `is_override_from_source_reference_nominal: false`).
     - In `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`: **`epsilon_r`** (`source_reference_nominal_si: 3.8`, `model_consumed_si: 1`, `is_override_from_source_reference_nominal: true`; `W_base` has `source_reference_nominal_si: 0.03`, `model_consumed_si: 0.03`, `is_override_from_source_reference_nominal: false`).
   - **Epistemic Non-Inheritance Invariant:** Whenever `is_override_from_source_reference_nominal === true`, `charter_categories` MUST include `"WHAT-IF PARAMETER"` and `provenance_category` MUST NOT remain `"PATENT_EXPLICIT_VALUE"` without explicit override reclassification (`OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION`).

### 2.4 Complete 19-Record Authoritative Dual-Embodiment Table (Canonical Order `1..19`) (`V3-PROV-04`)

Directly verified against frozen `exodus_patent_geometry.py` (`blob 18ae4dc40c59dbaaa6a985c6260f9435daa4e272`). Rows `1..19` define the exact fixed canonical order of `parameters` for BOTH embodiments:

| # | `symbol` | `units` | `provenance_category` | `source_reference_nominal_si` | `patent_nominal_si` | FIG. 21 `planner_value_si` (`num_blades=9`) | FIGS. 4–8 `planner_value_si` (`num_blades=1`) | `missing_info_status` | Exact `source_citation` (From Frozen Source) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `V` | `V` | `PATENT_EXPLICIT_VALUE` | `25000` | `25000` | `25000` | `25000` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | `Col. 14 / FIGS. 21-22 ('up to +40 kVDC', '+25 kV' test)` |
| 2 | `P` | `m` | `PATENT_EXPLICIT_VALUE` | `0.00635` | `0.00635` | `0.00635` | `0.00635` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | `FIG. 5 / FIG. 21 ('each blade being substantially 0.25 inches in height')` |
| 3 | `N` | `m` | `PATENT_EXPLICIT_VALUE` | `0.00635` | `0.00635` | `0.00635` | `0.00635` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | `FIG. 5 / FIG. 21 ('spaced 0.25 inches apart')` |
| 4 | `T1` | `m` | `PATENT_EXPLICIT_VALUE` | `0.00127` | `0.00127` | `0.00127` | `0.00127` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | `FIG. 5 / FIG. 21 ('The 0.05 inch thick blades 100')` |
| 5 | `Q` | `m` | `PATENT_EXPLICIT_VALUE` | `0.1016` | `0.1016` | `0.1016` | `0.1016` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | `FIG. 5 / FIG. 21 ('each blade being substantially four inches in length')` |
| 6 | `S` | `m` | `PATENT_EXPLICIT_VALUE` | `0.00635` | `0.00635` | `0.00635` | `0.00635` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | `FIG. 5 / FIG. 21 ('gap between surfaces 100a and 102a was 0.25 inches')` |
| 7 | `S1` | `m` | `DERIVED_FROM_PATENT` | `0.0127` | `0.0127` | `0.0127` | `0.0127` | `DERIVED_FROM_PATENT_NOMINALS` | `FIGS. 2, 3, 5, 21 (Derived relation S1 = S + P = 0.50 inches)` |
| 8 | `T` | `m` | `DERIVED_FROM_PATENT` | `0.01397` | `0.01397` | `0.01397` | `0.01397` | `DERIVED_FROM_PATENT_NOMINALS` | `FIGS. 2, 3, 5 (Derived relation T = S1 + T1 = 0.55 inches)` |
| 9 | `T2` | `m` | `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` | `0.00025` | `null` | `0.00025` | `0.00025` | `UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE` | `FIG. 21 ('copper tape that only covered the electrode area')` |
| 10 | `M` | `m` | `DERIVED_FROM_PATENT` | `0.00127` | `0.00127` | `0.00127` | `0.00127` | `DERIVED_ASSUMES_UNTAPERED_PROFILE` | `FIGS. 2, 3, 5 (Derived from rectangular blade thickness M = T1)` |
| 11 | `O` | `m` | `MODELING_ASSUMPTION` | `0` | `null` | `0` | `0` | `MODELING_ASSUMPTION_UNBOUNDED` | `FIGS. 2, 3, 5 (Symbol O: lateral offset between electrode edges)` |
| 12 | `W_gnd` | `m` | `PATENT_EXPLICIT_VALUE` | `0.0508` | `0.0508` | `0.0508` | `0.0508` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | `Col. 14 / FIG. 21 ('two inches wide copper tape')` |
| 13 | `U` | `m` | `MODELING_ASSUMPTION` | `0.025` | `null` | `0.025` | `0.025` | `MODELING_ASSUMPTION_UNBOUNDED` | `FIGS. 2, 3, 5, 21 (Symbol U margin)` |
| 14 | `W_base` | `m` | `MODELING_ASSUMPTION` | `0.03` | `null` | `0.05715` *(override)* | `0.03` | `MODELING_ASSUMPTION_UNBOUNDED` | `FIGS. 4-8 single-stage schematic / FIG. 21 9-blade span` |
| 15 | `epsilon_r` | `dimensionless` | `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` | `3.8` | `null` | `3.8` | `1` *(override)* | `UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE` | `Col. 14 / FIG. 21 ('filled with high voltage epoxy dielectric')` |
| 16 | `r_tip` | `m` | `PATENT_OMITTED_UNKNOWN` | `null` | `null` | **`null`** | **`null`** | `OMITTED_IN_PATENT_UNKNOWN` | `Not specified in patent text (omitted)` |
| 17 | `tan_delta` | `dimensionless` | `PATENT_OMITTED_UNKNOWN` | `null` | `null` | **`null`** | **`null`** | `OMITTED_IN_PATENT_UNKNOWN` | `Not specified in patent text (omitted)` |
| 18 | `D_enclosure` | `m` | `PATENT_OMITTED_UNKNOWN` | `null` | `null` | **`null`** *(surrogate `0.025` segregated)* | **`null`** *(surrogate `0.025` segregated)* | `OMITTED_IN_PATENT_UNKNOWN` | `FIG. 21 ('transparent box lined with ITO-coated PET film that was grounded')` |
| 19 | `wiring_geometry` | `m` | `PATENT_OMITTED_UNKNOWN` | `null` | `null` | **`null`** | **`null`** | `OMITTED_IN_PATENT_UNKNOWN` | `FIG. 21 ('wire carrying V+ was connected... through the back of the device')` |

### 2.5 Complete Closed TypeScript Schemas (`additionalProperties: false`) (`V3-PROV-05`, `V3S-R2-F1`, `V3S-R2-F2`)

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

interface ModelingSurrogateDisclosure {
  note: string;
  surrogate_scope: "NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC";
  surrogate_value_si: 0.025;
  units: "m";
}

interface OverrideContext {
  consumed_value_si: number;
  embodiment_id: EmbodimentId;
  override_reason: string;
  source_reference_nominal_si: number;
}

interface PlannerParameterRecord {
  blocks_physical_specification: boolean;
  charter_categories: CharterCategory[];        // ASCII-sorted, unique, exact per §2.2
  display_value: string;                        // "UNKNOWN / OMITTED IN PATENT" iff planner_value_si === null
  is_override_from_source_reference_nominal: boolean;
  known_limitations: string;
  missing_info_status: MissingInfoStatus;
  model_consumed_si: number | null;             // Strictly null for PATENT_OMITTED_UNKNOWN
  modeling_surrogate_disclosure: ModelingSurrogateDisclosure | null; // Non-null ONLY on D_enclosure
  name: string;
  override_context: OverrideContext | null;     // Non-null iff is_override_from_source_reference_nominal === true
  patent_nominal_si: number | null;             // Non-null ONLY on PATENT_EXPLICIT_VALUE & DERIVED_FROM_PATENT
  planner_categories: PlannerCategoryId[];      // ASCII-sorted non-empty subset of the 9 categories
  planner_value_si: number | null;              // Strictly null iff provenance_category === "PATENT_OMITTED_UNKNOWN"
  provenance_category: P2ProvenanceCategory;
  source_citation: string;
  source_reference_nominal_si: number | null;   // Frozen SourcedParameterRecord.nominal_value_si; null on 4 omitted
  symbol: string;
  units: string;
}

interface PlannerCategoryRecord {
  category_id: PlannerCategoryId;
  category_label: string;
  linked_control_ids: NullControlId[];          // ASCII-sorted, unique
  linked_symbols: string[];                     // ASCII-sorted, unique
  missing_input_and_safety_boundary: string;
  recorded_scope_summary: string;
}

interface ContestedDerivationObligation {
  audit_summary: string;
  disposition: "CONTESTED_DERIVATION_PROOF_OBLIGATION" | "PUBLISHED_HYPOTHESIS";
  equation_ref: "US11511891B2_EQ_4" | "US11511891B2_EQ_11";
  source_contract: "docs/EXODUS_MODEL_CONTRACT.md";
}

interface GovernanceAndScientificDisclosures {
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

interface NullControlPlanRecord {
  case_specific_2d_model_caveat: string | null; // Mandatory non-null on NC-WALL; null on other 5
  control_id: NullControlId;
  control_name: string;
  h0_prediction: string;
  h1_prediction: string;
  h2_confounder_signature: string;
  linked_missing_parameters: string[];          // ASCII-sorted subset of the 4 omitted symbols
  non_unique_inference_qualification: string;   // Mandatory non-empty on ALL 6 controls
  observable_and_units: string;
  pre_test_evidence_requirement: string;
  primary_confounders: ConfounderId[];          // ASCII-sorted, unique, exact per §4.2
  required_co_controls: NullControlId[];        // ASCII-sorted, unique, non-empty
  uncertainty_requirement: string;              // Mandatory combined measurement uncertainty ± sigma_F requirement
  unresolved_question: string;
}

interface ResearchReadinessItem {
  blocks_experimental_interpretation: boolean;
  charter_category: CharterCategory;
  evidence_realm: ReadinessEvidenceRealm;
  item_id: "RR-01" | "RR-02" | "RR-03" | "RR-04" | "RR-05" | "RR-06";
  linked_control_ids: NullControlId[];          // ASCII-sorted
  linked_symbols: string[];                     // ASCII-sorted
  readiness_status: ReadinessStatus;
  summary: string;
  title: string;
}

interface SourceProvenanceAsset {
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
  source_commit_sha: string;                    // 40-hex lowercase pinned at V3-A generation
  v3_spec_blob_sha1: string;                    // 40-hex lowercase pinned at V3-A generation
  v3_spec_path: "docs/V3_TEST_ARTICLE_PLANNER_SPEC.md";
}

interface SourceProvenanceExport extends SourceProvenanceAsset {
  planner_asset_projection_sha256: string;      // 64-hex lowercase matching validated asset
}

interface V3PlannerAsset {                      // Exact 13 top-level keys (UTF-16 sorted)
  asset_kind: "V3_PLANNER_CANONICAL_ASSET";
  embodiment_id: EmbodimentId;
  epistemic_classifications: EpistemicClassifications;
  governance_and_scientific_disclosures: GovernanceAndScientificDisclosures;
  mandatory_safety_and_non_construction_disclaimer: string;
  null_control_requirements: NullControlPlanRecord[]; // Exact 6 records
  num_blades: 1 | 9;                            // 9 for FIG_21; 1 for FIGS_4_TO_8
  parameters: PlannerParameterRecord[];         // Exact 19 records
  planner_categories: PlannerCategoryRecord[];  // Exact 9 records
  projection_payload_sha256: string;            // 64-hex lowercase
  research_readiness_checklist: ResearchReadinessItem[]; // Exact 6 records
  schema_version: "v3.0";
  source_provenance: SourceProvenanceAsset;
}

interface V3PlannerBundle {                     // Committed dual-embodiment container
  assets_by_embodiment: {
    FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE: V3PlannerAsset;
    FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC: V3PlannerAsset;
  };
  bundle_kind: "V3_PLANNER_DUAL_EMBODIMENT_BUNDLE";
  default_embodiment_id: "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE";
  schema_version: "v3.0";
}

interface V3ResearchPlanExport {                // Exact 14 top-level keys (UTF-16 sorted)
  embodiment_id: EmbodimentId;
  epistemic_classifications: EpistemicClassifications;
  export_kind: "PROVISIONAL_RESEARCH_PLAN_NOT_MANUFACTURING_SPEC";
  export_payload_sha256: string;                // 64-hex lowercase
  governance_and_scientific_disclosures: GovernanceAndScientificDisclosures;
  mandatory_safety_and_non_construction_disclaimer: string;
  null_control_requirements: NullControlPlanRecord[]; // Exact 6 typed records
  num_blades: 1 | 9;                            // 9 for FIG_21; 1 for FIGS_4_TO_8
  overall_readiness_status: "NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION";
  parameters: PlannerParameterRecord[];         // Exact 19 records
  planner_categories: PlannerCategoryRecord[];  // Exact 9 records
  research_readiness_checklist: ResearchReadinessItem[]; // Exact 6 records
  schema_version: "v3.0";
  source_provenance: SourceProvenanceExport;
}
```

### 2.6 Per-Embodiment Trust Root, Non-Short-Circuiting Validation & Deterministic Error Precedence (`V3-PROV-06`, `V3S-R2-F1`)

**Core Rule:** Copying source SHA-256 strings into a projected asset NEVER independently establishes projection integrity.

1. **Per-Embodiment Independently Pinned Trust Root (`PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT`):**
   - Future Slice `V3-A` compiles an immutable trust-root table directly inside the read-only validator modules (`explorer/v3_planner_validator.js` and `v3_planner_validator.py`, separate from the untrusted JSON data file) pinning:
     - `PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT["FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"]` (exact 64-hex digest of the FIG. 21 canonical preimage),
     - `PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT["FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"]` (exact 64-hex digest of the FIGS. 4–8 canonical preimage),
     - `PINNED_SOURCE_COMMIT_SHA` (exact 40-hex commit SHA recorded at `V3-A` generation), and
     - `PINNED_V3_SPEC_BLOB_SHA1` (exact 40-hex Git blob SHA-1 of the accepted `docs/V3_TEST_ARTICLE_PLANNER_SPEC.md`).
   - CI enforces `scripts/generate_v3_planner_data.py --check-committed` verifying BOTH embodiment projections against both pinned digests.
2. **Three-Stage Validation Pipeline & Deterministic Error Precedence:**
   - **Stage 0 — Parse, Encoding & Closed Schema Shape (Short-Circuiting Gate):** Runs before semantic inspection because malformed syntax/types cannot be safely inspected. Emits the first applicable Stage-0 code (`RAW_DUPLICATE_JSON_KEY`, `NORMALIZED_KEY_COLLISION`, `INVALID_UNICODE_SURROGATE`, `INVALID_NON_FINITE_OR_TYPE`, `UNSUPPORTED_SCHEMA_VERSION`, `SCHEMA_SHAPE_INVALID`, `UNKNOWN_EMBODIMENT_ID`).
   - **Stage 1 — Non-Short-Circuiting Semantic Predicates (`P1`–`P7`):** Once Stage 0 passes (guaranteeing a valid `embodiment_id`), the validator executes **ALL SEVEN** semantic predicates without early return, collecting every violated error code:
     - `P1`: Recursive forbidden P2 computational-output key deny-list (`UNAUTHORIZED_P2_COMPUTATIONAL_FIELD` — minimum deny-list: `partial_diagnostic_rss_n`, `partial_diagnostic_linear_n`, `partial_diagnostic_components_n`, `partial_diagnostic_rss_display`, `partial_diagnostic_linear_display`, `partial_budget_status`, `physical_discrimination_target_n`, `blade_force_n`, `ground_force_n`, `dielectric_force_n`, `wall_reaction_n`, `h1_force_n`, `solver_residual_n`, `mesh_discretization_n`, `domain_clearance_n`, `axial_grid_sensitivity_estimate_n`, `discrete_momentum_closure_n`, `solver_linear_algebra_n`, `force_budget`, `convergence_metrics`, `p2_solver_results`).
     - `P2`: Embodiment blade-count consistency (`BLADE_COUNT_MISMATCH`: `num_blades === 9` for `FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE`; `num_blades === 1` for `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`).
     - `P3`: Source provenance anchor check (`SOURCE_PROVENANCE_MISMATCH`: exact `repository`, `PINNED_SOURCE_COMMIT_SHA`, `PINNED_V3_SPEC_BLOB_SHA1`, `patent_geometry_source_blob_sha1 === "18ae4dc40c59dbaaa6a985c6260f9435daa4e272"`, documentary R18 hashes with `computational_outputs_ingested === false`, and all 4 frozen kernel/spec blobs).
     - `P4`: Authoritative per-embodiment 19-record parameter table verification (`PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID`, `ARRAY_ORDER_OR_SET_INVALID`, `UNKNOWN_PARAMETER_COERCED`, `OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION`, `EMBODIMENT_PARAMETER_MISMATCH`, `PARAMETER_TABLE_TAMPERED`) checking exact length `19`, exact order `1..19`, exact `7/3/2/3/4` counts, `planner_value_si === null` on all 4 omitted symbols, exact `modeling_surrogate_disclosure` on `D_enclosure` only (`null` on all other 18), and exact per-embodiment `W_base` / `epsilon_r` values.
     - `P5`: Authoritative governance, `null` uncertainty & Eq. 4/11 obligation check (`GOVERNANCE_DISCLOSURE_TAMPERED`).
     - `P6`: Authoritative 6-control linkage, non-unique inference & `NC-WALL` caveat check (`NULL_CONTROL_LINKAGE_TAMPERED`).
     - `P7`: Authoritative 9-category, 6-readiness-item, epistemic crosswalk & verbatim safety disclaimer check (`MANDATORY_DISCLAIMER_OR_EPISTEMIC_TAMPERED`).
   - **Stage 2 — Non-Short-Circuiting Pinned Embodiment Digest Check (`P8`):** Recomputes canonical SHA-256 (`V3-CANON-JSON-1.0`, omitting top-level `projection_payload_sha256`) using synchronous pure-JS SHA-256 / Python `hashlib.sha256` and requires exact equality with BOTH `asset.projection_payload_sha256` AND `PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT[asset.embodiment_id]` (`PROJECTION_DIGEST_MISMATCH`).
   - **Deterministic Result Shape & Total Precedence Order:** Validator returns `{ ok: boolean, primary_error_code: ValidationErrorCode | null, errors: ValidationErrorCode[] }`, where `errors` is the **complete ASCII-sorted deduplicated list** of all violated codes, and `primary_error_code` is selected by the strict total precedence rank:
     `Stage-0 Parse/Schema` > `UNAUTHORIZED_P2_COMPUTATIONAL_FIELD` > `BLADE_COUNT_MISMATCH` > `SOURCE_PROVENANCE_MISMATCH` > `EMBODIMENT_PARAMETER_MISMATCH` > `PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID` > `ARRAY_ORDER_OR_SET_INVALID` > `UNKNOWN_PARAMETER_COERCED` > `OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION` > `PARAMETER_TABLE_TAMPERED` > `GOVERNANCE_DISCLOSURE_TAMPERED` > `NULL_CONTROL_LINKAGE_TAMPERED` > `MANDATORY_DISCLAIMER_OR_EPISTEMIC_TAMPERED` > `PROJECTION_DIGEST_MISMATCH`.

### 2.7 Positive & Negative Acceptance Fixtures for `V3S-R2-F1` (Future Slice `V3-A`)

| Fixture ID | Input Description | Expected `ok` | Exact `primary_error_code` | Exact `errors` Set (ASCII-Sorted) |
| --- | --- | --- | --- | --- |
| **`F1-POS-FIG21`** | Canonical `FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE` asset (`num_blades=9`, `W_base=0.05715`, `epsilon_r=3.8`) | `true` | `null` | `[]` |
| **`F1-POS-FIGS48`** | Canonical `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC` asset (`num_blades=1`, `W_base=0.03`, `epsilon_r=1`) | `true` | `null` | `[]` |
| **`F1-NEG-01`** | Alter `V` `planner_value_si` (`25000 → 30000`), copied source hashes unchanged | `false` | `PARAMETER_TABLE_TAMPERED` | `["PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-02`** | Reclassify `r_tip` to `MODELING_ASSUMPTION` with numeric `0` | `false` | `UNKNOWN_PARAMETER_COERCED` | `["PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH", "UNKNOWN_PARAMETER_COERCED"]` |
| **`F1-NEG-03`** | Coerce `D_enclosure` `planner_value_si` from `null` to its `0.025` surrogate | `false` | `UNKNOWN_PARAMETER_COERCED` | `["PROJECTION_DIGEST_MISMATCH", "UNKNOWN_PARAMETER_COERCED"]` |
| **`F1-NEG-04`** | Alter `S` units (`"m"` → `"mm"`) or alter `W_gnd` `source_citation` | `false` | `PARAMETER_TABLE_TAMPERED` | `["PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-05`** | Duplicate `V`, omit `wiring_geometry`, or append extra 20th symbol | `false` | `PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID` | `["PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-06`** | Swap `primary_confounders` or `linked_missing_parameters` between `NC-VAC` and `NC-WALL` | `false` | `NULL_CONTROL_LINKAGE_TAMPERED` | `["NULL_CONTROL_LINKAGE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-07`** | Forged digest: alter `V` AND recompute `asset.projection_payload_sha256` to match tampered bytes | `false` | `PARAMETER_TABLE_TAMPERED` | `["PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-08`** | Swapped embodiment ID: take valid `FIG_21` payload and change only `embodiment_id` to `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC` | `false` | `BLADE_COUNT_MISMATCH` | `["BLADE_COUNT_MISMATCH", "EMBODIMENT_PARAMETER_MISMATCH", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-09`** | Wrong trusted embodiment digest: valid `FIG_21` body stamped with `FIGS_4_TO_8`'s pinned digest | `false` | `PROJECTION_DIGEST_MISMATCH` | `["PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-10`** | Mixed-embodiment parameters: `FIG_21` (`num_blades=9`) with `W_base=0.03` or `epsilon_r=1` | `false` | `EMBODIMENT_PARAMETER_MISMATCH` | `["EMBODIMENT_PARAMETER_MISMATCH", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-11`** | Incorrect blade count: valid `FIG_21` parameters with `num_blades=1` | `false` | `BLADE_COUNT_MISMATCH` | `["BLADE_COUNT_MISMATCH", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-12`** | Override epistemic inheritance: `V` overridden with `is_override_from_source_reference_nominal: true` while keeping `PATENT_EXPLICIT_VALUE` without `WHAT-IF PARAMETER` | `false` | `OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION` | `["OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION", "PARAMETER_TABLE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-13`** | Inject unauthorized P2 computational key (`partial_diagnostic_rss_n` or `blade_force_n`) at any nesting level | `false` | `UNAUTHORIZED_P2_COMPUTATIONAL_FIELD` | `["PROJECTION_DIGEST_MISMATCH", "UNAUTHORIZED_P2_COMPUTATIONAL_FIELD"]` *(after Stage 0 allows testing or Stage 1 deny-list fires prior to strict extra-key rejection when tested on closed-schema bypass fixture)* |
| **`F1-NEG-14`** | Coerce `combined_uncertainty_rss_n` to `0` or change `p2_computational_resolution_code` to `"RESOLVED"` | `false` | `GOVERNANCE_DISCLOSURE_TAMPERED` | `["GOVERNANCE_DISCLOSURE_TAMPERED", "PROJECTION_DIGEST_MISMATCH"]` |
| **`F1-NEG-15`** | Multiple simultaneous failures: inject `blade_force_n` + `num_blades=1` on `FIG_21` + coerce `D_enclosure=0.025` + swap `NC-WALL` link | `false` | `UNAUTHORIZED_P2_COMPUTATIONAL_FIELD` | `["BLADE_COUNT_MISMATCH", "NULL_CONTROL_LINKAGE_TAMPERED", "PROJECTION_DIGEST_MISMATCH", "UNAUTHORIZED_P2_COMPUTATIONAL_FIELD", "UNKNOWN_PARAMETER_COERCED"]` |

*(Note on `F1-NEG-13` / `F1-NEG-15`: Stage 0 checks the recursive `UNAUTHORIZED_P2_COMPUTATIONAL_FIELD` deny-list **before** generic unknown-key rejection `SCHEMA_SHAPE_INVALID` so unauthorized P2 field injection ALWAYS reports `UNAUTHORIZED_P2_COMPUTATIONAL_FIELD` deterministically rather than being masked as a generic extra-key error.)*

---

## 3. Scientific Governance Disclosures, Substantive Contested Derivations & Missing-Input Impact

### 3.1 Authoritative Governance & Uncertainty Status Block (Zero P2 Computational Outputs) (`V3-UNC-01`)

| Field (`governance_and_scientific_disclosures.*`) | Exact Canonical Value | Mandatory Display / Qualification |
| --- | --- | --- |
| `p2_computational_resolution_code` | `"NOT_RESOLVED"` | `P2 Computational Resolution: NOT RESOLVED` |
| `whole_body_thrust_code` | `"NOT_MEASURED_NOT_ESTABLISHED"` | `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED` |
| `combined_uncertainty_rss_n` | `null` | Fail-closed `null` (NEVER coerced to `0` or replaced by partial diagnostics) |
| `conservative_uncertainty_linear_n` | `null` | Fail-closed `null` (NEVER coerced to `0` or replaced by partial diagnostics) |
| `qualification_mode` | `"PRODUCTION_STRICT_REGISTRY_CERTIFICATION"` | Strict fail-closed registry qualification preserved untouched |
| `covariance_exception_enabled` | `false` | `COVARIANCE_EXCEPTION_ENABLED = False` |
| `v2_ui_3d_exodus_literal_preserved` | `"PENDING_SCIENTIFIC_ACCEPTANCE"` | Frozen V2 UI literal preserved untouched |
| `explorer_p2_computational_integration_status` | `"NOT_AUTHORIZED"` | Owner prohibition against P2 computational output integration into Explorer |
| `physical_propulsion_validation_established` | `false` | Computational acceptance and patent grants are not experimental validation |
| `eq4_eq11_proof_obligations_preserved` | `true` | Paired with substantive `contested_derivation_proof_obligations` array below |

### 3.2 Authoritative Substantive Eq. (4) & Eq. (11) Proof Obligations (`V3-UNC-02`, `V3S-R2-F2`)

Both JSON exports (`governance_and_scientific_disclosures.contested_derivation_proof_obligations`) and Markdown exports (§6.3 Section 2) MUST carry the exact 2-element ordered array below (anchored in [docs/EXODUS_MODEL_CONTRACT.md](EXODUS_MODEL_CONTRACT.md)):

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

## 4. Discriminating Null-Control Research Planning & Authoritative Readiness Checklist (`V3S-R1-F2` Preserved; Attribution Corrected)

### 4.1 Exact Frozen V2 §5 `NC-WALL` Source Excerpts & Qualification-Preserving Synthesis (`V3-NC-01`)

To maintain exact source accuracy (per R2 Review `#6320530124`), V3 cites the **exact verbatim excerpts** from frozen V2 contracts and explicitly identifies its structured `NC-WALL` fields as a **qualification-preserving synthesis anchored to these verbatim frozen V2 excerpts**:

- **Verbatim Excerpt A ([docs/V2_FORCE_STORY_SPEC.md](V2_FORCE_STORY_SPEC.md) §5, L170, frozen blob `7d4b66be574b937f3750d135f351d3b1e6e3f142`):**
  > `"A measured reduction in µN force as grounded chamber walls move farther away — after controlling radiative thermal view factors, pumping conductance, and cable routing and exceeding measurement uncertainty — is consistent with Boundary A <-> B capacitive image-charge coupling (not uniquely diagnostic by itself)."`
  > `"this is a case-specific 2D numerical trend, not a universal monotonicity theorem across arbitrary 3D geometries."`
  > `"Moving walls can simultaneously alter thermal radiation view factors, vacuum pumping conductance, stray magnetic shielding, and feedthrough geometry; wall-sweep evidence must be combined with thermal/dummy/isolation controls (NC-DUMMY, NC-ISO) and full uncertainty propagation. Never equate 2D N/m sweep values with 3D µN apparatus measurements."`
- **Verbatim Excerpt B ([explorer/v2_force_story_data.js](explorer/v2_force_story_data.js) L2163–2168 & V2 DOM Gate [tests/test_v2_browser_smoke.py](tests/test_v2_browser_smoke.py) L1144, L1709–1711):**
  > `"consistent with, not uniquely diagnostic of"`
  > `"NOT a universal monotonicity theorem"`
  > `"does NOT establish universal monotonicity"`

**Non-Unique Inference Principle:** **No single null control by itself uniquely identifies or rules out every competing confounder or validates `H1`.** Every `NullControlPlanRecord` carries mandatory non-empty `non_unique_inference_qualification`, `required_co_controls`, and `uncertainty_requirement` (`± sigma_F`).

### 4.2 Complete Authoritative Six-Control Records (`null_control_requirements`, Canonical Order `1..6`) (`V3-NC-02`, `V3S-R2-F2`)

Every field of all 6 `NullControlPlanRecord` objects is completely and deterministically fixed below (zero unspecified fields):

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

### 4.3 Complete Authoritative Six-Item Research-Readiness Checklist (`research_readiness_checklist`, Canonical Order `RR-01`..`RR-06`) (`V3-NC-03`, `V3S-R2-F2`)

Every asset and export carries `overall_readiness_status: "NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION"` and the exact 6-item ordered `research_readiness_checklist`:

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
| **`VALID`** | Stage 0 + ALL Stage-1 (`P1`–`P7`) + Stage-2 (`P8`) predicates pass for selected `embodiment_id` | Renders ONLY validated & authorized planner data (19 provenance records, 4 explicit `null` unknowns, 9 categories, substantive Eq. 4/11 & qualitative governance disclosures with **zero P2 computational diagnostics**, readiness & 6 null controls in `V3-C+`, preview in `V3-D`) | Enabled **only** in separately authorized `V3-D` (after full re-validation immediately before export); disabled placeholder in `V3-B`/`V3-C` | Persistent non-collapsible, non-dismissible governance banner across all 4 V3 sub-views + safety disclaimer |
| **`INVALID`** | Loaded asset fails ANY Stage 0 / Stage 1 / Stage 2 predicate at startup OR during runtime revalidation | **SYNCHRONOUSLY CLEARED** — all stale parameter numbers, tables, readiness items, null-control tables, and export previews removed from DOM; **zero** numbers read from invalid payload; never displays `0` as substitute for invalid/missing data | Disabled (`EXPORT_BLOCKED_INVALID_OR_UNAVAILABLE_STATE`) | Hardcoded static warnings remain visible + non-dismissible `PLANNER PROVENANCE INVALID` banner displaying `primary_error_code` and `errors` |
| **`UNAVAILABLE`** | Static planner bundle is absent, unreadable, `null`/`undefined`, or fails load | **SYNCHRONOUSLY CLEARED** — all stale parameter values, tables, and export previews removed; explicitly distinguishes unavailable asset from numerical zero (`0`) | Disabled (`EXPORT_BLOCKED_INVALID_OR_UNAVAILABLE_STATE`) | Hardcoded static warnings remain visible + non-dismissible `PLANNER PROVENANCE UNAVAILABLE` banner (`PLANNER_ASSET_UNAVAILABLE`) |

Allowed transitions (`INITIAL → VALID/INVALID/UNAVAILABLE`, `VALID → INVALID`, `VALID → UNAVAILABLE`, `INVALID → VALID`, `UNAVAILABLE → VALID`) MUST ensure zero previously valid numerical content survives an integrity or availability failure.

### 5.3 Unit Segregation, Offline Operation, Accessibility & V0–V2 Preservation (`V3-UI-03`–`V3-UI-06`)

- Frozen V2 UI literal `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) untouched; `1D (N)`, `2D (N/m)`, and `3D (N)` strictly segregated; zero new HTTP endpoints; offline `file://` pure-JS SHA-256 support; Chapter 5 scalar-wave isolation (zero `/api/v1/*` traffic in wave mode); desktop (`1280×860`) & mobile (`375×812`, `390×844`) `<= 1 px` horizontal overflow; full keyboard/ARIA accessibility; zero raw LaTeX delimiters in rendered DOM.

---

## 6. Named Serialization Profiles (`V3-CANON-JSON-1.0` & `V3-CANON-MD-1.0`), Complete Export Mapping & Verified Golden Examples (`V3S-R2-F2` Remediated)

*Specification only — actual serializers, validators, and exporters are **NOT implemented** during `V3-Spec`.*

### 6.1 Named Canonical JSON Serialization Profile: `V3-CANON-JSON-1.0` (`V3-CANON-01`)

**Profile Identity:** **`V3-CANON-JSON-1.0`** is a **project-specific canonical JSON profile** built on RFC 8785 (JCS) number-formatting (`ECMA-262 §6.1.6.1.20`) and string-escaping primitives, extended with mandatory Unicode NFC normalization, 2-space pretty-printing, single space after `:`, Unix LF (`\n`), and a single trailing LF (`\n`). **It is explicitly NOT unmodified compact RFC 8785.**

1. **Pre-Serialization Strict Input Gate (Stage 0 — Fail-Closed Before Canonicalization):**
   - **Raw Duplicate-Key Rejection (`RAW_DUPLICATE_JSON_KEY`):** Raw JSON input text MUST be parsed with a duplicate-key-detecting parser (Python `object_pairs_hook` tracking seen raw keys; JS strict token pre-scanner before `JSON.parse`) — rejecting any object containing duplicate raw keys (e.g., `{"a": 1, "a": 2}`).
   - **NFC-Normalized Key-Collision Rejection (`NORMALIZED_KEY_COLLISION`):** Normalize every object key to Unicode **NFC** (`unicodedata.normalize("NFC", k)` in Python; `k.normalize("NFC")` in JS). If two distinct raw keys normalize to the same NFC string (e.g., `"\u00e9"` and `"e\u0301"`), reject fail-closed (`NORMALIZED_KEY_COLLISION`).
   - **Lone-Surrogate & Invalid-Unicode Rejection (`INVALID_UNICODE_SURROGATE`):** Reject any invalid UTF-8 byte sequence and any lone UTF-16 surrogate code point (`U+D800..U+DFFF`, e.g., `"\ud800"`, `"\udfff"`) in any object key or string value.
   - **Finite-Only Numeric Domain (`INVALID_NON_FINITE_OR_TYPE`):** Reject `NaN`, `+Infinity`, `-Infinity`, `BigInt`, and booleans in numeric slots.
2. **Exact String Escaping & UTF-8 Encoding:**
   - Normalize every string key and string value to Unicode **NFC**.
   - Encode output as **UTF-8 without BOM**.
   - Escape **ONLY**:
     - `U+0022` (`"`) → `\"`
     - `U+005C` (`\`) → `\\`
     - `U+0008` → `\b`
     - `U+000C` → `\f`
     - `U+000A` → `\n`
     - `U+000D` → `\r`
     - `U+0009` → `\t`
     - All remaining control characters `U+0000..U+001F` → lowercase `\u00xx` (e.g., `U+0000 → \u0000`, `U+001B → \u001b`, `U+001F → \u001f`).
   - Emit ALL printable NFC code points `>= U+0020` (excluding `"` and `\`) as raw UTF-8 characters (never `\uXXXX` escapes — Python `ensure_ascii=False` matching JS `JSON.stringify`).
3. **Exact Number Formatting (`ECMA-262 §6.1.6.1.20` / `RFC 8785 §3.2.2.3` Shortest-Roundtrip):**
   - Normalize `-0.0` and `0.0` strictly to `"0"`.
   - Format every finite nonzero IEEE-754 double $x$ strictly by **`ECMA-262 §6.1.6.1.20` (`Number::toString(x, 10)`)**: shortest IEEE-754 float64 round-trip decimal significand (`s`, $k$ digits, decimal exponent $n$ where $x = s \cdot 10^{n-k}$):
     - If $k \le n \le 21$: `s` followed by $n - k$ zeros (so exact integers with $|x| < 10^{21}$, e.g. `25000.0`, emit `"25000"` with no `.0`; `1e20` emits `"100000000000000000000"`).
     - If $0 < n < k$ (and $n \le 21$): decimal point after digit $n$.
     - If $-6 < n \le 0$: `"0."` followed by $-n$ zeros followed by `s` (e.g., `1e-6 → "0.000001"`, `1.25e-5 → "0.0000125"`).
     - Otherwise ($n \le -6$ or $n > 21$, i.e., $|x| < 10^{-6}$ or $|x| \ge 10^{21}$): lowercase `e` with explicit sign (`e+` or `e-`) and zero exponent padding (e.g., `1e-7 → "1e-7"`, `5e-10 → "5e-10"`, `1e21 → "1e+21"`).
   - Python implementations MUST use an explicit ECMA-262 formatter rather than raw `json.dumps`.
4. **Object-Key Ordering, Whitespace & Array Rules:**
   - Sort object keys in ascending **UTF-16 code-unit order** (matching RFC 8785 §3.2.3 and JS string comparison; in Python `key=lambda s: s.encode("utf-16-be")`).
   - Indentation: `2` ASCII spaces per nesting level; `": "` (colon + single space) between key and value; empty arrays `[]`, empty objects `{}`; Unix LF (`\n`, `0x0A`) line endings; zero trailing spaces; exactly one trailing `\n` at EOF.
   - Fixed-order arrays (`parameters` [19], `null_control_requirements` [6], `planner_categories` [9], `research_readiness_checklist` [6], `contested_derivation_proof_obligations` [2]) preserve exact canonical index order (reordering rejected fail-closed). Set-valued string arrays are strictly sorted in ascending ASCII order with zero duplicates.
5. **Exact Digest Preimage & Schema Version Migration (`V3-CANON-03`):**
   - `V3PlannerAsset.projection_payload_sha256` = lowercase 64-hex SHA-256 of the `V3-CANON-JSON-1.0` UTF-8 bytes of the asset object **with top-level `projection_payload_sha256` omitted**.
   - `V3ResearchPlanExport.export_payload_sha256` = lowercase 64-hex SHA-256 of the `V3-CANON-JSON-1.0` UTF-8 bytes of the export object **with top-level `export_payload_sha256` omitted**.
   - `schema_version` (`"v3.0"`) fails closed (`UNSUPPORTED_SCHEMA_VERSION`) on any unknown major or unrecognized version string.

### 6.2 Complete 1-to-1 `V3PlannerAsset` → `V3ResearchPlanExport` Deterministic Mapping (`V3-EXP-01`)

| `V3PlannerAsset` Source Field | `V3ResearchPlanExport` Target Field | Deterministic Transform Rule |
| --- | --- | --- |
| `asset_kind` (`"V3_PLANNER_CANONICAL_ASSET"`) | `export_kind` | Constant `"PROVISIONAL_RESEARCH_PLAN_NOT_MANUFACTURING_SPEC"` |
| `embodiment_id` | `embodiment_id` | Exact copy (`"FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"` or `"FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"`) |
| `num_blades` | `num_blades` | Exact copy (`9` or `1`) |
| `schema_version` | `schema_version` | Exact copy (`"v3.0"`) |
| `source_provenance` + `projection_payload_sha256` | `source_provenance` | Copy all 9 keys of `asset.source_provenance` verbatim AND add `planner_asset_projection_sha256: asset.projection_payload_sha256` |
| `epistemic_classifications` | `epistemic_classifications` | Exact deep copy |
| `governance_and_scientific_disclosures` | `governance_and_scientific_disclosures` | Exact deep copy (including full 2-element `contested_derivation_proof_obligations` array for Eq. 4 & Eq. 11; zero P2 computational numbers) |
| `mandatory_safety_and_non_construction_disclaimer` | `mandatory_safety_and_non_construction_disclaimer` | Exact verbatim copy |
| `planner_categories` | `planner_categories` | Exact deep copy (9 ordered `PlannerCategoryRecord` objects) |
| `parameters` | `parameters` | Exact deep copy (19 ordered `PlannerParameterRecord` objects; UI filters NEVER subset this array) |
| `research_readiness_checklist` | `research_readiness_checklist` | Exact deep copy (6 ordered `ResearchReadinessItem` objects) + top-level `overall_readiness_status: "NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION"` |
| `null_control_requirements` | `null_control_requirements` | Exact deep copy (6 ordered typed `NullControlPlanRecord` objects) |
| *(computed over export preimage)* | `export_payload_sha256` | Lowercase 64-hex SHA-256 of `V3-CANON-JSON-1.0` bytes of `V3ResearchPlanExport` with `export_payload_sha256` omitted |

### 6.3 Named Deterministic Markdown Profile: `V3-CANON-MD-1.0` (`V3-EXP-02`, `V3S-R2-F2`)

`V3-CANON-MD-1.0` renders an embodiment-specific Markdown research plan (`v3_exodus_<export_slug>_research_plan.md`) exclusively from a validated `V3ResearchPlanExport` object with **zero ambiguity**:

1. **Encoding, Whitespace & Value Formatting Rules:**
   - UTF-8 without BOM; Unix LF (`\n`, `0x0A`) only; zero trailing ASCII spaces on any line; exactly ONE blank line (`\n\n`) separating adjacent blocks (headings, blockquotes, paragraphs, lists, tables); exactly ONE trailing `\n` at EOF; zero wall-clock timestamps.
   - **Typed Scalar Rendering:**
     - `null` → literal `null`
     - `boolean` → lowercase `true` or `false`
     - `number` → exact `V3-CANON-JSON-1.0` ECMA-262 shortest-roundtrip string (never locale-formatted)
     - `string[]` → items joined with `", "` (comma + single ASCII space), or literal `none` iff empty (`[]`)
   - **Table Cell Escaping (`escapeMdCell(s)`):** Normalize to NFC, replace any `\r\n`, `\r`, or `\n` sequence with a single ASCII space `" "`, trim leading/trailing ASCII spaces, replace every `\` with `\\`, then replace every `|` with `\|`.
   - **Pipe Table Syntax:** Header row `| Col1 | Col2 | ... |`, separator row `| --- | --- | ... |` (exact single spaces around pipes and `---`), data rows `| val1 | val2 | ... |`.
2. **Exact 8 Ordered Sections & Complete Field-to-Cell Mapping:**
   - **Document Header:** Exact embodiment-specific H1 from §2.1 (`# V3 Provisional Research Plan — US11511891B2 ... (NOT A MANUFACTURING SPECIFICATION)`), blank line, blockquote `> <mandatory_safety_and_non_construction_disclaimer>`.
   - **`## 1. Source & Governance Provenance`:** Fixed 15-bullet list (`- **<Label>:** \`<value>\``) in exact order: `Repository` (`source_provenance.repository`), `Embodiment ID` (`embodiment_id`), `Blade Count` (`num_blades`), `Schema Version` (`schema_version`), `Source Commit SHA` (`source_provenance.source_commit_sha`), `V3-Spec Path` (`source_provenance.v3_spec_path`), `V3-Spec Blob SHA-1` (`source_provenance.v3_spec_blob_sha1`), `Patent Geometry Source` (`source_provenance.patent_geometry_source_path`), `Patent Geometry Blob SHA-1` (`source_provenance.patent_geometry_source_blob_sha1`), `Computational Outputs Ingested` (`source_provenance.computational_outputs_ingested`), `Planner Asset Projection SHA-256` (`source_provenance.planner_asset_projection_sha256`), `Export Payload SHA-256` (`export_payload_sha256`), `P2 R18 Documentary Citation` (`<evidence_path> | payload <canonical_payload_sha256> | raw <raw_file_sha256> | <review_url>`), and `Frozen Kernel & Spec Blobs` (4 sub-bullets in UTF-16 sorted key order: `docs/V1_SOLVER_INTEGRATION_SPEC.md`, `docs/V2_FORCE_STORY_SPEC.md`, `electrostatics_baseline.py`, `electrostatics_numerics.py`).
   - **`## 2. Scientific Limitations, Governance Disclosures & Contested Derivations`:**
     - **Table 2A (Governance Disclosures):** `| Field | Machine Value | Display / Status |` with exact 10 rows in fixed order: `p2_computational_resolution_code`, `whole_body_thrust_code`, `combined_uncertainty_rss_n`, `conservative_uncertainty_linear_n`, `qualification_mode`, `covariance_exception_enabled`, `v2_ui_3d_exodus_literal_preserved`, `explorer_p2_computational_integration_status`, `physical_propulsion_validation_established`, `eq4_eq11_proof_obligations_preserved`.
     - **Table 2B (Contested-Derivation Proof Obligations — Eq. 4 & Eq. 11):** `| Equation | Disposition | Source Contract | Substantive Proof-Obligation Summary |` mapping every item of `contested_derivation_proof_obligations` (`US11511891B2_EQ_4` then `US11511891B2_EQ_11`) losslessly.
   - **`## 3. Nine-Category Provisional Planner Coverage`:** `| Category ID | Label | Linked Symbols | Linked Controls | Recorded Scope Summary | Missing-Input & Safety Boundary |` mapping `planner_categories[0..8]` (`category_id`, `category_label`, joined `linked_symbols`, joined `linked_control_ids`, `recorded_scope_summary`, `missing_input_and_safety_boundary`).
   - **`## 4. Parameter Provenance Ledger (19 Parameters)`:** `| Symbol | Name | SI Units | Provenance Category | Source Ref Nominal (SI) | Patent Nominal (SI) | Model Consumed (SI) | Planner Value (SI) | Display Value | Override | Modeling Surrogate | Source Citation & Limitations |` mapping `parameters[0..18]` losslessly (`modeling_surrogate_disclosure` rendered as `none` when `null`, or `"<surrogate_value_si> <units> (<surrogate_scope>): <note>"` on `D_enclosure`; `Override` rendered as `false` or `"true (<source_reference_nominal_si> -> <consumed_value_si>: <override_reason>)"`).
   - **`## 5. Research-Readiness Checklist (6 Epistemic Realms)`:** Paragraph `**Overall Readiness Status:** \`NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION\`` followed by `| Item ID | Title | Evidence Realm | Charter Category | Readiness Status | Blocks Interpretation | Linked Symbols | Linked Controls | Summary |` mapping `research_readiness_checklist[0..5]`.
   - **`## 6. Discriminating Null-Control Research Plan (6 Controls)`:** Lossless per-control subsections **`### 6.1 NC-VAC — Vacuum Pressure Sweep`** through **`### 6.6 NC-ISO — Self-Contained Battery & Wireless Telemetry Isolation`**, each rendering an exact 2-column table `| Field | Value |` with **ALL 13 typed fields** in fixed order (`control_id`, `control_name`, `primary_confounders`, `linked_missing_parameters`, `required_co_controls`, `observable_and_units`, `h0_prediction`, `h1_prediction`, `h2_confounder_signature`, `non_unique_inference_qualification`, `uncertainty_requirement`, `pre_test_evidence_requirement`, `unresolved_question`, plus row 14 `case_specific_2d_model_caveat` rendered as `null` or exact text on `NC-WALL`). Zero fields omitted!
   - **`## 7. Epistemic Classifications & Non-Construction Safety Boundary`:** Bulleted list of `charter_categories`, `provenance_categories`, `computational_acceptance_is_not_experimental_validation`, `chatgpt_review_is_not_independent_solver_execution`, explicit `P3` exclusion statement, and explicit statement that the exported plan does NOT authorize physical construction, manufacturing, safe high-voltage operation, experimental execution, or establish anomalous propulsion.

### 6.4 Normative Cross-Language Golden Edge Vectors (Verified Python 3.12 == Node.js v22.23.1) (`V3-CANON-02`, `V3S-R2-F2`)

All three edge-case golden blocks below were independently serialized and verified byte-for-byte identical between Python 3.12 and Node.js v22.23.1 (`V3-CANON-JSON-1.0`, including single trailing `\n`):

#### `G-EDGE-01` — Numeric Zero, `-0.0`, Integer Floats & Exponent Thresholds (`269` UTF-8 bytes)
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

### 6.5 Normative Dual-Embodiment JSON & Markdown Golden Examples (Documentation-Only Anchors; Verified Python == Node.js) (`V3-CANON-02`, `V3S-R2-F2`)

*(Note: To avoid cryptographic self-reference before `V3-Spec` acceptance and `V3-A` generation, these documentation-only golden examples use fixed 40-hex documentary anchors `source_commit_sha = "1111111111111111111111111111111111111111"` and `v3_spec_blob_sha1 = "2222222222222222222222222222222222222222"` while exercising the exact dual-embodiment differentiation [`num_blades`, `W_base`, `epsilon_r`, `D_enclosure` surrogate, Eq. 4/11 obligations, and `NC-WALL` caveats]. Future Slice `V3-A` stamps the real committed `main` SHA and accepted `V3-Spec` blob SHA-1.)*

#### `G-EMB-FIG21-JSON` — Canonical Dual-Embodiment Projection Vector (`FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE`)
- **Exact UTF-8 Byte Length:** `4939 UTF-8 bytes`
- **Expected SHA-256:** ``823790437c11544835da62d61698fd90081fd9084144eb381c46d66898a1952e``
```json
{
  "asset_kind": "V3_PLANNER_CANONICAL_ASSET",
  "embodiment_id": "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE",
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
  "num_blades": 9,
  "parameters_excerpt": [
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "57.15 mm (9-blade FIG. 21 span)",
      "is_override_from_source_reference_nominal": true,
      "model_consumed_si": 0.05715,
      "modeling_surrogate_disclosure": null,
      "override_context": {
        "consumed_value_si": 0.05715,
        "embodiment_id": "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE",
        "override_reason": "9-blade FIG. 21 span (9 x 0.25 in) overrides single-stage schematic 0.03 m assumption",
        "source_reference_nominal_si": 0.03
      },
      "patent_nominal_si": null,
      "planner_value_si": 0.05715,
      "provenance_category": "MODELING_ASSUMPTION",
      "source_reference_nominal_si": 0.03,
      "symbol": "W_base",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "3.8 (generic HV potting epoxy estimate)",
      "is_override_from_source_reference_nominal": false,
      "model_consumed_si": 3.8,
      "modeling_surrogate_disclosure": null,
      "override_context": null,
      "patent_nominal_si": null,
      "planner_value_si": 3.8,
      "provenance_category": "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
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
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": {
        "note": "Frozen exodus_patent_geometry.py assigns a 0.025 m default enclosure margin surrogate solely for domain construction; exact physical ITO-lined box dimensions and stand clearances are omitted in US11511891B2.",
        "surrogate_scope": "NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC",
        "surrogate_value_si": 0.025,
        "units": "m"
      },
      "override_context": null,
      "patent_nominal_si": null,
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_reference_nominal_si": null,
      "symbol": "D_enclosure",
      "units": "m"
    }
  ],
  "schema_version": "v3.0",
  "source_provenance": {
    "computational_outputs_ingested": false,
    "patent_geometry_source_blob_sha1": "18ae4dc40c59dbaaa6a985c6260f9435daa4e272",
    "patent_geometry_source_path": "exodus_patent_geometry.py",
    "repository": "aguacatero/scalar-wave-viz",
    "source_commit_sha": "1111111111111111111111111111111111111111",
    "v3_spec_blob_sha1": "2222222222222222222222222222222222222222",
    "v3_spec_path": "docs/V3_TEST_ARTICLE_PLANNER_SPEC.md"
  }
}
```

#### `G-EMB-FIGS48-JSON` — Canonical Dual-Embodiment Projection Vector (`FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`)
- **Exact UTF-8 Byte Length:** `4930 UTF-8 bytes`
- **Expected SHA-256:** ``1ba90105b45038aff2cf8cec3c658cfda0e9b2f45efbf602fda91afeae33e427``
```json
{
  "asset_kind": "V3_PLANNER_CANONICAL_ASSET",
  "embodiment_id": "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC",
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
  "num_blades": 1,
  "parameters_excerpt": [
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "30 mm (single-stage schematic assumption)",
      "is_override_from_source_reference_nominal": false,
      "model_consumed_si": 0.03,
      "modeling_surrogate_disclosure": null,
      "override_context": null,
      "patent_nominal_si": null,
      "planner_value_si": 0.03,
      "provenance_category": "MODELING_ASSUMPTION",
      "source_reference_nominal_si": 0.03,
      "symbol": "W_base",
      "units": "m"
    },
    {
      "blocks_physical_specification": false,
      "charter_categories": [
        "WHAT-IF PARAMETER"
      ],
      "display_value": "1 (vacuum schematic baseline)",
      "is_override_from_source_reference_nominal": true,
      "model_consumed_si": 1,
      "modeling_surrogate_disclosure": null,
      "override_context": {
        "consumed_value_si": 1,
        "embodiment_id": "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC",
        "override_reason": "Single-stage FIGS. 4-8 schematic uses vacuum baseline (1) overriding FIG. 21 epoxy estimate (3.8)",
        "source_reference_nominal_si": 3.8
      },
      "patent_nominal_si": null,
      "planner_value_si": 1,
      "provenance_category": "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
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
      "model_consumed_si": null,
      "modeling_surrogate_disclosure": {
        "note": "Frozen exodus_patent_geometry.py assigns a 0.025 m default enclosure margin surrogate solely for domain construction; exact physical ITO-lined box dimensions and stand clearances are omitted in US11511891B2.",
        "surrogate_scope": "NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC",
        "surrogate_value_si": 0.025,
        "units": "m"
      },
      "override_context": null,
      "patent_nominal_si": null,
      "planner_value_si": null,
      "provenance_category": "PATENT_OMITTED_UNKNOWN",
      "source_reference_nominal_si": null,
      "symbol": "D_enclosure",
      "units": "m"
    }
  ],
  "schema_version": "v3.0",
  "source_provenance": {
    "computational_outputs_ingested": false,
    "patent_geometry_source_blob_sha1": "18ae4dc40c59dbaaa6a985c6260f9435daa4e272",
    "patent_geometry_source_path": "exodus_patent_geometry.py",
    "repository": "aguacatero/scalar-wave-viz",
    "source_commit_sha": "1111111111111111111111111111111111111111",
    "v3_spec_blob_sha1": "2222222222222222222222222222222222222222",
    "v3_spec_path": "docs/V3_TEST_ARTICLE_PLANNER_SPEC.md"
  }
}
```

#### `G-EMB-FIG21-MD` — Canonical `V3-CANON-MD-1.0` Golden Excerpt (`FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE`)
- **Exact UTF-8 Byte Length:** `1181 UTF-8 bytes`
- **Expected SHA-256:** ``dfbf3035baff136f4bae6677dcc67f08ba4fa11b4c96c830ad73358eddf86437``
```markdown
# V3 Provisional Research Plan — US11511891B2 FIG. 21 Nine-Blade Epoxy Test Article (NOT A MANUFACTURING SPECIFICATION)

> PROVISIONAL RESEARCH PLAN ONLY — NOT A MANUFACTURING SPECIFICATION, FABRICATION DRAWING, OPERATIONAL HIGH-VOLTAGE PROCEDURE, OR SAFETY CERTIFICATION. High-voltage electrostatic apparatuses (e.g., 25–40 kVDC) present severe lethal shock, arc-flash, stored-energy capacitor discharge, X-ray/corona ozone, and dielectric-breakdown hazards. Any future physical laboratory evaluation requires independent qualified electrical-engineering, mechanical, and institutional laboratory/high-voltage safety review and approval. P2 computational resolution remains NOT RESOLVED, and whole-body thrust is NOT MEASURED / NOT ESTABLISHED.

- **Embodiment ID:** `FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE`
- **Blade Count:** `9`
- **Computational Outputs Ingested:** `false`

| Field | Machine Value | Display / Status |
| --- | --- | --- |
| p2_computational_resolution_code | NOT_RESOLVED | P2 Computational Resolution: NOT RESOLVED |
| combined_uncertainty_rss_n | null | Fail-closed null |
| covariance_exception_enabled | false | COVARIANCE_EXCEPTION_ENABLED = False |
```

#### `G-EMB-FIGS48-MD` — Canonical `V3-CANON-MD-1.0` Golden Excerpt (`FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`)
- **Exact UTF-8 Byte Length:** `1176 UTF-8 bytes`
- **Expected SHA-256:** ``a132f8f6ff2d49fa80c505aa86d12de511b528fbba1999981a98090095eea017``
```markdown
# V3 Provisional Research Plan — US11511891B2 FIGS. 4–8 Single-Stage Schematic (NOT A MANUFACTURING SPECIFICATION)

> PROVISIONAL RESEARCH PLAN ONLY — NOT A MANUFACTURING SPECIFICATION, FABRICATION DRAWING, OPERATIONAL HIGH-VOLTAGE PROCEDURE, OR SAFETY CERTIFICATION. High-voltage electrostatic apparatuses (e.g., 25–40 kVDC) present severe lethal shock, arc-flash, stored-energy capacitor discharge, X-ray/corona ozone, and dielectric-breakdown hazards. Any future physical laboratory evaluation requires independent qualified electrical-engineering, mechanical, and institutional laboratory/high-voltage safety review and approval. P2 computational resolution remains NOT RESOLVED, and whole-body thrust is NOT MEASURED / NOT ESTABLISHED.

- **Embodiment ID:** `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`
- **Blade Count:** `1`
- **Computational Outputs Ingested:** `false`

| Field | Machine Value | Display / Status |
| --- | --- | --- |
| p2_computational_resolution_code | NOT_RESOLVED | P2 Computational Resolution: NOT RESOLVED |
| combined_uncertainty_rss_n | null | Fail-closed null |
| covariance_exception_enabled | false | COVARIANCE_EXCEPTION_ENABLED = False |
```

### 6.6 Mandatory Negative Serialization & Export Invariance Fixtures (`V3S-R2-F2`)

| Fixture ID | Adversarial Input / Scenario | Required Outcome & Exact Error Code |
| --- | --- | --- |
| **`G-NEG-DUP-RAW`** | Raw JSON object `{"a": 1, "a": 2}` | Reject fail-closed (`RAW_DUPLICATE_JSON_KEY`) |
| **`G-NEG-DUP-NFC`** | Raw JSON object `{"\u00e9": 1, "e\u0301": 2}` (distinct raw keys colliding after NFC) | Reject fail-closed (`NORMALIZED_KEY_COLLISION`) |
| **`G-NEG-SURROGATE`** | Key or string value containing lone UTF-16 surrogate `"\ud800"` or `"\udfff"` | Reject fail-closed (`INVALID_UNICODE_SURROGATE`) |
| **`G-NEG-NONFINITE`** | `NaN`, `+Infinity`, `-Infinity`, `true` in numeric slot, or `"v9.0"` schema | Reject fail-closed (`INVALID_NON_FINITE_OR_TYPE` / `UNSUPPORTED_SCHEMA_VERSION`) |
| **`G-NEG-ORDER`** | Reordered `parameters` / `null_control_requirements` or unsorted `["WHAT-IF PARAMETER", "PUBLISHED HYPOTHESIS"]` | Reject fail-closed (`ARRAY_ORDER_OR_SET_INVALID`) |
| **`G-NEG-P2`** | Any object at any depth containing `partial_diagnostic_rss_n`, `blade_force_n`, or `physical_discrimination_target_n` | Reject fail-closed (`UNAUTHORIZED_P2_COMPUTATIONAL_FIELD`) |
| **`G-INV-FILTER`** | Export triggered while UI filter shows only `PATENT_OMITTED_UNKNOWN` (4 rows) vs. unfiltered view (19 rows) | Exported JSON & Markdown bytes and SHA-256 digests MUST be **bit-for-bit identical** (all 19 parameters, 6 controls, 9 categories, 6 readiness items, and disclaimers retained) |

---

## 7. Four-Slice Future Implementation Architecture & Verification Contract (`V3S-R1-L1` Preserved)

*Describing these four future slices does **NOT** authorize implementing any of them. Each slice requires: (1) independent ChatGPT acceptance (`0 HIGH, 0 MEDIUM/BLOCKING`) of this `V3-Spec` and owner-authorized merge of PR #38, AND (2) separate explicit owner kickoff authorization for that slice.*

### 7.1 Four Separately Gated Future Implementation Slices *(ALL NOT AUTHORIZED)*

1. **`V3-A` — Parameter Provenance, Missing-Input Data Model, Dual-Embodiment Read-Only Projection & Integrity Validation:**
   - **Deliverables:** `scripts/generate_v3_planner_data.py` (`--check-committed`), `v3_planner_validator.py`, `explorer/v3_planner_data.json` & `.js` (`V3PlannerBundle` covering BOTH `FIG_21` and `FIGS_4_TO_8`), `explorer/v3_planner_validator.js` (with `PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT` + pure-JS SHA-256 + `V3-CANON-JSON-1.0` serializer), `tests/test_v3_planner_contracts.py`, CI `--check-committed` hook.
   - **Exclusions:** Zero UI components, zero HTML/CSS edits, zero exporters, zero P2 computational-output ingestion, zero frozen baseline edits.
   - **Acceptance & Gate:** Passes `F1-POS-FIG21`, `F1-POS-FIGS48`, `F1-NEG-01`..`15`, `G-EDGE-01`..`03`, `G-NEG-*`, and exact Python-vs-JS canonical byte parity; independent ChatGPT review (`0 HIGH, 0 MEDIUM/BLOCKING`) + owner merge authorization required before `V3-B`.
2. **`V3-B` — Interactive 3D Educational Planner, Component Inspector, Provenance Presentation & Interface Acceptance Tests:**
   - **Deliverables:** `explorer/v3_planner_ui.js`, minimal additive tab/panel wiring in `explorer/index.html` & `explorer/explorer.css`, `tests/test_v3_browser_smoke.py`.
   - **Exclusions:** Sub-view 3 renders `READINESS_PLANNER_UNAVAILABLE_PENDING_V3_C`; Sub-view 4 renders `EXPORT_UNAVAILABLE_PENDING_V3_D` (zero premature readiness or exporter code); zero P2 computational figures; zero new HTTP endpoints.
   - **Acceptance & Gate:** Both embodiments selectable, 4-state machine (`INITIAL`, `VALID`, `INVALID`, `UNAVAILABLE`) verified including `VALID → INVALID` clearing, `<= 1 px` mobile/desktop overflow, offline `file://` verification, Chapter 5 isolation, frozen V2 `PENDING_SCIENTIFIC_ACCEPTANCE` preserved; independent ChatGPT review + owner merge authorization required before `V3-C`.
3. **`V3-C` — Research-Readiness Assessment, Missing-Information Identification, Hypothesis Distinctions & Null-Control Research Planning:**
   - **Deliverables:** Additive readiness (`RR-01`..`RR-06`) & 6-control Null-Control Planner (`NC-VAC`..`NC-ISO`) UI wiring, extended contract & browser tests in `tests/test_v3_planner_contracts.py` & `tests/test_v3_browser_smoke.py`.
   - **Exclusions:** Sub-view 4 MUST STILL remain non-functional `EXPORT_UNAVAILABLE_PENDING_V3_D` placeholder; zero exporter implementation; zero P2 computational outputs; zero construction/HV operational steps.
   - **Acceptance & Gate:** Verbatim V2 §5 `NC-WALL` excerpts & qualification-preserving synthesis verified in DOM, all 6 evidence realms separated, `NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION` invariant; independent ChatGPT review + owner merge authorization required before `V3-D`.
4. **`V3-D` — Deterministic JSON & Markdown Research-Plan Exporters, Canonical Serialization & Cross-Language Parity Verification:**
   - **Deliverables:** `v3_research_plan_export.py`, `explorer/v3_planner_export.js`, Sub-view 4 validated preview & download wiring, `tests/test_v3_research_plan_exports.py`, extended browser invalidation/export-blocking tests in `tests/test_v3_browser_smoke.py`.
   - **Exclusions:** Zero P2 computational diagnostic numbers in previews or exports; zero wall-clock timestamps; zero manufacturing/HV operational guidance.
   - **Acceptance & Gate:** Bit-for-bit Python 3.12 vs. Chromium JS parity on BOTH embodiments (`FIG_21` & `FIGS_4_TO_8`) across `V3-CANON-JSON-1.0` and `V3-CANON-MD-1.0`, substantive Eq. 4 & Eq. 11 disclosures and lossless 6-control fields in both formats, `G-INV-FILTER` invariance, `EXPORT_BLOCKED_INVALID_OR_UNAVAILABLE_STATE` after invalidation; independent ChatGPT review + owner merge authorization required before marking V3 complete.

### 7.2 Required Fail-Closed Future Acceptance Matrix & Proposed Test Identifiers (`V3-VER-01`)

*(Specification only — zero frozen tests modified and zero new test files implemented during `V3-Spec`.)*

| # | Verification Domain | Proposed Test File | Proposed Test Identifier(s) |
| --- | --- | --- | --- |
| 1 | Dual-embodiment positive controls & pinned digest map | `tests/test_v3_planner_contracts.py` | `test_v3a_dual_embodiment_positive_controls_fig21_and_figs4_to_8` |
| 2 | Swapped embodiment ID, wrong digest, wrong `num_blades`, mixed records | `tests/test_v3_planner_contracts.py` | `test_v3a_rejects_swapped_embodiment_wrong_digest_blade_count_and_mixed_records` |
| 3 | Missing, duplicate, extra & reordered parameters + multi-failure precedence | `tests/test_v3_planner_contracts.py` | `test_v3a_rejects_parameter_tampering_and_reports_deterministic_error_precedence` |
| 4 | All 4 omitted parameters incl. nonzero `D_enclosure` surrogate | `tests/test_v3_planner_contracts.py` | `test_v3a_enforces_null_for_all_four_omitted_parameters_and_isolated_surrogate` |
| 5 | Source-ref nominal vs. patent nominal vs. consumed overrides | `tests/test_v3_planner_contracts.py` | `test_v3a_distinguishes_source_ref_patent_nominal_and_override_non_inheritance` |
| 6 | Unauthorized P2 computational fields | `tests/test_v3_planner_contracts.py`, `tests/test_v3_research_plan_exports.py` | `test_v3a_rejects_unauthorized_p2_computational_fields`, `test_v3d_exports_zero_p2_computational_figures` |
| 7 | `V3-CANON-JSON-1.0` edge cases (duplicates, NFC collisions, surrogates, controls, ECMA thresholds, UTF-16 order) | `tests/test_v3_planner_contracts.py`, `tests/test_v3_research_plan_exports.py` | `test_v3a_canon_json_golden_edge_vectors_and_duplicate_surrogate_rejection` |
| 8 | `V3-CANON-MD-1.0` lossless Eq. 4/11, 6-control fields & `NC-WALL` caveats | `tests/test_v3_research_plan_exports.py`, `tests/test_v3_browser_smoke.py` | `test_v3d_markdown_lossless_eq4_eq11_and_all_six_controls_python_js_parity`, `test_v3c_nc_wall_non_unique_inference_and_2d_caveat_parity` |
| 9 | Filtered export invariance & anti-construction/anti-certification policy | `tests/test_v3_research_plan_exports.py` | `test_v3d_filtered_export_digest_invariance_and_anti_construction_policy` |
| 10 | 4-state machine, stale clearing, offline `file://`, accessibility & frozen baselines | `tests/test_v3_browser_smoke.py`, `tests/test_v3_planner_contracts.py` | `test_v3b_four_state_machine_and_valid_to_invalid_synchronous_clear`, `test_v3b_offline_responsive_keyboard_aria_chapter5_isolation`, `test_v3_preserves_frozen_blobs_v2_pending_literal_and_v1_bridge_allowlist` |

### 7.3 Explicit Separation from Subsequent `P3` Research

Track B **P3 (Physical Scalar-Field & Nuclear Hypotheses)** remains strictly outside V3-Spec (`mc_stability.ipynb`, `wave_3d.ipynb`, exotic material wave speeds, and superheavy nuclear stability claims are excluded).

---

## 8. Internal Pre-Submission Remediation Audit Matrix (R3 — Not Self-Closed)

*Disclaimer: Internal pre-submission audit against [Review #6320530124](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6320530124). Does **NOT** self-close independent findings or claim independent ChatGPT acceptance.*

| Finding / Status | Disposition in R2 `#6320530124` | R3 Specification Remediation Location(s) | Current Status |
| --- | --- | --- | --- |
| **`V3S-R2-F1`** (MEDIUM / BLOCKING) | OPEN in R2 | §2.1 (`EMBODIMENT_REGISTRY`, dual filenames/headings, `num_blades`), §2.3 (`source_reference_nominal_si` vs. `patent_nominal_si`, zero optional branches), §2.4 (dual-embodiment 19-row table), §2.5 (closed schemas incl. `num_blades` & `V3PlannerBundle`), §2.6 (`PINNED_V3_PLANNER_PAYLOAD_SHA256_BY_EMBODIMENT`, pinned `exodus_patent_geometry.py` blob `18ae4dc4...`, Stage 0/1/2 non-short-circuiting validation + deterministic precedence), §2.7 (`F1-POS-FIG21`, `F1-POS-FIGS48`, `F1-NEG-01`..`15`). | Remediated in R3; **awaiting independent ChatGPT R3 review (not self-closed).** |
| **`V3S-R2-F2`** (MEDIUM / BLOCKING) | OPEN in R2 | §1.2 (exact 9 `PlannerCategoryRecord` rows), §2.5 (closed nested schemas), §3.2 (substantive Eq. 4 & Eq. 11 `ContestedDerivationObligation` array), §4.2–§4.3 (complete authoritative 6-control & 6-readiness records), §6.1 (`V3-CANON-JSON-1.0` named profile, duplicate raw/NFC keys, lone surrogates, controls, ECMA-262 shortest-roundtrip, UTF-16 order), §6.2 (complete 1-to-1 asset-to-export map), §6.3 (`V3-CANON-MD-1.0` complete field-to-cell mapping incl. Eq. 4/11 & all 13/14 control fields), §6.4–§6.6 (Python==Node verified golden bytes & SHA-256 digests for `G-EDGE-01`..`03`, `G-EMB-FIG21`, `G-EMB-FIGS48`, Markdown golden excerpts, and `G-NEG-*`/`G-INV-FILTER`). | Remediated in R3; **awaiting independent ChatGPT R3 review (not self-closed).** |
| **`V3S-R1-F2` (`NC-WALL`)** | `CLOSED_IN_SCOPED_REVIEW` | §4.1–§4.2: Preserved all scientific qualifications AND corrected attribution by quoting exact verbatim frozen V2 §5 / DOM-gate excerpts separately from qualification-preserving synthesis. | Preserved & refined; **awaiting independent ChatGPT R3 confirmation.** |
| **`V3S-R1-F4`, `V3S-R1-L1`, Owner P2 Exclusion** | `CLOSED_IN_SCOPED_REVIEW` / Satisfied at spec level | §1.3, §1.4, §5.1–§5.2, §7.1: Four-state machine, four-slice architecture (`V3-A`..`V3-D`), historical vision note, and complete exclusion of P2 computational diagnostic figures preserved untouched. | Preserved; **awaiting independent ChatGPT R3 confirmation.** |

---

## 9. Independent Review Acceptance Criteria (V3-Spec R3)

This R3 specification is ready for independent ChatGPT acceptance (`V3-Spec`) when:

1. Independent ChatGPT R3 review verifies that both blocking R2 findings (`V3S-R2-F1` and `V3S-R2-F2`) are fully resolved while preserving all closed R1 findings (`V3S-R1-F2`, `V3S-R1-F4`, `V3S-R1-L1`) and complete exclusion of P2 computational diagnostic figures from V3.
2. All frozen baselines (`electrostatics_baseline.py` `97f65dfa...`, `electrostatics_numerics.py` `a29f1f3a...`, `docs/V1_SOLVER_INTEGRATION_SPEC.md` `3ccf8ae0...`, `docs/V2_FORCE_STORY_SPEC.md` `7d4b66be...`), `exodus_patent_geometry.py` (`18ae4dc4...`), active P2 R18 evidence (`e0058a78...` / `993ca4a6...`), all 8 historical R10–R17 artifacts, `assets/research-progress.svg`, and all `357` existing regression tests remain completely untouched; Track A remains `3/5 (60%)`, Track B `3/5 (60%)`, overall `6/10 (60%)`; `V3-A`/`V3-B`/`V3-C`/`V3-D`, `V4`, `P3`/`P4`, Explorer P2 computational-output integration, and physical construction remain explicitly `NOT AUTHORIZED`.
3. **Required Independent Acceptance Gate:** **`0 HIGH` and `0 MEDIUM/BLOCKING` findings** from independent ChatGPT R3 review before requesting a separate explicit owner merge decision.
