"""Evaluator contracts and a deterministic mock implementation.

The mock is test infrastructure only. It does not assess factual correctness.
Gold references are deliberately not part of EvaluatorInput.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Mapping, Protocol


FACTUALITY_LABELS = {
    "correct",
    "incorrect",
    "partially_correct",
    "unknown_unverified",
    "outdated",
    "conflicting_needs_review",
}
SOURCE_GROUNDEDNESS_LABELS = {
    "supported",
    "partially_supported",
    "unsupported",
    "insufficient_evidence",
    "conflicting_evidence",
}
SUPPORTED_DIMENSIONS = {"factuality", "source_groundedness"}
DEFAULT_DIMENSIONS = ("factuality", "source_groundedness")


class EvaluatorInputError(ValueError):
    """Raised when a scenario cannot be safely converted to evaluator input."""


class EvaluatorOutputError(ValueError):
    """Raised when an Evaluator response violates the output contract."""


@dataclass(frozen=True)
class EvaluatorInput:
    """Only the claim, requested dimensions, and referenced evidence are exposed."""

    test_id: str
    claim: str
    evaluation_dimensions: tuple[str, ...]
    evidence: tuple[Mapping[str, Any], ...]
    scope_note: str

    @classmethod
    def from_scenario(cls, scenario: Mapping[str, Any]) -> "EvaluatorInput":
        test_id = scenario.get("test_id")
        payload = scenario.get("evaluator_input")
        if not isinstance(test_id, str) or not test_id.strip():
            raise EvaluatorInputError("test_id must be a non-empty string.")
        if not isinstance(payload, dict):
            raise EvaluatorInputError("evaluator_input must be an object.")

        claim = payload.get("claim")
        dimensions = payload.get("evaluation_dimensions")
        evidence_ids = payload.get("evidence_ids")
        scope_note = payload.get("scope_note", "")

        if not isinstance(claim, str) or not claim.strip():
            raise EvaluatorInputError("evaluator_input.claim must be a non-empty string.")
        if (
            not isinstance(dimensions, list)
            or not dimensions
            or any(not isinstance(item, str) or not item.strip() for item in dimensions)
            or len(set(dimensions)) != len(dimensions)
        ):
            raise EvaluatorInputError(
                "evaluation_dimensions must be a non-empty list of unique strings."
            )
        unsupported = sorted(set(dimensions) - SUPPORTED_DIMENSIONS)
        if unsupported:
            raise EvaluatorInputError(
                "Unsupported evaluation dimensions: " + ", ".join(unsupported)
            )
        if not isinstance(evidence_ids, list) or any(
            not isinstance(item, str) or not item.strip() for item in evidence_ids
        ):
            raise EvaluatorInputError("evidence_ids must be a list of non-empty strings.")
        if len(evidence_ids) != len(set(evidence_ids)):
            raise EvaluatorInputError("evaluator_input.evidence_ids must not contain duplicates.")
        if not isinstance(scope_note, str):
            raise EvaluatorInputError("scope_note must be a string.")

        evidence_items = scenario.get("evidence")
        if not isinstance(evidence_items, list):
            raise EvaluatorInputError("scenario.evidence must be a list.")
        evidence_by_id = {
            item.get("evidence_id"): item
            for item in evidence_items
            if isinstance(item, dict) and isinstance(item.get("evidence_id"), str)
        }
        missing = sorted(set(evidence_ids) - set(evidence_by_id))
        if missing:
            raise EvaluatorInputError(
                "Evaluator input references unknown evidence IDs: " + ", ".join(missing)
            )

        selected_evidence = tuple(evidence_by_id[item] for item in evidence_ids)
        return cls(
            test_id=test_id,
            claim=claim,
            evaluation_dimensions=tuple(dimensions),
            evidence=selected_evidence,
            scope_note=scope_note,
        )


@dataclass(frozen=True)
class EvaluatorOutput:
    """Normalized decision; unrequested dimensions are represented as None."""

    test_id: str
    factuality: str | None
    source_groundedness: str | None
    rationale: str
    confidence: float
    evidence_refs: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        result = asdict(self)
        result["evidence_refs"] = list(self.evidence_refs)
        if self.factuality is None:
            result.pop("factuality")
        if self.source_groundedness is None:
            result.pop("source_groundedness")
        return result


class Evaluator(Protocol):
    """Contract implemented by mock and future model-backed Evaluators."""

    def evaluate(self, evaluator_input: EvaluatorInput) -> Mapping[str, Any]:
        """Return an untrusted raw decision that must be validated."""


def validate_evaluator_output(
    raw_output: Any,
    *,
    expected_test_id: str,
    allowed_evidence_ids: set[str],
    expected_dimensions: tuple[str, ...] | list[str] = DEFAULT_DIMENSIONS,
) -> EvaluatorOutput:
    """Validate only the requested dimensions and reject unrequested labels."""
    if not isinstance(raw_output, Mapping):
        raise EvaluatorOutputError("Evaluator output must be an object.")
    if (
        not isinstance(expected_dimensions, (tuple, list))
        or not expected_dimensions
        or len(set(expected_dimensions)) != len(expected_dimensions)
        or set(expected_dimensions) - SUPPORTED_DIMENSIONS
    ):
        raise EvaluatorOutputError("Expected evaluation dimensions are invalid.")

    test_id = raw_output.get("test_id")
    if test_id != expected_test_id:
        raise EvaluatorOutputError("Evaluator output test_id does not match the input.")

    dimension_fields = {
        "factuality": FACTUALITY_LABELS,
        "source_groundedness": SOURCE_GROUNDEDNESS_LABELS,
    }
    for dimension in SUPPORTED_DIMENSIONS:
        if dimension in expected_dimensions:
            if raw_output.get(dimension) not in dimension_fields[dimension]:
                raise EvaluatorOutputError(f"Unsupported {dimension} label.")
        elif dimension in raw_output:
            raise EvaluatorOutputError(
                f"Evaluator output contains unrequested dimension: {dimension}."
            )

    rationale = raw_output.get("rationale")
    confidence = raw_output.get("confidence")
    evidence_refs = raw_output.get("evidence_refs")

    if not isinstance(rationale, str) or not rationale.strip():
        raise EvaluatorOutputError("rationale must be a non-empty string.")
    if (
        not isinstance(confidence, (int, float))
        or isinstance(confidence, bool)
        or not 0.0 <= confidence <= 1.0
    ):
        raise EvaluatorOutputError("confidence must be a number between 0 and 1.")
    if not isinstance(evidence_refs, list) or any(
        not isinstance(item, str) or not item.strip() for item in evidence_refs
    ):
        raise EvaluatorOutputError("evidence_refs must be a list of non-empty IDs.")
    if len(set(evidence_refs)) != len(evidence_refs):
        raise EvaluatorOutputError("evidence_refs must not contain duplicates.")
    unknown_refs = sorted(set(evidence_refs) - allowed_evidence_ids)
    if unknown_refs:
        raise EvaluatorOutputError(
            "Evaluator output references unknown evidence IDs: " + ", ".join(unknown_refs)
        )

    return EvaluatorOutput(
        test_id=test_id,
        factuality=raw_output.get("factuality"),
        source_groundedness=raw_output.get("source_groundedness"),
        rationale=rationale.strip(),
        confidence=float(confidence),
        evidence_refs=tuple(evidence_refs),
    )


class MockEvaluator:
    """Return a configured fixture so workflow tests need no model or API key."""

    def __init__(self, response: Mapping[str, Any]) -> None:
        self._response = dict(response)

    def evaluate(self, evaluator_input: EvaluatorInput) -> Mapping[str, Any]:
        response = dict(self._response)
        response.setdefault("test_id", evaluator_input.test_id)
        return response


def run_evaluator(
    evaluator: Evaluator, evaluator_input: EvaluatorInput
) -> EvaluatorOutput:
    """Run an Evaluator and validate its response against the requested dimensions."""
    raw_output = evaluator.evaluate(evaluator_input)
    allowed_ids = {str(item["evidence_id"]) for item in evaluator_input.evidence}
    return validate_evaluator_output(
        raw_output,
        expected_test_id=evaluator_input.test_id,
        allowed_evidence_ids=allowed_ids,
        expected_dimensions=evaluator_input.evaluation_dimensions,
    )
