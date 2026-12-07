# READY FOR CHATGPT INDEPENDENT SCIENTIFIC RE-REVIEW — P2 R15

## 1. Provenance & Scope Metadata

- **Repository:** `aguacatero/scalar-wave-viz`
- **Draft PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11) (`OPEN / DRAFT / UNMERGED`)
- **Branch:** `p2-patent-geometry-exodus-2026-10-25`
- **Governing Issue:** [#7](https://github.com/aguacatero/scalar-wave-viz/issues/7) (`OPEN`)
- **Review Round:** **P2 R15** (remediating canonical independent R14 review [#pullrequestreview-6214782859](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6214782859), archived verbatim in `docs/reviews/2026-12-06-P2-CHATGPT-R14-REVIEW.md`; `1 HIGH / BLOCKING`, `0 MEDIUM`, `0 LOW` — `P2-R14-F1`; R13 canonical-reference bias fix and all closed R12-F1/F2/F4 and P0/P1/V0–V2 baselines preserved intact)
- **Predeclared Remediation Plan:** `docs/plans/2026-12-06-P2-R15-REMEDIATION-PLAN.md`
- **Integrated `main` Base SHA:** `a14b804a45a2e30fd29e23d61a5a53fd3efc9f52`
- **Exact R15 Scientific Implementation SHA (Commit 1):** `ac82633477b29d30df4ef9a36661a318fe5a17fc`
- **Active R15 Evidence Artifact:** `docs/evidence/p2_r15_full_article_evidence.json`
  - Canonical payload SHA-256: `609375cdbd889d36616274b5b9b5ca73c21ed715332121e5aed549ff38ddad8c`
  - Raw file SHA-256: `16e9d4749a64170c9bee4303f274ad82d26b11f9eb9c000167fa28e109b259f5`
  - Input parameters SHA-256: `b694bcd6c8cbc36b6ded44f4129860f43d7480dd247710ebfbf156616baeea0f`
  - Tracked scientific source hashes at `ac82633477b29d30df4ef9a36661a318fe5a17fc`:
    - `exodus_conforming_3d.py`: git blob `04256440987b07e9a538665ca634837f9fc873f9`, sha256 `257c471c654a388072d86db56bc55cef49998fda3ae4d98292868506a7b2667a`
    - `exodus_hypothesis_evaluator.py`: git blob `0373c4b4f9d66bb87ca9fa3ae5beddcd91a5803c`, sha256 `6c146d5746b9e6b7aac54572dd2a92a8f19cd0189ea0078d19ca1048dc418d5e`
    - `exodus_patent_geometry.py`: git blob `18ae4dc40c59dbaaa6a985c6260f9435daa4e272`, sha256 `058a2f09bd014399242e1a1aa5b6226dd0f26e99e43e458067bb2e5431b151e9`
    - `scripts/run_p2_r15_full_article_study.py`: git blob `527a4815be0ef7162f3c5c0f0147f79ffc208231`, sha256 `1397b37bbcb124bd2e42f826b16e8adb28d4b08327c2cb88e1a1372618091603`
  - Actual regeneration command: `python scripts/run_p2_r15_full_article_study.py --verify-full-regeneration` (`FULL_DETERMINISTIC_REGENERATION_GATE: PASS`)
- **Preserved Immutable Historical Evidence Artifacts (All 5 Verified Byte-for-Byte Untouched):**
  - R10 (`docs/evidence/p2_r10_full_article_evidence.json`): file SHA-256 `a266a603fa5da0adbd88c6fa419048674bfb029653e78e1281f8e5e24bcfa46a`, payload SHA-256 `62c31ffcb12fb4e7b1dac70dd4cf3cd930cf982c130a0e53073848af791ac23b`
  - R11 (`docs/evidence/p2_r11_full_article_evidence.json`): file SHA-256 `cd9b965ff09098a778a5ab58081fd768691d084f505257d58df9cf8098d8408f`, payload SHA-256 `813b0f38569958d1013bc3273c91111adfd235dbbcef201c639e49ca4760b709`
  - R12 (`docs/evidence/p2_r12_full_article_evidence.json`): file SHA-256 `0a73ed14532d7858f4f661306683aed0786445d4dbadb1a970c5e33e8f5e9093`, payload SHA-256 `e21ebd761910458651f5bafb9cf4603352eff8143beba52d1772016398d5ce09`
  - R13 (`docs/evidence/p2_r13_full_article_evidence.json`): file SHA-256 `936336d2e38211d6951b056086772030690022f0afa15a1e84dec6d5627337fb`, payload SHA-256 `3331a975084ad659e29b698597a9cd950e6b07939b44dd5d54250f72636bf2f1`
  - R14 (`docs/evidence/p2_r14_full_article_evidence.json`): file SHA-256 `74e41913b93f4a4457719ac4db29de76d3d7a6d1b3c739f56a4398f591fef30f`, payload SHA-256 `373e868dc8064539ffc70fb1bb3124e88326a2de89028c0e6e2d4f2e984a409e`
- **Protected Frozen Blobs (All 4 Verified Byte-for-Byte Unchanged):**
  - `electrostatics_baseline.py`: `97f65dfa25db7730323edd5e52c98b17371fdeaa`
  - `electrostatics_numerics.py`: `a29f1f3a55946f33760179677dd3dbeb6a2ebde2`
  - `docs/V1_SOLVER_INTEGRATION_SPEC.md`: `3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`
  - `docs/V2_FORCE_STORY_SPEC.md`: `7d4b66be574b937f3750d135f351d3b1e6e3f142`

---

## 2. Scoped Remediation Matrix (`P2-R14-F1` — HIGH / BLOCKING)

| Sub-Defect | Remediation Implemented (`exodus_conforming_3d.py`, `exodus_hypothesis_evaluator.py`) | Live RED -> GREEN Evidence (`tests/test_p2_r15_remediation.py`) |
| --- | --- | --- |
| **A. Split truthiness / strict-bool mode decision allowing malformed truthy values** | Added single strict resolver `_resolve_exact_reference_mode()` used uniformly by both `verify_trusted_exact_reference()` and `compute_multilevel_convergence_metrics()`. ONLY `type(flag) is bool and flag is True` enters `SYNTHETIC_UNIT_TEST_FIXTURE_ONLY`; ONLY `type(flag) is bool and flag is False` enters `PRODUCTION_STRICT_APPLICABILITY_REGISTRY`; every non-bool (`"false"`, `"true"`, `1`, `0`, `None`, `(1,)`, `[]`, `{}`) fails closed immediately with `UNQUALIFIED_INVALID_VERIFICATION_MODE`, `reference_verification_mode="INVALID_VERIFICATION_MODE_REJECTED"`, `is_validated_bound=False`, `is_asymptotic_qualified=False`, `gci=None`. | **RED before fix (R14):** `"false"`, `1`, `"true"`, `(1,)` all returned `status=SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED`, `mode=PRODUCTION_STRICT_APPLICABILITY_REGISTRY`, `is_validated_bound=True`, `gci=0.0`. **GREEN after fix (R15):** every malformed value fails closed with `UNQUALIFIED_INVALID_VERIFICATION_MODE` and `INVALID_VERIFICATION_MODE_REJECTED` (zero contradictory mode/verdict states). |
| **B. Per-level solve sequence binding & nonzero `5e-16 N` vs `0.0 N` matching** | `verify_trusted_exact_reference()` now strictly requires complete finite `(grid_spacings_m, values_n, solver_residual_forces_n)` sequences (failing closed with `missing_or_partial_evaluated_solve_sequences` when any sequence is `None` or partial). Replaced `math.isclose(..., abs_tol=1e-15)` on values and residuals with `_exact_zero_preserving_close()`, forbidding any nonzero value or residual (`5e-16 N`) from matching `0.0 N` in either direction. Propagates `max_per_level_residual_n` into `effective_max_res = max(max_res_triplet, max_per_level_residual_n)` and `total_reference_comparison_error_n`. | **RED before fix (R14):** per-level residuals `(5e-16, 5e-16, 5e-16)` paired with caller `(0.0, 0.0, 0.0)` returned `SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED`, `is_validated_bound=True`, `gci=0.0`; direct `verify_trusted_exact_reference` with `None` sequences returned `is_valid=True, app_ok=True`. **GREEN after fix (R15):** both `5e-16` vs `0.0` directions fail closed (`UNQUALIFIED_UNVERIFIED_REFERENCE_APPLICABILITY`, `total_reference_comparison_error_n >= 5e-16`); direct `verify_trusted_exact_reference` with missing/partial sequences fails closed (`is_valid=False`, `missing_or_partial_evaluated_solve_sequences`). |
| **C. Positive allowlists for certified residual classifications** | Replaced substring-exclusion check (`"PROXY_NOT_CERTIFIED" in ...`) with explicit mode-bound positive allowlists `CERTIFIED_PRODUCTION_RESIDUAL_BOUND_CLASSIFICATIONS` and `CERTIFIED_SYNTHETIC_RESIDUAL_BOUND_CLASSIFICATIONS`, bound directly into `EvaluatedReferenceApplicabilityContext.certified_residual_classification` and canonical `applicability_evidence_sha256`. Rejects `"UNKNOWN"`, `""`, `None`, `123`, proxy-only strings, unbound `None`, and mode-incompatible classifications. | **RED before fix (R14):** `"UNKNOWN"`, `""`, `"ARBITRARY_STRING"` returned `SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED`, `is_validated_bound=True`, `gci=0.0`. **GREEN after fix (R15):** all unknown, empty, non-string, unbound, and mode-incompatible classifications fail closed (`UNQUALIFIED_UNRECOGNIZED_OR_UNBOUND_RESIDUAL_CLASSIFICATION`); proxy strings fail closed (`UNQUALIFIED_ALGEBRAIC_RESIDUAL_PROXY_NOT_CERTIFIED_BOUND`). |
| **D. Downstream production isolation of synthetic fixture records** | Tagged `MultilevelBodyConvergenceRecord` with `is_synthetic_fixture_record: bool`; enforced strict production rejection of synthetic records in all production study aggregators (`run_fig21_conforming_3d_refinement_study`, `run_fig21_conforming_3d_domain_clearance_study`, `run_fig21_conforming_3d_axial_refinement_study`) AND in `exodus_hypothesis_evaluator.py`'s `evaluate_physical_scale_discrimination_gate()` (rejecting `qualification_scope != "production"` or any synthetic exact-reference fixture record embedded inside `per_body_records` with `axial_z_provenance_contains_synthetic_fixture_record`). | **GREEN (R15):** Injecting a synthetic-mode `MultilevelBodyConvergenceRecord` (`is_synthetic_fixture_record=True`, `qualification_scope="synthetic_unit_test_fixture_only"`) into `evaluate_physical_scale_discrimination_gate(..., allow_synthetic_test_fixture=False)` fails closed with `NOT RESOLVED` and `axial_z_provenance_contains_synthetic_fixture_record` in `missing_or_unqualified_components`. |
| **E. Strict `rtol=0.0, atol=0.0` adversarial evidence verification** | Created `scripts/run_p2_r15_full_article_study.py` embedding 15 live exact-reference adversarial cases and verifying all numeric and categorical fields at strict `rtol=0.0, atol=0.0` (so a `5e-16` vs `0.0` tamper fails verification), preserving immutable R10–R14 artifacts untouched and enforcing mandatory CI `--verify-full-regeneration`. | **GREEN (R15):** `test_p2_r15_remediation.py` verifies both R10–R14 immutability, live `verify_r15_evidence_artifact()`, tampered `5e-16` vs `0.0` adversarial evidence rejection, and tampered `scientific_code_sha` rejection. |

---

## 3. R14-to-R15 Numerical Comparison Summary (Declared `101.6 mm` FIG. 21, `25 kV`, `eps_r = 3.8`)

- **Physics Delta Explanation:** R15 strictly scopes implementation changes to `P2-R14-F1` (strict boolean mode resolution, complete per-level solve sequence binding & exact zero-preserving matching, mode-bound positive residual classification allowlists, and downstream production synthetic-record isolation) with zero changes to any 3D finite-volume PDE solver, boundary condition, quadrature, or virtual-work formulation.
- **Verified R14 -> R15 Invariance (`Δ = 0.0` across all solver observables):**
  - H1 (`k=3`): literal `-0.3769517689 N` (`Δ = 0.0`), half-factor `-0.1884758845 N` (`Δ = 0.0`)
  - Electrodes (`k=3`): blade contour `-1.140523 N`, blade VW `-1.149611 N`, blade direct `-0.956199 N`, ground contour `+1.136042 N`, ground VW `+1.144422 N`, ground direct `+1.114449 N` (all `Δ = 0.0`)
  - Four Closure Ledgers (`k=3`): L1 contour+KH+wall `-3.600 mN`, L2 VW+shared-wall `+90.20 µN` (`0.0078%`), L3 direct+KH+wall `+159.132 mN`, L4 article-box+wall `+735.99 µN` (all `Δ = 0.0`)
  - VW Coverage & Sensitivity: axial `uncomputed_ledgers = []`, domain `uncomputed_quantities = []`, `k=3` (`1x->3x`) domain shift `89.067 mN` (`Δ = 0.0`), `k=2->3` `net_vw` cross-term `-5.495 µN` (`Δ = 0.0`), `k=2` electrode VW step sensitivity `1.803 µN` (`1.60e-6` rel, `Δ = 0.0`)
  - Production Discrimination Gate: `NOT RESOLVED` against `23.7 µN`, `PRODUCTION_STRICT_REGISTRY_CERTIFICATION`, `combined_uncertainty_rss_n = null`, `conservative_uncertainty_linear_n = null`, `COVARIANCE_EXCEPTION_ENABLED = False`, partial RSS `102.177 mN` / partial linear `145.983 mN` (`Δ = 0.0`)
- **Live Exact-Reference Adversarial Evidence Embedded & Recalculated in R15 Artifact:** `exact_reference_adversarial_regression_evidence` verifies all 15 canonical adversarial cases live at exact `rtol=0.0, atol=0.0` during `verify_r15_evidence_artifact()`.

---

## 4. Remaining Uncertainty & Reviewer Acceptance Criteria

- **Honest Scientific Status:** Whole-device physical discrimination against the `23.7 µN` target remains **NOT RESOLVED** (`combined_uncertainty_rss_n = null`, `conservative_uncertainty_linear_n = null`, missing patent-omitted physical parameters unbounded, `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`).
- **Reviewer Acceptance Criteria for P2 R15:**
  1. Confirm `P2-R14-F1` is fully remediated at exact scientific implementation SHA `ac82633477b29d30df4ef9a36661a318fe5a17fc` and candidate PR HEAD, while preserving the R13 canonical-reference bias fix and all closed R12-F1/F2/F4 protections.
  2. Confirm both Push CI and PR CI pass on the exact candidate PR HEAD (`345` tests, V1 `--check-committed`, manifest provenance `P2_R14_REMEDIATION`, R10–R14 immutable historical verification, and mandatory R15 `--verify-full-regeneration`).
  3. Confirm all four frozen blobs and all five immutable historical artifacts (R10–R14) remain byte-for-byte untouched.
  4. Confirm governance boundaries remain strictly intact: `P2_R15=AWAITING_INDEPENDENT_SCIENTIFIC_REVIEW`, Track B stays `2 of 5`, Draft PR #11 stays `OPEN / DRAFT / UNMERGED`, Issue #7 stays `OPEN`, P2 acceptance/merge and P3–P4 / V3–V4 / physical construction remain **NOT AUTHORIZED**, and `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`.
