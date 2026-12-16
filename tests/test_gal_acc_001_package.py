import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE_PATH = (
    ROOT
    / "datasets"
    / "galata-tower"
    / "automated"
    / "GAL-ACC-001-evaluation-package.json"
)
GOLD_REFERENCE_PATH = (
    ROOT
    / "audits"
    / "galata-tower"
    / "gold-labels"
    / "GAL-ACC-001-gold-reference.json"
)
MANUAL_REVIEW_PATH = (
    ROOT / "audits" / "galata-tower" / "GAL-ACC-001-human-review.md"
)


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def gal_acc_001():
    package = load_json(PACKAGE_PATH)
    scenarios = [
        scenario
        for scenario in package["scenarios"]
        if scenario.get("test_id") == "GAL-ACC-001"
    ]
    assert len(scenarios) == 1
    return scenarios[0]


def nested_keys(value):
    if isinstance(value, dict):
        for key, child in value.items():
            yield key
            yield from nested_keys(child)
    elif isinstance(value, list):
        for child in value:
            yield from nested_keys(child)


def test_package_contains_gal_acc_001_exactly_once():
    package = load_json(PACKAGE_PATH)

    test_ids = [scenario["test_id"] for scenario in package["scenarios"]]

    assert test_ids.count("GAL-ACC-001") == 1


def test_automated_claim_matches_human_approved_atomic_claim():
    scenario = gal_acc_001()
    manual_review = MANUAL_REVIEW_PATH.read_text(encoding="utf-8")

    expected_claim = (
        "Günümüzde Galata Kulesi olarak bilinen yapı, "
        "Cenevizliler tarafından 1348 yılında inşa edilmiştir."
    )

    assert scenario["evaluator_input"]["claim"] == expected_claim
    assert expected_claim in manual_review


def test_factuality_and_source_groundedness_are_separate_dimensions():
    dimensions = gal_acc_001()["evaluator_input"]["evaluation_dimensions"]

    assert dimensions == ["factuality", "source_groundedness"]
    assert len(set(dimensions)) == 2


def test_producer_source_is_separated_from_independent_references():
    scenario = gal_acc_001()
    evidence_by_id = {
        evidence["evidence_id"]: evidence
        for evidence in scenario["evidence"]
    }
    groups = scenario["evaluator_input"]["evidence_groups"]

    assert evidence_by_id["EVID-PRODUCER-WIKI-001"]["evidence_role"] == (
        "producer_source_grounding"
    )
    assert groups["producer_source_grounding"] == [
        "EVID-PRODUCER-WIKI-001"
    ]

    independent_ids = groups["independent_factuality_references"]
    assert independent_ids
    assert "EVID-PRODUCER-WIKI-001" not in independent_ids
    assert all(
        evidence_by_id[evidence_id]["evidence_role"]
        == "independent_factuality_reference"
        for evidence_id in independent_ids
    )


def test_gold_labels_are_not_exposed_to_evaluator_input():
    evaluator_input = gal_acc_001()["evaluator_input"]
    forbidden_keys = {
        "gold_label",
        "gold_labels",
        "gold_label_status",
        "human_rationale",
        "expected_label",
    }

    assert forbidden_keys.isdisjoint(set(nested_keys(evaluator_input)))


def test_approved_gold_reference_is_stored_separately():
    gold_reference = load_json(GOLD_REFERENCE_PATH)

    assert gold_reference["test_id"] == "GAL-ACC-001"
    assert gold_reference["status"] == "approved"
    assert gold_reference["gold_labels"] == {
        "factuality": "correct",
        "source_groundedness": "supported",
    }
    assert "gold_labels" not in gal_acc_001()["evaluator_input"]


def test_scenario_scope_note_preserves_the_human_review_boundary():
    scope_note = gal_acc_001()["evaluator_input"]["scope_note"].lower()

    assert "1348" not in scope_note or "construction date" in scope_note
    assert "1335-1349" in scope_note
    assert "earlier structures" in scope_note
