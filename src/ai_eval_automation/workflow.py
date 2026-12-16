
"""Compose package loading, validation, evaluation, and run recording."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter
from typing import Any
import re

from .deterministic import (
    DeterministicValidationReport,
    validate_deterministic_checks,
)
from .evaluator import (
    Evaluator,
    EvaluatorInput,
    EvaluatorInputError,
    EvaluatorOutput,
    run_evaluator,
)
from .package_loader import PackageLoadError, load_evaluation_package
from .readiness import ReadinessReport, validate_evaluation_package
from .run_records import (
    RunRecord,
    create_run_record,
    save_run_record,
)


@dataclass(frozen=True)
class ScenarioDeterministicResult:
    """Deterministic validation outcome for one evaluation scenario."""

    test_id: str
    report: DeterministicValidationReport

    def to_dict(self) -> dict[str, Any]:
        return {"test_id": self.test_id, "report": self.report.to_dict()}


@dataclass(frozen=True)
class ScenarioEvaluationResult:
    """Evaluator outcome and its persistent run record."""

    test_id: str
    status: str
    output: EvaluatorOutput | None = None
    error_code: str | None = None
    error_message: str | None = None
    run_record: RunRecord | None = None
    run_record_path: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "test_id": self.test_id,
            "status": self.status,
            "output": self.output.to_dict() if self.output else None,
            "error": (
                {"code": self.error_code, "message": self.error_message}
                if self.error_code
                else None
            ),
            "run_record": self.run_record.to_dict() if self.run_record else None,
            "run_record_path": self.run_record_path,
        }


@dataclass(frozen=True)
class PackageWorkflowResult:
    """Auditable result of package loading and enabled validation stages."""

    package_loaded: bool
    readiness_report: ReadinessReport | None = None
    load_error_code: str | None = None
    load_error_message: str | None = None
    deterministic_reports: tuple[ScenarioDeterministicResult, ...] = ()
    evaluation_reports: tuple[ScenarioEvaluationResult, ...] = ()
    evaluator_skipped_reason: str | None = None

    @property
    def ready(self) -> bool:
        return self.readiness_report is not None and self.readiness_report.ready

    @property
    def evaluation_succeeded(self) -> bool:
        return bool(self.evaluation_reports) and all(
            item.status == "success" for item in self.evaluation_reports
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "package_loaded": self.package_loaded,
            "ready": self.ready,
            "readiness_report": (
                self.readiness_report.to_dict() if self.readiness_report else None
            ),
            "load_error": (
                {"code": self.load_error_code, "message": self.load_error_message}
                if self.load_error_code
                else None
            ),
            "deterministic_reports": [
                item.to_dict() for item in self.deterministic_reports
            ],
            "evaluation_reports": [
                item.to_dict() for item in self.evaluation_reports
            ],
            "evaluator_skipped_reason": self.evaluator_skipped_reason,
            "evaluation_succeeded": self.evaluation_succeeded,
        }


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _safe_error_message(exc: Exception) -> str:
    """Avoid exposing likely credentials in persisted exception messages."""
    message = str(exc)
    message = re.sub(
        r"(?i)(sk-[A-Za-z0-9_-]{8,})",
        "[REDACTED]",
        message,
    )
    return message[:1000]


def _build_input_snapshot(evaluator_input: EvaluatorInput) -> dict[str, Any]:
    """Build an auditable snapshot without any Gold Label data."""
    return {
        "test_id": evaluator_input.test_id,
        "claim": evaluator_input.claim,
        "evaluation_dimensions": list(evaluator_input.evaluation_dimensions),
        "evidence": [dict(item) for item in evaluator_input.evidence],
        "scope_note": evaluator_input.scope_note,
    }


def _run_scenario_evaluation(
    scenario: dict[str, Any],
    *,
    evaluator: Evaluator,
    runtime: dict[str, Any],
    records_directory: str | Path,
) -> ScenarioEvaluationResult:
    test_id = scenario.get("test_id", "UNKNOWN")
    started_at = _utc_now()
    timer_start = perf_counter()
    evaluator_input: EvaluatorInput | None = None
    output: EvaluatorOutput | None = None
    error_code: str | None = None
    error_message: str | None = None

    try:
        evaluator_input = EvaluatorInput.from_scenario(scenario)
        output = run_evaluator(evaluator, evaluator_input)
        status = "success"
    except EvaluatorInputError as exc:
        status = "failed"
        error_code = "EVALUATOR_INPUT_INVALID"
        error_message = _safe_error_message(exc)
    except Exception as exc:
        status = "failed"
        error_code = "EVALUATOR_EXECUTION_FAILED"
        error_message = _safe_error_message(exc)

    latency_ms = round((perf_counter() - timer_start) * 1000)
    completed_at = _utc_now()

    if evaluator_input is not None:
        input_snapshot = _build_input_snapshot(evaluator_input)
    else:
        # Keep only the public evaluator payload. Never copy scenario-level
        # Gold Label or human-review fields into the Evaluator input snapshot.
        payload = scenario.get("evaluator_input")
        input_snapshot = {
            "test_id": test_id,
            "evaluator_input": payload if isinstance(payload, dict) else {},
        }

    provider = getattr(evaluator, "provider", evaluator.__class__.__name__.lower())
    model = getattr(evaluator, "model", "not_configured")
    prompt_version = runtime.get("prompt_version", "not_configured")

    record = create_run_record(
        test_id=test_id,
        status=status,
        provider=str(provider),
        model=str(model),
        prompt_version=str(prompt_version),
        started_at=started_at,
        completed_at=completed_at,
        latency_ms=latency_ms,
        input_snapshot=input_snapshot,
        output=output.to_dict() if output else None,
        error=(
            {"code": error_code, "message": error_message}
            if error_code
            else None
        ),
    )

    saved_path = save_run_record(record, records_directory)

    return ScenarioEvaluationResult(
        test_id=test_id,
        status=status,
        output=output,
        error_code=error_code,
        error_message=error_message,
        run_record=record,
        run_record_path=str(saved_path),
    )


def check_evaluation_package(
    path: str | Path,
    *,
    active_run_exists: bool = False,
    evaluator: Evaluator | None = None,
    run_records_dir: str | Path = "evaluation_runs",
) -> PackageWorkflowResult:
    """Load, validate, optionally evaluate, and persist scenario outcomes.

    No external service is invoked unless an Evaluator is explicitly injected.
    Evaluator execution also requires execution_plan.evaluator_execution=True.
    """
    try:
        package = load_evaluation_package(path)
    except PackageLoadError as exc:
        return PackageWorkflowResult(
            package_loaded=False,
            load_error_code=exc.code,
            load_error_message=exc.message,
        )

    readiness_report = validate_evaluation_package(
        package,
        active_run_exists=active_run_exists,
    )

    if not readiness_report.ready:
        return PackageWorkflowResult(
            package_loaded=True,
            readiness_report=readiness_report,
        )

    execution_plan = package.get("execution_plan", {})
    runtime = package.get("runtime", {})
    deterministic_reports: list[ScenarioDeterministicResult] = []

    if execution_plan.get("deterministic_validation") is True:
        for index, scenario in enumerate(package.get("scenarios", [])):
            test_id = scenario.get("test_id")
            if not isinstance(test_id, str) or not test_id:
                test_id = f"SCENARIO-{index + 1}"

            report = validate_deterministic_checks(
                scenario.get("artifact_content"),
                scenario.get("deterministic_checks", []),
            )
            deterministic_reports.append(
                ScenarioDeterministicResult(
                    test_id=test_id,
                    report=report,
                )
            )

    evaluation_reports: list[ScenarioEvaluationResult] = []
    skipped_reason = None

    if execution_plan.get("evaluator_execution") is True:
        if evaluator is None:
            skipped_reason = "EVALUATOR_NOT_PROVIDED"
        else:
            for scenario in package.get("scenarios", []):
                # Static artifact claims and controlled evaluator challenges are
                # both evaluator inputs. Their execution_mode describes the
                # scenario's origin, not whether the Evaluator may assess it.
                if scenario.get("execution_mode") not in {
                    "static_artifact_evaluation",
                    "evaluator_execution",
                }:
                    continue

                evaluation_reports.append(
                    _run_scenario_evaluation(
                        scenario,
                        evaluator=evaluator,
                        runtime=runtime,
                        records_directory=run_records_dir,
                    )
                )

    return PackageWorkflowResult(
        package_loaded=True,
        readiness_report=readiness_report,
        deterministic_reports=tuple(deterministic_reports),
        evaluation_reports=tuple(evaluation_reports),
        evaluator_skipped_reason=skipped_reason,
    )
