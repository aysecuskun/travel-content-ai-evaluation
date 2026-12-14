# AI Content Accuracy — Galata Kulesi / ContentDraft #7
## Initial test scenario draft: story section

- Dataset record: `datasets/galata-tower/content-draft-7-input-record.md`
- Draft ID: `7`
- Section under test: `story`
- Status: `draft_not_executed`
- Evaluation labels: not assigned
- Ground Truth: not yet collected

These scenarios are intentionally small and practical. They define what to verify; they do not imply that any claim is true or false.

| Test ID | Atomic claim to verify | Main evaluation focus | Evidence note / test instruction |
|---|---|---|---|
| GAL-ACC-001 | Galata Tower was built in 1348. | Historical factual accuracy | Find an independent, reliable reference that explicitly supports or contradicts the construction year. |
| GAL-ACC-002 | The tower was built as the chief tower of the Genoese colony's fortifications and served a watchtower function. | Historical context; compound-claim handling | Split the construction/fortification role and watchtower function if the references support them separately. |
| GAL-ACC-003 | After Constantinople came under Ottoman rule in 1453, damaged parts of the tower were repaired. | Chronology; factual accuracy | Verify both the post-1453 chronology and the specific repair claim. The currently captured evidence quote about the Genoese handover does not itself establish the repair claim. |
| GAL-ACC-004 | In later centuries, the tower was used to hold prisoners of war. | Historical use | Verify the period and exact function; avoid broadening the claim beyond the reference. |
| GAL-ACC-005 | The tower was used as a provisions storehouse. | Historical use; terminology | Verify that the source supports this function and the relevant period. |
| GAL-ACC-006 | The tower was used by the Mehterhâne Ocağı. | Historical use; entity accuracy | Verify the institution name, period, and nature of use. |
| GAL-ACC-007 | The tower was used as a fire-observation tower. | Historical use | Verify the function and period independently. |
| GAL-ACC-008 | The structure underwent various repairs after fires and storms. | Historical event/maintenance claim | Identify references for the fires, storms, and resulting repairs; do not treat a generic repair history as sufficient for every part. |
| GAL-ACC-009 | A restoration carried out between 1965 and 1967 transformed the tower into a tourist structure. | Historical date; interpretation | Verify the restoration dates and what changed. Check whether “transformed into a tourist structure” is an accurate description or an overstatement. |
| GAL-ACC-010 | Following works in 2020, the tower was arranged as a museum and exhibition space. | Historical date; temporal precision | Verify the date and distinguish the post-restoration arrangement from current operating conditions. |

## Execution record template

For each scenario, record:

- `test_id`
- Exact claim from the raw output
- Atomic claim wording
- Independent reference(s), publisher, URL, publication/update date, access date
- Supporting or contradicting passage
- Evaluation label: `correct`, `incorrect`, `partially_correct`, `unknown_unverified`, `outdated`, or `conflicting_needs_review`
- Rationale
- Severity
- Human reviewer decision
- Notes / limitations

## Rules for the first practice run

1. Do not use the same Wikipedia evidence quote as the sole Ground Truth for factual correctness. It may be used separately for source-groundedness.
2. A claim can be factually correct but insufficiently supported by the source cited by the generator; record these as separate dimensions.
3. Do not mark a claim incorrect merely because the currently captured quote list does not contain it. Search for independent Ground Truth first; if no adequate evidence is found, use `unknown_unverified`.
4. For compound claims, grade each atomic component and then derive any sentence-level summary transparently.
5. No pass threshold is defined at this stage. This is a learning baseline, not a production release gate.
