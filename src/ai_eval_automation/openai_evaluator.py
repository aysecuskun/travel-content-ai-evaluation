"""OpenAI Responses API adapter for the AI Evaluator.

This adapter is optional and is never invoked by the unit-test suite.
"""
from __future__ import annotations

import json
import os
from typing import Any

try:
    from dotenv import load_dotenv
except ImportError:  # Keep the base package importable without optional dependencies.
    load_dotenv = None

if load_dotenv is not None:
    load_dotenv()

from .evaluator import (
    EvaluatorInput,
    EvaluatorOutput,
    FACTUALITY_LABELS,
    SOURCE_GROUNDEDNESS_LABELS,
    DEFAULT_DIMENSIONS,
    run_evaluator,
)


class EvaluatorProviderConfigurationError(RuntimeError):
    """Raised when OpenAI credentials or model configuration are missing."""


class EvaluatorProviderError(RuntimeError):
    """Raised when the provider cannot return a usable structured response."""


DIMENSION_SCHEMAS: dict[str, dict[str, Any]] = {
    "factuality": {
        "type": "string",
        "enum": sorted(FACTUALITY_LABELS),
    },
    "source_groundedness": {
        "type": "string",
        "enum": sorted(SOURCE_GROUNDEDNESS_LABELS),
    },
}


def _build_output_schema(dimensions: tuple[str, ...] | list[str]) -> dict[str, Any]:
    """Build a strict schema containing only the requested dimensions."""
    if (
        not dimensions
        or len(set(dimensions)) != len(dimensions)
        or set(dimensions) - set(DIMENSION_SCHEMAS)
    ):
        raise ValueError("Unsupported or invalid evaluation dimensions.")

    properties = {
        "test_id": {"type": "string"},
        **{dimension: DIMENSION_SCHEMAS[dimension] for dimension in dimensions},
        "rationale": {"type": "string"},
        "confidence": {"type": "number"},
        "evidence_refs": {
            "type": "array",
            "items": {"type": "string"},
        },
    }
    return {
        "type": "object",
        "properties": properties,
        "required": list(properties),
        "additionalProperties": False,
    }


# Backward-compatible default schema for callers requesting both dimensions.
OUTPUT_SCHEMA: dict[str, Any] = _build_output_schema(DEFAULT_DIMENSIONS)


def _build_instructions(dimensions: tuple[str, ...] | list[str] = DEFAULT_DIMENSIONS) -> str:
    """Give the model instructions only for dimensions in this evaluation."""
    dimension_instructions: list[str] = []
    if "factuality" in dimensions:
        dimension_instructions.append(
            "For factuality, use only evidence whose evidence_role is "
            "'independent_factuality_reference'. Use 'unknown_unverified' when "
            "independent evidence is insufficient; do not turn uncertainty into "
            "'incorrect'."
        )
    if "source_groundedness" in dimensions:
        dimension_instructions.append(
            "For source_groundedness, assess whether the producer source "
            "(evidence_role 'producer_source_grounding') actually supports the "
            "claim. Use 'insufficient_evidence' when there is no usable "
            "producer-source evidence. Do not treat the producer source as "
            "independent proof of factuality."
        )

    return (
        "You are an evidence-based AI evaluator. Assess only the supplied claim "
        "and evidence. Never assume facts that are not supported by the supplied "
        "material. Return only the requested JSON object. Evaluate only these "
        "dimensions: " + ", ".join(dimensions) + ".\n\n"
        + " ".join(dimension_instructions)
        + "\n\nUse a conflict label when relevant supplied references materially "
        "disagree. Cite only evidence IDs supplied in the input. Confidence must "
        "be between 0 and 1. Write the rationale in Turkish and state material "
        "limitations."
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
            client = OpenAI(api_key=resolved_api_key, max_retries=0)

        self._client = client
        self.provider = "openai"
        self.last_usage: dict[str, Any] | None = None
        self.last_response_id: str | None = None

    def evaluate(self, evaluator_input: EvaluatorInput) -> dict[str, Any]:
        dimensions = evaluator_input.evaluation_dimensions
        payload = {
            "test_id": evaluator_input.test_id,
            "claim": evaluator_input.claim,
            "evaluation_dimensions": list(dimensions),
            "scope_note": evaluator_input.scope_note,
            "evidence": [dict(item) for item in evaluator_input.evidence],
        }

        try:
            response = self._client.responses.create(
                model=self.model,
                instructions=_build_instructions(dimensions),
                input=json.dumps(payload, ensure_ascii=False),
                text={
                    "format": {
                        "type": "json_schema",
                        "name": "ai_evaluation_result",
                        "strict": True,
                        "schema": _build_output_schema(dimensions),
                    }
                },
            )
        except Exception as exc:
            raise EvaluatorProviderError(
                f"OpenAI Responses API request failed: {type(exc).__name__}"
            ) from exc

        self.last_response_id = getattr(response, "id", None)
        usage = getattr(response, "usage", None)
        if usage is not None:
            def usage_value(name: str) -> Any:
                if isinstance(usage, dict):
                    return usage.get(name)
                return getattr(usage, name, None)
            input_details = usage_value("input_tokens_details")
            cached_input_tokens = (
                input_details.get("cached_tokens", 0)
                if isinstance(input_details, dict)
                else getattr(input_details, "cached_tokens", 0)
            )
            self.last_usage = {
                "input_tokens": usage_value("input_tokens"),
                "cached_input_tokens": cached_input_tokens or 0,
                "output_tokens": usage_value("output_tokens"),
                "total_tokens": usage_value("total_tokens"),
            }
        else:
            self.last_usage = None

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
