
import json

import pytest

from ai_eval_automation.run_records import (
    RunRecordError,
    create_run_record,
    load_run_record,
    save_run_record,
)


def make_record(**overrides):
    data = {
        "test_id": "GAL-ACC-001",
        "status": "success",
        "provider": "openai",
        "model": "gpt-6.2-sol",
        "prompt_version": "evaluator-v1",
        "started_at": "2026-12-16T14:00:00+03:00",
        "completed_at": "2026-12-16T14:00:02+03:00",
        "latency_ms": 2000,
        "input_snapshot": {
            "test_id": "GAL-ACC-001",
            "claim": "Galata Kulesi 1348 yılında inşa edilmiştir.",
            "evidence_refs": ["EV-001", "EV-002"],
        },
        "output": {
            "factuality": "correct",
            "source_groundedness": "supported",
            "confidence": 0.95,
        },
    }
    data.update(overrides)
    return create_run_record(**data)


def test_successful_run_record_can_be_saved(tmp_path):
    record = make_record()

    saved_path = save_run_record(record, tmp_path)

    assert saved_path.exists()
    assert saved_path.suffix == ".json"


def test_failed_run_record_can_be_saved(tmp_path):
    record = make_record(
        status="failed",
        output=None,
        error={"code": "PROVIDER_ERROR", "message": "Provider unavailable."},
    )

    saved_path = save_run_record(record, tmp_path)

    assert saved_path.exists()
    stored = json.loads(saved_path.read_text(encoding="utf-8"))
    assert stored["status"] == "failed"
    assert stored["error"]["code"] == "PROVIDER_ERROR"


def test_each_run_has_a_unique_run_id():
    first = make_record()
    second = make_record()

    assert first.run_id
    assert second.run_id
    assert first.run_id != second.run_id


def test_model_and_prompt_metadata_are_preserved(tmp_path):
    record = make_record()
    saved_path = save_run_record(record, tmp_path)

    stored = json.loads(saved_path.read_text(encoding="utf-8"))

    assert stored["provider"] == "openai"
    assert stored["model"] == "gpt-6.2-sol"
    assert stored["prompt_version"] == "evaluator-v1"


def test_gold_label_is_not_allowed_in_evaluator_input_snapshot():
    with pytest.raises(RunRecordError, match="Gold Label"):
        make_record(
            input_snapshot={
                "test_id": "GAL-ACC-001",
                "claim": "Galata Kulesi 1348 yılında inşa edilmiştir.",
                "gold_label": {"factuality": "correct"},
            }
        )


def test_saved_run_record_can_be_loaded(tmp_path):
    record = make_record()
    save_run_record(record, tmp_path)

    loaded = load_run_record(record.run_id, tmp_path)

    assert loaded.run_id == record.run_id
    assert loaded.test_id == record.test_id
    assert loaded.output == record.output


def test_api_secrets_are_not_written_to_run_record(tmp_path):
    record = make_record(
        input_snapshot={
            "test_id": "GAL-ACC-001",
            "claim": "Example claim",
            "api_key": "sk-test-secret-value",
        }
    )

    saved_path = save_run_record(record, tmp_path)
    saved_content = saved_path.read_text(encoding="utf-8")

    assert "sk-test-secret-value" not in saved_content
