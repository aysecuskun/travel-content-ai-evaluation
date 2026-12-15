# Package Readiness Workflow

The package readiness workflow composes two existing components:

1. **JSON Package Loader** reads a UTF-8 JSON object from disk and reports controlled load errors.
2. **Readiness Validator** checks required fields, scenario structure, evidence references and hashes, execution-plan compatibility, and Gold Label isolation.

Use it from Python:

```python
from ai_eval_automation import check_evaluation_package

result = check_evaluation_package("examples/minimal-evaluation-package.json")
print(result.to_dict())

if result.ready:
    print("Package is ready for a later evaluation step.")
else:
    print("Package is blocked; inspect the reported errors.")
```

A ready result means only that the package passed the current readiness checks. It does **not** mean an AI Evaluator has run, an SUT has been called, or the content has been judged factually correct. This workflow does not start an evaluation run or make external API calls.

Load failures and readiness failures remain distinct:
- A load failure has `package_loaded=false` and a `load_error`.
- A readiness failure has `package_loaded=true` and one or more issues in `readiness_report`.
