"""Inference engine: forward chaining with certainty factors.

Owner: Alex (written with Claude Code at Alex's request, 2026-12-02).
Input and output: docs/contracts.md, contract 3 (including "How the engine reasons"
and the certainty formulas). The engine contains no domain knowledge and knows nothing
about the terminal program.
"""

import operator

# Translates the operator written in a rule (a piece of text) into a real comparison.
# operator.ge(a, b) does exactly the same as a >= b, and so on.
OPERATORS = {
    "==": operator.eq,
    "!=": operator.ne,
    "<": operator.lt,
    "<=": operator.le,
    ">": operator.gt,
    ">=": operator.ge,
}


def condition_holds(condition: dict, memory: dict) -> bool:
    """True if the condition's fact is known, the comparison holds and its CF > 0.

    `condition` is one item of a rule's "if" list, e.g.
    {"fact": "majority_class_ratio", "op": ">=", "value": 0.8}.
    `memory` is the working memory: fact name -> {"value": ..., "cf": ...}.
    """
    fact = memory.get(condition["fact"])
    if fact is None:  # 1. the fact is not known (e.g. the user answered "I don't know")
        return False

    compare = OPERATORS[condition["op"]]
    if not compare(fact["value"], condition["value"]):  # 2. the comparison is false
        return False

    return fact["cf"] > 0  # 3. a fact believed with certainty 0 does not count


def rule_can_fire(rule: dict, memory: dict, fired: set, allowed_facts) -> bool:
    """True if the rule has not fired yet and all its conditions hold (AND).

    `allowed_facts` is None when chaining is on. When chaining is off it is the set of
    input and computed facts: a rule that needs any other fact (an intermediate
    conclusion) may not fire.
    """
    if rule["id"] in fired:
        return False  # each rule fires at most once
    for condition in rule["if"]:
        if allowed_facts is not None and condition["fact"] not in allowed_facts:
            return False
        if not condition_holds(condition, memory):
            return False
    return True


def combine(previous_cf: float, new_cf: float) -> float:
    """MYCIN's combination of two pieces of evidence for the same conclusion.

    old + new × (1 − old): it grows with each new rule but never goes above 1, and the
    order of the rules does not change the result (Shortliffe and Buchanan, pp. 255-256).
    """
    return previous_cf + new_cf * (1 - previous_cf)


def infer(rules: list[dict], facts: dict, chaining: bool = True, use_cf: bool = True) -> dict:
    """Run forward chaining over `rules` starting from `facts`.

    `rules` is the list returned by loader.load_rules().
    `facts` maps a fact name to {"value": ..., "cf": ...} (input and computed facts).
    `chaining=False` and `use_cf=False` switch reasoning off for the ablation (Q3).
    Returns {"conclusions": {...}, "trace": [...]} exactly as in contract 3, "Output".
    """
    # Working memory: everything known so far. It starts as a copy of the facts, so the
    # caller's dict is never changed. Without certainty factors every fact counts as 1.0.
    memory = {name: {"value": fact["value"], "cf": fact["cf"] if use_cf else 1.0}
              for name, fact in facts.items()}
    allowed_facts = None if chaining else set(facts)

    fired = set()
    conclusions = {}
    trace = []

    while True:
        # Step 2 of contract 3: the first rule, in file order, that can fire.
        rule = next((r for r in rules if rule_can_fire(r, memory, fired, allowed_facts)), None)
        if rule is None:
            break  # no rule can fire any more: reasoning is finished

        # Step 3: certainty of the conclusion.
        matched = [{"fact": c["fact"], "value": memory[c["fact"]]["value"],
                    "cf": memory[c["fact"]]["cf"]} for c in rule["if"]]
        premise_cf = min(m["cf"] for m in matched)          # AND = minimum
        rule_cf = rule["cf"] if use_cf else 1.0
        new_cf = round(premise_cf * rule_cf, 6)              # conclusion of this rule
        conclusion = rule["then"]
        previous_cf = conclusions.get(conclusion, {}).get("cf", 0.0)
        combined_cf = round(combine(previous_cf, new_cf), 6)  # with earlier rules

        # Store the conclusion in working memory, so other rules can use it (chaining).
        memory[conclusion] = {"value": True, "cf": combined_cf}
        rules_so_far = conclusions.get(conclusion, {}).get("rules", [])
        conclusions[conclusion] = {"cf": combined_cf, "rules": rules_so_far + [rule["id"]]}
        fired.add(rule["id"])
        trace.append({
            "step": len(trace) + 1,
            "rule": rule["id"],
            "matched": matched,
            "premise_cf": premise_cf,
            "rule_cf": rule_cf,
            "new_cf": new_cf,
            "previous_cf": previous_cf,
            "combined_cf": combined_cf,
        })

    return {"conclusions": conclusions, "trace": trace}
