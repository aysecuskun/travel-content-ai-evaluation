# Project Structure

```text
.
├── docs/
│   ├── json-package-loader.md
│   ├── project-structure.md
│   └── readiness-validator.md
├── src/ai_eval_automation/
│   ├── __init__.py
│   ├── package_loader.py
│   └── readiness.py
├── tests/
│   ├── test_package_loader.py
│   └── test_readiness.py
├── examples/minimal-evaluation-package.json
├── datasets/
├── test-cases/
├── audits/
├── templates/
├── pyproject.toml
├── README.md
└── EVALUATION_STANDARD.md
```

- `src/ai_eval_automation/`: framework source code.
- `tests/`: automated unit and integration tests for framework components.
- `examples/`: sanitized examples of data contracts.
- `datasets/`: versioned evaluation datasets.
- `test-cases/`: scenarios and execution records.
- `audits/`: human approvals and audit reports.
- `templates/`: reusable record templates.
- `docs/`: architecture and usage documentation.

The initial implementation deliberately has no database, web framework, dashboard,
or external runtime dependency. Add infrastructure only when the workflow requires it.
