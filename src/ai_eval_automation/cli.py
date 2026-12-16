"""Command-line interface for package readiness and deterministic checks."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Sequence

from .workflow import check_evaluation_package


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-eval-check",
        description="Load an evaluation package, check readiness, and run enabled deterministic checks.",
    )
    parser.add_argument("package", type=Path, help="Path to the evaluation package JSON file.")
    parser.add_argument(
        "--json",
        action="store_true",
        dest="json_output",
        help="Print the complete result as JSON.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    result = check_evaluation_package(args.package)
    payload = result.to_dict()

    if args.json_output:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    elif not result.package_loaded:
        print(f"PACKAGE LOAD FAILED [{result.load_error_code}]")
        print(result.load_error_message)
    elif not result.ready:
        print("PACKAGE BLOCKED")
        print(f"Checked scenarios: {result.readiness_report.checked_scenarios}")
        print(f"Readiness issues: {len(result.readiness_report.issues)}")
        for issue in result.readiness_report.issues:
            suffix = f" (test_id={issue.test_id})" if issue.test_id else ""
            print(f"- [{issue.code}] {issue.message}{suffix}")
    else:
        print("PACKAGE READY")
        print(f"Checked scenarios: {result.readiness_report.checked_scenarios}")
        print("No readiness issues found.")
        if result.deterministic_reports:
            failed = 0
            for item in result.deterministic_reports:
                status = "PASSED" if item.report.passed else "FAILED"
                print(f"DETERMINISTIC VALIDATION {status} [{item.test_id}]")
                failed += not item.report.passed
                for check in item.report.results:
                    print(f"- [{check.code}] {check.message} (check_id={check.check_id})")
            print(
                "Deterministic summary: "
                f"{len(result.deterministic_reports) - failed} passed, {failed} failed."
            )
        else:
            print("Deterministic validation: not enabled.")

    if not result.package_loaded:
        return 2
    if not result.ready:
        return 1
    if any(not item.report.passed for item in result.deterministic_reports):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
