# READY FOR CHATGPT INDEPENDENT SCIENTIFIC RE-REVIEW — P2 R16

## 1. Provenance & Scope Metadata

- **Repository:** `aguacatero/scalar-wave-viz`
- **Draft PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11) (`OPEN / DRAFT / UNMERGED`)
- **Branch:** `p2-patent-geometry-exodus-2026-10-25`
- **Governing Issue:** [#7](https://github.com/aguacatero/scalar-wave-viz/issues/7) (`OPEN`)
- **Review Round:** **P2 R16** (remediating canonical independent R15 review [#pullrequestreview-6222050451](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6222050451), archived verbatim in `docs/reviews/2026-12-07-P2-CHATGPT-R15-REVIEW.md`; `1 HIGH / BLOCKING`, `0 MEDIUM`, `0 LOW` — `P2-R15-F1`; all R12–R15 protections and P0/P1/V0–V2 baselines preserved intact)
- **Predeclared Remediation Plan:** `docs/plans/2026-12-07-P2-R16-REMEDIATION-PLAN.md`
- **Integrated `main` Base SHA:** `a14b804a45a2e30fd29e23d61a5a53fd3efc9f52`
- **Exact R16 Scientific Implementation SHA (Commit 1):** `e85b62bc85f3f10488cd5e3d0753f4d57f365756`
- **Active R16 Evidence Artifact:** `docs/evidence/p2_r16_full_article_evidence.json`
  - Canonical payload SHA-256: `ea176a281bed643b456a75527c592e5a220c65a239e732da0b4751c447437431`
  - Raw file SHA-256: `0d0edc2648dc42268a9e0a27b1e23e6f4210370187b33affb086121aa908b5cd`
  - Input parameters SHA-256: `b694bcd6c8cbc36b6ded44f4129860f43d7480dd247710ebfbf156616baeea0f`
  - Tracked scientific source hashes at `e85b62bc85f3f10488cd5e3d0753f4d57f365756`:
    - `exodus_conforming_3d.py`: git blob `cd9ca44321334a3f2a5d56f9089293464e4e12a8`, sha256 `5f5079e0f7d46f4ddf3490af708eaeb379d93518d3eeea5e8268cbeaebd27475`
    - `exodus_hypothesis_evaluator.py`: git blob `c4c0f545e988c970e36d4cbccd10ed5a4efa32f5`, sha256 `a20a2b68d57e16d4767d90a89ab9fffbc7f63e6ed4c6fe805f3988402b813595`
    - `exodus_patent_geometry.py`: git blob `18ae4dc40c59dbaaa6a985c6260f9435daa4e272`, sha256 `058a2f09bd014399242e1a1aa5b6226dd0f26e99e43e458067bb2e5431b151e9`
    - `scripts/run_p2_r16_full_article_study.py`: git blob `46e5ce8fec777a6a411a55a6c0d13119cf33cdbe`, sha256 `aa1293c5b1c443d17d5370bd1c9a55ed56a2f243e7321e71ffbc1f21a68d6bad`
  - Actual regeneration command: `python scripts/run_p2_r16_full_article_study.py --verify-full-regeneration` (`FULL_DETERMINISTIC_REGENERATION_GATE: PASS`)
- **Preserved Immutable Historical Evidence Artifacts (All 6 Verified Byte-for-Byte Untouched):**
  - R10 (`docs/evidence/p2_r10_full_article_evidence.json`): file SHA-256 `a266a603fa5da0adbd88c6fa419048674bfb029653e78e1281f8e5e24bcfa46a`, payload SHA-256 `62c31ffcb12fb4e7b1dac70dd4cf3cd930cf982c130a0e53073848af791ac23b`
  - R11 (`docs/evidence/p2_r11_full_article_evidence.json`): file SHA-256 `cd9b965ff09098a778a5ab58081fd768691d084f505257d58df9cf8098d8408f`, payload SHA-256 `813b0f38569958d1013bc3273c91111adfd235dbbcef201c639e49ca4760b709`
  - R12 (`docs/evidence/p2_r12_full_article_evidence.json`): file SHA-256 `0a73ed14532d7858f4f661306683aed0786445d4dbadb1a970c5e33e8f5e9093`, payload SHA-256 `e21ebd761910458651f5bafb9cf4603352eff8143beba52d1772016398d5ce09`
  - R13 (`docs/evidence/p2_r13_full_article_evidence.json`): file SHA-256 `936336d2e38211d6951b056086772030690022f0afa15a1e84dec6d5627337fb`, payload SHA-256 `3331a975084ad659e29b698597a9cd950e6b07939b44dd5d54250f72636bf2f1`
  - R14 (`docs/evidence/p2_r14_full_article_evidence.json`): file SHA-256 `74e41913b93f4a4457719ac4db29de76d3d7a6d1b3c739f56a4398f591fef30f`, payload SHA-256 `373e868dc8064539ffc70fb1bb3124e88326a2de89028c0e6e2d4f2e984a409e`
  - R15 (`docs/evidence/p2_r15_full_article_evidence.json`): file SHA-256 `16e9d4749a64170c9bee4303f274ad82d26b11f9eb9c000167fa28e109b259f5`, payload SHA-256 `609375cdbd889d36616274b5b9b5ca73c21ed715332121e5aed549ff38ddad8c`
- **Protected Frozen Blobs (All 4 Verified Byte-for-Byte Unchanged):**
  - `electrostatics_baseline.py`: `97f65dfa25db7730323edd5e52c98b17371fdeaa`
  - `electrostatics_numerics.py`: `a29f1f3a55946f33760179677dd3dbeb6a2ebde2`
  - `docs/V1_SOLVER_INTEGRATION_SPEC.md`: `3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`
  - `docs/V2_FORCE_STORY_SPEC.md`: `7d4b66be574b937f3750d135f351d3b1e6e3f142`

---

## 2. Scoped Remediation Matrix (`P2-R15-F1` — HIGH / BLOCKING)

| Sub-Defect | Remediation Implemented (`exodus_conforming_3d.py`) | Live RED -> GREEN Evidence (`tests/test_p2_r16_remediation.py`) |
| --- | --- | --- |
| **A. Finest-three-level (`[-3:]`) truncation dropping earlier-level residuals** | Removed `[-3:]` slice in `verify_trusted_exact_reference()` (`max_per_level_residual_n` now spans ALL supplied applicability levels); computed separate `max_res_all_caller = max(abs(r) for r in res_arr)` in `compute_multilevel_convergence_metrics()` (keeping `max_res_triplet` unchanged for ordinary finest-triplet Richardson convergence); propagated `effective_max_res = max(max_res_all_caller, app_max_res)` into `is_true_exact_zero`, `total_reference_comparison_error_n`, and diagnostic notes. | **RED before fix (R15):** 4-level `(5e-16, 0, 0, 0)` & 5-level `(1e-17, 5e-16, 0, 0, 0)` returned `max_per_level_residual_n=0.0`, `SYNTHETIC_FIXTURE_EXACT_ZERO_VERIFIED`, `is_validated_bound=True`, `gci=0.0`, `total_err=0.0`. **GREEN after fix (R16):** both fail closed (`MACHINE_SCALE_NONZERO_BIAS_OR_RESIDUAL_NOT_EXACT_ZERO`, `is_validated_bound=False`, `is_asymptotic_qualified=False`, `gci=None`, `total_err=5e-16`, `max_per_level_residual_n=5e-16`, notes report `effective_max_res=5.000e-16 N`); sub-fN `1e-17 N` & `1e-30 N` fail closed with exact `total_err`. |
| **B. Earlier-level mismatches dropping nonzero residual diagnostics & silent zero substitution** | Propagated `max_lvl_res_observed` across ALL failure returns in `verify_trusted_exact_reference()` and combined `effective_max_res` across both applicability and caller residual sequences in failure records; when applicability residual evidence is incomplete/invalid with zero caller residuals, set `max_per_level_residual_n = None` and `total_reference_comparison_error_n = None` instead of silently substituting `0.0`. | **RED before fix (R15):** both `(5e-16, 0, 0, 0)` vs `(0, 0, 0, 0)` and reverse returned `vr_max_res=0.0` and `total_err=0.0`. **GREEN after fix (R16):** both directions fail closed AND retain `total_reference_comparison_error_n == 5e-16`; malformed/incomplete residual evidence with zero caller residuals reports `None` (never `0.0`); mixed valid nonzero + invalid entry retains `5e-16`. |
| **C. Malformed `per_level_solves` causing unhandled `AttributeError` before canonicalization** | Validated `isinstance(ctx.per_level_solves, tuple)`, `len >= 3`, and every `isinstance(lvl, PerLevelSolveEvidence)` in `verify_trusted_exact_reference()` BEFORE calling `compute_canonical_reference_applicability_sha256(ctx)`, and added explicit `TypeError` validation inside `compute_canonical_reference_applicability_sha256(ctx)`. | **RED before fix (R15):** `per_level_solves=('bad0','bad1','bad2','bad3')` raised unhandled `AttributeError: 'str' object has no attribute 'solve_id'`. **GREEN after fix (R16):** all 9 malformed container/entry variants fail closed cleanly (`is_valid=False`, `is_validated_bound=False`, `gci=None`, `total_reference_comparison_error_n=None`) with zero `AttributeError`. |
| **D. Preserved baselines, positive controls & exact artifact tamper detection** | Preserved ordinary finest-triplet Richardson convergence math, all R15 3-level & R13 canonical-bias protections, downstream synthetic isolation, and empty `TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY = {}`. Created `scripts/run_p2_r16_full_article_study.py` embedding 24 live adversarial cases checked at strict `rtol=0.0, atol=0.0`. | **GREEN (R16):** 4/5-level all-zero synthetic controls pass ONLY with literal `True`, default production fails closed, 4-level Richardson `p_obs = 2.0` matches 3-level identically, and tamper tests (`5e-16 -> 0.0`, `1e-17 -> 0.0`, older SHA) all fail verification. |

---

## 3. R15-to-R16 Numerical Comparison Summary (Declared `101.6 mm` FIG. 21, `25 kV`, `eps_r = 3.8`)

- **Physics Delta Explanation:** R16 strictly scopes implementation changes to `P2-R15-F1` (complete all-supplied-level exact-reference residual accounting, diagnostic preservation, no silent zero substitution, pre-canonicalization validation of `per_level_solves`, and corrected diagnostic notes) with zero changes to any 3D finite-volume PDE solver, boundary condition, quadrature, virtual-work, or ordinary finest-triplet Richardson convergence formulation.
- **Verified R15 -> R16 Invariance (`Δ = 0.0` across all solver observables):**
  - H1 (`k=3`): literal `-0.3769517689 N` (`Δ = 0.0`), half-factor `-0.1884758845 N` (`Δ = 0.0`)
  - Electrodes (`k=3`): blade contour `-1.140523 N`, blade VW `-1.149611 N`, blade direct `-0.956199 N`, ground contour `+1.136042 N`, ground VW `+1.144422 N`, ground direct `+1.114449 N` (all `Δ = 0.0`)
  - Four Closure Ledgers (`k=3`): L1 contour+KH+wall `-3.600 mN`, L2 VW+shared-wall `+90.20 µN` (`0.0078%`), L3 direct+KH+wall `+159.132 mN`, L4 article-box+wall `+735.99 µN` (all `Δ = 0.0`)
  - VW Coverage & Sensitivity: axial `uncomputed_ledgers = []`, domain `uncomputed_quantities = []`, `k=3` (`1x->3x`) domain shift `89.067 mN` (`Δ = 0.0`), `k=2->3` `net_vw` cross-term `-5.495 µN` (`Δ = 0.0`), `k=2` electrode VW step sensitivity `1.803 µN` (`1.60e-6` rel, `Δ = 0.0`)
  - Production Discrimination Gate: `NOT RESOLVED` against `23.7 µN`, `PRODUCTION_STRICT_REGISTRY_CERTIFICATION`, `combined_uncertainty_rss_n = null`, `conservative_uncertainty_linear_n = null`, `COVARIANCE_EXCEPTION_ENABLED = False`, partial RSS `102.177 mN` / partial linear `145.983 mN` (`Δ = 0.0`)
- **Live Exact-Reference Adversarial Evidence Embedded & Recalculated in R16 Artifact:** `exact_reference_adversarial_regression_evidence` verifies all 24 canonical adversarial cases live at exact `rtol=0.0, atol=0.0` during `verify_r16_evidence_artifact()`.

---

## 4. Remaining Uncertainty & Reviewer Acceptance Criteria

- **Honest Scientific Status:** Whole-device physical discrimination against the `23.7 µN` target remains **NOT RESOLVED** (`combined_uncertainty_rss_n = null`, `conservative_uncertainty_linear_n = null`, missing patent-omitted physical parameters unbounded, `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`).
- **Reviewer Acceptance Criteria for P2 R16:**
  1. Confirm `P2-R15-F1` is fully remediated at exact scientific implementation SHA `e85b62bc85f3f10488cd5e3d0753f4d57f365756` and candidate PR HEAD, while preserving all closed R12–R15 protections and ordinary finest-triplet Richardson convergence math.
  2. Confirm both Push CI and PR CI pass on the exact candidate PR HEAD (`349` tests, V1 `--check-committed`, manifest provenance `P2_R15_REMEDIATION`, R10–R15 immutable historical verification, and mandatory R16 `--verify-full-regeneration`).
  3. Confirm all four frozen blobs and all six immutable historical artifacts (R10–R15) remain byte-for-byte untouched.
  4. Confirm governance boundaries remain strictly intact: `P2_R16=AWAITING_INDEPENDENT_SCIENTIFIC_REVIEW`, Track B stays `2 of 5`, Draft PR #11 stays `OPEN / DRAFT / UNMERGED`, Issue #7 stays `OPEN`, P2 acceptance/merge and P3–P4 / V3–V4 / physical construction remain **NOT AUTHORIZED**, and `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`.
