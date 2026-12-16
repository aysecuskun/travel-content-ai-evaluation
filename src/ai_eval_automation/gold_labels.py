"""Load and validate human-approved Gold Label datasets."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .evaluator import (
    FACTUALITY_LABELS,
    SOURCE_GROUNDEDNESS_LABELS,
)


class GoldLabelError(ValueError):
    """Raised when a Gold Label dataset is invalid."""


def _validate_review(record: dict[str, Any], test_id: str, *, v2: bool) -> None:
    review = record.get("review")
    if not isinstance(review, dict):
        raise GoldLabelError(f"Gold Label {test_id} has invalid review information.")

    if review.get("review_status") != "approved":
        raise GoldLabelError(f"Gold Label {test_id} has not been approved.")

    reviewer_role = review.get("reviewer_role")
    if not isinstance(reviewer_role, str) or not reviewer_role.strip():
        raise GoldLabelError(f"Gold Label {test_id} has no reviewer role.")

    if v2:
        for field in ("reviewer_id", "reviewed_at", "approval_record"):
            value = review.get(field)
            if not isinstance(value, str) or not value.strip():
                raise GoldLabelError(
                    f"Gold Label {test_id} has invalid review field: {field}."
                )


def _validate_reference_evidence(record: dict[str, Any], test_id: str) -> None:
    evidence_ids = record.get("reference_evidence_ids")
    if (
        not isinstance(evidence_ids, list)
        or not evidence_ids
        or any(not isinstance(item, str) or not item.strip() for item in evidence_ids)
        or len(evidence_ids) != len(set(evidence_ids))
    ):
        raise GoldLabelError(
            f"Gold Label {test_id} has invalid reference evidence IDs."
        )


def load_gold_label_dataset(path: str | Path) -> dict[str, Any]:
    """Load an approved v1 (two-dimensional) or v2 (dimension-scoped) dataset.

    v1 retains its mandatory reference_evidence_ids contract. v2 declares one
    evaluation_dimension and keeps human approval provenance in each record.
    """
    dataset_path = Path(path)
    if not dataset_path.is_file():
        raise GoldLabelError("Gold Label dataset file does not exist.")

    try:
        dataset = json.loads(dataset_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise GoldLabelError(
            "Gold Label dataset could not be read as valid JSON."
        ) from exc

    if not isinstance(dataset, dict):
        raise GoldLabelError("Gold Label dataset must be a JSON object.")
    if dataset.get("status") != "approved":
        raise GoldLabelError("Gold Label dataset is not approved.")

    for field in ("gold_label_dataset_id", "version", "description"):
        value = dataset.get(field)
        if not isinstance(value, str) or not value.strip():
            raise GoldLabelError(f"Gold Label dataset has an invalid {field}.")

    version = dataset["version"]
    v2 = version.startswith("2.")
    if not (version.startswith("1.") or v2):
        raise GoldLabelError(f"Unsupported Gold Label dataset version: {version}.")

    declared_dimension = dataset.get("evaluation_dimension")
    if v2 and declared_dimension not in {"factuality", "source_groundedness"}:
        raise GoldLabelError("Gold Label v2 must declare a supported evaluation_dimension.")

    labels = dataset.get("labels")
    if not isinstance(labels, list) or not labels:
        raise GoldLabelError("Gold Label dataset cannot have empty labels.")

    seen_test_ids: set[str] = set()
    for record in labels:
        if not isinstance(record, dict):
            raise GoldLabelError("Every Gold Label record must be an object.")

        test_id = record.get("test_id")
        if not isinstance(test_id, str) or not test_id.strip():
            raise GoldLabelError("Gold Label record has an invalid test_id.")
        if test_id in seen_test_ids:
            raise GoldLabelError(f"Duplicate Gold Label test_id: {test_id}.")
        seen_test_ids.add(test_id)

        dimensions = record.get("evaluation_dimensions")
        if not isinstance(dimensions, dict) or not dimensions:
            raise GoldLabelError(
                f"Gold Label {test_id} has invalid evaluation_dimensions."
            )

        if v2 and set(dimensions) != {declared_dimension}:
            raise GoldLabelError(
                f"Gold Label {test_id} must contain only declared dimension "
                f"{declared_dimension}."
            )

        for dimension, label in dimensions.items():
            if dimension == "factuality":
                allowed_labels = FACTUALITY_LABELS
            elif dimension == "source_groundedness":
                allowed_labels = SOURCE_GROUNDEDNESS_LABELS
            else:
                raise GoldLabelError(
                    f"Gold Label {test_id} has unsupported dimension: {dimension}."
                )
            if not isinstance(label, str) or label not in allowed_labels:
                raise GoldLabelError(
                    f"Gold Label {test_id} has invalid {dimension} label."
                )

        _validate_review(record, test_id, v2=v2)
        if not v2:
            _validate_reference_evidence(record, test_id)

    return dataset
