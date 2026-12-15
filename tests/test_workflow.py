import hashlib
import json

from ai_eval_automation.workflow import check_evaluation_package


def _hash(value):
    return "sha256:" + hashlib.sha256(value.encode("utf-8")).hexdigest()


def _valid_package():
    artifact = "A sample AI-generated artifact."
    evidence = "An approved evidence excerpt."
    return {
        "evaluation_id": "EVAL-WORKFLOW-001",
        "dataset_revision": "dataset-v1",
        "policy_version": "policy-v1",
        "execution_plan": {"evaluator_execution": True},
        "runtime": {
            "evaluator_version": "0.1.0",
            "prompt_version": "prompt-v1",
            "max_retries": 1,
            "timeout_seconds": 30,
        },
        "scenarios": [{
            "test_id": "TEST-WORKFLOW-001",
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
            "evaluator_input": {"claim": "A sample claim.", "evidence_ids": ["EVID-001"]},
        }],
    }


def test_workflow_loads_and_validates_ready_package(tmp_path):
    path = tmp_path / "evaluation.json"
    path.write_text(json.dumps(_valid_package()), encoding="utf-8")

    result = check_evaluation_package(path)

    assert result.package_loaded is True
    assert result.ready is True
    assert result.readiness_report.checked_scenarios == 1
    assert result.load_error_code is None


def test_workflow_returns_readiness_blockers_for_loaded_package(tmp_path):
    package = _valid_package()
    package["scenarios"][0]["artifact_hash"] = "sha256:" + "0" * 64
    path = tmp_path / "blocked.json"
    path.write_text(json.dumps(package), encoding="utf-8")

    result = check_evaluation_package(path)

    assert result.package_loaded is True
    assert result.ready is False
    assert "ARTIFACT_HASH_MISMATCH" in {
        issue.code for issue in result.readiness_report.issues
    }


def test_workflow_returns_structured_error_when_package_cannot_load(tmp_path):
    result = check_evaluation_package(tmp_path / "missing.json")

    assert result.package_loaded is False
    assert result.ready is False
    assert result.readiness_report is None
    assert result.load_error_code == "PACKAGE_FILE_NOT_FOUND"
    assert result.to_dict()["load_error"]["code"] == "PACKAGE_FILE_NOT_FOUND"


def test_active_run_is_forwarded_to_readiness_validator(tmp_path):
    path = tmp_path / "evaluation.json"
    path.write_text(json.dumps(_valid_package()), encoding="utf-8")

    result = check_evaluation_package(path, active_run_exists=True)

    assert result.ready is False
    assert "ACTIVE_RUN_EXISTS" in {
        issue.code for issue in result.readiness_report.issues
    }
