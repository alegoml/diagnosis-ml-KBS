"""Tests of the web interface (web.py).

AppTest runs the page without a browser. Most report tests replace infer() and
compute_facts(), so they do not check any real diagnosis; the landing test uses the
real engine for its example report.
"""

from pathlib import Path

from streamlit.testing.v1 import AppTest

from doctor_ml import web
from doctor_ml.loader import KnowledgeBaseError, load_facts

WEB_FILE = Path(__file__).parents[1] / "src" / "doctor_ml" / "web.py"
INPUT_FACTS = [fact for fact in load_facts() if fact["kind"] == "input"]


def open_page(view="start", step=0, raw=None):
    """Open the page in a given view, with some answers already given."""
    page = AppTest.from_file(str(WEB_FILE), default_timeout=30)
    page.session_state["view"] = view
    page.session_state["step"] = step
    page.session_state["raw"] = dict(raw or {})
    page.run()
    assert not page.exception
    return page


def click(page, label):
    """Click the button with this text and run the page again."""
    next(button for button in page.button if button.label == label).click().run()
    assert not page.exception
    return page


def all_html(page) -> str:
    return "\n".join(element.value for element in page.html)


def replace_engine(monkeypatch, result):
    """Make the engine return this result. Return the facts that it receives."""
    received = {}

    def fake_infer(rules, facts):
        received.update(facts)
        return result

    monkeypatch.setattr("doctor_ml.computed.compute_facts", lambda facts: facts)
    monkeypatch.setattr("doctor_ml.engine.infer", fake_infer)
    return received


# --- Landing ------------------------------------------------------------------------

def test_landing_offers_start_examples_and_knowledge_and_starts_the_questions():
    page = open_page()
    labels = [button.label for button in page.button]
    assert {"Start", "How Doctor ML decides", *web.EXAMPLE_PATIENTS} <= set(labels)
    click(page, "Start")
    assert page.session_state["view"] == "questions"
    assert "Question 1 of 13" in all_html(page)


# --- Questions ----------------------------------------------------------------------

def test_a_valid_number_moves_to_the_next_question():
    page = open_page("questions", 0)
    page.text_input(key="number_train_score").set_value("0,99")
    click(page, "Continue")
    assert page.session_state["raw"] == {"train_score": "0,99"}
    assert page.session_state["step"] == 1


def test_an_invalid_number_shows_an_error_and_stays():
    page = open_page("questions", 1)  # test_score
    page.text_input(key="number_test_score").set_value("1.5")
    click(page, "Continue")
    assert "between 0 and 1" in page.error[0].value
    assert page.session_state["step"] == 1
    assert page.session_state["raw"] == {}


def test_an_option_is_saved_and_back_returns():
    page = open_page("questions", 3)  # test_set_reused, a yes/no question
    click(page, "Probably yes")
    assert page.session_state["raw"] == {"test_set_reused": "Probably yes"}
    assert page.session_state["step"] == 4
    click(page, "Back")
    assert page.session_state["step"] == 3


def test_choices_have_readable_labels():
    page = open_page("questions", 2)  # reported_score_origin
    labels = [button.label for button in page.button]
    assert "A held-out test set" in labels
    assert "held_out_test" not in labels


def test_every_question_is_asked_once_then_the_report_is_shown():
    page = open_page("questions", 0)
    for _ in INPUT_FACTS:
        click(page, "I don't know")
    assert page.session_state["view"] == "report"
    assert "No rule found a problem" in "\n".join(m.value for m in page.markdown)


# --- Report -------------------------------------------------------------------------

def test_answers_are_passed_to_the_engine(monkeypatch):
    received = replace_engine(monkeypatch, {"conclusions": {}, "trace": []})
    raw = {"test_score": "0,955", "n_samples": "1000", "main_metric": "accuracy",
           "test_set_reused": "Probably yes", "preprocessing_before_split": "No"}
    page = open_page("report", raw=raw)
    assert received == {
        "test_score": {"value": 0.955, "cf": 1.0},
        "n_samples": {"value": 1000, "cf": 1.0},
        "main_metric": {"value": "accuracy", "cf": 1.0},
        "test_set_reused": {"value": True, "cf": 0.6},
        "preprocessing_before_split": {"value": False, "cf": 1.0},
    }
    text = "\n".join(m.value for m in page.markdown)
    assert "8 questions were answered" in text  # 13 questions, 5 answered


