# Command-Line Interface

Install the project in editable mode, then run:

```cmd
ai-eval-check examples/minimal-evaluation-package.json
```

Or use the module entry point:

```cmd
python -m ai_eval_automation.cli examples/minimal-evaluation-package.json
```

Use `--json` for machine-readable output:

```cmd
ai-eval-check examples/minimal-evaluation-package.json --json
```

The command loads the package and runs readiness validation. If readiness passes and `execution_plan.deterministic_validation` is `true`, it also runs the configured deterministic checks and prints each scenario's result.

Exit codes:
- `0`: package passed readiness and all enabled deterministic checks passed (or deterministic validation was disabled).
- `1`: readiness blockers were found, or at least one deterministic check failed.
- `2`: package could not be loaded.

A package can display `PACKAGE READY` and still exit with code `1` if deterministic validation fails. These are separate outcomes: readiness says the package is structurally eligible; deterministic validation says whether its configured text rules passed.

The CLI does not call the SUT, run an AI Evaluator, or make external API requests.
