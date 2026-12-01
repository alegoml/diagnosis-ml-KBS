"""Terminal program: the user interface of Doctor ML.

Owner: Joel (drafted by the AI tool at Joel's request, 2026-12-01).
It asks the questions of the "input" facts in facts.json, warns about conflicting
answers, calls the engine and prints each diagnosis with its certainty (CF), fix and
sources, plus the trace ("how did you conclude that?").

This module contains no diagnostic knowledge: the rules are in the JSON files and the
reasoning is in engine.py. Formats: docs/contracts.md.

`uv run doctor-ml` runs main() (see [project.scripts] in pyproject.toml).
"""

import math

from doctor_ml.computed import compute_facts
from doctor_ml.engine import infer
from doctor_ml.loader import KnowledgeBaseError, load_facts, load_rules

# Boolean answers: text -> (value, certainty). Contract 3 allows less certain answers.
BOOLEAN_ANSWERS = {
    "y": (True, 1.0), "yes": (True, 1.0),
    "n": (False, 1.0), "no": (False, 1.0),
    "probably yes": (True, 0.6), "probably no": (False, 0.6),
}

# The contract only has the type "number", but these facts are counts. Asking for digits
# only also avoids reading "1,000" samples as 1.0.
WHOLE_NUMBER_FACTS = {"n_samples"}

# A test score may be a little higher than the training score by chance.
MAX_TEST_ABOVE_TRAIN = 0.05


# --- Reading answers ----------------------------------------------------------------
# Each parse function returns the value, or raises ValueError with a message for the user.

def parse_number(text: str, fact: dict) -> float:
    """Turn the text into a number inside the range of the fact."""
    try:
        if fact["name"] in WHOLE_NUMBER_FACTS:
            if not text.isdecimal():
                raise ValueError
            value = int(text)
        else:
            value = float(text.replace(",", "."))
            if not math.isfinite(value):  # float() also accepts "nan" and "inf"
                raise ValueError
    except ValueError:
        raise ValueError(f"That is not valid. {answer_hint(fact)}") from None

    too_low = "min" in fact and value < fact["min"]
    too_high = "max" in fact and value > fact["max"]
    if too_low or too_high:
        raise ValueError(f"That is out of range. {answer_hint(fact)}")
    return value


def parse_choice(text: str, fact: dict) -> str:
    """Accept the number of an option in the menu or its exact text."""
    choices = fact["choices"]
    if text in choices:
        return text
    for number, choice in enumerate(choices, start=1):
        if text == str(number):
            return choice
    raise ValueError(f"That is not one of the options. {answer_hint(fact)}")


def parse_boolean(text: str, fact: dict) -> tuple[bool, float]:
    """Return the value of a yes/no answer and how certain the user is."""
    answer = text.lower()
    if answer not in BOOLEAN_ANSWERS:
        raise ValueError(f"That is not valid. {answer_hint(fact)}")
    return BOOLEAN_ANSWERS[answer]


def parse_answer(text: str, fact: dict) -> dict | None:
    """Return {"value", "cf"} (contract 3), or None if the answer is "I don't know"."""
    text = text.strip()
    if text in ("", "?"):
        return None
    if fact["type"] == "boolean":
        value, cf = parse_boolean(text, fact)
        return {"value": value, "cf": cf}
    if fact["type"] == "choice":
        return {"value": parse_choice(text, fact), "cf": 1.0}
    return {"value": parse_number(text, fact), "cf": 1.0}


def answer_hint(fact: dict) -> str:
    """Explain which answers a question accepts."""
    if fact["type"] == "boolean":
        return "Answer yes, no, probably yes or probably no."
    if fact["type"] == "choice":
        return f"Type a number from 1 to {len(fact['choices'])}, or the text of the option."
    if fact["name"] in WHOLE_NUMBER_FACTS:
        return (f"Type a whole number, {fact['min']} or more, using only digits "
                "(for example 1000).")
    if "min" in fact and "max" in fact:
        example = (fact["min"] + fact["max"]) / 2
        return (f"Type a number between {fact['min']} and {fact['max']} "
                f"(for example {example}).")
    return "Type a number."