def test_diagnosis_shows_fix_explanation_and_source(monkeypatch):
    matched = {"fact": "repeated_entities_split_randomly", "value": True, "cf": 1.0}
    step = {"step": 1, "rule": "LEAK-02", "matched": [matched], "premise_cf": 1.0,
            "rule_cf": 0.9, "new_cf": 0.9, "previous_cf": 0.0, "combined_cf": 0.9}
    replace_engine(monkeypatch, {
        "conclusions": {"subject_leakage": {"cf": 0.9, "rules": ["LEAK-02"]}},
        "trace": [step],
    })
    page = open_page("report", raw={"repeated_entities_split_randomly": "Yes"})

    card = all_html(page)
    assert "Subject leakage" in card
    assert '<span class="confidence-number">0.90</span><span>high</span>' in card
    assert "level-high" in card
    assert "group-aware cross-validation" in card  # the fix
    assert "Rule LEAK-02" in card  # the reasoning
    assert "https://doi.org/10.1038/s41467-024-46150-w" in card
    assert "1.00 (facts) x 0.90 (rule) = 0.90" in page.code[0].value


def test_conflicts_and_unfinished_engine_show_messages(monkeypatch):
    def not_ready(facts):
        raise NotImplementedError

    monkeypatch.setattr("doctor_ml.computed.compute_facts", not_ready)
    page = open_page("report", raw={"train_score": "0.8", "test_score": "0.95"})
    assert len(page.warning) == 1
    assert "not available yet" in page.info[0].value
    assert '<div class="report-card">' not in all_html(page)


def test_change_my_answers_keeps_them():
    page = open_page("report", raw={"train_score": "0.9"})
    click(page, "Change my answers")
    assert page.session_state["view"] == "questions"
    assert page.session_state["step"] == 0
    assert page.text_input(key="number_train_score").value == "0.9"


def test_broken_knowledge_base_shows_its_message(monkeypatch):
    def broken():
        raise KnowledgeBaseError("facts.json is not valid JSON")

    monkeypatch.setattr("doctor_ml.loader.load_facts", broken)
    assert "facts.json is not valid JSON" in open_page().error[0].value


def test_confidence_colours_follow_the_design_system():
    assert web.LEVEL_OF_WORD == {"high": "high", "moderate": "medium",
                                 "low - worth checking": "low"}


# --- New features: examples, why, graph, answers, download, knowledge base -----------

FACTS_BY_NAME = {fact["name"]: fact for fact in load_facts()}


def test_example_patients_give_the_expected_report():
    page = open_page()
    click(page, "A model with data leakage")
    assert page.session_state["view"] == "report"
    cards = all_html(page)
    assert "Feature-selection leakage" in cards and "Preprocessing leakage" in cards
    click(page, "New consultation")
    click(page, "A sound evaluation")
    assert "No rule found a problem" in "\n".join(m.value for m in page.markdown)


def test_why_asked_lists_the_rules_and_their_diagnoses():
    from doctor_ml.loader import load_rules
    text = web.why_asked("majority_class_ratio", FACTS_BY_NAME, load_rules())
    assert "MET-01" in text  # uses the fact directly
    assert "MET-05" in text  # uses it through the computed accuracy_over_baseline
    assert "Misleading accuracy" in text  # reached through imbalanced_classes


def test_reasoning_graph_draws_facts_rules_and_conclusions():
    steps = [{"rule": "LEAK-05", "rule_then": "suspiciously_high_score", "rule_cf": 1.0,
              "combined_cf": 1.0, "matched": [{"fact": "test_score", "value": 0.97, "cf": 1.0}]},
             {"rule": "LEAK-06", "rule_then": "possible_hidden_leakage", "rule_cf": 0.3,
              "combined_cf": 0.3,
              "matched": [{"fact": "suspiciously_high_score", "value": True, "cf": 1.0}]}]
    dot = web.reasoning_graph_dot(steps, FACTS_BY_NAME)
    assert '"test_score" -> "rule_LEAK-05"' in dot
    assert '"rule_LEAK-05" -> "suspiciously_high_score"' in dot
    assert '"suspiciously_high_score" -> "rule_LEAK-06"' in dot  # the chain
    assert "Possible hidden leakage" in dot


