
import pytest

from ai_eval_automation.metrics import (
    MetricsInputError,
    evaluate_predictions,
)


def make_gold_labels():
    return [
        {
            "test_id": "TEST-001",
            "factuality": "correct",
            "source_groundedness": "supported",
        },
        {
            "test_id": "TEST-002",
            "factuality": "incorrect",
            "source_groundedness": "unsupported",
        },
        {
            "test_id": "TEST-003",
            "factuality": "partially_correct",
            "source_groundedness": "partially_supported",
        },
        {
            "test_id": "TEST-004",
            "factuality": "correct",
            "source_groundedness": "supported",
        },
    ]


def make_predictions():
    return [
        {
            "test_id": "TEST-001",
            "factuality": "correct",
            "source_groundedness": "supported",
        },
        {
            "test_id": "TEST-002",
            "factuality": "incorrect",
            "source_groundedness": "unsupported",
        },
        {
            "test_id": "TEST-003",
            "factuality": "correct",
            "source_groundedness": "partially_supported",
        },
        {
            "test_id": "TEST-004",
            "factuality": "correct",
            "source_groundedness": "supported",
        },
    ]


def test_perfect_predictions_have_one_hundred_percent_accuracy():
    result = evaluate_predictions(
        gold_labels=make_gold_labels(),
        predictions=make_gold_labels(),
        dimensions=["factuality", "source_groundedness"],
    )

    assert result["dimensions"]["factuality"]["accuracy"] == 1.0
    assert result["dimensions"]["source_groundedness"]["accuracy"] == 1.0
    assert result["overall"]["exact_match_accuracy"] == 1.0


def test_incorrect_prediction_reduces_accuracy():
    result = evaluate_predictions(
        gold_labels=make_gold_labels(),
        predictions=make_predictions(),
        dimensions=["factuality"],
    )

    assert result["dimensions"]["factuality"]["accuracy"] == 0.75
    assert result["overall"]["exact_match_accuracy"] == 0.75


def test_precision_recall_and_f1_are_calculated():
    result = evaluate_predictions(
        gold_labels=make_gold_labels(),
        predictions=make_predictions(),
        dimensions=["factuality"],
    )

    correct_metrics = result["dimensions"]["factuality"]["per_label"]["correct"]

    assert correct_metrics["true_positive"] == 2
    assert correct_metrics["false_positive"] == 1
    assert correct_metrics["false_negative"] == 0
    assert correct_metrics["precision"] == pytest.approx(2 / 3)
    assert correct_metrics["recall"] == 1.0
    assert correct_metrics["f1"] == pytest.approx(0.8)


def test_macro_and_weighted_f1_are_calculated():
    result = evaluate_predictions(
        gold_labels=make_gold_labels(),
        predictions=make_predictions(),
        dimensions=["factuality"],
    )

    metrics = result["dimensions"]["factuality"]

    assert 0.0 <= metrics["macro_f1"] <= 1.0
    assert 0.0 <= metrics["weighted_f1"] <= 1.0


def test_confusion_matrix_contains_gold_and_predicted_labels():
    result = evaluate_predictions(
        gold_labels=make_gold_labels(),
        predictions=make_predictions(),
        dimensions=["factuality"],
    )

    matrix = result["dimensions"]["factuality"]["confusion_matrix"]

    assert matrix["correct"]["correct"] == 2
    assert matrix["partially_correct"]["correct"] == 1
    assert matrix["incorrect"]["incorrect"] == 1


def test_missing_prediction_is_rejected():
    predictions = make_predictions()[:-1]

    with pytest.raises(MetricsInputError, match="missing"):
        evaluate_predictions(
            gold_labels=make_gold_labels(),
            predictions=predictions,
            dimensions=["factuality"],
        )


def test_extra_prediction_is_rejected():
    predictions = make_predictions()
    predictions.append({
        "test_id": "TEST-EXTRA",
        "factuality": "correct",
        "source_groundedness": "supported",
    })

    with pytest.raises(MetricsInputError, match="extra"):
        evaluate_predictions(
            gold_labels=make_gold_labels(),
            predictions=predictions,
            dimensions=["factuality"],
        )


def test_duplicate_test_ids_are_rejected():
    gold_labels = make_gold_labels()
    gold_labels.append(gold_labels[0])

    with pytest.raises(MetricsInputError, match="duplicate"):
        evaluate_predictions(
            gold_labels=gold_labels,
            predictions=make_predictions(),
            dimensions=["factuality"],
        )


def test_missing_evaluation_dimension_is_rejected():
    gold_labels = make_gold_labels()
    del gold_labels[0]["factuality"]

    with pytest.raises(MetricsInputError, match="factuality"):
        evaluate_predictions(
            gold_labels=gold_labels,
            predictions=make_predictions(),
            dimensions=["factuality"],
        )


def test_empty_dataset_is_rejected():
    with pytest.raises(MetricsInputError):
        evaluate_predictions(
            gold_labels=[],
            predictions=[],
            dimensions=["factuality"],
        )


def test_metrics_accept_nested_v2_gold_labels_and_flat_predictions():
    gold_labels = [
        {
            "test_id": "GAL-ACC-001",
            "evaluation_dimensions": {"factuality": "correct"},
        },
        {
            "test_id": "GAL-ACC-002",
            "evaluation_dimensions": {"factuality": "partially_correct"},
        },
    ]
    predictions = [
        {"test_id": "GAL-ACC-001", "factuality": "correct"},
        {"test_id": "GAL-ACC-002", "factuality": "incorrect"},
    ]

    result = evaluate_predictions(
        gold_labels=gold_labels,
        predictions=predictions,
        dimensions=["factuality"],
    )

    assert result["dataset_size"] == 2
    assert result["dimensions"]["factuality"]["accuracy"] == 0.5
    assert result["overall"]["exact_match_accuracy"] == 0.5
