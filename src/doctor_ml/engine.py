"""Inference engine: forward chaining with certainty factors.

Owner: Alex.
Input and output: docs/contracts.md, contract 3 (including "How the engine reasons"
and the certainty formulas). The engine contains no domain knowledge and knows nothing
about the terminal program.

To be written by the team.
"""


def infer(rules: list[dict], facts: dict) -> dict:
    """Run forward chaining over `rules` starting from `facts`.

    `rules` is the list returned by loader.load_rules().
    `facts` maps a fact name to {"value": ..., "cf": ...} (input and computed facts).
    Returns {"conclusions": {...}, "trace": [...]} exactly as in contract 3, "Output".
    """
    raise NotImplementedError("infer is not written yet (owner: Alex)")
