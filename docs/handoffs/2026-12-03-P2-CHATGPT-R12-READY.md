# READY FOR CHATGPT INDEPENDENT SCIENTIFIC RE-REVIEW — P2 R12

## 1. Provenance & Scope Metadata

- **Repository:** `aguacatero/scalar-wave-viz`
- **Draft PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11) (`OPEN / DRAFT / UNMERGED`)
- **Branch:** `p2-patent-geometry-exodus-2026-10-25`
- **Governing Issue:** [#7](https://github.com/aguacatero/scalar-wave-viz/issues/7) (`OPEN`)
- **Review Round:** **P2 R12** (remediating canonical independent R11 review [#pullrequestreview-6183370258](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6183370258), archived verbatim in `docs/reviews/2026-12-03-P2-CHATGPT-R11-REVIEW.md`; `3 HIGH, 1 MEDIUM`, all blocking)
- **Predeclared Remediation Plan:** `docs/plans/2026-12-03-P2-R12-REMEDIATION-PLAN.md`
- **Integrated `main` Base SHA:** `a14b804a45a2e30fd29e23d61a5a53fd3efc9f52`
- **Exact R12 Scientific Implementation SHA (Commit 1):** `a6ff4b4c13e261c1ac26125ba2b2e072a1d04c9b`
- **Active R12 Evidence Artifact:** `docs/evidence/p2_r12_full_article_evidence.json`
  - Canonical payload SHA-256: `9b6074ea9a929c8ec4a5f71354663550bf50d7adafd37e5634f7bf3098517105`
  - Raw file SHA-256: `9aaae2a496879aa67a47ebbcbb5c4f71654104d1d72ad52e38083dc2cedb87f2`
  - Generated directly from `a6ff4b4c13e261c1ac26125ba2b2e072a1d04c9b` via `python3 scripts/run_p2_r12_full_article_study.py`
  - Mandatory full deterministic regeneration gate: `python3 scripts/run_p2_r12_full_article_study.py --verify-full-regeneration` (`FULL_DETERMINISTIC_REGENERATION_GATE: PASS`)
- **Preserved Immutable Historical Evidence Artifacts:**
  - R10 (`docs/evidence/p2_r10_full_article_evidence.json`): file SHA-256 `a266a603fa5da0adbd88c6fa419048674bfb029653e78e1281f8e5e24bcfa46a`, payload SHA-256 `62c31ffcb12fb4e7b1dac70dd4cf3cd930cf982c130a0e53073848af791ac23b`
  - R11 (`docs/evidence/p2_r11_full_article_evidence.json`): file SHA-256 `cd9b965ff09098a778a5ab58081fd768691d084f505257d58df9cf8098d8408f`, payload SHA-256 `813b0f38569958d1013bc3273c91111adfd235dbbcef201c639e49ca4760b709`
- **Protected Frozen Blobs (All 4 Verified Byte-for-Byte Unchanged):**
  - `electrostatics_baseline.py`: `97f65dfa25db7730323edd5e52c98b17371fdeaa`
  - `electrostatics_numerics.py`: `a29f1f3a55946f33760179677dd3dbeb6a2ebde2`
  - `docs/V1_SOLVER_INTEGRATION_SPEC.md`: `3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`
  - `docs/V2_FORCE_STORY_SPEC.md`: `7d4b66be574b937f3750d135f351d3b1e6e3f142`

---

## 2. Finding-by-Finding Remediation Matrix (`P2-R11-F1`–`F4`)

| Finding | Severity | Remediation Implemented | Adversarial Regression Coverage |
| --- | --- | --- | --- |
| **`P2-R11-F1`** | HIGH | `exodus_hypothesis_evaluator.py`: `EvaluatedSolveContext` strictly REQUIRED on all qualified paths (includes `solve_id`, `input_parameters_sha256`, `blade_length_m`, `refinement_level`, `z_refinement_level`, `clearance_multiplier`, `lateral_dx_m`, `lateral_dy_m`, `axial_dz_m`); mesh, axial, and domain provenance bind `solve_id`, `input_parameters_sha256`, `evidence_source`, explicit `is_stale=False`, `blade_length_m`, `dx`, `dy`, `dz`, refinement level / clearance multiplier; tight scale-aware value matching `tol = max(1e-15, 1e-9 * max(\|a\|, \|b\|))` replaces broken `1 µN` floor; `COVARIANCE_EXCEPTION_ENABLED = False` and unverified cross-grid string bypass disabled. | `test_p2_r12_f1_gate_context_grid_scale_tolerance_and_covariance_disabled` (24 bypass cases incl. omitted/empty/malformed context, `2.9 µN` vs `2.0 µN`, `2.0001 µN` vs `2.0 µN`, `dy`/`dz`/`solve_id`/`param_hash` mismatch, missing `is_stale`, disabled covariance override on `1,1,8,8,8,8 µN`). |
| **`P2-R11-F2`** | HIGH | `exodus_conforming_3d.py`: Independent conformal fixed-$V$ electrode virtual work (`compute_conforming_electrode_virtual_work_x`, $+dW_e^*/dx_{\text{cond}}\|_V$) + independent 3D smooth finite parallel-plate benchmark (`run_conforming_3d_electrode_force_benchmark`). Demonstrates contour & VW agree to `0.084%` on smooth plate (`k=4`) and `0.79%` (blade) / `0.73%` (ground) on FIG. 21 (`k=3`, $O(h)$ contraction), whereas direct half-cell surface integration under-integrates 36 sharp 90° blade corners ($E \sim r^{-1/3}$) at $O(h^{1/3})$. Preserves all 3 electrode estimators and all 4 whole-device closure ledgers separately without fudge factors (`k=3`: contour+KH+wall `-3.600 mN`, 4-body VW+wall `+90.20 µN` / `0.0078%`, direct+KH+wall `+159.13 mN`, article-box+wall `+735.99 µN`). | `test_p2_r12_f2_electrode_reconciliation_virtual_work_and_smooth_benchmark` (smooth-plate benchmark contraction, FIG. 21 VW vs contour vs direct reconciliation, exact algebraic identities for all 4 closure ledgers). |
| **`P2-R11-F3`** | HIGH | `exodus_conforming_3d.py`: `ExactReferenceProvenance` required; rejects missing/invalid/excessive `exact_reference_tol_n` (`> min(1e-9 * max(\|ref\|, 1.0), 0.1 * abs_thresh)`); blocks `[1,1,1]`, res `[0,0,0]`, `ref=2.0`, `tol=1.0` with `is_validated_bound=False`, `gci=None`, `observed_bias_vs_reference_n=1.0 N`, `abs=False`, `rel=False`; separates `TOLERANCE_AGREEMENT_NONZERO_BIAS_NOT_EXACT_ZERO` (`is_validated_bound=False`) from closed-form exact zero; includes both `h1_literal` and `h1_half_factor` plus direct/VW electrode and closure ledgers in lateral, axial, cross-term, and domain aggregates. | `test_p2_r12_f3_exact_reference_bias_tolerance_and_provenance` (mandatory `[1,1,1]` counterexample, missing provenance, NaN/Inf/neg/bool tolerances, biased-but-within-tolerance, closed-form exact zero, both H1 variants in domain max). |
| **`P2-R11-F4`** | MEDIUM | `scripts/run_p2_r12_full_article_study.py` & `.github/workflows/physics-tests.yml`: Binds recorded code hashes to BOTH live working tree AND exact Git tree at `scientific_code_sha` (`git rev-parse <sha>:<file>` + `sha256(git show <sha>:<file>)`), binds `tested_checkout_sha` ancestry, validates `predeclared_criteria` against trusted module constants BEFORE recomputing `input_parameters_sha256`, reconstructs all per-lateral axial records (`k_lat=1,2,3`) & directional cross-terms from `raw_solves_by_klat_kz`, verifies immutable R10 & R11 historical digests, and enforces mandatory `--verify-full-regeneration` (`FULL_DETERMINISTIC_REGENERATION_GATE: PASS`) in CI distinctly labeled from `--verify-fast`. | `test_p2_r12_f4_git_tree_binding_cross_term_tamper_and_historical_immutability` (older ancestor R11 SHA substitution, rehashed cross-term tamper, coordinated criteria+hash tamper, rehashed `k_lat_2` axial tamper, bad `tested_checkout_sha`, VW ledger tamper, gate tamper) + mandatory CI `--verify-full-regeneration`. |

---

## 3. R11-to-R12 Quantitative Comparison Summary (10 Dimensions, Declared `101.6 mm` FIG. 21, `25 kV`, `eps_r = 3.8`)

| Dimension | Metric | R11 Value | R12 Value | Notes |
| --- | --- | --- | --- | --- |
| **1. Geometry** | Blade length / finest shape / drift | `0.1016 m`, `[48, 117, 72]`, `0.0 m` | `0.1016 m`, `[48, 117, 72]`, `0.0 m` | Physically identical conforming grid |
| **2. Ground Sheet (`k=2`)** | `0.25 mm` vs zero-sheet `Δblade / Δgnd / Δdiel` | `40.768 / 37.849 / 1.858 mN` | `40.768 / 37.849 / 1.858 mN` | Identical (`Δ = 0.0`) |
| **3. Electrodes (`k=3`)** | Blade contour / VW / direct | `-1.140523 N` / N/A / `-0.956199 N` | `-1.140523 N` / **`-1.149611 N`** / `-0.956199 N` | `contour - VW = +9.088 mN (0.79%)`; `direct - VW = +193.413 mN (16.82%)` |
| **3. Electrodes (`k=3`)** | Ground contour / VW / direct | `+1.136042 N` / N/A / `+1.114449 N` | `+1.136042 N` / **`+1.144422 N`** / `+1.114449 N` | `contour - VW = -8.381 mN (0.73%)`; `direct - VW = -29.973 mN (2.62%)` |
| **4. Dielectric (`k=3`)** | KH / contour-diff / VW / 3-way rel | `93.167 / 97.502 / 97.564 mN` (`4.51%`) | `93.167 / 97.502 / 97.564 mN` (`4.51%`) | Identical (`Δ = 0.0`, `4.397 mN` abs) |
| **5. Closure Ledgers (`k=3`)** | L1 Contour+KH+Wall / L2 **VW+Wall** / L3 Direct+KH+Wall / L4 ArtBox+Wall | `-3.600 mN` / N/A / `+159.132 mN` / `+735.99 µN` | `-3.600 mN` / **`+90.20 µN (0.0078%)`** / `+159.132 mN` / `+735.99 µN` | All 4 preserved separately; VW+wall contracts `659 -> 190 -> 90 µN` |
| **6. H1 Predictions (`k=3`)** | Literal Eq. 11 / Half-factor | `+0.376952 N` / `+0.188476 N` | `+0.376952 N` / `+0.188476 N` | Both now in lateral, axial, cross-term & domain aggregates |
| **7. Mesh / Axial / Cross** | Core mesh / all-body mesh / axial `k=3` / cross `k=2->3` core (all) | `49.821 mN` / N/A / `3.496 mN` / `52.37 µN` | `49.821 mN` / `116.709 mN` / `3.496 mN` / `52.37 µN` (`173.42 µN`) | Direct/H1 envelopes reported separately |
| **8. Domain (`k=3`, `1x->3x`)** | Evaluated shift (`1.0x->3.0x`) / qualified | `85.392 mN` (`False`) | `85.392 mN` (`False`) | Both `h1_literal` & `h1_half_factor` included |
| **9. 3D Benchmarks** | Dielectric 3-way (`k=4`) / Smooth-plate `c-VW` & `d-VW` (`k=4`) | `4.10%` / N/A | `4.10%` / **`0.0842%`** & `1.5282%` | Smooth-plate `c-VW` contracts `0.357% -> 0.210% -> 0.084%` |
| **10. Gate & Budget** | Verdict / full totals / partial RSS & linear / covariance override | `NOT RESOLVED` / `null` / `98.990 / 142.309 mN` / enabled | `NOT RESOLVED` / `null` / `98.990 / 142.309 mN` / **disabled** | Threshold `23.7 µN` retained; fail-closed |

---

## 4. Remaining Uncertainty & Reviewer Acceptance Criteria

- **Remaining Physical & Numerical Uncertainties (Honest Fail-Closed Status):**
  - Whole-device physical discrimination against the `23.7 µN` target remains **NOT RESOLVED** (`combined_uncertainty_rss_n = null`, `conservative_uncertainty_linear_n = null`).
  - Lateral mesh (`49.82 mN` core / `116.71 mN` all-body), matched axial (`3.50 mN`), domain truncation (`85.39 mN` over `1.0x->3.0x`), and unquantified patent-omitted physical parameters (tip radius $r_{\text{tip}}$, dielectric loss $\tan\delta$, enclosure geometry $U$, lead routing) all remain unqualified/unbounded relative to `23.7 µN`.
  - Direct conductor-face half-cell integration exhibits an honestly documented $O(h^{1/3})$ corner-singularity deficit (`193.41 mN` vs conformal VW on the 9 sharp-cornered blades at `k=3`), while closed homogeneous Maxwell contours reconcile with independent conformal fixed-$V$ virtual work to `< 0.8%` on FIG. 21 and `0.084%` on the smooth-plate benchmark.
- **Reviewer Acceptance Criteria for P2 R12:**
  1. Confirm `P2-R11-F1`–`F4` are fully remediated at exact scientific code SHA `a6ff4b4c13e261c1ac26125ba2b2e072a1d04c9b` and candidate PR HEAD.
  2. Confirm both Push CI and PR CI pass on the exact candidate PR HEAD, including all `332` tests, `--check-committed`, manifest provenance (`P2_R11_REMEDIATION`), immutable historical R10/R11 verification, and mandatory `--verify-full-regeneration` (`FULL_DETERMINISTIC_REGENERATION_GATE: PASS`).
  3. Confirm all four frozen blobs and historical R10/R11 evidence artifacts remain untouched.
  4. Confirm governance boundaries remain strictly intact: `P2 SCIENTIFIC ACCEPTANCE` and `P2 MERGE` remain **NOT AUTHORIZED** (owner gate only), Track B stays `2 of 5`, Draft PR #11 stays OPEN/DRAFT/UNMERGED, Issue #7 stays OPEN, `P3–P4`/`V3–V4`/physical construction remain **NOT AUTHORIZED**, and `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`.
