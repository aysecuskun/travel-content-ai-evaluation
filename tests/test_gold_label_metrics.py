
"""Tests for Gold Label and Metrics Engine integration."""

import json

import pytest

from ai_eval_automation.gold_label_metrics import (
    evaluate_gold_label_dataset,
)


@pytest.fixture
def gold_dataset():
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


def write_dataset(tmp_path, dataset):
    path = tmp_path / "gold-labels.json"
    path.write_text(json.dumps(dataset), encoding="utf-8")
    return path


def test_perfect_predictions_match_gold_labels(tmp_path, gold_dataset):
    path = write_dataset(tmp_path, gold_dataset)

    predictions = [
        {
            "test_id": "GAL-ACC-001",
            "factuality": "correct",
            "source_groundedness": "supported",
        }
    ]

    result = evaluate_gold_label_dataset(
        gold_label_path=path,
        predictions=predictions,
    )

    assert result["dataset_size"] == 1
    assert result["overall"]["exact_matches"] == 1
    assert result["overall"]["exact_match_accuracy"] == 1.0
    assert result["dimensions"]["factuality"]["accuracy"] == 1.0
    assert result["dimensions"]["source_groundedness"]["accuracy"] == 1.0


def test_mismatched_prediction_is_detected(tmp_path, gold_dataset):
    path = write_dataset(tmp_path, gold_dataset)

    predictions = [
        {
            "test_id": "GAL-ACC-001",
            "factuality": "correct",
            "source_groundedness": "partially_supported",
        }
    ]

    result = evaluate_gold_label_dataset(
        gold_label_path=path,
        predictions=predictions,
    )

    assert result["overall"]["exact_matches"] == 0
    assert result["overall"]["exact_match_accuracy"] == 0.0
    assert result["dimensions"]["factuality"]["accuracy"] == 1.0
    assert result["dimensions"]["source_groundedness"]["accuracy"] == 0.0


def test_rejects_unapproved_gold_dataset(tmp_path, gold_dataset):
    gold_dataset["status"] = "draft"
    path = write_dataset(tmp_path, gold_dataset)

    predictions = [
        {
            "test_id": "GAL-ACC-001",
            "factuality": "correct",
            "source_groundedness": "supported",
        }
    ]

    with pytest.raises(ValueError):
        evaluate_gold_label_dataset(
            gold_label_path=path,
            predictions=predictions,
        )


def test_rejects_missing_predictions(tmp_path, gold_dataset):
    path = write_dataset(tmp_path, gold_dataset)

    with pytest.raises(ValueError):
        evaluate_gold_label_dataset(
            gold_label_path=path,
            predictions=[],
        )


def test_rejects_extra_prediction_ids(tmp_path, gold_dataset):
    path = write_dataset(tmp_path, gold_dataset)

    predictions = [
        {
            "test_id": "GAL-ACC-001",
            "factuality": "correct",
            "source_groundedness": "supported",
        },
        {
            "test_id": "GAL-ACC-999",
            "factuality": "correct",
            "source_groundedness": "supported",
        },
    ]

    with pytest.raises(ValueError):
        evaluate_gold_label_dataset(
            gold_label_path=path,
            predictions=predictions,
        )
