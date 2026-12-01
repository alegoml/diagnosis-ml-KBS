"""Web interface of Doctor ML, made with Streamlit.

Owner: Joel (written by the AI tool at Joel's request, 2026-12-01).
It does the same as the terminal program (cli.py) and reuses its functions, so both
check the answers and explain the results in the same way. Like cli.py, it contains no
diagnostic knowledge.

Run it from the project folder (Streamlit is not a dependency of the project):
    uv run --with streamlit==1.67.0 streamlit run src/doctor_ml/web.py
"""

import streamlit as st

from doctor_ml import cli
from doctor_ml.computed import compute_facts
from doctor_ml.engine import infer
from doctor_ml.loader import KnowledgeBaseError, load_facts, load_rules

UNKNOWN = "I don't know"
YES_NO_OPTIONS = [UNKNOWN, "Yes", "Probably yes", "Probably no", "No"]

# Tabs of the questionnaire. A question that is not here goes to the tab "Other", so a
# new question in facts.json is never lost.
TABS = {
    "Scores": ["train_score", "test_score", "reported_score_origin", "test_set_reused"],
    "Data and metric": ["n_samples", "majority_class_ratio", "main_metric",
                        "minority_class_is_target", "compared_with_different_class_ratio"],
    "Data preparation": ["feature_selection_before_split",
                         "repeated_entities_split_randomly",
                         "preprocessing_before_split", "resampling_before_split"],
}

# The team's accessible colours. The word and the number are always shown too.
CONFIDENCE_COLOURS = {"high": "blue", "moderate": "yellow", "low - worth checking": "orange"}


# --- Questions ----------------------------------------------------------------------

def group_questions(input_facts: list[dict]) -> dict[str, list[dict]]:
    """Return the questions of each tab, without empty tabs."""
    groups = {tab: [fact for fact in input_facts if fact["name"] in names]
              for tab, names in TABS.items()}
    names_in_tabs = {name for names in TABS.values() for name in names}
    groups["Other"] = [fact for fact in input_facts if fact["name"] not in names_in_tabs]
    return {tab: facts for tab, facts in groups.items() if facts}


def show_question(fact: dict):
    """Show one question and return its answer (None, UNKNOWN or "" if there is none)."""
    question, key = fact["question"], fact["name"]
    if fact["type"] == "boolean":
        return st.radio(question, YES_NO_OPTIONS, horizontal=True, key=key)
    if fact["type"] == "choice":
        return st.selectbox(question, fact["choices"], index=None, placeholder=UNKNOWN,
                            format_func=lambda choice: choice.replace("_", " "), key=key)
    # A text box, so cli.py checks the number. st.number_input changes "1,000" to 1.
    return st.text_input(question, placeholder=cli.answer_hint(fact), key=key)


def read_answers(choices: dict, input_facts: list[dict]) -> tuple[dict, list[str]]:
    """Return the facts (contract 3, without unknown facts) and the errors to correct."""
    answers = {}
    errors = []
    for fact in input_facts:
        choice = choices[fact["name"]]
        text = "" if choice in (None, UNKNOWN) else choice
        try:
            answer = cli.parse_answer(text, fact)
        except ValueError as error:
            errors.append(f"**{fact['question']}** {error}")
        else:
            if answer is not None:
                answers[fact["name"]] = answer
    return answers, errors


def show_questionnaire(input_facts: list[dict]) -> dict | None:
    """Show the form. Return the choices when the user asks for the diagnosis."""
    choices = {}
    groups = group_questions(input_facts)
    with st.form("questions"):
        for tab, facts in zip(st.tabs(list(groups)), groups.values()):
            with tab:
                for fact in facts:
                    choices[fact["name"]] = show_question(fact)
        submitted = st.form_submit_button("Get the diagnosis", type="primary",
                                          width="stretch")
    return choices if submitted else None


# --- Results ------------------------------------------------------------------------

def show_diagnosis(name: str, result: dict, facts_by_name: dict, rules_by_id: dict) -> None:
    """Show a card with the confidence, fix, explanation and sources of a diagnosis."""
    fact = facts_by_name[name]
    conclusion = result["conclusions"][name]
    cf = conclusion["cf"]
    words = cli.confidence_in_words(cf)

    with st.container(border=True):
        st.subheader(fact["title"])
        st.badge(f"Confidence: {cf:.2f} ({words})", color=CONFIDENCE_COLOURS[words])
        st.progress(cf)
        st.write(fact["description"])
        st.markdown(f"**How to fix it:** {fact['fix']}")
        with st.expander("How did I conclude this?"):
            steps = cli.find_trace_steps(name, result, rules_by_id)
            for number, step in enumerate(steps, start=1):
                st.code(cli.format_step(number, step, rules_by_id), language=None,
                        wrap_lines=True)
        with st.expander("Sources"):
            for rule_id in conclusion["rules"]:
                source = rules_by_id[rule_id]["source"]
                st.markdown(f"**{rule_id}:** {source['citation']}. "
                            f"[Open the source]({source['link']})")


def show_results(answers: dict, input_facts: list[dict], rules: list[dict],
                 facts_by_name: dict) -> None:
    """Show the warnings, the diagnoses and the questions without an answer."""
    for warning in cli.find_conflicts(answers):
        st.warning(warning)

    try:
        result = infer(rules, compute_facts(answers))
    except NotImplementedError:  # raised while compute_facts() or infer() is not written
        st.info("The diagnosis is not available yet: the reasoning part is not finished.")
        return

    rules_by_id = {rule["id"]: rule for rule in rules}
    diagnoses = cli.find_diagnoses(result, facts_by_name)
    if not diagnoses:
        st.info("No problem was found with the information given.")
    for name in diagnoses:
        show_diagnosis(name, result, facts_by_name, rules_by_id)

    unanswered = [fact for fact in input_facts if fact["name"] not in answers]
    if unanswered:
        with st.expander(f"Questions without an answer: {len(unanswered)}"):
            st.write("Some problems may not have been checked:")
            for fact in unanswered:
                st.markdown(f"- {fact['question']}")


# --- Page ---------------------------------------------------------------------------

def main() -> None:
    """Show the page: the questions on the left and the results on the right."""
    st.set_page_config(page_title="Doctor ML", page_icon="🩺", layout="wide")
    st.title("🩺 Doctor ML")
    st.write("Find common problems in the evaluation of a classification model with two "
             "classes. If you don't know an answer, leave it as it is.")

    try:
        all_facts = load_facts()
        rules = load_rules()
    except KnowledgeBaseError as error:
        st.error(f"The knowledge base has errors, so Doctor ML cannot start.\n\n{error}")
        return

    input_facts = [fact for fact in all_facts if fact["kind"] == "input"]
    facts_by_name = {fact["name"]: fact for fact in all_facts}

    left, right = st.columns(2, gap="large")
    with left:
        st.header("Your model")
        choices = show_questionnaire(input_facts)
    with right:
        st.header("Diagnosis")
        if choices is None:
            st.info("Answer the questions and press **Get the diagnosis**.")
            return
        answers, errors = read_answers(choices, input_facts)
        for error in errors:
            st.error(error)
        if not errors:
            show_results(answers, input_facts, rules, facts_by_name)


if __name__ == "__main__":  # true when Streamlit runs this file
    main()
