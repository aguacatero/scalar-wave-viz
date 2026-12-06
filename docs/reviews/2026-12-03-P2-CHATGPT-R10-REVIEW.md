# ChatGPT Independent Scientific Re-Review — P2 R10 (Verbatim Archive)

- **Repository:** `aguacatero/scalar-wave-viz`
- **Draft PR:** [#11](https://github.com/aguacatero/scalar-wave-viz/pull/11) (`p2-patent-geometry-exodus-2026-10-25`)
- **Governing Issue:** [#7](https://github.com/aguacatero/scalar-wave-viz/issues/7)
- **Canonical Review URL:** https://github.com/aguacatero/scalar-wave-viz/pull/11#pullrequestreview-6182165083
- **GitHub Review ID:** `6182165083`
- **GitHub Review Event:** `COMMENTED` (transport only — GitHub prohibits `REQUEST_CHANGES` on the authenticated account's own PR; scientific verdict is **CHANGES REQUIRED — P2 SCIENTIFIC BASELINE NOT ACCEPTED**)
- **Submitted At (UTC):** `2026-12-04T02:32:10Z`
- **Exact Reviewed PR HEAD SHA:** `9d86cc4d3912848a3cf9267acba47cb818fe25a2`
- **Exact Scientific Implementation SHA:** `23ad905ab9372f2c28600173bcb31c25b2f67187`
- **Disposition:** `CHANGES REQUIRED — P2 SCIENTIFIC BASELINE NOT ACCEPTED` (`4 HIGH, 1 MEDIUM, 0 LOW`)

---

## Verbatim Review Body

```markdown
# P2 R10 independent scientific re-review — CHANGES REQUIRED
Exact reviewed HEAD 9d86cc4d3912848a3cf9267acba47cb818fe25a2; scientific code SHA 23ad905ab9372f2c28600173bcb31c25b2f67187; governing R9 #6568647224. P2 NOT ACCEPTED; no merge authorization. GitHub does not permit REQUEST_CHANGES on own PR; COMMENT is transport only, not a change in scientific verdict.
Verified live draft PR, exact SHA, both successful workflow metadata records, four frozen blobs, PR36 merge, R9 archive, code/tests and committed evidence; code SHA one commit behind HEAD with evidence/handoff only. Full solver not independently rerun; complete CI logs not inspected. Current full-article gate correctly unresolved, totals null, residual 911.75 uN vs 23.7 uN, dielectric discrepancy 4133.77 uN, axial envelope 8114.66 uN, domain sensitivity 19774.60 uN, mesh envelope 79836.15 uN.
## Findings: 4 HIGH, 1 MEDIUM, blocking
**P2-R10-F1 HIGH — unsafe positive discrimination path.** exodus_hypothesis_evaluator.py L1797–2141, L2569–2580. Qualification defaults True, axial provenance optional, ordinary caller omits flags while supplying proxies. Gate tests RSS but not conservative linear/correlated sum. Counterexample: solver/model 1 uN each, closure/mesh/axial/domain 8 uN each, verified status, relative residual .001, all flags true, nominal 3-level provenance: RSS 16.06 uN, linear 34 uN, correlated subtotal 32 uN; gate resolves despite 23.7 uN threshold. Require explicit typed matching provenance, fail-closed defaults, conservative total criterion or justified covariance-aware alternative. Test missing/malformed/mismatched provenance, raw estimates and correlated counterexample.
**P2-R10-F2 HIGH — contour force mixes media and uses wrong face distance.** exodus_conforming_3d.py L1099–1181, L1630–1695, L812–818. Electrode contours on y/z dielectric boundaries and k=1 conductor-adjacent x faces use harmonic epsilon/center-to-center gradient rather than selected one-sided physical stress or conductor half-cell distance. Harmonic epsilon is a flux coefficient, not material stress. 4.20% agreement alone does not validate dielectric reaction. Use homogeneous free-medium contours or explicit one-sided/jump accounting; exact conductor fields; validate zero-thickness sheet field reconstruction (L1037–1096 ignores sheet mask); test unequal half cells, material jumps, contour offsets and independent electrode/whole-body force.
**P2-R10-F3 HIGH — domain estimate referenced to wrong solve; not a qualified bound.** exodus_conforming_3d.py L410–479, L1860–1895; generator L132–188. Last pair (1.5x→2x) sensitivity/remainder at 2x fed to gate on 1x. k=3 first-pair max 49.99 mN vs last 19.77 mN. Three-point fit sets domain_truncation_bound_is_qualified=True despite NOT_PROVEN_INFINITE_BOUND (k=2 true); net/wall not included in qualification. Distinguish estimates from validated bounds, reference to evaluated domain, include relevant net/H1 and independent holdout/larger domain or keep bound null. Control near-body mesh or quantify confounding.
**P2-R10-F4 HIGH — convergence qualification incomplete.** exodus_conforming_3d.py L161–245, L1897–1938, L1978–2051; generator L120–151. Repeated values with small residual do not prove zero continuum error; constant biased sequence returns qualified zero. Missing residuals default zero. Residual norm times blade force is only proxy. Axial study lateral k=1 but gate applied at k=3; no matched fine lateral transfer evidence, axial H1 missing, H1 half-factor p=.127 unqualified. Separate observed zero variation from proven exactness; validate residual/force error evidence, directional refinement and cross terms, H1 and absolute per-body criteria; keep GCI estimate distinct from bound.
**P2-R10-F5 MEDIUM — evidence integrity not semantic reproducibility.** generator L249–262 checks self-contained digest, finite values and four gate/status assertions, not source binding/full study semantics or recomputation. This candidate ancestry and blobs independently checked, but rehashed altered results could pass. Add source/checkout and input/code hash binding, schema/semantic checks, recomputation or deterministic regeneration comparison with tolerances and metadata excluded; test tampered/rehashed/stale artifacts.
## R9 matrix and governance
F1–F4 partial: full fixed geometry/ground control, per-level sweeps, VW and multilevel convergence are real progress; above defects remain. F5 null totals resolved for explicitly missing/unqualified components; positive path unsafe (R10-F1). Review discovery hardening implemented. No demonstrated thrust/discrimination. Keep PR11 draft/open/unmerged/manual-only, Track B 2/5, P3/P4, V3/V4 and physical construction unauthorized; preserve V0–V2 and frozen blobs. R11 scoped remediation and exact-SHA independent re-review required.
```
