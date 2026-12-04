# Predeclared P2 R13 Scientific Remediation Plan

- **Repository:** `aguacatero/scalar-wave-viz`
- **Draft PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11) (`p2-patent-geometry-exodus-2026-10-25`)
- **Governing Issue:** [#7](https://github.com/aguacatero/scalar-wave-viz/issues/7)
- **Governing Independent Review:** [ChatGPT P2 R12 Review #6193729099](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6193729099) (`CHANGES REQUIRED — P2 SCIENTIFIC BASELINE NOT ACCEPTED`, `3 HIGH, 1 MEDIUM, 0 LOW`, archived verbatim in `docs/reviews/2026-12-04-P2-CHATGPT-R12-REVIEW.md`)
- **Exact Reviewed R12 PR HEAD:** `d40a406f7a83aad6a05b411e8198fbf2e544216a`
- **Exact R12 Scientific Implementation SHA:** `4a90767e20e3182d2313e15674290b0c84ca1185`
- **Integrated `main` Baseline SHA:** `a14b804a45a2e30fd29e23d61a5a53fd3efc9f52`
- **Operating Mode:** MANUAL-ONLY (owner-only merge authority; no self-approval, no merge, no P3/P4 or V3/V4 advancement)

---

## 1. Protected Baselines & Immutability Preconditions

1. **Four Protected Frozen Blobs (Must Remain Byte-for-Byte Unchanged):**
   - `electrostatics_baseline.py`: `97f65dfa25db7730323edd5e52c98b17371fdeaa`
   - `electrostatics_numerics.py`: `a29f1f3a55946f33760179677dd3dbeb6a2ebde2`
   - `docs/V1_SOLVER_INTEGRATION_SPEC.md`: `3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`
   - `docs/V2_FORCE_STORY_SPEC.md`: `7d4b66be574b937f3750d135f351d3b1e6e3f142`
2. **Three Immutable Historical Evidence Artifacts (Must Remain Untouched):**
   - R10 (`docs/evidence/p2_r10_full_article_evidence.json`): file SHA-256 `a266a603fa5da0adbd88c6fa419048674bfb029653e78e1281f8e5e24bcfa46a`, payload SHA-256 `62c31ffcb12fb4e7b1dac70dd4cf3cd930cf982c130a0e53073848af791ac23b`
   - R11 (`docs/evidence/p2_r11_full_article_evidence.json`): file SHA-256 `cd9b965ff09098a778a5ab58081fd768691d084f505257d58df9cf8098d8408f`, payload SHA-256 `813b0f38569958d1013bc3273c91111adfd235dbbcef201c639e49ca4760b709`
   - R12 (`docs/evidence/p2_r12_full_article_evidence.json`): file SHA-256 `0a73ed14532d7858f4f661306683aed0786445d4dbadb1a970c5e33e8f5e9093`, payload SHA-256 `e21ebd761910458651f5bafb9cf4603352eff8143beba52d1772016398d5ce09`

---

## 2. Scoped Remediation Plan (`P2-R12-F1` through `P2-R12-F4`)

### Finding 1 — `P2-R12-F1` (HIGH): Complete Exact-Solve Provenance Binding & Production vs Test-Fixture Separation
- **Files:** `exodus_hypothesis_evaluator.py`, `tests/test_p2_r13_remediation.py`
- **Design:**
  1. Advance `CURRENT_GOVERNING_REVIEW = "P2_R12_REMEDIATION"`.
  2. Extend `NumericalQualificationProvenance` with `z_refinement_level`, `evidence_artifact_sha256`, and `qualification_scope`.
  3. Require exact **64-character hexadecimal SHA-256** digests for `input_parameters_sha256` and `evidence_artifact_sha256`, plus canonical `solve_id` validation (`compute_canonical_solve_context_sha256`).
  4. Bind **ALL THREE** provenance types (`mesh_convergence`, `axial_convergence`, `domain_truncation`) to: `solve_id`, 64-hex `input_parameters_sha256`, 64-hex `evidence_artifact_sha256`, `blade_length_m`, `matched_lateral_level`, **`z_refinement_level`**, **`referenced_clearance_multiplier`**, `fixed_lateral_dx_m`, `fixed_lateral_dy_m`, `fixed_axial_dz_m` / `finest_axial_dz_m`, explicit `is_stale is False`, non-empty validated `evidence_source`, and tight scale-aware value matching (`max(1e-15, 1e-9 * max(|a|, |b|))`).
  5. Separate production qualification (`allow_synthetic_test_fixture=False` default, requiring lookup in `TRUSTED_PRODUCTION_BOUND_EVIDENCE_REGISTRY` which is intentionally empty until an actual independently certified 3D bound exists) from explicit unit-test fixtures (`allow_synthetic_test_fixture=True` with `qualification_scope="synthetic_unit_test_fixture"`, clearly tagged `SYNTHETIC_UNIT_TEST_FIXTURE_NOT_PRODUCTION_CERTIFICATION`).
  6. Keep `COVARIANCE_EXCEPTION_ENABLED = False`, preserve the `34 µN` counterexample (`1,1,8,8,8,8 µN`), and keep `combined_uncertainty_rss_n = None` and `conservative_uncertainty_linear_n = None` whenever any qualification is invalid or incomplete.
- **TDD Adversarial Tests (Written Before Implementation):**
  - `ctx.z_refinement_level = 99` against unchanged `k_z = 3` provenance -> FAILS CLOSED (`None` totals).
  - `referenced_clearance_multiplier = 3.0` on mesh or axial provenance against `1.0x` context -> FAILS CLOSED.
  - Missing `referenced_clearance_multiplier` on mesh or axial provenance -> FAILS CLOSED.
  - Coordinated non-hex or 16-char `input_parameters_sha256` across ctx and all 3 provenances -> FAILS CLOSED.
  - Production call (`allow_synthetic_test_fixture=False`) with caller-fabricated matching strings/flags -> FAILS CLOSED.
  - Stale evidence, fabricated `evidence_source`, invalid `evidence_artifact_sha256`, and disabled covariance override on `34 µN` counterexample -> ALL FAIL CLOSED.

### Finding 2 — `P2-R12-F2` (HIGH): Resolve H1 Patent Eq. 11 Sign Convention & Shared Pure Quadrature Helper
- **Files:** `exodus_patent_geometry.py`, `exodus_hypothesis_evaluator.py`, `exodus_conforming_3d.py`, `tests/test_p2_r13_remediation.py`
- **Design:**
  1. Establish one explicit coordinate and force-sign convention shared across all modules:
     - Ground plane on `-x` side; blade proximal tips (100a) face `-x` (outward normal $-\hat{x}$); blade distal rear base (101a) faces `+x` (outward normal $+\hat{x}$).
     - Therefore $F_{\text{H1,literal},x} = \varepsilon_0(\iint_{\text{dist}} E^2 dA - \iint_{\text{prox}} E^2 dA) = -\varepsilon_0(\iint_{\text{prox}} E^2 dA - \iint_{\text{dist}} E^2 dA)$ and $F_{\text{H1,half},x} = 0.5\,F_{\text{H1,literal},x}$.
  2. Implement a shared, pure, independently testable helper `compute_h1_patent_eq11_quadrature(...)` in `exodus_patent_geometry.py`, called by BOTH `exodus_hypothesis_evaluator.compute_3d_patent_face_h1_quadrature` AND `exodus_conforming_3d.solve_conforming_fig21_3d`.
  3. Preserve full face integrals, areas, spatial means, Cauchy-Schwarz status, coordinate convention, and explicit non-thrust disclaimer in `ConformingFig21SolveResult.h1_quadrature_audit` and exported R13 evidence.
  4. Recalculate all affected H1 quantities and R12-to-R13 comparisons in the new R13 artifact without altering R10/R11/R12 historical artifacts.
- **TDD Adversarial Tests:**
  - Manufactured proximal-dominant field -> negative $F_{\text{H1,literal},x}$ and exact `0.5x` half-factor.
  - Manufactured distal-dominant field -> positive $F_{\text{H1,literal},x}$ and exact `0.5x` half-factor.
  - Cross-implementation parity between `exodus_hypothesis_evaluator` and `exodus_conforming_3d` on identical 3D field arrays to `< 1e-12` relative error.

### Finding 3 — `P2-R12-F3` (HIGH): Harden Independent Exact-Reference Qualification
- **Files:** `exodus_conforming_3d.py`, `tests/test_p2_r13_remediation.py`
- **Design:**
  1. Introduce `TRUSTED_EXACT_REFERENCE_REGISTRY` and independent analytical verification (`verify_trusted_exact_reference`) binding `reference_id`, `quantity_name`, `geometry_parameters`, exact independently recomputed analytical value, and `reference_uncertainty_n`.
  2. Reject caller-forged `reference_id="fake"` and self-attested `is_independently_verified=True` flags; catch non-numeric/malformed strings safely without raising uncaught exceptions.
  3. Distinguish three strict regimes:
     - `EXACT_ZERO_ERROR_INDEPENDENTLY_VERIFIED` (`is_validated_bound=True`, `gci=0.0`): ONLY when trusted registry verifies closed-form exactness AND `actual_bias == 0.0` AND `ref_u == 0.0` AND `max_res_triplet == 0.0` (never promoting a nonzero algebraic residual proxy to a certified force bound).
     - `MACHINE_SCALE_NONZERO_BIAS_OR_RESIDUAL_NOT_EXACT_ZERO` (`is_validated_bound=False`, `gci=None`): whenever `0 < total_ref_err <= machine_tol`.
     - `TOLERANCE_AGREEMENT_NONZERO_BIAS_NOT_EXACT_ZERO` (`is_validated_bound=False`, `gci=None`): whenever `machine_tol < total_ref_err` and `actual_bias <= tol_val`.
  4. Preserve the mandatory `[1,1,1]`, `ref=2.0`, `tol=1.0` rejection.
- **TDD Adversarial Tests:**
  - Forged `reference_id="fake"`, `derivation_source="fake"`, `is_independently_verified=True` -> REJECTED.
  - Wrong `quantity_name` or wrong `geometry_parameters` for a real registry ID -> REJECTED.
  - Machine-scale nonzero bias (`1e-15 N`) or nonzero algebraic residual (`1e-15 N`) -> NOT labeled `EXACT_ZERO_ERROR_INDEPENDENTLY_VERIFIED`, `is_validated_bound=False`.
  - Malformed non-numeric strings (`"not_a_number"`, `"NaN"`) in `reference_value_n` / `reference_uncertainty_n` -> safely fails closed without unhandled `ValueError`/`TypeError`.
  - Original `[1,1,1]`, `ref=2.0`, `tol=1.0` rejection preserved.

### Finding 4 — `P2-R12-F4` (MEDIUM): Complete Virtual-Work Refinement Coverage & Diagnostic Transparency
- **Files:** `exodus_conforming_3d.py`, `scripts/run_p2_r13_full_article_study.py`, `tests/test_p2_r13_remediation.py`
- **Design:**
  1. Enable full electrode virtual work and dielectric virtual work across BOTH the matched axial refinement study (`k_lat=1,2,3`) AND per-grid domain clearance sweeps (`1.0x, 1.5x, 2.0x, 3.0x`), including `blade_direct`, `blade_virtual_work`, `ground_direct`, `ground_virtual_work`, `dielectric_contour`, `dielectric_virtual_work`, `net_virtual_work`, `net_direct_kh`, `net_article_plus_wall`, `h1_literal`, and `h1_half_factor` in per-body convergence, domain qualification, and directional cross-terms.
  2. When any optional VW or H1 input is omitted/uncomputed, preserve `None` semantics (NEVER synthesize zero-valued H1 domain sequences!), explicitly populate `uncomputed_quantities`, and forbid `all_electrode_and_closure_bodies_qualified` / `all_h1_variants_qualified` from passing under partial coverage.
  3. Add electrode virtual-work perturbation-step sensitivity diagnostic (`delta_x` vs `0.5 * delta_x` at `k=2` for both blade and ground), reporting absolute (`N`) and relative discrepancies separately.
  4. Explicitly document that `net_virtual_work_ledger_x_n` combines VW electrode/dielectric forces with the shared independently integrated outer-wall Maxwell traction (not a separate virtual-work wall derivative), and phrase the finite-plate corner singularity explanation as consistent with diagnostic evidence rather than a proven unique cause.
  5. Build `scripts/run_p2_r13_full_article_study.py` generating `docs/evidence/p2_r13_full_article_evidence.json`, binding tracked scientific file hashes at BOTH `scientific_code_sha` AND `tested_checkout_sha` AND live disk, verifying immutable R10/R11/R12 historical artifacts, reconstructing all new VW axial/domain/cross-term records and H1 quadrature audits, and enforcing mandatory `--verify-full-regeneration` in CI.

---

## 3. Verification & Governance Criteria

- Predeclared tolerances unchanged (`23.7 µN` discrimination threshold, `5%` relative dielectric cross-check, `REGEN_RTOL=1e-7`, `REGEN_ATOL=1e-10`).
- Two-commit provenance discipline: Commit 1 (exact scientific implementation SHA) -> generate R13 evidence directly from Commit 1 -> Commit 2 (R13 evidence + synchronized docs + R13 handoff).
- Both Push CI and PR CI must pass on the exact candidate PR HEAD, including all repository tests, `--check-committed`, manifest provenance (`P2_R12_REMEDIATION`), immutable R10/R11/R12 historical gate, and mandatory `--verify-full-regeneration` (`FULL_DETERMINISTIC_REGENERATION_GATE: PASS`).
- Governance boundaries unchanged: Track B `2 of 5` accepted gates, PR #11 `OPEN / DRAFT / UNMERGED`, Issue #7 `OPEN`, `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`, no merge/acceptance/downstream authorization.
