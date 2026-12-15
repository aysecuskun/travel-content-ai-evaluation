from ai_eval_automation.readiness import validate_evaluation_package


def valid_package():
    return {
        "evaluation_id": "EVAL-DEMO-001", "dataset_revision": "dataset-v1",
        "policy_version": "policy-v1", "execution_plan": {"evaluator_execution": True},
        "runtime": {"evaluator_version": "0.1.0", "prompt_version": "prompt-v1", "max_retries": 2, "timeout_seconds": 30},
        "scenarios": [{
            "test_id": "TEST-001", "execution_mode": "evaluator_execution",
            "artifact_ref": "content-draft-7", "artifact_hash": "sha256:artifact",
            "evidence": [{"evidence_id": "EVID-001", "content_hash": "sha256:evidence"}],
            "human_approval_required": True, "gold_label_status": "approved",
            "evaluator_input": {"claim": "Example factual claim."}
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
    assert "EVIDENCE_HASH_MISSING" in codes(validate_evaluation_package(package))


def test_evidence_gap_requires_explicit_policy():
    package = valid_package(); package["scenarios"][0]["evidence"] = []
    assert "EVIDENCE_MISSING" in codes(validate_evaluation_package(package))


def test_explicit_evidence_gap_is_allowed():
    package = valid_package(); scenario = package["scenarios"][0]
    scenario["evidence"] = []; scenario["allow_evidence_gap"] = True
    assert "EVIDENCE_MISSING" not in codes(validate_evaluation_package(package))


def test_active_run_blocks_execution():
    assert "ACTIVE_RUN_EXISTS" in codes(validate_evaluation_package(valid_package(), active_run_exists=True))
