
import hashlib
import json
from dataclasses import asdict

from ai_eval_automation.evaluator import MockEvaluator
from ai_eval_automation.workflow import check_evaluation_package


def _hash(value):
    return "sha256:" + hashlib.sha256(value.encode("utf-8")).hexdigest()


def _valid_package(*, evaluator_execution=False, scenario_count=1):
    scenarios = []

    for index in range(scenario_count):
        artifact = f"Sample AI-generated artifact {index + 1}."
        evidence = f"Approved evidence excerpt {index + 1}."

        scenarios.append({
            "test_id": f"TEST-WORKFLOW-{index + 1:03d}",
            "execution_mode": (
                "evaluator_execution"
                if evaluator_execution
                else "static_artifact_evaluation"
            ),
            "artifact_ref": f"artifact-{index + 1:03d}",
            "artifact_content": artifact,
            "artifact_hash": _hash(artifact),
            "evidence": [{
                "evidence_id": f"EVID-{index + 1:03d}",
                "evidence_role": "independent_factuality_reference",
                "content": evidence,
                "content_hash": _hash(evidence),
            }],
            "human_approval_required": False,
            "evaluator_input": {
                "claim": f"Sample claim {index + 1}.",
                "evaluation_dimensions": [
                    "factuality",
                    "source_groundedness",
                ],
                "evidence_ids": [f"EVID-{index + 1:03d}"],
                "scope_note": "Evaluate only the supplied claim.",
            },
            "deterministic_checks": [],
        })

    return {
        "evaluation_id": "EVAL-WORKFLOW-001",
        "dataset_revision": "dataset-v1",
        "policy_version": "policy-v1",
        "execution_plan": {
            "static_artifact_evaluation": not evaluator_execution,
            "sut_generation": False,
            "evaluator_execution": evaluator_execution,
            "human_review": False,
            "deterministic_validation": False,
        },
        "runtime": {
            "evaluator_version": "0.1.0",
            "prompt_version": "prompt-v1",
            "max_retries": 1,
            "timeout_seconds": 30,
        },
        "scenarios": scenarios,
    }


def _write_package(tmp_path, package):
    path = tmp_path / "evaluation.json"
    path.write_text(
        json.dumps(package, ensure_ascii=False),
        encoding="utf-8",
    )
    return path


def _successful_response(test_id="TEST-WORKFLOW-001"):
    return {
        "test_id": test_id,
        "factuality": "correct",
        "source_groundedness": "supported",
        "rationale": "Kanıtlar iddiayı destekliyor.",
        "confidence": 0.95,
        "evidence_refs": ["EVID-001"],
    }


def test_workflow_loads_and_validates_ready_package(tmp_path):
    path = _write_package(tmp_path, _valid_package())

    result = check_evaluation_package(path)

    assert result.package_loaded is True
    assert result.ready is True
    assert result.readiness_report.checked_scenarios == 1
    assert result.load_error_code is None


def test_workflow_returns_readiness_blockers_for_loaded_package(tmp_path):
    package = _valid_package()
    package["scenarios"][0]["artifact_hash"] = "sha256:" + "0" * 64
    path = _write_package(tmp_path, package)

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
    path = _write_package(tmp_path, _valid_package())

    result = check_evaluation_package(path, active_run_exists=True)

    assert result.ready is False
    assert "ACTIVE_RUN_EXISTS" in {
        issue.code for issue in result.readiness_report.issues
    }


def test_workflow_runs_evaluator_and_saves_successful_record(tmp_path):
    path = _write_package(
        tmp_path,
        _valid_package(evaluator_execution=True),
    )
    records_dir = tmp_path / "records"
    evaluator = MockEvaluator(_successful_response())

    result = check_evaluation_package(
        path,
        evaluator=evaluator,
        run_records_dir=records_dir,
    )

    assert result.ready is True
    assert len(result.evaluation_reports) == 1

    evaluation = result.evaluation_reports[0]
    assert evaluation.status == "success"
    assert evaluation.output.factuality == "correct"
    assert evaluation.run_record_path is not None

    assert len(list(records_dir.glob("*.json"))) == 1


