import json
from pathlib import Path

import pytest

from ai_eval_automation.evaluator import (
    EvaluatorInput,
    EvaluatorInputError,
    EvaluatorOutputError,
    MockEvaluator,
    run_evaluator,
    validate_evaluator_output,
)


ROOT = Path(__file__).resolve().parents[1]
PACKAGE_PATH = (
    ROOT / "datasets" / "galata-tower" / "automated"
    / "GAL-ACC-001-evaluation-package.json"
)


def scenario():
    package = json.loads(PACKAGE_PATH.read_text(encoding="utf-8"))
    return next(item for item in package["scenarios"] if item["test_id"] == "GAL-ACC-001")


def valid_response():
    return {
        "test_id": "GAL-ACC-001",
        "factuality": "correct",
        "source_groundedness": "supported",
        "rationale": "Mock fixture only; no factual judgment is performed.",
        "confidence": 0.9,
        "evidence_refs": ["EVID-MINISTRY-001", "EVID-TDV-001"],
    }


def test_evaluator_input_contains_claim_and_selected_evidence_only():
    evaluator_input = EvaluatorInput.from_scenario(scenario())

    assert evaluator_input.test_id == "GAL-ACC-001"
    assert evaluator_input.claim.startswith("Günümüzde Galata Kulesi")
    assert len(evaluator_input.evidence) == 4
    assert all("gold_labels" not in item for item in evaluator_input.evidence)


def test_evaluator_input_does_not_expose_gold_label_or_human_rationale():
    evaluator_input = EvaluatorInput.from_scenario(scenario())
    serialized = repr(evaluator_input).lower()

    assert "gold_label" not in serialized
    assert "human_rationale" not in serialized
    assert "expected_label" not in serialized


def test_evaluator_input_rejects_unknown_evidence_reference():
    invalid = scenario()
    invalid["evaluator_input"]["evidence_ids"].append("EVID-DOES-NOT-EXIST")

    with pytest.raises(EvaluatorInputError, match="unknown evidence IDs"):
        EvaluatorInput.from_scenario(invalid)


def test_mock_evaluator_returns_a_validated_normalized_output():
    evaluator_input = EvaluatorInput.from_scenario(scenario())
    result = run_evaluator(MockEvaluator(valid_response()), evaluator_input)

    assert result.test_id == "GAL-ACC-001"
    assert result.factuality == "correct"
    assert result.source_groundedness == "supported"
    assert result.confidence == 0.9
    assert result.evidence_refs == ("EVID-MINISTRY-001", "EVID-TDV-001")


@pytest.mark.parametrize(
    ("field", "value", "message"),
    [
        ("factuality", "probably_true", "factuality label"),
        ("source_groundedness", "verified_by_magic", "source_groundedness label"),
        ("confidence", 1.5, "between 0 and 1"),
        ("confidence", True, "between 0 and 1"),
        ("rationale", "   ", "non-empty string"),
        ("evidence_refs", ["UNKNOWN-EVIDENCE"], "unknown evidence IDs"),
        ("test_id", "OTHER-TEST", "does not match"),
    ],
)
def test_invalid_evaluator_outputs_are_rejected(field, value, message):
    response = valid_response()
    response[field] = value

    with pytest.raises(EvaluatorOutputError, match=message):
        validate_evaluator_output(
            response,
            expected_test_id="GAL-ACC-001",
            allowed_evidence_ids={
                "EVID-MINISTRY-001",
                "EVID-TDV-001",
            },
        )


def test_evaluator_output_rejects_duplicate_evidence_references():
    response = valid_response()
    response["evidence_refs"] = ["EVID-TDV-001", "EVID-TDV-001"]

    with pytest.raises(EvaluatorOutputError, match="duplicates"):
        validate_evaluator_output(
            response,
            expected_test_id="GAL-ACC-001",
            allowed_evidence_ids={"EVID-TDV-001"},
        )


def test_mock_evaluator_is_not_claimed_as_a_real_model_evaluation():
    evaluator_input = EvaluatorInput.from_scenario(scenario())
    result = run_evaluator(
        MockEvaluator(
            {
                **valid_response(),
                "rationale": "Fixture response for interface testing; not a factual assessment.",
            }
        ),
        evaluator_input,
    )

    assert "not a factual assessment" in result.rationale



def factuality_only_scenario():
    item = scenario()
    item["evaluator_input"]["evaluation_dimensions"] = ["factuality"]
    return item


def test_factuality_only_output_is_valid_and_omits_unrequested_dimension():
    evaluator_input = EvaluatorInput.from_scenario(factuality_only_scenario())
    response = {
        "test_id": evaluator_input.test_id,
        "factuality": "correct",
        "rationale": "Bağımsız kanıtlar iddiayı destekliyor.",
        "confidence": 0.9,
        "evidence_refs": ["EVID-MINISTRY-001"],
    }

    result = run_evaluator(MockEvaluator(response), evaluator_input)

    assert result.factuality == "correct"
    assert result.source_groundedness is None
    assert "source_groundedness" not in result.to_dict()


def test_factuality_only_output_rejects_unrequested_source_groundedness():
    evaluator_input = EvaluatorInput.from_scenario(factuality_only_scenario())
    response = {
        **valid_response(),
        "source_groundedness": "supported",
    }

    with pytest.raises(EvaluatorOutputError, match="unrequested dimension"):
        run_evaluator(MockEvaluator(response), evaluator_input)


def test_evaluator_input_rejects_unsupported_dimension():
    item = scenario()
    item["evaluator_input"]["evaluation_dimensions"] = ["factuality", "fluency"]

    with pytest.raises(EvaluatorInputError, match="Unsupported evaluation dimensions"):
        EvaluatorInput.from_scenario(item)