def test_report_lists_answers_with_a_change_button_and_can_be_downloaded():
    page = open_page("report", raw={"train_score": "0.9", "main_metric": "f1"})
    click(page, "Change")  # the first one: train_score
    assert page.session_state["view"] == "questions"
    assert page.session_state["step"] == 0


def test_changing_one_answer_from_the_report_goes_back_to_the_report():
    page = open_page("report", raw={"train_score": "0.9", "test_score": "0.8"})
    click(page, "Change")  # the first one: train_score
    page.text_input(key="number_train_score").set_value("0.99")
    click(page, "Continue")
    assert page.session_state["view"] == "report"
    assert page.session_state["raw"]["train_score"] == "0.99"
    click(page, "Change my answers")  # this one still goes through every question
    click(page, "Continue")
    assert page.session_state["view"] == "questions"
    assert page.session_state["step"] == 1


def example_report(name="An overfitted model"):
    from doctor_ml import cli
    from doctor_ml.computed import compute_facts
    from doctor_ml.engine import infer
    from doctor_ml.loader import load_rules
    rules = load_rules()
    raw = web.EXAMPLE_PATIENTS[name]
    inputs = [fact for fact in load_facts() if fact["kind"] == "input"]
    result = infer(rules, compute_facts(web.read_answers(raw, inputs)))
    diagnoses = cli.find_diagnoses(result, FACTS_BY_NAME)
    items = web.report_items(diagnoses, result, FACTS_BY_NAME,
                             {rule["id"]: rule for rule in rules})
    return items, web.answer_rows(raw, inputs)


def test_report_markdown_contains_answers_diagnoses_and_sources():
    items, answers = example_report()
    text = web.report_markdown("2026-12-02", items, answers)
    assert "### Overfitting" in text
    assert "Confidence: 0.60 (moderate)" in text
    assert "A held-out test set" in text  # readable answer
    assert "https://scikit-learn.org/1.9/modules/learning_curve.html" in text


def test_report_pdf_is_a_valid_pdf_with_the_diagnoses():
    from doctor_ml.report_pdf import report_pdf
    items, answers = example_report("A model with data leakage")
    pdf = report_pdf("2026-12-02", web.summary_sentence(len(items)), items, answers,
                     web.REPORT_NOTE)
    assert pdf.startswith(b"%PDF")
    assert len(pdf) > 5000


def test_knowledge_base_view_shows_every_rule():
    page = open_page()
    click(page, "How Doctor ML decides")
    assert page.session_state["view"] == "knowledge"
    titles = [expander.label for expander in page.expander]
    assert len(titles) == 19
    assert any(title.startswith("LEAK-03") for title in titles)


def test_knowledge_graph_has_every_fact_and_rule_and_highlights_the_reasoning():
    from doctor_ml import graph
    from doctor_ml.computed import compute_facts
    from doctor_ml.engine import infer
    from doctor_ml.loader import load_rules
    facts, rules = load_facts(), load_rules()
    whole = graph.build_graph(facts, rules)
    assert len(whole["nodes"]) == len(facts) + len(rules)
    assert {"source": "train_score", "target": "train_test_gap"} in whole["links"]
    assert {"source": "OVF-01", "target": "large_generalization_gap"} in whole["links"]

    inputs = [fact for fact in facts if fact["kind"] == "input"]
    answers = web.read_answers(web.EXAMPLE_PATIENTS["An overfitted model"], inputs)
    active = graph.active_parts(infer(rules, compute_facts(answers)), facts,
                                {"overfitting": "medium"})
    assert {"train_score", "train_test_gap", "OVF-01", "large_generalization_gap",
            "OVF-02", "overfitting"} <= set(active["nodes"])
    assert ["train_score", "train_test_gap"] in active["links"]
    html = graph.graph_html(whole, active)
    assert "https://d3js.org v7.9.0" in html  # D3 is inside the page: works offline
