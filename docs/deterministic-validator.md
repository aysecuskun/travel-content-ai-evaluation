# Deterministic Validator

## Purpose

The Deterministic Validator applies explicit, non-LLM rules to supplied artifact text. It does not decide whether a historical or factual claim is true, whether evidence semantically supports a claim, or whether an AI response is good overall.

This is intentionally separate from the Readiness Validator:

- **Readiness Validator:** checks whether an evaluation package satisfies prerequisites to proceed.
- **Deterministic Validator:** executes defined text rules against an artifact during an evaluation step.

## Supported rules

Each check is an object with a unique `check_id`, a `rule`, and a non-empty string `value`.

| Rule | Behavior |
|---|---|
| `contains` | Passes when the artifact contains the configured text. |
| `not_contains` | Passes when the artifact does not contain the configured text. |
| `matches_regex` | Passes when the configured regular expression matches the artifact. |

Text matching is case-insensitive by default. Set `case_sensitive: true` on an individual check to enable case-sensitive matching.

Invalid check definitions, unsupported rules, duplicate IDs, and invalid regular expressions produce controlled failed results. An empty check list is not treated as a successful evaluation.

## Example

```python
from ai_eval_automation import validate_deterministic_checks

report = validate_deterministic_checks(
    "Galata Kulesi ziyaret bilgilerini resmi kaynaktan kontrol edin.",
    [
        {
            "check_id": "TEXT-001",
            "rule": "contains",
            "value": "Galata Kulesi",
        },
        {
            "check_id": "TEXT-002",
            "rule": "not_contains",
            "value": "kesinlikle ücretsiz",
        },
    ],
)

print(report.to_dict())
```

## Result contract

The report contains:

- `passed`: true only when every defined check passes.
- `checked_checks`: number of supplied checks.
- `results`: one result per check, including its ID, rule, pass/fail state, stable result code, and message.

A rule failure is a test failure, not a package-loading or readiness failure.

## Scope and limitations

- The validator operates on the artifact text supplied by the caller; it does not fetch external files.
- It checks explicit text and format rules only.
- It cannot establish factual truth or semantic evidence support.
- Regular-expression patterns should come from trusted evaluation configuration. Arbitrary untrusted patterns should not be accepted in production without a bounded-regex strategy.
- It does not call the SUT, an AI Evaluator, or an external service.

## Tests

Run the complete suite:

```bash
python -m pytest
```
