import pytest

from ai_eval_automation.deterministic import validate_deterministic_checks


def check(check_id, rule, value, **extra):
    return {"check_id": check_id, "rule": rule, "value": value, **extra}


def test_contains_passes_when_text_is_present():
    report = validate_deterministic_checks(
        "Visit Galata Tower today.",
        [check("CHK-001", "contains", "Galata Tower")],
    )
    assert report.passed is True
    assert report.checked_checks == 1
    assert report.results[0].passed is True


def test_contains_fails_when_text_is_missing():
    report = validate_deterministic_checks(
        "Visit the tower today.",
        [check("CHK-001", "contains", "Galata Tower")],
    )
    assert report.passed is False
    assert report.results[0].code == "CHECK_FAILED"


def test_not_contains_fails_when_forbidden_text_is_present():
    report = validate_deterministic_checks(
        "Entry is definitely free.",
        [check("CHK-001", "not_contains", "definitely free")],
    )
    assert report.passed is False
    assert report.results[0].code == "CHECK_FAILED"


def test_not_contains_passes_when_forbidden_text_is_absent():
    report = validate_deterministic_checks(
        "Check the official ticket information.",
        [check("CHK-001", "not_contains", "definitely free")],
    )
    assert report.passed is True


def test_regex_passes_when_pattern_matches():
    report = validate_deterministic_checks(
        "Last reviewed: 2026-12-16",
        [check("CHK-001", "matches_regex", r"\b\d{4}-\d{2}-\d{2}\b")],
    )
    assert report.passed is True


def test_regex_fails_when_pattern_does_not_match():
    report = validate_deterministic_checks(
        "Last reviewed: 16/12/2026",
        [check("CHK-001", "matches_regex", r"\b\d{4}-\d{2}-\d{2}\b")],
    )
    assert report.passed is False
    assert report.results[0].code == "CHECK_FAILED"


def test_text_checks_are_case_insensitive_by_default():
    report = validate_deterministic_checks(
        "GALATA KULESİ",
        [check("CHK-001", "contains", "Galata Kulesi")],
    )
    assert report.passed is True


def test_case_sensitive_option_is_respected():
    report = validate_deterministic_checks(
        "GALATA KULESİ",
        [check("CHK-001", "contains", "Galata Kulesi", case_sensitive=True)],
    )
    assert report.passed is False


def test_unsupported_rule_returns_controlled_error():
    report = validate_deterministic_checks(
        "Some text",
        [check("CHK-001", "semantic_truth", "claim")],
    )
    assert report.passed is False
    assert report.results[0].code == "RULE_UNSUPPORTED"


@pytest.mark.parametrize(
    "invalid_check",
    [
        {},
        {"check_id": "CHK-001", "rule": "contains", "value": ""},
        {"check_id": "", "rule": "contains", "value": "word"},
        {"check_id": "CHK-001", "rule": "matches_regex", "value": "["},
    ],
)
def test_invalid_check_definitions_return_controlled_errors(invalid_check):
    report = validate_deterministic_checks("Some text", [invalid_check])
    assert report.passed is False
    assert report.results[0].passed is False


def test_duplicate_check_ids_return_controlled_error():
    report = validate_deterministic_checks(
        "Galata Tower",
        [
            check("CHK-001", "contains", "Galata"),
            check("CHK-001", "contains", "Tower"),
        ],
    )
    assert report.passed is False
    assert any(result.code == "DUPLICATE_CHECK_ID" for result in report.results)


def test_empty_check_list_is_not_reported_as_success():
    report = validate_deterministic_checks("Some text", [])
    assert report.passed is False
    assert report.checked_checks == 0
    assert report.results[0].code == "NO_CHECKS_DEFINED"


def test_non_string_artifact_returns_controlled_error():
    report = validate_deterministic_checks(None, [check("CHK-001", "contains", "text")])
    assert report.passed is False
    assert report.results[0].code == "ARTIFACT_CONTENT_INVALID"
