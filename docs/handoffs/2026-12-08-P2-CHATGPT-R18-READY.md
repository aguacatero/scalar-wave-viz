# READY FOR CHATGPT INDEPENDENT SCIENTIFIC RE-REVIEW — P2 R18

## 1. Provenance & Scope Metadata

- **Repository:** `aguacatero/scalar-wave-viz`
- **Draft PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11) (`OPEN / DRAFT / UNMERGED`)
- **Branch:** `p2-patent-geometry-exodus-2026-10-25`
- **Governing Issue:** [#7](https://github.com/aguacatero/scalar-wave-viz/issues/7) (`OPEN`)
- **Review Round:** **P2 R18** (remediating canonical independent R17 review [#pullrequestreview-6234194662](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6234194662), archived verbatim in `docs/reviews/2026-12-07-P2-CHATGPT-R17-REVIEW.md`; `0 HIGH, 1 MEDIUM/BLOCKING, 0 LOW` — `P2-R17-F1`; all previously closed R12–R17 protections and P0/P1/V0–V2 baselines preserved intact)
- **Predeclared Remediation Plan:** `docs/plans/2026-12-07-P2-R18-REMEDIATION-PLAN.md`
- **Integrated `main` Base SHA:** `a14b804a45a2e30fd29e23d61a5a53fd3efc9f52`
- **Exact R18 Scientific Implementation SHA (Commit 1):** `f2bccf1c2d4a79732cf23682afe538cb6ac34d3a`
- **Active R18 Evidence Artifact:** `docs/evidence/p2_r18_full_article_evidence.json`
  - Canonical payload SHA-256: `e0058a780ae451ffb4398851a78368002d3f4eb8e257bba8a5fcf383a80f680e`
  - Raw file SHA-256: `993ca4a6803e76a5548f4d3787302331e434b5fca245456df4ff463ff9c0d571`
  - Input parameters SHA-256: `b694bcd6c8cbc36b6ded44f4129860f43d7480dd247710ebfbf156616baeea0f`
  - Tracked scientific source hashes at `f2bccf1c2d4a79732cf23682afe538cb6ac34d3a`:
    - `exodus_conforming_3d.py`: git blob `ad9168bafbc02250de2ee988b69aa6434ec33fd7`, sha256 `cd38b59b70bde7652b6607c93bbfc9fe5ae18bd89000c1a8fd3e60ebf4b095ac`
    - `exodus_hypothesis_evaluator.py`: git blob `f09da16e57baa9a513531a9280b588af10b18f76`, sha256 `8842662adea3b17be8fe893757e350869bc3f408f86246fc600fb259abd7d5ca`
    - `exodus_patent_geometry.py`: git blob `18ae4dc40c59dbaaa6a985c6260f9435daa4e272`, sha256 `058a2f09bd014399242e1a1aa5b6226dd0f26e99e43e458067bb2e5431b151e9`
    - `scripts/run_p2_r18_full_article_study.py`: git blob `f7509db51c55a974a1210274c66c6f51ec8ecf37`, sha256 `50c58ed498acee6405670b61c2d8591471c36c44074ecded129635b826b9a7af`
  - Actual regeneration command: `python scripts/run_p2_r18_full_article_study.py --verify-full-regeneration` (`FULL_DETERMINISTIC_REGENERATION_GATE: PASS`)
- **Preserved Immutable Historical Evidence Artifacts (All 8 Verified Byte-for-Byte Untouched):**
  - R10 (`docs/evidence/p2_r10_full_article_evidence.json`): file SHA-256 `a266a603fa5da0adbd88c6fa419048674bfb029653e78e1281f8e5e24bcfa46a`, payload SHA-256 `62c31ffcb12fb4e7b1dac70dd4cf3cd930cf982c130a0e53073848af791ac23b`
  - R11 (`docs/evidence/p2_r11_full_article_evidence.json`): file SHA-256 `cd9b965ff09098a778a5ab58081fd768691d084f505257d58df9cf8098d8408f`, payload SHA-256 `813b0f38569958d1013bc3273c91111adfd235dbbcef201c639e49ca4760b709`
  - R12 (`docs/evidence/p2_r12_full_article_evidence.json`): file SHA-256 `0a73ed14532d7858f4f661306683aed0786445d4dbadb1a970c5e33e8f5e9093`, payload SHA-256 `e21ebd761910458651f5bafb9cf4603352eff8143beba52d1772016398d5ce09`
  - R13 (`docs/evidence/p2_r13_full_article_evidence.json`): file SHA-256 `936336d2e38211d6951b056086772030690022f0afa15a1e84dec6d5627337fb`, payload SHA-256 `3331a975084ad659e29b698597a9cd950e6b07939b44dd5d54250f72636bf2f1`
  - R14 (`docs/evidence/p2_r14_full_article_evidence.json`): file SHA-256 `74e41913b93f4a4457719ac4db29de76d3d7a6d1b3c739f56a4398f591fef30f`, payload SHA-256 `373e868dc8064539ffc70fb1bb3124e88326a2de89028c0e6e2d4f2e984a409e`
  - R15 (`docs/evidence/p2_r15_full_article_evidence.json`): file SHA-256 `16e9d4749a64170c9bee4303f274ad82d26b11f9eb9c000167fa28e109b259f5`, payload SHA-256 `609375cdbd889d36616274b5b9b5ca73c21ed715332121e5aed549ff38ddad8c`
  - R16 (`docs/evidence/p2_r16_full_article_evidence.json`): file SHA-256 `0d0edc2648dc42268a9e0a27b1e23e6f4210370187b33affb086121aa908b5cd`, payload SHA-256 `ea176a281bed643b456a75527c592e5a220c65a239e732da0b4751c447437431`
  - R17 (`docs/evidence/p2_r17_full_article_evidence.json`): file SHA-256 `26c3f2227be3795e25048843912da7f114a21fae01c08b5218173d0d1d235bd3`, payload SHA-256 `c7f957c561095ac287c1d353804c1d9bcc3cfa8b743c7ea625e80d7fc21cd6bc`
- **Protected Frozen Blobs (All 4 Verified Byte-for-Byte Unchanged):**
  - `electrostatics_baseline.py`: `97f65dfa25db7730323edd5e52c98b17371fdeaa`
  - `electrostatics_numerics.py`: `a29f1f3a55946f33760179677dd3dbeb6a2ebde2`
  - `docs/V1_SOLVER_INTEGRATION_SPEC.md`: `3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`
  - `docs/V2_FORCE_STORY_SPEC.md`: `7d4b66be574b937f3750d135f351d3b1e6e3f142`

---

## 2. Scoped Remediation Matrix (`P2-R17-F1` — MEDIUM / BLOCKING)

| Sub-Defect | Remediation Implemented (`exodus_conforming_3d.py`) | Live RED -> GREEN Evidence (`tests/test_p2_r18_remediation.py`) |
| --- | --- | --- |
| **A. Cardinality mismatch (`3 vs 4`, `4 vs 5`, `4 vs 3`, `5 vs 3`, `2 vs 4`, missing/partial caller sequences) falsely setting completeness=True and fabricating `0.0`** | Updated `_extract_applicability_residual_diagnostics(per_level_solves, expected_num_levels=None)` to strictly separate local container structural validity (`tuple`, `len >= 3`, typed entries, finite non-negative residuals) from complete coverage relative to `expected_num_levels` (`has_complete_coverage` requires `expected_num_levels is not None and len == expected_num_levels`). Updated `verify_trusted_exact_reference()` to pass `_expected_num_levels` derived from complete matching caller sequences. | **RED before fix (R17):** `3 vs 4` all-zero returned `vr.complete=True`, `vr.max_res=0.0`, `rec.total_err=0.0`. **GREEN after fix (R18):** every mismatch (`2 vs 4`, `3 vs 4`, `4 vs 5`, `4 vs 3`, `5 vs 3`, missing/partial caller sequences) returns `per_level_residual_evidence_complete=False`, `vr.max_per_level_residual_n=None` (for all-zero), and `rec.total_reference_comparison_error_n=None`. |
| **B. Cardinality mismatch with nonzero residuals (`5e-16`, `1e-17`, `1e-30 N`) misclassified as complete** | When `has_complete_coverage` is `False` and any valid positive residual exists on caller, applicability, or both sides, preserves exact `max(caller_valid, app_valid)` and explicitly classifies `PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND`. | **RED before fix (R17):** `3 vs 4` with `5e-16 / 1e-17 / 1e-30 N` returned `vr.complete=True` and `OBSERVED_ZERO_VARIATION_UNVERIFIED_REFERENCE_OR_APPLICABILITY`. **GREEN after fix (R18):** all retain exact `eps` (`max` across both sides) with `per_level_residual_evidence_complete=False` and `PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND`. |
| **C. Early mode/tolerance/invalid-reference rejections fabricating `0.0` for incomplete all-zero applicability** | Added `_inspect_app_residual_coverage()` (passing `expected_num_levels=len(v_arr)`) in `compute_multilevel_convergence_metrics()` and gated `ref_val`, `tol_valid`, and `mode_valid` early rejections so incomplete/mismatched all-zero applicability retains `total_reference_comparison_error_n=None`, while positive partial residuals carry `PARTIAL_OBSERVED_RESIDUAL_DIAGNOSTIC_ONLY_INCOMPLETE_EVIDENCE_NOT_VALIDATED_BOUND`. | **RED before fix (R17):** early mode (`"false"`) and early tolerance (`1.0`) with `3 vs 4` all-zero returned `total_reference_comparison_error_n=0.0`. **GREEN after fix (R18):** all-zero returns `None`, nonzero preserves exact `eps` with partial-diagnostic classification. |
| **D. Preserved R12–R17 safeguards, matching-cardinality controls & strict exact R18 artifact checks** | Preserved matching 3/4/5-level literal-`True` synthetic controls, default production-strict rejection (`TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY = {}`), ordinary finest-triplet Richardson math (`p_obs = 2.0`), and downstream synthetic isolation. Created `scripts/run_p2_r18_full_article_study.py` embedding 51 live adversarial cases verified at strict `rtol=0.0, atol=0.0`. | **GREEN (R18):** matching 3/4/5-level controls pass ONLY with literal `True`, production default fails closed, 4-level Richardson `p_obs = 2.0`, and all 5 tamper checks (`nonzero->null`, `nonzero->zero`, `null->zero`, `early_mode null->zero`, older SHA `75217395...`) fail verification. |

---

## 3. R17-to-R18 Numerical Comparison Summary (Declared `101.6 mm` FIG. 21, `25 kV`, `eps_r = 3.8`)

- **Physics Delta Explanation:** R18 strictly scopes implementation changes to `P2-R17-F1` (cardinality-aware applicability residual coverage separation and early-rejection consistency) with zero changes to any 3D finite-volume PDE solver, boundary condition, quadrature, virtual-work, or ordinary finest-triplet Richardson convergence formulation.
- **Verified R17 -> R18 Invariance (`Δ = 0.0` across all solver observables):**
  - H1 (`k=3`): literal `-0.3769517689 N` (`Δ = 0.0`), half-factor `-0.1884758845 N` (`Δ = 0.0`)
  - Electrodes (`k=3`): blade contour `-1.140523 N`, blade VW `-1.149611 N`, blade direct `-0.956199 N`, ground contour `+1.136042 N`, ground VW `+1.144422 N`, ground direct `+1.114449 N` (all `Δ = 0.0`)
  - Four Closure Ledgers (`k=3`): L1 contour+KH+wall `-3.600 mN`, L2 VW+shared-wall `+90.20 µN` (`0.0078%`), L3 direct+KH+wall `+159.132 mN`, L4 article-box+wall `+735.99 µN` (all `Δ = 0.0`)
  - VW Coverage & Sensitivity: axial `uncomputed_ledgers = []`, domain `uncomputed_quantities = []`, `k=3` (`1x->3x`) domain shift `89.067 mN` (`Δ = 0.0`), `k=2->3` `net_vw` cross-term `-5.495 µN` (`Δ = 0.0`), `k=2` electrode VW step sensitivity `1.803 µN` (`1.60e-6` rel, `Δ = 0.0`)
  - Production Discrimination Gate: `NOT RESOLVED` against `23.7 µN`, `PRODUCTION_STRICT_REGISTRY_CERTIFICATION`, `combined_uncertainty_rss_n = null`, `conservative_uncertainty_linear_n = null`, `COVARIANCE_EXCEPTION_ENABLED = False`, partial RSS `102.177 mN` / partial linear `145.983 mN` (`Δ = 0.0`)
- **Live Exact-Reference Adversarial Evidence Embedded & Recalculated in R18 Artifact:** `exact_reference_adversarial_regression_evidence` verifies all 51 canonical adversarial cases live at exact `rtol=0.0, atol=0.0` during `verify_r18_evidence_artifact()`.

---

## 4. Remaining Uncertainty & Reviewer Acceptance Criteria

- **Honest Scientific Status:** Whole-device physical discrimination against the `23.7 µN` target remains **NOT RESOLVED** (`combined_uncertainty_rss_n = null`, `conservative_uncertainty_linear_n = null`, missing patent-omitted physical parameters unbounded, `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`).
- **Reviewer Acceptance Criteria for P2 R18:**
  1. Confirm `P2-R17-F1` is fully remediated at exact scientific implementation SHA `f2bccf1c2d4a79732cf23682afe538cb6ac34d3a` and candidate PR HEAD, while preserving all closed R12–R17 protections and ordinary finest-triplet Richardson convergence math.
  2. Confirm both Push CI and PR CI pass on the exact candidate PR HEAD (`357` tests, V1 `--check-committed`, manifest provenance `P2_R17_REMEDIATION`, R10–R17 immutable historical verification, and mandatory R18 `--verify-full-regeneration`).
  3. Confirm all four frozen blobs and all eight immutable historical artifacts (R10–R17) remain byte-for-byte untouched.
  4. Confirm governance boundaries remain strictly intact: `P2_R18=AWAITING_INDEPENDENT_SCIENTIFIC_REVIEW`, Track B stays `2 of 5` (40%), Draft PR #11 stays `OPEN / DRAFT / UNMERGED`, Issue #7 stays `OPEN`, P2 acceptance/merge and P3–P4 / V3–V4 / physical construction remain **NOT AUTHORIZED**, and `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`.
