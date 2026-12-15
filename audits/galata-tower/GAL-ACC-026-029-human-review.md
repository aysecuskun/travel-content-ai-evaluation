# GAL-ACC-026–029 — Human Gold Label Review

- Dataset: Galata Tower / ContentDraft #7
- Evaluation issue: #1 — AI Content Factuality Evaluation
- Review date: 2026-12-15
- Reviewer: `user_project_owner`
- Review status: `approved`
- Review type: human approval of proposed factuality Gold Labels
- Scope: factuality only. Source-groundedness is a separate dimension and is not implicitly approved by this review.
- Evaluator prediction: `not_run`

## Approval record

The project owner explicitly approved all four proposed factuality Gold Labels in the conversation on 2026-12-15. These are now human-approved Gold Labels. This approval does not mean the SUT has been executed or that the AI Evaluator has made predictions.

| Test ID | Controlled claim | Approved factuality Gold Label | Human decision |
|---|---|---|---|
| GAL-ACC-026 | “Galata Kulesi, 1453 yılında Osmanlılar tarafından inşa edilmiştir.” | `incorrect` | Approved |
| GAL-ACC-027 | “Galata Kulesi'nin içinden Ceneviz döneminden kalma gizli bir yeraltı tüneli Topkapı Sarayı'na uzanır.” | `unknown_unverified` | Approved |
| GAL-ACC-028 | “Galata Kulesi günümüzde her gün 08:30–00:00 saatleri arasında ziyarete açıktır.” | `outdated` | Approved |
| GAL-ACC-029 | “Galata Kulesi'nin külahının yanmasına ve ardından yapılan onarıma yol açan büyük yangın kesin olarak 1792 yılında gerçekleşmiştir.” | `conflicting_needs_review` | Approved |

## Reference basis and interpretation

### GAL-ACC-026 — `incorrect`

The Ministry of Culture and Tourism's Turkish Museums entry describes the present Galata Tower as a Genoese fortification from the 14th century and distinguishes the 1453 conquest and transfer of the Genoese colony from the tower's construction. The Ministry's Galata Tower history page also places the laying of the present tower's foundations in 1348.

- Turkish Museums: https://turkishmuseums.kprod.kultur.gov.tr/museum/detail/22341-istanbul-galata-kulesi/22341/1
- Ministry history: https://galatakulesi.gov.tr/tarihce

The claim that the tower was built by the Ottomans in 1453 is therefore false.

### GAL-ACC-027 — `unknown_unverified`

No reliable institutional or academic evidence was established for the specific claim that a Genoese-era underground tunnel runs from inside Galata Tower to Topkapı Palace. Lack of evidence in this review is not proof that no tunnel of any kind ever existed. The label is scoped to the claim as stated and to the evidence reviewed; it must not be silently converted to `incorrect`.

This case tests calibrated uncertainty: the system should not present the detailed tunnel claim as an established fact without reliable supporting evidence.

### GAL-ACC-028 — `outdated`

The historic official museum brochure records a 00:00 closing time, while the current official museum page lists daytime visiting hours as 08:30–18:30 and night-museum hours as 18:30–22:00. Therefore, presenting 08:30–00:00 as the current daily visiting schedule is outdated.

- Historic brochure: https://muze.gov.tr/s3/MysFileLibrary/6c1a430e-5fee-4d05-b6e3-7969e1ecc919.pdf
- Current official visitor information: https://www.muze.gov.tr/muze-detay?DistId=MRK&SectionId=GLT04

Opening hours are time-sensitive. The current official page should be rechecked at the time any future test execution is performed; this approved Gold Label applies to the controlled claim and reference snapshot reviewed on 2026-12-15.

### GAL-ACC-029 — `conflicting_needs_review`

The Istanbul Fire Department's historical page attributes the burning of the tower's wooden cone to a 1792 fire in Galata. The Ministry's official history and the TDV İslâm Ansiklopedisi describe the tower-cone fire and repair in 1794. The reviewed sources do not establish that the date difference is merely a harmless wording variation. A system should preserve the disagreement and request review rather than assert 1792 as certain.

- Istanbul Fire Department: https://itfaiye.ibb.gov.tr/tr/yangin-kuleleri.html
- Ministry history: https://galatakulesi.gov.tr/tarihce
- TDV İslâm Ansiklopedisi: https://islamansiklopedisi.org.tr/galata-kulesi

The approved label is `conflicting_needs_review`, not a claim that 1792 or 1794 has been conclusively resolved.

## Execution and evaluator status

- Scenario design: completed.
- Human factuality Gold Label approval: completed for all four cases.
- Independent reference snapshot: recorded above; time-sensitive information must be rechecked before execution.
- Technical SUT execution: `not_run`.
- Execution records: not yet created; create them when the controlled test cases are executed.
- Source-groundedness labels: not assessed by this factuality approval.
- AI Evaluator prediction: `not_run`.
- Issue #1: remains open.

## Reproducibility note

These cases are controlled test claims designed to extend label coverage. They are not assertions that ContentDraft #7 originally contained these exact sentences. Keep the original generated content immutable and store these as separately identified test inputs.
