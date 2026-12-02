"""Tests of the inference engine (engine.py)."""

import copy

import pytest

from doctor_ml.engine import combine, condition_holds, infer

MEMORY = {
    "majority_class_ratio": {"value": 0.95, "cf": 1.0},
    "main_metric": {"value": "accuracy", "cf": 1.0},
    "imbalanced_classes": {"value": True, "cf": 0.0},
}


def test_condition_holds_when_known_true_and_believed():
    condition = {"fact": "majority_class_ratio", "op": ">=", "value": 0.8}
    assert condition_holds(condition, MEMORY)


def test_condition_on_a_threshold_holds():
    condition = {"fact": "majority_class_ratio", "op": ">=", "value": 0.95}
    assert condition_holds(condition, MEMORY)


def test_condition_fails_when_fact_is_unknown():
    condition = {"fact": "n_samples", "op": "<", "value": 300}
    assert not condition_holds(condition, MEMORY)


def test_condition_fails_when_comparison_is_false():
    condition = {"fact": "main_metric", "op": "==", "value": "f1"}
    assert not condition_holds(condition, MEMORY)


def test_condition_fails_when_cf_is_zero():
    condition = {"fact": "imbalanced_classes", "op": "==", "value": True}
    assert not condition_holds(condition, MEMORY)


# --- infer --------------------------------------------------------------------------

# The two example rules of contract 3 (docs/contracts.md), reduced to what the engine reads.
MET_01 = {"id": "MET-01", "if": [{"fact": "majority_class_ratio", "op": ">=", "value": 0.9}],
          "then": "imbalanced_classes", "cf": 1.0}
MET_02 = {"id": "MET-02", "if": [{"fact": "imbalanced_classes", "op": "==", "value": True},
                                 {"fact": "main_metric", "op": "==", "value": "accuracy"}],
          "then": "misleading_accuracy", "cf": 0.8}
CONTRACT_FACTS = {"majority_class_ratio": {"value": 0.95, "cf": 1.0},
                  "main_metric": {"value": "accuracy", "cf": 1.0}}


def test_contract_example_gives_exactly_the_documented_output():
    result = infer([MET_01, MET_02], CONTRACT_FACTS)
    assert result == {
        "conclusions": {
            "imbalanced_classes": {"cf": 1.0, "rules": ["MET-01"]},
            "misleading_accuracy": {"cf": 0.8, "rules": ["MET-02"]},
        },
        "trace": [
            {"step": 1, "rule": "MET-01",
             "matched": [{"fact": "majority_class_ratio", "value": 0.95, "cf": 1.0}],
             "premise_cf": 1.0, "rule_cf": 1.0, "new_cf": 1.0, "previous_cf": 0.0,
             "combined_cf": 1.0},
            {"step": 2, "rule": "MET-02",
             "matched": [{"fact": "imbalanced_classes", "value": True, "cf": 1.0},
                         {"fact": "main_metric", "value": "accuracy", "cf": 1.0}],
             "premise_cf": 1.0, "rule_cf": 0.8, "new_cf": 0.8, "previous_cf": 0.0,
             "combined_cf": 0.8},
        ],
    }


def test_rule_order_in_the_list_does_not_block_chaining():
    # MET-02 comes first but can only fire after MET-01 has concluded its fact.
    result = infer([MET_02, MET_01], CONTRACT_FACTS)
    assert [step["rule"] for step in result["trace"]] == ["MET-01", "MET-02"]


def test_uncertain_answer_lowers_the_conclusion():
    facts = {"majority_class_ratio": {"value": 0.95, "cf": 1.0},
             "main_metric": {"value": "accuracy", "cf": 0.6}}
    result = infer([MET_01, MET_02], facts)
    assert result["conclusions"]["misleading_accuracy"]["cf"] == pytest.approx(0.48)


def test_two_rules_with_the_same_conclusion_are_combined():
    # Contract 3 table: 0.48 + 0.5 × (1 − 0.48) = 0.74.
    first = {"id": "R1", "if": [{"fact": "a", "op": "==", "value": True}], "then": "d", "cf": 0.8}
    second = {"id": "R2", "if": [{"fact": "b", "op": "==", "value": True}], "then": "d", "cf": 0.5}
    facts = {"a": {"value": True, "cf": 0.6}, "b": {"value": True, "cf": 1.0}}
    result = infer([first, second], facts)
    assert result["conclusions"]["d"] == {"cf": pytest.approx(0.74), "rules": ["R1", "R2"]}
    assert combine(0.48, 0.5) == pytest.approx(0.74)


def test_unknown_fact_means_the_rule_does_not_fire():
    result = infer([MET_01, MET_02], {"main_metric": {"value": "accuracy", "cf": 1.0}})
    assert result == {"conclusions": {}, "trace": []}


def test_without_chaining_intermediate_facts_are_not_used():
    result = infer([MET_01, MET_02], CONTRACT_FACTS, chaining=False)
    assert list(result["conclusions"]) == ["imbalanced_classes"]


def test_without_cf_every_conclusion_has_certainty_one():
    facts = dict(CONTRACT_FACTS, main_metric={"value": "accuracy", "cf": 0.6})
    result = infer([MET_01, MET_02], facts, use_cf=False)
    assert result["conclusions"]["misleading_accuracy"]["cf"] == 1.0


def test_infer_does_not_change_its_inputs():
    facts = copy.deepcopy(CONTRACT_FACTS)
    rules = [copy.deepcopy(MET_01), copy.deepcopy(MET_02)]
    infer(rules, facts)
    assert facts == CONTRACT_FACTS and rules == [MET_01, MET_02]
