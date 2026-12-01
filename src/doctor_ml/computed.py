"""Computed facts: arithmetic on input facts, done in Python before inference.

Owners: Alex and Bernie.
Format: docs/contracts.md, contract 1 (facts of kind "computed", e.g. train_test_gap).
Rule conditions can only compare a fact with a value, so any subtraction or ratio
between facts is calculated here, using the "formula" written in facts.json.

To be written by the team.
"""


def compute_facts(facts: dict) -> dict:
    """Return the facts dict with the computed facts added.

    `facts` maps a fact name to {"value": ..., "cf": ...} (contract 3, "Input").
    Example: if train_score and test_score are known, add train_test_gap.
    A computed fact whose inputs are unknown is simply left out.
    """
    raise NotImplementedError("compute_facts is not written yet (owners: Alex, Bernie)")
