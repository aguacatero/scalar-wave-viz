# P2 R14 Scoped Scientific Remediation Plan (`P2-R13-F1`)

- **Execution Date:** `2026-12-06`
- **Repository:** `aguacatero/scalar-wave-viz`
- **Branch:** `p2-patent-geometry-exodus-2026-10-25`
- **Draft PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11) (`OPEN / DRAFT / UNMERGED`, base `main@a14b804a45a2e30fd29e23d61a5a53fd3efc9f52`)
- **Governing Issue:** [#7](https://github.com/aguacatero/scalar-wave-viz/issues/7) (`OPEN`)
- **Governing Independent Review:** [ChatGPT Independent P2 R13 Review #6208013806](https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6208013806), archived verbatim in [docs/reviews/2026-12-05-P2-CHATGPT-R13-REVIEW.md](../reviews/2026-12-05-P2-CHATGPT-R13-REVIEW.md)
- **Exact R13 Reviewed Candidate HEAD:** `6d1a853e274fd0587b3df845e3e7983262d7f720`
- **Exact R13 Scientific Implementation SHA:** `54ec6fbc1a69b58c4ec2df038da0512bbcb8e228`
- **Verdict Consumed:** `CHANGES REQUIRED — P2 SCIENTIFIC BASELINE NOT ACCEPTED` (`1 HIGH / BLOCKING`, `0 MEDIUM`, `0 LOW`)
- **Previously Closed Findings Preserved Untouched:** `P2-R12-F1`, `P2-R12-F2`, `P2-R12-F4` (`CLOSED_IN_SCOPED_REVIEW`)
- **Operating Mode:** `MANUAL-ONLY`

---

## 1. Scoped Problem Statement (`P2-R13-F1` — HIGH / BLOCKING)

Affected implementation: `exodus_conforming_3d.py` (`TRUSTED_EXACT_REFERENCE_REGISTRY`, `verify_trusted_exact_reference`, and `compute_multilevel_convergence_metrics`).

Two coupled defects remain in exact-reference verification:

1. **Defect A — Analytical applicability is not bound to actual evaluated solves:**
   - `_derive_odd_symmetry_exact_zero()` accepts caller-supplied `geometry_parameters={"symmetric_geometry": True}` or `voltage_v=0.0` without verifying that the actual evaluated numerical configuration possesses odd-inversion symmetry or zero-voltage Dirichlet boundary conditions.
   - Idealized 1D analytical formulas (`ideal_1d_parallel_plate_capacitor_force_x`, `ideal_1d_dielectric_slab_virtual_work_force_x`) are not verified against evaluated model idealization, boundary conditions, force component, sign convention, or per-level solve evidence; a caller could claim a finite 3D article is exact against a 1D formula merely by matching scalar parameters.
   - Zero algebraic residual proxy (`ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND`) is not distinguished from a certified force-error bound in the exact-zero branch.
   - Production exact-zero certification is not separated from synthetic unit-test fixtures via a fail-closed production applicability registry.

2. **Defect B — Independently derived reference mismatch is silently discarded:**
   - `verify_trusted_exact_reference()` allows `abs(exp_val - supplied_reference_n) <= val_tol` (`val_tol = max(1e-15, 1e-12 * max(|exp_val|, |supplied|, 1.0))`) and does NOT return `exp_val`.
   - `compute_multilevel_convergence_metrics()` computes `actual_bias = abs(f2 - ref_val)` against the caller-supplied `ref_val` rather than the canonical independently derived `exp_val`.
   - **Verified Live RED Counterexample (executed prior to code edits):**
     Calling `compute_multilevel_convergence_metrics(grid_spacings_m=(0.004, 0.002, 0.001), values_n=(5e-13, 5e-13, 5e-13), solver_residual_forces_n=(0.0, 0.0, 0.0), quantity_name="symmetric_net_force_x", independent_exact_reference_n=5e-13, independent_exact_reference_provenance={"reference_id": "symmetry_odd_inversion_exact_zero", "derivation_source": "symmetry", "reference_value_n": 5e-13, "reference_uncertainty_n": 0.0, "is_independently_verified": True, "is_closed_form_exact": True, "geometry_parameters": {"symmetric_geometry": True}})` currently returns:
     `qualification_status="EXACT_ZERO_ERROR_INDEPENDENTLY_VERIFIED"`, `is_validated_bound=True`, `gci_error_estimate_n=0.0`, `observed_bias_vs_reference_n=0.0`, `total_reference_comparison_error_n=0.0` despite a genuine `5e-13 N` error against the canonical independently derived `0.0 N` reference.

---

## 2. Predeclared Technical Remediation Plan

1. **Typed Evaluated-Solve Applicability Context & Per-Level Solve Binding (`exodus_conforming_3d.py`):**
   - Introduce frozen dataclasses `PerLevelSolveEvidence`, `EvaluatedReferenceApplicabilityContext`, and `TrustedExactReferenceVerificationResult`, plus canonical hash helper `compute_canonical_reference_applicability_sha256()`.
   - Bind actual physical geometry, dimensionality & analytical idealization (`FINITE_3D_ASYMMETRIC_ARTICLE` explicitly rejected for 1D exactness), excitation voltages & boundary conditions, quantity identity, force component, sign convention, canonical 64-char hex `configuration_sha256`, per-level `(grid_spacing_m, evaluated_value_n, solver_residual_force_n)` solve evidence matching the evaluated sequence level-by-level, and explicit `solver_force_error_is_certified_bound` (rejecting proxy-only residual classifications such as `ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND` from certifying exact zero).
   - Remove caller boolean/scalar shortcuts (`symmetric_geometry=True` alone or caller `voltage_v=0` alone NEVER establish applicability); symmetry and zero-voltage derivations inspect verified physical configuration & BC invariants from `EvaluatedReferenceApplicabilityContext` (e.g., zero geometric/dielectric/BC asymmetry tolerances for odd inversion; zero applied voltage and zero max Dirichlet BC voltage for trivial zero-voltage BVP; zero fringing + homogeneous Neumann/periodic lateral BCs for 1D idealizations).
2. **Strict Production vs Synthetic Fixture Separation (`exodus_conforming_3d.py`):**
   - Define empty fail-closed `TRUSTED_PRODUCTION_EXACT_REFERENCE_APPLICABILITY_REGISTRY: Dict[str, Dict[str, Any]] = {}`.
   - Default `allow_synthetic_exact_reference_fixture: bool = False` enforces `PRODUCTION_STRICT_APPLICABILITY_REGISTRY` — failing closed to an explicitly unqualified diagnostic comparison whenever production applicability is not registry-certified (`is_validated_bound=False`, `is_asymptotic_qualified=False`, `gci_error_estimate_n=None`, `extrapolated_value_n=None`).
   - Explicit opt-in `allow_synthetic_exact_reference_fixture=True` permits unit-test verification of genuinely applicable synthetic fixtures ONLY when EVERY applicability, geometry, BC, voltage, quantity, component, sign-convention, idealization, per-level solve, derived-reference exactness (`actual_bias == 0.0` against DERIVED reference, `supplied_vs_derived_discrepancy == 0.0`), `ref_u == 0.0`, `max_res_triplet == 0.0`, and certified non-proxy force-error-bound check passes, tagged `SYNTHETIC_UNIT_TEST_FIXTURE_ONLY` (never masquerading as production certification).
3. **Canonical Independently Derived Reference & Zero-Tolerance Substitution Elimination (`exodus_conforming_3d.py`):**
   - `verify_trusted_exact_reference()` ALWAYS returns `derived_reference_n` and `supplied_vs_derived_discrepancy_n`.
   - `compute_multilevel_convergence_metrics()` ALWAYS computes `actual_bias = abs(f2 - derived_reference_n)` against the canonical independently derived reference (NEVER against an accepted caller approximation) and reports `derived_reference_n` and `supplied_vs_derived_discrepancy_n` on `MultilevelBodyConvergenceRecord`.
   - Any nonzero discrepancy (`supplied_vs_derived_discrepancy_n > 0.0` or `actual_bias > 0.0` or `ref_u > 0.0` or `max_res_triplet > 0.0`) strictly prevents exact-zero certification (`is_validated_bound=False`, `gci_error_estimate_n=None`), retaining and reporting the actual discrepancy.
   - Harden `_safe_finite_float` and all numeric conversions against `OverflowError` (e.g., `10**1000`, `1e308**2`), `TypeError`, `ValueError`, `bool`, `NaN`, and `Inf`.
4. **TDD Adversarial Regression Suite (`tests/test_p2_r14_remediation.py`) & Dependent Test Updates:**
   - Write failing RED tests first in `tests/test_p2_r14_remediation.py` covering every mandatory case:
     1. Exact `5e-13 N` supplied reference vs derived `0.0 N` counterexample (both without applicability context AND with genuine synthetic symmetric applicability context).
     2. Forged `symmetric_geometry=True` on asymmetric/mismatched evaluated configurations.
     3. Forged zero-voltage metadata (`voltage_v=0.0`) on energized configurations (`25 kV`).
     4. Correct 1D analytical formula applied to wrong/finite 3D geometry (`FINITE_3D_ASYMMETRIC_ARTICLE` or finite fringing edges).
     5. Wrong quantity, force component (`y` vs `x`), or sign convention.
     6. Correct `reference_id` paired with unrelated per-level solve evidence (wrong spacings, values, residuals, or `configuration_sha256`).
     7. Nonzero machine-scale bias, nonzero solver residual, nonzero reference uncertainty, and zero algebraic residual proxy (`ALGEBRAIC_RESIDUAL_SCALING_PROXY_NOT_CERTIFIED_FORCE_BOUND`) alone failing closed.
     8. Malformed, nonfinite, bool, and overflowing (`10**1000`, `1e308`) numeric metadata failing safely without unhandled exceptions.
     9. Genuine trusted synthetic analytical fixtures with complete verified applicability passing ONLY in explicit `allow_synthetic_exact_reference_fixture=True` mode and failing closed in default production mode (`allow_synthetic_exact_reference_fixture=False`).
     10. Preservation of the existing `values=[1,1,1] N`, `ref=2.0 N`, `tol=1.0 N` rejection.
   - Update existing unit-test exact-zero fixture calls in `tests/test_p2_r10_remediation.py`, `tests/test_p2_r11_remediation.py`, `tests/test_p2_r12_remediation.py`, and `tests/test_p2_r13_remediation.py` to supply genuine synthetic applicability contexts with `allow_synthetic_exact_reference_fixture=True` (without weakening any negative assertion).
   - Update `CURRENT_GOVERNING_REVIEW = "P2_R13_REMEDIATION"` in `exodus_hypothesis_evaluator.py`, `.github/workflows/physics-tests.yml`, and `tests/test_p2_exodus_patent.py`.
5. **Immutable R10–R13 Preservation & New Versioned R14 Evidence (`scripts/run_p2_r14_full_article_study.py`):**
   - Preserve R10, R11, R12, and R13 (`payload_sha256=3331a975084ad659e29b698597a9cd950e6b07939b44dd5d54250f72636bf2f1`, `file_sha256=936336d2e38211d6951b056086772030690022f0afa15a1e84dec6d5627337fb`) artifacts byte-for-byte untouched and extend the historical immutability gate to protect all four (R10–R13).
   - Create `scripts/run_p2_r14_full_article_study.py` to generate and verify `docs/evidence/p2_r14_full_article_evidence.json` directly from the clean committed R14 scientific implementation SHA, recording R13-to-R14 numerical comparison (expected `Δ = 0.0` across all physical solver observables because no solver equations change) plus live exact-reference adversarial regression evidence (`5e-13 N` counterexample, forged symmetry/voltage, 3D-vs-1D rejection, production vs synthetic separation).
   - Update `.github/workflows/physics-tests.yml` to enforce R10–R13 historical immutability and mandatory R14 `--verify-full-regeneration`.

---

## 3. Preserved Protections & Governance Boundaries

- Four frozen Git blobs remain byte-for-byte unchanged (`electrostatics_baseline.py`, `electrostatics_numerics.py`, `docs/V1_SOLVER_INTEGRATION_SPEC.md`, `docs/V2_FORCE_STORY_SPEC.md`).
- All R12-F1, R12-F2, and R12-F4 remediations remain intact; no unrelated solver rewrite or tolerance relaxation.
- Whole-device physical discrimination against `23.7 µN` remains honestly `NOT RESOLVED` (`PRODUCTION_STRICT_REGISTRY_CERTIFICATION`, null full totals, `COVARIANCE_EXCEPTION_ENABLED = False`, `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`).
- Draft PR #11 remains `OPEN / DRAFT / UNMERGED`; Issue #7 remains `OPEN`; Track B stays `2 of 5` accepted scientific gates; P2 acceptance/merge, P3–P4, V3–V4, and physical construction remain `NOT AUTHORIZED`.
