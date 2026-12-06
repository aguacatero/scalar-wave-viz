# READY FOR CHATGPT INDEPENDENT SCIENTIFIC RE-REVIEW — P2 R13

## 1. Provenance & Scope Metadata

- **Repository:** `aguacatero/scalar-wave-viz`
- **Draft PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11) (`OPEN / DRAFT / UNMERGED`)
- **Branch:** `p2-patent-geometry-exodus-2026-10-25`
- **Governing Issue:** [#7](https://github.com/aguacatero/scalar-wave-viz/issues/7) (`OPEN`)
- **Review Round:** **P2 R13** (remediating canonical independent R12 review [#pullrequestreview-6193729099](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6193729099), archived verbatim in `docs/reviews/2026-12-04-P2-CHATGPT-R12-REVIEW.md`; `3 HIGH, 1 MEDIUM, 0 LOW`, all blocking)
- **Predeclared Remediation Plan:** `docs/plans/2026-12-04-P2-R13-REMEDIATION-PLAN.md`
- **Integrated `main` Base SHA:** `a14b804a45a2e30fd29e23d61a5a53fd3efc9f52`
- **Exact R13 Scientific Implementation SHA:** `54ec6fbc1a69b58c4ec2df038da0512bbcb8e228` (core scientific remediation at `6637b1e01fb91528f9bee9518203e0970c68242f` + first-order propagated conditioning bound for cross-platform `observed_order_p` full-regeneration comparison at `54ec6fbc1a69b58c4ec2df038da0512bbcb8e228`, preserving strict `REGEN_RTOL=1e-7`, `REGEN_ATOL=1e-10` on all forces/energies and exact `1e-12` semantic reconstruction)
- **Active R13 Evidence Artifact:** `docs/evidence/p2_r13_full_article_evidence.json`
  - Canonical payload SHA-256: `3331a975084ad659e29b698597a9cd950e6b07939b44dd5d54250f72636bf2f1`
  - Raw file SHA-256: `936336d2e38211d6951b056086772030690022f0afa15a1e84dec6d5627337fb`
  - Input parameters SHA-256: `b694bcd6c8cbc36b6ded44f4129860f43d7480dd247710ebfbf156616baeea0f`
  - Generated directly from `54ec6fbc1a69b58c4ec2df038da0512bbcb8e228` via `python3 scripts/run_p2_r13_full_article_study.py`
  - Mandatory full deterministic regeneration gate: `python3 scripts/run_p2_r13_full_article_study.py --verify-full-regeneration` (`FULL_DETERMINISTIC_REGENERATION_GATE: PASS`)
- **Preserved Immutable Historical Evidence Artifacts (All 3 Verified Untouched):**
  - R10 (`docs/evidence/p2_r10_full_article_evidence.json`): file SHA-256 `a266a603fa5da0adbd88c6fa419048674bfb029653e78e1281f8e5e24bcfa46a`, payload SHA-256 `62c31ffcb12fb4e7b1dac70dd4cf3cd930cf982c130a0e53073848af791ac23b`
  - R11 (`docs/evidence/p2_r11_full_article_evidence.json`): file SHA-256 `cd9b965ff09098a778a5ab58081fd768691d084f505257d58df9cf8098d8408f`, payload SHA-256 `813b0f38569958d1013bc3273c91111adfd235dbbcef201c639e49ca4760b709`
  - R12 (`docs/evidence/p2_r12_full_article_evidence.json`): file SHA-256 `0a73ed14532d7858f4f661306683aed0786445d4dbadb1a970c5e33e8f5e9093`, payload SHA-256 `e21ebd761910458651f5bafb9cf4603352eff8143beba52d1772016398d5ce09`
- **Protected Frozen Blobs (All 4 Verified Byte-for-Byte Unchanged):**
  - `electrostatics_baseline.py`: `97f65dfa25db7730323edd5e52c98b17371fdeaa`
  - `electrostatics_numerics.py`: `a29f1f3a55946f33760179677dd3dbeb6a2ebde2`
  - `docs/V1_SOLVER_INTEGRATION_SPEC.md`: `3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`
  - `docs/V2_FORCE_STORY_SPEC.md`: `7d4b66be574b937f3750d135f351d3b1e6e3f142`

---

## 2. Finding-by-Finding Remediation Matrix (`P2-R12-F1`–`F4`)

| Finding | Severity | Remediation Implemented | Adversarial Regression Coverage |
| --- | --- | --- | --- |
| **`P2-R12-F1`** | HIGH | `exodus_hypothesis_evaluator.py`: Uniform exact-solve binding (`z_refinement_level`, `referenced_clearance_multiplier`, strict 64-hex SHA-256 `input_parameters_sha256` & `evidence_artifact_sha256`, `compute_canonical_solve_context_sha256()`, `qualification_scope`, plus lateral/axial/domain grid spacing & refinement level) across all three `NumericalQualificationProvenance` objects (mesh, axial, domain). Strictly separates production certification (`PRODUCTION_STRICT_REGISTRY_CERTIFICATION`, `TRUSTED_PRODUCTION_BOUND_EVIDENCE_REGISTRY = {}`, fail-closed `NOT RESOLVED` with null full totals) from explicit opt-in synthetic unit-test fixtures (`allow_synthetic_test_fixture=True`, tagged `SYNTHETIC_UNIT_TEST_FIXTURE_ONLY`). Preserves `COVARIANCE_EXCEPTION_ENABLED = False` and the `1/1/8/8/8/8 µN` (`34 µN` linear vs `23.7 µN`) counterexample. | `test_p2_r13_f1_exact_solve_provenance_and_production_registry_separation` (omitted/mismatched `z_refinement_level` and `referenced_clearance_multiplier` on mesh/axial/domain, non-64-hex SHA-256 digests, forged evidence registry hash, default production mode rejecting fabricated provenance, opt-in synthetic fixture separation, preserved `34 µN` counterexample & disabled covariance override). |
| **`P2-R12-F2`** | HIGH | `exodus_patent_geometry.py`, `exodus_conforming_3d.py`, `exodus_hypothesis_evaluator.py`: Eliminates the H1 Patent Eq. 11 sign flip via one explicit coordinate/sign convention (`H1_COORDINATE_CONVENTION`: ground on `-x`, proximal blade tips face `-x`, distal rear faces `+x`, so $F_{H1,\text{lit},x} = \varepsilon_0(\int_{\text{dist}} E^2 dA - \int_{\text{prox}} E^2 dA) = -\varepsilon_0(\int_{\text{prox}} E^2 dA - \int_{\text{dist}} E^2 dA)$) and shared pure quadrature helper `compute_h1_patent_eq11_quadrature()`. Both modules now produce identical signed H1 literal (`-0.3769517689 N`) and half-factor (`-0.1884758845 N`) predictions (`R13/R12 = -1.0`), preserving proximal/distal areas (`11.613 / 58.064 cm²`), $E^2$ integrals (`4.5739e10 / 3.1662e9 V²/m`), Cauchy–Schwarz consistency, and non-thrust disclaimer. | `test_p2_r13_f2_h1_eq11_sign_reconciliation_and_shared_helper` (proximal-dominant -> negative `-x`, distal-dominant -> positive `+x`, symmetric -> `0.0`, exact cross-module agreement between `exodus_conforming_3d` and `exodus_hypothesis_evaluator`, Cauchy–Schwarz inequality, area & integral invariants). |
| **`P2-R12-F3`** | HIGH | `exodus_conforming_3d.py`: Adds `TRUSTED_EXACT_REFERENCE_REGISTRY` and `verify_trusted_exact_reference()` rejecting forged reference IDs, self-attested flags, wrong quantity/geometry, or malformed strings. Strictly separates exact zero (`0.0` bias, `0.0` ref uncertainty, `0.0` residual -> `EXACT_ZERO_ERROR_INDEPENDENTLY_VERIFIED`), machine-scale nonzero bias/residual (`MACHINE_SCALE_NONZERO_BIAS_OR_RESIDUAL_NOT_EXACT_ZERO`), and nonzero tolerance agreement (`TOLERANCE_AGREEMENT_NONZERO_BIAS_NOT_EXACT_ZERO`), while preserving `[1,1,1]`, `ref=2.0`, `tol=1.0` rejection. | `test_p2_r13_f3_trusted_exact_reference_registry_and_three_regime_separation` (forged ID, self-attested bypass, wrong quantity/geometry, malformed strings, exact zero vs machine-scale nonzero vs nonzero tolerance agreement, preserved `[1,1,1]` / `ref=2.0` / `tol=1.0` rejection). |
| **`P2-R12-F4`** | MEDIUM | `exodus_conforming_3d.py`, `scripts/run_p2_r13_full_article_study.py`, `.github/workflows/physics-tests.yml`: Completes electrode & dielectric VW coverage across all 16 lateral, per-grid `1.0x–3.0x` domain (`uncomputed_quantities = []`), matched `k_lat=1,2,3` axial (`uncomputed_ledgers = []`), and directional cross-term series; forbids broad qualification under partial coverage and never synthesizes zero-valued H1 domain sequences; adds `k=2` electrode VW perturbation-step sensitivity (`10 µm` vs `5 µm`: max `1.803 µN` / `1.60e-6` rel); documents shared direct outer-wall traction (`wall_traction_provenance_note`) and finite-plate edge/corner singularity physics; binds tracked source hashes at BOTH `scientific_code_sha` AND `tested_checkout_sha` AND live disk; preserves immutable R10/R11/R12 artifacts; and enforces mandatory CI `--verify-full-regeneration`. | `test_p2_r13_f4_complete_vw_coverage_step_sensitivity_and_no_h1_synthesis` & `test_p2_r13_f5_dual_sha_git_tree_binding_and_tamper_resistance` (partial-coverage qualification rejection, zero-H1 synthesis rejection, step sensitivity diagnostic, shared wall note, 6 independent artifact tamper tests incl. `tested_checkout_sha` substitution, H1 audit sign tamper, step sensitivity tamper, VW domain/axial tamper, and immutable R10/R11/R12 verification) + mandatory CI `--verify-full-regeneration`. |

---

## 3. R12-to-R13 Quantitative Comparison Summary (Declared `101.6 mm` FIG. 21, `25 kV`, `eps_r = 3.8`)

| Dimension | Metric | R12 Value | R13 Value | Notes |
| --- | --- | --- | --- | --- |
| **1. H1 Sign (`P2-R12-F2`, `k=3`)** | Literal Eq. 11 / Half-factor | `+0.376952 N` / `+0.188476 N` | **`-0.376952 N` / `-0.188476 N`** | `sign_ratio = -1.0`; reconciled across both modules via `compute_h1_patent_eq11_quadrature()` |
| **2. H1 Face Integrals (`k=3`)** | Proximal / Distal area & $\int E^2 dA$ | `11.613 / 58.064 cm²` | `11.613 / 58.064 cm²`; `4.5739e10 / 3.1662e9 V²/m` | Identical physics; Cauchy–Schwarz holds (`spatial_mean_plugin = -0.381402 N`) |
| **3. Electrodes (`k=3`)** | Blade contour / VW / direct | `-1.140523 / -1.149611 / -0.956199 N` | `-1.140523 / -1.149611 / -0.956199 N` | Identical (`Δ = 0.0`) |
| **3. Electrodes (`k=3`)** | Ground contour / VW / direct | `+1.136042 / +1.144422 / +1.114449 N` | `+1.136042 / +1.144422 / +1.114449 N` | Identical (`Δ = 0.0`) |
| **4. Closure Ledgers (`k=3`)** | L1 Contour+KH+Wall / L2 VW+Shared-Wall / L3 Direct+KH+Wall / L4 ArtBox+Wall | `-3.600 mN` / `+90.20 µN` / `+159.132 mN` / `+735.99 µN` | `-3.600 mN` / `+90.20 µN` / `+159.132 mN` / `+735.99 µN` | Identical (`Δ = 0.0`); L2 explicitly documents shared direct outer-wall traction |
| **5. Axial Coverage (`k_lat=3`)** | Uncomputed ledgers / VW axial envelopes (`blade / gnd / diel / net`) | `4 uncomputed VW ledgers` | **`[]` (all 16 computed)**: `3.670 / 1.708 / 3.191 mN` / `4.647 µN` | Complete 16-series matched axial coverage |
| **6. Domain Coverage (`k=3`, `1x->3x`)** | Uncomputed quantities / observed 16-series shift / `blade_vw` & `net_vw` shift | `85.392 mN` (partial VW) | **`[]` (all 16 computed)**: **`89.067 mN`** (`11.538 mN` / `84.892 µN`) | Full 16-series domain coverage; zero H1 synthesis |
| **7. Cross-Term (`k=2->3`)** | `net_virtual_work` directional cross-term | Uncomputed | **`-5.495 µN`** | All 16 directional cross-terms reconstructed |
| **8. Electrode VW Step Sens (`k=2`)** | `10 µm` vs `5 µm` (`blade / ground / max`) | N/A | **`1.583 µN` (`1.40e-6`) / `1.803 µN` (`1.60e-6`)** | Diagnostic only (not a certified error bound) |
| **9. Gate & Budget (`P2-R12-F1`)** | Verdict / mode / full totals / partial RSS & linear | `NOT RESOLVED` / N/A / `null` / `98.990 / 142.309 mN` | `NOT RESOLVED` / `PRODUCTION_STRICT_REGISTRY_CERTIFICATION` / `null` / **`102.177 / 145.983 mN`** | Fail-closed; `COVARIANCE_EXCEPTION_ENABLED = False`; `23.7 µN` target retained |

---

## 4. Remaining Uncertainty & Reviewer Acceptance Criteria

- **Remaining Physical & Numerical Uncertainties (Honest Fail-Closed Status):**
  - Whole-device physical discrimination against the `23.7 µN` target remains **NOT RESOLVED** (`combined_uncertainty_rss_n = null`, `conservative_uncertainty_linear_n = null`, `qualification_mode = "PRODUCTION_STRICT_REGISTRY_CERTIFICATION"`).
  - Lateral mesh, matched axial, full 16-series domain truncation (`89.067 mN` over `1.0x->3.0x`), and unquantified patent-omitted physical parameters (tip radius $r_{\text{tip}}$, dielectric loss $\tan\delta$, enclosure geometry $U$, lead routing) all remain unqualified/unbounded relative to `23.7 µN`.
  - Direct conductor-face half-cell integration exhibits an honestly documented $O(h^{1/3})$ corner-singularity deficit (`193.41 mN` vs conformal VW on the 9 sharp-cornered blades at `k=3`), while closed homogeneous Maxwell contours reconcile with independent conformal fixed-$V$ virtual work to `< 0.8%` on FIG. 21 and `0.084%` on the smooth-plate benchmark; the `k=2` electrode VW perturbation-step sensitivity (`1.803 µN`, `1.60e-6` rel) is documented as a diagnostic rather than a certified error bound, and L2 explicitly notes shared direct outer-wall traction rather than a separate VW wall derivative.
- **Reviewer Acceptance Criteria for P2 R13:**
  1. Confirm `P2-R12-F1`–`F4` are fully remediated at exact scientific implementation SHA `54ec6fbc1a69b58c4ec2df038da0512bbcb8e228` and candidate PR HEAD.
  2. Confirm both Push CI and PR CI pass on the exact candidate PR HEAD, including all `337` tests, `--check-committed`, manifest provenance (`CURRENT_GOVERNING_REVIEW = "P2_R12_REMEDIATION"`), immutable historical R10/R11/R12 verification, and mandatory `--verify-full-regeneration` (`FULL_DETERMINISTIC_REGENERATION_GATE: PASS`).
  3. Confirm all four frozen blobs and all three immutable historical evidence artifacts (R10, R11, R12) remain untouched.
  4. Confirm governance boundaries remain strictly intact: `P2 SCIENTIFIC ACCEPTANCE` and `P2 MERGE` remain **NOT AUTHORIZED** (owner gate only), Track B stays `2 of 5`, Draft PR #11 stays OPEN/DRAFT/UNMERGED, Issue #7 stays OPEN, `P3–P4`/`V3–V4`/physical construction remain **NOT AUTHORIZED**, and `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`.
