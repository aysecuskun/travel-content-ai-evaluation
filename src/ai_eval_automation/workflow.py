"""Compose package loading and readiness validation into one workflow."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from .package_loader import PackageLoadError, load_evaluation_package
from .readiness import ReadinessReport, validate_evaluation_package


@dataclass(frozen=True)
class PackageWorkflowResult:
    """Auditable result of loading a package and checking its readiness."""

    package_loaded: bool
    readiness_report: ReadinessReport | None = None
    load_error_code: str | None = None
    load_error_message: str | None = None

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
        }


def check_evaluation_package(
    path: str | Path, *, active_run_exists: bool = False
) -> PackageWorkflowResult:
    """Load a JSON package, then validate readiness without starting a run.

    Package loading errors are returned as structured results. A successfully
    loaded package is passed unchanged to the Readiness Validator. This function
    never invokes an SUT, an AI Evaluator, or an external service.
    """
    try:
        package = load_evaluation_package(path)
    except PackageLoadError as exc:
        return PackageWorkflowResult(
            package_loaded=False,
            load_error_code=exc.code,
            load_error_message=exc.message,
        )

    report = validate_evaluation_package(
        package, active_run_exists=active_run_exists
    )
    return PackageWorkflowResult(
        package_loaded=True,
        readiness_report=report,
    )
