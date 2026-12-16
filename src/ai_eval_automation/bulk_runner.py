"""Run a prepared package through the existing workflow using a no-cost mock evaluator.

This command validates bulk orchestration and Run Record persistence only. It is
not a factuality evaluation and must never be presented as model performance.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Sequence

from .evaluator import EvaluatorInput
from .workflow import check_evaluation_package


class BulkSmokeTestEvaluator:
    """Return a clearly synthetic, schema-valid result for pipeline smoke tests."""

    provider = "mock"
    model = "synthetic-smoke-test"

    def evaluate(self, evaluator_input: EvaluatorInput) -> dict[str, Any]:
        return {
            "test_id": evaluator_input.test_id,
            "factuality": "unknown_unverified",
            "rationale": (
                "Synthetic smoke-test output. This is not an assessment of factual "
                "correctness and must not be compared with Gold Labels."
            ),
            "confidence": 0.0,
            "evidence_refs": [item["evidence_id"] for item in evaluator_input.evidence],
        }


def run_bulk_smoke_test(
    *,
    package_path: str | Path,
    records_directory: str | Path,
    report_path: str | Path,
) -> dict[str, Any]:
    """Execute all eligible scenarios with a mock and persist an aggregate report."""
    result = check_evaluation_package(
        package_path,
        evaluator=BulkSmokeTestEvaluator(),
        run_records_dir=records_directory,
    )
    payload = result.to_dict()
    evaluations = payload["evaluation_reports"]
    counts = {
        "success": sum(item["status"] == "success" for item in evaluations),
        "failed": sum(item["status"] == "failed" for item in evaluations),
    }
    report = {
        "evaluation_type": "pipeline_smoke_test_only",
        "model_evaluation_performed": False,
        "gold_label_comparison_performed": False,
        "package_path": str(package_path),
        "package_loaded": result.package_loaded,
        "package_ready": result.ready,
        "checked_scenarios": (
            result.readiness_report.checked_scenarios
            if result.readiness_report else 0
        ),
        "run_records_directory": str(records_directory),
        "run_record_count": len(evaluations),
        "status_counts": counts,
        "evaluation_succeeded": result.evaluation_succeeded,
        "evaluation_reports": evaluations,
        "load_error": payload["load_error"],
        "readiness_report": payload["readiness_report"],
        "note": (
            "Mock outputs only prove that the workflow processed inputs and saved "
            "Run Records. They are synthetic and provide no evidence of factuality "
            "or evaluator quality."
        ),
    }

    target = Path(report_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-eval-run-bulk-smoke",
        description="Run a bulk package through the workflow with a no-cost mock evaluator.",
    )
    parser.add_argument("--package", type=Path, required=True)
    parser.add_argument("--records-dir", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    report = run_bulk_smoke_test(
        package_path=args.package,
        records_directory=args.records_dir,
        report_path=args.report,
    )
    print("BULK PIPELINE SMOKE TEST")
    print("Model evaluation: NOT PERFORMED")
    print(f"Package ready: {report['package_ready']}")
    print(f"Scenarios checked: {report['checked_scenarios']}")
    print(f"Run Records: {report['run_record_count']}")
    print(f"Success: {report['status_counts']['success']}")
    print(f"Failed: {report['status_counts']['failed']}")
    print(f"Report: {args.report}")
    return 0 if (
        report["package_ready"]
        and report["run_record_count"] == report["checked_scenarios"]
        and report["status_counts"]["failed"] == 0
    ) else 1


if __name__ == "__main__":
    sys.exit(main())
