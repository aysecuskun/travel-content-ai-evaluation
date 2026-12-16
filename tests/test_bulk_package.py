import json
from pathlib import Path

import pytest

from ai_eval_automation.bulk_package import BulkPackageError, build_bulk_package
from ai_eval_automation.readiness import validate_evaluation_package


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "datasets" / "galata-tower"


def _inputs(tmp_path):
    return {
        "manifest_path": DATA / "evaluation-scenarios" / "factuality-scenario-manifest-v1.json",
        "gold_labels_path": DATA / "gold-labels" / "gold-labels-v2.json",
        "evidence_path": DATA / "evidence-captures" / "factuality-evidence-capture-v1.json",
        "artifact_record_path": DATA / "content-draft-7-input-record.md",
        "package_output_path": tmp_path / "automated" / "GALATA-ISSUE-1-bulk-package.json",
        "report_output_path": tmp_path / "reports" / "GALATA-ISSUE-1-preparation-report.json",
    }


def test_bulk_builder_includes_all_29_prepared_scenarios(tmp_path):
    paths = _inputs(tmp_path)
    report = build_bulk_package(**paths)

    expected_ids = [f"GAL-ACC-{number:03d}" for number in range(1, 30)]
    assert report["total_scenarios"] == 29
    assert report["included_scenarios"] == 29
    assert report["blocked_scenarios"] == 0
    assert report["included_test_ids"] == expected_ids
    assert report["package_readiness"]["ready"] is True

    package = json.loads(paths["package_output_path"].read_text(encoding="utf-8"))
    assert len(package["scenarios"]) == 29
    assert all(
        item["evaluator_input"]["evaluation_dimensions"] == ["factuality"]
        for item in package["scenarios"]
    )


def test_bulk_package_never_copies_gold_label_values_or_rationales(tmp_path):
    paths = _inputs(tmp_path)
    build_bulk_package(**paths)
    package = json.loads(paths["package_output_path"].read_text(encoding="utf-8"))

    for scenario in package["scenarios"]:
        evaluator_input = scenario["evaluator_input"]
        assert "gold_label" not in evaluator_input
        assert "expected_label" not in evaluator_input
        assert "human_rationale" not in evaluator_input
        assert "evaluation_dimensions" in evaluator_input
        assert "source_groundedness" not in evaluator_input


def test_bulk_package_preserves_original_contentdraft_section_and_claim(tmp_path):
    paths = _inputs(tmp_path)
    build_bulk_package(**paths)
    package = json.loads(paths["package_output_path"].read_text(encoding="utf-8"))
    first = package["scenarios"][0]

    assert first["artifact_ref"] == "ContentDraft-7/story"
    assert first["artifact_content"].startswith("Galata Kulesi, Cenevizlilerin")
    assert first["evaluator_input"]["claim"].startswith("Günümüzde Galata Kulesi")
    assert first["artifact_hash"].startswith("sha256:")


def test_bulk_builder_blocks_all_scenarios_when_evidence_hashes_are_invalid(tmp_path):
    paths = _inputs(tmp_path)
    evidence = json.loads(paths["evidence_path"].read_text(encoding="utf-8"))
    for record in evidence["evidence"]:
        record["content_hash"] = "sha256:" + "0" * 64
    bad_evidence = tmp_path / "bad-evidence.json"
    bad_evidence.write_text(json.dumps(evidence, ensure_ascii=False), encoding="utf-8")
    paths["evidence_path"] = bad_evidence

    report = build_bulk_package(**paths)

    assert report["included_scenarios"] == 0
    assert report["blocked_scenarios"] == 29
    assert {item["reason_code"] for item in report["blocked"]} == {
        "EVIDENCE_CAPTURE_INVALID"
    }


def test_bulk_builder_rejects_manifest_gold_label_id_mismatch(tmp_path):
    paths = _inputs(tmp_path)
    gold = json.loads(paths["gold_labels_path"].read_text(encoding="utf-8"))
    gold["labels"].pop()
    bad_gold = tmp_path / "bad-gold.json"
    bad_gold.write_text(json.dumps(gold, ensure_ascii=False), encoding="utf-8")
    paths["gold_labels_path"] = bad_gold

    with pytest.raises(BulkPackageError, match="test IDs do not match"):
        build_bulk_package(**paths)


def test_bulk_package_passes_existing_readiness_contract(tmp_path):
    paths = _inputs(tmp_path)
    build_bulk_package(**paths)
    package = json.loads(paths["package_output_path"].read_text(encoding="utf-8"))

    report = validate_evaluation_package(package)

    assert report.ready is True
    assert report.checked_scenarios == 29
