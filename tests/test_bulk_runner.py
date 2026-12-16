import json
from pathlib import Path

from ai_eval_automation.bulk_package import build_bulk_package
from ai_eval_automation.bulk_runner import run_bulk_smoke_test


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "datasets" / "galata-tower"


def test_bulk_smoke_runner_creates_one_synthetic_record_per_scenario(tmp_path):
    package_path = tmp_path / "package" / "bulk.json"
    preparation_report = tmp_path / "preparation" / "report.json"
    build_report = build_bulk_package(
        manifest_path=DATA / "evaluation-scenarios" / "factuality-scenario-manifest-v1.json",
        gold_labels_path=DATA / "gold-labels" / "gold-labels-v2.json",
        evidence_path=DATA / "evidence-captures" / "factuality-evidence-capture-v1.json",
        artifact_record_path=DATA / "content-draft-7-input-record.md",
        package_output_path=package_path,
        report_output_path=preparation_report,
    )
    assert build_report["included_scenarios"] == 29

    records_dir = tmp_path / "run-records"
    report_path = tmp_path / "reports" / "smoke-test.json"
    report = run_bulk_smoke_test(
        package_path=package_path,
        records_directory=records_dir,
        report_path=report_path,
    )

    assert report["evaluation_type"] == "pipeline_smoke_test_only"
    assert report["model_evaluation_performed"] is False
    assert report["gold_label_comparison_performed"] is False
    assert report["package_ready"] is True
    assert report["checked_scenarios"] == 29
    assert report["run_record_count"] == 29
    assert report["status_counts"] == {"success": 29, "failed": 0}
    assert len(list(records_dir.glob("*.json"))) == 29

    records = [
        json.loads(path.read_text(encoding="utf-8"))
        for path in records_dir.glob("*.json")
    ]
    assert {item["test_id"] for item in records} == {
        f"GAL-ACC-{number:03d}" for number in range(1, 30)
    }
    assert all(item["provider"] == "mock" for item in records)
    assert all(item["model"] == "synthetic-smoke-test" for item in records)
    assert all(item["output"]["factuality"] == "unknown_unverified" for item in records)
    assert all("gold_label" not in item["input_snapshot"] for item in records)
    assert report_path.exists()
