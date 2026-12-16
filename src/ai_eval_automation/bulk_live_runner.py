
"""Run a bulk live OpenAI evaluation and compare results with approved Gold Labels.

Gold Labels are loaded separately and are never included in model inputs.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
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


EXCLUDED_TEST_IDS = {"GAL-ACC-001"}

MODEL_RATES_USD_PER_MILLION = {
    "gpt-6.2-sol": {"input": 2.00, "cached_input": 0.10, "output": 10.00},
    "gpt-6-luna": {"input": 0.10, "cached_input": 0.01, "output": 0.50},
}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class TrackingEvaluator:
    """Capture usage separately for every provider request."""

    def __init__(self, delegate: OpenAIResponsesEvaluator) -> None:
        self.delegate = delegate
        self.provider = delegate.provider
        self.model = delegate.model
        self.history: list[dict[str, Any]] = []

    def evaluate(self, evaluator_input: Any) -> dict[str, Any]:
        # Prevent a failed request from inheriting the previous request's usage.
        self.delegate.last_usage = None
        self.delegate.last_response_id = None

        error_type = None
        try:
            return self.delegate.evaluate(evaluator_input)
        except Exception as exc:
            error_type = type(exc).__name__
            raise
        finally:
            self.history.append({
                "test_id": evaluator_input.test_id,
                "usage": deepcopy(self.delegate.last_usage),
                "response_id": self.delegate.last_response_id,
                "provider_error_type": error_type,
            })


def estimate_cost(
    usage: dict[str, Any] | None,
    rates: dict[str, float],
) -> float | None:
    if not isinstance(usage, dict):
        return None

    input_tokens = usage.get("input_tokens")
    output_tokens = usage.get("output_tokens")
    cached_tokens = usage.get("cached_input_tokens", 0)

    if not isinstance(input_tokens, int) or not isinstance(output_tokens, int):
        return None
    if not isinstance(cached_tokens, int):
        cached_tokens = 0

    cached_tokens = min(max(cached_tokens, 0), input_tokens)
    uncached_tokens = input_tokens - cached_tokens

    return (
        uncached_tokens * rates["input"]
        + cached_tokens * rates["cached_input"]
        + output_tokens * rates["output"]
    ) / 1_000_000


def load_expected_labels(path: Path) -> dict[str, str]:
    dataset = load_gold_label_dataset(path)
    labels: dict[str, str] = {}

    for item in dataset["labels"]:
        dimensions = item["evaluation_dimensions"]
        if "factuality" in dimensions:
            labels[item["test_id"]] = dimensions["factuality"]

    return labels


def run_bulk_live(
    *,
    package_path: Path,
    gold_labels_path: Path,
    records_dir: Path,
    report_path: Path,
) -> dict[str, Any]:
    package = load_evaluation_package(package_path)
    scenarios = package.get("scenarios", [])

    if not isinstance(scenarios, list):
        raise ValueError("Package scenarios must be a list.")

    all_ids = [
        item.get("test_id")
        for item in scenarios
        if isinstance(item, dict)
    ]
    if len(all_ids) != len(set(all_ids)):
        raise ValueError("Package contains duplicate test IDs.")

    selected = [
        item for item in scenarios
        if isinstance(item, dict)
        and item.get("test_id") not in EXCLUDED_TEST_IDS
    ]

    if len(scenarios) != 29 or len(selected) != 28:
        raise ValueError(
            f"Expected 29 scenarios and 28 after exclusions; "
            f"found {len(scenarios)} and {len(selected)}."
        )

    if not any(
        item.get("test_id") in EXCLUDED_TEST_IDS
        for item in scenarios
        if isinstance(item, dict)
    ):
        raise ValueError("Previously evaluated scenario GAL-ACC-001 was not found.")

    expected_labels = load_expected_labels(gold_labels_path)
    missing_labels = [
        item["test_id"] for item in selected
        if item["test_id"] not in expected_labels
    ]
    if missing_labels:
        raise ValueError(f"Missing approved factuality Gold Labels: {missing_labels}")

    evaluator = OpenAIResponsesEvaluator()
    rates = MODEL_RATES_USD_PER_MILLION.get(evaluator.model or "")
    if rates is None:
        raise ValueError(
            f"No verified pricing configuration for model {evaluator.model!r}; "
            "stopping before any API request."
        )

    bulk_package = dict(package)
    bulk_package["scenarios"] = selected
    tracker = TrackingEvaluator(evaluator)

    with tempfile.TemporaryDirectory(prefix="ai-eval-bulk-live-") as temp_dir:
        temp_package = Path(temp_dir) / "bulk-live-package.json"
        temp_package.write_text(
            json.dumps(bulk_package, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

        workflow_result = check_evaluation_package(
            temp_package,
            evaluator=tracker,
            run_records_dir=records_dir,
        )

    if not workflow_result.ready:
        raise RuntimeError(
            "Bulk live run stopped because package readiness checks failed. "
            "No live evaluations should have been started."
        )

    evaluations = workflow_result.evaluation_reports
    if len(evaluations) != len(selected):
        raise RuntimeError(
            f"Expected {len(selected)} evaluation results; received {len(evaluations)}."
        )

    usage_by_id = {
        item["test_id"]: item
        for item in tracker.history
    }

    scenario_results: list[dict[str, Any]] = []

    for evaluation in evaluations:
        test_id = evaluation.test_id
        tracked = usage_by_id.get(test_id, {})
        usage = tracked.get("usage")
        cost = estimate_cost(usage, rates)

        output = evaluation.output
        predicted = output.factuality if output is not None else None
        expected = expected_labels[test_id]

        scenario_results.append({
            "test_id": test_id,
            "status": evaluation.status,
            "model_decision": output.to_dict() if output is not None else None,
            "gold_label": {
                "value": expected,
                "source": "separately_loaded_approved_dataset",
                "sent_to_model": False,
            },
            "agreement": predicted == expected if predicted is not None else None,
            "usage": usage,
            "estimated_cost_usd": cost,
            "response_id": tracked.get("response_id"),
            "provider_error_type": tracked.get("provider_error_type"),
            "error_code": evaluation.error_code,
            "error_message": evaluation.error_message,
            "run_record_path": evaluation.run_record_path,
        })

    successful = [
        item for item in scenario_results
        if item["status"] == "success"
    ]
    failed = [
        item for item in scenario_results
        if item["status"] != "success"
    ]
    compared = [
        item for item in successful
        if item["agreement"] is not None
    ]

    total_input = sum(
        item["usage"]["input_tokens"]
        for item in scenario_results
        if isinstance(item.get("usage"), dict)
        and isinstance(item["usage"].get("input_tokens"), int)
    )
    total_output = sum(
        item["usage"]["output_tokens"]
        for item in scenario_results
        if isinstance(item.get("usage"), dict)
        and isinstance(item["usage"].get("output_tokens"), int)
    )
    total_tokens = sum(
        item["usage"]["total_tokens"]
        for item in scenario_results
        if isinstance(item.get("usage"), dict)
        and isinstance(item["usage"].get("total_tokens"), int)
    )
    known_costs = [
        item["estimated_cost_usd"]
        for item in scenario_results
        if item["estimated_cost_usd"] is not None
    ]

    report = {
        "report_type": "bulk_live_evaluation",
        "created_at": utc_now(),
        "provider": evaluator.provider,
        "model": evaluator.model,
        "prompt_version": package.get("runtime", {}).get("prompt_version"),
        "package_path": str(package_path),
        "gold_labels_sent_to_model": False,
        "excluded_test_ids": sorted(EXCLUDED_TEST_IDS),
        "summary": {
            "selected_scenarios": len(selected),
            "evaluated_scenarios": len(scenario_results),
            "successful": len(successful),
            "failed": len(failed),
            "gold_label_comparisons": len(compared),
            "agreements": sum(item["agreement"] is True for item in compared),
            "disagreements": sum(item["agreement"] is False for item in compared),
            "agreement_rate": (
                sum(item["agreement"] is True for item in compared) / len(compared)
                if compared else None
            ),
            "input_tokens": total_input,
            "output_tokens": total_output,
            "total_tokens": total_tokens,
            "estimated_cost_usd": sum(known_costs),
            "scenarios_with_usage": len(known_costs),
        },
        "pricing_usd_per_million_tokens": rates,
        "cost_note": (
            "Estimated from provider-reported token usage and configured model rates. "
            "Scenarios without usage data are not included in the cost total. "
            "Taxes or other fees are excluded."
        ),
        "workflow_ready": workflow_result.ready,
        "scenario_results": scenario_results,
    }

    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-eval-run-bulk-live",
        description="Run bulk live OpenAI evaluations, excluding completed pilot IDs.",
    )
    parser.add_argument("--package", type=Path, required=True)
    parser.add_argument("--gold-labels", type=Path, required=True)
    parser.add_argument(
        "--records-dir",
        type=Path,
        default=Path("evaluation_runs/galata-issue-1-bulk-live"),
    )
    parser.add_argument(
        "--report",
        type=Path,
        default=Path("datasets/galata-tower/reports/GALATA-ISSUE-1-bulk-live-report.json"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    try:
        report = run_bulk_live(
            package_path=args.package,
            gold_labels_path=args.gold_labels,
            records_dir=args.records_dir,
            report_path=args.report,
        )
    except Exception as exc:
        print(f"BULK LIVE PILOT FAILED: {type(exc).__name__}: {exc}")
        return 2

    summary = report["summary"]
    print("BULK LIVE EVALUATION COMPLETED")
    print(f"Model: {report['model']}")
    print(f"Evaluated: {summary['evaluated_scenarios']}")
    print(f"Successful: {summary['successful']}")
    print(f"Failed: {summary['failed']}")
    print(f"Gold Label agreements: {summary['agreements']}")
    print(f"Gold Label disagreements: {summary['disagreements']}")
    print(f"Input tokens: {summary['input_tokens']}")
    print(f"Output tokens: {summary['output_tokens']}")
    print(f"Total tokens: {summary['total_tokens']}")
    print(f"Estimated cost (USD): {summary['estimated_cost_usd']:.8f}")
    print(f"Report: {args.report}")
    print(f"Run Records: {args.records_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
