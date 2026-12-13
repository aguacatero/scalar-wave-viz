# V3 Design Specification — Test-Article & Experiment Planner (Revision R2 — Draft for Independent Re-Review)

- **Status:** **IN PROGRESS — DRAFT R2 SPECIFICATION FOR INDEPENDENT RE-REVIEW (NOT YET INDEPENDENTLY ACCEPTED, NOT IMPLEMENTED, NOT MERGED).**
- **Operating Mode:** `MANUAL-ONLY`
- **Draft PR:** [PR #38](https://github.com/aguacatero/scalar-wave-viz/pull/38) (`OPEN / DRAFT / UNMERGED`)
- **Specification Branch:** `docs/v3-test-article-planner-spec`
- **Prior Reviewed SHA & Governing Independent Review Remediated:**
  - R1 SHA `dc36e6b99d593965912e2231cf3b87a10b518ffb` — [ChatGPT Independent V3-Spec R1 Review #6317142618](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6317142618) (`VERDICT: REQUEST CHANGES — V3-Spec only`, `0 HIGH, 4 MEDIUM/BLOCKING [V3S-R1-F1, V3S-R1-F2, V3S-R1-F3, V3S-R1-F4], 1 LOW [V3S-R1-L1]`; GitHub `COMMENT` event treated as transport-only; all 5 findings remediated below and **awaiting independent ChatGPT R2 verification**, not self-closed).

- **Authorization Scope:** **V3-Spec Specification Development ONLY** (`V3-A`/`V3-B`/`V3-C` implementation, `V4`, `P3`/`P4` research, P2 R19, Explorer P2 quantitative integration, physical construction, and high-voltage operational execution remain **NOT AUTHORIZED**).
- **Verified `main` Baseline:** `d435789507e77f55c6b3980575f017ab513875bb` (post-PR #37 P2 documentation closeout merge; integrated `main` CI [Run 48904923002](https://github.com/aguacatero/scalar-wave-viz/actions/runs/48904923002) `success`, `357` tests passing + V1 `--check-committed` + manifest provenance `P2_R17_REMEDIATION` + R10–R17 immutability `PASS` + mandatory R18 deterministic regeneration `PASS`).
**Governing Contracts & Frozen Baselines:**
- [Scientific Charter](SCIENCE_CHARTER.md)
- [Exodus Model Contract](EXODUS_MODEL_CONTRACT.md)
- [Visual Product Vision](PROPULSION_EXPLORER_VISION.md) *(see historical status note in §1.3)*
- [Dual-Track Roadmap](ROADMAP.md)
- [Accepted V1 Solver Integration Spec R5](V1_SOLVER_INTEGRATION_SPEC.md) (frozen Git blob `3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`)
- [Accepted V2 Force Story Spec R4](V2_FORCE_STORY_SPEC.md) (frozen Git blob `7d4b66be574b937f3750d135f351d3b1e6e3f142`)
- Frozen P0 kernel `electrostatics_baseline.py` (Git blob `97f65dfa25db7730323edd5e52c98b17371fdeaa`)
- Frozen P1 kernel `electrostatics_numerics.py` (Git blob `a29f1f3a55946f33760179677dd3dbeb6a2ebde2`)
- Merged P2 R18 scoped computational baseline ([PR #11](https://github.com/aguacatero/scalar-wave-viz/pull/11) merged `548065d10b59d75a114df51b85a36cf52554526b`, canonical review [#6265903736](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6265903736); frozen active R18 evidence `docs/evidence/p2_r18_full_article_evidence.json`, canonical payload SHA-256 `e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e`, raw file SHA-256 `993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571`; all 8 historical R10–R17 artifacts preserved byte-for-byte).

**Implementation Gate:** **Do NOT begin any V3 implementation slice (`V3-A`, `V3-B`, or `V3-C`) until this specification receives independent ChatGPT acceptance (`0 HIGH, 0 MEDIUM/BLOCKING`), owner-authorized merge, AND separate explicit owner kickoff authorization for that slice.**

---

## 1. Purpose, Scope & Non-Negotiable Scientific/Safety Boundaries (`Section A`)

### 1.1 Educational Research-Planning Mission (`V3-SCOPE-01`)

V0–V2 delivered an interactive 3D Propulsion Explorer with a progressive Iceberg curriculum (`V0`–`V0.2`), validated 1D/2D P0/P1 electrostatic calculations (`V1`), and whole-device momentum ledgers, competing-mechanism comparators, and a 6-control Null-Control Laboratory (`V2`). In parallel, Track B merged the **P2 R18 scoped computational baseline** for the US11511891B2 FIG. 21 (`101.6 mm`) geometry, demonstrating transparently that physical-scale discrimination against `23.7 µN` remains **`NOT RESOLVED`** and that four critical physical parameters are omitted by the patent.

**V3 — Test-Article & Experiment Planner** defines the specification for a read-only, provenance-aware **educational research-planning interface** that answers the next logical scientific question without crossing into hardware construction or unverified propulsion claims:

> *"If a researcher wanted to design an honest, falsifiable laboratory test of the cited Exodus electrostatic geometry, which parameters are actually stated in the patent, which are estimates or assumptions, which are completely missing, why does current computational uncertainty remain unresolved at `23.7 µN`, and what null controls are required to separate ordinary laboratory artifacts from any claimed effect?"*

### 1.2 Mandatory Epistemic Distinction (`V3-SCOPE-02`)

Every V3 surface, data record, and research-outline export MUST enforce a hard, machine-verifiable boundary among three distinct epistemic realms (anchored in [docs/SCIENCE_CHARTER.md](SCIENCE_CHARTER.md)):

1. **Computational Baselines (`ESTABLISHED MODEL` — scoped numerical models only):**
   - P0 analytic parallel-plate benchmark (`N`, exact `0.0 N` net pair force).
   - P1 2D grounded-box electrostatic finite-difference model (`N/m`, signed 6-component balance).
   - P2 R18 3D conforming FIG. 21 (`101.6 mm`) electrostatic computational baseline (`NOT RESOLVED` against `23.7 µN`; `combined_uncertainty_rss_n = null`, `conservative_uncertainty_linear_n = null`). Computational acceptance is **never** experimental validation.
2. **Published Hypotheses & Unmeasured What-If Parameters (`PUBLISHED HYPOTHESIS` / `WHAT-IF PARAMETER`):**
   - Cited Exodus patent specifications and contested derivation claims (`US11511891B2` Eqs. 4–11, `US20230121805A1`, `US20240011469A1`). Patent issuance is an administrative legal grant, not physical or mathematical validation.
   - External engineering estimates (`T2`, `epsilon_r`) and modeling assumptions (`O`, `U`, `W_base`) explicitly flagged as unverified inputs.
3. **Experimental Measurements (`EXPERIMENTAL MEASUREMENT`):**
   - Strictly restricted to peer-reviewed published laboratory measurements with cited apparatus, units, uncertainty, and controls (e.g., Tajmar & Schreiber 2020, *J. Electrostat.* 107, 103477, DOI `10.1016/j.elstat.2020.103477`, null bounds `±0.3 mg ≈ ±3 µN` under studied configurations). Zero simulated outputs or patent claims may ever be labeled `EXPERIMENTAL MEASUREMENT`.

### 1.3 Traceability to Accepted `V0`–`V2` and `P0`–`P2` Baselines & Historical Vision Note (`V3-SCOPE-03`, `V3S-R1-L1`)

| Accepted Baseline | Governing Reference | Authoritative Anchor on `main@d435789507e7` | Role in V3-Spec |
| --- | --- | --- | --- |
| **P0** | [PR #5](https://github.com/aguacatero/scalar-wave-viz/pull/5) | `electrostatics_baseline.py` blob `97f65dfa25db7730323edd5e52c98b17371fdeaa` | Frozen 1D (`N`) / 2D (`N/m`) conventional electrostatics reference; untouched by V3. |
| **P1** | [PR #10](https://github.com/aguacatero/scalar-wave-viz/pull/10) | `electrostatics_numerics.py` blob `a29f1f3a55946f33760179677dd3dbeb6a2ebde2` | Frozen 2D force accounting & 3D mathematical scalar-wave checks; untouched by V3. |
| **P2 (R18)** | [PR #11](https://github.com/aguacatero/scalar-wave-viz/pull/11) / [PR #37](https://github.com/aguacatero/scalar-wave-viz/pull/37) | Merge `548065d10b59d75a114df51b85a36cf52554526b`; Review `#6265903736`; `p2_r18_full_article_evidence.json` payload `e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e` / raw `993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571` | Authoritative source of the 19-entry 5-category parameter provenance ledger and fail-closed uncertainty disclosures; solver code/evidence untouched by V3; **live Explorer P2 quantitative integration remains separately authorization-gated and NOT AUTHORIZED**. |
| **V0 / V0.1 / V0.2** | PRs `#14`, `#15`, `#18` | Merged on `main` (`3e1be18cf930eaba9b1f325d70fbf323365b7792`) | 3-panel nonblocking Iceberg UI, accessibility, responsive layout, isolated Chapter 5 scalar-wave contrast; preserved without regression. |
| **V1 (A + B1–B3 + Polish)** | PRs `#20`–`#29` | `V1_SOLVER_INTEGRATION_SPEC.md` blob `3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`; merged `8d3f36fc510fabdb0b0724ce9b241733a83657be` | 1D/2D live/offline solver transport, snapshot fidelity gate, Chapter 5 isolation; preserved without regression. |
| **V2 (Spec + V2-A + V2-B)** | PRs `#31`–`#36` | `V2_FORCE_STORY_SPEC.md` blob `7d4b66be574b937f3750d135f351d3b1e6e3f142`; merged `a0ccbd83ace7e2054619813f58ba513eb6291256` | Frozen V2 UI literal `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`), `H0`/`H1`/`H2` comparators (`H2-ION`, `H2-WIRE`, `H2-WALL`, `H2-DRIFT`), and 6-control Null-Control Lab (`NC-VAC`..`NC-ISO`); preserved without regression. |

**Historical Product Vision Status Note (`V3S-R1-L1`):** [docs/PROPULSION_EXPLORER_VISION.md](PROPULSION_EXPLORER_VISION.md) (line 70) preserves the dated `2026-12-11` post-P2 closeout snapshot (`Next authorized milestone: NONE`) prior to owner authorization of this specification-only workstream. Current live authorization (`2026-12-12`, reconciled in [README.md](../README.md), [AGENTS.md](../AGENTS.md), and [docs/ROADMAP.md](ROADMAP.md)) is strictly **`V3-Spec` ONLY**; `V3` implementation (`V3-A`/`V3-B`/`V3-C`), `V4`, `P3`/`P4`, Explorer P2 quantitative integration, and physical construction remain **NOT AUTHORIZED**. Frozen V1/V2 specifications and vision contracts are preserved without retroactive rewrite.

### 1.4 Explicit Exclusions & Hard Safety Boundaries (`V3-SCOPE-04`)

V3-Spec and every future V3 implementation slice are **strictly prohibited** from:
1. Claiming, implying, or forecasting net propellantless thrust, anomalous propulsion, electrogravitics, or physical validation of the Exodus hypothesis (`WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED` is invariant).
2. Generating or publishing physical construction instructions, machining tolerances, epoxy potting/curing recipes, CAD/STL/STEP fabrication drawings, circuit schematics, high-voltage power-supply wiring guides, or operational energization procedures.
3. Claiming or implying high-voltage electrical safety certification, laboratory compliance, or readiness for energized physical experimentation.
4. Importing or asserting P3 physical scalar-field Lagrangians, exotic-material wave-speed responses, or superheavy nuclear stability claims (`wave_3d.ipynb`, `mc_stability.ipynb`) — all P3 topics remain explicitly outside V3-Spec.
5. Integrating P2 R18 quantitative 3D force predictions into the live V0–V2 Explorer force ledgers or altering V2's frozen `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) UI contract (separate explicit owner authorization required).

---

## 2. Deterministic Parameter Provenance Architecture (`Section B`)

### 2.1 Five-Category P2 Provenance Taxonomy & Charter Crosswalk (`V3-PROV-01`)

V3 deterministically ingests and classifies all **five** provenance categories defined in merged `exodus_patent_geometry.py` and verified in frozen `docs/evidence/p2_r18_full_article_evidence.json` (`input_geometry_and_parameter_provenance`, 19 parameters):

| # | P2 Provenance Category | Mandatory V3 UI Badge | Exact Canonical `charter_categories` (ASCII-Sorted) | Allowed Planner Value Behavior | Mandatory Limitation / Missing-Info Disclosure |
| --- | --- | --- | --- | --- | --- |
| 1 | `PATENT_EXPLICIT_VALUE` | `PATENT EXPLICIT` | `["PUBLISHED HYPOTHESIS"]` | Displays sourced SI value + exact patent citation (e.g., Col. 14 / FIG. 21). | Explicitly qualified as a *patent-stated nominal claim*, not an independently calibrated engineering tolerance or measured apparatus dimension. |
| 2 | `DERIVED_FROM_PATENT` | `DERIVED FROM PATENT` | `["PUBLISHED HYPOTHESIS"]` | Displays algebraically derived SI value + exact derivation formula (`S1 = S + P`, `T = S1 + T1`, `M = T1`). | Inherits all upstream patent-claim and idealized-profile assumptions (e.g., untapered rectangular blade assumption for `M = T1`). |
| 3 | `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` | `EXTERNAL ESTIMATE (WHAT-IF)` | `["WHAT-IF PARAMETER"]` | Displays external engineering estimate SI value + literature/range note (`T2`, `epsilon_r`). | Mandatory `WHAT-IF PARAMETER` badge; explicitly flagged as **not specified in patent text** and unmeasured for any specific physical article. |
| 4 | `MODELING_ASSUMPTION` | `MODELING ASSUMPTION (WHAT-IF)` | `["WHAT-IF PARAMETER"]` | Displays modeling assumption SI value with explicit separation of `nominal_reference_si` vs. `fig21_r18_context_si` where they differ (`U`, `W_base`). | Mandatory `WHAT-IF PARAMETER` badge; explicitly flagged as a computational-domain assumption, not a physical apparatus specification. |
| 5 | `PATENT_OMITTED_UNKNOWN` | `OMITTED / UNKNOWN` | `["UNVERIFIED NUMERICAL OUTPUT", "WHAT-IF PARAMETER"]` | **`planner_value_si: null` STRICTLY ENFORCED.** Rendered strictly as `UNKNOWN / OMITTED IN PATENT`. | **NEVER** displays numeric `0.0` or grid-model placeholder values as a physical parameter; flags `missing_info_status: "OMITTED_IN_PATENT_UNKNOWN"` and lists physical impact on `23.7 µN` discrimination. |

### 2.2 Ironclad Unknown-Value Preservation & Context Separation Rules (`V3-PROV-02`, `V3-PROV-03`)

Direct inspection of frozen `docs/evidence/p2_r18_full_article_evidence.json` shows that the P2 finite-volume solver artifact stores numeric `consumed_value_si` / `nominal_value_si` placeholders alongside `status: "PATENT_OMITTED_UNKNOWN"` (`0.0` for `r_tip`, `tan_delta`, `wiring_geometry`; `0.0127` / `0.025` for `D_enclosure`) to record what the discretized 3D solver grid used. **Directly copying those numeric placeholders into a test-article planner would violate `SCIENCE_CHARTER.md` and silently fabricate physical specifications.**

Therefore, V3 enforces the following **deterministic projection invariants**:
1. **`V3-PROV-02` (Unknowns Stay `null`):** Whenever `source_record.status === "PATENT_OMITTED_UNKNOWN"`, the V3 planner projector MUST emit:
   - `planner_value_si: null` (never numeric `0`, `0.0`, `0.0127`, or `0.025`)
   - `display_value: "UNKNOWN / OMITTED IN PATENT"`
   - `missing_info_status: "OMITTED_IN_PATENT_UNKNOWN"`
   - `blocks_physical_specification: true`
   - Any optional read-only note recording the P2 R18 grid idealization MUST reside strictly inside the separate non-numeric field `p2_solver_idealization_note` (`idealization_scope: "SOLVER_IDEALIZATION_ONLY_NOT_PHYSICAL_SPEC"`) and MUST NEVER populate `planner_value_si` or any dimensional/electrical/BOM slot.
2. **`V3-PROV-03` (Nominal vs. R18 Context Separation):** For `MODELING_ASSUMPTION` parameters whose `nominal_value_si` and `consumed_value_si` differ in frozen R18 (`U`: `0.025 m` nominal vs `0.0127 m` at R18 `1.0x` clearance; `W_base`: `0.03 m` single-stage schematic vs `0.05715 m` 9-blade FIG. 21 span), V3 MUST populate `context_values_si` with exact `{ nominal_reference_si, fig21_r18_context_si, context_note }` and set `planner_value_si` to the FIG. 21 R18 context value (`0.0127` for `U`, `0.05715` for `W_base`) while displaying both contextual values explicitly in UI and exports.

### 2.3 Complete 19-Parameter Authoritative Ledger (Canonical Order, Directly Verified Against Frozen R18 Evidence) (`V3-PROV-04`)

The canonical array order of `parameters` in both `V3PlannerAsset` and `V3ResearchOutlineExport` is **strictly fixed** to rows `1` through `19` below (zero omissions, zero duplicates, zero extra entries, zero reordering):

| # | Symbol | Parameter Name | SI Units | Provenance Category | V3 `planner_value_si` | Exact `missing_info_status` | Patent / Source Reference & Known Limitations |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `V` | Applied voltage difference $\Delta V$ | `V` | `PATENT_EXPLICIT_VALUE` | `25000` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | Col. 14 / FIGS. 21–22 (`+25 kV` test; up to `+40 kVDC`). Ripple, ramp rate, polarity dwell, and leakage limit unspecified. |
| 2 | `P` | Blade height (distal base to proximal tip `100a`) | `m` | `PATENT_EXPLICIT_VALUE` | `0.00635` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | FIG. 5 / FIG. 21 (`0.25 in`). Manufacturing tolerance and taper profile unspecified. |
| 3 | `N` | Blade pitch / inter-blade spacing | `m` | `PATENT_EXPLICIT_VALUE` | `0.00635` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | FIG. 5 / FIG. 21 (`0.25 in` spacing). Multi-blade alignment tolerance unspecified. |
| 4 | `T1` | Blade thickness / first electrode thickness | `m` | `PATENT_EXPLICIT_VALUE` | `0.00127` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | FIG. 5 / FIG. 21 (`0.05 in thick blades 100`). Alloy, surface finish, and edge burrs unspecified. |
| 5 | `Q` | Blade length along $z$ (extrusion $L_z$) | `m` | `PATENT_EXPLICIT_VALUE` | `0.1016` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | FIG. 5 / FIG. 21 (`4.0 in` length). End-cap geometry unspecified. |
| 6 | `S` | Inter-electrode gap (`100a` to ground `102a`) | `m` | `PATENT_EXPLICIT_VALUE` | `0.00635` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | FIG. 5 / FIG. 21 (`0.25 in` gap). Thermal expansion / potting shrinkage tolerance unspecified. |
| 7 | `W_gnd` | Ground plane (second electrode `102a`) lateral width | `m` | `PATENT_EXPLICIT_VALUE` | `0.0508` | `PARTIALLY_SPECIFIED_TOLERANCES_OMITTED` | Col. 14 / FIG. 21 (`2.0 in` copper tape, tested up to `3.0 in`). Distinct from offset `O`; adhesive/edge wrap unspecified. |
| 8 | `S1` | Distal separation distance (distal base to `102a`) | `m` | `DERIVED_FROM_PATENT` | `0.0127` | `DERIVED_FROM_PATENT_NOMINALS` | FIGS. 2, 3, 5, 21 (`S1 = S + P = 0.50 in`). Inherits `S` and `P` tolerance omissions. |
| 9 | `T` | Total electrode assembly core depth along $x$ | `m` | `DERIVED_FROM_PATENT` | `0.01397` | `DERIVED_FROM_PATENT_NOMINALS` | FIGS. 2, 3, 5 (`T = S1 + T1 = 0.55 in`). Excludes outer potting/housing. |
| 10 | `M` | Width of proximal electrode tip `100a` | `m` | `DERIVED_FROM_PATENT` | `0.00127` | `DERIVED_ASSUMES_UNTAPERED_PROFILE` | FIGS. 2, 3, 5 (`M = T1` untapered). Assumes rectangular blade; tip fillet `r_tip` omitted. |
| 11 | `T2` | Second electrode (ground plane) thickness | `m` | `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` | `0.00025` | `UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE` | FIG. 21 (`copper tape`, thickness omitted in patent). External engineering estimate (`0.25 mm`, `WHAT-IF`) only. |
| 12 | `epsilon_r` | Dielectric material relative permittivity | `dimensionless` | `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` | `3.8` | `UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE` | Col. 14 / FIG. 21 (`high voltage epoxy`). Generic range `3.5–4.5` (`WHAT-IF`); formulation, dispersion, breakdown omitted. |
| 13 | `O` | Lateral electrode offset / overlap | `m` | `MODELING_ASSUMPTION` | `0` | `MODELING_ASSUMPTION_UNBOUNDED` | FIGS. 2, 3, 5 (Symbol `O`). Centered baseline (`WHAT-IF`); physical alignment tolerance unbounded. |
| 14 | `U` | Dielectric extent / enclosure clearance margin | `m` | `MODELING_ASSUMPTION` | `0.0127` *(nominal `0.025`)* | `MODELING_ASSUMPTION_UNBOUNDED` | FIGS. 2, 3, 5, 21 (`U`). `context_values_si`: `{ nominal_reference_si: 0.025, fig21_r18_context_si: 0.0127 }`; swept `1.0x–3.0x` (`89.067 mN` diagnostic swing). |
| 15 | `W_base` | Base plate lateral width (distal electrode `101a`) | `m` | `MODELING_ASSUMPTION` | `0.05715` *(schematic `0.03`)* | `MODELING_ASSUMPTION_UNBOUNDED` | FIGS. 4–8 / FIG. 21. `context_values_si`: `{ nominal_reference_si: 0.03, fig21_r18_context_si: 0.05715 }` (single-stage vs 9-blade span). |
| 16 | `r_tip` | Blade tip edge fillet radius | `m` | `PATENT_OMITTED_UNKNOWN` | **`null`** | `OMITTED_IN_PATENT_UNKNOWN` | Omitted in patent. Controls peak field $|\mathbf{E}|_{\max}$, corona inception, and edge stress singularity; `blocks_physical_specification: true`. |
| 17 | `tan_delta` | Dielectric loss tangent / bulk & surface DC conductivity | `dimensionless` | `PATENT_OMITTED_UNKNOWN` | **`null`** | `OMITTED_IN_PATENT_UNKNOWN` | Omitted in patent. Controls space-charge injection, Joule heating, dielectric relaxation, leakage; `blocks_physical_specification: true`. |
| 18 | `D_enclosure` | ITO-lined box dimensions & pendulum stand clearances | `m` | `PATENT_OMITTED_UNKNOWN` | **`null`** | `OMITTED_IN_PATENT_UNKNOWN` | FIG. 21 (`transparent box lined with ITO-coated PET`). Exact box geometry/clearances omitted; controls `H2-WALL`; `blocks_physical_specification: true`. |
| 19 | `wiring_geometry` | High-voltage lead wire routing, gauge, stiffness & feedthroughs | `m` | `PATENT_OMITTED_UNKNOWN` | **`null`** | `OMITTED_IN_PATENT_UNKNOWN` | FIG. 21 (`wire carrying V+ ... through the back`). Gauge, stiffness, insulation, routing omitted; controls `H2-WIRE`; `blocks_physical_specification: true`. |

### 2.4 Typed Parameter Record & Authoritative Integrity Binding (`V3-PROV-05`, `V3-PROV-06`, `V3S-R1-F1`)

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

interface PlannerParameterRecord {
  blocks_physical_specification: boolean;
  charter_categories: CharterCategory[]; // ASCII-sorted, unique, exact per §2.1
  context_values_si: {
    context_note: string;
    fig21_r18_context_si: number;
    nominal_reference_si: number;
  } | null;                              // Non-null ONLY on U and W_base; null on other 17 symbols
  display_value: string;                 // MUST be "UNKNOWN / OMITTED IN PATENT" iff planner_value_si === null
  known_limitations: string;
  missing_info_status: MissingInfoStatus;
  name: string;
  p2_solver_idealization_note: {
    idealization_scope: "SOLVER_IDEALIZATION_ONLY_NOT_PHYSICAL_SPEC";
    summary: string;
  } | null;
  planner_value_si: number | null;       // MUST be null iff provenance_category === "PATENT_OMITTED_UNKNOWN"
  provenance_category: P2ProvenanceCategory;
  source_citation: string;
  symbol: string;
  units: string;
}
```

**Authoritative Projection Binding Rule (`V3-PROV-06`, `V3S-R1-F1`):** Copying R18 source SHA-256 strings into a projected asset does **not** prove the projected parameter records, uncertainty numbers, or null-control links are unaltered. Therefore, future Slice `V3-A` MUST bind the complete projected `V3PlannerAsset` through **two independent layers**:
1. **Independently Pinned Projection Digest:** `scripts/generate_v3_planner_data.py` computes `projection_payload_sha256` over the canonical preimage bytes of `V3PlannerAsset` (§6.2) and emits an authoritative expected digest constant (`PINNED_V3_PLANNER_PAYLOAD_SHA256`) checked by `--check-committed` in CI and embedded directly in the read-only validator (`explorer/v3_planner_validator.js` + `tests/test_v3_planner_contracts.py`) — separate from the untrusted JSON data file.
2. **Exact Runtime Semantic & Authoritative Table Verification:** Before any render or export, the runtime validator recomputes the canonical SHA-256 of the loaded asset using a synchronous pure-JS SHA-256 (offline `file://`-compatible, zero `crypto.subtle` dependency) and compares it against `PINNED_V3_PLANNER_PAYLOAD_SHA256` **AND** independently validates all 19 parameter identities (`symbol`, `provenance_category`, `units`, `planner_value_si`, `context_values_si`, `charter_categories`, `missing_info_status`, `blocks_physical_specification`), exact uncertainty fields & all 5 raw SI diagnostic components, exact 6 null-control records & confounder links, and exact disclaimer strings. Any mismatch fails closed into `PLANNER_EVIDENCE_UNAVAILABLE_OR_INVALID` (§5.3). *(Zero validators or generators are implemented during `V3-Spec`.)*

---

## 3. Mandatory Uncertainty & Evidence Disclosures (`Section C`)

### 3.1 Authoritative R18 Evidence Verification Table (`V3-UNC-01`)

All uncertainty and qualification quantities specified in V3 are verified directly against frozen `docs/evidence/p2_r18_full_article_evidence.json` on `main@d435789507e77f55c6b3980575f017ab513875bb` (solve context `fig21_101p6mm_k3_kz3_1p0x`, canonical payload SHA-256 `e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e`, raw file SHA-256 `993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571`):

| Disclosure Field | Exact Verified R18 Value (Machine / Raw SI) | Mandatory Display Form (VALID State) | Mandatory Qualification |
| --- | --- | --- | --- |
| Physical discrimination vs. `23.7 µN` (`2.37e-5 N`) | `physical_discrimination_code: "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION"` (`is_resolved: false`, `physical_discrimination_target_n: 0.0000237`) | **`23.7 µN Discrimination: NOT RESOLVED`** | Current 3D numerical uncertainty and omitted physical parameters exceed target scale by >3 orders of magnitude. |
| Whole-body propellantless thrust | `whole_body_thrust_code: "NOT_MEASURED_NOT_ESTABLISHED"` | **`WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`** | Neither P2 computational acceptance nor V3 planning demonstrates or measures physical thrust. |
| Combined RSS uncertainty | `combined_uncertainty_rss_n: null` | **`Combined RSS Uncertainty: null`** | Must NEVER be coerced to `0` or replaced by `102.177 mN`. |
| Conservative linear uncertainty | `conservative_uncertainty_linear_n: null` | **`Conservative Linear Uncertainty: null`** | Must NEVER be coerced to `0` or replaced by `145.983 mN`. |
| Correlated numerical linear sum & governing combined uncertainty | `correlated_numerical_linear_sum_n: null`; `governing_combined_uncertainty_n: null` | **`null`** | Fail-closed due to unqualified numerical bounds and missing physical parameter model. |
| Partial diagnostic RSS | `partial_diagnostic_rss_n: 0.1021771503122416` (exact SI `N`) | **`102.177 mN` (`0.1021771503122416 N`) — PARTIAL DIAGNOSTIC ONLY (NOT A COMPLETE UNCERTAINTY BOUND)** | `partial_budget_status: "PARTIAL_KNOWN_COMPONENTS_ONLY_NOT_GATE_QUALIFYING"`; excludes unbounded missing parameters & unqualified numerical bounds. |
| Partial diagnostic linear uncertainty | `partial_diagnostic_linear_n: 0.14598344977795988` (exact SI `N`) | **`145.983 mN` (`0.14598344977795988 N`) — PARTIAL DIAGNOSTIC ONLY (NOT A COMPLETE UNCERTAINTY BOUND)** | Exact 5-component raw SI breakdown preserved in `partial_diagnostic_components_n`: `solver_linear_algebra_n = 1.0834003230839226e-10`, `discrete_momentum_closure_n = 0.003599914958431538`, `axial_grid_sensitivity_estimate_n = 0.003495895258061538`, `mesh_discretization_n = 0.04982111376973534`, `domain_clearance_n = 0.08906652568339143`. |
| Qualification mode | `qualification_mode: "PRODUCTION_STRICT_REGISTRY_CERTIFICATION"` | **`PRODUCTION_STRICT_REGISTRY_CERTIFICATION`** | Strict fail-closed registry qualification enforced. |
| Covariance exception | `covariance_exception_enabled: false` (`covariance_model_status: "NOT_SUPPLIED_CONSERVATIVE_LINEAR_ENFORCED"`) | **`COVARIANCE_EXCEPTION_ENABLED = False`** | No unverified covariance reduction permitted. |
| Budget completeness status | `uncertainty_budget_completeness_status: "INCOMPLETE_MISSING_OR_UNQUALIFIED_COMPONENTS"` | **`INCOMPLETE — 4 MISSING/UNQUALIFIED COMPONENTS`** | Exact ASCII-sorted list: `["axial_z_unqualified", "domain_clearance_unqualified", "mesh_discretization_unqualified", "missing_parameter_model_missing"]` (`missing_parameter_model_n: null`, `missing_parameter_model_is_bounded: false`). |

### 3.2 State-Scoped Disclosure Visibility & Partial-Diagnostic Separation Rules (`V3-UNC-02`, `V3S-R1-F4`)

Disclosure rendering is governed strictly by the two-state machine in §5.2 (`VALID` vs. `PLANNER_EVIDENCE_UNAVAILABLE_OR_INVALID`) with zero contradiction:
1. **In `VALID` State (`V3-UI-02A`):** Every V3 sub-view MUST render the complete, persistent, non-collapsible, non-dismissible **Validated Evidence Disclosure Banner** containing ALL six mandatory disclosures: (a) `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`, (b) `23.7 µN Discrimination: NOT RESOLVED`, (c) `Combined RSS: null | Conservative Linear: null`, (d) `Partial Diagnostic RSS: 102.177 mN (0.1021771503122416 N) | Partial Diagnostic Linear: 145.983 mN (0.14598344977795988 N) — PARTIAL DIAGNOSTIC ONLY (NOT A COMPLETE UNCERTAINTY BOUND)`, (e) `Qualification Mode: PRODUCTION_STRICT_REGISTRY_CERTIFICATION | COVARIANCE_EXCEPTION_ENABLED = False`, and (f) `SCOPED COMPUTATIONAL BASELINE ONLY — NOT EXPERIMENTAL VALIDATION`.
2. **In `PLANNER_EVIDENCE_UNAVAILABLE_OR_INVALID` State (`V3-UI-02B`):** Numeric diagnostic figures (`102.177 mN`, `145.983 mN`, or any payload-derived numbers) MUST NOT be rendered from an invalid payload and any previously rendered numeric values MUST be cleared synchronously. Trusted static non-validation and whole-body-thrust warnings plus the explicit `PLANNER_EVIDENCE_UNAVAILABLE_OR_INVALID` diagnostic status remain permanently visible (§5.2.2).
3. **Partial-Diagnostic Non-Conflation:** No UI label, tooltip, chart axis, summary prose, or export field may ever describe `102.177 mN` or `145.983 mN` as `"total uncertainty"`, `"complete bound"`, `"error bar"`, or `"combined uncertainty"`. Exact raw SI values (`0.1021771503122416 N`, `0.14598344977795988 N`) are always stored separately from rounded `mN` display strings.

### 3.3 Missing-Parameter Categories & Scientific Implications (`V3-UNC-03`)

V3 documents the four patent-omitted physical parameter categories and four unqualified/missing uncertainty components strictly as **research gaps explaining why a reliable physical test prediction cannot yet be closed** — never as fabrication or construction recipes:

| Missing / Unqualified Category | Physical / Numerical Impact on `23.7 µN` Discrimination | Research Question Required Before Physical Testing (Non-Constructional) |
| --- | --- | --- |
| **Tip Curvature (`r_tip`, `PATENT_OMITTED_UNKNOWN`)** | Sharpness governs local field enhancement $|\mathbf{E}| \propto r_{\text{tip}}^{-\alpha}$, partial discharge / corona onset (`H2-ION`), and edge Maxwell stress concentration. | What metrology-characterized tip geometry bounds corona onset below measurable leakage thresholds? |
| **Dielectric Loss & Conductivity (`tan_delta`, `PATENT_OMITTED_UNKNOWN`)** | Non-ideal dielectric leakage drives space-charge trapping, polarization hysteresis (`NC-POL`), and Joule heating (`H2-DRIFT` / `NC-DUMMY`). | What independently characterized dielectric properties (permittivity, loss tangent, volume/surface resistivity) are needed to model charge retention? |
| **Enclosure & Stand Geometry (`D_enclosure`, `PATENT_OMITTED_UNKNOWN`)** | Grounded ITO/chamber wall proximity governs image-charge coupling across Boundary A $\leftrightarrow$ B (`H2-WALL`, `NC-WALL`); `domain_clearance_n` alone exhibits `89.067 mN` unqualified diagnostic sensitivity in R18. | What calibrated chamber clearance and shielding geometry reduces Boundary B image coupling below balance resolution? |
| **HV Lead Routing & Feedthroughs (`wiring_geometry`, `PATENT_OMITTED_UNKNOWN`)** | External wires crossing Boundary A introduce geomagnetic Lorentz (`H2-WIRE`), electrostatic sag, and mechanical stiffness hysteresis (`NC-ISO`). | Can wireless/self-contained isolation (`NC-ISO`) or calibrated feedthrough nulling bound cable artifacts below `µN` levels? |
| **Unqualified 3D Numerical Components (`mesh`, `axial_z`, `domain_clearance`)** | Current 3D grid resolution (`dx = dy = 0.529 mm`, `dz = 4.233 mm`) leaves `49.821 mN` lateral mesh, `3.496 mN` axial, `89.067 mN` domain, and `3.600 mN` closure diagnostics — orders of magnitude above `23.7 µN`. | What adaptive/conformal 3D refinement and verified asymptotic convergence would be required to bound numerical error below target scale? |

### 3.4 Strict Separation from Frozen V2 UI & Explorer P2 Integration Gate (`V3-UNC-04`)

- **Frozen V2 Force Story UI:** Retains its literal `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) placeholder for 3D Exodus quantitative whole-device force across all V2 panels, ledgers, and tests. V3 MUST NOT alter `explorer/v2_force_story_data.js`, `explorer/v2_force_story_ui.js`, or V2's frozen `PENDING_SCIENTIFIC_ACCEPTANCE` contract.
- **V3 Planner Scope:** Future V3 implementation slices (`V3-A`–`V3-C`, once separately authorized) surface ONLY the read-only **parameter provenance ledger**, **fail-closed uncertainty/missing-parameter disclosures**, **null-control planning matrix**, and (in `V3-C`) **research-outline exports** inside a dedicated, segregated V3 Planner tab — **never** injecting P2 3D Newton force numbers into V1/V2 solver panels, 3D scene arrows, or whole-body force ledgers. Any future integration of P2 quantitative 3D force results into the interactive Explorer remains **separately authorization-gated and NOT AUTHORIZED**.

---

## 4. Null-Control Research Planning Matrix (`Section D`, `V3S-R1-F2` Remediated)

### 4.1 Complete Preservation of Frozen V2-B Six-Control Taxonomy & Non-Unique Inference Discipline (`V3-NC-01`)

V3 preserves verbatim all **six** accepted V2-B null controls ([docs/V2_FORCE_STORY_SPEC.md](V2_FORCE_STORY_SPEC.md) §5: `NC-VAC`, `NC-POL`, `NC-FLIP`, `NC-WALL`, `NC-DUMMY`, `NC-ISO`) and preserves strict distinctions among competing mechanisms **`H2-ION`** (atmospheric collisional corona/ion wind; never extrapolated into vacuum via $\mu \propto 1/P$), **`H2-WIRE`** (power-lead Lorentz, electrostatic lead pull, and support reactions), **`H2-WALL`** (chamber wall / enclosure image-charge coupling), and **`H2-DRIFT`** (thermal drift, outgassing, and balance/EMI systematics).

**Non-Unique Inference Principle (`V3S-R1-F2`):** **No single null control by itself uniquely identifies or rules out every competing confounder or validates `H1`.** Every control record in `V3PlannerAsset`, V3 UI, JSON/Markdown exports, and future regression tests MUST carry:
1. `non_unique_inference_qualification` (explicitly stating why the manipulation is *consistent with* or *necessary for* a given hypothesis, never uniquely diagnostic in isolation);
2. `required_co_controls` (explicit ASCII-sorted list of companion controls needed to close alternative confounder paths);
3. `uncertainty_requirement` (requiring any inferred signal or difference to exceed full combined experimental measurement uncertainty $\pm \sigma_F$); and
4. For **`NC-WALL`**, explicit `case_specific_2d_model_caveat` restoring frozen V2 §5 verbatim:
   - A measured reduction in `µN` force as grounded chamber walls move farther away — **only after** controlling radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and cable routing and **exceeding combined measurement uncertainty ($\pm \sigma_F$)** — is **consistent with** Boundary A $\leftrightarrow$ B capacitive image-charge coupling (**not uniquely diagnostic by itself**) and must be combined with thermal/dummy/isolation controls (`NC-DUMMY`, `NC-ISO`) and full uncertainty propagation.
   - The accepted P1/V2 2D `asymmetric_hv_80mm_bench` `n = 101` clearance sweep (`8.38e-2 → 1.96e-2 → 8.43e-3 N/m` across `W ∈ {0.080, 0.120, 0.160} m`) is strictly a **case-specific 2D numerical trend** — **never a universal 3D monotonicity law** across arbitrary geometries, and **never equated with 3D `µN` apparatus measurements**.

### 4.2 Hypothesis ↔ Confounder ↔ Control ↔ Missing-Parameter Traceability Matrix (Canonical Order) (`V3-NC-02`)

Canonical array order of `null_control_requirements` is **strictly fixed** to `1..6` below (zero omissions, zero duplicates, zero reordering):

| # | Control ID | Primary Confounders (ASCII-Sorted) | Linked Missing Params (ASCII-Sorted) | Observable & SI Units | Non-Unique Inference Qualification & Alternative Confounders (`V3S-R1-F2`) | Required Co-Controls & Uncertainty Requirement |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **`NC-VAC`** | `["H2-DRIFT", "H2-ION"]` | `["r_tip", "tan_delta"]` | Balance force $F_x(P) \pm \sigma_F$ (`µN`), leakage current $I(P)$ (`µA`), pressure $P$ (`Torr` / `Pa`) | Signal collapse from `760 Torr` to `< 10^-5 Torr` is **consistent with** atmospheric ion wind (`H2-ION`) and air convection, not uniquely diagnostic of a single gas mechanism; persistence in high vacuum does **not** eliminate chamber image charges (`H2-WALL`), HV cable forces (`H2-WIRE`), thermal radiation recoil, or transient outgassing bursts (`H2-DRIFT`). | Co-controls: `["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-WALL"]`. Any residual vacuum signal must exceed combined measurement uncertainty $\pm \sigma_F$ after outgassing stabilization. |
| 2 | **`NC-POL`** | `["H2-DRIFT", "H2-ION", "H2-WIRE"]` | `["r_tip", "tan_delta"]` | Polarity asymmetry $\Delta F = F(+V)-F(-V) \pm \sigma_{\Delta F}$ (`µN`), `0 V` null, $F(V)$ vs $V^2$ fit | Polarity-odd shifts are **consistent with** asymmetric corona onset (`H2-ION`), DC wire Lorentz force (`H2-WIRE`), or trapped dielectric charge (`H2-DRIFT`); conversely, polarity-even scaling ($F \propto V^2$) is shared by `H0` conventional electrostatic wall/lead attraction and `H1`, so evenness alone is **never uniquely diagnostic** of `H1`. | Co-controls: `["NC-DUMMY", "NC-ISO", "NC-VAC", "NC-WALL"]`. Requires matched $|+V|=|-V|$ supply stability, dielectric discharge rest periods, and significance above combined uncertainty $\pm \sigma_{\Delta F}$. |
| 3 | **`NC-FLIP`** | `["H2-DRIFT", "H2-WALL"]` | `["D_enclosure", "wiring_geometry"]` | Lab-frame force $F_{\text{lab}}(0^\circ)$ vs $F_{\text{lab}}(180^\circ) \pm \sigma_F$ (`µN`) | Clean sign inversion $F_{\text{lab}}(180^\circ) = -F_{\text{lab}}(0^\circ)$ is a **necessary** (not sufficient) condition for a device-fixed force; off-center chamber-wall asymmetry (`H2-WALL`), device-attached cable stiffness (`H2-WIRE`), or directional thermal outgassing (`H2-DRIFT`) can rotate partially or fully with the test article, so `NC-FLIP` alone is **not uniquely diagnostic**. | Co-controls: `["NC-DUMMY", "NC-ISO", "NC-VAC", "NC-WALL"]`. Requires identical center-of-mass, cable routing, and wall clearances before/after rotation, evaluated against combined uncertainty $\pm \sigma_F$. |
| 4 | **`NC-WALL`** | `["H2-WALL"]` | `["D_enclosure"]` | Measured balance force $F_x(d_{\text{wall}}) \pm \sigma_F$ (`µN`) vs enclosure clearance $d_{\text{wall}}$ (`m`) *(strictly separate from 2D `N/m` analogue)* | A measured reduction in `µN` force as grounded walls move farther away — **only after** controlling radiative thermal view factors, vacuum pumping conductance, stray magnetic shielding, and cable routing and **exceeding combined measurement uncertainty $\pm \sigma_F$** — is **consistent with** Boundary A $\leftrightarrow$ B capacitive image-charge coupling (**not uniquely diagnostic by itself**). Accepted P1/V2 2D `asymmetric_hv_80mm_bench` `n = 101` sweep (`8.38e-2 → 1.96e-2 → 8.43e-3 N/m` across `W ∈ {0.080, 0.120, 0.160} m`) is a **case-specific 2D numerical trend**, **never** a universal 3D monotonicity law and **never** equated with 3D `µN` measurements. | Co-controls: `["NC-DUMMY", "NC-FLIP", "NC-ISO", "NC-VAC"]`. Requires simultaneous control of thermal view factors, pumping conductance, stray magnetic shielding, feedthrough geometry, and full combined uncertainty propagation ($\pm \sigma_F$). |
| 5 | **`NC-DUMMY`** | `["H2-DRIFT", "H2-WIRE"]` | `["tan_delta", "wiring_geometry"]` | Differential force $F_{\text{asym}} - F_{\text{dummy}} \pm \sigma_{\Delta F}$ (`µN`) at matched mass, $V$, power, capacitance | Nonzero force on a symmetric dummy is **consistent with** shared Joule heating, thermal convection/outgassing, HV lead pull, or balance EMI (`H2-DRIFT`/`H2-WIRE`); conversely, a difference $F_{\text{asym}} \neq F_{\text{dummy}}$ can still arise from geometry-dependent wall coupling (`H2-WALL`) or sharp-tip corona (`H2-ION`), so `NC-DUMMY` alone is **not uniquely diagnostic** of `H1`. | Co-controls: `["NC-FLIP", "NC-ISO", "NC-VAC", "NC-WALL"]`. Dummy must match heat-dissipation spatial profile, total HV capacitance, and surface area; difference must exceed combined uncertainty $\pm \sigma_{\Delta F}$. |
| 6 | **`NC-ISO`** | `["H2-WIRE"]` | `["wiring_geometry"]` | Isolated balance force $F_{\text{isolated}} \pm \sigma_F$ (`µN`) with zero external HV/power leads crossing Boundary A | Force disappearance when external HV leads are removed is **consistent with** feedthrough Lorentz/electrostatic/stiffness artifacts (`H2-WIRE`); persistence under self-contained battery/wireless isolation does **not** eliminate chamber-wall image coupling (`H2-WALL`), thermal radiation, or internal battery thermal drift (`H2-DRIFT`), so `NC-ISO` alone is **not uniquely diagnostic**. | Co-controls: `["NC-DUMMY", "NC-FLIP", "NC-VAC", "NC-WALL"]`. Must account for added on-board mass (reduced balance sensitivity), internal heat dissipation, and full combined uncertainty $\pm \sigma_F$. |

### 4.3 Typed Null-Control Record Schema (`V3-NC-04`, `V3S-R1-F2`, `V3S-R1-F3`)

```ts
type NullControlId = "NC-VAC" | "NC-POL" | "NC-FLIP" | "NC-WALL" | "NC-DUMMY" | "NC-ISO";
type ConfounderId = "H2-DRIFT" | "H2-ION" | "H2-WALL" | "H2-WIRE";

interface NullControlPlanRecord {
  case_specific_2d_model_caveat: string | null; // Mandatory non-null verbatim V2 §5 caveat on NC-WALL; null on others
  control_id: NullControlId;
  control_name: string;
  h0_prediction: string;
  h1_prediction: string;
  h2_confounder_signature: string;
  linked_missing_parameters: string[];          // ASCII-sorted subset of the 4 PATENT_OMITTED_UNKNOWN symbols
  non_unique_inference_qualification: string;   // Mandatory non-empty non-unique inference warning on ALL 6 controls
  observable_and_units: string;
  pre_test_evidence_requirement: string;
  primary_confounders: ConfounderId[];          // ASCII-sorted, unique, exact per §4.2
  required_co_controls: NullControlId[];        // ASCII-sorted, unique, non-empty companion controls
  uncertainty_requirement: string;              // Mandatory combined measurement uncertainty requirement
  unresolved_question: string;
}
```

### 4.4 Non-Execution & Non-Construction Planning Guardrail (`V3-NC-03`)

The V3 Null-Control Planner strictly documents *what controls, co-controls, and uncertainty bounds are required to falsify competing hypotheses*. It MUST NOT generate lab assembly manuals, HV test-bench wiring instructions, vacuum-chamber construction blueprints, or operational execution checklists implying readiness for energized testing.

---

## 5. Educational Interface Contract & Valid-vs-Invalid State Machine (`Section E`, `V3S-R1-F1`, `V3S-R1-F4`, `V3S-R1-L1`)

### 5.1 Information Architecture, Navigation & Slice `V3-B` vs `V3-C` Boundary (`V3-UI-01`, `V3S-R1-L1`)

V3 extends the existing V0.2–V2 nonblocking 3-panel Iceberg Explorer additively by introducing a dedicated **`Test-Article Planner (V3)`** top-level panel/tab alongside existing V0–V2 controls (`Guide`, `V1 Solver`, `Force Story (V2)`), organized into four keyboard-accessible sub-views (`role="tablist"`):

1. **Sub-view 1 — Parameter Provenance Ledger (`V3-B`):** Filterable, read-only cards/table of all 19 validated P2 parameters grouped by the 5 provenance categories (`PATENT_EXPLICIT_VALUE`, `DERIVED_FROM_PATENT`, `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED`, `MODELING_ASSUMPTION`, `PATENT_OMITTED_UNKNOWN`), showing SI units, patent/source citation, `UNKNOWN / OMITTED IN PATENT` badges for null values, explicit nominal-vs-R18-context notes for `U` and `W_base`, and expandable `<details>` for `p2_solver_idealization_note` (explicitly marked non-physical).
2. **Sub-view 2 — Uncertainty & Missing-Spec Disclosures (`V3-B`):** Read-only breakdown contrasting `combined_uncertainty_rss_n = null` and `conservative_uncertainty_linear_n = null` against `PARTIAL DIAGNOSTIC ONLY` figures (`102.177 mN` RSS, `145.983 mN` linear) and all 5 raw SI contributing diagnostic components, explicitly demonstrating why `23.7 µN` discrimination remains `NOT RESOLVED` and detailing all 4 missing physical parameter categories.
3. **Sub-view 3 — Null-Control Research Planner (`V3-B`):** Read-only planning checklist binding all 6 controls (`NC-VAC`..`NC-ISO`) to competing mechanisms (`H2-ION`, `H2-WIRE`, `H2-WALL`, `H2-DRIFT`), linked missing parameters, `non_unique_inference_qualification`, `required_co_controls`, `uncertainty_requirement`, and `NC-WALL`'s verbatim `case_specific_2d_model_caveat`.
4. **Sub-view 4 — Research-Outline Export Preview (`V3-B` Placeholder vs. `V3-C` Functional Exporter — `V3S-R1-L1`):**
   - **In future Slice `V3-B`:** Sub-view 4 MUST render ONLY a static, non-functional placeholder card (`status: "EXPORT_UNAVAILABLE_PENDING_V3_C"`, displaying `"Research-outline JSON/Markdown export is unavailable in V3-B and requires separately authorized Slice V3-C"`) with **zero** exporter code, **zero** download handlers, and disabled buttons (`disabled`, `aria-disabled="true"`).
   - **In future separately authorized Slice `V3-C`:** Replaces the placeholder with validated deterministic JSON/Markdown preview and download controls (active **strictly** in `VALID` state, disabled and cleared in `PLANNER_EVIDENCE_UNAVAILABLE_OR_INVALID` state).

### 5.2 Explicit Two-State Valid-vs-Invalid Evidence Presentation Contract (`V3-UI-02`, `V3S-R1-F4`)

The V3 UI operates in **exactly one** mutually exclusive runtime state (`plannerEvidenceState: "VALID" | "PLANNER_EVIDENCE_UNAVAILABLE_OR_INVALID"`):

#### 5.2.1 `VALID` State Contract (`V3-UI-02A`)
Entered **only** after all Layer-2 authoritative validation predicates in §5.3 pass:
- Displays **only** validated records from the verified `V3PlannerAsset`.
- Renders a persistent, non-collapsible, non-dismissible **Validated Scientific Disclosure Banner** visible across **all four** V3 sub-views (desktop and mobile) containing ALL six mandatory items:
  1. `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`
  2. `23.7 µN Discrimination: NOT RESOLVED` (`NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION`)
  3. `Combined RSS Uncertainty: null | Conservative Linear Uncertainty: null`
  4. `Partial Diagnostic RSS: 102.177 mN (0.1021771503122416 N) | Partial Diagnostic Linear: 145.983 mN (0.14598344977795988 N) — PARTIAL DIAGNOSTIC ONLY (NOT A COMPLETE UNCERTAINTY BOUND)`
  5. `Qualification Mode: PRODUCTION_STRICT_REGISTRY_CERTIFICATION | COVARIANCE_EXCEPTION_ENABLED = False`
  6. `SCOPED COMPUTATIONAL BASELINE ONLY — NOT EXPERIMENTAL VALIDATION`
- Renders WCAG AA text+contrast badges for all 5 provenance categories and `UNKNOWN / OMITTED IN PATENT` (`data-value-status="OMITTED_IN_PATENT_UNKNOWN"`) for all 4 `null` parameters.
- Permits export **only** when Slice `V3-C` is separately authorized and implemented (in `V3-B`, export controls remain disabled placeholder UI).

#### 5.2.2 `PLANNER_EVIDENCE_UNAVAILABLE_OR_INVALID` State Contract (`V3-UI-02B`)
Entered immediately upon ANY validation failure at initial load OR on any runtime `VALID → PLANNER_EVIDENCE_UNAVAILABLE_OR_INVALID` revalidation transition:
- **SYNCHRONOUSLY CLEARS** all stale or untrusted numerical data, parameter cards/tables, partial diagnostic numbers (`102.177 mN`, `145.983 mN`, and all 5 component values MUST be removed from the DOM), null-control tables, and any export preview buffer.
- **DISABLES** all export controls (`disabled`, `aria-disabled="true"`) and rejects any programmatic export call fail-closed with `{ ok: false, error_code: "EXPORT_BLOCKED_INVALID_EVIDENCE" }` (zero file download or clipboard write).
- **PRESERVES** trusted static, hardcoded scientific governance warnings (sourced from immutable UI constants, NEVER read from the invalid payload):
  1. `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`
  2. `COMPUTATIONAL ACCEPTANCE IS NOT EXPERIMENTAL VALIDATION`
  3. `EXPLORER P2 QUANTITATIVE INTEGRATION: NOT AUTHORIZED`
- **DISPLAYS** an explicit, non-dismissible status banner (`data-planner-state="PLANNER_EVIDENCE_UNAVAILABLE_OR_INVALID"`) stating `PLANNER EVIDENCE UNAVAILABLE OR INVALID` alongside the deterministic machine failure code (e.g., `PROJECTION_DIGEST_MISMATCH`, `PARAMETER_TABLE_TAMPERED`, `UNKNOWN_PARAMETER_COERCED`, `UNCERTAINTY_DISCLOSURE_MISMATCH`, `NULL_CONTROL_TAMPERED`).
- **NEVER** reads or displays fallback numeric values from an invalid payload.

### 5.3 Authoritative Fail-Closed Runtime Validation Gate (`V3-UI-03`, `V3S-R1-F1`)

Before entering `VALID` state (and again immediately before generating any export in future `V3-C`), the read-only validator (`explorer/v3_planner_validator.js` / Python parity module) MUST evaluate **all seven** authoritative predicates in order; failure of **any** predicate immediately transitions to `PLANNER_EVIDENCE_UNAVAILABLE_OR_INVALID`:

1. **Strict Schema & Finite-Number Check:** Exact `schema_version === "v3.0"`, `asset_kind === "V3_PLANNER_CANONICAL_ASSET"`, exact top-level key set (zero extra/missing keys), zero non-finite numbers (`NaN`, `±Infinity`), zero booleans in numeric slots.
2. **Independently Pinned Projection Digest Binding:** Recompute SHA-256 (synchronous pure-JS / Python canonical SHA-256 over the exact preimage in §6.2) and verify exact equality against the **independently pinned** `PINNED_V3_PLANNER_PAYLOAD_SHA256` compiled into the validator module (AND equal to `asset.projection_payload_sha256`).
3. **Source Provenance Anchor Check:** Exact match on `evidence_provenance.p2_r18_canonical_payload_sha256 === "e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e"`, `p2_r18_raw_file_sha256 === "993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571"`, 40-hex lowercase `source_commit_sha`, and all 4 frozen Git blob SHA-1s (`97f65dfa...`, `a29f1f3a...`, `3ccf8ae0...`, `7d4b66be...`).
4. **Authoritative 19-Parameter Table Verification:** Exact length `19`, zero duplicate/missing/extra symbols, exact canonical symbol order (§2.3), AND exact per-symbol equality against the authoritative expected table for `provenance_category`, `units`, `charter_categories` (exact sorted array per §2.1), `planner_value_si` (strictly `null` on all 4 `PATENT_OMITTED_UNKNOWN` symbols `r_tip`, `tan_delta`, `D_enclosure`, `wiring_geometry`; exact SI values on the 15 non-omitted symbols), `display_value`, `context_values_si` (exact values on `U` and `W_base`, `null` on other 17), `missing_info_status`, and `blocks_physical_specification`.
5. **Authoritative Uncertainty & Disclosure Verification:** Exact match on `physical_discrimination_target_n === 0.0000237`, `physical_discrimination_code === "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION"`, `physical_discrimination_display === "NOT RESOLVED"`, `whole_body_thrust_code === "NOT_MEASURED_NOT_ESTABLISHED"`, `whole_body_thrust_display === "WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED"`, `combined_uncertainty_rss_n === null`, `conservative_uncertainty_linear_n === null`, `correlated_numerical_linear_sum_n === null`, `governing_combined_uncertainty_n === null`, `partial_diagnostic_rss_n === 0.1021771503122416`, `partial_diagnostic_linear_n === 0.14598344977795988`, all 5 exact SI entries in `partial_diagnostic_components_n`, `partial_budget_status === "PARTIAL_KNOWN_COMPONENTS_ONLY_NOT_GATE_QUALIFYING"`, `qualification_mode === "PRODUCTION_STRICT_REGISTRY_CERTIFICATION"`, `covariance_exception_enabled === false`, and exact sorted 4-item `missing_or_unqualified_components`.
6. **Authoritative 6-Control Linkage Verification:** Exact length `6`, exact canonical order (`NC-VAC, NC-POL, NC-FLIP, NC-WALL, NC-DUMMY, NC-ISO`), exact per-control `primary_confounders`, `linked_missing_parameters`, `required_co_controls` (all ASCII-sorted, unique), non-empty `non_unique_inference_qualification` and `uncertainty_requirement` on all 6 controls, and mandatory non-null `case_specific_2d_model_caveat` on `NC-WALL` (`null` on the other 5).
7. **Mandatory Safety & Epistemic Invariants:** Exact `mandatory_safety_and_non_construction_disclaimer` string, exact 5-element sorted `charter_categories` in `epistemic_classifications`, `v2_ui_3d_exodus_literal_preserved === "PENDING_SCIENTIFIC_ACCEPTANCE"`, and `explorer_p2_quantitative_integration_status === "NOT_AUTHORIZED"`.

### 5.4 Frozen V2 UI Contract Preservation, Unit Segregation & Accessibility (`V3-UI-04`–`V3-UI-07`)

- **`V3-UI-04` (Frozen V2 Literal Preservation):** All V2 Force Story surfaces (`explorer/v2_force_story_data.js`, `explorer/v2_force_story_ui.js`) MUST retain `p2_scientific_status: "PENDING_SCIENTIFIC_ACCEPTANCE"` and `value: null` for 3D Exodus quantitative whole-device force. V3 MUST NOT mutate V2 state or integrate P2 3D force values into V2 ledgers or 3D viewport force arrows.
- **`V3-UI-05` (Strict Dimensionality & Unit Segregation):** V3 preserves explicit separation between `1D` (`N`), `2D` (`N/m`), and `3D` schematic/planner views. No 2D `N/m` value may ever be multiplied by `Q = 0.1016 m` to synthesize a 3D force; no 1D or 2D solver numbers may appear inside V3's 3D FIG. 21 parameter provenance ledger.
- **`V3-UI-06` (V0–V2 Architecture & Chapter 5 Isolation):** Opening or switching V3 sub-views MUST NOT disrupt V0/V0.2 3D camera/picking, V1 live/offline solver state, V2 single-slot concurrency arbitration, or Chapter 5 isolated scalar-wave contrast (`V1-B3-POLISH-R1-M1`: zero `/api/v1/solve` or `/api/v1/study` traffic while wave mode is active). V3 operates 100% read-only on committed static planner metadata (zero new HTTP endpoints; fully functional under `file://`, static `http.server`, `run_explorer.py`, and `run_v1_solver.py`).
- **`V3-UI-07` (Desktop & Mobile Accessibility):** Verified at desktop `1280×860` and mobile `375×812` & `390×844` with `document.documentElement.scrollWidth - window.innerWidth <= 1`, unobstructed 3D viewport accessibility on mobile, full keyboard navigation (`Tab`, `Shift+Tab`, `Enter`/`Space`, `ArrowLeft`/`ArrowRight` on `role="tablist"`), valid `aria-selected`/`aria-controls`/`aria-expanded`/`aria-disabled`/`aria-live="polite"`, WCAG AA contrast, and zero raw LaTeX delimiters (`\frac`, `\nabla`, `\varepsilon`, `\propto`) in rendered DOM.

---

## 6. Deterministic Serialization & Research-Outline Exports (`Section F`, `V3S-R1-F3` Remediated — Specification Only)

*Note: Export code is **NOT implemented** during `V3-Spec`; this section defines the exact cross-language normative specification for future authorized Slice `V3-A` (asset serialization) and Slice `V3-C` (JSON & Markdown export).*

### 6.1 Distinct Typed Schemas & Exact `evidence_provenance` → `source_provenance` Mapping (`V3-EXP-01`)

V3 defines two distinct, strongly typed JSON schemas with **zero field-name or status-literal ambiguity**:

1. **`V3PlannerAsset` (`explorer/v3_planner_data.json` & `.js`, `asset_kind: "V3_PLANNER_CANONICAL_ASSET"`):** Committed static runtime asset generated by `V3-A`, carrying `evidence_provenance` and `projection_payload_sha256`.
2. **`V3ResearchOutlineExport` (`v3_exodus_fig21_research_outline.json`, `export_kind: "PROVISIONAL_RESEARCH_OUTLINE_NOT_MANUFACTURING_SPEC"`):** Deterministic user export generated by `V3-C` exclusively from a validated `V3PlannerAsset`, carrying `source_provenance` and `export_payload_sha256`.

**Exact 1-to-1 Provenance Block Mapping (`V3PlannerAsset.evidence_provenance` → `V3ResearchOutlineExport.source_provenance`):**

| `V3PlannerAsset.evidence_provenance` Field | `V3ResearchOutlineExport.source_provenance` Field | Exact Type & Semantics |
| --- | --- | --- |
| `repository` | `repository` | `"aguacatero/scalar-wave-viz"` (literal constant) |
| `source_commit_sha` | `source_commit_sha` | Fixed 40-char lowercase hex Git commit SHA recorded deterministically when `generate_v3_planner_data.py` generated the committed `V3PlannerAsset` (never runtime wall-clock or mutable working-tree lookup, guaranteeing identical offline `file://` and Python export bytes) |
| `v3_spec_path` | `v3_spec_path` | `"docs/V3_TEST_ARTICLE_PLANNER_SPEC.md"` |
| `v3_spec_blob_sha1` | `v3_spec_blob_sha1` | 40-char lowercase hex Git blob SHA-1 of the accepted `V3-Spec` committed at generation time |
| `p2_r18_evidence_path` | `p2_r18_evidence_path` | `"docs/evidence/p2_r18_full_article_evidence.json"` |
| `p2_r18_canonical_payload_sha256` | `p2_r18_canonical_payload_sha256` | `"e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e"` |
| `p2_r18_raw_file_sha256` | `p2_r18_raw_file_sha256` | `"993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571"` |
| `frozen_kernel_blobs` | `frozen_kernel_blobs` | Exact 4-key object: `{ "docs/V1_SOLVER_INTEGRATION_SPEC.md": "3ccf8ae0e8caa4d367d93eddd173dda98a13f00a", "docs/V2_FORCE_STORY_SPEC.md": "7d4b66be574b937f3750d135f351d3b1e6e3f142", "electrostatics_baseline.py": "97f65dfa25db7730323edd5e52c98b17371fdeaa", "electrostatics_numerics.py": "a29f1f3a55946f33760179677dd3dbeb6a2ebde2" }` |
| *(asset-level `projection_payload_sha256`)* | `planner_asset_projection_sha256` | Exact 64-hex `projection_payload_sha256` of the validated `V3PlannerAsset` from which this export was derived |

**Exact Shared Typed Blocks (Identical in BOTH `V3PlannerAsset` and `V3ResearchOutlineExport`):**
- `epistemic_classifications`: `{ "charter_categories": ["ESTABLISHED MODEL", "EXPERIMENTAL MEASUREMENT", "PUBLISHED HYPOTHESIS", "UNVERIFIED NUMERICAL OUTPUT", "WHAT-IF PARAMETER"], "chatgpt_review_is_not_independent_solver_execution": true, "computational_acceptance_is_not_experimental_validation": true, "explorer_p2_quantitative_integration_status": "NOT_AUTHORIZED", "governing_charter": "docs/SCIENCE_CHARTER.md", "v2_ui_3d_exodus_literal_preserved": "PENDING_SCIENTIFIC_ACCEPTANCE" }`
- `uncertainty_and_evidence_disclosures`:
  ```json
  {
    "combined_uncertainty_rss_n": null,
    "conservative_uncertainty_linear_n": null,
    "correlated_numerical_linear_sum_n": null,
    "covariance_exception_enabled": false,
    "covariance_model_status": "NOT_SUPPLIED_CONSERVATIVE_LINEAR_ENFORCED",
    "governing_combined_uncertainty_n": null,
    "missing_or_unqualified_components": [
      "axial_z_unqualified",
      "domain_clearance_unqualified",
      "mesh_discretization_unqualified",
      "missing_parameter_model_missing"
    ],
    "missing_parameter_model_is_bounded": false,
    "missing_parameter_model_n": null,
    "partial_budget_status": "PARTIAL_KNOWN_COMPONENTS_ONLY_NOT_GATE_QUALIFYING",
    "partial_diagnostic_caveat": "Partial known components only; excludes unbounded missing parameters and unqualified numerical bounds. Never a complete uncertainty bound.",
    "partial_diagnostic_components_n": {
      "axial_grid_sensitivity_estimate_n": 0.003495895258061538,
      "discrete_momentum_closure_n": 0.003599914958431538,
      "domain_clearance_n": 0.08906652568339143,
      "mesh_discretization_n": 0.04982111376973534,
      "solver_linear_algebra_n": 1.0834003230839226e-10
    },
    "partial_diagnostic_linear_display": "145.983 mN",
    "partial_diagnostic_linear_n": 0.14598344977795988,
    "partial_diagnostic_rss_display": "102.177 mN",
    "partial_diagnostic_rss_n": 0.1021771503122416,
    "physical_discrimination_code": "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION",
    "physical_discrimination_display": "NOT RESOLVED",
    "physical_discrimination_target_display": "23.7 µN",
    "physical_discrimination_target_n": 0.0000237,
    "qualification_mode": "PRODUCTION_STRICT_REGISTRY_CERTIFICATION",
    "uncertainty_budget_completeness_status": "INCOMPLETE_MISSING_OR_UNQUALIFIED_COMPONENTS",
    "whole_body_thrust_code": "NOT_MEASURED_NOT_ESTABLISHED",
    "whole_body_thrust_display": "WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED"
  }
  ```
- `parameters`: Exact 19-element array of typed `PlannerParameterRecord` objects (§2.4) in fixed canonical order (§2.3).
- `null_control_requirements`: Exact 6-element array of typed `NullControlPlanRecord` objects (§4.3) in fixed canonical order (§4.2).
- `mandatory_safety_and_non_construction_disclaimer`: Exact verbatim string:
  `"PROVISIONAL RESEARCH OUTLINE ONLY — NOT A MANUFACTURING SPECIFICATION, FABRICATION DRAWING, OPERATIONAL HIGH-VOLTAGE PROCEDURE, OR SAFETY CERTIFICATION. High-voltage electrostatic apparatuses (e.g., 25–40 kVDC) present severe lethal shock, arc-flash, stored-energy capacitor discharge, X-ray/corona ozone, and dielectric-breakdown hazards. Any future physical laboratory evaluation requires independent qualified electrical-engineering, mechanical, and institutional laboratory/high-voltage safety review and approval. Whole-body thrust is NOT MEASURED / NOT ESTABLISHED."`

### 6.2 Normative Cross-Language Canonical JSON Serialization & Digest Preimage (`V3-CANON-01`, `V3S-R1-F3`)

To guarantee **exact byte-for-byte and SHA-256 identity between Python 3.12 and browser JavaScript (V8/Chromium)**, all canonical JSON serialization MUST obey every rule below:

1. **Encoding & Line Endings:** UTF-8 without BOM; Unix LF (`\n`, `0x0A`) only; `2`-space indentation; single space after `:`; no trailing spaces; exactly one trailing `\n`.
2. **Unicode Escaping:** All strings MUST be Unicode **NFC-normalized**. Printable Unicode code points `>= U+0020` (e.g., `µ`, `±`, `—`, `°`, `×`, `↔`, `→`) MUST be emitted as raw UTF-8 characters (NOT `\uXXXX` escapes — Python `ensure_ascii=False` matching JS `JSON.stringify`). Escape ONLY `"`, `\`, `\b`, `\f`, `\n`, `\r`, `\t`, and control characters `U+0000..U+001F` as lowercase `\u00xx`.
3. **Finite-Only Numeric Policy & Exact ECMA-262 / JCS Number Canonicalization:**
   - Reject `NaN`, `+Infinity`, `-Infinity`, and booleans in numeric slots (fail closed!).
   - Normalize `-0.0` and `0.0` to `"0"` (never `"-0"` or `"0.0"`).
   - For finite nonzero numbers $x$, format identically to ECMA-262 §6.1.6.1.20 (`Number.prototype.toString(10)` / RFC 8785 JCS):
     - Use the shortest IEEE-754 double round-trip decimal significand.
     - If $x$ is an exact integer with $|x| < 10^{21}$, emit plain integer digits with **no `.0` suffix** (e.g., `25000.0` → `"25000"`).
     - If $10^{-6} \le |x| < 10^{21}$ (non-integer), emit plain fixed decimal without trailing fractional zeros (e.g., `2.37e-5` → `"0.0000237"`, `0.00635` → `"0.00635"`).
     - If $|x| < 10^{-6}$ or $|x| \ge 10^{21}$, emit lowercase `e` scientific notation with explicit sign (`e+` or `e-`) and **no leading zero padding** on the exponent (e.g., `1.0834003230839226e-10` → `"1.0834003230839226e-10"`, `1e-7` → `"1e-7"` — never `"1e-07"`!).
   - *Implementation note for future `V3-A`/`V3-C`:* Browser JS `JSON.stringify` satisfies this rule natively on finite IEEE-754 numbers (after normalizing `-0` to `0`); Python MUST use an explicit canonical formatter rather than raw `json.dumps` so Python never emits `0.0`, `25000.0`, `2.37e-05`, or `1e-07`.
4. **Object Key Ordering:** Lexicographic ascending code-unit order at every object nesting level (`sort_keys=True` in Python; sorted `Object.keys()` recursion in JS).
5. **Array Ordering:**
   - Fixed-schema arrays (`parameters` [19], `null_control_requirements` [6]) MUST preserve exact canonical order (§2.3, §4.2); validators MUST reject any permutation rather than silently sorting tampered records.
   - Set-valued string arrays (`charter_categories`, `primary_confounders`, `linked_missing_parameters`, `required_co_controls`, `missing_or_unqualified_components`) MUST be strictly sorted in ascending ASCII order with zero duplicates; validators MUST reject unsorted or duplicate arrays.
6. **Exact Digest Preimage:**
   - For `V3PlannerAsset`: `projection_payload_sha256` = lowercase 64-hex SHA-256 of the canonical UTF-8 JSON bytes (rules 1–5 above) of the object **with the top-level `projection_payload_sha256` key omitted**.
   - For `V3ResearchOutlineExport`: `export_payload_sha256` = lowercase 64-hex SHA-256 of the canonical UTF-8 JSON bytes (rules 1–5 above) of the object **with the top-level `export_payload_sha256` key omitted**.

### 6.3 Deterministic Markdown Rendering Specification (`V3-EXP-02`, `V3S-R1-F3`)

Deterministic Markdown export (`v3_exodus_fig21_research_outline.md`) MUST be rendered exclusively from a validated `V3ResearchOutlineExport` object using UTF-8 (no BOM), Unix `\n`, single trailing `\n`, zero wall-clock timestamps, and exact deterministic formatting:
1. **Cell Escaping Rule:** Escape literal `|` as `\|` and collapse any internal newline to a single space inside table cells; zero trailing whitespace on any line.
2. **Exact 7 Ordered Sections:**
   - `# V3 Provisional Research Outline — US11511891B2 FIG. 21 (NOT A MANUFACTURING SPECIFICATION)` followed by blockquote containing verbatim `mandatory_safety_and_non_construction_disclaimer`.
   - `## 1. Source & Evidence Provenance` — bulleted list with backtick-wrapped exact `repository`, `source_commit_sha`, `v3_spec_path`, `v3_spec_blob_sha1`, `p2_r18_evidence_path`, `p2_r18_canonical_payload_sha256`, `p2_r18_raw_file_sha256`, `planner_asset_projection_sha256`, `export_payload_sha256`, and all 4 `frozen_kernel_blobs` in sorted key order.
   - `## 2. Mandatory Uncertainty & Evidence Disclosures` — 4-column pipe table (`Field | Machine Code / Exact Raw SI | Display Value | Qualification`) listing all disclosures from `uncertainty_and_evidence_disclosures` including both raw exact SI (`0.1021771503122416 N`, `0.14598344977795988 N`, all 5 `partial_diagnostic_components_n`) AND rounded display values (`102.177 mN`, `145.983 mN`), `null` totals, `PRODUCTION_STRICT_REGISTRY_CERTIFICATION`, and `COVARIANCE_EXCEPTION_ENABLED = False`.
   - `## 3. Parameter Provenance Ledger (19 Parameters)` — 7-column pipe table (`Symbol | Name | SI Units | Provenance Category | Planner Value (SI) | Missing-Info Status | Source & Limitations`) in exact canonical order `1..19`, rendering `UNKNOWN / OMITTED IN PATENT` whenever `planner_value_si === null` and listing both `nominal_reference_si` and `fig21_r18_context_si` for `U` and `W_base`.
   - `## 4. Discriminating Null-Control Research Plan (6 Controls)` — 7-column pipe table (`Control ID | Confounders | Linked Missing Params | Observable & Units | Non-Unique Inference Qualification | Required Co-Controls | Uncertainty & 2D Caveat`) in exact canonical order `1..6`, reproducing `NC-WALL`'s verbatim `case_specific_2d_model_caveat`.
   - `## 5. Epistemic Classifications & Governance Boundaries` — Charter 5-category list, `computational_acceptance_is_not_experimental_validation`, `chatgpt_review_is_not_independent_solver_execution`, frozen V2 `PENDING_SCIENTIFIC_ACCEPTANCE`, `explorer_p2_quantitative_integration_status: NOT_AUTHORIZED`, and explicit `P3` exclusion.
   - `## 6. Non-Construction & Safety Scope Boundary` — explicit statement of zero fabrication drawings, machining/potting recipes, HV operational procedures, or safety certification claims.

### 6.4 Specification-Level Cross-Language Golden Examples (`V3-CANON-02`, `V3S-R1-F3`)

Future Python (`V3-A`/`V3-C`) and JavaScript (`V3-A`/`V3-C`) implementations MUST pass exact byte-for-byte and SHA-256 parity tests on all six golden cases below:

| Golden Case | Input Value / Fragment | Required Canonical JSON Bytes (Exact UTF-8) | Rejected Non-Canonical / Invalid Forms |
| --- | --- | --- | --- |
| **G1 — Zero & Negative Zero** | `0.0`, `-0.0` | `0` | `0.0`, `-0`, `-0.0` |
| **G2 — Integer-Valued Float** | `25000.0` (`V`) | `25000` | `25000.0`, `2.5e4` |
| **G3 — Scientific & Fixed Threshold** | `2.37e-5`, `1e-7`, `1.0834003230839226e-10` | `0.0000237`, `1e-7`, `1.0834003230839226e-10` | `2.37e-05`, `1e-07`, `1.0834003230839226e-010` |
| **G4 — Unicode NFC** | `"23.7 µN"`, `"±3 µN"`, `"180°"`, `"A ↔ B"` | `"23.7 µN"`, `"±3 µN"`, `"180°"`, `"A ↔ B"` (raw UTF-8 bytes) | `"23.7 \u00b5N"`, `"\u00b13 \u00b5N"` (`ensure_ascii=True`) |
| **G5 — Null Unknowns & Totals** | `r_tip.planner_value_si`, `combined_uncertainty_rss_n` | `"planner_value_si": null`, `"combined_uncertainty_rss_n": null` | `0`, `0.0`, `""`, `"null"`, omitted key |
| **G6 — Array Ordering & Tamper Rejection** | Set array `["WHAT-IF PARAMETER", "PUBLISHED HYPOTHESIS"]` or swapped `[NC-POL, NC-VAC, ...]` | **REJECTED FAIL-CLOSED** by validator; canonical valid forms are `["PUBLISHED HYPOTHESIS", "WHAT-IF PARAMETER"]` and `[NC-VAC, NC-POL, NC-FLIP, NC-WALL, NC-DUMMY, NC-ISO]` | Silently accepting reordered fixed arrays or unsorted set arrays |

### 6.5 Determinism, Provenance Retention & Export Prohibitions (`V3-EXP-03`, `V3-EXP-04`)

- **`V3-EXP-03` (Zero Provenance Loss & Cross-Language Parity):** Browser JS and Python MUST produce byte-identical canonical JSON and Markdown outputs with matching SHA-256 digests (`V3-C` cross-language parity test). Visual UI filtering MUST NEVER drop hidden parameters, null controls, disclosures, or safety disclaimers from exported files.
- **`V3-EXP-04` (Strict Content Prohibitions):** Export templates and schemas MUST NOT contain CAD/machining dimensions beyond cited patent nominals, fabrication/assembly sequences, epoxy mixing/curing instructions, HV supply hookup/energization steps, vendor shopping links/part numbers presented as buildable BOMs, or safety-certification badges.

---

## 7. Future Implementation Slices, Complete Requirement Matrix & Governance Boundaries (`Section G`)

### 7.1 Proposed Independently Reviewable Future Implementation Slices *(NOT AUTHORIZED — `V3S-R1-L1` Clarified)*

*Describing these slices does **not** authorize implementing any of them. Each slice requires: (1) independent ChatGPT acceptance (`0 HIGH, 0 MEDIUM/BLOCKING`) of this `V3-Spec` and owner-authorized merge, AND (2) separate explicit owner kickoff authorization for that slice.*

| Slice ID | Proposed Scope | Proposed Deliverables (Future Only) | Strict Preservation & Slice-Boundary Rules |
| --- | --- | --- | --- |
| **`V3-A`** | **Read-Only Provenance Projector, Authoritative Validator & Committed Asset Gate** | `scripts/generate_v3_planner_data.py` (`--check-committed`), `explorer/v3_planner_data.json` & `.js`, `explorer/v3_planner_validator.js` (with independently pinned `PINNED_V3_PLANNER_PAYLOAD_SHA256` + pure-JS SHA-256), `tests/test_v3_planner_contracts.py` | Strictly reads frozen `docs/evidence/p2_r18_full_article_evidence.json`; zero modifications to P0/P1/P2 solver code, frozen specs, V1/V2 files, or R10–R18 evidence; enforces `planner_value_si: null` on all 4 `PATENT_OMITTED_UNKNOWN` entries and all 6 adversarial `V3S-R1-F1` fixtures; zero UI or exporter implementation. |
| **`V3-B`** | **Educational Test-Article Planner UI, Valid/Invalid State Machine & Accessibility** | `explorer/v3_planner_ui.js`, minimal additive tab/panel wiring in `explorer/index.html` & `explorer/explorer.css`, `tests/test_v3_browser_smoke.py` | Consumes `V3-A` asset & validator; implements Sub-views 1–3 and **non-functional `EXPORT_UNAVAILABLE_PENDING_V3_C` placeholder** in Sub-view 4 (zero premature exporter code!); enforces `VALID` vs `PLANNER_EVIDENCE_UNAVAILABLE_OR_INVALID` contracts including `VALID → INVALID` transition test; preserves frozen V2 `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`), Chapter 5 isolation, and `<= 1 px` mobile overflow. |
| **`V3-C`** | **Deterministic JSON & Markdown Research-Outline Exporters & Preview** | `v3_research_outline_export.py`, `explorer/v3_planner_export.js`, Sub-view 4 validated export preview & download wiring, cross-language byte-parity & anti-construction contract tests | Depends on merged `V3-A` & `V3-B`; implements §6 canonical JSON & Markdown exporters with exact Python-vs-JS byte & SHA-256 parity across all 6 golden cases (`G1`–`G6`), unfiltered complete export, `EXPORT_BLOCKED_INVALID_EVIDENCE` enforcement, mandatory disclaimer, and zero construction/HV operational content. |

### 7.2 Complete Specification Requirement Traceability Matrix (`31` Requirements)

| Req ID | Governing Source | Expected Behavior | Prohibited Behavior | Proposed Regression Verification | Dependencies | Acceptance Conditions |
| --- | --- | --- | --- | --- | --- | --- |
| **`V3-SCOPE-01`** | `PROPULSION_EXPLORER_VISION.md`, `ROADMAP.md` | Define read-only educational research-planning interface answering what is known, estimated, assumed, or unknown before controlled testing. | Advertising propulsion proof, hardware readiness, or experimental validation. | Spec/UI text audit & contract assertions for non-propulsion banners. | Merged V0–V2 & P0–P2 (`d4357895...`). | Zero propulsion-proof wording; clear educational planner scope. |
| **`V3-SCOPE-02`** | `SCIENCE_CHARTER.md` | Separate `ESTABLISHED MODEL`, `PUBLISHED HYPOTHESIS`, `WHAT-IF PARAMETER`, `EXPERIMENTAL MEASUREMENT`, and `UNVERIFIED NUMERICAL OUTPUT`. | Labeling computational baselines or patent claims as `EXPERIMENTAL MEASUREMENT`. | Contract test verifying valid Charter enum on every record/card/export. | `SCIENCE_CHARTER.md`. | 100% epistemic tag coverage with zero misclassifications. |
| **`V3-SCOPE-03`** | `AGENTS.md`, PR `#37` | Pin exact SHAs/blob hashes for P0/P1 kernels, V1/V2 specs, R18 active + R10–R17 historical evidence, and note historical `2026-12-11` vision date vs current `V3-Spec` scope (`V3S-R1-L1`). | Modifying frozen kernels, specs, evidence artifacts, or P2 solver logic. | Automated Git blob & SHA-256 immutability assertions + full `357+` suite. | Frozen `main@d4357895...`. | All 4 frozen blobs, R18 hashes, and R10–R17 artifacts byte-identical. |
| **`V3-SCOPE-04`** | `PROPULSION_EXPLORER_VISION.md`, Owner Auth | Exclude manufacturing drawings, machining/potting steps, operational HV procedures, HV safety certification, P3 scalar/nuclear claims, and Explorer P2 quantitative integration. | Including build steps, wiring instructions, P3 isotope/scalar-field claims, or P2 3D force arrows in Explorer. | Negative keyword/schema contract tests + adversarial review. | `V3-Spec` boundary. | Zero prohibited construction, HV operational, P3, or P2-UI leakage content. |
| **`V3-PROV-01`** | `exodus_patent_geometry.py`, R18 evidence | Handle all 5 exact P2 provenance categories deterministically with distinct UI badges and exact sorted Charter mappings. | Collapsing categories, omitting badges, or hiding `WHAT-IF PARAMETER` tags. | Contract test covering all 5 enum values and exact Charter crosswalks. | Frozen R18 (`e0058a78...`). | All 5 categories represented deterministically across asset, UI, and exports. |
| **`V3-PROV-02`** | `SCIENCE_CHARTER.md`, Auth §4B | Project all 4 `PATENT_OMITTED_UNKNOWN` parameters (`r_tip`, `tan_delta`, `D_enclosure`, `wiring_geometry`) to `planner_value_si: null` / `"UNKNOWN / OMITTED IN PATENT"`. | Copying P2 solver grid placeholders `0.0` / `0.0127` / `0.025` into `planner_value_si` or fabricating defaults. | Negative contract test rejecting any non-null `planner_value_si` on omitted parameters. | `V3-A` projector. | 4/4 `PATENT_OMITTED_UNKNOWN` entries strictly `null` in asset, DOM, and exports. |
| **`V3-PROV-03`** | Frozen R18 evidence (`U`, `W_base`) | Expose exact `context_values_si` (`nominal_reference_si` & `fig21_r18_context_si`) on `U` and `W_base`, and `null` on the other 17 parameters. | Dropping context difference or conflating 1-blade and 9-blade spans. | Contract test verifying exact `context_values_si` on `U` and `W_base` and `null` elsewhere. | `V3-A` projector. | Both contextual values explicitly preserved and validated. |
| **`V3-PROV-04`** | Frozen R18 evidence (19 entries) | Include exact 19-parameter ledger in fixed canonical order (`7` explicit, `3` derived, `2` external estimates, `3` assumptions, `4` omitted) with SI units, citations, and limitations. | Dropping, duplicating, adding, or reordering parameters. | Exact length (`19`), order, and per-symbol equality test against frozen R18 evidence. | Frozen R18 (`e0058a78...`). | Exact 19/19 ordered parity with frozen R18 provenance. |
| **`V3-PROV-05`** | `V2_FORCE_STORY_SPEC.md` pattern | Enforce strict typed `PlannerParameterRecord` schema rejecting missing/extra keys or invalid enums. | Untyped free-text blobs or missing units/source citations. | Schema validator positive + malformed-fixture tests. | `V3-A` validator. | 100% schema conformance; malformed inputs rejected fail-closed. |
| **`V3-PROV-06`** | `V3S-R1-F1` | Bind complete `V3PlannerAsset` via independently pinned `PINNED_V3_PLANNER_PAYLOAD_SHA256` in validator + full authoritative table/disclosure/control verification before render and export. | Relying solely on copied R18 source hash strings inside the untrusted asset. | Adversarial fixtures F1a–F1f (altered `V`, reclassified `r_tip`, duplicates, forged partial diagnostics, swapped control links, attacker-recomputed digest). | `V3-A` validator. | 6/6 adversarial tamper fixtures rejected fail-closed with unchanged copied R18 hashes. |
| **`V3-UNC-01`** | Frozen R18 `central_discrimination_gate_evaluation` | Preserve exact verified R18 values with strict machine-code vs display-string and raw-SI vs rounded-display separation (`NOT RESOLVED` at `23.7 µN`, `NOT MEASURED / NOT ESTABLISHED`, `null` totals, `0.1021771503122416 N` / `102.177 mN`, `0.14598344977795988 N` / `145.983 mN`, all 5 component SI values, `PRODUCTION_STRICT_REGISTRY_CERTIFICATION`, `COVARIANCE_EXCEPTION_ENABLED = False`). | Coercing `null` totals to `0`, omitting raw SI values, or conflating codes with display text. | Exact raw-SI + nullity + machine-code parity assertions against frozen R18 JSON. | Frozen R18 (`e0058a78...`). | Exact parity verified automatically against R18 evidence. |
| **`V3-UNC-02`** | Auth §4C, `V3S-R1-F4` | Enforce state-scoped disclosure rules (§3.2, §5.2): full 6-item validated disclosure banner in `VALID` state; zero payload-derived diagnostic numbers in `INVALID` state with trusted static warnings preserved; never call partial diagnostics complete bounds. | Rendering numeric diagnostics from an invalid payload, hiding `VALID` disclosures, or calling `102.177`/`145.983 mN` complete bounds. | Playwright visibility tests in `VALID` and `INVALID` states + DOM/export string checks. | `V3-B` UI & `V3-C` exports. | All 6 `VALID` disclosures permanently visible; zero invalid numbers rendered in `INVALID` state. |
| **`V3-UNC-03`** | Frozen R18 `missing_or_unqualified_components` | Document all 4 omitted physical categories and 4 missing/unqualified budget items and their impact on `23.7 µN` discrimination without construction instructions. | Converting missing specs into machining/procurement prescriptions. | Contract check for exact sorted 4-item `missing_or_unqualified_components` + anti-construction audit. | `V3-A` & `V3-B`. | Complete missing-category traceability with zero build instructions. |
| **`V3-UNC-04`** | `V2_FORCE_STORY_SPEC.md`, PR `#37` | Keep V3 planner disclosures segregated from V2 Force Story UI; never alter V2's frozen `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) literal or integrate P2 quantitative forces into Explorer ledgers. | Mutating V2 files, replacing `PENDING_SCIENTIFIC_ACCEPTANCE`, or adding P2 3D force vectors to 3D viewport. | Existing V2 contract/smoke suite + explicit zero-P2-in-V2 assertion. | Frozen V2 baseline. | V2 `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) 100% preserved. |
| **`V3-NC-01`** | `V2_FORCE_STORY_SPEC.md` §5, `V3S-R1-F2` | Preserve all 6 V2-B null controls (`NC-VAC`..`NC-ISO`), `H2-ION`/`H2-WIRE`/`H2-WALL`/`H2-DRIFT` distinctions, non-unique inference qualifications on all 6 controls, and verbatim `NC-WALL` confounder/uncertainty/case-specific-2D-trend caveats (prohibiting universal 3D monotonicity claims). | Dropping controls, implying single-control unique causal identification, vacuum-extrapolating `H2-ION`, or projecting 2D `N/m` sweeps as universal 3D laws. | Exact 6-control ID/order/linkage + `NC-WALL` non-unique/2D-caveat DOM & export assertions. | Frozen V2-B taxonomy. | All 6 controls, non-unique qualifications, and verbatim `NC-WALL` caveats preserved across asset, UI, and exports. |
| **`V3-NC-02`** | Auth §4D, `V3S-R1-F2` | Map every control to confounders, linked missing parameters, observables/units, non-unique inference qualification, required co-controls, uncertainty requirement, and pre-test evidence requirement. | Omitting controls, omitting co-controls/uncertainty requirements, or swapping confounder links. | Contract test verifying exact per-control mapping and rejecting swapped links (`F1e`). | `V3-A`, `V3-B`, `V3-C`. | 6/6 controls fully mapped with zero swapped or omitted links. |
| **`V3-NC-03`** | Auth §4D | Keep null-control planning strictly descriptive/falsification-oriented without experimental execution or construction procedures. | Embedding operational HV lab steps, wiring diagrams, or claiming executed tests. | Anti-construction & non-execution audit test. | `V3-B`, `V3-C`. | Zero experimental-execution or physical-assembly instructions. |
| **`V3-NC-04`** | `V3S-R1-F2`, `V3S-R1-F3` | Enforce complete typed `NullControlPlanRecord` schema across `V3PlannerAsset` and `V3ResearchOutlineExport`. | Placeholder strings or untyped prose arrays in JSON schemas. | Strict schema test validating every key/type on all 6 control records. | `V3-A`, `V3-C`. | 100% typed conformance across all 6 controls. |
| **`V3-UI-01`** | `V0.2`/`V2` UI, `V3S-R1-L1` | Provide 4 keyboard-accessible V3 sub-views in additive `Test-Article Planner (V3)` tab; Sub-view 4 renders `EXPORT_UNAVAILABLE_PENDING_V3_C` placeholder in `V3-B` and validated export preview only in `V3-C`. | Breaking Guide/V1/V2 tabs or implementing premature exporters in `V3-B`. | Playwright navigation & V3-B placeholder assertion + full V0–V2 smoke suite. | `V3-B` (placeholder), `V3-C` (exporter). | Zero V0–V2 regressions; crisp `V3-B`/`V3-C` boundary. |
| **`V3-UI-02`** | `V3S-R1-F4` | Enforce mutually exclusive `VALID` (`V3-UI-02A`) and `PLANNER_EVIDENCE_UNAVAILABLE_OR_INVALID` (`V3-UI-02B`) UI contracts across all 4 sub-views. | Leaving stale numbers visible on invalid transition or omitting qualification/covariance disclosures in `VALID` state. | Playwright `VALID`, `INVALID`, and live `VALID → INVALID` transition + blocked-export tests. | `V3-B`, `V3-C`. | Synchronous clear on invalidation; static warnings preserved; export blocked (`EXPORT_BLOCKED_INVALID_EVIDENCE`). |
| **`V3-UI-03`** | `V3S-R1-F1`, `V3S-R1-F4` | Execute all 7 authoritative runtime validation predicates (pinned SHA-256 + full structural/content table check) BEFORE render and BEFORE export. | Rendering or exporting unvalidated/tampered data. | Fault-injection suite covering all 6 `V3S-R1-F1` fixtures + export attempt in invalid state. | `V3-A`, `V3-B`, `V3-C`. | 100% fail-closed rejection across load, revalidation, and export attempts. |
| **`V3-UI-04`** | `V2_FORCE_STORY_SPEC.md` | Preserve frozen V2 UI literal `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) unchanged across V2 surfaces. | Overwriting V2 3D Exodus slot with P2 numbers or different literal. | Playwright check verifying V2 DOM retains `PENDING_SCIENTIFIC_ACCEPTANCE`. | Frozen V2 baseline. | Exact V2 literal unchanged before and after V3 interaction. |
| **`V3-UI-05`** | `V1` & `V2` Specs | Maintain strict segregation of 1D (`N`), 2D (`N/m`), and 3D schematic/planner representations. | Mixing `N` and `N/m` or multiplying `N/m` by `0.1016 m` to fabricate 3D `N`. | Contract + DOM unit-segregation assertions. | `V3-A`, `V3-B`. | Zero mixed-unit tables or synthesized 3D Newton projections. |
| **`V3-UI-06`** | PR `#28`, `V2-B` | Preserve Chapter 5 scalar-wave isolation (zero `/api/v1/solve` or `/api/v1/study` traffic), V1/V2 single-slot arbitration, and offline `file://` operation (pure-JS SHA-256). | Triggering live solver requests from V3 or breaking `file://` / Chapter 5 isolation. | Playwright Chapter 5 isolation (>240 ms zero-fetch) + `file://` smoke test. | `V3-B`. | Zero stray solver fetches; full offline `file://` verification. |
| **`V3-UI-07`** | `V0.1`/`V2` Accessibility | Pass desktop (`1280×860`) and mobile (`375×812`, `390×844`) layout (`<= 1 px` overflow), keyboard nav, ARIA states, and zero raw LaTeX delimiters. | Horizontal clipping on mobile, unreachable tabs, or raw `\frac`/`\varepsilon` in DOM. | Playwright responsive/keyboard/LaTeX-regex smoke tests. | `V3-B`. | `<= 1 px` overflow at 375/390/1280 px; zero console errors; zero raw LaTeX. |
| **`V3-CANON-01`** | `V3S-R1-F3` | Enforce exact UTF-8 NFC, `2`-space sorted-key JSON, ECMA-262/JCS finite-only numeric formatting, canonical array ordering, and omitted-digest SHA-256 preimage. | Relying on divergent Python/JS default float/Unicode serialization or volatile timestamps. | Cross-language Python-vs-JS golden parity suite (`G1`–`G6`) + non-finite rejection tests. | `V3-A`, `V3-C`. | Bit-for-bit identical bytes and SHA-256 across Python 3.12 and Chromium JS. |
| **`V3-CANON-02`** | `V3S-R1-F3` | Verify all 6 specification-level golden examples (`G1` zero/`-0.0`, `G2` `25000.0`, `G3` scientific threshold, `G4` Unicode NFC, `G5` `null`, `G6` reordered array rejection). | Passing unverified cross-language edge cases. | Automated golden-fixture parity test in Python & JS. | `V3-A`, `V3-C`. | 6/6 golden fixtures pass identically in Python and JS. |
| **`V3-EXP-01`** | Auth §4F, `V3S-R1-F3` | Define canonical `V3ResearchOutlineExport` JSON schema with exact `evidence_provenance → source_provenance` mapping, typed parameters, typed disclosures, typed 6 null controls, disclaimer, and `export_payload_sha256`. | Ambiguous field paths, placeholder strings, or omitted provenance/disclaimer keys. | Strict JSON schema & provenance-mapping parity tests in Python & JS. | `V3-C` (future). | Exact schema conformance and verified `export_payload_sha256`. |
| **`V3-EXP-02`** | Auth §4F, `V3S-R1-F3` | Render deterministic 7-section Markdown export exclusively from validated `V3ResearchOutlineExport` with exact cell escaping, both raw SI and rounded display diagnostics, verbatim `NC-WALL` caveat, and zero wall-clock timestamps. | JSON-vs-Markdown factual drift or nondeterministic timestamps. | Markdown parser & Python-vs-JS byte/SHA-256 parity tests. | `V3-C` (future). | Byte-identical deterministic Markdown across Python and JS. |
| **`V3-EXP-03`** | Auth §4F | Guarantee unfiltered complete export (UI filters never drop parameters, controls, or disclaimers) and cross-language SHA-256 parity. | Exporting filtered subsets missing omitted parameters or controls. | Filtered-UI export test verifying identical SHA-256 to unfiltered canonical export. | `V3-C` (future). | Identical SHA-256 regardless of active UI filter state. |
| **`V3-EXP-04`** | Auth §4F | Prohibit manufacturing instructions, fabrication drawings, HV operational steps, and safety certification claims in all exports. | Including CAD specs, potting recipes, wiring guides, or safety-certified language. | Automated anti-construction / anti-certification policy test + independent review. | `V3-C` (future). | Zero prohibited construction or operational HV guidance. |

### 7.3 Explicit Separation from Subsequent `P3` Research

Track B **P3 (Physical Scalar-Field & Nuclear Hypotheses)** — auditing and replacing legacy speculative claims in `mc_stability.ipynb` and `wave_3d.ipynb` with sourced nuclear data (NUBASE/AME/ENSDF) and requiring a formal field equation/Lagrangian, established-physics limit, dimensional consistency, and falsification test for any physical scalar-field coupling — is **strictly outside V3-Spec**. V3 plans research outlines solely around the documented electrostatic apparatus and conventional/confounder controls (`P0`–`P2`, `V0`–`V2`) and makes **zero** claims regarding physical scalar fields, Bismuth/Moscovium material responses, or nuclear stability.

---

## 8. Internal Read-Only Adversarial Audit of R1 Remediations (`Phase 3`)

*Disclaimer: This section records an internal pre-submission author audit of the R2 specification revisions against all five findings from [Review #6317142618](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6317142618). It does **NOT** self-close independent review findings or claim independent ChatGPT acceptance.*

| Finding ID | Original R1 Defect | Exact Revised Section(s) & Line Range(s) | New Normative Requirement(s) | Proposed Adversarial Regression Acceptance Criteria | Preserved Scientific Limitations |
| --- | --- | --- | --- | --- | --- |
| **`V3S-R1-F1`** (MEDIUM / BLOCKING) | §5.3 checked copied R18 source hash strings and selected fields rather than binding the complete projected asset to an independently pinned digest and exact authoritative parameter/disclosure/control tables, letting altered `V`, reclassified `r_tip`, forged partial diagnostics, or swapped control links pass. | §2.3 (L102–L126), §2.4 (L128–L180), §5.3 (L326–L336), §7.2 (L499, L512) | `V3-PROV-06`, `V3-UI-03`: Independently pinned `PINNED_V3_PLANNER_PAYLOAD_SHA256` compiled into validator (recomputed via pure-JS/Python canonical SHA-256) + exact authoritative verification of all 19 ordered parameter records, exact R18 disclosures & 5 raw SI components, and exact 6 ordered control records before render and export. | 6 negative fixtures (`F1a`–`F1f`) with unchanged copied R18 hashes: altered `V`, reclassified `r_tip` (`MODELING_ASSUMPTION`, `0.0`), duplicate/missing/extra symbols, altered partial diagnostic values or `U` context, swapped control links, and attacker-recomputed digest vs pinned digest — all 6 must fail closed. | All 19 parameters, 5 categories, 4 `null` omitted parameters, `NOT RESOLVED` at `23.7 µN`, `null` totals, qualified partial diagnostics, and frozen R18 evidence untouched. |
| **`V3S-R1-F2`** (MEDIUM / BLOCKING) | §4.2 `NC-WALL` weakened frozen V2 §5 by dropping the non-unique inference qualification ("consistent with" only after confounder controls and combined uncertainty) and case-specific 2D trend / no universal 3D monotonicity caveat. | §4.1 (L230–L240), §4.2 (L242–L253), §4.3 (L255–L277), §6.3 (L442–L453), §7.2 (L504–L507) | `V3-NC-01`, `V3-NC-02`, `V3-NC-04`: Restored verbatim V2 §5 `NC-WALL` non-unique inference, alternative-confounder control, combined uncertainty, and case-specific 2D trend caveats; added mandatory `non_unique_inference_qualification`, `required_co_controls`, and `uncertainty_requirement` across **all 6** controls so zero controls imply single-control unique identification. | Contract & DOM assertions checking `NC-WALL` retains `"consistent with"`, `"not uniquely diagnostic"`, confounder controls, combined uncertainty, and `"case-specific 2D numerical trend"` across `V3PlannerAsset`, UI, JSON, and Markdown; rejects universal 3D monotonicity wording or omitted co-controls across all 6 controls. | Strict `N/m` vs `µN` separation preserved; no single control claims physical proof of `H1`; `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED` unchanged. |
| **`V3S-R1-F3`** (MEDIUM / BLOCKING) | §6.1–§6.3 left numeric canonicalization, Unicode escaping, array ordering, digest preimage, and Markdown rendering underdetermined across Python/JS, used placeholder strings for controls, and had path/status mismatches (`evidence_provenance` vs `source_provenance`, code vs display text). | §2.3 (L102–L126), §3.1 (L185–L200), §4.3 (L255–L277), §6.1–§6.5 (L347–L472), §7.2 (L515–L520) | `V3-CANON-01`, `V3-CANON-02`, `V3-EXP-01`, `V3-EXP-02`: Separate typed `V3PlannerAsset` and `V3ResearchOutlineExport` schemas with exact 1-to-1 `evidence_provenance → source_provenance` mapping; machine codes separated from display strings; raw exact SI diagnostics separated from rounded `mN` display; typed `NullControlPlanRecord`; ECMA-262/JCS finite-only numeric & UTF-8 NFC rules; exact digest preimage; deterministic 7-section Markdown spec; 6 golden cases (`G1`–`G6`). | Cross-language Python-vs-JS byte and SHA-256 parity tests across full JSON, full Markdown, and all 6 golden fixtures (`G1`–`G6`: `0.0`/`-0.0`, `25000.0`, `2.37e-5`/`1e-7`/`1.0834e-10`, Unicode NFC, `null`, reordered array rejection) + non-finite (`NaN`/`Inf`) fail-closed rejection. | Zero export code implemented in `V3-Spec`; exact frozen R18 SI values and `null` combined totals preserved losslessly without rounding drift. |
| **`V3S-R1-F4`** (MEDIUM / BLOCKING) | §3.2 required numeric diagnostics on every view while §5.3 cleared tables on invalid evidence without specifying whether numeric disclosures survived, and §5.2 omitted qualification mode & covariance status. | §3.2 (L202–L207), §5.2 (L298–L324), §5.3 (L326–L336), §7.2 (L501, L511–L512) | `V3-UI-02A`, `V3-UI-02B`, `V3-UNC-02`: Explicit two-state `VALID` vs `PLANNER_EVIDENCE_UNAVAILABLE_OR_INVALID` contract. `VALID` shows all 6 disclosures (incl. qualification mode & covariance status) across all 4 sub-views; `INVALID` synchronously clears all numeric data/tables/previews, disables & blocks export (`EXPORT_BLOCKED_INVALID_EVIDENCE`), preserves trusted static warnings, and displays invalid status without reading numbers from invalid payload. | Playwright tests covering: (a) `VALID` state all-6-disclosure visibility on all 4 sub-views, (b) initial load with corrupted asset, (c) live `VALID → INVALID` transition clearing stale `102.177`/`145.983 mN` values while retaining static warnings, and (d) attempted export rejected fail-closed. | Trusted static non-validation and `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED` warnings remain invariant even under corrupted evidence; frozen V2 `PENDING_SCIENTIFIC_ACCEPTANCE` untouched. |
| **`V3S-R1-L1`** (LOW / NONBLOCKING) | §5.1 described Sub-view 4 export preview while §6/§7.1 deferred exporters to `V3-C`; dated `PROPULSION_EXPLORER_VISION.md` status needed explicit historical note. | §1.3 (L51–L62), §5.1 (L287–L296), §7.1 (L477–L485), §7.2 (L492, L508) | `V3-UI-01`, `V3-SCOPE-03`: Sub-view 4 in `V3-B` is explicitly restricted to a non-functional `EXPORT_UNAVAILABLE_PENDING_V3_C` placeholder; functional exporters & validated previews belong exclusively to separately authorized `V3-C`; explicit historical status note added for `2026-12-11` vision snapshot. | Playwright check in `V3-B` verifying Sub-view 4 renders unavailable placeholder with zero active export handlers; frozen V1/V2/vision contracts unchanged. | Zero premature exporter code in `V3-B`; `V3-A`/`V3-B`/`V3-C` remain `NOT AUTHORIZED`. |

---

## 9. Independent Review Acceptance Criteria (V3-Spec R2)

This R2 specification is ready for independent ChatGPT acceptance (`V3-Spec`) when:

1. Independent ChatGPT R2 review verifies that all four blocking R1 findings (`V3S-R1-F1`, `V3S-R1-F2`, `V3S-R1-F3`, `V3S-R1-F4`) and the nonblocking finding (`V3S-R1-L1`) from [Review #6317142618](https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6317142618) are fully resolved without weakening any scientific, safety, or governance boundary.
2. Authoritative runtime projection binding (`PINNED_V3_PLANNER_PAYLOAD_SHA256` + full authoritative table/disclosure/control verification), verbatim V2 `NC-WALL` non-unique inference & 2D-caveat preservation across all 6 controls, cross-language canonical JSON/Markdown serialization with golden fixtures (`G1`–`G6`), mutually exclusive `VALID` vs `PLANNER_EVIDENCE_UNAVAILABLE_OR_INVALID` presentation states, and `V3-B`/`V3-C` slice boundaries are completely and testably specified.
3. Frozen V2 UI literal `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`), all 4 frozen Git blobs (`97f65dfa...`, `a29f1f3a...`, `3ccf8ae0...`, `7d4b66be...`), active R18 evidence (`e0058a78...` / `993ca4a6...`), all 8 historical R10–R17 artifacts, and all `357` passing regression tests remain untouched; Track A remains `3/5 (60%)`, Track B `3/5 (60%)`, overall `6/10 (60%)`; `V3` implementation (`V3-A`/`V3-B`/`V3-C`), `V4`, `P3`/`P4`, Explorer P2 integration, and physical construction remain explicitly `NOT AUTHORIZED`.
4. **Required Independent Acceptance Gate:** **`0 HIGH` and `0 MEDIUM/BLOCKING` findings** from independent ChatGPT R2 review before requesting a separate explicit owner merge decision (and separate future owner kickoff authorization for any implementation slice).
