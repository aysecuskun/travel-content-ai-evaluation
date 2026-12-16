
"""Tests for AI Evaluation Report generation."""

import json

import pytest

from ai_eval_automation.report import (
    EvaluationReportError,
    generate_evaluation_report,
)
from ai_eval_automation.run_records import (
    create_run_record,
    save_run_record,
)


def create_gold_dataset(path):
    dataset = {
        "gold_label_dataset_id": "GALATA-GOLD-LABELS",
        "version": "1.0.0",
        "description": "Human-approved Gold Labels.",
        "status": "approved",
        "labels": [
            {
                "test_id": "GAL-ACC-001",
                "evaluation_dimensions": {
                    "factuality": "correct",
                    "source_groundedness": "supported",
                },
                "review": {
                    "review_status": "approved",
                    "reviewer_role": "human_reviewer",
                    "reviewed_at": None,
                    "review_notes": "Approved.",
                },
                "reference_evidence_ids": [
                    "MINISTRY_REFERENCE",
                    "TURKISH_MUSEUMS_REFERENCE",
                    "TDV_REFERENCE",
                ],
            }
        ],
    }

    path.write_text(json.dumps(dataset), encoding="utf-8")


def create_record(
    directory,
    *,
    status="success",
    factuality="correct",
    source_groundedness="supported",
):
    if status == "success":
        output = {
            "test_id": "GAL-ACC-001",
            "factuality": factuality,
            "source_groundedness": source_groundedness,
            "rationale": "The claim is evaluated against reference evidence.",
            "confidence": 0.95,
            "evidence_refs": ["MINISTRY_REFERENCE"],
        }
        error = None
    else:
        output = None
        error = {
            "code": "EVALUATOR_EXECUTION_FAILED",
            "message": "Evaluator execution failed.",
        }

    record = create_run_record(
        test_id="GAL-ACC-001",
        status=status,
        provider="openai",
        model="test-model",
        prompt_version="content-v1",
        started_at="2026-12-16T10:00:00Z",
        completed_at="2026-12-16T10:00:01Z",
        latency_ms=1000,
        input_snapshot={
            "test_id": "GAL-ACC-001",
            "claim": "Test claim",
        },
        output=output,
        error=error,
    )

    save_run_record(record, directory)
    return record


def generate_report(gold_path, records_directory, records):
    return generate_evaluation_report(
        gold_label_path=gold_path,
        run_record_ids=[record.run_id for record in records],
        run_record_directory=records_directory,
    )


def test_generates_report_with_metrics_and_metadata(tmp_path):
    gold_path = tmp_path / "gold-labels.json"
    create_gold_dataset(gold_path)

    records_directory = tmp_path / "records"
    record = create_record(records_directory)

    report = generate_report(gold_path, records_directory, [record])

    assert report["gold_label_dataset_id"] == "GALATA-GOLD-LABELS"
    assert report["gold_label_version"] == "1.0.0"
    assert report["summary"]["total_runs"] == 1
    assert report["summary"]["successful_runs"] == 1
    assert report["summary"]["failed_runs"] == 0
    assert report["metrics"]["overall"]["exact_match_accuracy"] == 1.0


def test_report_contains_run_metadata(tmp_path):
    gold_path = tmp_path / "gold-labels.json"
    create_gold_dataset(gold_path)

    records_directory = tmp_path / "records"
    record = create_record(records_directory)

    report = generate_report(gold_path, records_directory, [record])
    run = report["runs"][0]

    assert run["run_id"] == record.run_id
    assert run["test_id"] == "GAL-ACC-001"
    assert run["provider"] == "openai"
    assert run["model"] == "test-model"
    assert run["prompt_version"] == "content-v1"
    assert run["latency_ms"] == 1000


def test_report_contains_evaluator_output(tmp_path):
    gold_path = tmp_path / "gold-labels.json"
    create_gold_dataset(gold_path)

    records_directory = tmp_path / "records"
    record = create_record(records_directory)

    report = generate_report(gold_path, records_directory, [record])

    assert report["runs"][0]["output"]["factuality"] == "correct"
    assert report["runs"][0]["output"]["confidence"] == 0.95


def test_report_counts_failed_runs_without_using_them_in_metrics(tmp_path):
    gold_path = tmp_path / "gold-labels.json"
    create_gold_dataset(gold_path)

    records_directory = tmp_path / "records"
    successful = create_record(records_directory)
    failed = create_record(records_directory, status="failed")

    report = generate_report(
        gold_path,
        records_directory,
        [successful, failed],
    )

    assert report["summary"]["total_runs"] == 2
    assert report["summary"]["successful_runs"] == 1
    assert report["summary"]["failed_runs"] == 1
    assert report["metrics"]["overall"]["exact_match_accuracy"] == 1.0

    failed_report_run = next(
        run for run in report["runs"] if run["status"] == "failed"
    )
    assert failed_report_run["error"]["code"] == "EVALUATOR_EXECUTION_FAILED"


def test_report_reflects_incorrect_evaluator_prediction(tmp_path):
    gold_path = tmp_path / "gold-labels.json"
    create_gold_dataset(gold_path)

    records_directory = tmp_path / "records"
    record = create_record(
        records_directory,
        factuality="incorrect",
    )

    report = generate_report(gold_path, records_directory, [record])

    assert report["metrics"]["overall"]["exact_match_accuracy"] == 0.0
    assert report["metrics"]["dimensions"]["factuality"]["accuracy"] == 0.0
    assert report["runs"][0]["output"]["factuality"] == "incorrect"


