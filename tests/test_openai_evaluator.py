import json
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace

import pytest

from ai_eval_automation.evaluator import EvaluatorInput, EvaluatorOutputError
from ai_eval_automation.openai_evaluator import (
    EvaluatorProviderConfigurationError,
    EvaluatorProviderError,
    OpenAIResponsesEvaluator,
    run_openai_evaluation,
)


ROOT = Path(__file__).resolve().parents[1]
PACKAGE_PATH = (
    ROOT / "datasets" / "galata-tower" / "automated"
    / "GAL-ACC-001-evaluation-package.json"
)


def evaluator_input():
    package = json.loads(PACKAGE_PATH.read_text(encoding="utf-8"))
    scenario = next(item for item in package["scenarios"] if item["test_id"] == "GAL-ACC-001")
    return EvaluatorInput.from_scenario(scenario)


def valid_output():
    return {
        "test_id": "GAL-ACC-001",
        "factuality": "correct",
        "source_groundedness": "supported",
        "rationale": "Bağımsız referanslar 1348 tarihini destekliyor.",
        "confidence": 0.91,
        "evidence_refs": ["EVID-MINISTRY-001", "EVID-TDV-001"],
    }


class FakeResponses:
    def __init__(self, output_text=None, error=None):
        self.output_text = output_text
        self.error = error
        self.kwargs = None

    def create(self, **kwargs):
        self.kwargs = kwargs
        if self.error:
            raise self.error
        return SimpleNamespace(output_text=self.output_text)


class FakeClient:
    def __init__(self, responses):
        self.responses = responses


def fake_client(output):
    return FakeClient(FakeResponses(output_text=json.dumps(output, ensure_ascii=False)))


def test_openai_evaluator_sends_claim_and_evidence_without_gold_reference():
    client = fake_client(valid_output())
    evaluator = OpenAIResponsesEvaluator(model="test-model", client=client)

    result = evaluator.evaluate(evaluator_input())
    sent = json.loads(client.responses.kwargs["input"])

    assert result["test_id"] == "GAL-ACC-001"
    assert sent["claim"] == evaluator_input().claim
    assert "gold_labels" not in json.dumps(sent).lower()
    assert "human_rationale" not in json.dumps(sent).lower()


def test_openai_evaluator_requests_strict_json_schema():
    client = fake_client(valid_output())
    evaluator = OpenAIResponsesEvaluator(model="test-model", client=client)

    evaluator.evaluate(evaluator_input())

    output_format = client.responses.kwargs["text"]["format"]
    assert output_format["type"] == "json_schema"
    assert output_format["strict"] is True
    assert output_format["schema"]["additionalProperties"] is False


def test_openai_evaluator_uses_separate_evidence_roles_in_instructions():
    client = fake_client(valid_output())
    evaluator = OpenAIResponsesEvaluator(model="test-model", client=client)

    evaluator.evaluate(evaluator_input())

    instructions = client.responses.kwargs["instructions"]
    assert "independent_factuality_reference" in instructions
    assert "producer_source_grounding" in instructions
    assert "Do not treat the producer source as independent proof" in instructions


def test_openai_evaluation_returns_validated_output():
    result = run_openai_evaluation(
        evaluator_input(),
        model="test-model",
        client=fake_client(valid_output()),
    )

    assert result.factuality == "correct"
    assert result.source_groundedness == "supported"
    assert result.confidence == 0.91


def test_openai_evaluator_requires_model_configuration(monkeypatch):
    monkeypatch.delenv("AI_EVAL_OPENAI_MODEL", raising=False)

    with pytest.raises(
        EvaluatorProviderConfigurationError,
        match="AI_EVAL_OPENAI_MODEL",
    ):
        OpenAIResponsesEvaluator(api_key="test-key", client=fake_client(valid_output()))


def test_openai_evaluator_requires_api_key_when_client_is_not_injected(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)

    with pytest.raises(EvaluatorProviderConfigurationError, match="OPENAI_API_KEY"):
        OpenAIResponsesEvaluator(model="test-model")


def test_openai_evaluator_rejects_empty_provider_response():
    evaluator = OpenAIResponsesEvaluator(
        model="test-model",
        client=FakeClient(FakeResponses(output_text="")),
    )

    with pytest.raises(EvaluatorProviderError, match="no structured output"):
        evaluator.evaluate(evaluator_input())


def test_openai_evaluator_rejects_invalid_json():
    evaluator = OpenAIResponsesEvaluator(
        model="test-model",
        client=FakeClient(FakeResponses(output_text="not-json")),
    )

    with pytest.raises(EvaluatorProviderError, match="valid JSON"):
        evaluator.evaluate(evaluator_input())


def test_openai_evaluator_wraps_provider_errors_without_exposing_secrets():
    evaluator = OpenAIResponsesEvaluator(
        model="test-model",
        client=FakeClient(FakeResponses(error=RuntimeError("secret-token-value"))),
    )

    with pytest.raises(EvaluatorProviderError) as error:
        evaluator.evaluate(evaluator_input())

    assert "secret-token-value" not in str(error.value)


def test_openai_evaluator_output_still_passes_contract_validation():
    invalid = valid_output()
    invalid["factuality"] = "looks-good"
    evaluator = OpenAIResponsesEvaluator(
        model="test-model",
        client=fake_client(invalid),
    )

    with pytest.raises(EvaluatorOutputError, match="factuality label"):
        run_openai_evaluation(
            evaluator_input(),
            model="test-model",
            client=fake_client(invalid),
        )



def test_openai_evaluator_builds_factuality_only_schema_and_instructions():
    base_input = evaluator_input()
    factuality_input = replace(
        base_input,
        evaluation_dimensions=("factuality",),
    )
    response = {
        "test_id": "GAL-ACC-001",
        "factuality": "correct",
        "rationale": "Bağımsız referanslar iddiayı destekliyor.",
        "confidence": 0.91,
        "evidence_refs": ["EVID-MINISTRY-001"],
    }
    client = fake_client(response)
    evaluator = OpenAIResponsesEvaluator(model="test-model", client=client)

    result = evaluator.evaluate(factuality_input)

    schema = client.responses.kwargs["text"]["format"]["schema"]
    instructions = client.responses.kwargs["instructions"]

    assert result["factuality"] == "correct"
    assert "factuality" in schema["properties"]
    assert "source_groundedness" not in schema["properties"]
    assert "source_groundedness" not in instructions
