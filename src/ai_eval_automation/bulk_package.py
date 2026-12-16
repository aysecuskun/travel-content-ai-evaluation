"""Build a factuality-only bulk package from prepared scenarios and captured evidence.

Gold Labels are used only to verify human approval. Label values and review
rationales are never copied into the generated evaluator package.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Sequence

from .gold_labels import GoldLabelError, load_gold_label_dataset
from .readiness import validate_evaluation_package


class BulkPackageError(ValueError):
    """Raised when prepared scenario inputs cannot be reconciled safely."""


def _read_json(path: str | Path, description: str) -> dict[str, Any]:
    try:
        value = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise BulkPackageError(f"{description} could not be read as valid JSON.") from exc
    if not isinstance(value, dict):
        raise BulkPackageError(f"{description} root must be a JSON object.")
    return value


def _sha256(value: str) -> str:
    return "sha256:" + hashlib.sha256(value.encode("utf-8")).hexdigest()


def _extract_artifact_sections(path: str | Path) -> dict[str, str]:
    """Extract the preserved ContentDraft fields from the captured Markdown record."""
    try:
        lines = Path(path).read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as exc:
        raise BulkPackageError("ContentDraft source record could not be read.") from exc

    sections: dict[str, list[str]] = {}
    current: str | None = None
    for line in lines:
        heading = line.strip()
        if heading.startswith("### "):
            candidate = heading[4:].strip()
            current = candidate if candidate in {"story", "why_visit", "visitor_tips"} else None
            if current:
                sections[current] = []
            continue
        if current:
            sections[current].append(line)

    return {
        name: "\n".join(content).strip()
        for name, content in sections.items()
        if "\n".join(content).strip()
    }


def _validate_evidence_record(record: Any) -> tuple[bool, str]:
    if not isinstance(record, dict):
        return False, "Evidence record must be an object."
    evidence_id = record.get("evidence_id")
    if not isinstance(evidence_id, str) or not evidence_id.strip():
        return False, "Evidence ID is missing."
    if record.get("evidence_role") != "independent_factuality_reference":
        return False, "Only independent factuality references may enter this package."
    content = record.get("content")
    declared_hash = record.get("content_hash")
    if not isinstance(content, str) or not content.strip():
        return False, "Evidence content is missing."
    if declared_hash != _sha256(content):
        return False, "Evidence content hash does not match."
    source = record.get("source")
    if not isinstance(source, dict):
        return False, "Evidence source metadata is missing."
    for field in ("title", "publisher", "source_type", "url", "locator", "captured_on"):
        value = source.get(field)
        if not isinstance(value, str) or not value.strip():
            return False, f"Evidence source metadata is missing {field}."
    if not source["url"].startswith(("https://", "http://")):
        return False, "Evidence source URL must use HTTP or HTTPS."
    return True, ""


def build_bulk_package(
    *,
    manifest_path: str | Path,
    gold_labels_path: str | Path,
    evidence_path: str | Path,
    artifact_record_path: str | Path,
    package_output_path: str | Path,
    report_output_path: str | Path,
) -> dict[str, Any]:
    """Create a ready-only package and a complete included/blocked preparation report."""
    manifest = _read_json(manifest_path, "Scenario manifest")
    evidence_dataset = _read_json(evidence_path, "Evidence capture dataset")
    try:
        gold_dataset = load_gold_label_dataset(gold_labels_path)
    except GoldLabelError as exc:
        raise BulkPackageError(str(exc)) from exc

    if gold_dataset.get("evaluation_dimension") != "factuality":
        raise BulkPackageError("Bulk Issue #1 requires factuality-only Gold Labels.")

    manifest_scenarios = manifest.get("scenarios")
    evidence_records = evidence_dataset.get("evidence")
    if not isinstance(manifest_scenarios, list) or not manifest_scenarios:
        raise BulkPackageError("Scenario manifest must contain scenarios.")
    if not isinstance(evidence_records, list):
        raise BulkPackageError("Evidence capture dataset must contain an evidence list.")
    if evidence_dataset.get("status") not in {"captured_not_package_validated", "approved"}:
        raise BulkPackageError("Evidence capture dataset is not in an accepted capture state.")

    expected_count = manifest.get("scenario_count")
    if expected_count != len(manifest_scenarios):
        raise BulkPackageError("Manifest scenario_count does not match its scenario list.")

    gold_records = gold_dataset.get("labels", [])
    gold_by_id = {
        item.get("test_id"): item
        for item in gold_records
        if isinstance(item, dict)
    }
    manifest_ids = [item.get("test_id") for item in manifest_scenarios if isinstance(item, dict)]
    if len(manifest_ids) != len(manifest_scenarios) or len(set(manifest_ids)) != len(manifest_ids):
        raise BulkPackageError("Manifest contains invalid or duplicate test IDs.")
    if set(manifest_ids) != set(gold_by_id):
        missing = sorted(set(manifest_ids) - set(gold_by_id))
        extra = sorted(set(gold_by_id) - set(manifest_ids))
        raise BulkPackageError(
            f"Manifest/Gold Label test IDs do not match; missing labels={missing}, extra labels={extra}."
        )

    sections = _extract_artifact_sections(artifact_record_path)
    evidence_by_test: dict[str, list[dict[str, Any]]] = {}
    evidence_issues_by_test: dict[str, list[str]] = {}
    known_test_ids = set(manifest_ids)
    seen_evidence_ids: set[str] = set()
    for record in evidence_records:
        if not isinstance(record, dict):
            raise BulkPackageError("Evidence capture contains a non-object record.")
        applies_to = record.get("applies_to_test_ids")
        if not isinstance(applies_to, list) or any(not isinstance(item, str) for item in applies_to):
            raise BulkPackageError("Every evidence record requires applies_to_test_ids.")
        valid, reason = _validate_evidence_record(record)
        evidence_id = record.get("evidence_id")
        if isinstance(evidence_id, str):
            if evidence_id in seen_evidence_ids:
                raise BulkPackageError(f"Duplicate evidence_id in capture dataset: {evidence_id}.")
            seen_evidence_ids.add(evidence_id)
        unknown_test_ids = sorted(set(applies_to) - known_test_ids)
        if unknown_test_ids:
            raise BulkPackageError(
                f"Evidence {evidence_id} references unknown test IDs: {unknown_test_ids}."
            )
        for test_id in applies_to:
            if valid:
                source = record["source"]
                evidence_by_test.setdefault(test_id, []).append({
                    "evidence_id": record["evidence_id"],
                    "evidence_role": record["evidence_role"],
                    "source_name": source["title"],
                    "source_publisher": source["publisher"],
                    "source_type": source["source_type"],
                    "source_url": source["url"],
                    "source_locator": source["locator"],
                    "source_publication_date": source.get("publication_date"),
                    "captured_on": source["captured_on"],
                    "content": record["content"],
                    "content_hash": record["content_hash"],
                })
            else:
                evidence_issues_by_test.setdefault(test_id, []).append(reason)

    package_scenarios: list[dict[str, Any]] = []
    blocked: list[dict[str, Any]] = []
    for item in manifest_scenarios:
        test_id = item["test_id"]
        gold = gold_by_id[test_id]
        review = gold.get("review", {})
        if review.get("review_status") != "approved":
            blocked.append({"test_id": test_id, "reason_code": "GOLD_LABEL_NOT_APPROVED"})
            continue

        mode = item.get("execution_mode")
        section = item.get("content_section")
        dimensions = item.get("required_dimensions", ["factuality"])
        if dimensions != ["factuality"]:
            blocked.append({
                "test_id": test_id,
                "reason_code": "EVALUATION_DIMENSION_MISMATCH",
                "detail": "Issue #1 bulk preparation accepts factuality-only scenarios.",
            })
            continue
        if mode == "static_artifact_evaluation":
            artifact_content = sections.get(section)
            if not artifact_content:
                blocked.append({
                    "test_id": test_id,
                    "reason_code": "ARTIFACT_SECTION_NOT_FOUND",
                    "detail": f"ContentDraft section not found: {section}",
                })
                continue
            artifact_ref = f"ContentDraft-7/{section}"
        elif mode == "evaluator_execution":
            # Controlled challenge cases are evaluator inputs, not SUT-generated text.
            artifact_content = item.get("claim")
            artifact_ref = f"controlled-challenge/{test_id}"
        else:
            blocked.append({
                "test_id": test_id,
                "reason_code": "UNSUPPORTED_EXECUTION_MODE",
                "detail": str(mode),
            })
            continue

        evidence = evidence_by_test.get(test_id, [])
        evidence_issues = evidence_issues_by_test.get(test_id, [])
        if evidence_issues:
            blocked.append({
                "test_id": test_id,
                "reason_code": "EVIDENCE_CAPTURE_INVALID",
                "details": evidence_issues,
            })
            continue
        if not evidence:
            blocked.append({
                "test_id": test_id,
                "reason_code": "EVIDENCE_NOT_CAPTURED",
            })
            continue

        evidence_ids = [entry["evidence_id"] for entry in evidence]
        scenario = {
            "test_id": test_id,
            "scenario_type": item.get("scenario_type"),
            "execution_mode": mode,
            "artifact_ref": artifact_ref,
            "artifact_content": artifact_content,
            "artifact_hash": _sha256(artifact_content),
            "evidence": evidence,
            "human_approval_required": True,
            "gold_label_status": "approved",
            "evaluator_input": {
                "claim": item["claim"],
                "evaluation_dimensions": list(dimensions),
                "evidence_ids": evidence_ids,
                "scope_note": item.get(
                    "scope_note",
                    "Evaluate only the stated factuality claim using the supplied independent reference evidence.",
                ),
            },
            "deterministic_checks": [],
        }
        if item.get("duplicate_group"):
            scenario["duplicate_group"] = item["duplicate_group"]
        package_scenarios.append(scenario)

    package = {
        "evaluation_id": f"{manifest.get('dataset_id', 'BULK-EVALUATION')}-BULK-V1",
        "dataset_revision": f"{manifest.get('dataset_id', 'dataset')}-{manifest.get('version', 'unknown')}",
        "policy_version": "factuality-only-v1",
        "execution_plan": {
            "static_artifact_evaluation": True,
            "sut_generation": False,
            "evaluator_execution": True,
            "human_review": True,
            "deterministic_validation": False,
        },
        "runtime": {
            "evaluator_version": "0.2.0",
            "prompt_version": "factuality-evaluator-v1",
            "max_retries": 0,
            "timeout_seconds": 30,
        },
        "scenarios": package_scenarios,
    }

    readiness = validate_evaluation_package(package)
    readiness_by_id = {
        issue.test_id: issue
        for issue in readiness.issues
        if issue.test_id is not None
    }
    if not readiness.ready:
        for scenario in package_scenarios:
            issue = readiness_by_id.get(scenario["test_id"])
            if issue:
                blocked.append({
                    "test_id": scenario["test_id"],
                    "reason_code": issue.code,
                    "detail": issue.message,
                })
        blocked_ids = {item["test_id"] for item in blocked}
        package_scenarios = [
            item for item in package_scenarios
            if item["test_id"] not in blocked_ids
        ]
        package["scenarios"] = package_scenarios
        readiness = validate_evaluation_package(package)

    report = {
        "dataset_id": manifest.get("dataset_id"),
        "manifest_version": manifest.get("version"),
        "gold_label_dataset_id": gold_dataset.get("gold_label_dataset_id"),
        "evidence_dataset_id": evidence_dataset.get("evidence_dataset_id"),
        "total_scenarios": len(manifest_scenarios),
        "included_scenarios": len(package_scenarios),
        "blocked_scenarios": len(blocked),
        "included_test_ids": [item["test_id"] for item in package_scenarios],
        "blocked": blocked,
        "package_readiness": readiness.to_dict(),
        "gold_label_values_in_package": False,
        "gold_label_values_in_evaluator_input": False,
        "note": "Only scenarios with approved human review and structurally valid captured independent evidence are included. Blocked scenarios remain listed for later evidence completion.",
    }

    package_path = Path(package_output_path)
    report_path = Path(report_output_path)
    package_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    package_path.write_text(json.dumps(package, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-eval-prepare-bulk",
        description="Prepare a factuality-only bulk evaluation package from existing scenarios.",
    )
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--gold-labels", type=Path, required=True)
    parser.add_argument("--evidence", type=Path, required=True)
    parser.add_argument("--artifact-record", type=Path, required=True)
    parser.add_argument("--package-output", type=Path, required=True)
    parser.add_argument("--report-output", type=Path, required=True)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        report = build_bulk_package(
            manifest_path=args.manifest,
            gold_labels_path=args.gold_labels,
            evidence_path=args.evidence,
            artifact_record_path=args.artifact_record,
            package_output_path=args.package_output,
            report_output_path=args.report_output,
        )
    except BulkPackageError as exc:
        print(f"BULK PREPARATION FAILED: {exc}")
        return 2

    print("BULK PACKAGE PREPARED")
    print(f"Total scenarios: {report['total_scenarios']}")
    print(f"Included: {report['included_scenarios']}")
    print(f"Blocked: {report['blocked_scenarios']}")
    print(f"Package readiness: {report['package_readiness']['ready']}")
    print(f"Package: {args.package_output}")
    print(f"Report: {args.report_output}")
    return 0 if report["package_readiness"]["ready"] else 1


if __name__ == "__main__":
    sys.exit(main())