def test_report_rejects_empty_run_record_ids(tmp_path):
    gold_path = tmp_path / "gold-labels.json"
    create_gold_dataset(gold_path)

    with pytest.raises(EvaluationReportError):
        generate_evaluation_report(
            gold_label_path=gold_path,
            run_record_ids=[],
            run_record_directory=tmp_path / "records",
        )


def test_report_rejects_duplicate_run_record_ids(tmp_path):
    gold_path = tmp_path / "gold-labels.json"
    create_gold_dataset(gold_path)

    records_directory = tmp_path / "records"
    record = create_record(records_directory)

    with pytest.raises(EvaluationReportError, match="Duplicate"):
        generate_evaluation_report(
            gold_label_path=gold_path,
            run_record_ids=[record.run_id, record.run_id],
            run_record_directory=records_directory,
        )


def test_report_rejects_missing_run_record(tmp_path):
    gold_path = tmp_path / "gold-labels.json"
    create_gold_dataset(gold_path)

    with pytest.raises(EvaluationReportError, match="Unable to load"):
        generate_evaluation_report(
            gold_label_path=gold_path,
            run_record_ids=["missing-run-record"],
            run_record_directory=tmp_path / "records",
        )


def test_report_returns_none_metrics_when_all_runs_fail(tmp_path):
    gold_path = tmp_path / "gold-labels.json"
    create_gold_dataset(gold_path)

    records_directory = tmp_path / "records"
    failed = create_record(records_directory, status="failed")

    report = generate_report(gold_path, records_directory, [failed])

    assert report["summary"]["total_runs"] == 1
    assert report["summary"]["successful_runs"] == 0
    assert report["summary"]["failed_runs"] == 1
    assert report["metrics"] is None

def test_saves_report_as_json_and_loads_it_again(tmp_path):
    from ai_eval_automation.report import (
        load_evaluation_report,
        save_evaluation_report,
    )

    gold_path = tmp_path / "gold-labels.json"
    create_gold_dataset(gold_path)

    records_directory = tmp_path / "records"
    record = create_record(records_directory)

    report = generate_report(gold_path, records_directory, [record])

    output_path = tmp_path / "reports" / "galata-report.json"

    saved_path = save_evaluation_report(report, output_path)

    assert saved_path == output_path
    assert output_path.exists()

    loaded_report = load_evaluation_report(output_path)

    assert loaded_report == report
    assert loaded_report["gold_label_dataset_id"] == "GALATA-GOLD-LABELS"
    assert loaded_report["metrics"]["overall"]["exact_match_accuracy"] == 1.0


def test_saved_report_is_valid_json(tmp_path):
    from ai_eval_automation.report import save_evaluation_report

    gold_path = tmp_path / "gold-labels.json"
    create_gold_dataset(gold_path)

    records_directory = tmp_path / "records"
    record = create_record(records_directory)

    report = generate_report(gold_path, records_directory, [record])
    output_path = tmp_path / "report.json"

    save_evaluation_report(report, output_path)

    with output_path.open("r", encoding="utf-8") as file:
        loaded_json = json.load(file)

    assert loaded_json["report_type"] == "ai_evaluation_report"


def test_save_rejects_invalid_report_structure(tmp_path):
    from ai_eval_automation.report import (
        EvaluationReportError,
        save_evaluation_report,
    )

    with pytest.raises(EvaluationReportError, match="report_type"):
        save_evaluation_report(
            {"report_type": "invalid"},
            tmp_path / "report.json",
        )


def test_load_rejects_missing_report_file(tmp_path):
    from ai_eval_automation.report import (
        EvaluationReportError,
        load_evaluation_report,
    )

    with pytest.raises(EvaluationReportError, match="not found"):
        load_evaluation_report(tmp_path / "missing.json")


def test_load_rejects_malformed_json(tmp_path):
    from ai_eval_automation.report import (
        EvaluationReportError,
        load_evaluation_report,
    )

    invalid_path = tmp_path / "broken.json"
    invalid_path.write_text("{invalid json", encoding="utf-8")

    with pytest.raises(EvaluationReportError, match="Unable to read"):
        load_evaluation_report(invalid_path)


def test_load_rejects_inconsistent_summary(tmp_path):
    from ai_eval_automation.report import (
        EvaluationReportError,
        load_evaluation_report,
    )

    invalid_report = {
        "report_type": "ai_evaluation_report",
        "gold_label_dataset_id": "GALATA-GOLD-LABELS",
        "gold_label_version": "1.0.0",
        "summary": {
            "total_runs": 2,
            "successful_runs": 2,
            "failed_runs": 1,
        },
        "metrics": None,
        "runs": [],
    }

    path = tmp_path / "inconsistent.json"
    path.write_text(json.dumps(invalid_report), encoding="utf-8")

    with pytest.raises(EvaluationReportError, match="counts"):
        load_evaluation_report(path)


def test_saved_report_preserves_turkish_characters(tmp_path):
    from ai_eval_automation.report import (
        load_evaluation_report,
        save_evaluation_report,
    )

    report = {
        "report_type": "ai_evaluation_report",
        "gold_label_dataset_id": "GALATA-GOLD-LABELS",
        "gold_label_version": "1.0.0",
        "summary": {
            "total_runs": 0,
            "successful_runs": 0,
            "failed_runs": 0,
        },
        "metrics": None,
        "runs": [],
        "description": "İstanbul, Galata Kulesi ve değerlendirme.",
    }

    path = tmp_path / "turkish-report.json"
    save_evaluation_report(report, path)

    raw_content = path.read_text(encoding="utf-8")
    loaded_report = load_evaluation_report(path)

    assert "İstanbul" in raw_content
    assert loaded_report["description"] == report["description"]
