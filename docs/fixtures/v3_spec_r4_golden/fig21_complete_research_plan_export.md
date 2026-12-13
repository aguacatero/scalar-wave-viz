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
