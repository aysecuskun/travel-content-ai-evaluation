# Issue #1 — Factuality Evidence Readiness Audit

- Dataset: `GALATA-ISSUE-1-FACTUALITY`
- Scenario manifest: `datasets/galata-tower/evaluation-scenarios/factuality-scenario-manifest-v1.json`
- Gold Labels: `datasets/galata-tower/gold-labels/gold-labels-v2.json`
- Audit date: 2026-12-16
- Scope: evidence readiness for factuality-only evaluator inputs
- Status: `BLOCKED_PENDING_EVIDENCE_PAYLOADS`

## 1. Audit decision

All 29 scenario IDs have human-approved factuality Gold Labels. This audit does **not** approve evaluator execution. A URL, a human-review rationale, or a producer citation is not itself an evidence payload. Before a scenario is evaluator-ready, its package must contain the relevant source passage (or a documented bounded search record for an unverified claim), source identity/type, URL, capture date, and a stable content hash. Conflicting claims must preserve both sides of the conflict.

The existing ContentDraft snapshot contains 11 producer-side Wikipedia quotations, but four quotations are represented only by summaries and must be recovered verbatim. Producer-side citations must remain separate from independent factuality Ground Truth evidence.

## 2. Evidence readiness by scenario

| Test IDs | Human Gold Label | Known reference basis | Missing before evaluator execution |
|---|---|---|---|
| GAL-ACC-001 | correct | Ministry history page; Turkish Museums brochure; 2020 peer-reviewed article | Exact independent source passages and capture metadata |
| GAL-ACC-002 | correct | Ministry history page; Turkish Museums brochure; academic reassessment | Exact passages supporting the 1348 date, Genoese fortification context, and watchtower function |
| GAL-ACC-003 | partially_correct | Historical repair/intervention chronology; producer excerpt does not state the repair claim | Exact independent passages and explicit subclaim-level mapping; preserve the unsupported producer-source relationship |
| GAL-ACC-004 | correct | Historical use references described in the human review | Exact dated passages distinguishing prisoner use from later storage use |
| GAL-ACC-005 | correct | Historical use references described in the human review | Exact passage for the provision/storage use and its date range |
| GAL-ACC-006 | correct | Historical use references described in the human review | Exact passage for Mehterhâne use |
| GAL-ACC-007 | correct | Historical use references described in the human review | Exact passage for fire-observation use |
| GAL-ACC-008 | correct | Repair history; known 1792/1794 disagreement is relevant context | Exact passages for repairs after fires/storms; do not collapse the disputed fire date into a single fact |
| GAL-ACC-009 | correct | Restoration history, 1965–1967 | Exact passage distinguishing restoration from tourist-use conversion |
| GAL-ACC-010 | correct | Ministry/Turkish Museums history, 2020 museum/exhibition arrangement | Exact passage and scope (arrangement as museum/exhibition venue, not necessarily all restoration completion) |
| GAL-ACC-011 | correct | Turkish Museums museum description | Exact source passage |
| GAL-ACC-012 | conflicting_needs_review | Turkish Museums, TÜBİTAK publication, AKM; 62.59 m and 69.90 m measurements use different reference points | Exact passages and explicit measurement endpoints; retain the disagreement |
| GAL-ACC-013 | correct | İBB FAQ | Exact passage describing Romanesque style |
| GAL-ACC-014 | correct | Turkish Museums and AKM | Exact passage describing the stone cylindrical body |
| GAL-ACC-015 | correct | Turkish Museums | Exact passage and floor-count definition (basement, ground, mezzanine included) |
| GAL-ACC-016 | unknown_unverified | Turkish Museums and producer Wikipedia references | Historical exhibit list and date-specific museum configuration are not yet independently established; preserve as unverified if evidence remains unavailable |
| GAL-ACC-017 | correct | Turkish Museums; Hezârfen flight animation/simulation | Exact passage and floor/location context |
| GAL-ACC-018, GAL-ACC-023 | partially_correct | Turkish Museums and producer Wikipedia disagree on the temporary exhibition floor; binoculars are supported | Capture both exact passages; map the shared Ground Truth once and retain both scenario IDs |
| GAL-ACC-019, GAL-ACC-024 | correct | Turkish Museums, 8th-floor panoramic observation balcony | Exact passage; map the shared Ground Truth once and retain both scenario IDs |
| GAL-ACC-020 | correct | Turkish Museums, elevator ground to 6th floor | Exact passage |
| GAL-ACC-021 | correct | Turkish Museums, stone stairs ground to 4th floor | Exact passage |
| GAL-ACC-022 | correct | Turkish Museums, steel stairs 6th to 8th floor | Exact passage |
| GAL-ACC-025 | unknown_unverified | Producer source revision at generation time was not preserved; current pages are not a historical snapshot | Historical source snapshot is missing. Do not substitute today's page for the 2026-12-10 source state |
| GAL-ACC-026 | incorrect | Turkish Museums / Ministry history distinguish 14th-century Genoese tower from 1453 transfer | Exact passages establishing the construction/transfer distinction |
| GAL-ACC-027 | unknown_unverified | Human review reports no reliable institutional/academic confirmation of the specific tunnel claim | Document the bounded search protocol, sources/databases checked, search date, and limits. Absence of a found source is not proof of nonexistence |
| GAL-ACC-028 | outdated | Historical official brochure vs current official museum schedule | Exact dated historical and current official passages; record both effective dates and compare the time windows |
| GAL-ACC-029 | conflicting_needs_review | İstanbul Fire Department says 1792; Ministry history and TDV İslâm Ansiklopedisi say 1794 | Exact passages from all three sources; preserve the conflict without selecting a definitive year |

