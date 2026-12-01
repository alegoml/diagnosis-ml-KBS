"""Tests of the web interface (web.py).

Streamlit is not a dependency of the project, so `uv run pytest` skips these tests. To
run them:
    uv run --with streamlit==1.67.0 pytest tests/test_web.py

AppTest runs the page without a browser. No test runs the real infer() or
compute_facts(), so these tests do not check any real diagnosis.
"""

from pathlib import Path

import pytest

pytest.importorskip("streamlit")

from streamlit.testing.v1 import AppTest  # noqa: E402 (only if Streamlit is installed)

from doctor_ml import web  # noqa: E402
from doctor_ml.loader import KnowledgeBaseError, load_facts  # noqa: E402

WEB_FILE = Path(__file__).parents[1] / "src" / "doctor_ml" / "web.py"
INPUT_FACTS = [fact for fact in load_facts() if fact["kind"] == "input"]


def open_page():
    page = AppTest.from_file(str(WEB_FILE), default_timeout=30).run()
    assert not page.exception
    return page


def get_diagnosis(page):
    page.button[0].click().run()
    assert not page.exception
    return page


def replace_engine(monkeypatch, result):
    """Make the engine return this result. Return the facts that it receives."""
    received = {}

    def fake_infer(rules, facts):
        received.update(facts)
        return result

    monkeypatch.setattr("doctor_ml.computed.compute_facts", lambda facts: facts)
    monkeypatch.setattr("doctor_ml.engine.infer", fake_infer)
    return received


def test_every_question_is_in_one_tab():
    groups = web.group_questions(INPUT_FACTS)
    names = [fact["name"] for facts in groups.values() for fact in facts]
    assert sorted(names) == sorted(fact["name"] for fact in INPUT_FACTS)
    assert "Other" not in groups


def test_new_question_goes_to_the_other_tab():
    new_fact = {"name": "new_question"}
    assert web.group_questions([new_fact]) == {"Other": [new_fact]}


def test_page_shows_every_question():
    page = open_page()
    labels = [widget.label for widgets in (page.text_input, page.selectbox, page.radio)
              for widget in widgets]
    assert sorted(labels) == sorted(fact["question"] for fact in INPUT_FACTS)


def test_answers_are_passed_to_the_engine(monkeypatch):
    received = replace_engine(monkeypatch, {"conclusions": {}, "trace": []})
    page = open_page()
    page.text_input(key="test_score").set_value("0,955")
    page.text_input(key="n_samples").set_value("1000")
    page.selectbox(key="main_metric").set_value("accuracy")
    page.radio(key="test_set_reused").set_value("Probably yes")
    page.radio(key="preprocessing_before_split").set_value("No")
    get_diagnosis(page)

    assert received == {
        "test_score": {"value": 0.955, "cf": 1.0},
        "n_samples": {"value": 1000, "cf": 1.0},
        "main_metric": {"value": "accuracy", "cf": 1.0},
        "test_set_reused": {"value": True, "cf": 0.6},
        "preprocessing_before_split": {"value": False, "cf": 1.0},
    }
    assert "No problem was found with the information given." in [
        info.value for info in page.info]


def test_zero_is_an_answer(monkeypatch):
    received = replace_engine(monkeypatch, {"conclusions": {}, "trace": []})
    page = open_page()
    page.text_input(key="train_score").set_value("0")
    get_diagnosis(page)
    assert received == {"train_score": {"value": 0, "cf": 1.0}}


def test_invalid_answers_show_errors_and_no_diagnosis(monkeypatch):
    received = replace_engine(monkeypatch, {"conclusions": {}, "trace": []})
    page = open_page()
    page.text_input(key="train_score").set_value("0.9")
    page.text_input(key="test_score").set_value("1.5")
    page.text_input(key="n_samples").set_value("1,000")
    get_diagnosis(page)

    errors = [error.value for error in page.error]
    assert len(errors) == 2
    assert "between 0 and 1" in errors[0]
    assert "only digits" in errors[1]
    assert received == {}
    assert len(page.info) == 0


def test_diagnosis_shows_fix_explanation_and_source(monkeypatch):
    matched = {"fact": "repeated_entities_split_randomly", "value": True, "cf": 1.0}
    step = {"step": 1, "rule": "LEAK-02", "matched": [matched], "premise_cf": 1.0,
            "rule_cf": 0.9, "new_cf": 0.9, "previous_cf": 0.0, "combined_cf": 0.9}
    replace_engine(monkeypatch, {
        "conclusions": {"subject_leakage": {"cf": 0.9, "rules": ["LEAK-02"]}},
        "trace": [step],
    })
    page = get_diagnosis(open_page())

    assert "Subject leakage" in [title.value for title in page.subheader]
    text = "\n".join(element.value for element in page.markdown)
    assert "0.90 (high)" in text
    assert "How to fix it" in text
    assert "https://doi.org/10.1038/s41467-024-46150-w" in text
    assert "1.00 (facts) x 0.90 (rule) = 0.90" in page.code[0].value


def test_conflicts_and_unfinished_engine_show_messages(monkeypatch):
    def not_ready(facts):
        raise NotImplementedError

    monkeypatch.setattr("doctor_ml.computed.compute_facts", not_ready)
    page = open_page()
    page.text_input(key="train_score").set_value("0.8")
    page.text_input(key="test_score").set_value("0.95")
    get_diagnosis(page)

    assert len(page.warning) == 1
    assert "not available yet" in page.info[0].value
    assert len(page.subheader) == 0


def test_broken_knowledge_base_shows_its_message(monkeypatch):
    def broken():
        raise KnowledgeBaseError("facts.json is not valid JSON")

    monkeypatch.setattr("doctor_ml.loader.load_facts", broken)
    assert "facts.json is not valid JSON" in open_page().error[0].value
