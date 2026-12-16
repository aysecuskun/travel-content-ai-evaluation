
"""Calculate evaluation metrics from persisted Run Records."""
from __future__ import annotations

from pathlib import Path
from typing import Any

from .gold_label_metrics import evaluate_gold_label_dataset
from .run_records import RunRecordError, load_run_record


class RunRecordMetricsError(ValueError):
    """Raised when Run Records cannot be used for metrics."""


def evaluate_run_records(
    *,
    gold_label_path: str | Path,
    run_record_ids: list[str],
    run_record_directory: str | Path,
) -> dict[str, Any]:
    """Evaluate successful Run Records against approved Gold Labels.

    Each test_id must appear only once in the selected run records.
    Failed records are rejected rather than silently included or ignored.
    """
    if not isinstance(run_record_ids, list) or not run_record_ids:
        raise RunRecordMetricsError(
            "At least one Run Record ID is required."
        )

    if any(
        not isinstance(run_id, str) or not run_id.strip()
        for run_id in run_record_ids
    ):
        raise RunRecordMetricsError(
            "Every Run Record ID must be a non-empty string."
        )

    if len(run_record_ids) != len(set(run_record_ids)):
        raise RunRecordMetricsError(
            "Duplicate Run Record IDs are not allowed."
        )

    predictions: list[dict[str, Any]] = []
    seen_test_ids: set[str] = set()

    for run_id in run_record_ids:
        try:
            record = load_run_record(
                run_id=run_id,
                directory=run_record_directory,
            )
        except RunRecordError as exc:
            raise RunRecordMetricsError(
                f"Could not load Run Record: {run_id}."
            ) from exc

        if record.status != "success":
            raise RunRecordMetricsError(
                f"Run Record {run_id} is not successful."
            )

        if not isinstance(record.output, dict):
            raise RunRecordMetricsError(
                f"Run Record {run_id} has no valid output."
            )

        if record.test_id in seen_test_ids:
            raise RunRecordMetricsError(
                f"Multiple Run Records found for test_id: {record.test_id}."
            )

        if record.output.get("test_id") != record.test_id:
            raise RunRecordMetricsError(
                f"Run Record {run_id} output test_id does not match its record."
            )

        seen_test_ids.add(record.test_id)
        predictions.append(record.output)

    try:
        return evaluate_gold_label_dataset(
            gold_label_path=gold_label_path,
            predictions=predictions,
        )
    except (ValueError, KeyError, TypeError) as exc:
        raise RunRecordMetricsError(
            "Run Records could not be evaluated against Gold Labels."
        ) from exc
