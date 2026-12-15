"""Fail-closed readiness validation before an evaluation run starts."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Mapping

ALLOWED_EXECUTION_MODES = {
    "static_artifact_evaluation", "sut_generation", "evaluator_execution",
    "human_review", "deterministic_validation",
}
REQUIRED_TOP_LEVEL = {
    "evaluation_id", "dataset_revision", "policy_version", "scenarios",
    "execution_plan", "runtime",
}

@dataclass(frozen=True)
class ReadinessIssue:
    code: str
    message: str
    test_id: str | None = None

@dataclass(frozen=True)
class ReadinessReport:
    ready: bool
    checked_scenarios: int
    issues: tuple[ReadinessIssue, ...]

    def to_dict(self) -> dict[str, Any]:
        return {"ready": self.ready, "checked_scenarios": self.checked_scenarios,
                "issues": [asdict(issue) for issue in self.issues]}

def _non_empty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())

def validate_evaluation_package(package: Mapping[str, Any], *, active_run_exists: bool = False) -> ReadinessReport:
    """Check structure, provenance, approvals, isolation, and runtime prerequisites.

    This function does not assess factual correctness or produce evaluator predictions.
    Any blocking issue keeps the package not ready.
    """
    issues: list[ReadinessIssue] = []
    for field in sorted(REQUIRED_TOP_LEVEL):
        if field not in package:
            issues.append(ReadinessIssue("PACKAGE_FIELD_MISSING", f"Required field is missing: {field}."))

    scenarios = package.get("scenarios")
    if not isinstance(scenarios, list) or not scenarios:
        issues.append(ReadinessIssue("SCENARIOS_MISSING", "At least one scenario is required."))
        scenarios = []

    for field, code in (("evaluation_id", "EVALUATION_ID_INVALID"),
                        ("dataset_revision", "DATASET_REVISION_MISSING"),
                        ("policy_version", "POLICY_VERSION_MISSING")):
        if not _non_empty_string(package.get(field)):
            issues.append(ReadinessIssue(code, f"{field} must be a non-empty string."))

    plan = package.get("execution_plan")
    if not isinstance(plan, dict):
        issues.append(ReadinessIssue("EXECUTION_PLAN_INVALID", "execution_plan must be an object."))
    runtime = package.get("runtime")
    if not isinstance(runtime, dict):
        issues.append(ReadinessIssue("RUNTIME_CONFIG_INVALID", "runtime must be an object."))
        runtime = {}
    for field in ("evaluator_version", "prompt_version"):
        if not _non_empty_string(runtime.get(field)):
            issues.append(ReadinessIssue("RUNTIME_VERSION_MISSING", f"runtime.{field} is required."))
    retries = runtime.get("max_retries")
    if not isinstance(retries, int) or isinstance(retries, bool) or retries < 0:
        issues.append(ReadinessIssue("RETRY_POLICY_INVALID", "max_retries must be an integer >= 0."))
    timeout = runtime.get("timeout_seconds")
    if not isinstance(timeout, (int, float)) or isinstance(timeout, bool) or timeout <= 0:
        issues.append(ReadinessIssue("TIMEOUT_POLICY_INVALID", "timeout_seconds must be greater than 0."))
    if active_run_exists:
        issues.append(ReadinessIssue("ACTIVE_RUN_EXISTS", "An active run already exists for this evaluation revision."))

    seen_ids: set[str] = set()
    for index, scenario in enumerate(scenarios):
        if not isinstance(scenario, dict):
            issues.append(ReadinessIssue("SCENARIO_INVALID", f"Scenario at index {index} must be an object."))
            continue
        test_id = scenario.get("test_id")
        if not _non_empty_string(test_id):
            issues.append(ReadinessIssue("TEST_ID_MISSING", "Every scenario requires a test_id."))
            test_id = None
        elif test_id in seen_ids:
            issues.append(ReadinessIssue("DUPLICATE_TEST_ID", "test_id must be unique.", test_id))
        else:
            seen_ids.add(test_id)
        if scenario.get("execution_mode") not in ALLOWED_EXECUTION_MODES:
            issues.append(ReadinessIssue("EXECUTION_MODE_INVALID", "Unsupported execution_mode.", test_id))
        for field, code in (("artifact_ref", "ARTIFACT_REFERENCE_MISSING"),
                            ("artifact_hash", "ARTIFACT_HASH_MISSING")):
            if not _non_empty_string(scenario.get(field)):
                issues.append(ReadinessIssue(code, f"{field} is required.", test_id))
        evidence = scenario.get("evidence")
        if not isinstance(evidence, list):
            issues.append(ReadinessIssue("EVIDENCE_LIST_INVALID", "evidence must be a list.", test_id))
            evidence = []
        elif not evidence and scenario.get("allow_evidence_gap") is not True:
            issues.append(ReadinessIssue("EVIDENCE_MISSING", "An empty evidence list requires an explicit evidence-gap policy.", test_id))
        for item in evidence:
            if not isinstance(item, dict) or not _non_empty_string(item.get("evidence_id")):
                issues.append(ReadinessIssue("EVIDENCE_ID_INVALID", "Each evidence item requires evidence_id.", test_id))
            elif not _non_empty_string(item.get("content_hash")):
                issues.append(ReadinessIssue("EVIDENCE_HASH_MISSING", "Each evidence item requires content_hash.", test_id))
        required = scenario.get("human_approval_required")
        if not isinstance(required, bool):
            issues.append(ReadinessIssue("HUMAN_APPROVAL_POLICY_MISSING", "human_approval_required must be true or false.", test_id))
        elif required and scenario.get("gold_label_status") != "approved":
            issues.append(ReadinessIssue("GOLD_LABEL_NOT_APPROVED", "Required human Gold Label approval is missing.", test_id))
        evaluator_input = scenario.get("evaluator_input")
        if not isinstance(evaluator_input, dict):
            issues.append(ReadinessIssue("EVALUATOR_INPUT_INVALID", "evaluator_input must be an object.", test_id))
        else:
            protected = {"gold_label", "gold_label_status", "human_rationale", "expected_label"}
            leaked = sorted(protected.intersection(evaluator_input))
            if leaked:
                issues.append(ReadinessIssue("GOLD_LABEL_LEAKAGE", "Protected reference data leaked into evaluator_input: " + ", ".join(leaked), test_id))
    return ReadinessReport(not issues, len(scenarios), tuple(issues))