def test_workflow_records_evaluator_failure(tmp_path):
    path = _write_package(
        tmp_path,
        _valid_package(evaluator_execution=True),
    )
    records_dir = tmp_path / "records"

    class FailingEvaluator:
        def evaluate(self, evaluator_input):
            raise RuntimeError("Simulated provider failure.")

    result = check_evaluation_package(
        path,
        evaluator=FailingEvaluator(),
        run_records_dir=records_dir,
    )

    evaluation = result.evaluation_reports[0]

    assert evaluation.status == "failed"
    assert evaluation.error_code == "EVALUATOR_EXECUTION_FAILED"
    assert evaluation.run_record_path is not None

    stored_records = list(records_dir.glob("*.json"))
    assert len(stored_records) == 1

    stored = json.loads(stored_records[0].read_text(encoding="utf-8"))
    assert stored["status"] == "failed"
    assert stored["error"]["code"] == "EVALUATOR_EXECUTION_FAILED"


def test_disabled_evaluator_is_not_executed(tmp_path):
    package = _valid_package(evaluator_execution=False)
    path = _write_package(tmp_path, package)

    class MustNotRunEvaluator:
        def evaluate(self, evaluator_input):
            raise AssertionError("Evaluator must not run.")

    result = check_evaluation_package(
        path,
        evaluator=MustNotRunEvaluator(),
        run_records_dir=tmp_path / "records",
    )

    assert result.ready is True
    assert result.evaluation_reports == ()
    assert result.evaluator_skipped_reason is None
    assert not (tmp_path / "records").exists()


def test_missing_evaluator_does_not_trigger_api_call(tmp_path):
    path = _write_package(
        tmp_path,
        _valid_package(evaluator_execution=True),
    )

    result = check_evaluation_package(
        path,
        run_records_dir=tmp_path / "records",
    )

    assert result.ready is True
    assert result.evaluation_reports == ()
    assert result.evaluator_skipped_reason == "EVALUATOR_NOT_PROVIDED"
    assert not (tmp_path / "records").exists()


def test_evaluator_input_does_not_contain_gold_label(tmp_path):
    package = _valid_package(evaluator_execution=True)
    package["scenarios"][0]["gold_label_status"] = "approved"
    package["scenarios"][0]["human_approval_required"] = True
    package["execution_plan"]["human_review"] = True

    path = _write_package(tmp_path, package)

    class InspectingEvaluator:
        def evaluate(self, evaluator_input):
            input_data = asdict(evaluator_input)

            assert "gold_label" not in input_data
            assert "gold_label_status" not in input_data

            return _successful_response(evaluator_input.test_id)

    result = check_evaluation_package(
        path,
        evaluator=InspectingEvaluator(),
        run_records_dir=tmp_path / "records",
    )

    assert result.evaluation_reports[0].status == "success"


def test_workflow_records_each_scenario_separately(tmp_path):
    package = _valid_package(
        evaluator_execution=True,
        scenario_count=2,
    )
    path = _write_package(tmp_path, package)
    records_dir = tmp_path / "records"

    evaluator = MockEvaluator(_successful_response())

    result = check_evaluation_package(
        path,
        evaluator=evaluator,
        run_records_dir=records_dir,
    )

    assert len(result.evaluation_reports) == 2
    assert len(list(records_dir.glob("*.json"))) == 2
    assert {
        item.test_id for item in result.evaluation_reports
    } == {
        "TEST-WORKFLOW-001",
        "TEST-WORKFLOW-002",
    }


def test_workflow_evaluates_static_artifact_claim_when_evaluator_is_enabled(tmp_path):
    package = _valid_package(evaluator_execution=False)
    package["execution_plan"]["evaluator_execution"] = True
    path = _write_package(tmp_path, package)

    result = check_evaluation_package(
        path,
        evaluator=MockEvaluator(_successful_response()),
        run_records_dir=tmp_path / "records",
    )

    assert result.ready is True
    assert len(result.evaluation_reports) == 1
    assert result.evaluation_reports[0].test_id == "TEST-WORKFLOW-001"
    assert result.evaluation_reports[0].status == "success"
