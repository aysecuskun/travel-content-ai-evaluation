# OpenAI Evaluator Adapter

## Purpose

The optional OpenAI adapter sends an `EvaluatorInput` to the OpenAI Responses API and requests a strict JSON Schema response. The returned data is still treated as untrusted and is validated by the framework's Evaluator output contract.

The adapter does not load, read, or send the human Gold Reference. It receives only the claim, scope note, requested dimensions, and evidence selected by `EvaluatorInput.from_scenario`.

## Evidence separation

- `independent_factuality_reference` evidence is used for the factuality decision.
- `producer_source_grounding` evidence is used for the source-groundedness decision.
- The producer source must not be treated as independent proof of factuality.

The model must return a rationale in Turkish, confidence between 0 and 1, and evidence IDs from the supplied input only.

## Install

The OpenAI SDK is optional. Install it in the project virtual environment:

```cmd
python -m pip install -e ".[dev,openai]"
```

## Configure in Windows CMD

Set the key in the current terminal session. Do not commit API keys to Git:

```cmd
set OPENAI_API_KEY=YOUR_API_KEY
set AI_EVAL_OPENAI_MODEL=YOUR_SUPPORTED_MODEL
```

These values are session-scoped and disappear when the terminal window is closed.

## Run one evaluation

The current pilot package intentionally has `execution_plan.evaluator_execution` set to `false`. The package has not yet been authorized for a model run. After the execution plan is explicitly enabled and the run-recording workflow is implemented, the CLI will be able to execute and persist evaluations.

For adapter-level development, a Python call can be made only after that approval and audit workflow are in place:

```python
import json
from pathlib import Path
from ai_eval_automation.evaluator import EvaluatorInput
from ai_eval_automation.openai_evaluator import run_openai_evaluation

package = json.loads(Path("datasets/galata-tower/automated/GAL-ACC-001-evaluation-package.json").read_text(encoding="utf-8"))
scenario = next(item for item in package["scenarios"] if item["test_id"] == "GAL-ACC-001")
evaluator_input = EvaluatorInput.from_scenario(scenario)
result = run_openai_evaluation(evaluator_input)
print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
```

Do not run this snippet yet for the current pilot: first implement an auditable run record and the Gold Label comparison as separate stages. Unit tests use a fake Responses client and never make paid API calls.

## Important limitations

- Strict JSON Schema validates response shape, not factual truth.
- Output contract validation checks labels, confidence, and evidence references; it does not prove that the model's reasoning is correct.
- A model result is a prediction, not a human Gold Label.
- Never report Mock Evaluator results as model accuracy.
- Record model name, prompt version, timestamp, latency, and usage/cost metadata when the execution workflow is implemented.
