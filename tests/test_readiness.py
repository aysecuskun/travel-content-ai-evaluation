import hashlib

from ai_eval_automation.readiness import validate_evaluation_package


def sha256(value):
    return "sha256:" + hashlib.sha256(value.encode("utf-8")).hexdigest()


def valid_package():
    artifact_content = "Example artifact content for readiness validation."
    evidence_content = "Example evidence content supporting the sample claim."
    return {
        "evaluation_id": "EVAL-DEMO-001", "dataset_revision": "dataset-v1",
        "policy_version": "policy-v1",
        "execution_plan": {"evaluator_execution": True, "human_review": True},
        "runtime": {"evaluator_version": "0.1.0", "prompt_version": "prompt-v1", "max_retries": 2, "timeout_seconds": 30},
        "scenarios": [{
            "test_id": "TEST-001", "execution_mode": "evaluator_execution",
            "artifact_ref": "content-draft-7", "artifact_content": artifact_content,
            "artifact_hash": sha256(artifact_content),
            "evidence": [{
                "evidence_id": "EVID-001", "content": evidence_content,
                "content_hash": sha256(evidence_content)
            }],
            "human_approval_required": True, "gold_label_status": "approved",
            "evaluator_input": {"claim": "Example factual claim.", "evidence_ids": ["EVID-001"]}
        }]
    }


def codes(report):
    return {issue.code for issue in report.issues}


def test_valid_package_is_ready():
    report = validate_evaluation_package(valid_package())
    assert report.ready is True
    assert report.checked_scenarios == 1
    assert report.issues == ()


def test_missing_gold_approval_blocks_package():
    package = valid_package(); package["scenarios"][0]["gold_label_status"] = "pending"
    assert "GOLD_LABEL_NOT_APPROVED" in codes(validate_evaluation_package(package))


def test_gold_label_leakage_blocks_package():
    package = valid_package(); package["scenarios"][0]["evaluator_input"]["gold_label"] = "correct"
    assert "GOLD_LABEL_LEAKAGE" in codes(validate_evaluation_package(package))


def test_duplicate_test_ids_are_rejected():
    package = valid_package(); package["scenarios"].append(package["scenarios"][0].copy())
    assert "DUPLICATE_TEST_ID" in codes(validate_evaluation_package(package))


def test_missing_artifact_hash_blocks_package():
    package = valid_package(); package["scenarios"][0]["artifact_hash"] = ""
    assert "ARTIFACT_HASH_MISSING" in codes(validate_evaluation_package(package))


def test_evidence_without_hash_is_rejected():
    package = valid_package(); package["scenarios"][0]["evidence"][0]["content_hash"] = ""
    assert "EVIDENCE_HASH_MISMATCH" in codes(validate_evaluation_package(package))


def test_evidence_gap_requires_explicit_policy():
    package = valid_package(); package["scenarios"][0]["evidence"] = []
    assert "EVIDENCE_MISSING" in codes(validate_evaluation_package(package))


def test_explicit_evidence_gap_is_allowed():
    package = valid_package(); scenario = package["scenarios"][0]
    scenario["evidence"] = []; scenario["allow_evidence_gap"] = True
    scenario["evaluator_input"]["evidence_ids"] = []
    assert "EVIDENCE_MISSING" not in codes(validate_evaluation_package(package))


def test_active_run_blocks_execution():
    assert "ACTIVE_RUN_EXISTS" in codes(validate_evaluation_package(valid_package(), active_run_exists=True))


def test_artifact_hash_mismatch_is_rejected():
    package = valid_package(); package["scenarios"][0]["artifact_content"] += "tampered"
    assert "ARTIFACT_HASH_MISMATCH" in codes(validate_evaluation_package(package))


def test_evidence_hash_mismatch_is_rejected():
    package = valid_package(); package["scenarios"][0]["evidence"][0]["content"] += "tampered"
    assert "EVIDENCE_HASH_MISMATCH" in codes(validate_evaluation_package(package))


def test_duplicate_evidence_ids_are_rejected_within_scenario():
    package = valid_package()
    package["scenarios"][0]["evidence"].append(package["scenarios"][0]["evidence"][0].copy())
    assert "DUPLICATE_EVIDENCE_ID" in codes(validate_evaluation_package(package))


def test_unknown_evaluator_evidence_reference_is_rejected():
    package = valid_package()
    package["scenarios"][0]["evaluator_input"]["evidence_ids"] = ["EVID-DOES-NOT-EXIST"]
    assert "EVALUATOR_EVIDENCE_REFERENCE_UNKNOWN" in codes(validate_evaluation_package(package))


def test_execution_plan_must_enable_scenario_mode():
    package = valid_package(); package["execution_plan"]["evaluator_execution"] = False
    assert "EXECUTION_PLAN_MISMATCH" in codes(validate_evaluation_package(package))


def test_execution_plan_flags_must_be_boolean():
    package = valid_package(); package["execution_plan"]["evaluator_execution"] = "yes"
    assert "EXECUTION_PLAN_FLAG_INVALID" in codes(validate_evaluation_package(package))


def test_required_human_review_must_be_enabled_in_plan():
    package = valid_package(); package["execution_plan"]["human_review"] = False
    assert "EXECUTION_PLAN_MISMATCH" in codes(validate_evaluation_package(package))
