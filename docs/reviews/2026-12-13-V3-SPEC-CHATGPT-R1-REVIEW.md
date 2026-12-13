# Canonical Independent V3-Spec R1 Review (Verbatim Archive)

- **Repository:** `aguacatero/scalar-wave-viz`
- **Pull Request:** `#38` (`docs/v3-test-article-planner-spec`)
- **Tracking Issue:** `#39`
- **Review ID:** `6317142618`
- **Canonical URL:** https://github.com/aguacatero/scalar-wave-viz/pull/38#pullrequestreview-6317142618
- **GitHub Transport State:** `COMMENTED` (transport only; explicit verdict is in verbatim body below)
- **Submitted At (UTC):** `2026-12-13T02:49:12Z`
- **Reviewed Commit SHA:** `dc36e6b99d593965912e2231cf3b87a10b518ffb`
- **Archive Note:** Named `2026-12-13-V3-SPEC-CHATGPT-R1-REVIEW.md` (not matching `*-P2-CHATGPT-R*-REVIEW.md`) so frozen P2 manifest provenance discovery remains undisturbed at `P2_R17_REMEDIATION`.

---

## Verbatim Review Body

## V3-Spec R1 independent source review
VERDICT: REQUEST CHANGES — V3-Spec only. 0 HIGH, 4 MEDIUM/BLOCKING, 1 LOW (nonblocking).
Reviewed HEAD: dc36e6b99d593965912e2231cf3b87a10b518ffb; base d435789507e77f55c6b3980575f017ab513875bb. Exact comparison confirms 4 docs only +454/-11, 1 ahead/0 behind, draft/open/unmerged. All four frozen blob IDs directly checked; R18 stored payload digest, 19 provenance records, 5 category counts and null/partial uncertainty fields checked against frozen evidence. Both exact-SHA workflow queries returned completed/success (PR 49050449272, push 49050402444). No independent solver/test execution or raw SHA recomputation; unchanged paths established by exact comparison. No merge or implementation authorization.

**V3S-R1-F1 MEDIUM/BLOCKING — projected asset integrity is not enforced by the normative runtime gate.** §5.3 predicates 1–4 compare copied source digest strings and selected fields, not the actual projected content against an independently pinned trusted digest or exact expected projection. E.g. change V's nominal value or reclassify r_tip as MODELING_ASSUMPTION with numeric zero, retain 19 records and source hash strings; listed predicates can pass. Alter partial diagnostics or swap valid control links likewise. §7.2 symbol-set and numeric checks do not close the runtime gap. Specify deterministic authoritative symbol/category/units/value/contexts/Charter/unknown mapping and exact control linkage and disclosure validation, strict schema and trusted projection binding (verify recomputed digest against independently pinned expected digest or equivalent exact comparison); reject duplicate/missing/extra IDs and all altered fields before rendering and exporting. Require negative fixtures with unchanged copied R18 hashes, reclassification, forged values/partial totals, wrong links.

**V3S-R1-F2 MEDIUM/BLOCKING — NC-WALL drops accepted non-unique inference qualification.** §4.2 NC-WALL and §4.1's verbatim-preservation assertion weaken frozen V2 §5 and its explicit NC-WALL DOM gate: measured reduction is only consistent with wall coupling, not uniquely diagnostic, after confounder control and uncertainty; any 2D trend is case-specific, not a universal 3D monotonic law. Restore those explicit limitations in record, UI, Markdown/JSON and tests; retain alternative confounders and combined uncertainty requirement. Avoid implying single-control identification elsewhere as well.

**V3S-R1-F3 MEDIUM/BLOCKING — export schema and cross-language canonical bytes underdetermined.** §6.1–6.3 specify indent/sort/newline but not number formatting, Unicode escaping, array ordering or exact Markdown rendering. Python and JS defaults differ (e.g., 0.0 vs 0 and exponent spelling). The JSON example uses placeholder strings instead of typed null-control records, and §5.3 uses different paths/status literals than §6.1 (evidence_provenance vs source_provenance; physical_discrimination_status code vs display text). Define distinct validated planner/export schemas and exact mapping, numeric canonicalization/finite-only policy, UTF-8 escaping, ordering, digest preimage, fixed source identity semantics, typed control records, and deterministic Markdown rendering with golden cross-language examples (including zero, scientific notation, Unicode, null and reordered arrays). Preserve raw exact SI diagnostics separate from display rounding.

**V3S-R1-F4 MEDIUM/BLOCKING — invalid state conflicts with persistent numeric disclosure requirement.** §3.2 requires numeric diagnostics on every V3 view, while §5.3 clears tables on invalid evidence without defining whether disclosure numbers survive, and §5.2 only mandates a subset of the disclosures. Specify explicit valid/unavailable state contracts: invalid evidence clears stale numeric content/preview and disables export, while trusted static non-validation/whole-body-thrust warnings and explicit unavailable evidence status remain visible; no numbers read from invalid payload. In valid state require all mandatory fields including qualification/covariance and partial qualifiers across every sub-view. Add transition and fault-injection acceptance criteria, including valid→invalid and export attempt.

**V3S-R1-L1 LOW — slice boundary clarity.** §5.1 requires functional export preview while §6 and §7.1 defer exporters to V3-C. State V3-B preview is unavailable/placeholder until separately authorized V3-C; no premature exporter implementation. Also distinguish the dated product vision status from current authorization via an explicit historical note if needed, without rewriting frozen contracts.

README checked against candidate diff; 60% milestone counts remain unchanged; V3 unchecked. Preserve P2 unresolved and no physical validation. R2 must be docs only; no frozen or scientific code/evidence edits, no merge, no V3-A/B/C implementation, P3/P4, V4, R19, Explorer P2 integration, physical construction or autonomous scheduling. Reconcile README, AGENTS, ROADMAP, exact-SHA CI and re-submit independently.
