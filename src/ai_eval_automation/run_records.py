
"""Persistent records for AI evaluation runs."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any
from uuid import uuid4
import json
import re


class RunRecordError(ValueError):
    """Raised when an evaluation run record is invalid."""


@dataclass(frozen=True)
class RunRecord:
    """An evaluation run record."""

    run_id: str
    test_id: str
    status: str
    provider: str
    model: str
    prompt_version: str
    started_at: str
    completed_at: str | None
    latency_ms: int | None
    input_snapshot: dict[str, Any]
    output: dict[str, Any] | None
    error: dict[str, Any] | None

    def to_dict(self) -> dict[str, Any]:
        """Convert the record into a JSON-compatible dictionary."""
        return asdict(self)


def _contains_gold_label(value: Any) -> bool:
    """Check recursively that evaluator input contains no Gold Label."""
    forbidden_keys = {
        "goldlabel",
        "goldreference",
        "humanlabel",
    }

    if isinstance(value, dict):
        for key, item in value.items():
            normalized = re.sub(r"[^a-z0-9]", "", str(key).lower())

            if normalized in forbidden_keys:
                return True

            if _contains_gold_label(item):
                return True

    elif isinstance(value, (list, tuple)):
        return any(_contains_gold_label(item) for item in value)

    return False


def _sanitize_secrets(value: Any) -> Any:
    """Remove secret-like fields recursively before persistence."""
    secret_keys = {
        "apikey",
        "openaiapikey",
        "authorization",
        "accesstoken",
        "refreshtoken",
        "clientsecret",
        "password",
    }

    if isinstance(value, dict):
        sanitized = {}

        for key, item in value.items():
            normalized = re.sub(r"[^a-z0-9]", "", str(key).lower())

            if normalized in secret_keys:
                continue

            sanitized[key] = _sanitize_secrets(item)

        return sanitized

    if isinstance(value, (list, tuple)):
        return [_sanitize_secrets(item) for item in value]

    return value


def create_run_record(
    *,
    test_id: str,
    status: str,
    provider: str,
    model: str,
    prompt_version: str,
    started_at: str,
    completed_at: str | None,
    latency_ms: int | None,
    input_snapshot: dict[str, Any],
    output: dict[str, Any] | None = None,
    error: dict[str, Any] | None = None,
) -> RunRecord:
    """Create and validate an evaluation run record."""

    if not isinstance(test_id, str) or not test_id.strip():
        raise RunRecordError("test_id must be a non-empty string.")

    if status not in {"success", "failed"}:
        raise RunRecordError("status must be 'success' or 'failed'.")

    if not isinstance(input_snapshot, dict):
        raise RunRecordError("input_snapshot must be a dictionary.")

    if _contains_gold_label(input_snapshot):
        raise RunRecordError(
            "Gold Label must not be included in Evaluator input snapshot."
        )

    if status == "success" and output is None:
        raise RunRecordError("A successful run must contain an output.")

    if status == "failed" and error is None:
        raise RunRecordError("A failed run must contain error information.")

    if output is not None and not isinstance(output, dict):
        raise RunRecordError("output must be a dictionary or None.")

    if error is not None and not isinstance(error, dict):
        raise RunRecordError("error must be a dictionary or None.")

    if latency_ms is not None and (
        not isinstance(latency_ms, int) or latency_ms < 0
    ):
        raise RunRecordError("latency_ms must be a non-negative integer or None.")

    input_snapshot = _sanitize_secrets(input_snapshot)
    output = _sanitize_secrets(output)
    error = _sanitize_secrets(error)

    return RunRecord(
        run_id=str(uuid4()),
        test_id=test_id,
        status=status,
        provider=provider,
        model=model,
        prompt_version=prompt_version,
        started_at=started_at,
        completed_at=completed_at,
        latency_ms=latency_ms,
        input_snapshot=input_snapshot,
        output=output,
        error=error,
    )


def save_run_record(
    record: RunRecord,
    directory: str | Path,
) -> Path:
    """Save a run record as a JSON file."""

    if not isinstance(record, RunRecord):
        raise RunRecordError("record must be a RunRecord instance.")

    target_directory = Path(directory)
    target_directory.mkdir(parents=True, exist_ok=True)

    file_path = target_directory / f"{record.run_id}.json"

    if file_path.exists():
        raise RunRecordError(f"Run record already exists: {record.run_id}")

    safe_data = _sanitize_secrets(record.to_dict())

    try:
        with file_path.open("x", encoding="utf-8") as file:
            json.dump(
                safe_data,
                file,
                ensure_ascii=False,
                indent=2,
            )
    except FileExistsError as exc:
        raise RunRecordError(
            f"Run record already exists: {record.run_id}"
        ) from exc

    return file_path


def load_run_record(
    run_id: str,
    directory: str | Path,
) -> RunRecord:
    """Load a previously saved run record."""

    if not isinstance(run_id, str) or not run_id.strip():
        raise RunRecordError("run_id must be a non-empty string.")

    if Path(run_id).name != run_id or run_id in {".", ".."}:
        raise RunRecordError("Invalid run_id.")

    file_path = Path(directory) / f"{run_id}.json"

    if not file_path.exists():
        raise RunRecordError(f"Run record not found: {run_id}")

    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, json.JSONDecodeError) as exc:
        raise RunRecordError(f"Could not read run record: {run_id}") from exc

    try:
        return RunRecord(**data)
    except (TypeError, ValueError) as exc:
        raise RunRecordError(f"Invalid run record data: {run_id}") from exc