def ask_question(fact: dict) -> dict | None:
    """Ask one question again and again until the answer is valid."""
    print(fact["question"])
    if fact["type"] == "choice":
        for number, choice in enumerate(fact["choices"], start=1):
            print(f"  {number}. {choice}")
    print(f"  {answer_hint(fact)}")
    while True:
        try:
            return parse_answer(input("> "), fact)
        except ValueError as error:
            print(f"  {error}")


def ask_all(input_facts: list[dict]) -> dict:
    """Ask every question, in file order. Unknown facts are left out (contract 3)."""
    answers = {}
    for number, fact in enumerate(input_facts, start=1):
        print(f"\nQuestion {number} of {len(input_facts)}")
        answer = ask_question(fact)
        if answer is not None:
            answers[fact["name"]] = answer
    return answers


# --- Conflicting answers ------------------------------------------------------------
# Each check returns a warning, or None if there is no conflict or a fact is unknown.

def check_test_above_train(facts: dict) -> str | None:
    """A test score much higher than the training score is unusual."""
    if "train_score" not in facts or "test_score" not in facts:
        return None
    difference = facts["test_score"]["value"] - facts["train_score"]["value"]
    # Rounded because 0.90 - 0.85 is 0.050000000000000044 in floating point.
    if round(difference, 6) > MAX_TEST_ABOVE_TRAIN:
        return ("The reported score is much higher than the training score. This is "
                "unusual: check that you did not swap them.")
    return None


def check_training_data_scores(facts: dict) -> str | None:
    """If the reported score comes from the training data, both scores must be equal."""
    if not {"train_score", "test_score", "reported_score_origin"} <= facts.keys():
        return None
    from_training = facts["reported_score_origin"]["value"] == "training_data"
    if from_training and facts["train_score"]["value"] != facts["test_score"]["value"]:
        return ("You said that the reported score comes from the training data, but it "
                "is different from the training score.")
    return None


def find_conflicts(facts: dict) -> list[str]:
    """Return the warnings of every check that found a conflict."""
    warnings = [check_test_above_train(facts), check_training_data_scores(facts)]
    return [warning for warning in warnings if warning is not None]


# --- Diagnosis ----------------------------------------------------------------------

def find_diagnoses(result: dict, facts_by_name: dict) -> list[str]:
    """Return the names of the concluded diagnoses, highest certainty first."""
    conclusions = result["conclusions"]
    names = [name for name in conclusions if facts_by_name[name]["kind"] == "diagnosis"]
    return sorted(names, key=lambda name: conclusions[name]["cf"], reverse=True)


def find_trace_steps(name: str, result: dict, rules_by_id: dict) -> list[dict]:
    """Return the trace steps that led to a conclusion, in the order they fired.

    It goes through the trace backwards: it keeps the steps that concluded the
    diagnosis, then the steps that concluded the facts those steps used, and so on.
    """
    needed = {name}
    steps = []
    for step in reversed(result["trace"]):
        if rules_by_id[step["rule"]]["then"] in needed:
            steps.append(step)
            needed.update(matched["fact"] for matched in step["matched"])
    steps.reverse()
    return steps


# --- Showing results ----------------------------------------------------------------
# The format functions return text and do not print, so they are easy to test.

def confidence_in_words(cf: float) -> str:
    """Translate a certainty factor into words."""
    cf = round(cf, 2)  # the same two decimals the user sees
    if cf >= 0.8:
        return "high"
    if cf >= 0.5:
        return "moderate"
    return "low - worth checking"


def format_value(value) -> str:
    """Show True and False as yes and no."""
    if isinstance(value, bool):
        return "yes" if value else "no"
    return str(value)


def format_diagnosis(number: int, fact: dict, conclusion: dict, rules_by_id: dict) -> str:
    """Return the title, confidence, fix and sources of one diagnosis."""
    cf = conclusion["cf"]
    lines = [
        f"{number}. {fact['title']}",
        f"   Confidence: {cf:.2f} ({confidence_in_words(cf)})",
        f"   What it means: {fact['description']}",
        f"   How to fix it: {fact['fix']}",
    ]
    for rule_id in conclusion["rules"]:
        source = rules_by_id[rule_id]["source"]
        lines.append(f"   Source ({rule_id}): {source['citation']}. {source['link']}")
    return "\n".join(lines)


