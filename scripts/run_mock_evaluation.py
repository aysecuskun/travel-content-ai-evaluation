
"""Run a synthetic end-to-end evaluation pipeline without external API calls."""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from ai_eval_automation.evaluator import MockEvaluator
from ai_eval_automation.workflow import check_evaluation_package
from ai_eval_automation.report import (
    generate_evaluation_report,
    save_evaluation_report,
)


PACKAGE_PATH = (
    PROJECT_ROOT
    / "datasets"
    / "galata-tower"
    / "automated"
    / "GAL-ACC-001-evaluation-package.json"
)

GOLD_LABEL_PATH = (
    PROJECT_ROOT
    / "datasets"
    / "galata-tower"
    / "gold-labels"
    / "gold-labels-v1.json"
)

RUN_RECORDS_DIR = PROJECT_ROOT / "evaluation_runs" / "mock_run_records"
REPORT_PATH = (
    PROJECT_ROOT
    / "evaluation_runs"
    / "reports"
    / "mock-evaluation-report.json"
)
TEMP_PACKAGE_PATH = (
    PROJECT_ROOT
    / "evaluation_runs"
    / "mock-evaluation-package.json"
)


def main() -> None:
    print("=" * 65)
    print("AI EVALUATION - SYNTHETIC END-TO-END RUN")
    print("=" * 65)

    # 1. Load the original package without modifying it.
    with PACKAGE_PATH.open("r", encoding="utf-8") as file:
        package = json.load(file)

    # 2. Create a temporary execution copy.
    test_package = copy.deepcopy(package)
    test_package["evaluation_id"] = (
        package["evaluation_id"] + "-MOCK-TECHNICAL-TEST"
    )

    test_package["execution_plan"]["evaluator_execution"] = True

    for scenario in test_package["scenarios"]:
        scenario["execution_mode"] = "evaluator_execution"

    test_package["runtime"]["evaluator_version"] = "mock-evaluator-v1"
    test_package["runtime"]["prompt_version"] = "synthetic-fixture-v1"

    TEMP_PACKAGE_PATH.parent.mkdir(parents=True, exist_ok=True)

    with TEMP_PACKAGE_PATH.open("w", encoding="utf-8") as file:
        json.dump(test_package, file, ensure_ascii=False, indent=2)

    print("\n[1/5] Temporary package created.")
    print(f"      {TEMP_PACKAGE_PATH}")

    # 3. A deliberately non-matching synthetic response.
    # This is NOT a factual assessment of Galata Tower.
    mock_evaluator = MockEvaluator(
        {
            "factuality": "partially_correct",
            "source_groundedness": "partially_supported",
            "rationale": (
                "Synthetic fixture used only to test the technical "
                "evaluation pipeline. This is not a factual judgement."
            ),
            "confidence": 0.42,
            "evidence_refs": [
                "EVID-PRODUCER-WIKI-001",
                "EVID-MINISTRY-001",
            ],
        }
    )
    mock_evaluator.provider = "mock"
    mock_evaluator.model = "synthetic-fixture-v1"

    # 4. Run workflow and persist Run Records.
    result = check_evaluation_package(
        TEMP_PACKAGE_PATH,
        evaluator=mock_evaluator,
        run_records_dir=RUN_RECORDS_DIR,
    )

    if not result.package_loaded:
        raise RuntimeError(
            f"Package loading failed: {result.load_error_code} "
            f"- {result.load_error_message}"
        )

    if not result.ready:
        details = [
            f"{issue.code}: {issue.message}"
            for issue in result.readiness_report.issues
        ]
        raise RuntimeError("Package is not ready:\n" + "\n".join(details))

    if not result.evaluation_reports:
        raise RuntimeError(
            "No evaluation reports were created. Check execution_plan "
            "and scenario execution_mode."
        )

    failed = [
        item for item in result.evaluation_reports
        if item.status != "success"
    ]
    if failed:
        details = [
            f"{item.test_id}: {item.error_code} - {item.error_message}"
            for item in failed
        ]
        raise RuntimeError("Mock evaluation failed:\n" + "\n".join(details))

    run_record_ids = [
        item.run_record.run_id
        for item in result.evaluation_reports
        if item.run_record is not None
    ]

    if not run_record_ids:
        raise RuntimeError("No Run Record IDs were returned.")

    print("\n[2/5] Workflow completed.")
    print(f"      Successful evaluations: {len(result.evaluation_reports)}")
    print(f"      Run Record IDs: {run_record_ids}")

    # 5. Compare the synthetic prediction with approved Gold Labels.
    report = generate_evaluation_report(
        gold_label_path=GOLD_LABEL_PATH,
        run_record_ids=run_record_ids,
        run_record_directory=RUN_RECORDS_DIR,
    )

    # Explicitly identify the nature and limitations of this report.
    report["execution_context"] = {
        "run_type": "synthetic_mock",
        "evaluator_type": "MockEvaluator",
        "is_real_model_evaluation": False,
        "external_api_called": False,
        "gold_labels_used_as_evaluator_input": False,
        "notice": (
            "Synthetic fixture report. Metrics demonstrate pipeline "
            "integration only and must not be interpreted as model quality."
        ),
    }

    saved_path = save_evaluation_report(report, REPORT_PATH)

    print("\n[3/5] Run Records saved.")
    print(f"      Directory: {RUN_RECORDS_DIR}")

    print("\n[4/5] Gold Label comparison completed.")
    print(f"      Dataset: {report['gold_label_dataset_id']}")
    print(f"      Version: {report['gold_label_version']}")

    metrics = report.get("metrics")
    if metrics:
        print(f"      Dataset size: {metrics['dataset_size']}")
        print(f"      Exact match accuracy: {metrics['overall']['exact_match_accuracy']:.2%}")
    else:
        print("      Metrics unavailable.")

    print("\n[5/5] JSON report saved.")
    print(f"      {saved_path}")

    print("\n" + "=" * 65)
    print("SYNTHETIC PIPELINE RUN COMPLETED")
    print("This is NOT a real AI model evaluation.")
    print("=" * 65)


if __name__ == "__main__":
    main()
