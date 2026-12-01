"""Knowledge-base loader: reads facts.json and the rules files, and checks them.

Owner: Alex (drafted by the AI tool at Alex's request, 2026-12-01).
Formats: docs/contracts.md, contract 1 (facts.json) and contract 2 (rules files).

The loader is the guard of the knowledge base: if any file breaks the contracts, it
stops with a KnowledgeBaseError that lists every problem found, so the engine never
reasons with broken knowledge. The checks are the ones in contract 2, "What the loader
checks", plus the certainty-factor table ("Certainty-factor criterion").
"""

import json
from pathlib import Path

# Folder with facts.json and the rules/ folder. pathlib builds the path the right way on
# both macOS and Windows.
KNOWLEDGE_BASE_DIR = Path(__file__).parent / "knowledge_base"

# Rules files, read in this order and joined into one list (contract 2).
RULE_FILES = ["overfitting", "misleading_metrics", "data_leakage"]

FACT_KINDS = {"input", "computed", "intermediate", "diagnosis"}
FACT_TYPES = {"number", "boolean", "choice"}
OPERATORS = {"==", "!=", "<", "<=", ">", ">="}

# Certainty-factor table (contracts.md, "Certainty-factor criterion").
CF_TABLE = {
    ("A", "specific"): 0.9, ("A", "other_causes"): 0.7, ("A", "weak_hint"): 0.4,
    ("B", "specific"): 0.8, ("B", "other_causes"): 0.6, ("B", "weak_hint"): 0.3,
    ("C", "specific"): 0.7, ("C", "other_causes"): 0.5, ("C", "weak_hint"): 0.3,
}
CF_DEFINITION = 1.0

RULE_FIELDS = ["id", "family", "author", "description", "if", "then", "cf", "cf_basis",
               "justification", "source", "design_choices", "examples"]
SOURCE_FIELDS = ["citation", "link", "location", "quote"]


class KnowledgeBaseError(Exception):
    """A knowledge-base file breaks the contracts. The message lists every problem."""


def load_facts(kb_dir: Path = KNOWLEDGE_BASE_DIR) -> list[dict]:
    """Read facts.json, check it against contract 1 and return the list of facts."""
    facts = _read_json_list(kb_dir / "facts.json")
    problems = []
    seen = set()
    for fact in facts:
        name = fact.get("name", "<no name>")
        if name in seen:
            problems.append(f"fact '{name}' is declared twice")
        seen.add(name)
        problems += _check_fact(fact)
    _stop_if(problems, "facts.json")
    return facts


def load_rules(kb_dir: Path = KNOWLEDGE_BASE_DIR) -> list[dict]:
    """Read every rules file, check them against contract 2 and return one list.

    Files are read in the order of RULE_FILES. The facts are loaded (and checked)
    first, because every rule may only use declared facts.
    """
    facts_by_name = {fact["name"]: fact for fact in load_facts(kb_dir)}
    all_rules = []
    problems = []
    seen_ids = set()
    for family in RULE_FILES:
        rules = _read_json_list(kb_dir / "rules" / f"{family}.json")
        for rule in rules:
            rule_id = rule.get("id", "<no id>")
            if rule_id in seen_ids:
                problems.append(f"rule id '{rule_id}' is used twice")
            seen_ids.add(rule_id)
            problems += [f"{rule_id}: {p}" for p in _check_rule(rule, family, facts_by_name)]
        all_rules += rules
    _stop_if(problems, "the rules files")
    return all_rules


# --- Checks -------------------------------------------------------------------------

def _check_fact(fact: dict) -> list[str]:
    """Return the problems of one fact (an empty list if it is correct)."""
    name = fact.get("name", "<no name>")
    problems = []
    for field in ("name", "kind", "type", "description"):
        if field not in fact:
            problems.append(f"fact '{name}' has no '{field}'")
    kind, fact_type = fact.get("kind"), fact.get("type")
    if kind not in FACT_KINDS:
        problems.append(f"fact '{name}' has an unknown kind '{kind}'")
    if fact_type not in FACT_TYPES:
        problems.append(f"fact '{name}' has an unknown type '{fact_type}'")
    if kind in ("intermediate", "diagnosis") and fact_type != "boolean":
        problems.append(f"fact '{name}' is {kind}, so its type must be boolean")
    if kind == "input" and "question" not in fact:
        problems.append(f"input fact '{name}' has no 'question'")
    if kind == "computed" and "formula" not in fact:
        problems.append(f"computed fact '{name}' has no 'formula'")
    if kind == "diagnosis":
        for field in ("title", "fix"):
            if field not in fact:
                problems.append(f"diagnosis '{name}' has no '{field}'")
    if fact_type == "choice" and not fact.get("choices"):
        problems.append(f"choice fact '{name}' has no 'choices'")
    return problems


