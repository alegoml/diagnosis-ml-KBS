"""Computed facts: arithmetic on input facts, done in Python before inference.

Owner: Bernie (docs/sprint-tasks.md, section 4).
Format: docs/contracts.md, contract 1 (facts of kind "computed", e.g. train_test_gap).
Rule conditions can only compare a fact with a value, so any subtraction or ratio
between facts is calculated here, using the "formula" written in facts.json.
"""


def compute_facts(facts: dict) -> dict:
    """Return a new dict with the input facts and any computable facts added.

    `facts` contains input facts as {"value": ..., "cf": ...} (contract 3).
    Missing inputs are left unknown; they are never replaced with zero.
    Each calculation keeps the lowest CF of its inputs and rounds to six decimals.
    The baseline margin is meaningful for accuracy; the rule checks that metric.
    """
    result = facts.copy()

    if "train_score" in facts and "test_score" in facts:
        train = facts["train_score"]
        test = facts["test_score"]
        result["train_test_gap"] = {
            # Rounding keeps 0.90 - 0.80 on the rule's >= 0.10 boundary.
            "value": round(train["value"] - test["value"], 6),
            "cf": min(train["cf"], test["cf"]),
        }

    if "test_score" in facts and "majority_class_ratio" in facts:
        test = facts["test_score"]
        majority = facts["majority_class_ratio"]
        result["accuracy_over_baseline"] = {
            "value": round(test["value"] - majority["value"], 6),
            "cf": min(test["cf"], majority["cf"]),
        }

    return result
