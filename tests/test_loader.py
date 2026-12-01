"""Tests of the knowledge-base loader (loader.py).

Each test writes a tiny knowledge base in a temporary folder (pytest's tmp_path) and
checks that the loader accepts it or rejects it with a clear message.
"""

import copy
import json

import pytest

from doctor_ml.loader import KnowledgeBaseError, load_facts, load_rules

FACTS = [
    {"name": "majority_class_ratio", "kind": "input", "type": "number",
     "description": "Fraction of the most frequent class.", "question": "Ratio?",
     "min": 0.5, "max": 1},
    {"name": "main_metric", "kind": "input", "type": "choice",
     "description": "Reported metric.", "question": "Metric?",
     "choices": ["accuracy", "f1"]},
    {"name": "imbalanced_classes", "kind": "intermediate", "type": "boolean",
     "description": "One class is much more frequent."},
    {"name": "misleading_accuracy", "kind": "diagnosis", "type": "boolean",
     "description": "Accuracy is misleading.", "title": "Misleading accuracy",
     "fix": "Report balanced accuracy."},
]

RULE = {
    "id": "MET-01", "family": "misleading_metrics", "author": "Test",
    "description": "Imbalanced classes.",
    "if": [{"fact": "majority_class_ratio", "op": ">=", "value": 0.8}],
    "then": "imbalanced_classes", "cf": 1.0, "cf_basis": {"evidence": "definition"},
    "justification": "...",
    "source": {"citation": "c", "link": "l", "location": "loc", "quote": "q"},
    "design_choices": "...",
    "examples": {"fires": [{"majority_class_ratio": 0.9}],
                 "does_not_fire": [{"majority_class_ratio": 0.6}]},
}


def write_kb(folder, facts=FACTS, metrics_rules=(RULE,)):
    """Write facts.json and the three rules files into folder."""
    (folder / "rules").mkdir()
    (folder / "facts.json").write_text(json.dumps(facts), encoding="utf-8")
    files = {"overfitting": [], "misleading_metrics": list(metrics_rules), "data_leakage": []}
    for family, rules in files.items():
        (folder / "rules" / f"{family}.json").write_text(json.dumps(rules), encoding="utf-8")
    return folder


def changed_rule(**changes):
    rule = copy.deepcopy(RULE)
    rule.update(changes)
    return rule


def test_valid_knowledge_base_loads(tmp_path):
    write_kb(tmp_path)
    assert [f["name"] for f in load_facts(tmp_path)][0] == "majority_class_ratio"
    assert [r["id"] for r in load_rules(tmp_path)] == ["MET-01"]


def test_real_knowledge_base_loads():
    # The project's own JSON files must always pass the checks.
    load_rules()


def test_duplicate_fact_is_rejected(tmp_path):
    write_kb(tmp_path, facts=FACTS + [FACTS[0]])
    with pytest.raises(KnowledgeBaseError, match="declared twice"):
        load_facts(tmp_path)


def test_unknown_fact_in_condition_is_rejected(tmp_path):
    rule = changed_rule(**{"if": [{"fact": "nope", "op": "==", "value": True}]})
    write_kb(tmp_path, metrics_rules=[rule])
    with pytest.raises(KnowledgeBaseError, match="'nope', which is not in facts.json"):
        load_rules(tmp_path)


def test_wrong_value_type_is_rejected(tmp_path):
    rule = changed_rule(**{"if": [{"fact": "majority_class_ratio", "op": ">=", "value": True}]})
    write_kb(tmp_path, metrics_rules=[rule])
    with pytest.raises(KnowledgeBaseError, match="compares number fact"):
        load_rules(tmp_path)


def test_cf_not_matching_table_is_rejected(tmp_path):
    rule = changed_rule(cf=0.8, cf_basis={"evidence": "A", "specificity": "specific"})
    write_kb(tmp_path, metrics_rules=[rule])
    with pytest.raises(KnowledgeBaseError, match="the table gives 0.9"):
        load_rules(tmp_path)


def test_rule_in_wrong_family_file_is_rejected(tmp_path):
    write_kb(tmp_path, metrics_rules=[changed_rule(family="overfitting")])
    with pytest.raises(KnowledgeBaseError, match="family is 'overfitting'"):
        load_rules(tmp_path)


def test_conclusion_must_be_intermediate_or_diagnosis(tmp_path):
    write_kb(tmp_path, metrics_rules=[changed_rule(then="main_metric")])
    with pytest.raises(KnowledgeBaseError, match="not intermediate or diagnosis"):
        load_rules(tmp_path)


def test_missing_quote_is_rejected(tmp_path):
    rule = changed_rule(source={"citation": "c", "link": "l", "location": "loc"})
    write_kb(tmp_path, metrics_rules=[rule])
    with pytest.raises(KnowledgeBaseError, match="source has no 'quote'"):
        load_rules(tmp_path)


def test_example_with_non_input_fact_is_rejected(tmp_path):
    rule = changed_rule(examples={"fires": [{"imbalanced_classes": True}],
                                  "does_not_fire": [{"majority_class_ratio": 0.6}]})
    write_kb(tmp_path, metrics_rules=[rule])
    with pytest.raises(KnowledgeBaseError, match="not an input fact"):
        load_rules(tmp_path)


def test_invalid_json_gives_clear_error(tmp_path):
    write_kb(tmp_path)
    (tmp_path / "facts.json").write_text("[{", encoding="utf-8")
    with pytest.raises(KnowledgeBaseError, match="facts.json is not valid JSON"):
        load_facts(tmp_path)
