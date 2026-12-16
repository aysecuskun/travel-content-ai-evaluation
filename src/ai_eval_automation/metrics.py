
"""Calculate classification performance metrics against human Gold Labels."""
from __future__ import annotations

from typing import Any


class MetricsInputError(ValueError):
    """Raised when Gold Labels or predictions are invalid."""


LABELS_BY_DIMENSION = {
    "factuality": (
        "correct",
        "incorrect",
        "partially_correct",
        "unknown_unverified",
        "outdated",
        "conflicting_needs_review",
    ),
    "source_groundedness": (
        "supported",
        "partially_supported",
        "unsupported",
        "insufficient_evidence",
        "conflicting_evidence",
    ),
}


def _validate_records(
    records: list[dict[str, Any]],
    *,
    name: str,
    dimensions: list[str],
) -> dict[str, dict[str, str]]:
    """Validate records and return them indexed by test_id."""
    if not isinstance(records, list):
        raise MetricsInputError(f"{name} must be a list.")

    indexed: dict[str, dict[str, str]] = {}

    for record in records:
        if not isinstance(record, dict):
            raise MetricsInputError(f"Every {name} record must be an object.")

        test_id = record.get("test_id")

        if not isinstance(test_id, str) or not test_id.strip():
            raise MetricsInputError(f"{name} contains an invalid test_id.")

        if test_id in indexed:
            raise MetricsInputError(f"{name} contains duplicate test_id: {test_id}.")

        indexed[test_id] = {}

        nested_dimensions = record.get("evaluation_dimensions")
        if nested_dimensions is not None and not isinstance(nested_dimensions, dict):
            raise MetricsInputError(
                f"{name} record {test_id} has invalid evaluation_dimensions."
            )

        for dimension in dimensions:
            label = (
                nested_dimensions.get(dimension)
                if isinstance(nested_dimensions, dict)
                else record.get(dimension)
            )

            if not isinstance(label, str):
                raise MetricsInputError(
                    f"{name} record {test_id} is missing dimension {dimension}."
                )

            allowed_labels = LABELS_BY_DIMENSION[dimension]

            if label not in allowed_labels:
                raise MetricsInputError(
                    f"{name} record {test_id} has invalid {dimension} label: {label}."
                )

            indexed[test_id][dimension] = label

    return indexed


def _safe_divide(numerator: int, denominator: int) -> float:
    """Return zero when a metric denominator is zero."""
    if denominator == 0:
        return 0.0

    return numerator / denominator


def _calculate_dimension_metrics(
    gold_by_id: dict[str, dict[str, str]],
    predictions_by_id: dict[str, dict[str, str]],
    dimension: str,
) -> dict[str, Any]:
    """Calculate multiclass metrics for one evaluation dimension."""
    labels = LABELS_BY_DIMENSION[dimension]

    confusion_matrix = {
        gold_label: {
            predicted_label: 0
            for predicted_label in labels
        }
        for gold_label in labels
    }

    for test_id, gold_record in gold_by_id.items():
        gold_label = gold_record[dimension]
        predicted_label = predictions_by_id[test_id][dimension]
        confusion_matrix[gold_label][predicted_label] += 1

    total = len(gold_by_id)
    correct_predictions = sum(
        confusion_matrix[label][label]
        for label in labels
    )

    per_label: dict[str, dict[str, Any]] = {}

    for label in labels:
        true_positive = confusion_matrix[label][label]

        false_positive = sum(
            confusion_matrix[other][label]
            for other in labels
            if other != label
        )

        false_negative = sum(
            confusion_matrix[label][other]
            for other in labels
            if other != label
        )

        precision = _safe_divide(
            true_positive,
            true_positive + false_positive,
        )
        recall = _safe_divide(
            true_positive,
            true_positive + false_negative,
        )

        f1 = _safe_divide(
            2 * precision * recall,
            precision + recall,
        )

        support = sum(confusion_matrix[label].values())

        per_label[label] = {
            "true_positive": true_positive,
            "false_positive": false_positive,
            "false_negative": false_negative,
            "support": support,
            "precision": precision,
            "recall": recall,
            "f1": f1,
        }

    macro_f1 = sum(
        item["f1"] for item in per_label.values()
    ) / len(labels)

    weighted_f1 = _safe_divide(
        sum(
            item["f1"] * item["support"]
            for item in per_label.values()
        ),
        total,
    )

    return {
        "accuracy": _safe_divide(correct_predictions, total),
        "correct_predictions": correct_predictions,
        "total_predictions": total,
        "macro_f1": macro_f1,
        "weighted_f1": weighted_f1,
        "per_label": per_label,
        "confusion_matrix": confusion_matrix,
    }


def evaluate_predictions(
    *,
    gold_labels: list[dict[str, Any]],
    predictions: list[dict[str, Any]],
    dimensions: list[str],
) -> dict[str, Any]:
    """Compare Evaluator predictions with human-approved Gold Labels.

    Gold Labels and predictions are matched by test_id.
    Each evaluation dimension is measured independently.
    Exact match requires every requested dimension to match.
    """
    if not isinstance(dimensions, list) or not dimensions:
        raise MetricsInputError("At least one evaluation dimension is required.")

    if len(set(dimensions)) != len(dimensions):
        raise MetricsInputError("Duplicate evaluation dimensions are not allowed.")

    for dimension in dimensions:
        if dimension not in LABELS_BY_DIMENSION:
            raise MetricsInputError(f"Unsupported evaluation dimension: {dimension}.")

    if not isinstance(gold_labels, list) or not gold_labels:
        raise MetricsInputError("Gold Labels dataset cannot be empty.")

    if not isinstance(predictions, list):
        raise MetricsInputError("Predictions must be a list.")

    gold_by_id = _validate_records(
        gold_labels,
        name="Gold Labels",
        dimensions=dimensions,
    )

    predictions_by_id = _validate_records(
        predictions,
        name="Predictions",
        dimensions=dimensions,
    )

    gold_ids = set(gold_by_id)
    prediction_ids = set(predictions_by_id)

    missing_ids = sorted(gold_ids - prediction_ids)
    extra_ids = sorted(prediction_ids - gold_ids)

    if missing_ids:
        raise MetricsInputError(
            f"Predictions contain missing test_id values: {missing_ids}."
        )

    if extra_ids:
        raise MetricsInputError(
            f"Predictions contain extra test_id values: {extra_ids}."
        )

    dimension_results = {
        dimension: _calculate_dimension_metrics(
            gold_by_id,
            predictions_by_id,
            dimension,
        )
        for dimension in dimensions
    }

    exact_matches = sum(
        all(
            gold_by_id[test_id][dimension]
            == predictions_by_id[test_id][dimension]
            for dimension in dimensions
        )
        for test_id in gold_by_id
    )

    total = len(gold_by_id)

    return {
        "dataset_size": total,
        "dimensions": dimension_results,
        "overall": {
            "exact_matches": exact_matches,
            "total_scenarios": total,
            "exact_match_accuracy": _safe_divide(exact_matches, total),
        },
    }
