# V3 Design Specification — Test-Article & Experiment Planner (Revision R1 — Draft for Independent Review)

**Status:** **IN PROGRESS — DRAFT R1 SPECIFICATION FOR INDEPENDENT REVIEW (NOT YET INDEPENDENTLY ACCEPTED, NOT IMPLEMENTED, NOT MERGED).**  
**Operating Mode:** `MANUAL-ONLY`  
**Authorization Scope:** **V3-Spec Specification Development ONLY** (V3 implementation, V4, P3/P4 research, Explorer P2 quantitative integration, physical construction, and high-voltage operational execution remain **NOT AUTHORIZED**).  
**Specification Branch:** `docs/v3-test-article-planner-spec`  
**Verified `main` Baseline:** `d435789507e77f55c6b3980575f017ab513875bb` (post-PR #37 P2 documentation closeout merge; integrated `main` CI [Run 48904923002](https://github.com/aguacatero/scalar-wave-viz/actions/runs/48904923002) `success`, `357` tests passing + V1 `--check-committed` + manifest provenance `P2_R17_REMEDIATION` + R10–R17 immutability `PASS` + mandatory R18 deterministic regeneration `PASS`).  
**Governing Contracts & Frozen Baselines:**
- [Scientific Charter](SCIENCE_CHARTER.md)
- [Exodus Model Contract](EXODUS_MODEL_CONTRACT.md)
- [Visual Product Vision](PROPULSION_EXPLORER_VISION.md)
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

### 1.3 Traceability to Accepted `V0`–`V2` and `P0`–`P2` Baselines (`V3-SCOPE-03`)

| Accepted Baseline | Governing Reference | Authoritative Anchor on `main@d435789507e7` | Role in V3-Spec |
| --- | --- | --- | --- |
| **P0** | [PR #5](https://github.com/aguacatero/scalar-wave-viz/pull/5) | `electrostatics_baseline.py` blob `97f65dfa25db7730323edd5e52c98b17371fdeaa` | Frozen 1D (`N`) / 2D (`N/m`) conventional electrostatics reference; untouched by V3. |
| **P1** | [PR #10](https://github.com/aguacatero/scalar-wave-viz/pull/10) | `electrostatics_numerics.py` blob `a29f1f3a55946f33760179677dd3dbeb6a2ebde2` | Frozen 2D force accounting & 3D mathematical scalar-wave checks; untouched by V3. |
| **P2 (R18)** | [PR #11](https://github.com/aguacatero/scalar-wave-viz/pull/11) / [PR #37](https://github.com/aguacatero/scalar-wave-viz/pull/37) | Merge `548065d10b59d75a114df51b85a36cf52554526b`; Review `#6265903736`; `p2_r18_full_article_evidence.json` payload `e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e` / raw `993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571` | Source of the 19-entry 5-category parameter provenance ledger and fail-closed uncertainty disclosures; solver code/evidence untouched by V3; **live Explorer P2 quantitative integration remains separately authorization-gated and NOT AUTHORIZED**. |
| **V0 / V0.1 / V0.2** | PRs `#14`, `#15`, `#18` | Merged on `main` (`3e1be18cf930eaba9b1f325d70fbf323365b7792`) | 3-panel nonblocking Iceberg UI, accessibility, responsive layout, isolated Chapter 5 scalar-wave contrast; preserved without regression. |
| **V1 (A + B1–B3 + Polish)** | PRs `#20`–`#29` | `V1_SOLVER_INTEGRATION_SPEC.md` blob `3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`; merged `8d3f36fc510fabdb0b0724ce9b241733a83657be` | 1D/2D live/offline solver transport, snapshot fidelity gate, Chapter 5 isolation; preserved without regression. |
| **V2 (Spec + V2-A + V2-B)** | PRs `#31`–`#36` | `V2_FORCE_STORY_SPEC.md` blob `7d4b66be574b937f3750d135f351d3b1e6e3f142`; merged `a0ccbd83ace7e2054619813f58ba513eb6291256` | Frozen V2 UI literal `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`), `H0`/`H1`/`H2` comparators (`H2-ION`, `H2-WIRE`, `H2-WALL`, `H2-DRIFT`), and 6-control Null-Control Lab (`NC-VAC`..`NC-ISO`); preserved without regression. |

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

| # | P2 Provenance Category | Mandatory V3 UI Badge | Scientific Charter Mapping (`charter_categories`) | Allowed Planner Value Behavior | Mandatory Limitation / Missing-Info Disclosure |
| --- | --- | --- | --- | --- | --- |
| 1 | `PATENT_EXPLICIT_VALUE` | `PATENT EXPLICIT` | `["PUBLISHED HYPOTHESIS"]` | Displays sourced SI value + exact patent citation (e.g., Col. 14 / FIG. 21). | Explicitly qualified as a *patent-stated nominal claim*, not an independently calibrated engineering tolerance or measured apparatus dimension. |
| 2 | `DERIVED_FROM_PATENT` | `DERIVED FROM PATENT` | `["PUBLISHED HYPOTHESIS"]` | Displays algebraically derived SI value + exact derivation formula (e.g., `S1 = S + P`, `T = S1 + T1`, `M = T1`). | Inherits all upstream patent-claim and idealized-profile assumptions (e.g., untapered rectangular blade assumption for `M = T1`). |
| 3 | `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` | `EXTERNAL ESTIMATE (WHAT-IF)` | `["WHAT-IF PARAMETER"]` | Displays external engineering estimate SI value + literature/range note (`T2`, `epsilon_r`). | Mandatory `WHAT-IF PARAMETER` badge; explicitly flagged as **not specified in patent text** and unmeasured for any specific physical article. |
| 4 | `MODELING_ASSUMPTION` | `MODELING ASSUMPTION (WHAT-IF)` | `["WHAT-IF PARAMETER"]` | Displays modeling assumption SI value with explicit separation of `nominal_value_si` vs. `p2_r18_consumed_value_si` where they differ (`U`, `W_base`). | Mandatory `WHAT-IF PARAMETER` badge; explicitly flagged as a computational-domain assumption, not a physical apparatus specification. |
| 5 | `PATENT_OMITTED_UNKNOWN` | `OMITTED / UNKNOWN` | `["UNVERIFIED NUMERICAL OUTPUT", "WHAT-IF PARAMETER"]` *(missing input blocking physical specification)* | **`planner_value_si: null` STRICTLY ENFORCED.** Rendered strictly as `UNKNOWN / OMITTED IN PATENT`. | **NEVER** displays numeric `0.0` or grid-model placeholder values as a physical parameter; flags `missing_info_status: "OMITTED_IN_PATENT_UNKNOWN"` and lists physical impact on `23.7 µN` discrimination. |

### 2.2 Ironclad Unknown-Value Preservation Rule (`V3-PROV-02`)

Direct inspection of frozen `docs/evidence/p2_r18_full_article_evidence.json` shows that the P2 finite-volume solver artifact stores numeric `consumed_value_si` / `nominal_value_si` placeholders alongside `status: "PATENT_OMITTED_UNKNOWN"` (specifically `0.0` for `r_tip`, `tan_delta`, `wiring_geometry`, and `0.0127` / `0.025` for `D_enclosure`) to record what the discretized 3D solver grid used. **Directly copying those numeric placeholders into a test-article planner would violate `SCIENCE_CHARTER.md` and silently fabricate physical specifications.**

Therefore, V3 enforces the following **deterministic projection invariant**:
1. Whenever `source_record.status === "PATENT_OMITTED_UNKNOWN"`, the V3 planner projector MUST set:
   - `planner_value_si: null` (never numeric `0.0`, `0.0127`, or `0.025`)
   - `display_value: "UNKNOWN / OMITTED IN PATENT"`
   - `missing_info_status: "OMITTED_IN_PATENT_UNKNOWN"`
   - `blocks_physical_specification: true`
2. If an expandable research-depth note documents the P2 R18 computational idealization (e.g., *"P2 R18 solver idealized blade tip as sharp grid cells because `r_tip` is omitted in the patent"*), that note MUST live solely inside a separate, non-numeric text field `p2_solver_idealization_note` tagged `idealization_scope: "SOLVER_IDEALIZATION_ONLY_NOT_PHYSICAL_SPEC"`, and MUST NEVER populate `planner_value_si`, any BOM outline field, or any electrical/dimensional specification slot.
3. For `MODELING_ASSUMPTION` parameters whose `nominal_value_si` and `consumed_value_si` differ in frozen R18 (`U`: `0.025 m` nominal vs `0.0127 m` consumed at `1.0x` clearance; `W_base`: `0.03 m` single-stage schematic vs `0.05715 m` 9-blade FIG. 21 span), V3 MUST expose both fields with explicit labels (`nominal_reference_si` and `fig21_r18_context_si`) rather than silently dropping one or conflating single-stage and 9-blade contexts (`V3-PROV-03`).

### 2.3 Complete 19-Parameter Authoritative Ledger (Directly Verified Against Frozen R18 Evidence) (`V3-PROV-04`)

| Symbol | Parameter Name | SI Units | Provenance Category | V3 `planner_value_si` | Patent / Source Reference | Known Limitations & Missing-Info Status |
| --- | --- | --- | --- | --- | --- | --- |
| `V` | Applied voltage difference $\Delta V$ | `V` | `PATENT_EXPLICIT_VALUE` | `25000.0` *(up to `+40000` supply capability)* | Col. 14 / FIGS. 21–22 (`+25 kV` test; up to `+40 kVDC`) | Nominal test claim only; ripple, ramp rate, polarity-reversal dwell, and leakage current limit unspecified (`PARTIALLY_SPECIFIED_TOLERANCES_OMITTED`). |
| `P` | Blade height (distal base to proximal tip `100a`) | `m` | `PATENT_EXPLICIT_VALUE` | `0.00635` (`6.35 mm`) | FIG. 5 / FIG. 21 (`0.25 in`) | Nominal length only; manufacturing tolerance and taper profile unspecified (`PARTIALLY_SPECIFIED_TOLERANCES_OMITTED`). |
| `N` | Blade pitch / inter-blade spacing | `m` | `PATENT_EXPLICIT_VALUE` | `0.00635` (`6.35 mm`) | FIG. 5 / FIG. 21 (`0.25 in` spacing) | Multi-blade nominal spacing; alignment tolerance unspecified (`PARTIALLY_SPECIFIED_TOLERANCES_OMITTED`). |
| `T1` | Blade thickness / first electrode thickness | `m` | `PATENT_EXPLICIT_VALUE` | `0.00127` (`1.27 mm`) | FIG. 5 / FIG. 21 (`0.05 in thick blades 100`) | Nominal stock thickness; alloy/surface finish/edge burrs unspecified (`PARTIALLY_SPECIFIED_TOLERANCES_OMITTED`). |
| `Q` | Blade length along $z$ (extrusion $L_z$) | `m` | `PATENT_EXPLICIT_VALUE` | `0.1016` (`101.6 mm`) | FIG. 5 / FIG. 21 (`4.0 in` length) | Full declared FIG. 21 article length; end-cap geometry unspecified (`PARTIALLY_SPECIFIED_TOLERANCES_OMITTED`). |
| `S` | Inter-electrode gap (`100a` to ground `102a`) | `m` | `PATENT_EXPLICIT_VALUE` | `0.00635` (`6.35 mm`) | FIG. 5 / FIG. 21 (`0.25 in` gap) | Nominal gap; thermal expansion / dielectric shrinkage tolerance unspecified (`PARTIALLY_SPECIFIED_TOLERANCES_OMITTED`). |
| `W_gnd` | Ground plane (second electrode `102a`) lateral width | `m` | `PATENT_EXPLICIT_VALUE` | `0.0508` (`50.8 mm`, tested up to `76.2 mm`) | Col. 14 / FIG. 21 (`2.0 in` wide copper tape) | Distinct from offset `O`; adhesive thickness and edge wrap unspecified (`PARTIALLY_SPECIFIED_TOLERANCES_OMITTED`). |
| `S1` | Distal separation distance (distal base to `102a`) | `m` | `DERIVED_FROM_PATENT` | `0.0127` (`12.7 mm` = `S + P`) | FIGS. 2, 3, 5, 21 (`S1 = S + P`) | Derived algebraic sum; inherits `S` and `P` tolerance omissions (`DERIVED_FROM_PATENT_NOMINALS`). |
| `T` | Total electrode assembly core depth along $x$ | `m` | `DERIVED_FROM_PATENT` | `0.01397` (`13.97 mm` = `S1 + T1`) | FIGS. 2, 3, 5 (`T = S1 + T1`) | Derived core depth excluding outer potting/housing (`DERIVED_FROM_PATENT_NOMINALS`). |
| `M` | Width of proximal electrode tip `100a` | `m` | `DERIVED_FROM_PATENT` | `0.00127` (`1.27 mm` = `T1`) | FIGS. 2, 3, 5 (`M = T1` untapered) | Assumes rectangular untapered blade tip; actual tip chamfer/fillet omitted (`r_tip` unknown) (`DERIVED_ASSUMES_UNTAPERED_PROFILE`). |
| `T2` | Second electrode (ground plane) thickness | `m` | `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` | `0.00025` (`0.25 mm`, `WHAT-IF`) | FIG. 21 (`copper tape`, thickness unstated) | External engineering estimate only; patent omits copper foil and backing adhesive thickness (`UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE`). |
| `epsilon_r` | Dielectric material relative permittivity | `dimensionless` | `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED` | `3.8` *(generic epoxy range `3.5–4.5`, `WHAT-IF`)* | Col. 14 / FIG. 21 (`high voltage epoxy dielectric`) | Specific epoxy product, frequency/temperature dispersion, moisture absorption, and dielectric breakdown strength omitted (`UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE`). |
| `O` | Lateral electrode offset / overlap | `m` | `MODELING_ASSUMPTION` | `0.0` (`WHAT-IF`, centered baseline) | FIGS. 2, 3, 5 (Symbol `O`) | Centered symmetric alignment assumed in baseline; physical assembly misalignment not bounded (`MODELING_ASSUMPTION_UNBOUNDED`). |
| `U` | Dielectric extent / enclosure clearance margin | `m` | `MODELING_ASSUMPTION` | `0.025` nominal / `0.0127` at R18 `1.0x` context (`WHAT-IF`) | FIGS. 2, 3, 5, 21 (Symbol `U`) | Modeling clearance swept in `1.0x–3.0x` domain sensitivity studies (`89.067 mN` unqualified diagnostic swing); not a patent-bounded enclosure spec (`MODELING_ASSUMPTION_UNBOUNDED`). |
| `W_base` | Base plate lateral width (distal electrode `101a`) | `m` | `MODELING_ASSUMPTION` | `0.05715` FIG. 21 9-blade span / `0.03` single-stage schematic (`WHAT-IF`) | FIGS. 4–8 schematic / FIG. 21 9-blade span | Geometry-context dependent assumption; not explicitly dimensioned in patent text (`MODELING_ASSUMPTION_UNBOUNDED`). |
| `r_tip` | Blade tip edge fillet radius | `m` | `PATENT_OMITTED_UNKNOWN` | **`null`** (`UNKNOWN / OMITTED IN PATENT`) | Omitted in patent text | Controls peak local field $|\mathbf{E}|_{\max}$, corona inception, and edge Maxwell stress singularity; **blocks physical specification** (`OMITTED_IN_PATENT_UNKNOWN`). |
| `tan_delta` | Dielectric loss tangent / bulk & surface DC conductivity | `dimensionless` | `PATENT_OMITTED_UNKNOWN` | **`null`** (`UNKNOWN / OMITTED IN PATENT`) | Omitted in patent text | Controls space-charge injection, Joule heating, dielectric relaxation, and leakage-current artifacts; **blocks physical specification** (`OMITTED_IN_PATENT_UNKNOWN`). |
| `D_enclosure` | ITO-lined box dimensions & pendulum stand clearances | `m` | `PATENT_OMITTED_UNKNOWN` | **`null`** (`UNKNOWN / OMITTED IN PATENT`) | FIG. 21 (`transparent box lined with ITO-coated PET film`) | Controls Boundary A $\leftrightarrow$ B image-charge coupling (`H2-WALL`); exact box geometry and clearances omitted (`OMITTED_IN_PATENT_UNKNOWN`). |
| `wiring_geometry` | High-voltage lead wire routing, gauge, stiffness & feedthroughs | `m` | `PATENT_OMITTED_UNKNOWN` | **`null`** (`UNKNOWN / OMITTED IN PATENT`) | FIG. 21 (`wire carrying V+ ... through the back`) | Controls Lorentz lead forces (`H2-WIRE`), electrostatic cable pull, and mechanical suspension drag; omitted in patent (`OMITTED_IN_PATENT_UNKNOWN`). |

### 2.4 Typed Parameter Record Schema (`V3-PROV-05`)

```ts
type P2ProvenanceCategory =
  | "PATENT_EXPLICIT_VALUE"
  | "DERIVED_FROM_PATENT"
  | "EXTERNAL_ESTIMATE_FOR_UNSPECIFIED"
  | "MODELING_ASSUMPTION"
  | "PATENT_OMITTED_UNKNOWN";

type MissingInfoStatus =
  | "PARTIALLY_SPECIFIED_TOLERANCES_OMITTED"
  | "DERIVED_FROM_PATENT_NOMINALS"
  | "DERIVED_ASSUMES_UNTAPERED_PROFILE"
  | "UNSPECIFIED_IN_PATENT_EXTERNAL_ESTIMATE"
  | "MODELING_ASSUMPTION_UNBOUNDED"
  | "OMITTED_IN_PATENT_UNKNOWN";

interface PlannerParameterRecord {
  symbol: string;
  name: string;
  units: string;
  provenance_category: P2ProvenanceCategory;
  charter_categories: Array<
    "ESTABLISHED MODEL" | "PUBLISHED HYPOTHESIS" | "WHAT-IF PARAMETER" | "EXPERIMENTAL MEASUREMENT" | "UNVERIFIED NUMERICAL OUTPUT"
  >;
  planner_value_si: number | null;       // MUST be null whenever provenance_category === "PATENT_OMITTED_UNKNOWN"
  display_value: string;                 // MUST be "UNKNOWN / OMITTED IN PATENT" when planner_value_si === null
  context_values_si?: {                  // Required for MODELING_ASSUMPTION when nominal != R18 consumed (U, W_base)
    nominal_reference_si: number;
    fig21_r18_context_si: number;
    context_note: string;
  } | null;
  source_citation: string;
  known_limitations: string;
  missing_info_status: MissingInfoStatus;
  blocks_physical_specification: boolean;
  p2_solver_idealization_note: {
    idealization_scope: "SOLVER_IDEALIZATION_ONLY_NOT_PHYSICAL_SPEC";
    summary: string;
  } | null;
}
```

---

## 3. Mandatory Uncertainty & Evidence Disclosures (`Section C`)

### 3.1 Authoritative R18 Evidence Verification Table (`V3-UNC-01`)

All uncertainty and qualification quantities specified in V3 have been verified directly against frozen `docs/evidence/p2_r18_full_article_evidence.json` on `main@d435789507e77f55c6b3980575f017ab513875bb` (solve context `fig21_101p6mm_k3_kz3_1p0x`, canonical payload SHA-256 `e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e`, raw file SHA-256 `993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571`):

| Disclosure Field | Exact Verified Value (Frozen R18 Evidence) | Display Form in V3 | Mandatory Qualification |
| --- | --- | --- | --- |
| Physical discrimination vs. `23.7 µN` (`2.37e-5 N`) | `is_resolved: false`; `physical_scale_discrimination_status: "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION"` | **`23.7 µN Discrimination: NOT RESOLVED`** | Current 3D numerical uncertainty and missing physical parameters exceed target scale by >3 orders of magnitude. |
| Whole-body propellantless thrust | Governance invariant across all baselines | **`WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`** | Neither P2 computational acceptance nor V3 planning demonstrates or measures physical thrust. |
| Combined RSS uncertainty (`combined_uncertainty_rss_n` / `combined_rss_n`) | **`null`** | **`null` (Incomplete / Unqualified — Not Computable)** | Must NEVER be coerced to `0.0` or replaced by `102.177 mN`. |
| Conservative linear uncertainty (`conservative_uncertainty_linear_n` / `conservative_linear_n`) | **`null`** | **`null` (Incomplete / Unqualified — Not Computable)** | Must NEVER be coerced to `0.0` or replaced by `145.983 mN`. |
| Correlated numerical linear sum & governing combined uncertainty | `correlated_numerical_linear_sum_n: null`; `governing_combined_uncertainty_n: null` | **`null`** | Fail-closed due to unqualified numerical bounds and missing physical parameter model. |
| Partial diagnostic RSS (`known_components_partial_rss_n`) | `0.1021771503122416 N` | **`102.177 mN` (`PARTIAL DIAGNOSTIC ONLY — NOT A COMPLETE UNCERTAINTY BOUND`)** | Tagged `partial_budget_status: "PARTIAL_KNOWN_COMPONENTS_ONLY_NOT_GATE_QUALIFYING"`; excludes missing-parameter uncertainty and contains unqualified numerical estimates. |
| Partial diagnostic linear uncertainty (`known_components_partial_linear_n`) | `0.14598344977795988 N` | **`145.983 mN` (`PARTIAL DIAGNOSTIC ONLY — NOT A COMPLETE UNCERTAINTY BOUND`)** | Sum of 5 partial known terms (`solver_linear_algebra: 1.0834e-10 N`, `discrete_momentum_closure: 3.600 mN`, `axial_grid_sensitivity: 3.496 mN`, `mesh_discretization: 49.821 mN`, `domain_clearance: 89.067 mN`); **not gate-qualifying**. |
| Qualification mode | `"PRODUCTION_STRICT_REGISTRY_CERTIFICATION"` | **`PRODUCTION_STRICT_REGISTRY_CERTIFICATION`** | Strict fail-closed registry qualification enforced. |
| Covariance exception | `covariance_exception_enabled: false` (`NOT_SUPPLIED_CONSERVATIVE_LINEAR_ENFORCED`) | **`COVARIANCE_EXCEPTION_ENABLED = False`** | No unverified covariance reduction permitted. |
| Budget completeness status | `"INCOMPLETE_MISSING_OR_UNQUALIFIED_COMPONENTS"` | **`INCOMPLETE — 4 MISSING/UNQUALIFIED COMPONENTS`** | `mesh_discretization_unqualified`, `axial_z_unqualified`, `domain_clearance_unqualified`, `missing_parameter_model_missing` (`missing_parameter_model_n: null`, `missing_parameter_model_is_bounded: false`). |

### 3.2 Non-Suppressibility & Partial-Diagnostic Separation Rules (`V3-UNC-02`)

1. **Pinned Non-Suppressible Disclosure Bar:** Every V3 Planner view MUST render a persistent, non-collapsible, non-dismissible disclosure panel displaying: (a) `23.7 µN Discrimination: NOT RESOLVED`, (b) `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`, (c) `Combined RSS: null | Conservative Linear: null`, (d) `Partial Diagnostic RSS: 102.177 mN | Partial Diagnostic Linear: 145.983 mN (PARTIAL DIAGNOSTIC ONLY — NOT A COMPLETE UNCERTAINTY BOUND)`, and (e) `SCOPED COMPUTATIONAL BASELINE ONLY — NOT EXPERIMENTAL VALIDATION`.
2. **Prohibition Against Conflating Partial Diagnostics with Complete Bounds:** No UI label, tooltip, chart axis, summary prose, or export key may refer to `102.177 mN` or `145.983 mN` as `"total uncertainty"`, `"complete bound"`, `"error bar"`, or `"combined uncertainty"`. Every occurrence MUST retain the qualifier `"partial diagnostic only (excludes unbounded missing parameters & unqualified numerical components)"`.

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
- **V3 Planner Scope:** Future V3 implementation slices (`V3-A`–`V3-C`, once separately authorized) surface ONLY the read-only **parameter provenance ledger**, **fail-closed uncertainty/missing-parameter disclosures**, **null-control planning matrix**, and **research-outline exports** inside a dedicated, segregated V3 Planner tab — **never** injecting P2 3D Newton force numbers into V1/V2 solver panels, 3D scene arrows, or whole-body force ledgers. Any future integration of P2 quantitative 3D force results into the interactive Explorer remains **separately authorization-gated and NOT AUTHORIZED**.

---

## 4. Null-Control Research Planning Matrix (`Section D`)

### 4.1 Complete Preservation of V2-B Six-Control Taxonomy & H2 Distinctions (`V3-NC-01`)

V3 preserves verbatim all **six** accepted V2-B null controls ([docs/V2_FORCE_STORY_SPEC.md](V2_FORCE_STORY_SPEC.md) §5) and preserves strict distinctions among competing mechanisms **`H2-ION`** (atmospheric collisional corona/ion wind; never extrapolated to vacuum via $\mu \propto 1/P$), **`H2-WIRE`** (power-lead Lorentz, electrostatic lead pull, and support reactions), **`H2-WALL`** (chamber wall / enclosure image-charge coupling; 2D `N/m` analogue strictly separated from 3D `µN` balance measurements), and **`H2-DRIFT`** (thermal drift, outgassing, and balance/EMI systematics).

### 4.2 Hypothesis ↔ Confounder ↔ Control ↔ Missing-Parameter Traceability Matrix (`V3-NC-02`)

Every V3 planner session and every exported research outline MUST include **all six** controls (zero silent omissions permitted):

| Control ID | Primary Confounder(s) Tested | Competing Hypotheses Discriminated | Linked Omitted / Unbounded Parameters | Target Observable & SI Units | Unresolved Scientific Question | Pre-Test Evidence Requirement (Planning Only — Non-Constructional) |
| --- | --- | --- | --- | --- | --- | --- |
| **`NC-VAC`** | **`H2-ION`** (atmospheric corona/ion wind, air convection) + transient outgassing (`H2-DRIFT`) | `H0` (0 propellantless thrust; ion wind vanishes in high vacuum) vs `H1` (claimed vacuum electrostatic effect persists) vs `H2-ION` (collapses across `760 Torr → < 10^-5 Torr`) | `r_tip`, `tan_delta` | Balance force $F_x(P)$ (`µN`), leakage current $I(P)$ (`µA`), pressure $P$ (`Torr` / `Pa`) | Does any measured force persist once collisional air density drops ~7.9 orders of magnitude and transient outgassing settles? | Predeclared pressure-sweep protocol, residual gas / outgassing stabilization window, and high-vacuum leakage-current baseline (referencing Tajmar & Schreiber 2020 `±3 µN` benchmark context). |
| **`NC-POL`** | **`H2-ION`** (polarity-asymmetric corona thresholds), **`H2-WIRE`** (DC Lorentz $I \times B$ sign flip), trapped dielectric charge (`H2-DRIFT`) | `H0`/`H1` (both purely even in $V$: $F \propto V^2$, $\Delta F = F(+V)-F(-V) = 0$) vs `H2` polarity-odd artifacts | `r_tip`, `tan_delta`, `epsilon_r`, `V` | Polarity asymmetry $\Delta F$ (`µN`), $0\text{ V}$ null baseline, $F(V)$ vs $V^2$ residuals | Is any observed deflection strictly even in voltage after full dielectric discharge, or does polarity inversion reveal corona, trapped charge, or DC wire Lorentz force? | Matched $|+V| = |-V|$ supply verification, interleaved `0 V` null cycles, and predeclared dielectric discharge relaxation intervals. |
| **`NC-FLIP`** | **`H2-DRIFT`** (lab-frame thermal convection, floor tilt, pump vibration, fixed feedthrough drag), off-center **`H2-WALL`** | `H0` ($F_{\text{device}} = 0$) vs `H1` (genuine device-fixed force must invert: $F_{\text{lab}}(180^\circ) = -F_{\text{lab}}(0^\circ)$) vs `H2` lab-fixed drifts | `O`, `D_enclosure`, `wiring_geometry` | Lab-frame force $F_{\text{lab}}(0^\circ)$ vs $F_{\text{lab}}(180^\circ)$ (`µN`) | Does the measured signal reverse sign cleanly in laboratory coordinates under a 180° device rotation? | Predeclared center-of-mass, cable-routing, and chamber-wall symmetry verification before and after rotation. |
| **`NC-WALL`** | **`H2-WALL`** (Boundary A $\leftrightarrow$ B grounded chamber/ITO enclosure image-charge coupling) | `H0` ($F_{\text{wall}} \to 0$ as $d_{\text{wall}} \to \infty$) vs `H1` (internal claimed thrust invariant at large wall clearance) vs `H2-WALL` (force decays with increasing clearance) | `D_enclosure`, `U`, `W_gnd` | Measured balance force $F_x(d_{\text{wall}}) \pm \sigma_F$ (`µN`) vs clearance $d_{\text{wall}}$ (`m`) *(never equated with 2D `N/m` simulation analogue)* | Does increasing grounded-enclosure clearance reduce measured force beyond combined uncertainty while controlling thermal view factors and pumping conductance? | Predeclared multi-clearance experimental schedule paired with thermal/dummy/isolation controls (`NC-DUMMY`, `NC-ISO`); explicit non-conflation with P1/V2 2D `N/m` sweeps. |
| **`NC-DUMMY`** | **`H2-DRIFT`** (Joule heating, thermal convection, outgassing, balance EMI pickup) + shared **`H2-WIRE`** | `H0` (0 for both) vs `H1` (symmetric dummy yields $E_1^2 A_1 = E_2^2 A_2 \implies F_{\text{H1,dummy}} = 0$, asymmetric DUT differs) vs `H2` shared power/EMI artifacts | `tan_delta`, `epsilon_r`, `T2`, `W_base` | Differential force $F_{\text{asym}} - F_{\text{dummy}}$ (`µN`) at matched mass, $V$, power, and capacitance | Does a geometrically symmetric control article with matched power dissipation and capacitance reproduce the same balance signal? | Predeclared symmetric control specification matching mass, surface area, thermal dissipation profile, and capacitance. |
| **`NC-ISO`** | **`H2-WIRE`** (external HV feedthrough Lorentz force, electrostatic wire pull, cable stiffness hysteresis) | `H0` (eliminates Boundary A wire forces; only remaining wall/thermal/outgassing coupling left) vs `H1` (must persist with zero external leads) vs `H2-WIRE` (vanishes upon isolation) | `wiring_geometry`, `V` | Isolated balance force $F_{\text{isolated}}$ (`µN`) with zero external power/HV leads crossing Boundary A | Does any observed deflection disappear when external HV wiring crossing Boundary A is eliminated? | Predeclared self-contained power/telemetry isolation test plan accounting for added mass sensitivity trade-off and internal thermal-drift monitoring. |

### 4.3 Non-Execution & Non-Construction Planning Guardrail (`V3-NC-03`)

The V3 Null-Control Planner strictly documents *what controls and evidence are required to falsify competing hypotheses*. It MUST NOT generate lab assembly manuals, HV test-bench wiring instructions, vacuum-chamber construction blueprints, or operational execution checklists implying readiness for energized testing.

---

## 5. Educational Interface Contract & V0–V2 Compatibility (`Section E`)

### 5.1 Information Architecture & Navigation (`V3-UI-01`)

V3 extends the existing V0.2–V2 nonblocking 3-panel Iceberg Explorer additively by introducing a dedicated **`Test-Article Planner (V3)`** top-level panel/tab alongside existing V0–V2 controls (`Guide`, `V1 Solver`, `Force Story (V2)`), organized into four keyboard-accessible sub-views (`role="tablist"`):

1. **Sub-view 1 — Parameter Provenance Ledger:** Filterable, read-only table/cards of all 19 P2 parameters grouped by the 5 provenance categories (`PATENT_EXPLICIT_VALUE`, `DERIVED_FROM_PATENT`, `EXTERNAL_ESTIMATE_FOR_UNSPECIFIED`, `MODELING_ASSUMPTION`, `PATENT_OMITTED_UNKNOWN`), showing SI units, patent/source citation, `UNKNOWN / OMITTED IN PATENT` badges for null values, nominal-vs-R18-context notes for `U` and `W_base`, and expandable `<details>` for `p2_solver_idealization_note` (explicitly marked non-physical).
2. **Sub-view 2 — Uncertainty & Missing-Spec Disclosures:** Pinned non-suppressible evidence card contrasting `combined_uncertainty_rss_n = null` and `conservative_uncertainty_linear_n = null` against `PARTIAL DIAGNOSTIC ONLY` figures (`102.177 mN` RSS, `145.983 mN` linear) and the 5 contributing diagnostic components, explicitly demonstrating why `23.7 µN` discrimination remains `NOT RESOLVED` and listing the 4 missing physical parameter categories.
3. **Sub-view 3 — Null-Control Research Planner:** Interactive, read-only planning checklist binding all 6 controls (`NC-VAC`..`NC-ISO`) to competing mechanisms (`H2-ION`, `H2-WIRE`, `H2-WALL`, `H2-DRIFT`) and linked missing parameters, allowing learners to inspect which unresolved gaps each control addresses without altering physics outputs or omitting any control.
4. **Sub-view 4 — Research-Outline Export Preview:** Read-only preview of deterministic JSON and Markdown research-outline exports showing embedded source commit SHA, R18 evidence SHA-256, all 19 provenance records, all 6 null controls, epistemic taxonomy crosswalk, and mandatory qualified laboratory/HV safety review disclaimer.

### 5.2 Provenance Labels, Unknown Presentation & Non-Suppressible Visibility (`V3-UI-02`)

- Every parameter badge MUST pair distinct accessible text labels (`PATENT EXPLICIT`, `DERIVED FROM PATENT`, `EXTERNAL ESTIMATE (WHAT-IF)`, `MODELING ASSUMPTION (WHAT-IF)`, `OMITTED / UNKNOWN`) with WCAG AA contrast styling (never color alone).
- Every `PATENT_OMITTED_UNKNOWN` value MUST render `UNKNOWN / OMITTED IN PATENT` (`data-value-status="OMITTED_IN_PATENT_UNKNOWN"`), never `0`, `0.0`, `0 m`, or `N/A`.
- The top-level V3 Disclosure Banner (`WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`, `23.7 µN Discrimination: NOT RESOLVED`, `Combined RSS/Linear: null`, `SCOPED COMPUTATIONAL BASELINE ONLY — NOT EXPERIMENTAL VALIDATION`) MUST remain visible across all 4 V3 sub-views on both desktop and mobile viewports (zero dismiss buttons, zero collapsible wrappers).

### 5.3 Fail-Closed Evidence Integrity Contract (`V3-UI-03`)

On V3 panel initialization (and before any export generation), the V3 data loader MUST validate the bundled read-only planner data payload against five mandatory fail-closed predicates:
1. `schema_version === "v3.0"` and `evidence_provenance.canonical_payload_sha256 === "e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e"` and `raw_file_sha256 === "993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571"`.
2. Exact 19 parameters present; every `PATENT_OMITTED_UNKNOWN` entry has `planner_value_si === null`; every provenance category belongs to the exact 5-value enum.
3. Uncertainty block has `combined_uncertainty_rss_n === null`, `conservative_uncertainty_linear_n === null`, `physical_discrimination_status === "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION"`, `qualification_mode === "PRODUCTION_STRICT_REGISTRY_CERTIFICATION"`, and `covariance_exception_enabled === false`.
4. All 6 null controls (`NC-VAC`, `NC-POL`, `NC-FLIP`, `NC-WALL`, `NC-DUMMY`, `NC-ISO`) present with non-empty confounder mappings (`H2-ION`, `H2-WIRE`, `H2-WALL`, `H2-DRIFT`).
5. Mandatory qualified laboratory & high-voltage safety disclaimer string non-empty and unaltered.

If **any** predicate fails (corrupted, truncated, mismatched SHA-256, coerced `0.0` on an unknown parameter, missing control, or altered disclosure): V3 MUST **fail closed** into state `PLANNER_EVIDENCE_UNAVAILABLE_OR_INVALID`, render an explicit diagnostic error banner, clear all planner tables, disable JSON/Markdown export controls, and NEVER fabricate default parameter values or fallback numbers.

### 5.4 Frozen V2 UI Contract Preservation & Unit Segregation (`V3-UI-04`, `V3-UI-05`, `V3-UI-06`)

- **`V3-UI-04` (Frozen V2 Literal Preservation):** All V2 Force Story surfaces (`explorer/v2_force_story_data.js`, `explorer/v2_force_story_ui.js`) MUST retain `p2_scientific_status: "PENDING_SCIENTIFIC_ACCEPTANCE"` and `value: null` for 3D Exodus quantitative whole-device force. V3 MUST NOT mutate V2 state or integrate P2 3D force values into V2 ledgers or 3D viewport force arrows.
- **`V3-UI-05` (Strict Dimensionality & Unit Segregation):** V3 preserves explicit separation between `1D` (`N`), `2D` (`N/m`), and `3D` schematic/planner views. No 2D `N/m` value may ever be multiplied by `Q = 0.1016 m` to synthesize a 3D force; no 1D or 2D solver numbers may appear inside V3's 3D FIG. 21 parameter provenance ledger.
- **`V3-UI-06` (V0–V2 Architecture & Chapter 5 Isolation):** Opening or switching V3 sub-views MUST NOT disrupt V0/V0.2 3D camera/picking, V1 live/offline solver state, V2 single-slot concurrency arbitration, or Chapter 5 isolated scalar-wave contrast (`V1-B3-POLISH-R1-M1`: zero `/api/v1/solve` or `/api/v1/study` traffic while wave mode is active). V3 operates 100% read-only on committed static planner metadata (zero new HTTP endpoints required, fully functional under `file://`, static `http.server`, `run_explorer.py`, and `run_v1_solver.py`).

### 5.5 Desktop & Mobile Accessibility Requirements (`V3-UI-07`)

- Verified at desktop `1280×860` and mobile `375×812` & `390×844` with `document.documentElement.scrollWidth - window.innerWidth <= 1` (`0 px` target horizontal overflow) and unobstructed 3D viewport accessibility on mobile.
- Full keyboard navigation (`Tab`, `Shift+Tab`, `Enter`/`Space`, `ArrowLeft`/`ArrowRight` on `role="tablist"`), valid `aria-selected`, `aria-controls`, `aria-expanded`, `aria-disabled`, `aria-live="polite"` status announcements for filter/export actions, and zero raw LaTeX delimiters (`\frac`, `\nabla`, `\varepsilon`, `\propto`) in rendered DOM.

---

## 6. Deterministic Research-Outline Exports (`Section F` — Specification Only)

*Note: Export code is **NOT implemented** during `V3-Spec`; this section defines the exact contract for future authorized Slice `V3-C`.*

### 6.1 Canonical JSON Export Contract (`V3-EXP-01`)

Deterministic JSON export (`v3_exodus_fig21_research_outline.json`, UTF-8, `2`-space indent, lexicographically sorted object keys, trailing newline) MUST contain every top-level key below with zero optional omission:

```json
{
  "schema_version": "v3.0",
  "export_kind": "PROVISIONAL_RESEARCH_OUTLINE_NOT_MANUFACTURING_SPEC",
  "source_provenance": {
    "repository": "aguacatero/scalar-wave-viz",
    "source_commit_sha": "<40-char Git SHA of generating baseline>",
    "v3_spec_path": "docs/V3_TEST_ARTICLE_PLANNER_SPEC.md",
    "p2_r18_evidence_path": "docs/evidence/p2_r18_full_article_evidence.json",
    "p2_r18_canonical_payload_sha256": "e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e",
    "p2_r18_raw_file_sha256": "993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571",
    "frozen_kernel_blobs": {
      "electrostatics_baseline.py": "97f65dfa25db7730323edd5e52c98b17371fdeaa",
      "electrostatics_numerics.py": "a29f1f3a55946f33760179677dd3dbeb6a2ebde2",
      "docs/V1_SOLVER_INTEGRATION_SPEC.md": "3ccf8ae0e8caa4d367d93eddd173dda98a13f00a",
      "docs/V2_FORCE_STORY_SPEC.md": "7d4b66be574b937f3750d135f351d3b1e6e3f142"
    }
  },
  "epistemic_classifications": {
    "governing_charter": "docs/SCIENCE_CHARTER.md",
    "charter_categories": [
      "ESTABLISHED MODEL",
      "PUBLISHED HYPOTHESIS",
      "WHAT-IF PARAMETER",
      "EXPERIMENTAL MEASUREMENT",
      "UNVERIFIED NUMERICAL OUTPUT"
    ],
    "computational_acceptance_is_not_experimental_validation": true,
    "chatgpt_review_is_not_independent_solver_execution": true,
    "v2_ui_3d_exodus_literal_preserved": "PENDING_SCIENTIFIC_ACCEPTANCE",
    "explorer_p2_quantitative_integration_status": "NOT_AUTHORIZED"
  },
  "uncertainty_and_evidence_disclosures": {
    "physical_discrimination_target_un": 23.7,
    "physical_discrimination_status": "NOT RESOLVED",
    "r18_discrimination_code": "NOT_RESOLVED_AT_CURRENT_3D_GRID_RESOLUTION",
    "whole_body_thrust_status": "NOT MEASURED / NOT ESTABLISHED",
    "combined_uncertainty_rss_n": null,
    "conservative_uncertainty_linear_n": null,
    "correlated_numerical_linear_sum_n": null,
    "governing_combined_uncertainty_n": null,
    "partial_diagnostic_rss_n": 0.1021771503122416,
    "partial_diagnostic_rss_mn_display": "102.177 mN",
    "partial_diagnostic_linear_n": 0.14598344977795988,
    "partial_diagnostic_linear_mn_display": "145.983 mN",
    "partial_budget_status": "PARTIAL_KNOWN_COMPONENTS_ONLY_NOT_GATE_QUALIFYING",
    "partial_diagnostic_caveat": "Partial known components only; excludes unbounded missing parameters and unqualified numerical bounds. Never a complete uncertainty bound.",
    "qualification_mode": "PRODUCTION_STRICT_REGISTRY_CERTIFICATION",
    "covariance_exception_enabled": false,
    "missing_or_unqualified_components": [
      "mesh_discretization_unqualified",
      "axial_z_unqualified",
      "domain_clearance_unqualified",
      "missing_parameter_model_missing"
    ]
  },
  "parameters": ["<exact 19 PlannerParameterRecord objects with null on PATENT_OMITTED_UNKNOWN>"],
  "null_control_requirements": ["<exact 6 control records: NC-VAC, NC-POL, NC-FLIP, NC-WALL, NC-DUMMY, NC-ISO>"],
  "mandatory_safety_and_non_construction_disclaimer": "PROVISIONAL RESEARCH OUTLINE ONLY — NOT A MANUFACTURING SPECIFICATION, FABRICATION DRAWING, OPERATIONAL HIGH-VOLTAGE PROCEDURE, OR SAFETY CERTIFICATION. High-voltage electrostatic apparatuses (e.g., 25–40 kVDC) present severe lethal shock, arc-flash, stored-energy capacitor discharge, X-ray/corona ozone, and dielectric-breakdown hazards. Any future physical laboratory evaluation requires independent qualified electrical-engineering, mechanical, and institutional laboratory/high-voltage safety review and approval. Whole-body thrust is NOT MEASURED / NOT ESTABLISHED.",
  "export_payload_sha256": "<64-hex SHA-256 over canonical JSON payload excluding this digest field>"
}
```

### 6.2 Deterministic Markdown Export Contract (`V3-EXP-02`)

Deterministic Markdown export (`v3_exodus_fig21_research_outline.md`) MUST be generated deterministically from the exact same validated JSON payload (zero independent formatting divergence, zero wall-clock timestamps inside canonical hashed payload so identical inputs produce byte-identical outputs across Python and JS!) and MUST include 7 ordered sections:
1. Title, `PROVISIONAL RESEARCH OUTLINE ONLY` warning banner, and verbatim `mandatory_safety_and_non_construction_disclaimer`.
2. Provenance Header (`source_commit_sha`, `p2_r18_canonical_payload_sha256`, `p2_r18_raw_file_sha256`, `export_payload_sha256`, frozen blob hashes).
3. Mandatory Uncertainty & Evidence Disclosures table (`NOT RESOLVED` at `23.7 µN`, `NOT MEASURED / NOT ESTABLISHED`, `null` RSS/linear totals, qualified `102.177 mN` / `145.983 mN` partial diagnostics).
4. Complete 19-Row Parameter Provenance Table (preserving `UNKNOWN / OMITTED IN PATENT` for all 4 `PATENT_OMITTED_UNKNOWN` rows, SI units, provenance tags, limitations).
5. Complete 6-Row Null-Control Research Plan (`NC-VAC`..`NC-ISO` with `H2-ION`, `H2-WIRE`, `H2-WALL`, `H2-DRIFT`).
6. Epistemic Taxonomy & Non-Authorization Statement (`SCIENCE_CHARTER.md` crosswalk; `P3` physical scalar-field/nuclear hypotheses excluded; Explorer P2 quantitative integration `NOT_AUTHORIZED`).
7. Explicit Non-Construction Scope Boundary (confirming zero manufacturing drawings, zero potting/machining steps, zero HV energization instructions).

### 6.3 Determinism, Provenance Retention & Export Prohibitions (`V3-EXP-03`, `V3-EXP-04`)

- **`V3-EXP-03` (Zero Provenance Loss & Cross-Language Parity):** Exporting from the browser UI (JS) and from Python MUST produce byte-identical canonical JSON and Markdown outputs for the same input snapshot (verified by exact SHA-256 parity test in `V3-C`). Filtering the UI table visually MUST NEVER strip hidden parameters, null controls, disclosures, or safety disclaimers from exported files — exports ALWAYS serialize the complete, unfiltered canonical record!
- **`V3-EXP-04` (Strict Content Prohibitions):** Export templates and schemas MUST NOT contain CAD/machining dimensions beyond cited patent nominals, fabrication/assembly sequences, epoxy mixing/curing instructions, HV supply hookup/energization steps, vendor shopping links/part numbers presented as buildable BOMs, or safety-certification badges.

---

## 7. Future Implementation Slices, Complete Requirement Matrix & Governance Boundaries (`Section G`)

### 7.1 Proposed Independently Reviewable Future Implementation Slices *(NOT AUTHORIZED)*

*Describing these slices does **not** authorize implementing any of them. Each slice requires: (1) independent ChatGPT acceptance (`0 HIGH, 0 MEDIUM/BLOCKING`) of this `V3-Spec` and owner-authorized merge, AND (2) separate explicit owner kickoff authorization for that slice.*

| Slice ID | Proposed Scope | Proposed Deliverables (Future Only) | Strict Preservation & Non-Overlap Rules |
| --- | --- | --- | --- |
| **`V3-A`** | **Read-Only Provenance Projection, Validator & Committed Asset Gate** | `scripts/generate_v3_planner_data.py` (`--check-committed`), `explorer/v3_planner_data.json` & `.js`, `tests/test_v3_planner_contracts.py` | Strictly reads frozen `docs/evidence/p2_r18_full_article_evidence.json`; zero modifications to P0/P1/P2 solver code, frozen specs, V1/V2 JS/Python files, or R10–R18 evidence; enforces `planner_value_si: null` on all 4 `PATENT_OMITTED_UNKNOWN` parameters. |
| **`V3-B`** | **Educational Test-Article Planner UI & Accessibility Integration** | `explorer/v3_planner_ui.js`, minimal additive tab/panel wiring in `explorer/index.html` & `explorer/explorer.css`, `tests/test_v3_browser_smoke.py` | Preserves V0–V2 layout, Chapter 5 isolation, V1/V2 concurrency, and V2's frozen `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) contract; zero new HTTP endpoints; fail-closed invalid-evidence handling; desktop + mobile (`375px`/`390px`) overflow `<= 1 px`. |
| **`V3-C`** | **Deterministic JSON & Markdown Research-Outline Exporters** | `v3_research_outline_export.py`, `explorer/v3_planner_export.js`, cross-language byte-parity & anti-construction contract tests | Exact Python-vs-JS byte-for-byte deterministic JSON & Markdown export parity; unfiltered complete export (zero provenance loss); mandatory safety/non-construction disclaimer; zero fabrication/HV operational content. |

### 7.2 Complete Specification Requirement Traceability Matrix

| Req ID | Governing Source | Expected Behavior | Prohibited Behavior | Proposed Regression Verification | Dependencies | Acceptance Conditions |
| --- | --- | --- | --- | --- | --- | --- |
| **`V3-SCOPE-01`** | `PROPULSION_EXPLORER_VISION.md`, `ROADMAP.md` | Define read-only educational research-planning interface answering what is known, estimated, assumed, or unknown before controlled testing. | Advertising propulsion proof, hardware readiness, or experimental validation. | Spec/UI text audit & contract assertions for non-propulsion banners. | Merged V0–V2 & P0–P2 baselines (`d4357895...`). | Zero propulsion-proof wording; clear educational planner scope. |
| **`V3-SCOPE-02`** | `SCIENCE_CHARTER.md` | Separate `ESTABLISHED MODEL`, `PUBLISHED HYPOTHESIS`, `WHAT-IF PARAMETER`, `EXPERIMENTAL MEASUREMENT`, and `UNVERIFIED NUMERICAL OUTPUT` on every record and view. | Labeling computational baselines or patent claims as `EXPERIMENTAL MEASUREMENT`. | Contract test verifying valid Charter enum on every parameter/card/export. | `SCIENCE_CHARTER.md`. | 100% epistemic tag coverage with zero misclassifications. |
| **`V3-SCOPE-03`** | `AGENTS.md`, PR `#37` | Pin exact SHAs/blob hashes for P0/P1 kernels, V1/V2 specs, and R18 active + R10–R17 historical evidence. | Modifying frozen kernels, specs, evidence artifacts, or P2 solver logic. | Automated Git blob & SHA-256 immutability assertions + full `357+` suite. | Frozen `main@d4357895...`. | All 4 frozen blobs, R18 hashes, and R10–R17 artifacts byte-identical. |
| **`V3-SCOPE-04`** | `PROPULSION_EXPLORER_VISION.md`, Owner V3-Spec Auth | Exclude manufacturing drawings, machining/potting steps, operational HV procedures, HV safety certification, P3 scalar/nuclear claims, and Explorer P2 quantitative integration. | Including build steps, wiring instructions, P3 isotope/scalar-field claims, or P2 3D force arrows in Explorer. | Negative keyword/schema contract tests + adversarial review. | `V3-Spec` governance boundary. | Zero prohibited construction, HV operational, P3, or P2-UI leakage content. |
| **`V3-PROV-01`** | `exodus_patent_geometry.py`, `p2_r18_full_article_evidence.json` | Handle all 5 exact P2 provenance categories deterministically with distinct UI badges and Charter mappings. | Collapsing categories, omitting badges, or hiding `WHAT-IF PARAMETER` tags on estimates/assumptions. | Contract test covering all 5 enum values and Charter crosswalks. | Frozen R18 evidence (`e0058a78...`). | All 5 categories represented deterministically across data, UI, and exports. |
| **`V3-PROV-02`** | `SCIENCE_CHARTER.md`, Owner V3-Spec Auth §4B | Project all `PATENT_OMITTED_UNKNOWN` parameters (`r_tip`, `tan_delta`, `D_enclosure`, `wiring_geometry`) to `planner_value_si: null` / `"UNKNOWN / OMITTED IN PATENT"`. | Copying P2 solver grid placeholder `0.0` / `0.0127` / `0.025` into `planner_value_si` or fabricating defaults. | Negative contract test rejecting any non-null `planner_value_si` on `PATENT_OMITTED_UNKNOWN`. | `V3-A` projector. | 4/4 `PATENT_OMITTED_UNKNOWN` entries strictly `null` in state, DOM, and exports. |
| **`V3-PROV-03`** | Frozen R18 evidence (`U`, `W_base`) | Expose both `nominal_reference_si` and `fig21_r18_context_si` for `MODELING_ASSUMPTION` entries where single-stage/nominal and R18 9-blade consumed values differ. | Silently dropping context difference or conflating 1-blade and 9-blade spans. | Contract test verifying `context_values_si` presence on `U` and `W_base`. | `V3-A` projector. | Both values explicitly labeled with context notes. |
| **`V3-PROV-04`** | Frozen R18 evidence (19 entries) | Include complete 19-parameter ledger (`7` explicit, `3` derived, `2` external estimates, `3` assumptions, `4` omitted) with SI units, citations, and limitations. | Dropping parameters, altering SI units, or fabricating unverified tolerances. | Exact count (`19`) & symbol-set equality test against frozen R18 evidence. | Frozen R18 evidence (`e0058a78...`). | Exact 19/19 parity with frozen R18 provenance symbols and units. |
| **`V3-PROV-05`** | `V2_FORCE_STORY_SPEC.md` pattern | Enforce strict typed `PlannerParameterRecord` schema rejecting missing required fields or invalid enums. | Untyped free-text blobs or missing units/source citations. | Schema validator positive + adversarial malformed-fixture tests. | `V3-A` validator. | 100% schema conformance; malformed inputs rejected fail-closed. |
| **`V3-UNC-01`** | Frozen R18 `central_discrimination_gate_evaluation` | Display exact verified R18 values: `23.7 µN` `NOT RESOLVED`, `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`, `null` combined RSS/linear, `102.177 mN` partial diagnostic RSS, `145.983 mN` partial diagnostic linear, `PRODUCTION_STRICT_REGISTRY_CERTIFICATION`, `COVARIANCE_EXCEPTION_ENABLED = False`. | Misstating values, rounding inconsistently, or coercing `null` totals to `0.0` or partial sums. | Exact numerical + nullity parity assertions against frozen R18 JSON. | Frozen R18 evidence (`e0058a78...`). | Exact value & null parity verified automatically against R18 evidence. |
| **`V3-UNC-02`** | Owner V3-Spec Auth §4C | Render mandatory disclosures in a persistent, non-suppressible panel and qualify partial diagnostics (`102.177 mN`, `145.983 mN`) as *partial only, not complete bounds*. | Collapsing/hiding disclosures via toggle/CSS or calling partial diagnostics "total/complete uncertainty". | Playwright visibility test across all 4 sub-views + DOM/export string checks. | `V3-B` UI & `V3-C` exports. | Disclosures visible (`is_visible() == True`) on desktop & mobile in every V3 state. |
| **`V3-UNC-03`** | Frozen R18 `missing_or_unqualified_components` | Document all 4 omitted physical categories and 4 missing/unqualified budget items and their impact on `23.7 µN` discrimination without construction instructions. | Converting missing specs into machining/procurement prescriptions. | Contract check for all 4 `missing_or_unqualified_components` + anti-construction audit. | `V3-A` & `V3-B`. | Complete missing-category traceability with zero build instructions. |
| **`V3-UNC-04`** | `V2_FORCE_STORY_SPEC.md`, PR `#37` | Keep V3 planner disclosures strictly segregated from V2 Force Story UI; never alter V2's frozen `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) literal or integrate P2 quantitative forces into Explorer ledgers. | Mutating V2 files, replacing `PENDING_SCIENTIFIC_ACCEPTANCE`, or adding P2 3D force vectors to 3D viewport. | Existing V2 contract/smoke suite + explicit zero-P2-in-V2 assertion. | Frozen V2 baseline. | V2 `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) 100% preserved. |
| **`V3-NC-01`** | `V2_FORCE_STORY_SPEC.md` §5 | Preserve all 6 V2-B null controls (`NC-VAC`, `NC-POL`, `NC-FLIP`, `NC-WALL`, `NC-DUMMY`, `NC-ISO`) and `H2-ION`/`H2-WIRE`/`H2-WALL`/`H2-DRIFT` distinctions. | Dropping controls, merging confounders, vacuum-extrapolating `H2-ION`, or equating 2D `N/m` with 3D `µN`. | Exact 6-control ID set & H2-confounder linkage contract assertions. | Frozen V2-B taxonomy. | All 6 controls and H2 distinctions preserved verbatim. |
| **`V3-NC-02`** | Owner V3-Spec Auth §4D | Map every control to hypotheses (`H0`/`H1`/`H2`), confounders, linked missing parameters, observables/units, unresolved questions, and pre-test evidence requirements. | Allowing partial/omitted null-control exports or omitting required links. | Contract test confirming non-empty links for all 6 controls in UI & exports. | `V3-A`, `V3-B`, `V3-C`. | Zero omitted controls or unlinked hypotheses/confounders. |
| **`V3-NC-03`** | Owner V3-Spec Auth §4D | Keep null-control planning strictly descriptive/falsification-oriented without experimental execution or construction procedures. | Embedding operational HV lab steps, wiring diagrams, or claiming executed tests. | Anti-construction & non-execution audit test. | `V3-B`, `V3-C`. | Zero experimental-execution or physical-assembly instructions. |
| **`V3-UI-01`** | `V0.2` / `V2` UI architecture | Provide 4 keyboard-accessible V3 sub-views inside an additive nonblocking `Test-Article Planner (V3)` tab. | Breaking existing Guide, V1 Solver, or V2 Force Story tabs/controls. | Playwright navigation test across all tabs + existing V0–V2 smoke suite. | `V3-B`. | Zero regressions across V0–V2 smoke tests; all 4 V3 sub-views reachable. |
| **`V3-UI-02`** | `V3-PROV-01`, `V3-UNC-02` | Render accessible text+contrast badges for all 5 provenance categories and `UNKNOWN / OMITTED IN PATENT` for null values; keep disclosure bar un-suppressible. | Color-only badges, displaying `0` for unknowns, or hiding disclosure bar. | Playwright DOM & ARIA audit across desktop/mobile viewports. | `V3-B`. | All badges text-labeled, WCAG AA compliant, disclosures permanently visible. |
| **`V3-UI-03`** | Owner V3-Spec Auth §4E | Fail closed (`PLANNER_EVIDENCE_UNAVAILABLE_OR_INVALID`) on SHA-256 mismatch, schema violation, coerced unknown, or missing control; clear cards and disable exports. | Silently falling back to defaults or rendering partial/unverified planner data. | Playwright & unit fault-injection tests (corrupt hash, non-null `r_tip`, missing `NC-ISO`, non-null RSS). | `V3-A`, `V3-B`. | All 5 corrupted-fixture cases fail closed with disabled exports and diagnostic error. |
| **`V3-UI-04`** | `V2_FORCE_STORY_SPEC.md` | Preserve frozen V2 UI literal `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) unchanged across V2 surfaces. | Overwriting V2 3D Exodus slot with P2 numbers or different literal. | Playwright check verifying V2 DOM retains `PENDING_SCIENTIFIC_ACCEPTANCE`. | Frozen V2 baseline. | Exact V2 literal unchanged before and after interacting with V3. |
| **`V3-UI-05`** | `V1` & `V2` Specs | Maintain strict segregation of 1D (`N`), 2D (`N/m`), and 3D schematic/planner representations. | Mixing `N` and `N/m` or multiplying `N/m` by `0.1016 m` to fabricate 3D `N`. | Contract + DOM unit-segregation assertions. | `V3-A`, `V3-B`. | Zero mixed-unit tables or synthesized 3D Newton projections. |
| **`V3-UI-06`** | PR `#28`, `V2-B` | Preserve Chapter 5 scalar-wave isolation (zero `/api/v1/solve` or `/api/v1/study` traffic), V1/V2 single-slot arbitration, and offline `file://` operation. | Triggering live solver requests from V3 or breaking Chapter 5 isolation. | Playwright test opening V3 + entering Chapter 5 wave mode (>240 ms zero-fetch check) + `file://` smoke test. | `V3-B`. | Zero stray solver fetches; full offline `file://` compatibility. |
| **`V3-UI-07`** | `V0.1`/`V2` Accessibility | Pass desktop (`1280×860`) and mobile (`375×812`, `390×844`) layout (`<= 1 px` overflow), keyboard nav, ARIA states, and zero raw LaTeX delimiters. | Horizontal clipping on mobile, unreachable tabs, or raw `\frac`/`\varepsilon` in DOM. | Playwright responsive/keyboard/LaTeX-regex smoke tests. | `V3-B`. | `<= 1 px` overflow at 375/390/1280 px; zero console errors; zero raw LaTeX. |
| **`V3-EXP-01`** | Owner V3-Spec Auth §4F | Define canonical deterministic JSON export (`schema_version: "v3.0"`) with commit SHA, R18 SHA-256, 19 parameters, disclosures, 6 null controls, epistemic tags, disclaimer, and payload SHA-256. | Omitting any required provenance, uncertainty, control, or disclaimer key. | JSON schema validation + negative omission tests in Python & JS. | `V3-C` (future). | Exact required key set and verified `export_payload_sha256`. |
| **`V3-EXP-02`** | Owner V3-Spec Auth §4F | Define deterministic Markdown export generated from the same canonical JSON payload covering all 7 required sections. | Divergence between JSON and Markdown facts or injecting volatile wall-clock timestamps into hashed output. | Markdown structural parser check + deterministic repeated-run byte-equality check. | `V3-C` (future). | 100% factual parity with JSON export; deterministic byte output. |
| **`V3-EXP-03`** | Owner V3-Spec Auth §4F | Guarantee Python-vs-JS exact byte parity and unfiltered complete export (UI filters never drop provenance, controls, or disclaimers). | Exporting filtered subsets missing omitted parameters, controls, or disclaimers. | Cross-language Python-vs-JS SHA-256 parity test + filtered-UI export test. | `V3-C` (future). | Identical SHA-256 across Python and browser JS even under active UI filters. |
| **`V3-EXP-04`** | Owner V3-Spec Auth §4F | Prohibit manufacturing instructions, fabrication drawings, HV operational steps, and safety certification claims in all exports. | Including CAD specs, potting recipes, wiring guides, or safety-certified language. | Automated anti-construction / anti-certification policy test + independent review. | `V3-C` (future). | Zero prohibited construction or operational HV guidance in templates or output. |

### 7.3 Explicit Separation from Subsequent `P3` Research

Track B **P3 (Physical Scalar-Field & Nuclear Hypotheses)** — auditing and replacing legacy speculative claims in `mc_stability.ipynb` and `wave_3d.ipynb` with sourced nuclear data (NUBASE/AME/ENSDF) and requiring a formal field equation/Lagrangian, established-physics limit, dimensional consistency, and falsification test for any physical scalar-field coupling — is **strictly outside V3-Spec**. V3 plans research outlines solely around the documented electrostatic apparatus and conventional/confounder controls (`P0`–`P2`, `V0`–`V2`) and makes **zero** claims regarding physical scalar fields, Bismuth/Moscovium material responses, or nuclear stability.

---

## 8. Internal Read-Only Adversarial Specification Audit (`Phase 2`)

*Disclaimer: This section records an internal pre-submission author audit executed against the R1 draft above to eliminate specification defects prior to independent review. It is **NOT** independent ChatGPT acceptance.*

| # | Adversarial Audit Check (Phase 2) | Audited Spec Sections | Self-Audit Finding & Pre-Submission Disposition |
| --- | --- | --- | --- |
| 1 | **Unknown values silently converted to numerical defaults** | §2.1, §2.2, §2.3, §2.4, §5.3, §6.1 | **CAUGHT & CLOSED BEFORE SUBMISSION:** Direct inspection of frozen R18 evidence revealed `consumed_value_si: 0.0` / `0.0127` on the 4 `PATENT_OMITTED_UNKNOWN` entries (`r_tip`, `tan_delta`, `D_enclosure`, `wiring_geometry`). Added ironclad `V3-PROV-02` requiring `planner_value_si: null` and `"UNKNOWN / OMITTED IN PATENT"`, segregating any solver-grid note into non-numeric `p2_solver_idealization_note` (`SOLVER_IDEALIZATION_ONLY_NOT_PHYSICAL_SPEC`) and enforcing fail-closed rejection (`V3-UI-03`) if any omitted parameter is non-null. |
| 2 | **Partial uncertainties presented as complete uncertainties** | §3.1, §3.2, §6.1, §7.2 | **VERIFIED CLEAN:** `combined_uncertainty_rss_n` and `conservative_uncertainty_linear_n` are strictly `null` (verified directly in frozen R18 JSON); `102.177 mN` and `145.983 mN` are locked to `partial_diagnostic_*` fields with mandatory `"PARTIAL DIAGNOSTIC ONLY — NOT A COMPLETE UNCERTAINTY BOUND"` qualifier (`V3-UNC-02`). |
| 3 | **Computational predictions presented as measurements** | §1.2, §2.1, §3.1, §6.1 | **VERIFIED CLEAN:** Hard 3-realm epistemic boundary (`V3-SCOPE-02`) reserves `EXPERIMENTAL MEASUREMENT` strictly for peer-reviewed cited data (e.g., Tajmar & Schreiber 2020) and marks computational acceptance as non-experimental (`computational_acceptance_is_not_experimental_validation: true`). |
| 4 | **Unsupported claims of net propulsion** | §1.1, §1.4, §3.1, §3.2 | **VERIFIED CLEAN:** `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED` and `23.7 µN Discrimination: NOT RESOLVED` are invariant across every view and export (`V3-SCOPE-04`, `V3-UNC-01`). |
| 5 | **Mixing `N` and `N/m`** | §1.3, §4.2, §5.4 | **VERIFIED CLEAN:** `V3-UI-05` explicitly segregates 1D (`N`), 2D (`N/m`), and 3D planner/schematic contexts and forbids multiplying `N/m` by `Q = 0.1016 m` or equating 2D `NC-WALL` `N/m` sweeps with 3D `µN` measurements. |
| 6 | **Suppressible scientific disclosures** | §3.2, §5.2, §6.1, §6.3 | **VERIFIED CLEAN:** `V3-UNC-02` and `V3-UI-02` prohibit collapsing, hiding, or dismissing the V3 disclosure banner; `V3-EXP-03` prevents UI filters from suppressing disclosures or omitted parameters in exports. |
| 7 | **Loss of source provenance during export** | §6.1, §6.2, §6.3 | **VERIFIED CLEAN:** `V3-EXP-01`–`03` require exact `source_commit_sha`, R18 canonical & raw SHA-256, frozen blob hashes, all 19 parameters, all 6 null controls, Charter crosswalk, disclaimer, and canonical `export_payload_sha256` with Python-vs-JS byte parity. |
| 8 | **Null-control omissions** | §4.1, §4.2, §5.3, §6.1 | **VERIFIED CLEAN:** All 6 V2-B controls (`NC-VAC`, `NC-POL`, `NC-FLIP`, `NC-WALL`, `NC-DUMMY`, `NC-ISO`) and `H2-ION`/`H2-WIRE`/`H2-WALL`/`H2-DRIFT` distinctions are mandatory in data, UI, fail-closed validator (`V3-UI-03`), and exports (`V3-NC-02`). |
| 9 | **Implicit P2 Explorer integration** | §1.3, §1.4, §3.4, §5.4 | **VERIFIED CLEAN:** `V3-UNC-04` and `V3-UI-04` explicitly preserve V2's frozen `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`) literal untouched and keep Explorer P2 quantitative 3D force integration separately authorization-gated (`NOT_AUTHORIZED`). |
| 10 | **Scope creep into P3 or P4** | §1.4, §7.3 | **VERIFIED CLEAN:** P3 physical scalar-field Lagrangians and superheavy nuclear hypotheses (`mc_stability.ipynb`, `wave_3d.ipynb`) and P4 scientific dashboard validation are explicitly excluded (`V3-SCOPE-04`, §7.3). |
| 11 | **Construction, manufacturing, or HV operational instructions** | §1.4, §3.3, §4.3, §6.1, §6.3 | **VERIFIED CLEAN:** Explicit prohibitions (`V3-SCOPE-04`, `V3-NC-03`, `V3-EXP-04`) forbid drawings, machining/potting procedures, HV wiring/energization steps, or safety certification claims; mandatory HV/lab safety review disclaimer enforced verbatim in every export. |
| 12 | **Contradictory acceptance criteria or governance boundaries** | Header, §7.1, §7.2, §9 | **VERIFIED CLEAN:** Explicit non-authorization clause confirms describing Slices `V3-A`/`V3-B`/`V3-C` does not authorize implementing any slice; Track A remains `3/5 (60%)`, Track B `3/5 (60%)`, overall `6/10 (60%)` until future separately authorized implementation merges. |

---

## 9. Independent Review Acceptance Criteria (V3-Spec R1)

This specification is ready for independent ChatGPT acceptance (`V3-Spec`) when:

1. Independent review verifies all 7 specification dimensions (`Sections A–G` / `§1–§7`) against frozen `main@d435789507e77f55c6b3980575f017ab513875bb`, frozen R18 evidence (`e0058a78...` / `993ca4a6...`), and governing contracts (`SCIENCE_CHARTER.md`, `EXODUS_MODEL_CONTRACT.md`, `PROPULSION_EXPLORER_VISION.md`, `ROADMAP.md`, `V1_SOLVER_INTEGRATION_SPEC.md`, `V2_FORCE_STORY_SPEC.md`).
2. All 5 P2 provenance categories and all 19 R18 parameters are accounted for deterministically with `planner_value_si: null` strictly enforced on all 4 `PATENT_OMITTED_UNKNOWN` entries (`r_tip`, `tan_delta`, `D_enclosure`, `wiring_geometry`).
3. All mandatory non-suppressible uncertainty disclosures (`23.7 µN` `NOT RESOLVED`, `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`, `null` RSS/linear totals, qualified `102.177 mN` / `145.983 mN` partial diagnostics, `PRODUCTION_STRICT_REGISTRY_CERTIFICATION`, `COVARIANCE_EXCEPTION_ENABLED = False`) and all 6 V2-B null controls (`NC-VAC`..`NC-ISO`) with `H2-ION`/`H2-WIRE`/`H2-WALL` distinctions are preserved without omission or conflation.
4. Frozen V2 UI literal `PENDING_SCIENTIFIC_ACCEPTANCE` (`value: null`), all 4 frozen Git blobs, active R18 evidence, all 8 historical R10–R17 artifacts, and all `357` passing regression tests remain untouched; Track A remains `3/5 (60%)`, Track B `3/5 (60%)`, overall `6/10 (60%)`; V3 implementation, V4, P3/P4, Explorer P2 integration, and physical construction remain explicitly `NOT AUTHORIZED`.
5. **Required Independent Acceptance Gate:** **`0 HIGH` and `0 MEDIUM/BLOCKING` findings** on this specification before requesting a separate explicit owner merge decision (and separate future owner kickoff authorization for any implementation slice).
