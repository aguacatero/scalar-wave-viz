# ChatGPT Independent P2 R9 Scientific Re-Review — CHANGES REQUIRED

**Repo:** `aguacatero/scalar-wave-viz` · **Draft PR #11** / Issue #7
**Reviewed exact source SHA:** `661681d9a6483dea5df77b68442730e7afc18889`
**Governing review:** [Independent R8](https://github.com/aguacatero/scalar-wave-viz/pull/11#issuecomment-6564571034)
**Disposition:** **CHANGES REQUIRED — P2 R9 SCIENTIFIC BASELINE NOT ACCEPTED.**
**Governance:** **DRAFT / OPEN / UNMERGED / MANUAL-ONLY**; no P2 merge permission and no P3 kickoff. Newly merged [PR #12](https://github.com/aguacatero/scalar-wave-viz/pull/12) establishes a **parallel visual-first V0 path**; its [Issue #13](https://github.com/aguacatero/scalar-wave-viz/issues/13) is independent of P2 science acceptance.

## Verified review evidence

- Exact R9 source HEAD independently confirmed live on Draft PR #11, 1 commit ahead of R8 `ab6cfd446fc6988897835bde6f2830403c326451`.
- [Actions CI run 41360582041](https://github.com/aguacatero/scalar-wave-viz/actions/runs/41360582041), job `125009889862`: **126 unit tests passed** (`Ran 126 tests in 574.942s`, `OK`), Exodus demo and manifest provenance/semantics gate passed. CI uses synthetic PR test-merge `d4190b5...` and records real source HEAD separately.
- Artifact `conventional-electrostatics-preview` ID `13106045091` has metadata digest `sha256:e1fb41874ba14c69a5334b0e651d7caef89d36b49e405758bbfb4792f8a7e19e` and matching source HEAD. Artifact ZIP **not** independently extracted/inspected; manifest source and CI validation implementation were reviewed.
- Exact modified evaluator, tests, workflow and R9 handoff/plan read from GitHub. The change set has no P0/P1 physics source modifications; previously independently recorded P0 baseline SHA is `97f65dfa25db7730323edd5e52c98b17371fdeaa`. This is a **code/scientific-method audit**, not independent execution of the full numerical solver or a physical experiment.

## R8 remediation matrix

| R8 finding | Independent R9 assessment |
| --- | --- |
| **R8-F1 — FIG21 full article vs surrogate** | **PARTIAL / HIGH remains.** Three-length regression and per-body/H1 tables are meaningful additions; honestly labeled `SINGLE_GRID_EMPIRICAL_LINEAR_FIT_OBSERVATION`. Only one grid resolution for 101.6 mm, no full-article refinement or thickness/boundary sensitivity convergence. |
| **R8-F2 — domain sensitivity** | **PARTIAL / HIGH remains.** Three clearance points, per-body deltas and non-infinite-bound labeling are improvements. Still reuses coarse-grid sensitivity at fine grids and classifies a finite difference as production numerical uncertainty without a validated bound. |
| **R8-F3 — dielectric closure** | **PARTIAL / HIGH remains.** Records nonzero intercept, component tables and fail-closed status; no independent FIG21 virtual work or interface/conforming-mesh convergence criterion. |
| **R8-F4 — axial and whole-body discretization** | **PARTIAL / HIGH remains.** Missing axial input correctly blocks an otherwise verified state; multi-body differences are now included, but not extrapolated per body, and zero differences to the finest mesh are used as if they were discretization errors. |
| **R8-F5 — manifest integrity** | **RESOLVED for tested manifest path.** Uncalibrated FIG21 uncertainty is `null` instead of 0/NaN; `allow_nan=False` and CI semantic + recursive finite checks are present. |
| **R8-M1 — H1 synthetic face bounds** | **RESOLVED for synthetic input validation.** Nonempty spans, reversed spans and positive finite spacings rejected. Solved near-face physics remains provisional. |
| **R8-M2 — review discovery** | **SUBSTANTIALLY RESOLVED** for current repo. Numeric review-round sorting and mismatch check added. When review directory is missing/empty it still silently returns constant despite `require_match=True` (low robustness concern). |

## Blocking findings and required R10 evidence

### P2-R9-F1 — HIGH — Full-length FIG21 still has no mesh-converged per-body and H1 evidence

Sources: [three-length single-grid fit, evaluator L2966–3070](https://github.com/aguacatero/scalar-wave-viz/blob/661681d9a6483dea5df77b68442730e7afc18889/exodus_hypothesis_evaluator.py#L2966-L3070); [surrogate multigrid test L550–681](https://github.com/aguacatero/scalar-wave-viz/blob/661681d9a6483dea5df77b68442730e7afc18889/tests/test_p2_exodus_patent.py#L550-L681).

Three lengths at **one grid** support a descriptive affine length *fit*, not a convergence certificate or a geometry-independent 7.22 mN end-cap law. The only three-level refinement still changes the **25.4 mm surrogate**, not the patent's **101.6 mm** declared FIG21 device. Test assertions that all inter-level blade/ground/net changes **exceed** the 23.7 µN discrimination target demonstrate failure; they do not establish convergence. Ground thickness remains 0.25 mm while lateral cells are ~1.27, 0.635, 0.423 mm, so the sheet is under-resolved and its discretized geometry changes with resolution. No full-article/ground-sheet-thickness convergence or prescribed tolerance for H1 has been established.

**R10:** Quantify and test multiple resolutions **at 101.6 mm**, at least one independently controlled ground-thickness/interface representation, and both absolute per-body/whole-body/H1 convergence criteria. Explicitly show what remains above the ~23.7 µN target; keeping it fail-closed is correct.

### P2-R9-F2 — HIGH — Boundary sensitivity remains only a finite-box difference and is copied between grids

Sources: [clearance sweep L2513–2616](https://github.com/aguacatero/scalar-wave-viz/blob/661681d9a6483dea5df77b68442730e7afc18889/exodus_hypothesis_evaluator.py#L2513-L2616), [mesh sweep L2681–2745](https://github.com/aguacatero/scalar-wave-viz/blob/661681d9a6483dea5df77b68442730e7afc18889/exodus_hypothesis_evaluator.py#L2681-L2745).

The three clearance multipliers 1.0/1.5/2.0 produce decaying differences, and explicit `FINITE_DIFFERENCE_PLACEMENT_SENSITIVITY_ESTIMATE_NOT_PROVEN_INFINITE_BOUND` is a welcome scientific correction. But `run_3d_mesh_convergence_study` still sets `u_clearance_base` only on coarsest grid, then **injects it unchanged into finer solves** as their `domain_boundary_clearance_uncertainty_n`. A finite-box difference — even if decreasing — is not yet an upper bound on infinite-domain truncation error. No tested fine-grid full FIG21 domain trend and validated extrapolated/error-bound construction is provided.

**R10:** Recalculate or independently establish a bound on domain sensitivity at each grid (including declared FIG21); carry both estimated sensitivity and any **validated** numerical bound as distinct quantities. Include >=3 domains and per-body/wall/net effects in published evidence; keep physical wall reaction separate. Current reported ~7.05 mN boundary sensitivity dwarfs 23.7 µN.

### P2-R9-F3 — HIGH — Dielectric reaction remains deliberately unverified; no numerical mechanical closure criterion

Source: [dielectric test L1719–1801](https://github.com/aguacatero/scalar-wave-viz/blob/661681d9a6483dea5df77b68442730e7afc18889/tests/test_p2_exodus_patent.py#L1719-L1801).

The test now reports nonzero linear-fit intercept (~19%) at different permittivities and two levels of a **shortened** FIG21 surrogate, with a component table. However it only asserts that interface-to-contour discrepancies are **positive**; it does not check contraction with mesh refinement or acceptance tolerance. Its component table tests the net residual **remains greater than 23.7 µN**, explicitly showing unclosed rather than converged mechanics. `finite_3d_dielectric_virtual_work_x_n=None` and `UNVERIFIED_PENDING_CONFORMING_INTERFACE_MESHING` are accurate fail-closed disclosures. These diagnostics do not remediate the missing independent 3D dielectric virtual-work/shape-derivative verification.

**R10:** Implement an independent FIG21 virtual-work benchmark with documented field-side/interface normals and conforming material mesh; check contour/interface/energy agreement quantitatively over mesh refinement, with a predeclared closure tolerance.

### P2-R9-F4 — HIGH — Multi-body "discretization uncertainty" uses blade extrapolation plus zero-to-finest differences, not whole-body bounds

Source: [post-refinement error construction L2817–2895](https://github.com/aguacatero/scalar-wave-viz/blob/661681d9a6483dea5df77b68442730e7afc18889/exodus_hypothesis_evaluator.py#L2817-L2895), [axial study L2899–2964](https://github.com/aguacatero/scalar-wave-viz/blob/661681d9a6483dea5df77b68442730e7afc18889/exodus_hypothesis_evaluator.py#L2899-L2964).

`f_extrap` is still extrapolated from the **blade** alone. For ground/dielectric/wall/net, `body_errors` uses `abs(results[-1].force - current.force)`; therefore **at the finest grid those four error estimates are exactly zero by construction**, irrespective of their unknown continuum error. The max of blade extrapolation and these zero-to-finest differences is not a conservative per-body bound. The separate z-only two-level study still assumes order `p=1` on **blade force alone**. The central gate's new axial-present predicate is useful but it checks only a non-null positive number, not provenance/independence/qualification. The standard mesh run forwards `r_res.z_mesh_discretization_uncertainty_n` which remains `None` without an external axial study; this is fail-closed, but cannot constitute completion of full 3D error qualification.

**R10:** Compute per-body and whole-device extrapolates/error estimates from three or more matched physically fixed grids, including z refinement; distinguish assumptions and correlated components from statistical independent uncertainties; provide real error bounds before treating values as passable gate inputs.

### P2-R9-F5 — MED — Combined uncertainty totals can still be numeric when physically required model/axial terms are missing

Source: [gate L1857–1930](https://github.com/aguacatero/scalar-wave-viz/blob/661681d9a6483dea5df77b68442730e7afc18889/exodus_hypothesis_evaluator.py#L1857-L1930), [ordinary solve and manifest L2355–2425](https://github.com/aguacatero/scalar-wave-viz/blob/661681d9a6483dea5df77b68442730e7afc18889/exodus_hypothesis_evaluator.py#L2355-L2425).

R9 correctly makes *uncalibrated domain* uncertainty `null` and never reports a resolved status without axial evidence. But when domain sensitivity **is present** while `missing_parameter_model_uncertainty_n=None` or `z_mesh_discretization_uncertainty_n=None`, the calculator silently substitutes `model_u_val=0.0` and/or `u_axial_val=0.0` **when computing `combined_rss_n` and `conservative_linear_n`**. The gate remains fail-closed, which is good, but those numerically finite totals can be mistaken for a full physically bounded error budget. Code docstring says null whenever *any required term* is unbounded, but implementation only nulls when domain is missing.

**R10:** Publish separate "known components only" partial sums with explicit incomplete-state labels, or set combined full uncertainty bounds to `None` whenever **any** required component is absent/unbounded. Add regression tests for missing model and missing axial terms, in addition to missing domain.

## Minor robustness note

`discover_governing_review_round(require_match=True)` uses numeric ordering and rejects a detected mismatch, but [L1619–1652](https://github.com/aguacatero/scalar-wave-viz/blob/661681d9a6483dea5df77b68442730e7afc18889/exodus_hypothesis_evaluator.py#L1619-L1652) still returns the manual constant if no review files can be discovered. For publication fail closed instead of silently accepting absent provenance, or ensure an explicit metadata override is justified.

## Final R9 disposition

**CHANGES REQUIRED — P2 SCIENTIFIC BASELINE NOT ACCEPTED.** Acknowledge genuine improvements: 3-point length fit now honestly single-grid; 3-domain trend and correct sensitivity caveat; dielectric nonclosure explicitly reported; z-evidence fail-closed predicate; strict JSON semantics in CI; input validation and numeric review metadata discovery. **No anomalous propulsion or 23.7 µN discrimination is established.**

Keep PR #11 DRAFT/UNMERGED, P0/P1 scientific baselines intact, P3 blocked. R10 pickup should address the four HIGH remaining quantitative model/closure issues and incomplete-budget reporting. **Do not block the independently approved, educational V0 user interface track** in [Issue #13](https://github.com/aguacatero/scalar-wave-viz/issues/13): it may visualize properly labeled established/illustrative fields without asserting validated thrust.
