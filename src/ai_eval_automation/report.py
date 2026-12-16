
"""Generate, save, and load auditable AI Evaluation reports."""
from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any

from .gold_labels import load_gold_label_dataset
from .gold_label_metrics import evaluate_gold_label_dataset
from .run_records import RunRecordError, load_run_record


class EvaluationReportError(ValueError):
    """Raised when an evaluation report cannot be generated or processed."""


def generate_evaluation_report(
    *,
    gold_label_path: str,
    run_record_ids: list[str],
    run_record_directory: str,
) -> dict[str, Any]:
    """Generate a report using selected Run Records and approved Gold Labels."""

    if not isinstance(run_record_ids, list) or not run_record_ids:
        raise EvaluationReportError(
            "At least one Run Record ID must be provided."
        )

    if any(
        not isinstance(run_id, str) or not run_id.strip()
        for run_id in run_record_ids
    ):
        raise EvaluationReportError(
            "Run Record IDs must be non-empty strings."
        )

    if len(run_record_ids) != len(set(run_record_ids)):
        raise EvaluationReportError(
            "Duplicate Run Record IDs are not allowed."
        )

    try:
        gold_dataset = load_gold_label_dataset(gold_label_path)
    except (ValueError, OSError, TypeError) as exc:
        raise EvaluationReportError(
            f"Unable to load approved Gold Label dataset: {exc}"
        ) from exc

    records = []

    try:
        for run_id in run_record_ids:
            records.append(
                load_run_record(
                    run_id=run_id,
                    directory=run_record_directory,
                )
            )
    except (RunRecordError, OSError, ValueError, TypeError) as exc:
        raise EvaluationReportError(
            f"Unable to load selected Run Records: {exc}"
        ) from exc

    successful_records = [
        record for record in records if record.status == "success"
    ]

    failed_records = [
        record for record in records if record.status == "failed"
    ]

    metrics = None

    if successful_records:
        try:
            metrics = evaluate_gold_label_dataset(
                gold_label_path=gold_label_path,
                predictions=[
                    {
                        **record.output,
                        "test_id": record.test_id,
                    }
                    for record in successful_records
                ],
            )
        except (ValueError, KeyError, TypeError) as exc:
            raise EvaluationReportError(
                f"Unable to calculate Gold Label metrics: {exc}"
            ) from exc

    report_runs = [
        {
            "run_id": record.run_id,
            "test_id": record.test_id,
            "status": record.status,
            "provider": record.provider,
            "model": record.model,
            "prompt_version": record.prompt_version,
            "started_at": record.started_at,
            "completed_at": record.completed_at,
            "latency_ms": record.latency_ms,
            "output": record.output,
            "error": record.error,
        }
        for record in records
    ]

    return {
        "report_type": "ai_evaluation_report",
        "gold_label_dataset_id": gold_dataset["gold_label_dataset_id"],
        "gold_label_version": gold_dataset["version"],
        "summary": {
            "total_runs": len(records),
            "successful_runs": len(successful_records),
            "failed_runs": len(failed_records),
        },
        "metrics": metrics,
        "runs": report_runs,
    }


def _validate_report_structure(report: Any) -> None:
    """Validate the minimum required structure of a saved report."""

    if not isinstance(report, dict):
        raise EvaluationReportError("Report must be a JSON object.")

    if report.get("report_type") != "ai_evaluation_report":
        raise EvaluationReportError("Invalid report_type.")

    for field in ("gold_label_dataset_id", "gold_label_version"):
        if not isinstance(report.get(field), str) or not report[field].strip():
            raise EvaluationReportError(
                f"Report field '{field}' must be a non-empty string."
            )

    summary = report.get("summary")

    if not isinstance(summary, dict):
        raise EvaluationReportError("Report summary must be an object.")

    for field in ("total_runs", "successful_runs", "failed_runs"):
        value = summary.get(field)

        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise EvaluationReportError(
                f"Summary field '{field}' must be a non-negative integer."
            )

    if (
        summary["successful_runs"] + summary["failed_runs"]
        != summary["total_runs"]
    ):
        raise EvaluationReportError(
            "Run summary counts do not match total_runs."
        )

    if not isinstance(report.get("runs"), list):
        raise EvaluationReportError("Report runs must be a list.")

    metrics = report.get("metrics")

    if metrics is not None and not isinstance(metrics, dict):
        raise EvaluationReportError(
            "Report metrics must be an object or null."
        )


def save_evaluation_report(
    report: dict[str, Any],
    output_path: str | Path,
) -> Path:
    """Save an evaluation report as UTF-8 JSON."""

    _validate_report_structure(report)

    try:
        serialized = json.dumps(
            report,
            ensure_ascii=False,
            indent=2,
            allow_nan=False,
        )
    except (TypeError, ValueError) as exc:
        raise EvaluationReportError(
            f"Report cannot be serialized as JSON: {exc}"
        ) from exc

    path = Path(output_path)
    temporary_path = None

    try:
        path.parent.mkdir(parents=True, exist_ok=True)

        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="\n",
            suffix=".tmp",
            prefix=f"{path.name}.",
            dir=path.parent,
            delete=False,
        ) as temporary_file:
            temporary_path = Path(temporary_file.name)
            temporary_file.write(serialized)
            temporary_file.write("\n")

        os.replace(temporary_path, path)

    except OSError as exc:
        if temporary_path is not None:
            try:
                temporary_path.unlink(missing_ok=True)
            except OSError:
                pass

        raise EvaluationReportError(
            f"Unable to save evaluation report: {exc}"
        ) from exc

    return path


def load_evaluation_report(
    report_path: str | Path,
) -> dict[str, Any]:
    """Load and validate a previously saved evaluation report."""

    path = Path(report_path)

    try:
        with path.open("r", encoding="utf-8") as file:
            report = json.load(file)
    except FileNotFoundError as exc:
        raise EvaluationReportError(
            f"Evaluation report not found: {path}"
        ) from exc
    except (OSError, json.JSONDecodeError) as exc:
        raise EvaluationReportError(
            f"Unable to read evaluation report: {exc}"
        ) from exc

    _validate_report_structure(report)

    return report
