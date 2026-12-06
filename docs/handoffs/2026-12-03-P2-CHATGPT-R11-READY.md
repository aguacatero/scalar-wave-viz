# P2 R11 Independent Scientific Re-Review Handoff

- **Repository:** `aguacatero/scalar-wave-viz`
- **Draft PR:** [PR #11](https://github.com/aguacatero/scalar-wave-viz/pull/11) (`p2-patent-geometry-exodus-2026-10-25`, OPEN / DRAFT / UNMERGED)
- **Governing Issue:** [Issue #7](https://github.com/aguacatero/scalar-wave-viz/issues/7)
- **Canonical R10 Independent Review:** [P2 R10 Independent Review #6182165083](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6182165083) (archived verbatim in [docs/reviews/2026-12-03-P2-CHATGPT-R10-REVIEW.md](../reviews/2026-12-03-P2-CHATGPT-R10-REVIEW.md); GitHub `COMMENTED` event is transport-only; verdict: `CHANGES REQUIRED — P2 SCIENTIFIC BASELINE NOT ACCEPTED`)
- **Predeclared R11 Remediation Plan:** [docs/plans/2026-12-03-P2-R11-REMEDIATION-PLAN.md](../plans/2026-12-03-P2-R11-REMEDIATION-PLAN.md)
- **Integrated `main` Reconciliation Baseline:** `a14b804a45a2e30fd29e23d61a5a53fd3efc9f52` (V0–V2 complete and merged; zero P2 leakage)
- **Exact R11 Scientific Implementation Code SHA:** `b58f08af0affcbc821d607fcbb5030db7bd4631c` (zero scientific code changes after this SHA)
- **Reproducible R11 Full-Article Evidence Artifact:** [docs/evidence/p2_r11_full_article_evidence.json](../evidence/p2_r11_full_article_evidence.json)
  - Canonical payload SHA-256 (`--verify-only`): `813b0f38569958d1013bc3273c91111adfd235dbbcef201c639e49ca4760b709`
  - Raw file SHA-256 on disk: `cd9b965ff09098a778a5ab58081fd768691d084f505257d58df9cf8098d8408f`
  - Generated directly from `b58f08af0affcbc821d607fcbb5030db7bd4631c` by [scripts/run_p2_r11_full_article_study.py](../../scripts/run_p2_r11_full_article_study.py) (`85.14 s`)
- **Preserved Historical R10 Evidence Artifact (untouched):** [docs/evidence/p2_r10_full_article_evidence.json](../evidence/p2_r10_full_article_evidence.json)
  - Canonical payload SHA-256: `62c31ffcb12fb4e7b1dac70dd4cf3cd930cf982c130a0e53073848af791ac23b`
  - Raw file SHA-256 on disk: `a266a603fa5da0adbd88c6fa419048674bfb029653e78e1281f8e5e24bcfa46a`

---

## Finding-by-Finding R11 Remediation Matrix (`P2-R10-F1`–`F5`)

| R10 Finding | Severity | Remediation Implemented | Adversarial Verification & Quantitative Result |
| --- | --- | --- | --- |
| **`P2-R10-F1`** | **HIGH** | In [exodus_hypothesis_evaluator.py](../../exodus_hypothesis_evaluator.py): changed `mesh_error_is_qualified`, `axial_error_is_qualified`, and `domain_bound_is_qualified` defaults to `False`; added typed `EvaluatedSolveContext`, `NumericalQualificationProvenance`, and `CovarianceModelProvenance`; required explicit non-stale value-matching and context-matching `VALIDATED_UNCERTAINTY_BOUND` provenance for every qualified term; required conservative linear & correlated numerical criteria (`conservative_linear_n < 23.7 µN` & `correlated_numerical_linear_sum_n < 23.7 µN`, unless an independently validated covariance model is supplied); audited all production callers (`solve_exodus_electrostatics_3d`, `run_3d_mesh_convergence_study`, `run_3d_z_mesh_convergence_study`, R11 generator). | Mandatory counterexample (`1, 1, 8, 8, 8, 8 µN`: RSS `16.0624 µN`, correlated `32 µN`, linear `34 µN` vs `23.7 µN`) returns `is_resolved=False` (`NOT_RESOLVED_CONSERVATIVE_OR_CORRELATED_UNCERTAINTY_EXCEEDS_THRESHOLD`). All 12 malformed/missing/stale/diagnostic/mismatched provenance cases return `is_resolved=False`, `combined_rss_n=None`, `conservative_linear_n=None`. |
| **`P2-R10-F2`** | **HIGH** | In [exodus_conforming_3d.py](../../exodus_conforming_3d.py): removed conductor overlap from `mask_dielectric`; subdivided dielectric X pads to `>= 2*k` cells so electrode X contours stay strictly inside homogeneous dielectric even at `k=1`; fixed `compute_conforming_face_fields()` for exact two-sided half-cell reconstruction on `zero_thickness_sheet`; refactored `integrate_conforming_maxwell_stress_box_x()` to enforce `medium_side="homogeneous_only"` (default fail-closed) or explicit one-sided constitutive stress with exact conductor half-cell distances (`0.5*d_free`, `E_t=0`) and NEVER harmonic permittivity as stress medium; added independent `compute_conforming_direct_conductor_force_x()`, `compute_contour_offset_sensitivity()`, and two manufactured benchmarks. | Manufactured dielectric interface (unequal half-cells): `jump_rel_err = 6.06e-16`, `kh_rel_err = 8.07e-16`, `homogeneous_only` rejects mixed face, forbidden harmonic stress error quantified at `83.8%`. Manufactured unequal-half-cell conductor + zero-thickness sheet: all field & traction errors `< 1e-12`. 3D slab VW benchmark (`k=1,2,4`): `10.05% -> 7.33% -> 4.10% <= 5%`. FIG. 21 (`k=1,2,3`): `7.33% -> 5.46% -> 4.51% <= 5%` (`4397 µN` abs; contour vs VW `0.064%` = `61.4 µN`); explicitly disclaims `23.7 µN` discrimination from `<= 5%` relative closure alone. |
| **`P2-R10-F3`** | **HIGH** | Added bit-for-bit invariant `1.0x` near-body collar meshing (`fixed_near_body_margin_{x,y,z}_m`) in `build_conforming_3d_grid()`; expanded sweeps to `(1.0x, 1.5x, 2.0x, 3.0x)` (3-point fit + independent `3.0x` holdout); referenced `qualify_domain_clearance_sweep()` strictly to `evaluated_clearance_multiplier = 1.0`, separating `1.0x->1.5x`, `1.5x->2.0x`, `2.0x->3.0x`, `1.0x->3.0x`, and extrapolated remainders at `m_fit_max` vs `m_eval`; included `net` and `H1` while keeping `physical_wall_reaction` separate; strictly set `domain_truncation_bound_is_qualified=False` and `validated_domain_bound_n=None` for non-proven asymptotic estimates. | `max_near_body_face_drift_m = 0.0` on all levels `k=1,2,3`. At `k=3`: `1.0x->1.5x = 49.48 mN`, `1.0x->3.0x = 85.39 mN` (honestly replacing R10's `19.77 mN` last-pair proxy), `domain_truncation_bound_is_qualified=False`, `validated_domain_bound_n=None`. Synthetic `q=2` test verifies `rem(1.0x) = 4 * rem(2.0x)`, `3.0x` holdout `< 1e-12`, and `domain_truncation_bound_is_qualified=False`. |
| **`P2-R10-F4`** | **HIGH** | In `compute_multilevel_convergence_metrics()`: separated observed zero variation from independently verified exact zero error (constant sequences without matching `independent_exact_reference_n` fail closed as `UNQUALIFIED_OBSERVED_ZERO_VARIATION_UNVERIFIED_BIAS`); rejected `None`/non-finite/negative/bool solver residuals; classified `|F_blade|*rel_res` explicitly as `ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND` and added empirical `rtol=1e-10 vs 1e-12` check (`4.11e-10 N` at `k=2`); added `run_conforming_fig21_directional_interaction_study()` across `k_lat=1,2,3` with cross-term interactions and `h1_literal` + `h1_half_factor` convergence laterally & axially; evaluated predeclared abs (`23.7 µN`) and rel (`0.5%`) criteria separately while keeping `is_validated_bound=False` for GCI. | Constant biased `(1.234, 1.234, 1.234)` rejected with & without reference; missing/NaN/Inf/neg/bool residuals rejected; matched `k_lat=3` axial envelope = `3.50 mN` (unqualified); directional cross-terms = `184.6 µN` (`k=1->2`) and `52.4 µN` (`k=2->3`, exceeding `23.7 µN`). |
| **`P2-R10-F5`** | **MED** | Built [scripts/run_p2_r11_full_article_study.py](../../scripts/run_p2_r11_full_article_study.py) with `verify_r11_evidence_artifact()`: binds `scientific_code_sha` git ancestry to `HEAD`, live git-blob + SHA-256 hashes of all tracked scientific files, input parameter hash, all 4 frozen blobs, full semantic recalculation of raw solve identities / convergence / domain / gate / R10-to-R11 deltas, and deterministic regeneration comparison excluding runtime/memory/timestamp metadata (`strip_nondeterministic_metadata`). Updated `CURRENT_GOVERNING_REVIEW = "P2_R10_REMEDIATION"` and CI workflow. | 7 adversarial tamper attacks (altered force, faked convergence order, flipped gate, stale SHA, modified code hash, modified frozen blob, inconsistent domain flag — all rehashed!) raise `AssertionError`; committed R11 artifact passes full semantic + fast deterministic regen verification; historical R10 artifact remains byte-for-byte intact. |

---

## Quantitative R10-to-R11 Comparison (Full Declared `101.6 mm` FIG. 21, Finest `k = 3`)

| Quantity | R10 (`62c31ffc...`) | R11 (`813b0f38...`) | Delta (`R11 - R10`) | Scientific Explanation |
| --- | --- | --- | --- | --- |
| Blade length $L_z$ | `0.1016 m` (`0.0 m` drift) | `0.1016 m` (`0.0 m` drift) | `0.0 m` | Exact declared patent length preserved |
| Finest `k=3` grid shape | `(48, 117, 66)` | `(48, 117, 72)` | `+6` X cells | `2*k` cells in each 1 mm dielectric X pad so electrode X contours stay strictly in homogeneous dielectric at all `k >= 1` |
| Ground-sheet control `k=2` `delta_blade` | `40.832 mN` | `40.768 mN` | `-0.064 mN` | Exact two-sided zero-sheet field reconstruction (`zero_direct` vs `zero_box` diff `9.95 mN` / `0.93%`) |
| `blade_force_x_n` (`k=3`) | `-1.139540 N` | `-1.140523 N` | `-0.983 mN` | Exact one-sided constitutive electrode stress + non-conductor `mask_dielectric` |
| `ground_force_x_n` (`k=3`) | `+1.136703 N` | `+1.136042 N` | `-0.662 mN` | Same |
| `article_outer_box_force_x_n` (`k=3`) | `+0.093024 N` | `+0.093021 N` | `-3.51 µN` | Strictly `homogeneous_only` vacuum contour |
| `physical_wall_reaction_x_n` (`k=3`) | `-0.092278 N` | `-0.092285 N` | `-7.12 µN` | Preserved as separate physical momentum-ledger term |
| `dielectric_interface_kh_x_n` (`k=3`) | `+0.094203 N` | `+0.093167 N` | `-1.036 mN` | Exact face-conforming KH surface traction |
| `dielectric_contour_diff_x_n` (`k=3`) | `+0.095861 N` | `+0.097502 N` | `+1.641 mN` | Now agrees with VW (`+0.097564 N`) to `0.064%` (`61.4 µN`) |
| `dielectric_virtual_work_x_n` (`k=3`) | `+0.098336 N` | `+0.097564 N` | `-0.773 mN` | Fixed-$V$ coenergy shape derivative `+dW_e*/dx_d|_V` |
| Dielectric 3-way discrepancy (`k=3`) | `4.20%` (`4133.8 µN`) | `4.51%` (`4397.3 µN`) | `+0.30%` (`+263.5 µN`) | Contracts `7.33% -> 5.46% -> 4.51% <= 5%`; never establishes `23.7 µN` discrimination |
| Whole-device closure `net_system_force_x_n` | `-911.75 µN` (`0.080%`) | `-3599.91 µN` (`0.316%`) | `-2688.2 µN` | Uses independent KH dielectric force (`f_article + f_wall = +736.0 µN` = `0.065%`); honestly `>> 23.7 µN` |
| `h1_3d_literal_eq11_force_n` (`k=3`) | `+0.377562 N` | `+0.376952 N` | `-0.610 mN` | Both literal & half-factor now tracked in lateral & axial convergence |
| `h1_3d_half_factor_force_n` (`k=3`) | `+0.188781 N` | `+0.188476 N` | `-0.305 mN` | Unqualified laterally & axially due to sharp 90° corner singularity |
| Mesh max core diagnostic envelope | `79.836 mN` | `49.821 mN` | `-30.015 mN` | Unqualified (sharp-corner blade & non-asymptotic bodies) |
| Axial max diagnostic envelope | `8.115 mN` (`k_lat=1`) | `3.496 mN` (**matched `k_lat=3`**) | `-4.619 mN` | Matched lateral level `k_lat=3`; cross-term `52.4 µN` (`k=2->3`) |
| Domain `k=3` reported sensitivity | `19.775 mN` (`1.5x->2x` stretched) | `85.392 mN` (`1.0x->3x`, `0.0 m` near-body drift) | `+65.617 mN` | Referenced directly to evaluated `1.0x` solve (`1.0x->1.5x = 49.48 mN`); `qualified=False`, `bound=None` |
| Partial known RSS / Full totals | `82.653 mN` / `null`, `null` | `98.990 mN` (`142.31 mN` linear) / `null`, `null` | `+16.337 mN` | Strictly incomplete & fail-closed (`NOT RESOLVED` vs `23.7 µN`) |

---

## Governance & Remaining Scientific Limitations

1. **Whole-device physical discrimination remains `NOT RESOLVED` against `23.7 µN`:** Sharp 90° blade corner singularities, finite-box domain placement shift (`85.39 mN` over `1.0x -> 3.0x`), ground-sheet representation sensitivity (`40.77 mN`), mesh/axial envelopes (`49.82 mN` / `3.50 mN`), KH-vs-contour dielectric discrepancy (`4.40 mN`), whole-device net closure residual (`3.60 mN`), and omitted physical patent parameters (`r_tip`, epoxy `tan delta`, lead wires, enclosure geometry) keep total uncertainty orders of magnitude above `23.7 µN`.
2. **Governance boundaries strictly preserved:**
   - All 4 protected frozen blobs unchanged: `electrostatics_baseline.py` (`97f65dfa25db7730323edd5e52c98b17371fdeaa`), `electrostatics_numerics.py` (`a29f1f3a55946f33760179677dd3dbeb6a2ebde2`), `docs/V1_SOLVER_INTEGRATION_SPEC.md` (`3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`), `docs/V2_FORCE_STORY_SPEC.md` (`7d4b66be574b937f3750d135f351d3b1e6e3f142`).
   - Draft PR #11 remains **OPEN / DRAFT / UNMERGED**; Track B remains at **`2 of 5` accepted scientific gates**; P2 scientific acceptance, P2 merge, P3–P4, V3–V4, and physical test-article construction remain **NOT AUTHORIZED**.
   - `1D (N)`, `2D (N/m)`, and provisional `3D Exodus (N)` remain strictly segregated; **`WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`**.
