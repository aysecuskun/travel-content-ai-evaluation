"""Run exactly one live OpenAI evaluation and compare it with its approved Gold Label.

The Gold Label is loaded separately and is never included in the model input.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import tempfile
from typing import Any, Sequence

from dotenv import load_dotenv

load_dotenv(override=True)

from .gold_labels import load_gold_label_dataset
from .openai_evaluator import OpenAIResponsesEvaluator
from .package_loader import load_evaluation_package
from .workflow import check_evaluation_package


MODEL_RATES_USD_PER_MILLION = {
    "gpt-6.2-sol": {"input": 2.00, "cached_input": 0.10, "output": 10.00},
    "gpt-6-luna": {"input": 0.10, "cached_input": 0.01, "output": 0.50},
}


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _read_gold_label(path: Path, test_id: str) -> str:
    dataset = load_gold_label_dataset(path)
    matches = [
        item for item in dataset["labels"]
        if item.get("test_id") == test_id
    ]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one approved Gold Label for {test_id}.")
    return matches[0]["evaluation_dimensions"]["factuality"]


def run_single_pilot(
    *,
    package_path: Path,
    gold_labels_path: Path,
    test_id: str,
    records_dir: Path,
    report_path: Path,
) -> dict[str, Any]:
    package = load_evaluation_package(package_path)
    scenarios = [
        item for item in package.get("scenarios", [])
        if isinstance(item, dict) and item.get("test_id") == test_id
    ]
    if len(scenarios) != 1:
        raise ValueError(f"Expected exactly one package scenario for {test_id}; found {len(scenarios)}.")

    # Load the expected label separately. It is deliberately not added to the package.
    expected_label = _read_gold_label(gold_labels_path, test_id)
    single_package = dict(package)
    single_package["scenarios"] = scenarios

    evaluator = OpenAIResponsesEvaluator()
    rates = MODEL_RATES_USD_PER_MILLION.get(evaluator.model or "")
    if rates is None:
        raise ValueError(
            f"No verified pricing configuration for model {evaluator.model!r}; "
            "stopping before any API request."
        )

    with tempfile.TemporaryDirectory(prefix="ai-eval-single-pilot-") as temp_dir:
        temp_package = Path(temp_dir) / "single-scenario-package.json"
        temp_package.write_text(
            json.dumps(single_package, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        workflow_result = check_evaluation_package(
            temp_package,
            evaluator=evaluator,
            run_records_dir=records_dir,
        )

    evaluations = workflow_result.evaluation_reports
    if len(evaluations) != 1:
        raise RuntimeError(
            "Pilot stopped without an API evaluation: package readiness failed "
            "or the selected scenario was not executable. "
            f"ready={workflow_result.ready}, evaluation_count={len(evaluations)}"
        )

    evaluation = evaluations[0]
    if evaluation.status != "success" or evaluation.output is None:
        raise RuntimeError(
            f"Live evaluation failed: {evaluation.error_code}: {evaluation.error_message}"
        )

    predicted_label = evaluation.output.factuality
    usage = evaluator.last_usage
    estimated_cost = None
    if usage and isinstance(usage.get("input_tokens"), int) and isinstance(usage.get("output_tokens"), int):
        cached_input_tokens = usage.get("cached_input_tokens", 0)
        if not isinstance(cached_input_tokens, int):
            cached_input_tokens = 0
        cached_input_tokens = min(cached_input_tokens, usage["input_tokens"])
        uncached_input_tokens = usage["input_tokens"] - cached_input_tokens
        estimated_cost = (
            uncached_input_tokens * rates["input"]
            + cached_input_tokens * rates["cached_input"]
            + usage["output_tokens"] * rates["output"]
        ) / 1_000_000

    report = {
        "report_type": "single_scenario_live_pilot",
        "created_at": _utc_now(),
        "test_id": test_id,
        "provider": evaluator.provider,
        "model": evaluator.model,
        "prompt_version": package.get("runtime", {}).get("prompt_version"),
        "status": evaluation.status,
        "model_decision": evaluation.output.to_dict(),
        "gold_label": {
            "value": expected_label,
            "source": "separately_loaded_approved_dataset",
            "sent_to_model": False,
        },
        "agreement": predicted_label == expected_label,
        "usage": usage,
        "estimated_cost_usd": estimated_cost,
        "pricing_usd_per_million_tokens": rates,
        "response_id": evaluator.last_response_id,
        "run_record_path": evaluation.run_record_path,
        "input_snapshot_excludes_gold_label": True,
        "workflow_ready": workflow_result.ready,
        "notes": (
            "Cost is estimated from provider-reported token usage and the listed "
            "standard token rates; it excludes any applicable taxes or other fees."
        ),
    }

    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-eval-run-pilot",
        description="Run one live OpenAI evaluation for a selected test ID.",
    )
    parser.add_argument("--package", type=Path, required=True)
    parser.add_argument("--gold-labels", type=Path, required=True)
    parser.add_argument("--test-id", default="GAL-ACC-001")
    parser.add_argument("--records-dir", type=Path, default=Path("evaluation_runs/galata-issue-1-live-pilot"))
    parser.add_argument("--report", type=Path, default=Path("datasets/galata-tower/reports/GAL-ACC-001-live-pilot-report.json"))
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        report = run_single_pilot(
            package_path=args.package,
            gold_labels_path=args.gold_labels,
            test_id=args.test_id,
            records_dir=args.records_dir,
            report_path=args.report,
        )
    except Exception as exc:
        print(f"LIVE PILOT FAILED: {type(exc).__name__}: {exc}")
        return 2

    print("SINGLE-SCENARIO LIVE PILOT COMPLETED")
    print(f"Test ID: {report['test_id']}")
    print(f"Model: {report['model']}")
    print(f"Model decision: {report['model_decision'].get('factuality')}")
    print(f"Gold Label: {report['gold_label']['value']}")
    print(f"Agreement: {report['agreement']}")
    print(f"Input tokens: {(report.get('usage') or {}).get('input_tokens')}")
    print(f"Output tokens: {(report.get('usage') or {}).get('output_tokens')}")
    print(f"Estimated cost (USD): {report['estimated_cost_usd']}")
    print(f"Run Record: {report['run_record_path']}")
    print(f"Report: {args.report}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
