import json
from pathlib import Path

from ai_eval_automation.cli import main


def test_cli_returns_zero_for_ready_package(tmp_path, capsys):
    package_path = tmp_path / "ready.json"
    package_path.write_text(
        json.dumps({
            "evaluation_id": "EVAL-CLI-001",
            "dataset_revision": "dataset-v1",
            "policy_version": "policy-v1",
            "execution_plan": {"evaluator_execution": True},
            "runtime": {
                "evaluator_version": "0.1.0",
                "prompt_version": "prompt-v1",
                "max_retries": 0,
                "timeout_seconds": 10,
            },
            "scenarios": [{
                "test_id": "CLI-001",
                "execution_mode": "evaluator_execution",
                "artifact_ref": "artifact-1",
                "artifact_content": "sample artifact",
                "artifact_hash": "sha256:af2bdbe1aa9b6ec1e2ade1d694f41fc71a831d0268e9891562113d8a62add1bf",
                "evidence": [{
                    "evidence_id": "EVID-1",
                    "content": "sample evidence",
                    "content_hash": "sha256:6e7b2a5e6e9e3f8e3e8f6b2f2b7e6a7f2e4e6d4a7c8b9a0d1e2f3a4b5c6d7e8f",
                }],
                "human_approval_required": False,
                "evaluator_input": {"claim": "sample", "evidence_ids": ["EVID-1"]},
            }],
        }),
        encoding="utf-8",
    )

    import hashlib
    package = json.loads(package_path.read_text(encoding="utf-8"))
    package["scenarios"][0]["artifact_hash"] = "sha256:" + hashlib.sha256(
        "sample artifact".encode("utf-8")
    ).hexdigest()
    package["scenarios"][0]["evidence"][0]["content_hash"] = "sha256:" + hashlib.sha256(
        "sample evidence".encode("utf-8")
    ).hexdigest()
    package_path.write_text(json.dumps(package), encoding="utf-8")

    assert main([str(package_path)]) == 0
    assert "PACKAGE READY" in capsys.readouterr().out


def test_cli_returns_one_for_readiness_blocked_package(tmp_path, capsys):
    package_path = tmp_path / "blocked.json"
    package_path.write_text('{"scenarios": []}', encoding="utf-8")

    assert main([str(package_path)]) == 1
    assert "PACKAGE BLOCKED" in capsys.readouterr().out


def test_cli_returns_two_for_package_load_error(tmp_path, capsys):
    assert main([str(tmp_path / "missing.json")]) == 2
    assert "PACKAGE LOAD FAILED" in capsys.readouterr().out


def test_cli_supports_json_output_for_load_error(tmp_path, capsys):
    assert main([str(tmp_path / "missing.json"), "--json"]) == 2
    output = json.loads(capsys.readouterr().out)
    assert output["load_error"]["code"] == "PACKAGE_FILE_NOT_FOUND"


def _example_package(tmp_path):
    source = Path(__file__).resolve().parents[1] / "examples" / "minimal-evaluation-package.json"
    package = json.loads(source.read_text(encoding="utf-8"))
    path = tmp_path / "example.json"
    path.write_text(json.dumps(package), encoding="utf-8")
    return path


def test_cli_reports_enabled_deterministic_validation(tmp_path, capsys):
    package_path = _example_package(tmp_path)

    assert main([str(package_path)]) == 0
    output = capsys.readouterr().out
    assert "PACKAGE READY" in output
    assert "DETERMINISTIC VALIDATION PASSED [TEST-001]" in output


def test_cli_returns_one_when_deterministic_validation_fails(tmp_path, capsys):
    package_path = _example_package(tmp_path)
    package = json.loads(package_path.read_text(encoding="utf-8"))
    package["scenarios"][0]["deterministic_checks"][0]["value"] = "Not in artifact"
    package_path.write_text(json.dumps(package), encoding="utf-8")

    assert main([str(package_path)]) == 1
    output = capsys.readouterr().out
    assert "PACKAGE READY" in output
    assert "DETERMINISTIC VALIDATION FAILED [TEST-001]" in output
