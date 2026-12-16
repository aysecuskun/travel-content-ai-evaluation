"""OpenAI Responses API adapter for the AI Evaluator.

This adapter is optional and is never invoked by the unit-test suite.
"""
from __future__ import annotations

import json
import os
from typing import Any

from .evaluator import EvaluatorInput, EvaluatorOutput, run_evaluator


class EvaluatorProviderConfigurationError(RuntimeError):
    """Raised when OpenAI credentials or model configuration are missing."""


class EvaluatorProviderError(RuntimeError):
    """Raised when the provider cannot return a usable structured response."""


OUTPUT_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "test_id": {"type": "string"},
        "factuality": {
            "type": "string",
            "enum": [
                "correct",
                "incorrect",
                "partially_correct",
                "unknown_unverified",
                "outdated",
                "conflicting_needs_review",
            ],
        },
        "source_groundedness": {
            "type": "string",
            "enum": [
                "supported",
                "partially_supported",
                "unsupported",
                "insufficient_evidence",
                "conflicting_evidence",
            ],
        },
        "rationale": {"type": "string"},
        "confidence": {"type": "number"},
        "evidence_refs": {
            "type": "array",
            "items": {"type": "string"},
        },
    },
    "required": [
        "test_id",
        "factuality",
        "source_groundedness",
        "rationale",
        "confidence",
        "evidence_refs",
    ],
    "additionalProperties": False,
}


def _build_instructions() -> str:
    return (
        "You are an evidence-based AI evaluator. Assess only the supplied claim "
        "and evidence. Never assume facts that are not supported by the supplied "
        "material. Return only the requested JSON object.\n\n"
        "Evaluate factuality and source_groundedness as separate dimensions. "
        "For factuality, use only evidence whose evidence_role is "
        "'independent_factuality_reference'. For source_groundedness, assess "
        "whether the producer source (evidence_role 'producer_source_grounding') "
        "actually supports the claim. Do not treat the producer source as "
        "independent proof of factuality.\n\n"
        "Use 'unknown_unverified' when independent evidence is insufficient; "
        "do not turn uncertainty into 'incorrect'. Use 'insufficient_evidence' "
        "when there is no usable producer-source evidence. Use a conflict label "
        "when relevant supplied references materially disagree. Cite only "
        "evidence IDs supplied in the input. Confidence must be between 0 and 1. "
        "Write the rationale in Turkish and state material limitations."
    )


class OpenAIResponsesEvaluator:
    """Evaluate claims with OpenAI Responses API and validate the returned schema.

    Credentials are read from OPENAI_API_KEY. The model is read from
    AI_EVAL_OPENAI_MODEL. A client can be injected for isolated tests.
    """

    def __init__(
        self,
        *,
        model: str | None = None,
        api_key: str | None = None,
        client: Any | None = None,
    ) -> None:
        self.model = model or os.getenv("AI_EVAL_OPENAI_MODEL")
        resolved_api_key = api_key or os.getenv("OPENAI_API_KEY")

        if not self.model:
            raise EvaluatorProviderConfigurationError(
                "AI_EVAL_OPENAI_MODEL environment variable is required."
            )
        if client is None and not resolved_api_key:
            raise EvaluatorProviderConfigurationError(
                "OPENAI_API_KEY environment variable is required."
            )

        if client is None:
            try:
                from openai import OpenAI
            except ImportError as exc:
                raise EvaluatorProviderConfigurationError(
                    'Install the optional dependency with: pip install -e ".[openai]"'
                ) from exc
            client = OpenAI(api_key=resolved_api_key)

        self._client = client

    def evaluate(self, evaluator_input: EvaluatorInput) -> dict[str, Any]:
        payload = {
            "test_id": evaluator_input.test_id,
            "claim": evaluator_input.claim,
            "evaluation_dimensions": list(evaluator_input.evaluation_dimensions),
            "scope_note": evaluator_input.scope_note,
            "evidence": [dict(item) for item in evaluator_input.evidence],
        }

        try:
            response = self._client.responses.create(
                model=self.model,
                instructions=_build_instructions(),
                input=json.dumps(payload, ensure_ascii=False),
                text={
                    "format": {
                        "type": "json_schema",
                        "name": "ai_evaluation_result",
                        "strict": True,
                        "schema": OUTPUT_SCHEMA,
                    }
                },
            )
        except Exception as exc:
            raise EvaluatorProviderError(
                f"OpenAI Responses API request failed: {type(exc).__name__}"
            ) from exc

        output_text = getattr(response, "output_text", None)
        if not isinstance(output_text, str) or not output_text.strip():
            raise EvaluatorProviderError(
                "OpenAI Responses API returned no structured output text."
            )
        try:
            parsed = json.loads(output_text)
        except json.JSONDecodeError as exc:
            raise EvaluatorProviderError(
                "OpenAI Evaluator response was not valid JSON."
            ) from exc
        if not isinstance(parsed, dict):
            raise EvaluatorProviderError(
                "OpenAI Evaluator response must be a JSON object."
            )
        return parsed


def run_openai_evaluation(
    evaluator_input: EvaluatorInput,
    *,
    model: str | None = None,
    api_key: str | None = None,
    client: Any | None = None,
) -> EvaluatorOutput:
    """Run one model-backed evaluation and validate its untrusted output."""
    evaluator = OpenAIResponsesEvaluator(model=model, api_key=api_key, client=client)
    return run_evaluator(evaluator, evaluator_input)
