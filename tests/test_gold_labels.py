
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
