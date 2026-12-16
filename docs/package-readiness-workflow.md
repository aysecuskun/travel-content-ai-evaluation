# Package Workflow

The package workflow runs the following stages in order:

1. **JSON Package Loader** reads a UTF-8 JSON object from disk and reports controlled load errors.
2. **Readiness Validator** checks required fields, scenario structure, evidence references and hashes, execution-plan compatibility, and Gold Label isolation.
3. **Deterministic Validator** runs only when readiness passes and `execution_plan.deterministic_validation` is explicitly set to `true`.

## Run it from Python

```python
from ai_eval_automation import check_evaluation_package

result = check_evaluation_package("examples/minimal-evaluation-package.json")
print(result.to_dict())

if not result.package_loaded:
    print("The package could not be loaded.")
elif not result.ready:
    print("The package is blocked; inspect readiness_report.")
else:
    print("The package passed readiness checks.")
    for scenario_result in result.deterministic_reports:
        print(scenario_result.test_id, scenario_result.report.passed)
```

## Deterministic checks in a scenario

When deterministic validation is enabled, each scenario may define a `deterministic_checks` list:

```json
{
  "execution_plan": {
    "deterministic_validation": true
  },
  "scenarios": [{
    "test_id": "TEST-001",
    "artifact_content": "The artifact text being checked.",
    "deterministic_checks": [
      {
        "check_id": "CHK-001",
        "rule": "contains",
        "value": "artifact text"
      },
      {
        "check_id": "CHK-002",
        "rule": "not_contains",
        "value": "unsupported placeholder"
      }
    ]
  }]
}
```

Supported rules are `contains`, `not_contains`, and `matches_regex`. Matching is case-insensitive by default; a check can set `case_sensitive` to `true`.

If deterministic validation is enabled but a scenario has no checks, that scenario receives a failed `NO_CHECKS_DEFINED` result. Invalid check definitions also fail closed. A readiness blocker prevents all deterministic execution, and a disabled execution-plan flag leaves `deterministic_reports` empty.

## Keep the outcomes separate

- `result.ready` reports only whether the package passed readiness validation.
- `result.deterministic_reports` contains per-scenario deterministic rule outcomes.
- A package can be ready while one or more deterministic checks fail.
- A deterministic pass confirms only that the configured text rules matched. It does **not** establish factual accuracy, evidence support, or overall content quality.

This workflow does not invoke the SUT, an AI Evaluator, or external services. It does not make publication decisions.
