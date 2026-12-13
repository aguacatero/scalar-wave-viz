# V3 Design Specification — Provisional Test-Article & Experiment Planner (Revision R2 — Draft for Independent Re-Review)

- **Status:** **IN PROGRESS — DRAFT R2 SPECIFICATION FOR INDEPENDENT RE-REVIEW (NOT YET INDEPENDENTLY ACCEPTED, NOT IMPLEMENTED, NOT MERGED).**
- **Operating Mode:** `MANUAL-ONLY`
- **Tracking Issue:** [Issue #39](https://github.com/aguacatero/scalar-wave-viz/issues/39) (`V3 — Provisional Test-Article & Experiment Planner`)
- **Draft PR:** [PR #38](https://github.com/aguacatero/scalar-wave-viz/pull/38) (`OPEN / DRAFT / UNMERGED`)
- **Specification Branch:** `docs/v3-test-article-planner-spec`
- **Prior Reviewed SHA & Governing Independent Review Remediated:**
  - R1 SHA `dc36e6b99d593965912e2231cf3b87a10b518ffb` — [ChatGPT Independent V3-Spec R1 Review #6317142618](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6317142618) (archived verbatim in [2026-12-13-V3-SPEC-CHATGPT-R1-REVIEW.md](reviews/2026-12-13-V3-SPEC-CHATGPT-R1-REVIEW.md); `VERDICT: REQUEST CHANGES — V3-Spec only`, `0 HIGH, 4 MEDIUM/BLOCKING [V3S-R1-F1, V3S-R1-F2, V3S-R1-F3, V3S-R1-F4], 1 LOW [V3S-R1-L1]`; GitHub `COMMENT` event treated as transport-only, not native approval or independently authenticated reviewer identity; all 5 findings plus owner R2 scope reconciliation are addressed below and **awaiting independent ChatGPT R2 verification**, not self-closed).
- **Authorization Scope:** **`V3-Spec` Specification Development ONLY.** All four future implementation slices (`V3-A`, `V3-B`, `V3-C`, `V3-D`), `V4`, `P3`/`P4` research, P2 R19, Explorer P2 computational-output integration, physical construction, and high-voltage operational execution remain **NOT AUTHORIZED**.
- **Owner Scope Reconciliation (R2):** By explicit owner direction, **all P2 computational diagnostic figures** (R18 diagnostic force values, solver resolution thresholds, partial uncertainty totals, and computed force-accounting results) are **removed** from proposed V3 planner views, runtime assets, export previews, and research-plan exports. Documentary citations to frozen P2 evidence remain permitted without ingesting computational outputs into the planner. The four-slice V3 implementation architecture (`V3-A`, `V3-B`, `V3-C`, `V3-D`) is restored.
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
  - Merged P2 R18 scoped computational baseline ([PR #11](https://github.com/aguacatero/scalar-wave-viz/pull/11) merged `548065d10b59d75a114df51b85a36cf52554526b`, canonical review [#6265903736](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6265903736); frozen `exodus_patent_geometry.py`; frozen active R18 evidence `docs/evidence/p2_r18_full_article_evidence.json`, canonical payload SHA-256 `e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e`, raw file SHA-256 `993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571`; all 8 historical R10–R17 artifacts preserved byte-for-byte).

**Implementation Gate:** **Do NOT begin any V3 implementation slice (`V3-A`, `V3-B`, `V3-C`, or `V3-D`) until this specification receives independent ChatGPT acceptance (`0 HIGH, 0 MEDIUM/BLOCKING`), owner-authorized merge of PR #38, AND separate explicit owner kickoff authorization for that slice.**

---

## 1. Purpose, Product Vision Alignment & Strict P2 Computational-Output Exclusion

### 1.1 Educational Research-Planning Mission & Four North-Star Questions (`V3-SCOPE-01`)

V0–V2 delivered an interactive 3D Propulsion Explorer with a progressive Iceberg curriculum (`V0`–`V0.2`), validated 1D/2D P0/P1 electrostatic calculations (`V1`), and whole-device momentum ledgers, competing-mechanism comparators, and a 6-control Null-Control Laboratory (`V2`). **V3 — Provisional Test-Article & Experiment Planner** specifies a beginner-friendly, provenance-aware educational research planner extending the existing nonblocking three-panel Explorer architecture.

Every V3 surface MUST directly answer the four north-star product questions from [docs/PROPULSION_EXPLORER_VISION.md](PROPULSION_EXPLORER_VISION.md):

1. **What am I seeing?** Identify every part of the cited Exodus patent electrode embodiment (`FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE` or separately `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`), its exact provenance category (`PATENT_EXPLICIT_VALUE`, `DERIVED_FROM_PATENT`, `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED`, `MODELING_ASSUMPTION`, or `PATENT_OMITTED_UNKNOWN`), SI units, and epistemic classification.
2. **Why does it happen?** Distinguish conventional electrostatic principles (`H0`), the published patent proposition (`H1` paired with mandatory `US11511891B2` Eq. 4 & Eq. 11 contested-derivation proof obligations from [docs/EXODUS_MODEL_CONTRACT.md](EXODUS_MODEL_CONTRACT.md)), and competing ordinary laboratory confounders (`H2-ION`, `H2-WIRE`, `H2-WALL`, `H2-DRIFT`).
3. **What changes it?** Show which physical parameters are actually stated in the patent, which are algebraically derived, which are external estimates or modeling assumptions (and when a model-consumed value overrides a patent nominal), and which four critical physical parameters are omitted entirely by the patent (`r_tip`, `tan_delta`, `D_enclosure`, `wiring_geometry`).
4. **How could we test it?** Present a provenance-aware research-readiness assessment and discriminating 6-control null-control planning matrix (`NC-VAC`, `NC-POL`, `NC-FLIP`, `NC-WALL`, `NC-DUMMY`, `NC-ISO`) explaining required co-controls, uncertainty bounds, and why no single control uniquely identifies a physical mechanism — without generating build blueprints or operational high-voltage procedures.

### 1.2 Coverage of All Nine Product-Vision Planner Categories (`V3-SCOPE-02`)

Per [docs/PROPULSION_EXPLORER_VISION.md](PROPULSION_EXPLORER_VISION.md) (*Preliminary experimental test-article specification*), V3 MUST explicitly represent all **nine** provisional planner categories with source provenance, missing-input disclosures, and non-constructional guardrails:

| # | Vision Category (`category_id`) | Recorded Information in V3 Planner | Primary Linked Ledger Symbols / Controls | Missing-Input & Non-Constructional Boundary |
| --- | --- | --- | --- | --- |
| 1 | `geometry` (**Geometry**) | Patent/figure reference, nominal SI dimensions, derived relations (`S1`, `T`, `M`), explicit tolerance omissions, uncertain/omitted geometry | `P`, `N`, `T1`, `Q`, `S`, `S1`, `T`, `M`, `O`, `W_gnd`, `W_base`, `r_tip` | `r_tip` strictly `null` (`UNKNOWN / OMITTED IN PATENT`); zero machining tolerances or CAD/STEP fabrication drawings. |
| 2 | `electrode_assembly` (**Electrode assembly**) | Conductor role (proximal tips `100a`, distal base `101a`, ground `102a`), blade count (`9` in FIG. 21 vs `1` in FIGS. 4–8), unspecified finish/mounts/connections | `P`, `N`, `T1`, `Q`, `T2`, `W_gnd`, `W_base`, `r_tip` | Copper-tape thickness `T2` flagged `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` (`WHAT-IF PARAMETER`); no assembly sequence or fabrication recipe. |
| 3 | `dielectric` (**Dielectric**) | Cited potting medium ("high voltage epoxy"), external permittivity estimate (`epsilon_r`), omitted loss tangent/leakage/breakdown | `epsilon_r`, `tan_delta` | `tan_delta` strictly `null`; `epsilon_r` flagged `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` (`WHAT-IF PARAMETER`); zero epoxy mixing/potting/curing instructions. |
| 4 | `electrical_input` (**Electrical input**) | Cited nominal DC test potential (`V`), supply capability note, omitted ripple, ramp rate, polarity dwell, leakage current limits | `V`, `wiring_geometry`, `NC-POL` | Patent nominal `+25 kV` is `PUBLISHED HYPOTHESIS` claim, not calibrated test telemetry; zero HV supply hookup or energization procedures. |
| 5 | `environment` (**Environment**) | Air vs. high-vacuum regime distinction, grounded conductive ITO/chamber walls, clearances, ground paths | `U`, `D_enclosure`, `NC-VAC`, `NC-WALL` | `D_enclosure` strictly `null` (`UNKNOWN / OMITTED IN PATENT`); `U` flagged `MODELING_ASSUMPTION`; zero vacuum-chamber fabrication plans. |
| 6 | `instrumentation` (**Instrumentation**) | Required observable types (balance force `µN`, leakage current `µA`, pressure `Torr`/`Pa`, temperature), uncertainty floor requirements, cited peer-reviewed benchmark | `NC-VAC`..`NC-ISO`, Tajmar & Schreiber (2020) `±0.3 mg ≈ ±3 µN` | Peer-reviewed literature benchmarks tagged `EXPERIMENTAL MEASUREMENT`; apparatus-specific calibration remains `PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED`. |
| 7 | `confounders` (**Confounders**) | All four competing ordinary mechanisms (`H2-ION`, `H2-WIRE`, `H2-WALL`, `H2-DRIFT`) mapped to all six null controls (`NC-VAC`..`NC-ISO`) | `H2-ION`, `H2-WIRE`, `H2-WALL`, `H2-DRIFT`, `NC-VAC`..`NC-ISO` | Preserves non-unique inference qualification on every control and verbatim V2 §5 `NC-WALL` caveats (§4.1–§4.2). |
| 8 | `evidence_grade` (**Evidence grade**) | Canonical 5-category Scientific Charter epistemic labels, 5-category P2 parameter provenance taxonomy, and qualitative governance statuses | Charter 5 categories + P2 provenance 5 categories | Distinguishes theoretical models, patent hypotheses, external estimates/assumptions, literature measurements, unknowns, and unexecuted future observations. |
| 9 | `safety` (**Safety**) | Mandatory non-removable high-voltage and experimental-laboratory safety review disclaimer | Global invariant banner + export disclaimer | Explicitly requires independent qualified HV, electrical, mechanical, and institutional safety review; zero safety certification claims. |

### 1.3 Mandatory Owner Direction — Complete Exclusion of P2 Computational Outputs (`V3-SCOPE-03`)

**OWNER DIRECTION (NORMATIVE — ZERO EXCEPTIONS):** **No P2 computational output integration into the Explorer is authorized.**

1. **Strictly Excluded from ALL V3 Surfaces, Runtime Assets, Export Previews, and Exports:**
   - **Zero** P2 R18 solver-generated diagnostic force values (blade, ground, dielectric, outer-wall, virtual-work, or H1 computed Newton/milli-Newton/micro-Newton values).
   - **Zero** P2 numerical resolution thresholds or solver target comparison numbers (including numeric discrimination target fields or computed grid-error diagnostics).
   - **Zero** P2 partial uncertainty totals (neither partial diagnostic RSS nor partial diagnostic linear totals, nor any of the 5 partial diagnostic component breakdowns).
   - **Zero** P2 computed force-accounting residuals, mesh/axial/domain sensitivity swings, or solver grid spacings (`dx`, `dy`, `dz`).
   - These excluded computational figures MUST NOT be transferred into any V3 sub-view, tooltip, expandable `<details>`, hidden DOM attribute, runtime JSON/JS asset, export preview, downloadable JSON/Markdown report, or alternative export field.
2. **Permitted Documentary Citations & Fail-Closed Governance Disclosures (Non-Computational):**
   - V3 MAY cite frozen P2 governance artifacts strictly as **documentary references** (`docs/evidence/p2_r18_full_article_evidence.json` path, canonical payload SHA-256 `e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e`, raw file SHA-256 `993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571`, PR `#11` merge SHA `548065d10b59d75a114df51b85a36cf52554526b`, canonical review `#6265903736`) without ingesting solver computational results.
   - V3 MUST preserve and display the qualitative/fail-closed scientific governance status statements:
     - P2 acceptance is **scoped computational baseline acceptance only** (not experimental validation; ChatGPT review is source/regression review, not independent solver execution).
     - P2 physical resolution status remains **`NOT RESOLVED`**.
     - **`WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`**.
     - Combined uncertainty totals remain **`null`** (`combined_uncertainty_rss_n: null`, `conservative_uncertainty_linear_n: null`).
     - Qualification regime remains **`PRODUCTION_STRICT_REGISTRY_CERTIFICATION`** with **`COVARIANCE_EXCEPTION_ENABLED = False`**.
     - Frozen V2 UI literal **`PENDING_SCIENTIFIC_ACCEPTANCE`** (`value: null`) remains unchanged wherever required by frozen V2 contracts.
     - No physical propulsion validation has been established.
3. **Clean Distinction Between Parameter Provenance and Solver Outputs:**
   - The 19-record patent parameter ledger defined in frozen `exodus_patent_geometry.py::get_patent_parameter_ledger()` records *input geometry, patent citations, algebraic derivations, external estimates, modeling assumptions, and patent omissions* — NOT solver-generated force or uncertainty outputs. V3 projects ONLY this parameter provenance ledger and research-planning metadata, never P2 solver outputs.
   - Frozen P2 code (`exodus_patent_geometry.py`, `exodus_conforming_3d.py`, `exodus_hypothesis_evaluator.py`), active R18 evidence (`docs/evidence/p2_r18_full_article_evidence.json`), and all 8 historical R10–R17 evidence artifacts MUST remain preserved byte-for-byte.

### 1.4 Traceability to Accepted Baselines & Historical Product Vision Note (`V3-SCOPE-04`, `V3S-R1-L1`)

| Accepted Baseline | Governing Reference | Authoritative Anchor on `main@d435789507e7` | Role & Preservation Boundary in V3-Spec |
| --- | --- | --- | --- |
| **P0** | [PR #5](https://github.com/aguacatero/scalar-wave-viz/pull/5) | `electrostatics_baseline.py` blob `97f65dfa25db7730323edd5e52c98b17371fdeaa` | Frozen 1D (`N`) / 2D (`N/m`) conventional electrostatics kernel; untouched by V3. |
| **P1** | [PR #10](https://github.com/aguacatero/scalar-wave-viz/pull/10) | `electrostatics_numerics.py` blob `a29f1f3a55946f33760179677dd3dbeb6a2ebde2` | Frozen 2D force accounting & 3D mathematical scalar-wave checks; untouched by V3. |
| **P2 (R18)** | [PR #11](https://github.com/aguacatero/scalar-wave-viz/pull/11) / [PR #37](https://github.com/aguacatero/scalar-wave-viz/pull/37) | Merge `548065d10b59d75a114df51b85a36cf52554526b`; Review `#6265903736`; `exodus_patent_geometry.py`; `p2_r18_full_article_evidence.json` (`e0058a78...` / `993ca4a6...`) | Source of the frozen 19-record 5-category parameter provenance ledger (`get_patent_parameter_ledger()`) and documentary governance citations; **zero P2 solver computational outputs ingested into V3**; solver code and all R10–R18 evidence untouched. |
| **V0 / V0.1 / V0.2** | PRs `#14`, `#15`, `#18` | Merged on `main` (`3e1be18cf930eaba9b1f325d70fbf323365b7792`) | 3-panel nonblocking Iceberg UI, accessibility, responsive layout, isolated Chapter 5 scalar-wave contrast; preserved without regression. |
| **V1 (A + B1–B3 + Polish)** | PRs `#20`–`#29` | `V1_SOLVER_INTEGRATION_SPEC.md` blob `3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`; merged `8d3f36fc510fabdb0b0724ce9b241733a83657be` | 1D/2D live/offline solver transport, snapshot fidelity gate, V1 bridge dependency allowlist (`run_explorer.py` / V1 adapter import zero P2 modules); preserved without regression. |
| **V2 (Spec + V2-A + V2-B)** | PRs `#31`–`#36` | `V2_FORCE_STORY_SPEC.md` blob `7d4b66be574b937f3750d135f351d3b1e6e3f142`; merged `a0ccbd83ace7e2054619813f58ba513eb6291256` | Frozen V2 UI literal `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`), `H0`/`H1`/`H2` comparators, and 6-control Null-Control Lab (`NC-VAC`..`NC-ISO`) with §5 `NC-WALL` qualifications; preserved without regression. |

**Historical Product Vision Status Note (`V3S-R1-L1`):** [docs/PROPULSION_EXPLORER_VISION.md](PROPULSION_EXPLORER_VISION.md) (line 70) records the dated `2026-12-11` post-P2 closeout snapshot (`Next authorized milestone: NONE`) immediately prior to owner authorization of `V3-Spec`. Current live authorization (`2026-12-12`, synchronized in [README.md](../README.md), [AGENTS.md](../AGENTS.md), [docs/ROADMAP.md](ROADMAP.md), and [Issue #39](https://github.com/aguacatero/scalar-wave-viz/issues/39)) is strictly **`V3-Spec` ONLY**. All four future V3 implementation slices (`V3-A`, `V3-B`, `V3-C`, `V3-D`), `V4`, `P3`/`P4`, Explorer P2 computational-output integration, and physical construction remain **NOT AUTHORIZED**. Frozen V1/V2 specifications and historical records are preserved without retroactive rewrite.

### 1.5 Hard Exclusions & Safety Boundaries (`V3-SCOPE-05`)

V3-Spec and every future V3 implementation slice are **strictly prohibited** from:
1. Claiming, implying, or forecasting net propellantless thrust, anomalous propulsion, electrogravitics, or physical validation (`WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED` is invariant).
2. Generating or publishing physical construction instructions, machining tolerances, epoxy potting/curing recipes, CAD/STL/STEP fabrication drawings, circuit schematics, high-voltage power-supply wiring guides, vendor build-ready BOMs, or operational energization procedures.
3. Claiming or implying high-voltage electrical safety certification, laboratory compliance, or readiness for energized physical experimentation.
4. Importing or asserting P3 physical scalar-field Lagrangians, exotic-material wave-speed responses, or superheavy nuclear stability claims (`wave_3d.ipynb`, `mc_stability.ipynb`).
5. Integrating ANY P2 computational diagnostic figure or force calculation into V3 planner views, runtime assets, export previews, exports, V1/V2 solver panels, or 3D viewport arrows, or altering V2's frozen `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) contract.
6. Modifying the V1 solver bridge dependency boundary (`run_explorer.py`, `v1_worker_bridge.py`, `v1_solver_adapter.py` MUST maintain zero P2 imports) or mixing `1D (N)`, `2D (N/m)`, and `3D (N)` unit domains.

---

## 2. Parameter Provenance Architecture, Unknown-Value Semantics & Projected Asset Integrity (`V3S-R1-F1`, `V3-PRE-F1`, `V3-PRE-F2`)

### 2.1 Five-Category Provenance Taxonomy & Scientific Charter Crosswalk (`V3-PROV-01`)

V3 deterministically ingests and classifies all **five** provenance categories from frozen `exodus_patent_geometry.py::get_patent_parameter_ledger()` (`19` `SourcedParameterRecord` entries, directly reverified on `main@d435789507e77f55c6b3980575f017ab513875bb`), preserving all five canonical [docs/SCIENCE_CHARTER.md](SCIENCE_CHARTER.md) categories and the frozen [docs/V2_FORCE_STORY_SPEC.md](V2_FORCE_STORY_SPEC.md) §2.1 crosswalk without semantic conflation:

| # | P2 `ParameterStatus` Category | Exact Record Count | Mandatory V3 UI Badge | Exact Canonical `charter_categories` (ASCII-Sorted) | Allowed Planner Value Behavior | Mandatory Disclosure |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `PATENT_EXPLICIT_VALUE` | `7` | `PATENT EXPLICIT` | `["PUBLISHED HYPOTHESIS"]` | Displays patent-stated SI value + exact patent citation (Col./FIG.). | Explicitly qualified as a *patent-stated nominal claim*, NOT an independently calibrated tolerance or experimental measurement. |
| 2 | `DERIVED_FROM_PATENT` | `3` | `DERIVED FROM PATENT` | `["PUBLISHED HYPOTHESIS"]` | Displays algebraically derived SI value + exact derivation formula (`S1 = S + P`, `T = S1 + T1`, `M = T1`). | Inherits all upstream patent-claim and idealized-profile assumptions (e.g., untapered rectangular blade assumption for `M = T1`). |
| 3 | `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` | `2` | `EXTERNAL ESTIMATE (WHAT-IF)` | `["WHAT-IF PARAMETER"]` | Displays external engineering estimate SI value + literature/range note (`T2`, `epsilon_r`). | Mandatory `WHAT-IF PARAMETER` badge; explicitly flagged as **not specified in patent text** and unmeasured for any physical test article. |
| 4 | `MODELING_ASSUMPTION` | `3` | `MODELING ASSUMPTION (WHAT-IF)` | `["WHAT-IF PARAMETER"]` | Displays modeling assumption SI value with explicit separation of `patent_nominal_si` vs. `model_consumed_si` (`O`, `U`, `W_base`). | Mandatory `WHAT-IF PARAMETER` badge; explicitly flagged as a computational-domain assumption, NOT a physical apparatus specification. |
| 5 | `PATENT_OMITTED_UNKNOWN` | `4` | `OMITTED / UNKNOWN` | `["UNVERIFIED NUMERICAL OUTPUT", "WHAT-IF PARAMETER"]` | **`planner_value_si: null` STRICTLY ENFORCED.** Rendered strictly as `UNKNOWN / OMITTED IN PATENT`. | **NEVER** displays numeric `0`, `0.0`, or nonzero modeling surrogates (`0.025 m`) as a physical parameter; sets `missing_info_status: "OMITTED_IN_PATENT_UNKNOWN"` and `blocks_physical_specification: true`. |

**Total verified ledger count:** `7 + 3 + 2 + 3 + 4 = 19` records (`V3-PRE-F1`).

### 2.2 Ironclad Unknown-Value & Nominal-vs-Override Semantics (`V3-PROV-02`, `V3-PROV-03`, `V3-PRE-F2`)

Direct source verification of frozen `exodus_patent_geometry.py` (`L306–L346`) confirms four `PATENT_OMITTED_UNKNOWN` entries:
- `r_tip` (`nominal_value_si = 0.0`, `consumed_value_si = 0.0`) — zero placeholder;
- `tan_delta` (`nominal_value_si = 0.0`, `consumed_value_si = 0.0`) — zero placeholder;
- `D_enclosure` (`nominal_value_si = 0.025`, `consumed_value_si = 0.025`) — **nonzero numerical modeling surrogate**;
- `wiring_geometry` (`nominal_value_si = 0.0`, `consumed_value_si = 0.0`) — zero placeholder.

Frozen `exodus_patent_geometry.py` MUST NOT be modified. Instead, the V3 projector and validator MUST enforce two non-negotiable rules:

1. **`V3-PROV-02` (All Four Physical Unknowns Strictly `null`, Independently of Underlying Placeholders):**
   - For every record with `provenance_category === "PATENT_OMITTED_UNKNOWN"` (`r_tip`, `tan_delta`, `D_enclosure`, `wiring_geometry`), the projected `PlannerParameterRecord` MUST set:
     - `planner_value_si: null` (NEVER `0`, `0.0`, or `0.025`)
     - `patent_nominal_si: null` (omitted in patent)
     - `model_consumed_si: null` (never promoted into a physical specification slot)
     - `display_value: "UNKNOWN / OMITTED IN PATENT"`
     - `missing_info_status: "OMITTED_IN_PATENT_UNKNOWN"`
     - `blocks_physical_specification: true`
   - Where the frozen source carries a numerical modeling surrogate (specifically `D_enclosure` = `0.025 m` default enclosure margin in `exodus_patent_geometry.py`), V3 MUST store that fact exclusively in the separate, explicitly non-physical field `modeling_surrogate_disclosure`:
     ```json
     {
       "note": "Frozen exodus_patent_geometry.py assigns a 0.025 m default enclosure margin surrogate solely for domain construction; exact physical ITO-lined box dimensions and stand clearances are omitted in US11511891B2.",
       "surrogate_scope": "NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC",
       "surrogate_value_si": 0.025,
       "units": "m"
     }
     ```
   - For the three zero-placeholder unknowns (`r_tip`, `tan_delta`, `wiring_geometry`), `modeling_surrogate_disclosure` MUST be `null` (or if documenting zero-radius rectangular grid idealization on `r_tip`, strictly `surrogate_value_si: null` with non-numeric `note` only — never presenting `0` as a physical fillet radius, zero loss tangent, or zero wire length).
2. **`V3-PROV-03` (Strict Nominal vs. Model-Consumed / Override Separation & Epistemic Non-Inheritance):**
   - Every non-omitted `PlannerParameterRecord` MUST explicitly record `patent_nominal_si`, `model_consumed_si`, `is_override_from_nominal` (`boolean`), and `override_context` (`{ embodiment_id, nominal_reference_si, consumed_value_si, override_reason } | null`).
   - In `FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE`, `W_base` differs between the single-stage schematic nominal (`0.03 m`, `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`) and the 9-blade span (`0.05715 m`, `9 × 0.25 in`), so `is_override_from_nominal: true` and `override_context` MUST preserve both `0.03` and `0.05715` explicitly.
   - In `FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC`, `epsilon_r` differs between the FIG. 21 epoxy nominal (`3.8`) and the vacuum schematic value (`1.0`), so `is_override_from_nominal: true` and `override_context` MUST preserve both `3.8` and `1.0` explicitly.
   - **Epistemic Non-Inheritance Invariant:** Any parameter whose `model_consumed_si` overrides a patent nominal (whether embodiment-level or any future exploratory override) MUST NEVER silently inherit `PATENT_EXPLICIT_VALUE` or `EXPERIMENTAL MEASUREMENT` epistemic status; its `charter_categories` MUST include `"WHAT-IF PARAMETER"`, and the validator MUST reject any record where `is_override_from_nominal === true` while `provenance_category === "PATENT_EXPLICIT_VALUE"` without explicit override reclassification (`WHAT-IF PARAMETER`).
3. **`V3-PROV-03B` (Strict Embodiment Segregation — Zero Embodiment Mixing):**
   - `V3PlannerAsset` MUST declare exactly one `embodiment_id` from the closed enum `"FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE" | "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"` (default planner embodiment: `"FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"`, `num_blades: 9`).
   - Validators MUST reject any asset or export mixing parameters across embodiments (e.g., `embodiment_id === "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"` paired with `W_base = 0.03` or `epsilon_r = 1.0`, or `embodiment_id === "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC"` paired with `W_base = 0.05715` or `epsilon_r = 3.8`).

### 2.3 Complete 19-Parameter Authoritative Ledger (`FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE`, Canonical Order) (`V3-PROV-04`)

Directly verified against frozen `exodus_patent_geometry.py::get_patent_parameter_ledger(ExodusPatentParameters.fig_21_nine_blade_article())`. The canonical array order of `parameters` in BOTH `V3PlannerAsset` and `V3ResearchPlanExport` is **strictly fixed** to rows `1` through `19` below (zero omissions, zero duplicates, zero extra entries, zero reordering):

| # | Symbol | Parameter Name | SI Units | `provenance_category` | `patent_nominal_si` | `model_consumed_si` | `planner_value_si` | `missing_info_status` | Patent / Source Reference & Known Limitations |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `V` | Applied voltage difference Delta_V | `V` | `PATENT_EXPLICIT_VALUE` | `25000` | `25000` | `25000` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | Col. 14 / FIGS. 21-22 (+25 kV test; supply up to +40 kVDC). Ripple, ramp rate, polarity dwell, and leakage limit unspecified. |
| 2 | `P` | Blade height (distal base to proximal tip 100a) | `m` | `PATENT_EXPLICIT_VALUE` | `0.00635` | `0.00635` | `0.00635` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | FIG. 5 / FIG. 21 (0.25 in). Manufacturing tolerance and taper profile unspecified. |
| 3 | `N` | Blade pitch / inter-blade spacing | `m` | `PATENT_EXPLICIT_VALUE` | `0.00635` | `0.00635` | `0.00635` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | FIG. 5 / FIG. 21 (0.25 in spacing). Multi-blade alignment tolerance unspecified. |
| 4 | `T1` | Blade thickness / first electrode thickness | `m` | `PATENT_EXPLICIT_VALUE` | `0.00127` | `0.00127` | `0.00127` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | FIG. 5 / FIG. 21 (0.05 in thick blades 100). Alloy, surface finish, and edge burrs unspecified. |
| 5 | `Q` | Blade length along z (extrusion dimension Lz) | `m` | `PATENT_EXPLICIT_VALUE` | `0.1016` | `0.1016` | `0.1016` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | FIG. 5 / FIG. 21 (4.0 in length). End-cap geometry unspecified. |
| 6 | `S` | Inter-electrode gap (proximal 100a to ground 102a) | `m` | `PATENT_EXPLICIT_VALUE` | `0.00635` | `0.00635` | `0.00635` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | FIG. 5 / FIG. 21 (0.25 in gap). Thermal expansion and potting shrinkage tolerance unspecified. |
| 7 | `S1` | Distal separation distance (distal base front to 102a) | `m` | `DERIVED_FROM_PATENT` | `0.0127` | `0.0127` | `0.0127` | `DERIVED_FROM_PATENT_NOMINALS` | FIGS. 2, 3, 5, 21 (Derived S1 = S + P = 0.50 in). Inherits S and P tolerance omissions. |
| 8 | `T` | Total electrode assembly core depth along x | `m` | `DERIVED_FROM_PATENT` | `0.01397` | `0.01397` | `0.01397` | `DERIVED_FROM_PATENT_NOMINALS` | FIGS. 2, 3, 5 (Derived T = S1 + T1 = 0.55 in). Excludes outer potting and housing. |
| 9 | `T2` | Second electrode (ground plane) thickness | `m` | `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` | `null` | `0.00025` | `0.00025` | `UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE` | FIG. 21 (copper tape; thickness omitted in patent). External engineering estimate 0.25 mm (WHAT-IF PARAMETER). |
| 10 | `M` | Width of proximal electrode tip 100a | `m` | `DERIVED_FROM_PATENT` | `0.00127` | `0.00127` | `0.00127` | `DERIVED_ASSUMES_UNTAPERED_PROFILE` | FIGS. 2, 3, 5 (Derived M = T1 for rectangular blade). Assumes untapered profile; tip fillet r_tip omitted. |
| 11 | `O` | Lateral electrode offset / overlap | `m` | `MODELING_ASSUMPTION` | `null` | `0` | `0` | `MODELING_ASSUMPTION_UNBOUNDED` | FIGS. 2, 3, 5 (Symbol O). Centered baseline O = 0 m assumed (WHAT-IF PARAMETER); alignment tolerance unbounded. Distinct from W_gnd. |
| 12 | `W_gnd` | Ground plane (second electrode 102a) lateral width | `m` | `PATENT_EXPLICIT_VALUE` | `0.0508` | `0.0508` | `0.0508` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | Col. 14 / FIG. 21 (2.0 in wide copper tape, tested up to 3.0 in). Distinct from offset O; edge wrap unspecified. |
| 13 | `U` | Dielectric extent / enclosure clearance margin | `m` | `MODELING_ASSUMPTION` | `null` | `0.025` | `0.025` | `MODELING_ASSUMPTION_UNBOUNDED` | FIGS. 2, 3, 5, 21 (Symbol U margin). Modeled default 0.025 m clearance in exodus_patent_geometry.py (WHAT-IF PARAMETER); physical enclosure dimensions omitted in patent. |
| 14 | `W_base` | Base plate lateral width (distal electrode 101a width) | `m` | `MODELING_ASSUMPTION` | `null` | `0.05715` | `0.05715` | `MODELING_ASSUMPTION_UNBOUNDED` | FIGS. 4-8 / FIG. 21. Single-stage schematic default 0.03 m vs. 9-blade FIG. 21 span 0.05715 m (`is_override_from_nominal: true`; WHAT-IF PARAMETER). |
| 15 | `epsilon_r` | Dielectric material relative permittivity | `dimensionless` | `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` | `null` | `3.8` | `3.8` | `UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE` | Col. 14 / FIG. 21 ("high voltage epoxy dielectric"; permittivity omitted in patent). Generic potting epoxy estimate 3.5–4.5 (WHAT-IF PARAMETER; 1.0 in vacuum schematic). |
| 16 | `r_tip` | Blade tip edge fillet radius | `m` | `PATENT_OMITTED_UNKNOWN` | `null` | `null` | **`null`** | `OMITTED_IN_PATENT_UNKNOWN` | Omitted in patent text. Controls local peak field enhancement and corona onset (`H2-ION`); `blocks_physical_specification: true`. |
| 17 | `tan_delta` | Dielectric loss tangent / bulk DC leakage conductivity | `dimensionless` | `PATENT_OMITTED_UNKNOWN` | `null` | `null` | **`null`** | `OMITTED_IN_PATENT_UNKNOWN` | Omitted in patent text. Controls space-charge trapping, polarization hysteresis (`NC-POL`), and Joule heating (`H2-DRIFT` / `NC-DUMMY`); `blocks_physical_specification: true`. |
| 18 | `D_enclosure` | ITO-lined box dimensions and pendulum stand clearances | `m` | `PATENT_OMITTED_UNKNOWN` | `null` | `null` | **`null`** | `OMITTED_IN_PATENT_UNKNOWN` | FIG. 21 ("transparent box lined with ITO-coated PET film that was grounded"). Exact box geometry/clearances omitted (`modeling_surrogate_disclosure.surrogate_value_si = 0.025` strictly separated as non-physical); controls `H2-WALL`; `blocks_physical_specification: true`. |
| 19 | `wiring_geometry` | High voltage lead wire routing and feedthroughs | `m` | `PATENT_OMITTED_UNKNOWN` | `null` | `null` | **`null`** | `OMITTED_IN_PATENT_UNKNOWN` | FIG. 21 ("wire carrying V+ was connected... through the back"). Gauge, stiffness, insulation, and routing omitted; controls `H2-WIRE` / `NC-ISO`; `blocks_physical_specification: true`. |

*(Notice: canonical row order `1..19` matches the exact declaration order of `get_patent_parameter_ledger()` in frozen `exodus_patent_geometry.py`, preserving exact 1-to-1 structural traceability without reordering.)*

### 2.4 Strict Typed `PlannerParameterRecord` Schema (`V3-PROV-05`)

```ts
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

interface ModelingSurrogateDisclosure {
  note: string;
  surrogate_scope: "NUMERICAL_MODELING_SURROGATE_ONLY_NOT_PHYSICAL_SPEC";
  surrogate_value_si: number | null;
  units: string;
}

interface OverrideContext {
  consumed_value_si: number;
  embodiment_id: "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE" | "FIGS_4_TO_8_SINGLE_STAGE_SCHEMATIC";
  nominal_reference_si: number;
  override_reason: string;
}

interface PlannerParameterRecord {
  blocks_physical_specification: boolean;
  charter_categories: CharterCategory[];        // ASCII-sorted, unique, exact per §2.1
  display_value: string;                        // MUST be "UNKNOWN / OMITTED IN PATENT" iff planner_value_si === null
  is_override_from_nominal: boolean;            // true iff model_consumed_si overrides nominal_reference_si
  known_limitations: string;
  missing_info_status: MissingInfoStatus;
  model_consumed_si: number | null;             // Strictly null for PATENT_OMITTED_UNKNOWN
  modeling_surrogate_disclosure: ModelingSurrogateDisclosure | null; // Non-null on D_enclosure (0.025 m surrogate)
  name: string;
  override_context: OverrideContext | null;     // Non-null iff is_override_from_nominal === true
  patent_nominal_si: number | null;             // Non-null ONLY on PATENT_EXPLICIT_VALUE & DERIVED_FROM_PATENT
  planner_categories: PlannerCategoryId[];      // ASCII-sorted non-empty subset of the 9 vision categories
  planner_value_si: number | null;              // Strictly null iff provenance_category === "PATENT_OMITTED_UNKNOWN"
  provenance_category: P2ProvenanceCategory;
  source_citation: string;
  symbol: string;
  units: string;
}
```

### 2.5 Normative Fail-Closed Projected Asset Integrity Contract (`V3-PROV-06`, `V3S-R1-F1` Remediated)

**Core Rule:** Copying source SHA-256 hash strings into a projected asset MUST NEVER independently establish projection integrity. Before ANY rendering (`V3-B`/`V3-C`) or export (`V3-D`), the read-only runtime validator (`explorer/v3_planner_validator.js` + Python parity module `v3_planner_validator.py` in future Slice `V3-A`) MUST enforce **all eight** normative predicates fail-closed:

1. **Strict Closed Schema & Finite-Number Check:** Exact `schema_version === "v3.0"`, `asset_kind === "V3_PLANNER_CANONICAL_ASSET"`, exact top-level and nested key sets (`additionalProperties: false` — zero extra or missing keys), valid `embodiment_id` enum, zero `NaN`/`±Infinity`, zero booleans in numeric slots.
2. **Recursive Forbidden P2 Computational-Output Deny-List:** Recursively inspect EVERY object key at EVERY nesting depth and reject fail-closed (`UNAUTHORIZED_P2_COMPUTATIONAL_FIELD`) if any unauthorized P2 solver output key appears — including (non-exhaustive minimum deny-list): `partial_diagnostic_rss_n`, `partial_diagnostic_linear_n`, `partial_diagnostic_components_n`, `partial_diagnostic_rss_display`, `partial_diagnostic_linear_display`, `partial_budget_status`, `physical_discrimination_target_n`, `blade_force_n`, `ground_force_n`, `dielectric_force_n`, `wall_reaction_n`, `h1_force_n`, `solver_residual_n`, `mesh_discretization_n`, `domain_clearance_n`, `axial_grid_sensitivity_estimate_n`, `discrete_momentum_closure_n`, `solver_linear_algebra_n`, or any nested `force_budget` / `convergence_metrics` / `p2_solver_results` block.
3. **Independently Pinned Projection Digest (Trust Root):** Recompute the lowercase 64-hex SHA-256 of the canonical preimage bytes (§6.2, omitting top-level `projection_payload_sha256`) using a synchronous pure-JS SHA-256 (offline `file://`-compatible, zero `crypto.subtle` dependency) in JS and `hashlib.sha256` in Python. Verify exact equality against **BOTH**:
   - `asset.projection_payload_sha256`, AND
   - the **independently pinned trusted digest constant** (`PINNED_V3_PLANNER_PAYLOAD_SHA256`) compiled directly into the read-only validator module (`explorer/v3_planner_validator.js` and `v3_planner_validator.py`) — separate from the untrusted JSON data file — and verified in CI by `scripts/generate_v3_planner_data.py --check-committed`.
4. **Source Provenance Anchor Verification:** Exact match on `source_provenance.repository === "aguacatero/scalar-wave-viz"`, 40-hex lowercase `source_commit_sha`, `patent_geometry_source_path === "exodus_patent_geometry.py"`, exact pinned `exodus_patent_geometry.py` Git blob SHA-1, documentary P2 R18 citation hashes (`e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e` and `993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571`) with `computational_outputs_ingested === false`, and all 4 frozen Git blob SHA-1s (`97f65dfa...`, `a29f1f3a...`, `3ccf8ae0...`, `7d4b66be...`).
5. **Authoritative 19-Record Parameter Table & Category-Count Verification:** Exact length `19`, zero duplicate/missing/extra symbols, exact canonical order `1..19` (§2.3), exact category counts (`7/3/2/3/4`), exact per-symbol equality against the authoritative expected table for `symbol`, `provenance_category`, `units`, `patent_nominal_si`, `model_consumed_si`, `planner_value_si`, `display_value`, `is_override_from_nominal`, `override_context`, `modeling_surrogate_disclosure`, `charter_categories`, `missing_info_status`, `blocks_physical_specification`, `source_citation`, and `embodiment_id` consistency. Specifically verify all 4 `PATENT_OMITTED_UNKNOWN` symbols have `planner_value_si === null`, `patent_nominal_si === null`, `model_consumed_si === null`, and `display_value === "UNKNOWN / OMITTED IN PATENT"`.
6. **Authoritative Governance & Uncertainty Status Verification:** Exact match on qualitative/fail-closed governance disclosures (§3.1) — verifying `p2_computational_resolution_code === "NOT_RESOLVED"`, `whole_body_thrust_code === "NOT_MEASURED_NOT_ESTABLISHED"`, `combined_uncertainty_rss_n === null`, `conservative_uncertainty_linear_n === null`, `qualification_mode === "PRODUCTION_STRICT_REGISTRY_CERTIFICATION"`, `covariance_exception_enabled === false`, `v2_ui_3d_exodus_literal_preserved === "PENDING_SCIENTIFIC_ACCEPTANCE"`, `explorer_p2_computational_integration_status === "NOT_AUTHORIZED"`, and `physical_propulsion_validation_established === false`.
7. **Authoritative 6-Control Linkage & `NC-WALL` Qualification Verification:** Exact length `6`, exact canonical order (`NC-VAC, NC-POL, NC-FLIP, NC-WALL, NC-DUMMY, NC-ISO`), exact per-control `primary_confounders`, `linked_missing_parameters`, `required_co_controls` (ASCII-sorted, unique), non-empty `non_unique_inference_qualification` and `uncertainty_requirement` on all 6 controls, and exact non-null `case_specific_2d_model_caveat` on `NC-WALL` (`null` on the other 5) preserving verbatim V2 §5 phrases (§4.1–§4.2).
8. **Mandatory 9-Category Coverage, Epistemic Crosswalk & Safety Disclaimer Check:** Exact 9 `planner_categories` records (`geometry`..`safety`), exact 5-element sorted `charter_categories`, `eq4_eq11_proof_obligations_preserved === true`, and exact verbatim `mandatory_safety_and_non_construction_disclaimer`.

**Mandatory Negative Acceptance Fixtures for `V3S-R1-F1` (Future Slice `V3-A`):**

| Fixture ID | Tampered / Adversarial Input (Keeping Copied Source Hashes Unchanged Where Applicable) | Required Validator Outcome & Failure Code |
| --- | --- | --- |
| `F1-NEG-01` | Alter `V` `planner_value_si` (`25000 → 30000`) while keeping 19 records and copied source hashes unchanged | Reject fail-closed (`PROJECTION_DIGEST_MISMATCH` / `PARAMETER_TABLE_TAMPERED`) |
| `F1-NEG-02` | Reclassify `r_tip` from `PATENT_OMITTED_UNKNOWN` (`null`) to `MODELING_ASSUMPTION` with numeric `0` | Reject fail-closed (`UNKNOWN_PARAMETER_COERCED` / `PARAMETER_TABLE_TAMPERED`) |
| `F1-NEG-03` | Coerce `D_enclosure` `planner_value_si` to its nonzero modeling surrogate `0.025` instead of `null` | Reject fail-closed (`UNKNOWN_PARAMETER_COERCED`) |
| `F1-NEG-04` | Alter units on `S` (`"m"` → `"mm"`) or substitute `source_citation` on `W_gnd` | Reject fail-closed (`PARAMETER_TABLE_TAMPERED`) |
| `F1-NEG-05` | Duplicate `V` (19 or 20 records), omit `wiring_geometry` (18 records), or append an extra 20th symbol | Reject fail-closed (`PARAMETER_SET_CARDINALITY_OR_IDENTITY_INVALID`) |
| `F1-NEG-06` | Swap `primary_confounders` or `linked_missing_parameters` between `NC-VAC` and `NC-WALL` | Reject fail-closed (`NULL_CONTROL_LINKAGE_TAMPERED`) |
| `F1-NEG-07` | Tamper `V` AND recompute `asset.projection_payload_sha256` to match tampered bytes (leaving pinned validator digest unchanged) | Reject fail-closed (`PROJECTION_DIGEST_MISMATCH`) |
| `F1-NEG-08` | Mix embodiments (`embodiment_id: "FIG_21_NINE_BLADE_EPOXY_TEST_ARTICLE"` with `W_base = 0.03` or `epsilon_r = 1.0`) | Reject fail-closed (`EMBODIMENT_MISMATCH`) |
| `F1-NEG-09` | Override `V` (`is_override_from_nominal: true`) while leaving `provenance_category: "PATENT_EXPLICIT_VALUE"` without `WHAT-IF PARAMETER` | Reject fail-closed (`OVERRIDE_EPISTEMIC_INHERITANCE_VIOLATION`) |
| `F1-NEG-10` | Inject unauthorized P2 computational field (`partial_diagnostic_rss_n`, `partial_diagnostic_linear_n`, `blade_force_n`, `physical_discrimination_target_n`, etc.) at any nesting level | Reject fail-closed (`UNAUTHORIZED_P2_COMPUTATIONAL_FIELD`) |
| `F1-NEG-11` | Coerce `combined_uncertainty_rss_n` or `conservative_uncertainty_linear_n` from `null` to `0` or change `p2_computational_resolution_code` to `"RESOLVED"` | Reject fail-closed (`GOVERNANCE_DISCLOSURE_TAMPERED`) |
| `F1-NEG-12` | Truncate or alter `mandatory_safety_and_non_construction_disclaimer` or remove `V2` `PENDING_SCIENTIFIC_ACCEPTANCE` preservation flag | Reject fail-closed (`MANDATORY_DISCLAIMER_OR_EPISTEMIC_TAMPERED`) |

*(Specification only — zero validators or projectors are implemented during `V3-Spec`.)*

---

## 3. Scientific Governance Disclosures, Missing-Input Impact & Contested-Derivation Boundaries

### 3.1 Authoritative Governance & Uncertainty Status Block (Zero P2 Computational Outputs) (`V3-UNC-01`)

V3 surfaces ONLY fail-closed governance status codes, `null` combined-uncertainty markers, and documentary citations — **zero** P2 solver force values, numerical resolution thresholds, or partial diagnostic totals:

| Governance Field | Exact Machine Code / Value | Mandatory Display Form (`VALID` State) | Scientific Meaning |
| --- | --- | --- | --- |
| P2 computational resolution status | `p2_computational_resolution_code: "NOT_RESOLVED"` | **`P2 Computational Resolution: NOT RESOLVED`** | Scoped P2 computational baseline remains unresolved; no physical discrimination is claimed. |
| Whole-body propellantless thrust | `whole_body_thrust_code: "NOT_MEASURED_NOT_ESTABLISHED"` | **`WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`** | Neither P2 computational acceptance nor V3 planning establishes or measures physical thrust. |
| Combined RSS uncertainty | `combined_uncertainty_rss_n: null` | **`Combined RSS Uncertainty: null (Unqualified)`** | Fail-closed `null`; MUST NEVER be coerced to `0` or replaced by any partial diagnostic figure. |
| Conservative linear uncertainty | `conservative_uncertainty_linear_n: null` | **`Conservative Linear Uncertainty: null (Unqualified)`** | Fail-closed `null`; MUST NEVER be coerced to `0` or replaced by any partial diagnostic figure. |
| Qualification mode | `qualification_mode: "PRODUCTION_STRICT_REGISTRY_CERTIFICATION"` | **`PRODUCTION_STRICT_REGISTRY_CERTIFICATION`** | Fail-closed production qualification registry preserved untouched. |
| Covariance exception | `covariance_exception_enabled: false` | **`COVARIANCE_EXCEPTION_ENABLED = False`** | No unverified covariance reduction permitted. |
| Frozen V2 3D Exodus UI status | `v2_ui_3d_exodus_literal_preserved: "PENDING_SCIENTIFIC_ACCEPTANCE"` | **`V2 UI Contract Preserved: PENDING_SCIENTIFIC_ACCEPTANCE`** | Frozen V2 UI literal remains untouched; Explorer P2 quantitative integration is **NOT AUTHORIZED**. |
| Explorer P2 computational integration | `explorer_p2_computational_integration_status: "NOT_AUTHORIZED"` | **`Explorer P2 Computational Output Integration: NOT AUTHORIZED`** | Explicit owner prohibition against surfacing P2 computational outputs in the Explorer. |
| Physical propulsion validation | `physical_propulsion_validation_established: false` | **`No Physical Propulsion Validation Established`** | Computational acceptance and patent grants are not experimental validation. |
| Documentary P2 citation only | `computational_outputs_ingested: false` | **`Documentary Citation Only (P2 R18 Evidence Frozen; Solver Outputs Excluded)`** | Links frozen evidence SHA-256 digests and Review `#6265903736` without importing solver numbers. |

### 3.2 Qualitative Physical Impact of the Four Omitted Parameters (`V3-UNC-02`)

V3 explains why the four `PATENT_OMITTED_UNKNOWN` parameters block closing a physical test-article prediction strictly in qualitative physical terms (zero construction recipes, zero P2 numeric solver diagnostics):

| Omitted Symbol (`PATENT_OMITTED_UNKNOWN`) | Physical Mechanism & Confounder Linkage | Non-Constructional Research Question Required Before Physical Testing |
| --- | --- | --- |
| **`r_tip`** (`planner_value_si: null`) | Tip curvature governs local field enhancement, partial-discharge / corona inception (`H2-ION`), and edge Maxwell stress concentration. | What metrology-characterized tip geometry is required to bound corona onset below measurable leakage thresholds? |
| **`tan_delta`** (`planner_value_si: null`) | Dielectric loss tangent and bulk/surface conductivity govern space-charge trapping, polarization hysteresis (`NC-POL`), leakage current, and Joule heating (`H2-DRIFT` / `NC-DUMMY`). | What independently measured dielectric characterization (permittivity, loss tangent, bulk/surface resistivity) is needed to bound thermal and charge-retention artifacts? |
| **`D_enclosure`** (`planner_value_si: null`; non-physical `0.025 m` surrogate strictly segregated) | Grounded conductive box geometry and stand clearances govern Boundary A ↔ B capacitive image-charge coupling (`H2-WALL`, `NC-WALL`). | What calibrated chamber clearance and shielding geometry reduces Boundary B image coupling below balance resolution uncertainty? |
| **`wiring_geometry`** (`planner_value_si: null`) | External high-voltage lead gauge, insulation, routing, and feedthroughs crossing Boundary A introduce geomagnetic Lorentz force (`H2-WIRE`), electrostatic pull, and cable stiffness hysteresis (`NC-ISO`). | Can wireless/self-contained isolation (`NC-ISO`) or calibrated feedthrough nulling bound cable artifacts below balance uncertainty? |

### 3.3 Mandatory Contested-Derivation Proof Obligations & Frozen V2 Segregation (`V3-UNC-03`)

1. **US11511891B2 Eq. (4) & Eq. (11) Proof Obligations ([docs/EXODUS_MODEL_CONTRACT.md](EXODUS_MODEL_CONTRACT.md)):** Every `H1` reference in V3 MUST pair with both contested-derivation audit notes:
   - **Eq. (4):** Stationary action ($\delta \int L\,dt = 0$) does not establish pointwise spatial energy invariance $d(U_t) = 0$ across configuration displacements and omits power-supply electrical work ($dW = V\,dQ$) and structural reaction forces (`CONTESTED_DERIVATION_PROOF_OBLIGATION`).
   - **Eq. (11):** $F = \varepsilon_0 (E_2^2 A_2 - E_1^2 A_1)$ omits the standard Maxwell stress factor of $1/2$ and evaluates only two opposed faces while omitting lateral/rear surfaces, feedthroughs, solid dielectric polarization stress, structural mount reactions, and return flux to external grounded boundaries (`PUBLISHED_HYPOTHESIS`).
2. **Frozen V2 & V1 Segregation:** V3 MUST NOT modify `explorer/v2_force_story_data.js`, `explorer/v2_force_story_ui.js`, `v2_comparators.py`, `v1_solver_adapter.py`, `v1_worker_bridge.py`, `run_explorer.py`, or `explorer/v1_reference_snapshots.js`/`.json`. Frozen V2 retains `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) for 3D Exodus whole-device force.

---

## 4. Discriminating Null-Control Research Planning & Research Readiness (`V3S-R1-F2` Remediated)

### 4.1 Verbatim Preservation of Frozen V2 §5 `NC-WALL` Qualification & Six-Control Taxonomy (`V3-NC-01`)

V3 preserves the complete accepted six-control taxonomy from frozen [docs/V2_FORCE_STORY_SPEC.md](V2_FORCE_STORY_SPEC.md) §5 (`NC-VAC`, `NC-POL`, `NC-FLIP`, `NC-WALL`, `NC-DUMMY`, `NC-ISO`) and all four competing ordinary confounder categories (`H2-ION` strictly gated to `ATMOSPHERIC_COLLISIONAL_AIR_ONLY`, never vacuum-extrapolated via $\mu \propto 1/P$; `H2-WIRE`; `H2-WALL`; `H2-DRIFT`) plus `H0` / `H1` / `H2` hypothesis distinctions.

**Non-Unique Inference Principle (`V3S-R1-F2`):** **No single null control by itself uniquely identifies or rules out every competing physical mechanism or validates `H1`.** Every control record across `V3PlannerAsset`, V3 UI, JSON exports, Markdown exports, and future acceptance tests MUST carry:
1. `non_unique_inference_qualification` (explicitly stating why the manipulation is *consistent with* or *necessary for* a mechanism, never uniquely diagnostic in isolation);
2. `required_co_controls` (exact ASCII-sorted list of companion controls required to close alternative confounding pathways);
3. `uncertainty_requirement` (requiring any inferred signal or difference to exceed full combined experimental measurement uncertainty `± sigma_F`); and
4. For **`NC-WALL`**, explicit `case_specific_2d_model_caveat` restoring the exact accepted frozen V2 §5 and V2 DOM-gate (`explorer/v2_force_story_data.js` L2157–2168; `tests/test_v2_force_story_contracts.py` L1501–1505; `tests/test_v2_browser_smoke.py` L1144, L1709–1711) wording:
   - *"A measured reduction in µN balance force as grounded chamber walls move farther away — after controlling radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and cable routing and exceeding combined measurement uncertainty ± sigma_F — is consistent with, not uniquely diagnostic of, Boundary A <-> B capacitive image-charge coupling; combine with NC-DUMMY and NC-ISO and full uncertainty propagation before attributing the mechanism."*
   - *"Any modeled 2D N/m wall-clearance trend (including the separate accepted P1/V2 2D asymmetric_hv_80mm_bench n = 101 benchmark) is a case-specific 2D numerical trend, NOT a universal monotonicity theorem across arbitrary 3D geometries, does NOT establish universal monotonicity, and is NEVER equated with 3D µN balance measurements."*

### 4.2 Complete Six-Control Traceability Matrix (Canonical Order) (`V3-NC-02`)

Canonical array order of `null_control_requirements` is **strictly fixed** to `1..6` below (zero omissions, zero duplicates, zero reordering):

| # | Control ID | Primary Confounders (ASCII-Sorted) | Linked Missing Params (ASCII-Sorted) | Observable & SI Units | Non-Unique Inference Qualification & Alternative Confounders (`V3S-R1-F2`) | Required Co-Controls & Uncertainty Requirement |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **`NC-VAC`** | `["H2-DRIFT", "H2-ION"]` | `["r_tip", "tan_delta"]` | Balance force `F_x(P) ± sigma_F` (`µN`), leakage current `I(P)` (`µA`), pressure `P` (`Torr` / `Pa`) | Signal collapse from `760 Torr` to `< 10^-5 Torr` is **consistent with, not uniquely diagnostic of**, atmospheric ion wind (`H2-ION`) and gas convection; persistence in high vacuum does **not** eliminate chamber image charges (`H2-WALL`), HV cable forces (`H2-WIRE`), thermal radiation recoil, or transient outgassing bursts (`H2-DRIFT`). | Co-controls: `["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-WALL"]`. Residual signal must exceed combined measurement uncertainty `± sigma_F` after outgassing stabilization. |
| 2 | **`NC-POL`** | `["H2-DRIFT", "H2-ION", "H2-WIRE"]` | `["r_tip", "tan_delta"]` | Polarity asymmetry `Delta_F = F(+V) - F(-V) ± sigma_DeltaF` (`µN`), `0 V` null, `F(V)` vs `V^2` fit | Polarity-odd shifts are **consistent with, not uniquely diagnostic of**, asymmetric corona onset (`H2-ION`), DC wire Lorentz force (`H2-WIRE`), or trapped dielectric charge (`H2-DRIFT`); polarity-even scaling (`F ~ V^2`) is shared by conventional `H0` wall/lead attraction and `H1`, so evenness alone is **never uniquely diagnostic** of `H1`. | Co-controls: `["NC-DUMMY", "NC-ISO", "NC-VAC", "NC-WALL"]`. Requires matched `|+V| = |-V|` supply stability, full dielectric discharge rest periods, and significance above combined uncertainty `± sigma_DeltaF`. |
| 3 | **`NC-FLIP`** | `["H2-DRIFT", "H2-WALL"]` | `["D_enclosure", "wiring_geometry"]` | Lab-frame force `F_lab(0°)` vs `F_lab(180°) ± sigma_F` (`µN`) | Clean sign inversion `F_lab(180°) = -F_lab(0°)` is a **necessary** (not sufficient) condition for a device-fixed force; off-center wall asymmetry (`H2-WALL`), device-attached cable stiffness (`H2-WIRE`), or directional thermal outgassing (`H2-DRIFT`) can rotate partially or fully with the test article, so `NC-FLIP` alone is **not uniquely diagnostic**. | Co-controls: `["NC-DUMMY", "NC-ISO", "NC-VAC", "NC-WALL"]`. Requires identical center-of-mass, cable routing, and wall clearances before and after 180° flip, evaluated against combined uncertainty `± sigma_F`. |
| 4 | **`NC-WALL`** | `["H2-WALL"]` | `["D_enclosure"]` | Measured balance force `F_x(d_wall) ± sigma_F` (`µN`) vs enclosure clearance `d_wall` (`m`) *(strictly separate from 2D `N/m` analogue)* | A measured reduction in `µN` balance force as grounded chamber walls move farther away — **after** controlling radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and cable routing and **exceeding combined measurement uncertainty `± sigma_F`** — is **consistent with, not uniquely diagnostic of**, Boundary A `<->` B capacitive image-charge coupling. Any modeled 2D `N/m` sweep trend is a **case-specific 2D numerical trend, NOT a universal monotonicity theorem across arbitrary 3D geometries**, **does NOT establish universal monotonicity**, and is **never** equated with 3D `µN` balance measurements. | Co-controls: `["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-VAC"]`. Requires simultaneous control of radiative thermal view factors, pumping conductance, stray magnetic shielding, and cable routing, combined with `NC-DUMMY` and `NC-ISO` and full combined uncertainty propagation (`± sigma_F`). |
| 5 | **`NC-DUMMY`** | `["H2-DRIFT", "H2-WIRE"]` | `["tan_delta", "wiring_geometry"]` | Differential force `F_asym - F_dummy ± sigma_DeltaF` (`µN`) at matched mass, `V`, power, capacitance | Nonzero force on a symmetric dummy is **consistent with, not uniquely diagnostic of**, shared Joule heating, thermal convection/outgassing, HV lead pull, or balance EMI (`H2-DRIFT` / `H2-WIRE`); a nonzero difference `F_asym != F_dummy` can still arise from geometry-dependent wall coupling (`H2-WALL`) or sharp-tip corona (`H2-ION`), so `NC-DUMMY` alone is **not uniquely diagnostic** of `H1`. | Co-controls: `["NC-FLIP", "NC-ISO", "NC-VAC", "NC-WALL"]`. Dummy must match heat-dissipation spatial profile, total HV capacitance, and surface area; differential must exceed combined uncertainty `± sigma_DeltaF`. |
| 6 | **`NC-ISO`** | `["H2-WIRE"]` | `["wiring_geometry"]` | Isolated balance force `F_isolated ± sigma_F` (`µN`) with zero external HV/power leads crossing Boundary A | Force disappearance when external HV leads are removed is **consistent with, not uniquely diagnostic of**, feedthrough Lorentz/electrostatic/stiffness artifacts (`H2-WIRE`); persistence under self-contained battery/wireless isolation does **not** eliminate chamber-wall image coupling (`H2-WALL`), thermal radiation, or internal battery thermal drift (`H2-DRIFT`), so `NC-ISO` alone is **not uniquely diagnostic**. | Co-controls: `["NC-DUMMY", "NC-FLIP", "NC-VAC", "NC-WALL"]`. Must account for added on-board mass (reduced balance sensitivity), internal heat dissipation, and full combined uncertainty `± sigma_F`. |

### 4.3 Typed `NullControlPlanRecord` & Research-Readiness Checklist Schema (`V3-NC-03`, `V3-NC-04`)

```ts
type NullControlId = "NC-VAC" | "NC-POL" | "NC-FLIP" | "NC-WALL" | "NC-DUMMY" | "NC-ISO";
type ConfounderId = "H2-DRIFT" | "H2-ION" | "H2-WALL" | "H2-WIRE";

interface NullControlPlanRecord {
  case_specific_2d_model_caveat: string | null; // Mandatory non-null verbatim V2 §5 caveat on NC-WALL; null on other 5
  control_id: NullControlId;
  control_name: string;
  h0_prediction: string;
  h1_prediction: string;
  h2_confounder_signature: string;
  linked_missing_parameters: string[];          // ASCII-sorted subset of the 4 PATENT_OMITTED_UNKNOWN symbols
  non_unique_inference_qualification: string;   // Mandatory non-empty non-unique warning on ALL 6 controls
  observable_and_units: string;
  pre_test_evidence_requirement: string;
  primary_confounders: ConfounderId[];          // ASCII-sorted, unique, exact per §4.2
  required_co_controls: NullControlId[];        // ASCII-sorted, unique, non-empty companion controls
  uncertainty_requirement: string;              // Mandatory combined measurement uncertainty ± sigma_F requirement
  unresolved_question: string;
}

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

interface ResearchReadinessItem {
  blocks_experimental_interpretation: boolean;
  charter_category: CharterCategory;
  evidence_realm: ReadinessEvidenceRealm;
  item_id: string;                              // e.g., "RR-01" .. "RR-06" in fixed canonical order
  linked_control_ids: NullControlId[];          // ASCII-sorted
  linked_symbols: string[];                     // ASCII-sorted
  readiness_status: ReadinessStatus;
  summary: string;
  title: string;
}
```

**Research-Readiness Epistemic Separation Rule (`V3-NC-04`):** The checklist MUST explicitly separate all six `ReadinessEvidenceRealm` categories (`THEORETICAL_PREDICTION_ESTABLISHED_MODEL`, `SCOPED_NUMERICAL_BASELINE_UNRESOLVED`, `PUBLISHED_PATENT_HYPOTHESIS`, `PEER_REVIEWED_LITERATURE_MEASUREMENT` citing Tajmar & Schreiber 2020 `±0.3 mg ≈ ±3 µN`, `UNKNOWN_OMITTED_PARAMETER`, and `PROPOSED_FUTURE_OBSERVATION_NOT_EXECUTED`). Every checklist view and export MUST include `overall_readiness_status: "NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION"` — NEVER a green "Ready to Build" or "Ready to Test" badge.

---

## 5. Educational 3D Planner Interface & Explicit Four-State Machine (`V3S-R1-F4`, `V3S-R1-L1` Remediated)

### 5.1 Three-Panel Explorer Integration, Component Inspection & Slice `V3-B`/`V3-C`/`V3-D` Boundaries (`V3-UI-01`)

V3 extends the existing V0.2–V2 nonblocking three-panel Iceberg Explorer additively by introducing a dedicated **`Test-Article Planner (V3)`** top-level tab alongside existing `Guide`, `V1 Solver`, and `Force Story (V2)` tabs, organized into four keyboard-accessible sub-views (`role="tablist"`) with progressive disclosure (*Surface → Shallow → Deeper → Research*):

1. **Sub-view 1 — Component Inspector & Parameter Provenance Ledger (`V3-B`):** Interactive 3D component selection (linking blade array, base plate, copper-tape ground, epoxy dielectric, ITO enclosure, mounts, and HV leads in the existing schematic viewport to their exact parameter records without adding P2 force arrows), filterable cards/table of all 19 validated parameter records grouped by the 5 provenance categories and 9 planner categories, showing SI units, source citations, explicit `UNKNOWN / OMITTED IN PATENT` badges for all 4 `null` parameters, explicit nominal-vs-consumed override disclosure (`W_base`, etc.), and separate expandable `<details>` for `modeling_surrogate_disclosure` on `D_enclosure` (explicitly marked non-physical).
2. **Sub-view 2 — Missing-Input & Governance Disclosures (`V3-B` / extended in `V3-C`):** Read-only summary of all 4 `PATENT_OMITTED_UNKNOWN` physical parameters (`r_tip`, `tan_delta`, `D_enclosure`, `wiring_geometry`), why each prevents closing a physical specification, and the qualitative governance status disclosures (`P2 Computational Resolution: NOT RESOLVED`, `Combined RSS: null`, `Conservative Linear: null`, `PRODUCTION_STRICT_REGISTRY_CERTIFICATION`, `COVARIANCE_EXCEPTION_ENABLED = False`, `V2 PENDING_SCIENTIFIC_ACCEPTANCE`, `Explorer P2 Computational Integration: NOT AUTHORIZED`) — with **zero** P2 computational diagnostic numbers.
3. **Sub-view 3 — Research Readiness & Null-Control Planner (`V3-C`):** Provenance-aware research-readiness checklist separating all 6 `ReadinessEvidenceRealm` types, paired `H0` / `H1` (with Eq. 4 & Eq. 11 proof obligations) / `H2` hypothesis distinctions, and interactive 6-control Null-Control Planning matrix (`NC-VAC`..`NC-ISO`) preserving verbatim `NC-WALL` non-unique inference and case-specific 2D-trend caveats. *(In `V3-B` prior to separately authorized `V3-C`, Sub-view 3 renders an unavailable placeholder `READINESS_PLANNER_UNAVAILABLE_PENDING_V3_C`.)*
4. **Sub-view 4 — Research-Plan Export (`V3-D` ONLY — `V3S-R1-L1` Remediated):**
   - **In future Slices `V3-B` and `V3-C`:** Sub-view 4 MUST render ONLY a static, non-functional placeholder (`status: "EXPORT_UNAVAILABLE_PENDING_V3_D"`, message `"Deterministic JSON/Markdown research-plan preview and export are unavailable until separately authorized Slice V3-D"`) with **zero** exporter logic, **zero** download handlers, and disabled controls (`disabled`, `aria-disabled="true"`).
   - **In future separately authorized Slice `V3-D`:** Replaces the placeholder with validated deterministic JSON and Markdown research-plan preview and download controls (active **strictly** in `VALID` state; cleared and disabled in `INITIAL`, `INVALID`, and `UNAVAILABLE` states).

### 5.2 Explicit Four-State Runtime State Machine (`V3-UI-02`, `V3S-R1-F4` Remediated)

The V3 Planner UI operates in **exactly one** of four mutually exclusive runtime states (`plannerState: "INITIAL" | "VALID" | "INVALID" | "UNAVAILABLE"`):

| State (`data-planner-state`) | Entry Condition | Projected Parameter / Table / Preview Content | Export Controls (`V3-D`) | Mandatory Trusted Static Scientific Limitations (Hardcoded, NEVER Read From Payload) |
| --- | --- | --- | --- | --- |
| **`INITIAL`** | Initial DOM mount prior to synchronous validation completion | **Empty / loading placeholder** — zero parameter numbers, zero tables, zero export previews rendered | **Disabled** (`disabled`, `aria-disabled="true"`); programmatic export returns `EXPORT_BLOCKED_NOT_VALID` | Visible: `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`; `P2 COMPUTATIONAL RESOLUTION: NOT RESOLVED`; `COMPUTATIONAL ACCEPTANCE IS NOT EXPERIMENTAL VALIDATION`; `EXPLORER P2 COMPUTATIONAL INTEGRATION: NOT AUTHORIZED` |
| **`VALID`** | ALL 8 authoritative validation predicates (§2.5) pass on loaded `V3PlannerAsset` | Renders **only** validated & authorized planner data (19 provenance records, 4 explicit `UNKNOWN / OMITTED IN PATENT` nulls, 9 planner categories, qualitative governance disclosures with **zero P2 computational diagnostics**, readiness checklist & 6 null controls in `V3-C+`, preview in `V3-D`) | Enabled **only** in separately authorized `V3-D` (after re-running all 8 predicates immediately before export); disabled placeholder in `V3-B`/`V3-C` | Persistent non-collapsible, non-dismissible governance banner across **all four** V3 sub-views showing all mandatory disclosures (§3.1) + safety disclaimer |
| **`INVALID`** | Loaded asset fails ANY of the 8 authoritative validation predicates (§2.5) — at startup OR during any runtime revalidation / fault injection | **SYNCHRONOUSLY CLEARED** — all stale parameter values, tables, readiness items, null-control tables, and export previews removed from DOM; **zero** numbers read from invalid payload; never displays `0` as a substitute for invalid/missing data | **Disabled** (`disabled`, `aria-disabled="true"`); programmatic export fails closed with `{ ok: false, error_code: "EXPORT_BLOCKED_INVALID_OR_UNAVAILABLE_STATE" }` | Hardcoded trusted static scientific limitations remain visible + explicit non-dismissible `PLANNER PROVENANCE INVALID` banner with exact machine failure code (e.g., `PROJECTION_DIGEST_MISMATCH`, `UNAUTHORIZED_P2_COMPUTATIONAL_FIELD`, `UNKNOWN_PARAMETER_COERCED`) |
| **`UNAVAILABLE`** | Static planner asset is absent, unreadable, `null`/`undefined`, or fails transport load | **SYNCHRONOUSLY CLEARED** — all stale parameter values, tables, and export previews removed from DOM; explicitly distinguishes unavailable asset from a numerical zero (`0`) | **Disabled** (`disabled`, `aria-disabled="true"`); programmatic export fails closed with `{ ok: false, error_code: "EXPORT_BLOCKED_INVALID_OR_UNAVAILABLE_STATE" }` | Hardcoded trusted static scientific limitations remain visible + explicit non-dismissible `PLANNER PROVENANCE UNAVAILABLE` banner (`error_code: "PLANNER_ASSET_UNAVAILABLE"`) |

**Allowed Transitions & Mandatory Transition Invariants:**
- `INITIAL → VALID` (valid asset passes all 8 predicates), `INITIAL → INVALID` (tampered/malformed asset fails any predicate), `INITIAL → UNAVAILABLE` (missing/unreadable asset).
- `VALID → INVALID` (runtime revalidation or injected tampered asset): MUST synchronously clear every previously rendered parameter number, table row, and export preview so **zero** previously valid content survives an integrity failure, immediately disable export controls, and reject any subsequent export call.
- `VALID → UNAVAILABLE` (asset unloaded/unavailable): MUST synchronously clear all previously rendered content, disable exports, and retain trusted static warnings + unavailable banner.
- `INVALID → VALID` and `UNAVAILABLE → VALID`: permitted **only** when a clean, uncorrupted `V3PlannerAsset` passes all 8 authoritative validation predicates from scratch.

### 5.3 Unit Segregation, Offline Operation, Accessibility & V0–V2 Preservation (`V3-UI-03`–`V3-UI-06`)

- **`V3-UI-03` (Frozen V2 Preservation):** V3 MUST NOT alter `explorer/v2_force_story_data.js`, `explorer/v2_force_story_ui.js`, or V2's frozen `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) literal.
- **`V3-UI-04` (Strict Dimensionality & Unit Segregation):** Maintain strict separation among `1D (N)`, `2D (N/m)`, and `3D (N)` domains; never multiply a 2D `N/m` value by `Q = 0.1016 m` to fabricate a 3D Newton force.
- **`V3-UI-05` (Offline & Chapter 5 Isolation):** 100% read-only static planner asset with zero new HTTP endpoints; works identically under `file://`, static `http.server`, `run_explorer.py`, and `run_v1_solver.py` (using pure-JS SHA-256). Preserves Chapter 5 isolated scalar-wave contrast (zero `/api/v1/solve` or `/api/v1/study` traffic while wave mode is active) and V1/V2 single-slot concurrency arbitration.
- **`V3-UI-06` (Responsive UI & Accessibility):** Verified at desktop `1280×860` and mobile `375×812` & `390×844` with `document.documentElement.scrollWidth - window.innerWidth <= 1`, full keyboard navigation (`Tab`, `Shift+Tab`, `Enter`/`Space`, `ArrowLeft`/`ArrowRight`), valid `aria-selected`/`aria-controls`/`aria-expanded`/`aria-disabled`/`aria-live="polite"`, WCAG AA contrast, and zero raw LaTeX delimiters (`\frac`, `\nabla`, `\varepsilon`, `\propto`) in rendered DOM.

---

## 6. Deterministic JSON & Markdown Export Contracts (`V3S-R1-F3` Remediated — Specification Only)

*Note: Actual exporter code is **NOT implemented** during `V3-Spec`; this section defines the exact normative schema and cross-language serialization specification for future separately authorized Slice `V3-A` (asset serialization) and Slice `V3-D` (JSON & Markdown exporters).*

### 6.1 Distinct Validated Schemas & Unified `source_provenance` Mapping (`V3-EXP-01`)

V3 defines two distinct, strictly validated top-level JSON schemas (`additionalProperties: false`) using **ONE unified `source_provenance` block name** across both schemas (eliminating the R1 `evidence_provenance` vs. `source_provenance` inconsistency) and cleanly separating machine `*_code` enums from human `*_display` strings:

1. **`V3PlannerAsset`** (`explorer/v3_planner_data.json` & `.js`, generated by future `V3-A`):
   - Top-level required keys (exact 12-key set, ASCII-sorted):
     `asset_kind` (`"V3_PLANNER_CANONICAL_ASSET"`), `embodiment_id`, `epistemic_classifications`, `governance_and_scientific_disclosures`, `mandatory_safety_and_non_construction_disclaimer`, `null_control_requirements` (exact 6 `NullControlPlanRecord` objects), `parameters` (exact 19 `PlannerParameterRecord` objects), `planner_categories` (exact 9 category summary objects), `projection_payload_sha256` (64-hex), `research_readiness_checklist` (exact 6 `ResearchReadinessItem` objects), `schema_version` (`"v3.0"`), `source_provenance`.
2. **`V3ResearchPlanExport`** (`v3_exodus_fig21_research_plan.json`, generated by future `V3-D` exclusively from a validated `V3PlannerAsset`):
   - Top-level required keys (exact 13-key set, ASCII-sorted):
     `embodiment_id`, `epistemic_classifications`, `export_kind` (`"PROVISIONAL_RESEARCH_PLAN_NOT_MANUFACTURING_SPEC"`), `export_payload_sha256` (64-hex), `governance_and_scientific_disclosures`, `mandatory_safety_and_non_construction_disclaimer`, `null_control_requirements` (exact 6 typed `NullControlPlanRecord` objects — **zero placeholder strings**), `overall_readiness_status` (`"NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION"`), `parameters` (exact 19 `PlannerParameterRecord` objects), `planner_categories` (exact 9 category objects), `research_readiness_checklist` (exact 6 `ResearchReadinessItem` objects), `schema_version` (`"v3.0"`), `source_provenance`.

**Exact Unified `source_provenance` Schema (Identical Path Name in BOTH Schemas):**

| Key in `source_provenance` | In `V3PlannerAsset` | In `V3ResearchPlanExport` | Exact Type & Fixed Source Identity Semantics |
| --- | --- | --- | --- |
| `computational_outputs_ingested` | `false` | `false` | Literal `false` invariant (prohibits P2 solver output ingestion) |
| `frozen_kernel_blobs` | Exact 4-key object | Exact 4-key object | `{ "docs/V1_SOLVER_INTEGRATION_SPEC.md": "3ccf8ae0e8caa4d367d93eddd173dda98a13f00a", "docs/V2_FORCE_STORY_SPEC.md": "7d4b66be574b937f3750d135f351d3b1e6e3f142", "electrostatics_baseline.py": "97f65dfa25db7730323edd5e52c98b17371fdeaa", "electrostatics_numerics.py": "a29f1f3a55946f33760179677dd3dbeb6a2ebde2" }` |
| `p2_r18_documentary_citation` | Exact 4-key object | Exact 4-key object | `{ "canonical_payload_sha256": "e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e", "evidence_path": "docs/evidence/p2_r18_full_article_evidence.json", "raw_file_sha256": "993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571", "review_url": "https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6265903736" }` |
| `patent_geometry_source_blob_sha1` | 40-hex lowercase | 40-hex lowercase | Exact Git blob SHA-1 of frozen `exodus_patent_geometry.py` on `main` |
| `patent_geometry_source_path` | `"exodus_patent_geometry.py"` | `"exodus_patent_geometry.py"` | Authoritative source of the 19-record provenance ledger |
| `planner_asset_projection_sha256` | *(omitted in asset; present at top level as `projection_payload_sha256`)* | 64-hex lowercase | Exact `projection_payload_sha256` of the validated `V3PlannerAsset` from which this export was generated |
| `repository` | `"aguacatero/scalar-wave-viz"` | `"aguacatero/scalar-wave-viz"` | Literal repository identifier |
| `source_commit_sha` | 40-hex lowercase | 40-hex lowercase | Fixed Git commit SHA recorded deterministically when `V3-A` generated the committed asset (never runtime wall-clock or mutable working-tree lookup, guaranteeing identical offline `file://` and Python export bytes) |
| `v3_spec_blob_sha1` | 40-hex lowercase | 40-hex lowercase | Exact Git blob SHA-1 of the accepted `docs/V3_TEST_ARTICLE_PLANNER_SPEC.md` |
| `v3_spec_path` | `"docs/V3_TEST_ARTICLE_PLANNER_SPEC.md"` | `"docs/V3_TEST_ARTICLE_PLANNER_SPEC.md"` | Governing specification path |

**Exact `governance_and_scientific_disclosures` Block (Zero P2 Computational Diagnostic Values):**

```json
{
  "combined_uncertainty_rss_n": null,
  "conservative_uncertainty_linear_n": null,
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
}
```

**Exact `epistemic_classifications` Block:**

```json
{
  "charter_categories": [
    "ESTABLISHED MODEL",
    "EXPERIMENTAL MEASUREMENT",
    "PUBLISHED HYPOTHESIS",
    "UNVERIFIED NUMERICAL OUTPUT",
    "WHAT-IF PARAMETER"
  ],
  "chatgpt_review_is_not_independent_solver_execution": true,
  "computational_acceptance_is_not_experimental_validation": true,
  "governing_charter": "docs/SCIENCE_CHARTER.md",
  "provenance_categories": [
    "DERIVED_FROM_PATENT",
    "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED",
    "MODELING_ASSUMPTION",
    "PATENT_EXPLICIT_VALUE",
    "PATENT_OMITTED_UNKNOWN"
  ]
}
```

**Exact `mandatory_safety_and_non_construction_disclaimer` String (Verbatim):**
`"PROVISIONAL RESEARCH PLAN ONLY — NOT A MANUFACTURING SPECIFICATION, FABRICATION DRAWING, OPERATIONAL HIGH-VOLTAGE PROCEDURE, OR SAFETY CERTIFICATION. High-voltage electrostatic apparatuses (e.g., 25–40 kVDC) present severe lethal shock, arc-flash, stored-energy capacitor discharge, X-ray/corona ozone, and dielectric-breakdown hazards. Any future physical laboratory evaluation requires independent qualified electrical-engineering, mechanical, and institutional laboratory/high-voltage safety review and approval. P2 computational resolution remains NOT RESOLVED, and whole-body thrust is NOT MEASURED / NOT ESTABLISHED."`

### 6.2 Normative Cross-Language Canonical JSON Serialization, Digest Preimage & Version Migration (`V3-CANON-01`, `V3S-R1-F3`)

To guarantee **bit-for-bit identical bytes and SHA-256 digests between Python 3.12 and browser JavaScript (V8/Chromium)**, all canonical JSON serialization MUST follow **RFC 8785 (JCS) number & string rules with deterministic 2-space pretty-printing**:

1. **Encoding & Line Endings:** UTF-8 without BOM; Unix LF (`\n`, `0x0A`) only; `2`-space indentation; single space after `:`; no trailing spaces on any line; exactly one trailing `\n`.
2. **UTF-8 & Unicode Escaping:** All strings MUST be Unicode **NFC-normalized** (`unicodedata.normalize("NFC", s)` in Python; `s.normalize("NFC")` in JS). Printable Unicode code points `>= U+0020` (e.g., `µ`, `±`, `—`, `°`, `↔`, `→`) MUST be emitted as raw UTF-8 characters (NOT `\uXXXX` escapes — Python `ensure_ascii=False` matching JS `JSON.stringify`). Escape ONLY `"`, `\`, `\b`, `\f`, `\n`, `\r`, `\t`, and control characters `U+0000..U+001F` as lowercase `\u00xx`.
3. **Finite-Only Numeric Policy & Exact ECMA-262 / RFC 8785 Number Canonicalization:**
   - Fail closed on `NaN`, `+Infinity`, `-Infinity`, `BigInt`, and booleans in numeric slots (`INVALID_NON_FINITE_OR_TYPE`).
   - Normalize `-0.0` and `0.0` strictly to `"0"` (never `"-0"` or `"0.0"`).
   - For finite nonzero IEEE-754 float64 values $x$, format identically to ECMA-262 §6.1.6.1.20 (`Number.prototype.toString(10)` / RFC 8785 §3.2.2.3):
     - Shortest IEEE-754 float64 round-trip decimal significand.
     - Exact integer with $|x| < 10^{21}$ → plain integer digits with **no `.0` suffix** (e.g., `25000.0` → `"25000"`).
     - Non-integer with $10^{-6} \le |x| < 10^{21}$ → plain fixed decimal without trailing fractional zeros (e.g., `0.00635` → `"0.00635"`, `1.25e-5` → `"0.0000125"`).
     - $|x| < 10^{-6}$ or $|x| \ge 10^{21}$ → lowercase `e` scientific notation with explicit sign (`e+` or `e-`) and **no leading zero padding** on the exponent (e.g., `1e-7` → `"1e-7"`, `5e-10` → `"5e-10"` — never `"1e-07"` or `"5e-010"`).
   - *Exact SI vs. Display Rounding Separation:* Exact SI parameter values (`planner_value_si`, `patent_nominal_si`, `model_consumed_si`) are ALWAYS serialized losslessly in numeric JSON fields using the canonical rule above; rounded human-readable units (e.g., `"6.35 mm (0.25 in)"`) reside strictly in `display_value` string fields.
   - *Implementation note for future `V3-A`/`V3-D`:* Python MUST use an explicit RFC 8785 number formatter rather than raw `json.dumps` so Python never emits `0.0`, `25000.0`, or `1e-07`.
4. **Object-Key & Array Ordering:**
   - Object keys MUST be sorted in ascending UTF-16 / code-unit lexicographic order at every nesting depth.
   - Fixed-order arrays (`parameters` [19], `null_control_requirements` [6], `planner_categories` [9], `research_readiness_checklist` [6]) MUST preserve exact canonical index order; validators MUST reject any permuted array rather than silently re-sorting.
   - Set-valued string arrays (`charter_categories`, `provenance_categories`, `planner_categories` on parameter records, `primary_confounders`, `linked_missing_parameters`, `required_co_controls`, `linked_control_ids`, `linked_symbols`) MUST be strictly sorted in ascending ASCII order with zero duplicates; validators MUST reject unsorted or duplicate arrays.
5. **Explicit `null` Semantics:** `null` is reserved strictly for omitted/unknown physical parameters (`planner_value_si: null`, `patent_nominal_si: null`, `model_consumed_si: null`), unqualified combined uncertainties (`combined_uncertainty_rss_n: null`, `conservative_uncertainty_linear_n: null`), and non-applicable optional structured fields (`override_context`, `modeling_surrogate_disclosure`, `case_specific_2d_model_caveat`). Unknowns MUST NEVER be coerced to `0`, `""`, or `"null"`, nor omitted as missing keys.
6. **Exact Digest Algorithm & Preimage:**
   - Algorithm: SHA-256 (`lowercase` 64-character hexadecimal string).
   - `V3PlannerAsset.projection_payload_sha256` = SHA-256 of the canonical UTF-8 JSON bytes (rules 1–5) of the asset object **with the top-level `projection_payload_sha256` key omitted**.
   - `V3ResearchPlanExport.export_payload_sha256` = SHA-256 of the canonical UTF-8 JSON bytes (rules 1–5) of the export object **with the top-level `export_payload_sha256` key omitted**.
7. **Schema Version Migration & Compatibility Policy (`V3-CANON-03`):**
   - `schema_version` uses `"v<major>.<minor>"` (initial frozen schema: `"v3.0"`).
   - Validators MUST fail closed (`UNSUPPORTED_SCHEMA_VERSION`) on any unknown major version (e.g., `"v4.0"`, `"v2.0"`) or malformed version string — zero silent coercion or best-effort parsing.
   - Future minor revisions (`"v3.1"`, etc.) require a separately reviewed specification update, updated schema validator, and updated `PINNED_V3_PLANNER_PAYLOAD_SHA256`; no silent in-place schema mutation is permitted.

### 6.3 Deterministic Markdown Research Brief Rendering Contract (`V3-EXP-02`, `V3S-R1-F3`)

Deterministic Markdown export (`v3_exodus_fig21_research_plan.md`) MUST be rendered exclusively from a validated `V3ResearchPlanExport` object using UTF-8 (no BOM), Unix `\n`, single trailing `\n`, zero wall-clock timestamps, zero trailing spaces on any line, and exact deterministic formatting:

1. **Table Cell & Inline Escaping:** Escape literal `|` as `\|` and literal `\` inside table cells as `\\` (before pipe escaping), collapse any internal `\r`/`\n` sequence to a single ASCII space (`" "`), trim leading/trailing spaces inside cells, and preserve NFC UTF-8 characters (`µ`, `±`, `°`, `—`, `↔`) verbatim.
2. **Exact 8 Ordered Sections (Fixed Headings, Blank Lines, and Column Headers):**
   - `# V3 Provisional Research Plan — US11511891B2 FIG. 21 (NOT A MANUFACTURING SPECIFICATION)` followed by a single blank line and a blockquote (`> `) containing the verbatim `mandatory_safety_and_non_construction_disclaimer`.
   - `## 1. Source & Governance Provenance` — bulleted list (`- **<Label>:** \`<value>\``) in fixed order: `Repository`, `Embodiment ID`, `Schema Version`, `Source Commit SHA`, `V3-Spec Path`, `V3-Spec Blob SHA-1`, `Patent Geometry Source`, `Patent Geometry Blob SHA-1`, `Planner Asset Projection SHA-256`, `Export Payload SHA-256`, `P2 R18 Documentary Citation` (path, canonical payload SHA-256, raw file SHA-256, review URL; `computational_outputs_ingested: false`), and all 4 `frozen_kernel_blobs` in ascending key order.
   - `## 2. Scientific Limitations & Governance Disclosures` — 3-column pipe table (`Disclosure | Machine Code / Value | Mandatory Qualification`) rendering EVERY key from `governance_and_scientific_disclosures` in fixed canonical order (`NOT RESOLVED`, `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`, `combined_uncertainty_rss_n: null`, `conservative_uncertainty_linear_n: null`, `PRODUCTION_STRICT_REGISTRY_CERTIFICATION`, `COVARIANCE_EXCEPTION_ENABLED = False`, `PENDING_SCIENTIFIC_ACCEPTANCE`, `Explorer P2 Computational Integration: NOT AUTHORIZED`, `Eq. (4) & Eq. (11)` contested-derivation proof obligations). **Zero P2 computational diagnostic numbers permitted.**
   - `## 3. Nine-Category Provisional Planner Coverage` — 4-column pipe table (`Category | Scope Summary | Linked Symbols / Controls | Missing-Input & Safety Boundary`) in fixed order `1..9` (§1.2).
   - `## 4. Parameter Provenance Ledger (19 Parameters)` — 9-column pipe table (`Symbol | Name | SI Units | Provenance Category | Patent Nominal (SI) | Model Consumed (SI) | Planner Value (SI) | Display Value | Source & Limitations`) in exact canonical order `1..19` (§2.3), rendering `null` in numeric SI columns and `UNKNOWN / OMITTED IN PATENT` in Display Value for all 4 `PATENT_OMITTED_UNKNOWN` parameters, plus explicit note for `D_enclosure`'s non-physical `0.025 m` modeling surrogate and `W_base`'s nominal-vs-consumed override.
   - `## 5. Research-Readiness Checklist (6 Epistemic Realms)` — 5-column pipe table (`ID | Title | Evidence Realm | Readiness Status | Summary`) plus `Overall Readiness Status: NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION`.
   - `## 6. Discriminating Null-Control Research Plan (6 Controls)` — 7-column pipe table (`Control ID | Confounders | Linked Missing Params | Observable & Units | Non-Unique Inference Qualification | Required Co-Controls | Uncertainty & 2D Caveat`) in exact canonical order `1..6` (§4.2), reproducing `NC-WALL`'s verbatim `case_specific_2d_model_caveat` and all non-unique inference warnings.
   - `## 7. Epistemic Classifications & Non-Construction Safety Boundary` — Charter 5-category list, 5 provenance categories, `computational_acceptance_is_not_experimental_validation: true`, `chatgpt_review_is_not_independent_solver_execution: true`, explicit `P3` exclusion, and explicit statement that the document does NOT authorize physical construction, manufacturing, safe HV operation, experimental execution, or claim anomalous propulsion.

### 6.4 Cross-Language Python / JavaScript Golden Parity Fixtures (`V3-CANON-02`, `V3S-R1-F3`)

Future Python and JavaScript implementations (`V3-A`, `V3-D`) MUST produce byte-identical canonical JSON and identical SHA-256 digests on all eight golden cases below (notice: **zero P2 computational figures** appear in any fixture):

| Fixture ID | Input Value / Fragment | Required Canonical JSON Bytes (Exact UTF-8) | Rejected Non-Canonical / Invalid Forms |
| --- | --- | --- | --- |
| **G1 — Zero & Negative Zero** | `0.0`, `-0.0` (e.g., `O = 0`) | `0` | `0.0`, `-0`, `-0.0` |
| **G2 — Integer-Valued Float** | `25000.0` (`V`) | `25000` | `25000.0`, `2.5e4` |
| **G3 — Fixed & Scientific Threshold** | `0.00635` (`P`), `1.25e-5`, `1e-7`, `5e-10` *(synthetic format test values)* | `0.00635`, `0.0000125`, `1e-7`, `5e-10` | `1.25e-05`, `1e-07`, `5e-010`, `5.0e-10` |
| **G4 — Unicode NFC Raw UTF-8** | `"±3 µN"`, `"180°"`, `"A ↔ B"`, `"—"` (and NFD decomposed input normalized to NFC) | `"±3 µN"`, `"180°"`, `"A ↔ B"`, `"—"` (raw UTF-8 bytes) | `"\u00b13 \u00b5N"`, `"180\u00b0"` (`ensure_ascii=True`) |
| **G5 — Explicit Null Unknowns & Totals** | `r_tip.planner_value_si`, `D_enclosure.planner_value_si`, `combined_uncertainty_rss_n` | `"planner_value_si": null`, `"combined_uncertainty_rss_n": null` | `0`, `0.0`, `0.025`, `""`, `"null"`, omitted key |
| **G6 — Reordered / Unsorted Arrays** | Unsorted `["WHAT-IF PARAMETER", "PUBLISHED HYPOTHESIS"]` or swapped `[NC-POL, NC-VAC, ...]` | **REJECTED FAIL-CLOSED** (`ARRAY_ORDER_OR_SET_INVALID`) | Silently sorting or accepting permuted fixed arrays |
| **G7 — Non-Finite / Boolean / Invalid Inputs** | `NaN`, `Infinity`, `-Infinity`, `true` in numeric slot, `"v9.0"` schema | **REJECTED FAIL-CLOSED** (`INVALID_NON_FINITE_OR_TYPE` / `UNSUPPORTED_SCHEMA_VERSION`) | Emitting `NaN`/`Infinity`, coercing `true → 1`, or best-effort parsing |
| **G8 — Unauthorized P2 Computational Field** | Asset or export containing `partial_diagnostic_rss_n`, `blade_force_n`, or `physical_discrimination_target_n` | **REJECTED FAIL-CLOSED** (`UNAUTHORIZED_P2_COMPUTATIONAL_FIELD`) | Accepting or stripping unauthorized P2 computational outputs silently |

### 6.5 Export Completeness & Anti-Construction Prohibitions (`V3-EXP-03`, `V3-EXP-04`)

- **Unfiltered Complete Export (`V3-EXP-03`):** Visual UI filters (e.g., filtering by one provenance category) MUST NEVER drop hidden parameters, omitted unknowns, null controls, governance disclosures, or safety disclaimers from exported JSON or Markdown files; filtered-UI exports MUST produce the exact same SHA-256 digest as unfiltered canonical exports.
- **Anti-Construction & Non-Authorization Invariant (`V3-EXP-04`):** Exported JSON and Markdown files MUST NEVER contain fabrication drawings, machining tolerances beyond cited patent nominals, epoxy mixing/curing recipes, HV supply hookup/energization steps, buildable vendor shopping lists, safety-certification badges, or any wording implying that physical construction, safe operation, experimental execution, or anomalous propulsion has been authorized or established.

---

## 7. Four-Slice Future Implementation Architecture & Verification Contract (`V3S-R1-L1` Remediated)

*Describing these four future slices does **NOT** authorize implementing any of them. Every slice requires: (1) independent ChatGPT acceptance (`0 HIGH, 0 MEDIUM/BLOCKING`) of this `V3-Spec` and owner-authorized merge of PR #38, AND (2) separate explicit owner kickoff authorization for that specific slice.*

### 7.1 Four Separately Gated Future Implementation Slices *(ALL NOT AUTHORIZED)*

#### Slice `V3-A` — Parameter Provenance, Missing-Input Data Model, Read-Only Projection & Integrity Validation
- **Scope & Exclusions:** Build the read-only Python projector generating the canonical static `V3PlannerAsset` from frozen `exodus_patent_geometry.py::get_patent_parameter_ledger()`, the cross-language RFC 8785 canonical JSON serializer, and the Python + pure-JS fail-closed validator (`PINNED_V3_PLANNER_PAYLOAD_SHA256` + all 8 predicates in §2.5). **Exclusions:** Zero UI components, zero HTML/CSS edits, zero exporters, zero P2 computational-output ingestion, zero modifications to frozen P0/P1/P2/V1/V2 files.
- **Dependencies:** Accepted & merged `V3-Spec` (PR #38) + separate explicit owner kickoff authorization for `V3-A`.
- **Permitted File Boundaries & Deliverables:** `scripts/generate_v3_planner_data.py` (`--check-committed`), `v3_planner_validator.py`, `explorer/v3_planner_data.json`, `explorer/v3_planner_data.js`, `explorer/v3_planner_validator.js`, `tests/test_v3_planner_contracts.py`, plus CI wiring in `.github/workflows/physics-tests.yml` for `--check-committed` and documentation sync (`README.md`, `AGENTS.md`, `docs/ROADMAP.md`).
- **Acceptance Criteria:** Exact 19-record ledger (`7/3/2/3/4`) parity with `exodus_patent_geometry.py`; all 4 `PATENT_OMITTED_UNKNOWN` entries strictly `planner_value_si: null` (with `D_enclosure` `0.025 m` surrogate strictly isolated); nominal-vs-consumed override separation; exact Python-vs-JS canonical JSON & SHA-256 parity on `G1`–`G8`; `PINNED_V3_PLANNER_PAYLOAD_SHA256` verified independently in both Python and pure-JS; zero P2 computational fields; all `357+` existing tests and frozen blobs untouched.
- **Negative Tests:** All 12 `F1-NEG-01`..`F1-NEG-12` tamper/forged/coerced/P2-injection fixtures + `G6`–`G8` rejected fail-closed in both Python and JS.
- **Independent Review Gate & Owner Authorization:** Independent ChatGPT review (`0 HIGH, 0 MEDIUM/BLOCKING`), passing exact-SHA Push & PR CI, and separate explicit owner merge authorization before any `V3-B` kickoff.

#### Slice `V3-B` — Interactive 3D Educational Planner, Component Inspector, Provenance Presentation & Interface Acceptance Tests
- **Scope & Exclusions:** Add the additive `Test-Article Planner (V3)` tab inside the existing 3-panel Explorer shell, implementing interactive 3D component selection linked to Sub-view 1 (19-parameter provenance ledger & 9 planner categories), Sub-view 2 (4 omitted physical parameters & qualitative governance disclosures), the explicit 4-state UI machine (`INITIAL`, `VALID`, `INVALID`, `UNAVAILABLE`), and static non-functional placeholders in Sub-view 3 (`READINESS_PLANNER_UNAVAILABLE_PENDING_V3_C`) and Sub-view 4 (`EXPORT_UNAVAILABLE_PENDING_V3_D`). **Exclusions:** Zero readiness/null-control planner logic (`V3-C`), zero functional export previews or exporters (`V3-D`), zero P2 computational figures, zero new HTTP endpoints, zero edits to V1/V2 solver or force-story modules.
- **Dependencies:** Merged `V3-A` + separate explicit owner kickoff authorization for `V3-B`.
- **Permitted File Boundaries & Deliverables:** `explorer/v3_planner_ui.js`, minimal additive tab/panel markup & styles in `explorer/index.html` and `explorer/explorer.css`, `tests/test_v3_browser_smoke.py`, and documentation sync.
- **Acceptance Criteria:** Beginner-friendly component picking & progressive disclosure answering all 4 vision questions; all 19 records and 5 provenance badges rendered in `VALID` state; all 4 `null` unknowns rendered as `UNKNOWN / OMITTED IN PATENT`; `INITIAL`/`VALID`/`INVALID`/`UNAVAILABLE` transitions verified; desktop (`1280×860`) & mobile (`375×812`, `390×844`) `<= 1 px` overflow; keyboard/ARIA compliance; offline `file://` verification; Chapter 5 scalar-wave isolation and frozen V2 `PENDING_SCIENTIFIC_ACCEPTANCE` preserved.
- **Negative Tests:** Corrupted/tampered asset at load (`INITIAL → INVALID`), missing asset (`INITIAL → UNAVAILABLE`), live `VALID → INVALID` & `VALID → UNAVAILABLE` clearing stale parameter numbers while preserving static warnings, `V3-B` placeholder assertions verifying zero active export handlers, and zero P2 computational numbers in DOM.
- **Independent Review Gate & Owner Authorization:** Independent ChatGPT review (`0 HIGH, 0 MEDIUM/BLOCKING`), passing exact-SHA Push & PR CI, and separate explicit owner merge authorization before any `V3-C` kickoff.

#### Slice `V3-C` — Research-Readiness Assessment, Missing-Information Identification, Hypothesis Distinctions & Null-Control Research Planning
- **Scope & Exclusions:** Populate Sub-view 3 with the provenance-aware 6-realm Research-Readiness Checklist (`overall_readiness_status: NOT_READY_FOR_PHYSICAL_CONSTRUCTION_OR_EXECUTION`), paired `H0`/`H1` (Eq. 4 & Eq. 11 proof obligations)/`H2` hypothesis distinctions, missing-information linkage, and the complete 6-control Null-Control Research Planner (`NC-VAC`..`NC-ISO`) preserving verbatim frozen V2 §5 `NC-WALL` non-unique inference and case-specific 2D-trend caveats. **Exclusions:** Sub-view 4 MUST STILL remain a non-functional `EXPORT_UNAVAILABLE_PENDING_V3_D` placeholder (`V3S-R1-L1`); zero exporter implementation; zero P2 computational outputs; zero experimental execution or build procedures.
- **Dependencies:** Merged `V3-A` & `V3-B` + separate explicit owner kickoff authorization for `V3-C`.
- **Permitted File Boundaries & Deliverables:** Additive readiness & null-control view modules inside `explorer/v3_planner_ui.js` (or `explorer/v3_readiness_planner_ui.js`), extended contract/browser smoke tests in `tests/test_v3_planner_contracts.py` and `tests/test_v3_browser_smoke.py`, and documentation sync.
- **Acceptance Criteria:** All 6 `ReadinessEvidenceRealm` types clearly separated; all 6 controls (`NC-VAC`..`NC-ISO`) linked to confounders, missing parameters, co-controls, and `± sigma_F` uncertainty requirements; verbatim `NC-WALL` non-unique inference & case-specific 2D-trend caveats verified in DOM; `VALID → INVALID` synchronously clears readiness and null-control tables; zero build/HV operational instructions.
- **Negative Tests:** Rejecting swapped control links, missing co-controls, weakened `NC-WALL` wording or universal 3D monotonicity claims, false "ready to build/test" badges, and verifying Sub-view 4 remains disabled placeholder (`EXPORT_UNAVAILABLE_PENDING_V3_D`).
- **Independent Review Gate & Owner Authorization:** Independent ChatGPT review (`0 HIGH, 0 MEDIUM/BLOCKING`), passing exact-SHA Push & PR CI, and separate explicit owner merge authorization before any `V3-D` kickoff.

#### Slice `V3-D` — Deterministic JSON & Markdown Research-Plan Exporters, Canonical Serialization & Cross-Language Parity Verification
- **Scope & Exclusions:** Implement Python (`v3_research_plan_export.py`) and browser JS (`explorer/v3_planner_export.js`) deterministic exporters conforming strictly to §6.1–§6.5, replace Sub-view 4's placeholder with validated JSON/Markdown preview and download controls (strictly gated on `plannerState === "VALID"` and re-validated immediately before export), and verify exact Python-vs-JS byte and SHA-256 parity across full JSON, full Markdown, and all 8 golden fixtures (`G1`–`G8`). **Exclusions:** Zero P2 computational diagnostic numbers in previews or exports; zero wall-clock timestamps; zero construction/fabrication/HV operational guidance; zero modifications to frozen P0/P1/P2/V1/V2 baselines.
- **Dependencies:** Merged `V3-A`, `V3-B`, & `V3-C` + separate explicit owner kickoff authorization for `V3-D`.
- **Permitted File Boundaries & Deliverables:** `v3_research_plan_export.py`, `explorer/v3_planner_export.js`, Sub-view 4 wiring in `explorer/v3_planner_ui.js`, `tests/test_v3_research_plan_exports.py`, extended browser smoke export/invalidation tests in `tests/test_v3_browser_smoke.py`, and documentation sync.
- **Acceptance Criteria:** Byte-identical JSON and Markdown outputs and identical SHA-256 digests between Python 3.12 and Chromium JS; unfiltered completeness regardless of UI filter state; exact `source_provenance` & `export_payload_sha256` verification; verbatim `NC-WALL` caveats and mandatory safety disclaimer present in both formats; `INVALID`/`UNAVAILABLE` states clear preview and block exports fail-closed (`EXPORT_BLOCKED_INVALID_OR_UNAVAILABLE_STATE`).
- **Negative Tests:** Attempted export in `INITIAL`, `INVALID`, and `UNAVAILABLE` states and immediately after `VALID → INVALID` transition; non-finite/reordered/P2-injected export inputs (`G6`–`G8`); anti-construction & anti-certification policy scan; schema-version mismatch rejection (`"v9.0"`).
- **Independent Review Gate & Owner Authorization:** Independent ChatGPT review (`0 HIGH, 0 MEDIUM/BLOCKING`), passing exact-SHA Push & PR CI, and separate explicit owner merge authorization before marking V3 complete.

### 7.2 Required Fail-Closed Future Acceptance Matrix & Proposed Test Identifiers (`V3-VER-01`)

*(Specification only — zero frozen tests modified and zero new test files implemented during `V3-Spec`.)*

| # | Verification Domain | Proposed Test File | Proposed Test Identifier(s) | Mandatory Fail-Closed Assertion |
| --- | --- | --- | --- | --- |
| 1 | Missing, duplicate & invalid parameter records | `tests/test_v3_planner_contracts.py` | `test_v3a_rejects_missing_duplicate_extra_and_reordered_parameters` | Rejects `len != 19`, duplicates, extra symbols, missing symbols, or permuted order (`F1-NEG-05`, `G6`). |
| 2 | All 4 omitted parameters incl. nonzero surrogate | `tests/test_v3_planner_contracts.py` | `test_v3a_enforces_null_for_all_four_omitted_parameters_including_d_enclosure_surrogate` | All 4 (`r_tip`, `tan_delta`, `D_enclosure`, `wiring_geometry`) have `planner_value_si is None`; rejects `0.0` or `0.025` coercion (`F1-NEG-02`, `F1-NEG-03`). |
| 3 | Nominal vs. consumed-value overrides | `tests/test_v3_planner_contracts.py` | `test_v3a_nominal_vs_consumed_override_epistemic_non_inheritance` | Preserves `W_base` (`0.03` vs `0.05715`) & `epsilon_r` (`3.8` vs `1.0`) overrides; rejects `PATENT_EXPLICIT_VALUE` inheritance (`F1-NEG-09`). |
| 4 | Embodiment mixing | `tests/test_v3_planner_contracts.py` | `test_v3a_rejects_embodiment_mixing_figs4_vs_fig21` | Rejects mixing `FIGS_4_TO_8` and `FIG_21` values (`F1-NEG-08`). |
| 5 | Provenance classification loss & tamper binding | `tests/test_v3_planner_contracts.py` | `test_v3a_pinned_digest_and_tamper_matrix_with_unchanged_source_hashes` | Rejects `F1-NEG-01`, `F1-NEG-04`, `F1-NEG-06`, `F1-NEG-07` even when copied source hashes remain unchanged. |
| 6 | Missing source citations & mandatory limitations | `tests/test_v3_planner_contracts.py` | `test_v3a_rejects_missing_citations_disclaimers_or_eq4_eq11_obligations` | Rejects missing/altered citations, safety disclaimer, or Eq. 4/11 obligations (`F1-NEG-12`). |
| 7 | Unit mixing | `tests/test_v3_planner_contracts.py` | `test_v3a_strict_1d_2d_3d_unit_segregation_and_no_lz_synthesis` | Rejects mutated units (`m` → `mm`), mixed `N` vs `N/m`, or `N/m × L_z` synthesis. |
| 8 | Unauthorized P2 computational output integration | `tests/test_v3_planner_contracts.py` & `tests/test_v3_research_plan_exports.py` | `test_v3a_rejects_unauthorized_p2_computational_fields`, `test_v3d_exports_contain_zero_p2_computational_figures` | Rejects `partial_diagnostic_rss_n`, `blade_force_n`, `physical_discrimination_target_n`, etc. (`F1-NEG-10`, `G8`); zero P2 numbers in DOM/assets/exports. |
| 9 | Incorrect evidence classification & `NC-WALL` caveats | `tests/test_v3_planner_contracts.py` & `tests/test_v3_browser_smoke.py` | `test_v3c_nc_wall_non_unique_inference_and_2d_caveat_parity`, `test_v3c_six_evidence_realms_strict_separation` | Enforces verbatim V2 §5 `NC-WALL` qualifications (`consistent with, not uniquely diagnostic of`, `NOT a universal monotonicity theorem`) & strict 6-realm separation. |
| 10 | False readiness, construction, or propulsion claims | `tests/test_v3_research_plan_exports.py` & `tests/test_v3_browser_smoke.py` | `test_v3d_anti_construction_anti_certification_and_non_propulsion_policy` | Rejects build recipes, HV operational steps, safety certification claims, or "ready to build" / "thrust established" text (`F1-NEG-11`). |
| 11 | Export determinism & cross-language parity | `tests/test_v3_research_plan_exports.py` | `test_v3d_python_js_byte_and_sha256_parity_json_and_markdown`, `test_v3d_golden_canonicalization_g1_through_g8` | Verifies exact Python 3.12 vs. Chromium JS byte & SHA-256 identity on full JSON, full Markdown, unfiltered invariance, and `G1`–`G8`. |
| 12 | Four-state machine & invalidation transitions | `tests/test_v3_browser_smoke.py` | `test_v3b_four_state_machine_and_valid_to_invalid_synchronous_clear`, `test_v3d_export_blocked_after_invalidation_and_unavailable` | Verifies `INITIAL`, `VALID`, `INVALID`, `UNAVAILABLE`, `VALID → INVALID`, `INVALID → VALID`, `VALID → UNAVAILABLE`, stale-DOM clearing, static warning retention, and blocked exports. |
| 13 | Offline behavior, responsive UI & accessibility | `tests/test_v3_browser_smoke.py` | `test_v3b_offline_file_uri_pure_js_sha256_and_chapter5_isolation`, `test_v3b_responsive_375_390_1280_keyboard_aria_no_raw_latex` | Verifies `file://` operation, zero stray `/api/v1/*` calls in Chapter 5, `<= 1 px` overflow at `375`/`390`/`1280 px`, keyboard/ARIA, and zero raw LaTeX. |
| 14 | Preservation of existing frozen baselines | `tests/test_v3_planner_contracts.py` | `test_v3_preserves_frozen_blobs_v2_pending_literal_and_v1_bridge_allowlist` | Verifies exact 4 frozen Git blobs, active R18 hashes, R10–R17 immutability, frozen V2 `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`), and zero P2 imports in V1 bridge. |

### 7.3 Explicit Separation from Subsequent `P3` Research

Track B **P3 (Physical Scalar-Field & Nuclear Hypotheses)** — auditing and replacing legacy speculative claims in `mc_stability.ipynb` and `wave_3d.ipynb` with sourced nuclear data and formal Lagrangian/falsification criteria — is **strictly outside V3-Spec**. V3 plans educational test-article provenance and confounder controls solely around the documented electrostatic apparatus (`P0`–`P2`, `V0`–`V2`) and makes **zero** claims regarding physical scalar fields, Bismuth/Moscovium responses, or nuclear stability.

---

## 8. Internal Pre-Submission Remediation Audit Matrix (Not Self-Closed)

*Disclaimer: This table records an internal pre-submission audit of R2 against [Review #6317142618](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6317142618) and explicit owner R2 scope directions. It does **NOT** self-close independent findings or claim independent ChatGPT acceptance.*

| Item / Finding ID | Governing Source | R2 Specification Remediation Location(s) | Verification Status |
| --- | --- | --- | --- |
| **`OWNER-P2-EXCLUSION`** | Owner R2 Direction §3 | §1.3, §2.5 (predicate 2 & `F1-NEG-10`), §3.1–§3.2, §5.1–§5.2, §6.1–§6.4 (`G8`), §7.1–§7.2 | All P2 computational diagnostic figures (R18 diagnostic force values, resolution thresholds, partial uncertainty RSS/linear totals, and computed force-accounting results) removed from proposed V3 views, assets, previews, and exports; documentary citations preserved. **Awaiting independent ChatGPT R2 review.** |
| **`V3S-R1-F1`** (MEDIUM / BLOCKING) | Review `#6317142618` | §2.1–§2.5 (`V3-PROV-01`–`06`, 8-predicate validator, independently pinned `PINNED_V3_PLANNER_PAYLOAD_SHA256`, 12 negative fixtures `F1-NEG-01`–`12`), §7.1 (`V3-A`), §7.2 | Complete projected-asset trust root, exact 19-record (`7/3/2/3/4`) authoritative table check, `null` enforcement for all 4 omitted parameters (incl. nonzero `D_enclosure` surrogate), override non-inheritance, and P2 field deny-list specified. **Awaiting independent ChatGPT R2 review (not self-closed).** |
| **`V3S-R1-F2`** (MEDIUM / BLOCKING) | Review `#6317142618` | §4.1–§4.3 (`V3-NC-01`–`04`), §6.3 (Markdown §6), §7.1 (`V3-C`), §7.2 (#9) | Verbatim frozen V2 §5 & DOM-gate `NC-WALL` non-unique inference (`consistent with, not uniquely diagnostic of`), confounder/uncertainty requirements, and case-specific 2D trend (`NOT a universal monotonicity theorem`) restored across model, UI, JSON, Markdown, and tests; single-control non-uniqueness enforced across all 6 controls. **Awaiting independent ChatGPT R2 review (not self-closed).** |
| **`V3S-R1-F3`** (MEDIUM / BLOCKING) | Review `#6317142618` | §6.1–§6.5 (`V3-EXP-01`–`04`, `V3-CANON-01`–`03`), §7.1 (`V3-D`), §7.2 (#11) | Distinct `V3PlannerAsset` and `V3ResearchPlanExport` schemas reconciled to unified `source_provenance`, separated machine codes vs. display labels, typed `NullControlPlanRecord` array, RFC 8785 / ECMA-262 finite-only canonical JSON, UTF-8 NFC, digest preimage, version migration policy, exact 8-section Markdown spec, and 8 Python/JS golden fixtures (`G1`–`G8`) with zero P2 computational values. **Awaiting independent ChatGPT R2 review (not self-closed).** |
| **`V3S-R1-F4`** (MEDIUM / BLOCKING) | Review `#6317142618` | §5.2 (`V3-UI-02`), §7.1 (`V3-B`/`V3-C`/`V3-D`), §7.2 (#12) | Explicit 4-state machine (`INITIAL`, `VALID`, `INVALID`, `UNAVAILABLE`) with zero P2 computational diagnostics in `VALID`, synchronous stale-DOM/preview clearing & disabled exports in `INVALID`/`UNAVAILABLE`, hardcoded trusted static warnings preserved, zero payload reads in invalid state, and transition acceptance tests (`VALID→INVALID`, `INVALID→VALID`, `VALID→UNAVAILABLE`). **Awaiting independent ChatGPT R2 review (not self-closed).** |
| **`V3S-R1-L1` + Four-Slice Architecture** | Review `#6317142618` & Owner R2 Direction §8 | §1.4 (historical vision status note), §5.1, §7.1 (`V3-A`, `V3-B`, `V3-C`, `V3-D`) | Restored 4 separately gated slices (`V3-A`/`V3-B`/`V3-C`/`V3-D`); assigned functional export previews and exporters exclusively to `V3-D` (unavailable placeholder `EXPORT_UNAVAILABLE_PENDING_V3_D` in `V3-B`/`V3-C`); added explicit historical note for dated `2026-12-11` product vision snapshot without rewriting frozen contracts. **Awaiting independent ChatGPT R2 review (not self-closed).** |

---

## 9. Independent Review Acceptance Criteria (V3-Spec R2)

This R2 specification is ready for independent ChatGPT acceptance (`V3-Spec`) when:

1. Independent ChatGPT R2 review verifies that all four blocking R1 findings (`V3S-R1-F1`, `V3S-R1-F2`, `V3S-R1-F3`, `V3S-R1-F4`) and the nonblocking finding (`V3S-R1-L1`) from [Review #6317142618](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6317142618) are fully resolved alongside the owner's R2 scope reconciliation (complete P2 computational-output exclusion from V3 and four-slice `V3-A`/`V3-B`/`V3-C`/`V3-D` architecture).
2. All frozen baselines (`electrostatics_baseline.py` `97f65dfa...`, `electrostatics_numerics.py` `a29f1f3a...`, `docs/V1_SOLVER_INTEGRATION_SPEC.md` `3ccf8ae0...`, `docs/V2_FORCE_STORY_SPEC.md` `7d4b66be...`), active P2 R18 evidence (`e0058a78...` / `993ca4a6...`), all 8 historical R10–R17 artifacts, `assets/research-progress.svg`, and all `357` existing regression tests remain completely untouched; Track A remains `3/5 (60%)`, Track B `3/5 (60%)`, overall `6/10 (60%)`; `V3-A`/`V3-B`/`V3-C`/`V3-D`, `V4`, `P3`/`P4`, Explorer P2 computational-output integration, and physical construction remain explicitly `NOT AUTHORIZED`.
3. **Required Independent Acceptance Gate:** **`0 HIGH` and `0 MEDIUM/BLOCKING` findings** from independent ChatGPT R2 review before requesting a separate explicit owner merge decision (and separate future owner kickoff authorization for each implementation slice).
