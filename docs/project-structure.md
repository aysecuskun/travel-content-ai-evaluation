# Project Structure

This repository is an independent AI Evaluation practice and automation lab.
It stores evaluation methods, datasets, human-reviewed reference labels,
evaluator runs, and reports. Live end-to-end tests of the production agent
belong in the separate `travel-content-ai-agent` repository.

## Main directories

| Path | Purpose |
|---|---|
| `src/ai_eval_automation/` | Evaluation package loading, readiness checks, deterministic validation, evaluator adapters, metrics, run records, and workflow orchestration. |
| `tests/` | Automated tests for the evaluation framework. |
| `dashboard/` | Streamlit Evaluation Studio. |
| `datasets/` | Versioned scenarios, evidence, Gold Labels, evaluation packages, and summary reports. |
| `evaluation_runs/` | Individual mock and live evaluator execution records, grouped by run type. |
| `test-cases/` | Human-authored test scenarios and manual execution records. |
| `audits/` | Evidence-readiness audits, review decisions, and approval records. |
| `docs/` | Design notes, evaluator documentation, data contracts, and usage guidance. |
| `examples/` | Minimal, sanitized evaluation-package examples. |
| `scripts/` | Standalone helper scripts. |
| `templates/` | Reusable execution-record templates. |
| `.github/workflows/` | Continuous integration checks. |

## Evaluation artifacts

- Dataset definitions and Gold Labels are kept separate from evaluator predictions.
- Summary reports are stored under `datasets/galata-tower/reports/` and `evaluation_runs/reports/`.
- Per-scenario execution records are retained under `evaluation_runs/` so that historical runs remain auditable.
- Mock and live records are kept distinct; mock results must not be presented as live model results.

## Local development

Install the required optional dependencies as needed:

```bash
python -m pip install -e ".[dev,openai,dashboard]"
```

Run the automated tests:

```bash
python -m pytest -q
```

Start the dashboard:

```bash
streamlit run dashboard/app.py
```

Do not commit API keys, local virtual environments, caches, or other machine-specific
files. See the repository `.gitignore` for the ignored paths.
