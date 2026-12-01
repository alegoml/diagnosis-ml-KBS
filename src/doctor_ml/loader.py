"""Knowledge-base loader: reads facts.json and the rules files.

Owner: Alex.
Formats: docs/contracts.md, contract 1 (facts.json) and contract 2 (rules files).
The checks the loader must do are listed in contract 2, "What the loader checks".

To be written by the team. The stubs below only show what each function must return.
"""

from pathlib import Path

# Folder with facts.json and the rules/ folder. pathlib builds the path the right way on
# both macOS and Windows.
KNOWLEDGE_BASE_DIR = Path(__file__).parent / "knowledge_base"


def load_facts() -> list[dict]:
    """Read knowledge_base/facts.json and return the list of declared facts.

    Stops with a clear error if the file breaks contract 1 (for example, two facts with
    the same name).
    """
    raise NotImplementedError("load_facts is not written yet (owner: Alex)")


def load_rules() -> list[dict]:
    """Read the rules files and return all rules joined into one list.

    Files are read in this order: rules/overfitting.json, rules/misleading_metrics.json,
    rules/data_leakage.json. Stops with a clear error if a rule breaks contract 2
    (see "What the loader checks").
    """
    raise NotImplementedError("load_rules is not written yet (owner: Alex)")
