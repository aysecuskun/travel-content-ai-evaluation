"""Apply explicit, non-LLM rules to an artifact's text."""
from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from typing import Any


SUPPORTED_RULES = {"contains", "not_contains", "matches_regex"}


@dataclass(frozen=True)
class DeterministicCheckResult:
    check_id: str | None
    rule: str | None
    passed: bool
    code: str
    message: str


@dataclass(frozen=True)
class DeterministicValidationReport:
    passed: bool
    checked_checks: int
    results: tuple[DeterministicCheckResult, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "passed": self.passed,
            "checked_checks": self.checked_checks,
            "results": [asdict(result) for result in self.results],
        }


def _result(
    check_id: str | None,
    rule: str | None,
    passed: bool,
    code: str,
    message: str,
) -> DeterministicCheckResult:
    return DeterministicCheckResult(check_id, rule, passed, code, message)


def validate_deterministic_checks(
    artifact_content: Any, checks: Any
) -> DeterministicValidationReport:
    """Run explicit text rules without making semantic or factuality judgments.

    Supported rules: contains, not_contains, and matches_regex.
    Text matching is case-insensitive by default; set case_sensitive to true
    on an individual check to override that behavior.
    """
    if not isinstance(artifact_content, str):
        results = (
            _result(None, None, False, "ARTIFACT_CONTENT_INVALID",
                    "artifact_content must be a string."),
        )
        return DeterministicValidationReport(False, 0, results)

    if not isinstance(checks, list):
        results = (
            _result(None, None, False, "CHECK_LIST_INVALID",
                    "checks must be a list."),
        )
        return DeterministicValidationReport(False, 0, results)

    if not checks:
        results = (
            _result(None, None, False, "NO_CHECKS_DEFINED",
                    "At least one deterministic check must be defined."),
        )
        return DeterministicValidationReport(False, 0, results)

    results: list[DeterministicCheckResult] = []
    seen_ids: set[str] = set()

    for index, item in enumerate(checks):
        if not isinstance(item, dict):
            results.append(
                _result(None, None, False, "CHECK_DEFINITION_INVALID",
                        f"Check at index {index} must be an object.")
            )
            continue

        check_id = item.get("check_id")
        rule = item.get("rule")
        value = item.get("value")

        if not isinstance(check_id, str) or not check_id.strip():
            results.append(
                _result(None, rule if isinstance(rule, str) else None, False,
                        "CHECK_ID_INVALID", "check_id must be a non-empty string.")
            )
            continue

        if check_id in seen_ids:
            results.append(
                _result(check_id, rule if isinstance(rule, str) else None, False,
                        "DUPLICATE_CHECK_ID", "check_id must be unique.")
            )
            continue
        seen_ids.add(check_id)

        if not isinstance(rule, str) or rule not in SUPPORTED_RULES:
            results.append(
                _result(check_id, rule if isinstance(rule, str) else None, False,
                        "RULE_UNSUPPORTED", "The deterministic rule is not supported.")
            )
            continue

        if not isinstance(value, str) or not value:
            results.append(
                _result(check_id, rule, False, "CHECK_VALUE_INVALID",
                        "value must be a non-empty string.")
            )
            continue

        case_sensitive = item.get("case_sensitive", False)
        if not isinstance(case_sensitive, bool):
            results.append(
                _result(check_id, rule, False, "CASE_SENSITIVITY_INVALID",
                        "case_sensitive must be true or false.")
            )
            continue

        flags = 0 if case_sensitive else re.IGNORECASE
        haystack = artifact_content
        needle = value
        if not case_sensitive:
            haystack = haystack.casefold()
            needle = needle.casefold()

        if rule == "contains":
            matched = needle in haystack
        elif rule == "not_contains":
            matched = needle not in haystack
        else:
            try:
                matched = re.search(value, artifact_content, flags=flags) is not None
            except re.error:
                results.append(
                    _result(check_id, rule, False, "REGEX_INVALID",
                            "value is not a valid regular expression.")
                )
                continue

        results.append(
            _result(
                check_id, rule, matched,
                "CHECK_PASSED" if matched else "CHECK_FAILED",
                "Deterministic check passed." if matched else "Deterministic check failed.",
            )
        )

    return DeterministicValidationReport(
        passed=all(result.passed for result in results),
        checked_checks=len(checks),
        results=tuple(results),
    )
