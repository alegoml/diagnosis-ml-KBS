"""Tests of the terminal program (cli.py).

They use small invented facts and rules. pytest's monkeypatch replaces input() with
prepared answers, and capsys reads what the program prints. No test runs the real
infer() or compute_facts(), so these tests do not check any real diagnosis.
"""

import pytest

from doctor_ml import cli
from doctor_ml.loader import KnowledgeBaseError, load_facts

SCORE = {"name": "test_score", "kind": "input", "type": "number", "question": "Score?",
         "min": 0, "max": 1}
SAMPLES = {"name": "n_samples", "kind": "input", "type": "number", "question": "Samples?",
           "min": 1}
METRIC = {"name": "main_metric", "kind": "input", "type": "choice", "question": "Metric?",
          "choices": ["accuracy", "f1"]}
REUSED = {"name": "test_set_reused", "kind": "input", "type": "boolean",
          "question": "Reused?"}

FACTS_BY_NAME = {
    "middle": {"kind": "intermediate"},
    "weak": {"kind": "diagnosis", "title": "Weak problem", "description": "Weak.",
             "fix": "Fix weak."},
    "strong": {"kind": "diagnosis", "title": "Strong problem", "description": "Strong.",
               "fix": "Fix strong."},
}


def make_rule(rule_id, conclusion):
    return {"id": rule_id, "then": conclusion, "description": f"Description of {rule_id}.",
            "source": {"citation": f"Paper {rule_id}", "link": f"https://example.org/{rule_id}"}}


RULES_BY_ID = {
    "R1": make_rule("R1", "middle"),
    "R2": make_rule("R2", "weak"),
    "R3": make_rule("R3", "strong"),
}


def make_step(rule_id, fact, **changes):
    step = {"step": 1, "rule": rule_id, "matched": [{"fact": fact, "value": True, "cf": 1.0}],
            "premise_cf": 1.0, "rule_cf": 0.8, "new_cf": 0.8, "previous_cf": 0.0,
            "combined_cf": 0.8}
    step.update(changes)
    return step


# R1 concludes "middle", which R3 uses. R2 has nothing to do with them.
RESULT = {
    "conclusions": {
        "middle": {"cf": 1.0, "rules": ["R1"]},
        "weak": {"cf": 0.3, "rules": ["R2"]},
        "strong": {"cf": 0.9, "rules": ["R3"]},
    },
    "trace": [make_step("R1", "a"), make_step("R2", "b"), make_step("R3", "middle")],
}


def type_answers(monkeypatch, answers):
    """Make input() return these answers, one by one."""
    remaining = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(remaining))


def known(**values):
    """Build a facts dict where every answer is certain."""
    return {name: {"value": value, "cf": 1.0} for name, value in values.items()}


# --- Reading answers ----------------------------------------------------------------

@pytest.mark.parametrize("text, value", [
    ("0.85", 0.85), ("0,85", 0.85), (" 0.85 ", 0.85), ("0", 0), ("1", 1),
])
def test_valid_numbers(text, value):
    assert cli.parse_answer(text, SCORE) == {"value": value, "cf": 1.0}


@pytest.mark.parametrize("text", ["hello", "-0.1", "1.1", "85", "nan", "inf", "0.8.5"])
def test_invalid_numbers_say_what_is_allowed(text):
    with pytest.raises(ValueError, match="between 0 and 1"):
        cli.parse_answer(text, SCORE)


def test_whole_number_is_accepted():
    assert cli.parse_answer("1000", SAMPLES) == {"value": 1000, "cf": 1.0}


@pytest.mark.parametrize("text", ["1,000", "1.000", "10.5", "0", "-5", "nan", "²"])
def test_invalid_whole_numbers(text):
    with pytest.raises(ValueError, match="whole number, 1 or more"):
        cli.parse_answer(text, SAMPLES)


@pytest.mark.parametrize("text", ["2", "f1"])
def test_choice_accepts_number_or_text(text):
    assert cli.parse_answer(text, METRIC) == {"value": "f1", "cf": 1.0}


@pytest.mark.parametrize("text", ["0", "3", "-1", "recall"])
def test_invalid_choices(text):
    with pytest.raises(ValueError, match="from 1 to 2"):
        cli.parse_answer(text, METRIC)


@pytest.mark.parametrize("text, value, cf", [
    ("y", True, 1.0), ("YES", True, 1.0), ("n", False, 1.0), ("no", False, 1.0),
    ("probably yes", True, 0.6), ("Probably no", False, 0.6),
])
def test_boolean_answers_and_their_certainty(text, value, cf):
    assert cli.parse_answer(text, REUSED) == {"value": value, "cf": cf}


def test_invalid_boolean():
    with pytest.raises(ValueError, match="yes, no"):
        cli.parse_answer("maybe", REUSED)


@pytest.mark.parametrize("fact", [SCORE, SAMPLES, METRIC, REUSED])
@pytest.mark.parametrize("text", ["", "   ", "?"])
def test_unknown_answer_is_none(text, fact):
    assert cli.parse_answer(text, fact) is None


def test_question_is_asked_again_after_an_invalid_answer(monkeypatch, capsys):
    type_answers(monkeypatch, ["hello", "2", "0.9"])
    assert cli.ask_question(SCORE) == {"value": 0.9, "cf": 1.0}
    output = capsys.readouterr().out
    assert "not valid" in output
    assert "out of range" in output


def test_unknown_facts_are_left_out(monkeypatch):
    type_answers(monkeypatch, ["0.9", "?", "accuracy"])
    assert cli.ask_all([SCORE, SAMPLES, METRIC]) == known(test_score=0.9,
                                                         main_metric="accuracy")


