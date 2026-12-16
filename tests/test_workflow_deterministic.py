import copy
import hashlib
import json

from ai_eval_automation.workflow import check_evaluation_package


def _hash(value):
    return "sha256:" + hashlib.sha256(value.encode("utf-8")).hexdigest()


def _valid_package():
    artifact = "A sample AI-generated artifact about Galata Tower."
    evidence = "An approved evidence excerpt."
    return {
        "evaluation_id": "EVAL-DETERMINISTIC-001",
        "dataset_revision": "dataset-v1",
        "policy_version": "policy-v1",
        "execution_plan": {
            "evaluator_execution": True,
            "deterministic_validation": False,
        },
        "runtime": {
            "evaluator_version": "0.1.0",
            "prompt_version": "prompt-v1",
            "max_retries": 1,
            "timeout_seconds": 30,
        },
        "scenarios": [{
            "test_id": "TEST-DET-001",
            "execution_mode": "evaluator_execution",
            "artifact_ref": "artifact-001",
            "artifact_content": artifact,
            "artifact_hash": _hash(artifact),
            "evidence": [{
                "evidence_id": "EVID-001",
                "content": evidence,
                "content_hash": _hash(evidence),
            }],
            "human_approval_required": False,
            "evaluator_input": {
                "claim": "A sample claim.",
                "evidence_ids": ["EVID-001"],
            },
            "deterministic_checks": [{
                "check_id": "CHK-001",
                "rule": "contains",
                "value": "Galata Tower",
            }],
        }],
    }


def _run(tmp_path, package):
    path = tmp_path / "evaluation.json"
    path.write_text(json.dumps(package), encoding="utf-8")
    return check_evaluation_package(path)


def test_disabled_deterministic_validation_is_not_executed(tmp_path):
    result = _run(tmp_path, _valid_package())

    assert result.ready is True
    assert result.deterministic_reports == ()


def test_enabled_deterministic_validation_passes_for_matching_artifact(tmp_path):
    package = _valid_package()
    package["execution_plan"]["deterministic_validation"] = True

    result = _run(tmp_path, package)

    assert result.ready is True
    assert len(result.deterministic_reports) == 1
    scenario_result = result.deterministic_reports[0]
    assert scenario_result.test_id == "TEST-DET-001"
    assert scenario_result.report.passed is True
    assert scenario_result.report.results[0].code == "CHECK_PASSED"


def test_enabled_deterministic_validation_fails_for_non_matching_artifact(tmp_path):
    package = _valid_package()
    package["execution_plan"]["deterministic_validation"] = True
    package["scenarios"][0]["deterministic_checks"][0]["value"] = "Eiffel Tower"

    result = _run(tmp_path, package)

    assert result.ready is True
    assert result.deterministic_reports[0].report.passed is False
    assert result.deterministic_reports[0].report.results[0].code == "CHECK_FAILED"


def test_enabled_validation_without_checks_fails_closed(tmp_path):
    package = _valid_package()
    package["execution_plan"]["deterministic_validation"] = True
    del package["scenarios"][0]["deterministic_checks"]

    result = _run(tmp_path, package)

    assert result.ready is True
    report = result.deterministic_reports[0].report
    assert report.passed is False
    assert report.results[0].code == "NO_CHECKS_DEFINED"


def test_readiness_blocker_prevents_deterministic_execution(tmp_path):
    package = _valid_package()
    package["execution_plan"]["deterministic_validation"] = True
    package["scenarios"][0]["artifact_hash"] = "sha256:" + "0" * 64

    result = _run(tmp_path, package)

    assert result.ready is False
    assert result.deterministic_reports == ()


def test_multiple_scenarios_keep_deterministic_results_separate(tmp_path):
    package = _valid_package()
    package["execution_plan"]["deterministic_validation"] = True
    second = copy.deepcopy(package["scenarios"][0])
    second["test_id"] = "TEST-DET-002"
    second["deterministic_checks"] = [{
        "check_id": "CHK-002",
        "rule": "contains",
        "value": "Missing phrase",
    }]
    package["scenarios"].append(second)

    result = _run(tmp_path, package)

    assert [item.test_id for item in result.deterministic_reports] == [
        "TEST-DET-001",
        "TEST-DET-002",
    ]
    assert result.deterministic_reports[0].report.passed is True
    assert result.deterministic_reports[1].report.passed is False


def test_workflow_serializes_deterministic_results(tmp_path):
    package = _valid_package()
    package["execution_plan"]["deterministic_validation"] = True

    result = _run(tmp_path, package)
    serialized = result.to_dict()

    assert serialized["deterministic_reports"][0]["test_id"] == "TEST-DET-001"
    assert serialized["deterministic_reports"][0]["report"]["passed"] is True
