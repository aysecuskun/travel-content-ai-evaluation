# Execution Record Template

> Copy this template for each actual test run. A test scenario describes what should be tested; an execution record documents one concrete run. Do not invent outputs, labels, dates, sources, or reviewer decisions. Use `not_recorded` or `not_applicable` when appropriate.

## 1. Run metadata

- Execution ID:
- Test ID:
- Dataset / reference set version:
- SUT repository:
- SUT commit:
- Agent:
- ContentDraft / workflow ID:
- Model:
- Prompt version:
- Run date (UTC or offset-aware):
- Evaluator type: `human` / `automated` / `LLM_assisted` / `hybrid`
- Evaluator name/version:
- Execution status: `executed` / `blocked` / `error` / `not_run`

## 2. Input and raw output

### Test input

Paste the exact input or identify the immutable input record.

### Raw model / agent output

Paste the exact output or provide an immutable artifact reference. Do not silently edit or normalize the original output.

## 3. Atomic claim or agent behavior under evaluation

For each claim/behavior, create one subsection. Do not combine multiple independently verifiable facts into one label.

### Claim / behavior 1

- Claim ID:
- Exact text / observed behavior:
- Atomic interpretation:
- Fact category / behavior category:
- Severity: `critical` / `high` / `medium` / `low` / `not_assessed`

#### Reference evidence

For each reference:
- Source title:
- Publisher / author:
- URL:
- Publication / update date:
- Accessed at:
- Exact supporting or contradicting passage:
- Evidence relationship / source dependency:
- Reference validity period (for changing facts):

#### Human reference decision

- Human factuality / behavior label:
- Gold Label status: `provisional` / `approved` / `rejected` / `not_reviewed`
- Human reviewer:
- Human review date:
- Rationale:
- Known ambiguity / limitation:

#### Automated evaluator decision

- Predicted label:
- Evaluator rationale:
- Evidence cited by evaluator:
- Confidence (if evaluator exposes a calibrated/defined score):
- Policy / schema compliance:
- Routing decision: `no_review` / `human_review` / `blocked`
- Evaluator-human agreement: `match` / `mismatch` / `not_compared`

#### Claim-level evaluation result

- Result: `PASS` / `FAIL` / `NEEDS_REVIEW` / `NOT_EVALUATED`
- Reason:
- Required follow-up:

Repeat Section 3 for every atomic claim or behavior.

## 4. Execution-level result

- Execution completed technically: `yes` / `no`
- Evaluation result: `PASS` / `FAIL` / `NEEDS_REVIEW` / `NOT_EVALUATED`
- Blocking failures:
- Unresolved review items:
- Summary rationale:
- Limitations:

Execution completion and evaluation success are separate. A technically completed run can still evaluate as FAIL or NEEDS_REVIEW.

## 5. Reproducibility and operational evidence

- Input artifact / hash:
- Output artifact / hash:
- Reference dataset commit:
- Logs / trace IDs:
- Token usage:
- API calls:
- Retry count:
- Latency:
- Estimated cost:
- Environment / configuration:
- Attachments / screenshots:

## 6. Review and sign-off

- Reviewer:
- Review status: `pending` / `approved` / `changes_requested`
- Review notes:
- Review date:

## Label guidance

### Factuality labels

- `correct`
- `incorrect`
- `partially_correct`
- `unknown_unverified`
- `outdated`
- `conflicting_needs_review`

### Source-groundedness labels (separate dimension)

- `supported`
- `partially_supported`
- `unsupported`
- `not_assessed`

A factually correct claim can still be unsupported by the producer's cited source. Conversely, a source may faithfully support a claim that is factually wrong; record the dimensions separately.

### PASS / FAIL / NEEDS_REVIEW

- `PASS`: the evaluated behavior meets its defined acceptance criteria and required evidence/policy checks.
- `FAIL`: a defined criterion is violated, such as a false claim, unsupported certainty, invalid evidence, missed mandatory check, or incorrect routing.
- `NEEDS_REVIEW`: evidence is ambiguous/conflicting, a required human decision is pending, or the evaluator cannot safely decide.
- `NOT_EVALUATED`: no valid evaluation has been performed.

An evaluator prediction is not a Gold Label. Human-approved reference decisions must be stored separately from automated predictions.