def _check_rule(rule: dict, family: str, facts_by_name: dict) -> list[str]:
    """Return the problems of one rule (an empty list if it is correct)."""
    problems = [f"missing field '{field}'" for field in RULE_FIELDS if field not in rule]
    if problems:
        return problems  # the other checks need these fields

    if rule["family"] != family:
        problems.append(f"family is '{rule['family']}' but the rule is in {family}.json")

    for condition in rule["if"]:
        problems += _check_condition(condition, facts_by_name)

    conclusion = facts_by_name.get(rule["then"])
    if conclusion is None:
        problems.append(f"concludes '{rule['then']}', which is not in facts.json")
    elif conclusion["kind"] not in ("intermediate", "diagnosis"):
        problems.append(f"concludes '{rule['then']}', which is not intermediate or diagnosis")

    problems += _check_cf(rule["cf"], rule["cf_basis"])

    for field in SOURCE_FIELDS:
        if not rule["source"].get(field):
            problems.append(f"source has no '{field}'")

    for group in ("fires", "does_not_fire"):
        examples = rule["examples"].get(group)
        if not examples:
            problems.append(f"has no '{group}' example")
            continue
        for example in examples:
            for name in example:
                fact = facts_by_name.get(name)
                if fact is None or fact["kind"] != "input":
                    problems.append(f"example uses '{name}', which is not an input fact")
    return problems


def _check_condition(condition: dict, facts_by_name: dict) -> list[str]:
    """Check one condition {"fact", "op", "value"} of a rule."""
    name, op, value = condition.get("fact"), condition.get("op"), condition.get("value")
    fact = facts_by_name.get(name)
    if fact is None:
        return [f"uses fact '{name}', which is not in facts.json"]
    if op not in OPERATORS:
        return [f"uses operator '{op}', which is not allowed"]
    fact_type = fact["type"]
    # bool is a subclass of int in Python, so it must be excluded from numbers.
    if fact_type == "number" and (isinstance(value, bool) or not isinstance(value, (int, float))):
        return [f"compares number fact '{name}' with {value!r}"]
    if fact_type == "boolean" and not isinstance(value, bool):
        return [f"compares boolean fact '{name}' with {value!r}"]
    if fact_type == "choice" and value not in fact["choices"]:
        return [f"compares choice fact '{name}' with {value!r}, which is not one of its choices"]
    return []


def _check_cf(cf, cf_basis: dict) -> list[str]:
    """The rule's cf must be in (0, 1] and equal the table value for its cf_basis."""
    if isinstance(cf, bool) or not isinstance(cf, (int, float)) or not 0 < cf <= 1:
        return [f"cf {cf!r} is not a number in (0, 1]"]
    evidence = cf_basis.get("evidence")
    if evidence == "definition":
        expected = CF_DEFINITION
    else:
        expected = CF_TABLE.get((evidence, cf_basis.get("specificity")))
        if expected is None:
            return [f"cf_basis {cf_basis} is not in the certainty-factor table"]
    if cf != expected:
        return [f"cf is {cf} but the table gives {expected} for {cf_basis}"]
    return []


# --- Helpers ------------------------------------------------------------------------

def _read_json_list(path: Path) -> list[dict]:
    """Read a JSON file that must contain a list."""
    try:
        content = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise KnowledgeBaseError(f"{path.name} not found in {path.parent}") from None
    except json.JSONDecodeError as error:
        raise KnowledgeBaseError(f"{path.name} is not valid JSON: {error}") from None
    if not isinstance(content, list):
        raise KnowledgeBaseError(f"{path.name} must contain a JSON list")
    return content


def _stop_if(problems: list[str], where: str) -> None:
    """Raise one KnowledgeBaseError with every problem found, if there are any."""
    if problems:
        lines = "\n".join(f"  - {p}" for p in problems)
        raise KnowledgeBaseError(f"{len(problems)} problem(s) in {where}:\n{lines}")