# --- Conflicting answers ------------------------------------------------------------

@pytest.mark.parametrize("train, test, conflict", [
    (0.80, 0.90, True),
    (0.85, 0.90, False),  # exactly 0.05, where floating point is not exact
    (0.90, 0.80, False),
])
def test_test_score_above_train_score(train, test, conflict):
    warning = cli.check_test_above_train(known(train_score=train, test_score=test))
    assert (warning is not None) == conflict


@pytest.mark.parametrize("origin, test, conflict", [
    ("training_data", 0.8, True),
    ("training_data", 0.9, False),
    ("held_out_test", 0.8, False),
])
def test_score_from_training_data_must_match(origin, test, conflict):
    facts = known(train_score=0.9, test_score=test, reported_score_origin=origin)
    assert (cli.check_training_data_scores(facts) is not None) == conflict


def test_no_conflict_when_facts_are_unknown():
    assert cli.find_conflicts({}) == []
    assert cli.find_conflicts(known(train_score=0.5)) == []
    assert cli.find_conflicts(known(reported_score_origin="training_data")) == []


def test_all_conflicts_are_reported():
    facts = known(train_score=0.5, test_score=0.9, reported_score_origin="training_data")
    assert len(cli.find_conflicts(facts)) == 2


# --- Results ------------------------------------------------------------------------

@pytest.mark.parametrize("cf, words", [
    (1.0, "high"), (0.8, "high"), (0.79, "moderate"), (0.5, "moderate"),
    (0.49, "low - worth checking"),
])
def test_confidence_in_words(cf, words):
    assert cli.confidence_in_words(cf) == words


def test_only_diagnoses_are_shown_highest_certainty_first():
    assert cli.find_diagnoses(RESULT, FACTS_BY_NAME) == ["strong", "weak"]


def test_diagnosis_shows_confidence_fix_and_every_source():
    conclusion = {"cf": 0.9, "rules": ["R2", "R3"]}
    text = cli.format_diagnosis(1, FACTS_BY_NAME["strong"], conclusion, RULES_BY_ID)
    for expected in ["1. Strong problem", "0.90 (high)", "Fix strong.", "Paper R2",
                     "https://example.org/R2", "Paper R3", "https://example.org/R3"]:
        assert expected in text


def test_explanation_includes_the_chain_but_not_other_rules():
    steps = cli.find_trace_steps("strong", RESULT, RULES_BY_ID)
    assert [step["rule"] for step in steps] == ["R1", "R3"]


def test_step_is_explained_in_plain_words():
    text = cli.format_step(1, make_step("R3", "middle"), RULES_BY_ID)
    assert "Description of R3." in text
    assert "middle = yes (certainty 1.00)" in text
    assert "1.00 (facts) x 0.80 (rule) = 0.80" in text
    assert "Combined" not in text


def test_step_shows_the_combination_with_a_previous_value():
    step = make_step("R3", "middle", new_cf=0.5, previous_cf=0.48, combined_cf=0.74)
    text = cli.format_step(1, step, RULES_BY_ID)
    assert "0.48 + 0.50 x (1 - 0.48) = 0.74" in text


def test_explanation_menu_rejects_invalid_numbers(monkeypatch, capsys):
    type_answers(monkeypatch, ["0", "9", "hello", "1", ""])
    cli.offer_explanations(["strong"], RESULT, FACTS_BY_NAME, RULES_BY_ID)
    output = capsys.readouterr().out
    assert output.count("Type a number from 1 to 1") == 3
    assert "Description of R3." in output


# --- Full program -------------------------------------------------------------------

def test_consultation_passes_the_answers_to_the_engine(monkeypatch, capsys):
    received = {}

    def fake_compute_facts(facts):
        return {**facts, "added": {"value": 1, "cf": 1.0}}

    def fake_infer(rules, facts):
        received.update(facts)
        return {"conclusions": {}, "trace": []}

    monkeypatch.setattr(cli, "compute_facts", fake_compute_facts)
    monkeypatch.setattr(cli, "infer", fake_infer)
    questions = [fact for fact in load_facts() if fact["kind"] == "input"]
    type_answers(monkeypatch, ["0.9"] + ["?"] * (len(questions) - 1))

    cli.main()

    assert received == {questions[0]["name"]: {"value": 0.9, "cf": 1.0},
                        "added": {"value": 1, "cf": 1.0}}
    output = capsys.readouterr().out
    assert "No problem was found with the information given." in output
    for question in questions[1:]:
        assert f"  - {question['question']}" in output
    assert f"  - {questions[0]['question']}" not in output


def test_unfinished_engine_shows_a_message_and_no_results(monkeypatch, capsys):
    def not_ready(*args):
        raise NotImplementedError

    monkeypatch.setattr(cli, "compute_facts", not_ready)
    monkeypatch.setattr("builtins.input", lambda prompt="": "")
    cli.main()
    output = capsys.readouterr().out
    assert "The diagnosis is not available yet" in output
    assert "=== Results ===" not in output


@pytest.mark.parametrize("error", [KeyboardInterrupt, EOFError])
def test_leaving_the_program_shows_a_goodbye(monkeypatch, capsys, error):
    def leave(prompt=""):
        raise error

    monkeypatch.setattr("builtins.input", leave)
    cli.main()
    assert "Goodbye!" in capsys.readouterr().out


def test_broken_knowledge_base_shows_its_message(monkeypatch, capsys):
    def broken():
        raise KnowledgeBaseError("facts.json is not valid JSON")

    monkeypatch.setattr(cli, "load_facts", broken)
    cli.main()
    assert "facts.json is not valid JSON" in capsys.readouterr().out