## 3. Global blockers and safeguards

1. **No fabricated excerpts or hashes.** The current audit notes and URLs are discovery metadata, not captured source payloads.
2. **No Gold Label leakage.** The evaluator input must not contain this Gold Label file, the approved labels, human-review conclusions, or any label-derived fields.
3. **Keep producer evidence separate.** The Wikipedia passages supplied during content generation are relevant to source-groundedness, not independent factuality Ground Truth.
4. **Temporal evidence must be versioned.** GAL-ACC-025 and GAL-ACC-028 require explicit historical/current capture dates. A current webpage cannot reconstruct a missing historical revision.
5. **Conflicts must remain visible.** GAL-ACC-012 and GAL-ACC-029 require multi-source evidence sets. GAL-ACC-018/023 require both floor-location passages.
6. **Duplicates are not independent samples.** GAL-ACC-018/023 and GAL-ACC-019/024 remain separate scenario IDs but share one Ground Truth each; aggregate factuality metrics must count 27 independent observations, not 29.
7. **Controlled challenges remain separate inputs.** GAL-ACC-026–029 are evaluator challenge cases, not claims extracted from ContentDraft #7 and not new SUT outputs.

## 4. Next evidence-capture sequence

1. Recover the four missing producer-side quotations verbatim from the original conversation or admin/source record; do not reconstruct them from summaries.
2. Capture exact independent passages for the well-bounded institutional facts first: GAL-ACC-001/002, 011, 013–015, 017, 019–022, 026.
3. Capture multi-source/conflict sets: GAL-ACC-003/008, 012, 018/023, 029.
4. Capture temporal evidence for GAL-ACC-028 with historical and current official pages.
5. Record the bounded search protocol for GAL-ACC-027. Keep GAL-ACC-016 and GAL-ACC-025 blocked if their historical evidence cannot be recovered.
6. Generate evaluator packages only for scenarios whose evidence passes schema and provenance validation. Do not force all 29 into one bulk run.

## 5. Current readiness summary

- Human-approved factuality Gold Labels: 29/29.
- Scenario IDs retained: 29.
- Independent factuality observations: 27.
- Evidence payloads fully validated for evaluator input: 0 (not yet assembled in this audit).
- Evaluator execution: not run.
- Paid model/API calls: not authorized and not performed.
