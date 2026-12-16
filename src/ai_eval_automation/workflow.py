"""Compose package loading, readiness, and deterministic validation."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from .deterministic import DeterministicValidationReport, validate_deterministic_checks
from .package_loader import PackageLoadError, load_evaluation_package
from .readiness import ReadinessReport, validate_evaluation_package


@dataclass(frozen=True)
class ScenarioDeterministicResult:
    """Deterministic validation outcome for one evaluation scenario."""

    test_id: str
    report: DeterministicValidationReport

    def to_dict(self) -> dict[str, Any]:
        return {"test_id": self.test_id, "report": self.report.to_dict()}


@dataclass(frozen=True)
class PackageWorkflowResult:
    """Auditable result of package loading and enabled validation stages."""

    package_loaded: bool
    readiness_report: ReadinessReport | None = None
    load_error_code: str | None = None
    load_error_message: str | None = None
    deterministic_reports: tuple[ScenarioDeterministicResult, ...] = ()

    @property
    def ready(self) -> bool:
        return self.readiness_report is not None and self.readiness_report.ready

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
        }


def check_evaluation_package(
    path: str | Path, *, active_run_exists: bool = False
) -> PackageWorkflowResult:
    """Load a package, check readiness, then run enabled deterministic checks.

    Deterministic validation runs only when readiness passes and the execution
    plan explicitly enables it. It does not invoke an SUT, an AI Evaluator,
    or an external service. Readiness and deterministic outcomes remain separate.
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
        package, active_run_exists=active_run_exists
    )
    if not readiness_report.ready:
        return PackageWorkflowResult(
            package_loaded=True,
            readiness_report=readiness_report,
        )

    execution_plan = package.get("execution_plan", {})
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
                ScenarioDeterministicResult(test_id=test_id, report=report)
            )

    return PackageWorkflowResult(
        package_loaded=True,
        readiness_report=readiness_report,
        deterministic_reports=tuple(deterministic_reports),
    )
