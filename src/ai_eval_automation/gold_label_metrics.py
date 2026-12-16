
"""Integrate approved Gold Labels with the Metrics Engine."""
from __future__ import annotations

from pathlib import Path
from typing import Any

from .gold_labels import load_gold_label_dataset
from .metrics import evaluate_predictions


def evaluate_gold_label_dataset(
    *,
    gold_label_path: str | Path,
    predictions: list[dict[str, Any]],
) -> dict[str, Any]:
    """Compare Evaluator predictions against approved human Gold Labels."""
    dataset = load_gold_label_dataset(gold_label_path)

    gold_records = dataset["labels"]

    dimensions = list(
        gold_records[0]["evaluation_dimensions"].keys()
    )

    expected_dimensions = set(dimensions)

    for record in gold_records:
        current_dimensions = set(
            record["evaluation_dimensions"].keys()
        )
        if current_dimensions != expected_dimensions:
            raise ValueError(
                "All Gold Label records must use the same evaluation dimensions."
            )

    normalized_gold_labels = [
        {
            "test_id": record["test_id"],
            **record["evaluation_dimensions"],
        }
        for record in gold_records
    ]

    return evaluate_predictions(
        gold_labels=normalized_gold_labels,
        predictions=predictions,
        dimensions=dimensions,
    )
