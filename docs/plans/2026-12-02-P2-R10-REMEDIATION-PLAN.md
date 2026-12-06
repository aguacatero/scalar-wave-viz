# Phase P2 R10 Predeclared Scientific Remediation Plan

**Date:** 2026-12-02  
**Repository:** `aguacatero/scalar-wave-viz`  
**Target Draft PR:** [PR #11](https://github.com/aguacatero/scalar-wave-viz/pull/11) (`p2-patent-geometry-exodus-2026-10-25`)  
**Governing Tracking Issue:** [Issue #7](https://github.com/aguacatero/scalar-wave-viz/issues/7)  
**Governing Independent Review:** [P2 R9 Independent Review #6568647224](https://github.com/aguacatero/scalar-wave-viz/pull/11#issuecomment-6568647224) (archived verbatim in [docs/reviews/2026-12-02-P2-CHATGPT-R9-REVIEW.md](../reviews/2026-12-02-P2-CHATGPT-R9-REVIEW.md)) — Disposition: **`CHANGES REQUIRED — P2 R9 SCIENTIFIC BASELINE NOT ACCEPTED`**  
**Starting P2 Candidate SHA:** `661681d9a6483dea5df77b68442730e7afc18889`  
**Integrated `main` Reconciliation Baseline:** `a14b804a45a2e30fd29e23d61a5a53fd3efc9f52` (merged into P2 branch preserving full ancestry in `5b7bc9f`; 5 documentation/SVG conflicts in `AGENTS.md`, `README.md`, `assets/research-progress.svg`, `docs/EXODUS_MODEL_CONTRACT.md`, `docs/ROADMAP.md` resolved in favor of integrated `main` preserving all accepted P0/P1 and Track A V0–V2 baselines; `.github/workflows/physics-tests.yml` auto-merged cleanly; all 4 protected blobs verified byte-for-byte unchanged).  
**Governance:** `DRAFT / OPEN / UNMERGED / MANUAL-ONLY`. P2 R10 implementation is owner-authorized; PR #11 merge, P2 scientific acceptance, P3/P4, V3/V4, and physical test-article construction remain **NOT AUTHORIZED**. Track B remains at **2 of 5** accepted scientific gates. **`WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED`**.

---

## 1. Predeclared Scientific Standards & Fixed Discrimination Target

1. **Retained Discrimination Target (Never Relaxed Retrospectively):**
   - Reference patent effect scale (US11511891B2 FIG. 21/22 nominal `237 µN` scale): `target_effect_scale_n = 2.37e-4 N`.
   - Required discrimination threshold (`10%` of target): **`discriminating_threshold_n = 2.37e-5 N` (`23.7 µN`)**.
   - Relative whole-system closure threshold: **`< 0.005` (`0.5%`)**.
   - If converged or refined numerical evidence shows uncertainties or residuals exceeding `23.7 µN`, the model MUST report an honest **inconclusive / unresolved fail-closed disposition** rather than relaxing the `23.7 µN` threshold.
2. **Inconclusive Result ≠ Missing Validation:**
   - An inconclusive or null physical conclusion is scientifically valid when honestly reported, **only after** every numerical validation requirement (`P2-R9-F1`–`F5` + review-discovery robustness) has been genuinely executed on the declared geometry with reproducible evidence. Synthetic regression tests never substitute for full-article numerical evidence.
3. **Protected Frozen Baselines (Zero Modifications):**
   - `electrostatics_baseline.py` (`97f65dfa25db7730323edd5e52c98b17371fdeaa`)
   - `electrostatics_numerics.py` (`a29f1f3a55946f33760179677dd3dbeb6a2ebde2`)
   - `docs/V1_SOLVER_INTEGRATION_SPEC.md` (`3ccf8ae0e8caa4d367d93eddd173dda98a13f00a`)
   - `docs/V2_FORCE_STORY_SPEC.md` (`7d4b66be574b937f3750d135f351d3b1e6e3f142`)

---

## 2. Predeclared Numerical Methodology & Acceptance Criteria

### 2.1 Fixed Physical Geometry & Nested Face-Conforming 3D Finite-Volume Refinement (`P2-R9-F1`, `P2-R9-F4`)
- **Physical Breakpoint Pinning:** Every conductor face, dielectric boundary, and outer enclosure wall lies on **exact physical coordinates in meters** (`x_faces`, `y_faces`, `z_faces`) that remain invariant across all refinement levels.
- **Strictly Nested Subdivisions:** Coarse base intervals `(dx_base, dy_base, dz_base)` are subdivided by exact integer refinement factors `k ∈ {1, 2, 3}` (or `{1, 2, 4}` for uniform factor-2 nesting) within every physical sub-interval so that:
  - Physical dimensions (`blade_length_m = 0.1016 m`, `gap_spacing_m = 0.00635 m`, `blade_height_m = 0.00635 m`, `blade_thickness_m = 0.00127 m`, `ground_plane_thickness_m = 0.00025 m`, `base_plate_width_m = 0.05715 m`, `ground_plane_width_m = 0.0508 m`) have **exact ratio `1.000000`** on every grid level.
  - Smooth geometric stretching is permitted **only** inside the exterior enclosure margin zones, subdivided consistently across nested levels so refinement ratios `r_21 = h_1 / h_2` and `r_32 = h_0 / h_1` are uniform and exact across the entire domain.
- **Independent `0.25 mm` Ground-Sheet Representation Control:**
  - Mode A (`finite_thickness_0p25mm`): exact `0.25 mm` physical slab resolved by `k` cells (`0.25 mm / k` thickness per cell) with zero thickness drift across levels.
  - Mode B (`zero_thickness_sheet_face_dirichlet`): independent zero-thickness conductive sheet representation pinned at the exact nominal ground mid-plane `x_gnd_center`, enabling direct quantification of finite-thickness vs thin-sheet modeling sensitivity `|F(0.25 mm) - F(thin sheet)|`.

### 2.2 Solver Convergence & Linear-Algebra Residual Tolerances
- **Discretization:** Cell-centered 3D variable-permittivity finite-volume discretization $-\nabla \cdot (\varepsilon_0 \varepsilon_r \nabla \Phi) = 0$ with harmonic face permittivity $\varepsilon_f = \frac{\Delta_L + \Delta_R}{\Delta_L/\varepsilon_L + \Delta_R/\varepsilon_R}$ (exact normal displacement $D_n$ continuity across every cell face). The resulting free-node stiffness matrix $A_{ff}$ is strictly symmetric positive definite (SPD).
- **Iterative Solver:** Jacobi-preconditioned Conjugate Gradient (`scipy.sparse.linalg.cg`) with predeclared relative residual tolerance **`rtol = 1e-10`** (target achieved `||A u - b||_2 / ||b||_2 <= 1e-9`, `maxiter = 6000`).
- **Residual Contamination Guard:** Any multi-level delta `|F_{k+1} - F_k|` is flagged `SOLVER_RESIDUAL_CONTAMINATED` (unqualified) if `max(u_solver_k, u_solver_{k+1}) > 0.05 * |F_{k+1} - F_k|` (unless both differences and residuals are below `1e-12 N` exact zero tolerance).

### 2.3 Multi-Body & Axial Discretization Error Qualification (`P2-R9-F4`)
- **Per-Body Independent Evaluation:** Compute multi-level convergence independently for all six quantities: `blade`, `ground`, `dielectric`, `wall`, `net`, and `h1_half_factor` across **≥3 matched physically fixed grids** (`k_0 < k_1 < k_2`).
- **Zero-Self-Difference Prohibition:** Finest-grid error MUST NEVER be computed as `|F_finest - F_finest| = 0.0`.
- **Exact Zero Exception:** If `|F_2 - F_1| <= 1e-14 * scale` AND `|F_1 - F_0| <= 1e-14 * scale` AND solver residuals are near machine precision (e.g., an exact analytical symmetry/null benchmark), report `0.0` with status `EXACT_OR_ZERO_VARIATION` without manufacturing artificial positive noise.
- **Generalized Observed Order $p_{\text{obs}}$:** Solve `(F_1 - F_0)/(F_2 - F_1) = (r_32^p - 1)/(1 - r_21^(-p))` (reducing to `ln((F_0 - F_1)/(F_1 - F_2))/ln(r)` for uniform `r`).
- **Qualification Predicates:**
  - Monotonic convergence: `(F_2 - F_1) * (F_1 - F_0) > 0`
  - Contraction: `|F_2 - F_1| < |F_1 - F_0|`
  - Valid asymptotic order window: `0.5 <= p_obs <= 3.5`
  - Clean solver residual: not residual-contaminated.
  - When all predicates pass: report Richardson extrapolate $F_{\text{extrap}}$ and Roache GCI estimate ($F_s = 1.25$ for ≥3 grids) explicitly labeled **`RICHARDSON_GCI_ESTIMATE_NOT_MATHEMATICAL_GUARANTEED_BOUND`**.
  - When ANY predicate fails (oscillatory, diverging, out-of-range $p_{\text{obs}}$, or residual-contaminated): set `is_asymptotic_qualified = False`, report a non-zero conservative diagnostic envelope `max(|F_2 - F_1|, |F_1 - F_0|)` on the finest level, and fail-close the discrimination gate (`UNQUALIFIED_MESH_CONVERGENCE`).
- **Axial (`z`) Study Qualification:** Default ≥3 matched $z$-refinement levels (`subdivisions = (1, 2, 4)`), per-body evaluation, and structured `axial_study_provenance` object verified inside `evaluate_physical_scale_discrimination_gate()`.

### 2.4 Independent 3D Dielectric Mechanical Closure & Virtual Work (`P2-R9-F3`)
- **Fixed-Voltage Coenergy Convention:** Under fixed Dirichlet electrode potentials $V = \text{const}$, the electrostatic coenergy is
  $$W_e^*(\mathbf{x}_d) = +\frac{1}{2}\sum_{\text{cells}} \varepsilon_0 \varepsilon_{r,c} |\mathbf{E}_c|^2 \Delta V_c = +\frac{1}{2}\sum_{\text{faces}} \frac{1}{2}\varepsilon_0 \varepsilon_f \frac{(\Phi_+ - \Phi_-)^2}{\Delta_f} A_f$$
  (using exact discrete finite-volume bilinear form $\frac{1}{2}\Phi^T A_{\text{full}} \Phi$ so discrete coenergy is **algebraically consistent** with the linear system!). The exact virtual-work force on a dielectric body shifted by $+\delta x$ at fixed voltage is:
  $$F_{x,\text{vw}}^{\text{diel}} = +\left.\frac{\partial W_e^*}{\partial x_d}\right|_{V=\text{const}} = +\frac{W_e^*(x_d + \delta x) - W_e^*(x_d - \delta x)}{2\delta x}.$$
- **Face-Conforming Korteweg–Helmholtz Surface Traction (Documented Outward Normals):**
  On every dielectric-vacuum cell face $f$ with outward unit normal $\hat{\mathbf{n}} = (n_x, n_y, n_z)$ pointing **from dielectric ($\varepsilon_r$) into vacuum ($1$)**:
  $$t_{x,f} = n_x \cdot \frac{1}{2}\left[\left(1 - \frac{1}{\varepsilon_r}\right)\frac{D_{n,f}^2}{\varepsilon_0} + \varepsilon_0(\varepsilon_r - 1)E_{t,f}^2\right],$$
  where $D_{n,f} = -\varepsilon_0 \varepsilon_f (\Phi_+ - \Phi_-)/\Delta_{x,f}$ (exact face-normal flux) and $E_{t,f}^2 = E_{y,f}^2 + E_{z,f}^2$ (face-interpolated continuous tangential field).
- **Three-Way Mechanical Closure Comparison & Predeclared Tolerances:**
  Compare across ≥3 refinement levels:
  1. `F_diel_contour` (closed vacuum Maxwell stress box difference `F_article_box - (F_blade_box + F_ground_box)`),
  2. `F_diel_interface` (conforming face Korteweg–Helmholtz integral),
  3. `F_diel_virtual_work` (smooth conforming-coordinate fixed-$V$ coenergy shape derivative $\partial W_e^*/\partial x_d|_V$).
  - **Analytical 3D Benchmark Acceptance Tolerance (3D dielectric slab inserted in fixed-$V$ parallel-plate capacitor):**
    - Relative error vs analytical $F_{\text{analytic}} = -\frac{1}{2}\varepsilon_0(\varepsilon_r - 1)(V^2/d) L_z$ (sign per insertion direction) and pairwise three-way agreement **`<= 5.0%` at finest benchmark grid** AND **monotone contraction of discrepancy across ≥3 refinement levels** (`err_fine < err_coarse`).
  - **FIG. 21 Dielectric Closure Tolerance:**
    - Predeclared mechanical closure target: pairwise three-way agreement **`<= 5.0%` relative** AND absolute closure residual **`< 23.7 µN`** (`2.37e-5 N`), with documented contraction check across ≥3 grids.
    - If FIG. 21 achieves clean conforming three-way agreement (`<= 5%`) between contour, interface, and virtual work while absolute whole-device residual or sensitivity remains `> 23.7 µN`, report both facts accurately: dielectric operator closure verified vs physical-scale discrimination still unresolved! If three-way agreement itself exceeds `5%` or fails to contract, keep dielectric closure explicitly `UNVERIFIED_CLOSURE_TOLERANCE_EXCEEDED`.

### 2.5 Per-Grid Domain Clearance Sensitivity & Truncation Qualification (`P2-R9-F2`)
- **Zero Coarse-to-Fine Copying:** `run_3d_mesh_convergence_study()` MUST NEVER copy `u_clearance_base` from the coarsest grid onto finer grids. Every grid level requiring domain evaluation runs its own ≥3-clearance sweep (`clearance_multipliers = (1.0, 1.5, 2.0)` or `(1.0, 2.0, 3.0)`), or explicitly records `None` (`UNCALIBRATED_ON_THIS_GRID`) when clearance sweep is disabled.
- **Strict Three-Way Quantity Separation:**
  1. `finite_3d_enclosure_direct_wall_force_x_n` — physical grounded-wall electrostatic reaction.
  2. `domain_boundary_placement_sensitivity_n` — finite-box placement difference `max_body |F(m_{k+1}) - F(m_k)|` on that exact grid.
  3. `domain_truncation_error_estimate_n` + `domain_truncation_bound_status` — **monotonic decay alone is NOT sufficient** to declare an infinite-domain upper bound. Only an explicit asymptotic power-law extrapolation across ≥3 clearances with verified decay exponent $q \ge 1.0$ yields an asymptotic truncation *estimate* (`ASYMPTOTIC_POWER_LAW_ESTIMATE_NOT_PROVEN_BOUND`), and only if that estimate plus safety margin is `< 23.7 µN` can it pass the discrimination gate; otherwise remain explicitly fail-closed (`UNQUALIFIED_FINITE_BOX_SENSITIVITY_ONLY`).

### 2.6 Fail-Closed Uncertainty Budget & Correlated vs Independent Accounting (`P2-R9-F5`)
- **Full Combined Budget Rule:** `combined_uncertainty_rss_n` and `conservative_uncertainty_linear_n` MUST be `None` (`null` in JSON) whenever **ANY** of the six required components (`solver`, `closure`, `mesh_discretization`, `axial_z`, `domain_truncation`, `missing_parameter_model`) is `None`, non-finite, negative, uncalibrated, unqualified, or unbounded!
- **Correlated vs Independent Accounting:**
  - Report correlated systematic / discretization terms explicitly (`correlated_numerical_linear_sum_n = u_closure + u_mesh + u_axial + u_domain` when all 4 numerical terms are qualified; `None` otherwise) separate from quadrature RSS of independent terms (`independent_rss_n`) and total conservative linear sum (`conservative_linear_n`).
  - Partial known-component sums (`known_components_partial_rss_n`, `known_components_partial_linear_n`) carry mandatory status `"PARTIAL_KNOWN_COMPONENTS_ONLY_NOT_GATE_QUALIFYING"` and NEVER qualify the discrimination gate.

### 2.7 Governing Review Discovery Hardening
- `discover_governing_review_round(reviews_dir=None, require_match=False, allow_fallback=False)`:
  - Update `CURRENT_GOVERNING_REVIEW = "P2_R9_REMEDIATION"` matching archived [docs/reviews/2026-12-02-P2-CHATGPT-R9-REVIEW.md](../reviews/2026-12-02-P2-CHATGPT-R9-REVIEW.md).
  - Fail closed (`FileNotFoundError` / `ValueError`) when `reviews_dir` is missing, unreadable, or contains zero matching review files, unless `allow_fallback=True` (explicit override; forbidden when `require_match=True`).

---

## 3. Computational Budget & Artifact Separation

- **Fast CI Regression Suite (`tests/test_p2_exodus_patent.py`):** Exercises all unit, fail-closed, review-discovery, conforming 3D analytical dielectric virtual-work benchmark, multi-body convergence infrastructure, ground-sheet mode comparison, and fast 3-level FIG. 21 regression checks within standard CI budget (`< 3 min` added to CI).
- **Reproducible Full-Article R10 Evidence Study (`scripts/run_p2_r10_full_article_study.py`):** Runs the complete declared `101.6 mm` FIG. 21 3-level nested conforming refinement (`k ∈ {1, 2, 3}`), independent `0.25 mm` vs zero-thickness ground-sheet comparison, per-grid ≥3-clearance domain sensitivity sweeps, ≥3-level axial (`z`) refinement study, and 3-level conforming 3D dielectric virtual-work + analytical benchmark, exporting:
  - `docs/evidence/p2_r10_full_article_evidence.json` (strict `allow_nan=False` JSON containing exact source SHA, input geometry/parameter provenance, mesh coordinates & refinement ratios, solver residuals/tolerances, wall-clock runtime & peak memory via `tracemalloc`, per-body force & uncertainty tables, domain/axial convergence tables, dielectric three-way closure tables, and self-verified SHA-256 artifact digest).

---

## 4. Conditions Requiring an Inconclusive / Unverified Result

The evaluator and R10 evidence artifact MUST emit an explicit fail-closed `NOT_RESOLVED` / `UNVERIFIED` disposition if **any** of the following holds:
1. Any required uncertainty component (`solver`, `closure`, `mesh`, `axial`, `domain`, `model`) is `None`, unqualified, non-asymptotic, oscillatory, residual-contaminated, or unbounded (`missing_parameter_model_is_bounded = False`).
2. Any individual qualified uncertainty term or combined uncertainty exceeds **`23.7 µN`** (`2.37e-5 N`), or relative whole-system closure residual exceeds `0.5%`.
3. Dielectric three-way closure (contour vs conforming interface vs fixed-$V$ virtual work) exceeds `5.0%` relative discrepancy or fails to contract under refinement.
4. Domain placement sensitivity on the finest evaluated grid exceeds `23.7 µN` or lacks qualified decay.
5. `WHOLE-BODY THRUST: NOT MEASURED / NOT ESTABLISHED` holds unconditionally regardless of numerical outcomes.
