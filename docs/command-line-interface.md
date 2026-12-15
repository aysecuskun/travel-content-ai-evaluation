# Command-Line Interface

Install the project in editable mode, then run:

```cmd
ai-eval-check examples/minimal-evaluation-package.json
```

Or use the module entry point without relying on the installed script:

```cmd
python -m ai_eval_automation.cli examples/minimal-evaluation-package.json
```

Use `--json` for machine-readable output:

```cmd
ai-eval-check examples/minimal-evaluation-package.json --json
```

Exit codes:
- `0`: package loaded and passed readiness validation.
- `1`: package loaded, but readiness validation found blockers.
- `2`: package could not be loaded.

The CLI only loads and validates the package. It does not call the SUT, run an AI Evaluator, or make external API requests.
