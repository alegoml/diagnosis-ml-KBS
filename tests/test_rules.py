"""Generic rule test: the examples written inside each rule.

Runs the whole real knowledge base on every example written inside the rules files and
checks that the rule appears in the trace ("fires") or does not ("does_not_fire").
Chaining is tested too: a rule that needs an intermediate fact only fires if the rule
that concludes it fired first. Rule authors write examples, not Python.
"""

import pytest

from doctor_ml.computed import compute_facts
from doctor_ml.engine import infer
from doctor_ml.loader import load_rules

RULES = load_rules()


def fired_rules(example: dict) -> list[str]:
    facts = {name: {"value": value, "cf": 1.0} for name, value in example.items()}
    result = infer(RULES, compute_facts(facts))
    return [step["rule"] for step in result["trace"]]


CASES = [(rule["id"], group, i, example)
         for rule in RULES
         for group in ("fires", "does_not_fire")
         for i, example in enumerate(rule["examples"][group])]


@pytest.mark.parametrize("rule_id, group, index, example", CASES,
                         ids=[f"{c[0]}-{c[1]}-{c[2]}" for c in CASES])
def test_rule_example(rule_id, group, index, example):
    fired = fired_rules(example)
    if group == "fires":
        assert rule_id in fired, f"{rule_id} should fire with {example}"
    else:
        assert rule_id not in fired, f"{rule_id} should not fire with {example}"
