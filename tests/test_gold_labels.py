
"""Tests for loading and validating human-approved Gold Labels."""

import json

import pytest

from ai_eval_automation.gold_labels import (
    GoldLabelError,
    load_gold_label_dataset,
)


@pytest.fixture
def valid_dataset():
    return {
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
                    "review_notes": "Human-approved reference labels.",
                },
                "reference_evidence_ids": [
                    "MINISTRY_REFERENCE",
                    "TURKISH_MUSEUMS_REFERENCE",
                    "TDV_REFERENCE",
                ],
            }
        ],
    }


def write_dataset(tmp_path, dataset):
    path = tmp_path / "gold-labels.json"
    path.write_text(
        json.dumps(dataset),
        encoding="utf-8",
    )
    return path


def test_loads_valid_approved_dataset(tmp_path, valid_dataset):
    path = write_dataset(tmp_path, valid_dataset)

    result = load_gold_label_dataset(path)

    assert result["gold_label_dataset_id"] == "GALATA-GOLD-LABELS"
    assert result["version"] == "1.0.0"
    assert len(result["labels"]) == 1


def test_rejects_invalid_json(tmp_path):
    path = tmp_path / "gold-labels.json"
    path.write_text("{invalid json", encoding="utf-8")

    with pytest.raises(GoldLabelError):
        load_gold_label_dataset(path)


def test_rejects_missing_file(tmp_path):
    path = tmp_path / "missing.json"

    with pytest.raises(GoldLabelError):
        load_gold_label_dataset(path)


def test_rejects_unapproved_dataset(tmp_path, valid_dataset):
    valid_dataset["status"] = "draft"
    path = write_dataset(tmp_path, valid_dataset)

    with pytest.raises(GoldLabelError):
        load_gold_label_dataset(path)


def test_rejects_unapproved_review(tmp_path, valid_dataset):
    valid_dataset["labels"][0]["review"]["review_status"] = "pending"
    path = write_dataset(tmp_path, valid_dataset)

    with pytest.raises(GoldLabelError):
        load_gold_label_dataset(path)


def test_rejects_invalid_factuality_label(tmp_path, valid_dataset):
    valid_dataset["labels"][0]["evaluation_dimensions"]["factuality"] = "maybe"
    path = write_dataset(tmp_path, valid_dataset)

    with pytest.raises(GoldLabelError):
        load_gold_label_dataset(path)


def test_rejects_invalid_source_groundedness_label(tmp_path, valid_dataset):
    valid_dataset["labels"][0]["evaluation_dimensions"][
        "source_groundedness"
    ] = "probably_supported"
    path = write_dataset(tmp_path, valid_dataset)

    with pytest.raises(GoldLabelError):
        load_gold_label_dataset(path)


def test_rejects_duplicate_test_ids(tmp_path, valid_dataset):
    duplicate = valid_dataset["labels"][0].copy()
    valid_dataset["labels"].append(duplicate)
    path = write_dataset(tmp_path, valid_dataset)

    with pytest.raises(GoldLabelError):
        load_gold_label_dataset(path)


def test_rejects_missing_reference_evidence(tmp_path, valid_dataset):
    valid_dataset["labels"][0]["reference_evidence_ids"] = []
    path = write_dataset(tmp_path, valid_dataset)

    with pytest.raises(GoldLabelError):
        load_gold_label_dataset(path)


def test_rejects_empty_labels_dataset(tmp_path, valid_dataset):
    valid_dataset["labels"] = []
    path = write_dataset(tmp_path, valid_dataset)

    with pytest.raises(GoldLabelError):
        load_gold_label_dataset(path)


def test_loads_factuality_only_v2_without_reference_evidence(tmp_path):
    dataset = {
        "gold_label_dataset_id": "GALATA-GOLD-LABELS-FACTUALITY",
        "version": "2.0.0",
        "description": "Factuality-only labels.",
        "status": "approved",
        "evaluation_dimension": "factuality",
        "labels": [{
            "test_id": "GAL-ACC-001",
            "evaluation_dimensions": {"factuality": "correct"},
            "review": {
                "review_status": "approved",
                "reviewer_role": "human_reviewer",
                "reviewer_id": "reviewer-1",
                "reviewed_at": "2026-12-15",
                "approval_record": "audits/review.md",
            },
        }],
    }
    result = load_gold_label_dataset(write_dataset(tmp_path, dataset))

    assert result["evaluation_dimension"] == "factuality"
    assert result["labels"][0]["evaluation_dimensions"]["factuality"] == "correct"


def test_v2_rejects_unrequested_dimension(tmp_path):
    dataset = {
        "gold_label_dataset_id": "GALATA-GOLD-LABELS-FACTUALITY",
        "version": "2.0.0",
        "description": "Factuality-only labels.",
        "status": "approved",
        "evaluation_dimension": "factuality",
        "labels": [{
            "test_id": "GAL-ACC-001",
            "evaluation_dimensions": {
                "factuality": "correct",
                "source_groundedness": "supported",
            },
            "review": {
                "review_status": "approved",
                "reviewer_role": "human_reviewer",
                "reviewer_id": "reviewer-1",
                "reviewed_at": "2026-12-15",
                "approval_record": "audits/review.md",
            },
        }],
    }

    with pytest.raises(GoldLabelError, match="only declared dimension"):
        load_gold_label_dataset(write_dataset(tmp_path, dataset))


def test_loads_project_gold_labels_v2_with_all_29_approved_records():
    from pathlib import Path

    path = (
        Path(__file__).resolve().parents[1]
        / "datasets" / "galata-tower" / "gold-labels" / "gold-labels-v2.json"
    )
    result = load_gold_label_dataset(path)

    assert len(result["labels"]) == 29
    assert {
        item["test_id"] for item in result["labels"]
    } == {f"GAL-ACC-{number:03d}" for number in range(1, 30)}
