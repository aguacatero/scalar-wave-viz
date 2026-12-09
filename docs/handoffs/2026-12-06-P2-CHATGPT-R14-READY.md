# READY FOR CHATGPT INDEPENDENT SCIENTIFIC RE-REVIEW — P2 R14

## 1. Provenance & Scope Metadata

- **Repository:** `aguacatero/scalar-wave-viz`
- **Draft PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11) (`OPEN / DRAFT / UNMERGED`)
- **Branch:** `p2-patent-geometry-exodus-2026-10-25`
- **Governing Issue:** [#7](https://github.com/aguacatero/scalar-wave-viz/issues/7) (`OPEN`)
- **Review Round:** **P2 R14** (remediating canonical independent R13 review [#pullrequestreview-6208013806](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6208013806), archived verbatim in `docs/reviews/2026-12-05-P2-CHATGPT-R13-REVIEW.md`; `1 HIGH / BLOCKING`, `0 MEDIUM`, `0 LOW` — `P2-R13-F1`; `P2-R12-F1`, `P2-R12-F2`, and `P2-R12-F4` closed in scoped review and preserved intact)
- **Predeclared Remediation Plan:** `docs/plans/2026-12-06-P2-R14-REMEDIATION-PLAN.md`
- **Integrated `main` Base SHA:** `a14b804a45a2e30fd29e23d61a5a53fd3efc9f52`
- **Exact R14 Scientific Implementation SHA (Commit 1):** `4afe364725be3e0424694c65870676716c002e65`
- **Active R14 Evidence Artifact:** `docs/evidence/p2_r14_full_article_evidence.json`
  - Canonical payload SHA-256: `373e868dc8064539ffc70fb1bb3124e88326a2de89028c0e6e2d4f2e984a409e`
  - Raw file SHA-256: `74e41913b93f4a4457719ac4db29de76d3d7a6d1b3c739f56a4398f591fef30f`
  - Input parameters SHA-256: `b694bcd6c8cbc36b6ded44f4129860f43d7480dd247710ebfbf156616baeea0f`
  - Tracked scientific source hashes at `4afe364725be3e0424694c65870676716c002e65`:
    - `exodus_conforming_3d.py`: git blob `8ebd79a1ae82291992c7bdb5235c5a21df0a4d37`, sha256 `58c1baa53ec23d3d40febab342fe64f6320fba86751beb2d99c5205e45586af9`
    - `exodus_hypothesis_evaluator.py`: git blob `1df9149961c35480676fc69fa0d78d3807355663`, sha256 `7eb9a7d7ec2a991c16f8fe1292fe9de9783fdc8f5360e64582fa3c69a7356746`
    - `exodus_patent_geometry.py`: git blob `18ae4dc40c59dbaaa6a985c6260f9435daa4e272`, sha256 `058a2f09bd014399242e1a1aa5b6226dd0f26e99e43e458067bb2e5431b151e9`
    - `scripts/run_p2_r14_full_article_study.py`: git blob `790bfa9c231fb3edd8047e2f6dd599600b96446d`, sha256 `325e363dbcc9b7709f6393c7ae031893002307fbfeea86dccc8729b14bb15624`
  - Actual regeneration command: `python scripts/run_p2_r14_full_article_study.py --verify-full-regeneration` (`FULL_DETERMINISTIC_REGENERATION_GATE: PASS`)
- **Preserved Immutable Historical Evidence Artifacts (All 4 Verified Byte-for-Byte Untouched):**
  - R10 (`docs/evidence/p2_r10_full_article_evidence.json`): file SHA-256 `a266a603fa5da0adbd88c6fa419048674bfb029653e78e1281f8e5e24bcfa46a`, payload SHA-256 `62c31ffcb12fb4e7b1dac70dd4cf3cd930cf982c130a0e53073848af791ac23b`
  - R11 (`docs/evidence/p2_r11_full_article_evidence.json`): file SHA-256 `cd9b965ff09098a778a5ab58081fd768691d084f505257d58df9cf8098d8408f`, payload SHA-256 `813b0f38569958d1013bc3273c91111adfd235dbbcef201c639e49ca4760b709`
  - R12 (`docs/evidence/p2_r12_full_article_evidence.json`): file SHA-256 `0a73ed14532d7858f4f661306683aed0786445d4dbadb1a970c5e33e8f5e9093`, payload SHA-256 `e21ebd761910458651f5bafb9cf4603352eff8143beba52d1772016398d5ce09`
  - R13 (`docs/evidence/p2_r13_full_article_evidence.json`): file SHA-256 `936336d2e38211d6951b056086772030690022f0afa15a1e84dec6d5627337fb`, payload SHA-256 `3331a975084ad659e29b698597a9cd950e6b07939b44dd5d54250f72636bf2f1`
- **Protected Frozen Blobs (All 4 Verified Byte-for-Byte Unchanged):**
  - `electrostatics_baseline.py`: `97f65dfa25db7730323edd5e52c98b17371fdeaa`
  - `electrostatics_numerics.py`: `a29f1f3a55946f33760179677dd3dbeb6a2ebde2`
  - `docs/V1_SOLVER_INTEGRATION_SPEC.md`: `3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`
  - `docs/V2_FORCE_STORY_SPEC.md`: `7d4b66be574b937f3750d135f351d3b1e6e3f142`

---

## 2. Scoped Remediation Matrix (`P2-R13-F1` — HIGH / BLOCKING)

| Sub-Defect | Remediation Implemented (`exodus_conforming_3d.py`) | Live RED -> GREEN Evidence (`tests/test_p2_r14_remediation.py`) |
| --- | --- | --- |
| **A. Analytical applicability unbound to evaluated solves** | Added typed `PerLevelSolveEvidence`, `EvaluatedReferenceApplicabilityContext`, `TrustedExactReferenceVerificationResult`, `compute_canonical_reference_applicability_sha256()`, and empty fail-closed `TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY = {}`. Verification binds physical geometry invariants, excitation voltage, BCs, quantity, force component, sign convention, analytical idealization (explicitly rejecting `FINITE_3D_ASYMMETRIC_ARTICLE` and fringing edges for 1D formulas), canonical 64-hex `configuration_sha256`, per-level `(h, F, residual)` parity, and certified non-proxy residual bounds (`ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND` fails closed). Separates default `PRODUCTION_STRICT_APPLICABILITY_REGISTRY` (`allow_synthetic_exact_reference_fixture=False`) from opt-in `SYNTHETIC_UNIT_TEST_FIXTURE_ONLY` (`allow_synthetic_exact_reference_fixture=True`). | Rejects caller `symmetric_geometry=True` without context or on asymmetric geometry, forged `voltage_v=0` on `25 kV` solve, 1D formula on finite 3D / fringing / wrong-gap geometry, wrong quantity / component (`y` vs `x`) / sign convention, unrelated per-level solves, algebraic residual proxy alone, overflowing `10**1000`/`1e308**2` metadata, and default production mode on genuine contexts; genuine synthetic fixtures pass ONLY under explicit opt-in tagged `SYNTHETIC_UNIT_TEST_FIXTURE_ONLY`. |
| **B. Independently derived reference mismatch silently discarded (`5e-13 N` counterexample)** | `verify_trusted_exact_reference()` ALWAYS derives and returns `derived_reference_n` and `supplied_vs_derived_discrepancy_n`. `compute_multilevel_convergence_metrics()` ALWAYS computes `actual_bias = \|f2 - derived_reference_n\|` against the canonical independently derived reference (never a caller approximation) and forbids exact-zero certification whenever `supplied_vs_derived_discrepancy_n > 0.0`, `actual_bias > 0.0`, `ref_u > 0.0`, or `max_res_triplet > 0.0`. | **RED before fix:** `values=[5e-13]*3, ref=5e-13` returned `EXACT_ZERO_ERROR_INDEPENDENTLY_VERIFIED`, `is_validated_bound=True`, `gci=0.0`, `bias=0.0`. **GREEN after fix:** fails closed both raw (`UNQUALIFIED_UNVERIFIED_REFERENCE_APPLICABILITY`) and with genuine symmetric context (`is_validated_bound=False`, `gci=None`, `derived_reference_n=0.0`, `observed_bias_vs_reference_n=5e-13`, `supplied_vs_derived_discrepancy_n=5e-13`). Preserves `[1,1,1]`, `ref=2.0`, `tol=1.0` rejection. |

---

## 3. R13-to-R14 Numerical Comparison Summary (Declared `101.6 mm` FIG. 21, `25 kV`, `eps_r = 3.8`)

- **Physics Delta Explanation:** R14 strictly scopes implementation changes to `P2-R13-F1` (exact-reference applicability binding, canonical derived-reference bias, and production vs synthetic separation) with zero changes to any 3D finite-volume PDE solver, boundary condition, quadrature, or virtual-work formulation.
- **Verified R13 -> R14 Invariance (`Δ = 0.0` across all solver observables):**
  - H1 (`k=3`): literal `-0.3769517689 N` (`Δ = 0.0`), half-factor `-0.1884758845 N` (`Δ = 0.0`)
  - Electrodes (`k=3`): blade contour `-1.140523 N`, blade VW `-1.149611 N`, blade direct `-0.956199 N`, ground contour `+1.136042 N`, ground VW `+1.144422 N`, ground direct `+1.114449 N` (all `Δ = 0.0`)
  - Four Closure Ledgers (`k=3`): L1 contour+KH+wall `-3.600 mN`, L2 VW+shared-wall `+90.20 µN` (`0.0078%`), L3 direct+KH+wall `+159.132 mN`, L4 article-box+wall `+735.99 µN` (all `Δ = 0.0`)
  - VW Coverage & Sensitivity: axial `uncomputed_ledgers = []`, domain `uncomputed_quantities = []`, `k=3` (`1x->3x`) domain shift `89.067 mN` (`Δ = 0.0`), `k=2->3` `net_vw` cross-term `-5.495 µN` (`Δ = 0.0`), `k=2` electrode VW step sensitivity `1.803 µN` (`1.60e-6` rel, `Δ = 0.0`)
  - Production Discrimination Gate: `NOT RESOLVED` against `23.7 µN`, `PRODUCTION_STRICT_REGISTRY_CERTIFICATION`, `combined_uncertainty_rss_n = null`, `conservative_uncertainty_linear_n = null`, `COVARIANCE_EXCEPTION_ENABLED = False`, partial RSS `102.177 mN` / partial linear `145.983 mN` (`Δ = 0.0`)
- **Live Exact-Reference Adversarial Evidence Embedded & Recalculated in R14 Artifact:** `exact_reference_adversarial_regression_evidence` verifies all 7 canonical adversarial cases live at `1e-12` precision during `verify_r14_evidence_artifact()`.

---

## 4. Remaining Uncertainty & Reviewer Acceptance Criteria

- **Honest Scientific Status:** Whole-device physical discrimination against the `23.7 µN` target remains **NOT RESOLVED** (`combined_uncertainty_rss_n = null`, `conservative_uncertainty_linear_n = null`, missing patent-omitted physical parameters unbounded, `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`).
- **Reviewer Acceptance Criteria for P2 R14:**
  1. Confirm `P2-R13-F1` is fully remediated at exact scientific implementation SHA `4afe364725be3e0424694c65870676716c002e65` and candidate PR HEAD, while preserving closed `P2-R12-F1`, `P2-R12-F2`, and `P2-R12-F4`.
  2. Confirm both Push CI and PR CI pass on the exact candidate PR HEAD (`341` tests, V1 `--check-committed`, manifest provenance `P2_R13_REMEDIATION`, R10–R13 immutable historical verification, and mandatory R14 `--verify-full-regeneration`).
  3. Confirm all four frozen blobs and all four immutable historical artifacts (R10–R13) remain byte-for-byte untouched.
  4. Confirm governance boundaries remain strictly intact: `P2_R14=AWAITING_INDEPENDENT_SCIENTIFIC_REVIEW`, Track B stays `2 of 5`, Draft PR #11 stays `OPEN / DRAFT / UNMERGED`, Issue #7 stays `OPEN`, P2 acceptance/merge and P3–P4 / V3–V4 / physical construction remain **NOT AUTHORIZED**, and `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`.