def format_step(number: int, step: dict, rules_by_id: dict) -> str:
    """Explain one trace step in plain words."""
    lines = [f"  Step {number}. {rules_by_id[step['rule']]['description']} ({step['rule']})"]
    for matched in step["matched"]:
        lines.append(f"    Fact used: {matched['fact']} = {format_value(matched['value'])} "
                     f"(certainty {matched['cf']:.2f})")
    lines.append(f"    Certainty: {step['premise_cf']:.2f} (facts) x "
                 f"{step['rule_cf']:.2f} (rule) = {step['new_cf']:.2f}")
    if step["previous_cf"] > 0:
        previous, new = step["previous_cf"], step["new_cf"]
        lines.append(f"    Combined with the previous certainty: {previous:.2f} + {new:.2f} "
                     f"x (1 - {previous:.2f}) = {step['combined_cf']:.2f}")
    return "\n".join(lines)


def show_results(diagnoses: list[str], result: dict, facts_by_name: dict,
                 rules_by_id: dict) -> None:
    """Print every diagnosis, or say that no problem was found."""
    print("\n=== Results ===")
    if not diagnoses:
        print("\nNo problem was found with the information given.")
    for number, name in enumerate(diagnoses, start=1):
        conclusion = result["conclusions"][name]
        print()
        print(format_diagnosis(number, facts_by_name[name], conclusion, rules_by_id))


def show_unanswered(input_facts: list[dict], answers: dict) -> None:
    """List the questions answered "I don't know": their rules could not be used."""
    unanswered = [fact for fact in input_facts if fact["name"] not in answers]
    if unanswered:
        print("\nYou did not answer these questions, so some problems may not have been "
              "checked:")
        for fact in unanswered:
            print(f"  - {fact['question']}")


def offer_explanations(diagnoses: list[str], result: dict, facts_by_name: dict,
                       rules_by_id: dict) -> None:
    """Answer "how did you conclude this?" until the user presses Enter."""
    while diagnoses:
        print("\nHow did I conclude this? Type the number of a diagnosis, "
              "or press Enter to finish.")
        text = input("> ").strip()
        if text == "":
            return
        valid_numbers = [str(number) for number in range(1, len(diagnoses) + 1)]
        if text not in valid_numbers:
            print(f"  Type a number from 1 to {len(diagnoses)}, or press Enter.")
            continue
        name = diagnoses[int(text) - 1]
        print(f"\n{facts_by_name[name]['title']}:")
        steps = find_trace_steps(name, result, rules_by_id)
        for number, step in enumerate(steps, start=1):
            print(format_step(number, step, rules_by_id))


# --- Program ------------------------------------------------------------------------

def run_consultation() -> None:
    """Run a full consultation: questions, warnings, diagnosis and explanations."""
    # Load everything first, so a broken knowledge base stops before the questions.
    all_facts = load_facts()
    rules = load_rules()
    facts_by_name = {fact["name"]: fact for fact in all_facts}
    rules_by_id = {rule["id"]: rule for rule in rules}
    input_facts = [fact for fact in all_facts if fact["kind"] == "input"]

    print("=== Doctor ML ===")
    print("I look for common problems in the evaluation of a machine-learning model.")
    print(f"I will ask you {len(input_facts)} questions about a classification model "
          "with two classes.")
    print("If you don't know an answer, press Enter or type ?. Press Ctrl+C to exit.")

    answers = ask_all(input_facts)
    for warning in find_conflicts(answers):
        print(f"\nWarning: {warning}")

    result = infer(rules, compute_facts(answers))
    diagnoses = find_diagnoses(result, facts_by_name)
    show_results(diagnoses, result, facts_by_name, rules_by_id)
    show_unanswered(input_facts, answers)
    offer_explanations(diagnoses, result, facts_by_name, rules_by_id)
    print("\nGoodbye!")


def main() -> None:
    """Entry point: run the consultation and never show a Python traceback for an
    interrupted program, a broken knowledge base or an unfinished engine."""
    try:
        run_consultation()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
    except KnowledgeBaseError as error:
        print(f"The knowledge base has errors, so Doctor ML cannot start.\n{error}")
    except NotImplementedError:  # raised while compute_facts() or infer() is not written
        print("\nThe diagnosis is not available yet: the reasoning part is not finished.")
