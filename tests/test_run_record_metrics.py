
"""Tests for calculating metrics from persisted Run Records."""

import json

import pytest

from ai_eval_automation.gold_labels import GoldLabelError
from ai_eval_automation.run_records import (
    create_run_record,
    save_run_record,
)
from ai_eval_automation.run_record_metrics import (
    RunRecordMetricsError,
    evaluate_run_records,
)


@pytest.fixture
def gold_label_path(tmp_path):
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

    path = tmp_path / "gold-labels.json"
    path.write_text(json.dumps(dataset), encoding="utf-8")
    return path


def create_successful_record(
    directory,
    *,
    factuality="correct",
    source_groundedness="supported",
):
    record = create_run_record(
        test_id="GAL-ACC-001",
        status="success",
        provider="openai",
        model="test-model",
        prompt_version="test-v1",
        started_at="2026-12-16T10:00:00Z",
        completed_at="2026-12-16T10:00:01Z",
        latency_ms=1000,
        input_snapshot={
            "test_id": "GAL-ACC-001",
            "claim": "Test claim",
        },
        output={
            "test_id": "GAL-ACC-001",
            "factuality": factuality,
            "source_groundedness": source_groundedness,
            "rationale": "Test rationale.",
            "confidence": 0.95,
            "evidence_refs": ["MINISTRY_REFERENCE"],
        },
    )

    save_run_record(record, directory)
    return record


def create_failed_record(directory):
    record = create_run_record(
        test_id="GAL-ACC-001",
        status="failed",
        provider="openai",
        model="test-model",
        prompt_version="test-v1",
        started_at="2026-12-16T10:00:00Z",
        completed_at="2026-12-16T10:00:01Z",
        latency_ms=1000,
        input_snapshot={"test_id": "GAL-ACC-001"},
        error={"code": "EVALUATOR_FAILED"},
    )

    save_run_record(record, directory)
    return record


def test_calculates_metrics_from_successful_run_records(
    tmp_path,
    gold_label_path,
):
    record = create_successful_record(tmp_path)

    result = evaluate_run_records(
        gold_label_path=gold_label_path,
        run_record_ids=[record.run_id],
        run_record_directory=tmp_path,
    )

    assert result["dataset_size"] == 1
    assert result["overall"]["exact_matches"] == 1
    assert result["overall"]["exact_match_accuracy"] == 1.0


def test_detects_prediction_mismatch_in_run_record(
    tmp_path,
    gold_label_path,
):
    record = create_successful_record(
        tmp_path,
        source_groundedness="partially_supported",
    )

    result = evaluate_run_records(
        gold_label_path=gold_label_path,
        run_record_ids=[record.run_id],
        run_record_directory=tmp_path,
    )

    assert result["overall"]["exact_matches"] == 0
    assert result["dimensions"]["source_groundedness"]["accuracy"] == 0.0


def test_rejects_failed_run_record(
    tmp_path,
    gold_label_path,
):
    record = create_failed_record(tmp_path)

    with pytest.raises(RunRecordMetricsError):
        evaluate_run_records(
            gold_label_path=gold_label_path,
            run_record_ids=[record.run_id],
            run_record_directory=tmp_path,
        )


def test_rejects_missing_run_record(
    tmp_path,
    gold_label_path,
):
    with pytest.raises(RunRecordMetricsError):
        evaluate_run_records(
            gold_label_path=gold_label_path,
            run_record_ids=["missing-run-id"],
            run_record_directory=tmp_path,
        )


def test_rejects_duplicate_test_ids_across_run_records(
    tmp_path,
    gold_label_path,
):
    first = create_successful_record(tmp_path)
    second = create_successful_record(tmp_path)

    with pytest.raises(RunRecordMetricsError):
        evaluate_run_records(
            gold_label_path=gold_label_path,
            run_record_ids=[first.run_id, second.run_id],
            run_record_directory=tmp_path,
        )
