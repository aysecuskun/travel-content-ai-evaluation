"""Command-line interface for checking evaluation package readiness."""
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
        description="Load an evaluation package and check whether it is ready.",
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
    elif result.ready:
        print("PACKAGE READY")
        print(f"Checked scenarios: {result.readiness_report.checked_scenarios}")
        print("No readiness issues found.")
    else:
        print("PACKAGE BLOCKED")
        print(f"Checked scenarios: {result.readiness_report.checked_scenarios}")
        print(f"Issues: {len(result.readiness_report.issues)}")
        for issue in result.readiness_report.issues:
            suffix = f" (test_id={issue.test_id})" if issue.test_id else ""
            print(f"- [{issue.code}] {issue.message}{suffix}")

    if not result.package_loaded:
        return 2
    return 0 if result.ready else 1


if __name__ == "__main__":
    sys.exit(main())
