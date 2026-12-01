"""Check computed facts, missing data, certainty and rule-boundary arithmetic."""

from copy import deepcopy

import pytest

from doctor_ml.computed import compute_facts


def test_computes_both_facts_without_changing_the_input():
    facts = {
        "train_score": {"value": 0.92, "cf": 1.0},
        "test_score": {"value": 0.75, "cf": 0.8},
        "majority_class_ratio": {"value": 0.60, "cf": 0.6},
        "main_metric": {"value": "accuracy", "cf": 1.0},
    }
    original = deepcopy(facts)

    result = compute_facts(facts)

    assert result is not facts
    assert facts == original
    assert result == {
        **original,
        "train_test_gap": {"value": 0.17, "cf": 0.8},
        "accuracy_over_baseline": {"value": 0.15, "cf": 0.6},
    }


@pytest.mark.parametrize(
    "input_names, expected_computed",
    [
        ([], set()),
        (["train_score"], set()),
        (["test_score"], set()),
        (["majority_class_ratio"], set()),
        (["train_score", "majority_class_ratio"], set()),
        (["train_score", "test_score"], {"train_test_gap"}),
        (["test_score", "majority_class_ratio"], {"accuracy_over_baseline"}),
    ],
)
def test_only_calculates_facts_whose_inputs_are_known(input_names, expected_computed):
    facts = {name: {"value": 0.7, "cf": 1.0} for name in input_names}

    result = compute_facts(facts)

    assert set(result) - set(facts) == expected_computed
    assert all(result[name] == fact for name, fact in facts.items())


@pytest.mark.parametrize(
    "train_cf, test_cf, majority_cf, gap_cf, baseline_cf",
    [
        (0.4, 0.8, 0.9, 0.4, 0.8),
        (0.9, 0.3, 0.7, 0.3, 0.3),
        (0.8, 0.9, 0.2, 0.8, 0.2),
        (1.0, 0.0, 1.0, 0.0, 0.0),
    ],
)
def test_certainty_uses_the_least_certain_input(
    train_cf, test_cf, majority_cf, gap_cf, baseline_cf
):
    facts = {
        "train_score": {"value": 0.9, "cf": train_cf},
        "test_score": {"value": 0.8, "cf": test_cf},
        "majority_class_ratio": {"value": 0.6, "cf": majority_cf},
    }

    result = compute_facts(facts)

    assert result["train_test_gap"]["cf"] == gap_cf
    assert result["accuracy_over_baseline"]["cf"] == baseline_cf


@pytest.mark.parametrize("train_score, expected", [(0.90, 0.10), (0.89, 0.09)])
def test_gap_rounding_preserves_the_overfitting_boundary(train_score, expected):
    result = compute_facts({
        "train_score": {"value": train_score, "cf": 1.0},
        "test_score": {"value": 0.80, "cf": 1.0},
    })

    gap = result["train_test_gap"]["value"]
    assert gap == expected
    assert (gap >= 0.10) == (expected >= 0.10)


@pytest.mark.parametrize("test_score, expected", [(0.58, 0.02), (0.57, 0.01)])
def test_baseline_rounding_preserves_the_metrics_boundary(test_score, expected):
    result = compute_facts({
        "test_score": {"value": test_score, "cf": 1.0},
        "majority_class_ratio": {"value": 0.56, "cf": 1.0},
    })

    margin = result["accuracy_over_baseline"]["value"]
    assert margin == expected
    assert (margin < 0.02) == (expected < 0.02)


def test_zero_scores_are_known_values_and_negative_margins_are_preserved():
    result = compute_facts({
        "train_score": {"value": 0.0, "cf": 1.0},
        "test_score": {"value": 0.0, "cf": 1.0},
        "majority_class_ratio": {"value": 0.6, "cf": 1.0},
    })

    assert result["train_test_gap"]["value"] == 0.0
    assert result["accuracy_over_baseline"]["value"] == -0.6


def test_higher_test_score_produces_a_negative_gap():
    result = compute_facts({
        "train_score": {"value": 0.7, "cf": 1.0},
        "test_score": {"value": 0.8, "cf": 1.0},
    })

    assert result["train_test_gap"]["value"] == -0.1
