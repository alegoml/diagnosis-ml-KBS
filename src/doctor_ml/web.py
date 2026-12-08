"""Web interface of Doctor ML, made with Streamlit.

Owner: Joel (written by the AI tool at Joel's request, 2026-12-01; redesigned on
2026-12-02 by the AI tool at Alex's request, following the team's design system).
It does the same as the terminal program (cli.py) and reuses its functions, so both
check the answers and explain the results in the same way. Like cli.py, it contains no
diagnostic knowledge: everything it explains is read from the knowledge base.

The page has four views, chosen by st.session_state["view"]:
- "start": a short landing page, an example report and example patients;
- "questions": one question at a time, like a real consultation;
- "report": the diagnoses, each in a report card with its reasoning graph;
- "knowledge": every rule of the knowledge base with its source.
The look comes from .streamlit/config.toml and web.css.

Run it from the project folder:
    uv run streamlit run src/doctor_ml/web.py
"""

import html
from datetime import date
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from doctor_ml import cli
from doctor_ml.computed import compute_facts
from doctor_ml.engine import infer
from doctor_ml.graph import active_parts, build_graph, graph_html
from doctor_ml.loader import KnowledgeBaseError, load_facts, load_rules
from doctor_ml.report_pdf import report_pdf
from doctor_ml.words import (CHOICE_LABELS, certainty_in_words, condition_in_words,
                              fact_label, value_label)

STYLESHEET = Path(__file__).with_name("web.css")

YES_NO_OPTIONS = ["Yes", "Probably yes", "Probably no", "No"]

# A short explanation under the questions that use technical words.
QUESTION_HELP = {
    "reported_score_origin": "Nested cross-validation chooses the settings inside each "
                             "fold, so the same data is never used both to choose and to "
                             "score the model.",
    "test_set_reused": "For example, trying several models and keeping the one that did "
                       "best on the test set.",
    "majority_class_ratio": "For example 0.9 if 90% of the samples are of one class.",
    "compared_with_different_class_ratio": "For example, comparing your F1 score with a "
                                           "paper whose data had another balance of classes.",
    "feature_selection_before_split": "For example, SelectKBest fitted on the whole "
                                      "dataset, and only then train_test_split.",
    "repeated_entities_split_randomly": "For example, several scans of the same patient, "
                                        "some in training and some in test.",
    "preprocessing_before_split": "For example, StandardScaler().fit(X) on all the data "
                                  "before train_test_split. Fitting it on the training "
                                  "data only (or in a Pipeline) is fine.",
    "resampling_before_split": "For example, SMOTE applied to the whole dataset before "
                               "splitting.",
}

# Confidence level of each word of cli.confidence_in_words, as a CSS class of web.css
# (design system: blue = low, amber = medium, dark orange = high). The word and the
# number are always shown too, so the colour is never the only cue.
LEVEL_OF_WORD = {"high": "high", "moderate": "medium", "low - worth checking": "low"}

# The example report of the landing page is computed live by the engine from these
# answers (like evaluation patient OVF-P01).
EXAMPLE_ANSWERS = {"train_score": 0.98, "test_score": 0.75, "n_samples": 4000,
                   "reported_score_origin": "held_out_test"}

# Example patients for the demo: answers as a user would give them.
EXAMPLE_PATIENTS = {
    "An overfitted model": {
        "train_score": "0.99", "test_score": "0.78", "reported_score_origin": "held_out_test",
        "test_set_reused": "No", "n_samples": "5000", "majority_class_ratio": "0.55",
        "main_metric": "accuracy"},
    "A model with data leakage": {
        "train_score": "0.97", "test_score": "0.96", "reported_score_origin": "held_out_test",
        "test_set_reused": "No", "n_samples": "2000", "majority_class_ratio": "0.6",
        "main_metric": "roc_auc", "feature_selection_before_split": "Yes",
        "repeated_entities_split_randomly": "No", "preprocessing_before_split": "Yes",
        "resampling_before_split": "No"},
    "Accuracy on imbalanced classes": {
        "train_score": "0.93", "test_score": "0.92", "reported_score_origin": "held_out_test",
        "test_set_reused": "No", "n_samples": "10000", "majority_class_ratio": "0.91",
        "main_metric": "accuracy"},
    "A sound evaluation": {
        "train_score": "0.86", "test_score": "0.84", "reported_score_origin": "held_out_test",
        "test_set_reused": "No", "n_samples": "3000", "majority_class_ratio": "0.6",
        "main_metric": "balanced_accuracy", "minority_class_is_target": "No",
        "compared_with_different_class_ratio": "No",
        "feature_selection_before_split": "No", "repeated_entities_split_randomly": "No",
        "preprocessing_before_split": "No", "resampling_before_split": "No"},
}

FAMILY_NAMES = {"overfitting": "Overfitting and evaluation",
                "misleading_metrics": "Misleading metrics",
                "data_leakage": "Data leakage"}


# --- "Why are you asking this?" -----------------------------------------------------

def rules_using(name: str, facts_by_name: dict, rules: list[dict]) -> list[dict]:
    """Rules with a condition on this fact, or on a computed fact made from it."""
    used = {name} | {fact["name"] for fact in facts_by_name.values()
                     if fact["kind"] == "computed" and name in fact.get("formula", "")}
    return [rule for rule in rules
            if any(condition["fact"] in used for condition in rule["if"])]


def reachable_diagnoses(rule: dict, facts_by_name: dict, rules: list[dict],
                        seen=None) -> list[str]:
    """The diagnoses a rule can lead to, directly or through intermediate facts."""
    seen = set() if seen is None else seen
    if rule["id"] in seen:
        return []
    seen.add(rule["id"])
    conclusion = facts_by_name[rule["then"]]
    if conclusion["kind"] == "diagnosis":
        return [conclusion["name"]]
    found = []
    for next_rule in rules_using(conclusion["name"], facts_by_name, rules):
        for name in reachable_diagnoses(next_rule, facts_by_name, rules, seen):
            if name not in found:
                found.append(name)
    return found


def why_asked(name: str, facts_by_name: dict, rules: list[dict]) -> str:
    """Explain, in Markdown, which rules use an answer and what they can conclude."""
    lines = ["Your answer is used by these rules:"]
    for rule in rules_using(name, facts_by_name, rules):
        titles = [facts_by_name[d]["title"]
                  for d in reachable_diagnoses(rule, facts_by_name, rules)]
        lines.append(f"- **{rule['id']}**: {rule['description']} "
                     f"*Can lead to: {', '.join(titles)}.*")
    return "\n".join(lines)


# --- State --------------------------------------------------------------------------
# The raw answers are kept in st.session_state["raw"]: question name -> the text or
# option the user gave. A question that is not there was answered "I don't know".

def go_to(view: str, step: int = 0) -> None:
    """Switch to a view (start, questions, report or knowledge) and clear old messages."""
    st.session_state["view"] = view
    st.session_state["step"] = step
    st.session_state.pop("error", None)
    st.session_state.pop("back_to_report", None)


def change_one_answer(step: int) -> None:
    """Open one question from the report; after answering it, go back to the report."""
    go_to("questions", step)
    st.session_state["back_to_report"] = True


def start_again() -> None:
    """Forget every answer and go back to the start page."""
    st.session_state["raw"] = {}
    go_to("start")


def load_example(name: str) -> None:
    """Load the answers of an example patient and open its report."""
    st.session_state["raw"] = dict(EXAMPLE_PATIENTS[name])
    go_to("report")


def save_and_continue(name: str, raw, total: int) -> None:
    """Store one answer (None = "I don't know") and move to the next question."""
    if raw is None:
        st.session_state["raw"].pop(name, None)
    else:
        st.session_state["raw"][name] = raw
    st.session_state.pop("error", None)
    next_step = st.session_state["step"] + 1
    if st.session_state.get("back_to_report"):
        go_to("report")  # only one answer was being changed
    elif next_step < total:
        st.session_state["step"] = next_step
    else:
        go_to("report")


def submit_number(fact: dict, total: int) -> None:
    """Check a typed number with the terminal's rules before moving on."""
    text = st.session_state.get(f"number_{fact['name']}", "")
    if not text.strip():
        save_and_continue(fact["name"], None, total)
        return
    try:
        cli.parse_answer(text, fact)
    except ValueError as error:
        st.session_state["error"] = str(error)
        return
    save_and_continue(fact["name"], text.strip(), total)


def go_back() -> None:
    """Go to the previous question."""
    st.session_state.pop("error", None)
    st.session_state["step"] = max(0, st.session_state["step"] - 1)


def read_answers(raw: dict, input_facts: list[dict]) -> dict:
    """Turn the stored answers into facts for the engine, leaving unknown facts out."""
    answers = {}
    for fact in input_facts:
        if fact["name"] in raw:
            answers[fact["name"]] = cli.parse_answer(raw[fact["name"]], fact)
    return answers


# --- Questions ----------------------------------------------------------------------

def show_question(fact: dict, step: int, total: int, facts_by_name: dict,
                  rules: list[dict]) -> None:
    """Show one question, its answers as buttons (or a box for numbers) and Back."""
    name = fact["name"]
    chosen = st.session_state["raw"].get(name)
    st.html(f'<div class="progress-row"><span>Question {step + 1} of {total}</span>'
            f'<div class="progress" aria-hidden="true"><div class="progress-fill" '
            f'style="width: {(step + 1) / total * 100:.0f}%"></div></div></div>'
            f'<p class="question">{html.escape(fact["question"])}</p>')
    if name in QUESTION_HELP:
        st.html(f'<p class="question-help">{html.escape(QUESTION_HELP[name])}</p>')

    if fact["type"] == "number":
        key = f"number_{name}"
        if key not in st.session_state:
            st.session_state[key] = chosen or ""
        with st.form(f"form_{name}", border=False):
            st.text_input("Your answer", key=key, placeholder=cli.answer_hint(fact),
                          label_visibility="collapsed")
            if "error" in st.session_state:
                st.error(st.session_state["error"])
            st.form_submit_button("Continue", type="primary", on_click=submit_number,
                                  args=(fact, total))
        unknown_shortcut = None  # digits are typed in the box, so no digit shortcuts
    else:
        options = YES_NO_OPTIONS if fact["type"] == "boolean" else fact["choices"]
        for number, option in enumerate(options, start=1):
            st.button(CHOICE_LABELS.get(option, option), key=f"option_{name}_{option}",
                      type="primary" if option == chosen else "secondary", width="stretch",
                      shortcut=str(number) if number <= 9 else None,
                      on_click=save_and_continue, args=(name, option, total))
        unknown_shortcut = "0"

    left, middle, right = st.columns([1, 2, 1], vertical_alignment="center")
    with left:
        if step > 0:
            st.button("Back", type="tertiary", on_click=go_back, key="back")
    with middle:
        with st.container(horizontal_alignment="center"):
            with st.popover("Why am I asked this?", type="tertiary"):
                st.markdown(why_asked(name, facts_by_name, rules))
    with right:
        with st.container(horizontal_alignment="right"):
            st.button("I don't know", type="tertiary", key=f"unknown_{name}",
                      shortcut=unknown_shortcut,
                      on_click=save_and_continue, args=(name, None, total))


# --- Report -------------------------------------------------------------------------

def report_row(label: str, value_html: str) -> str:
    """One row of the report card: a label on the left, its value on the right."""
    return (f'<div class="report-row"><div class="report-label">{label}</div>'
            f"<div>{value_html}</div></div>")


def reasoning_words(steps: list) -> str:
    """The rules that led to a diagnosis, in order, e.g. "Rules OVF-01, then OVF-02"."""
    rule_ids = [step["rule"] for step in steps]
    if len(rule_ids) > 1:
        return "Rules " + ", then ".join(rule_ids)
    return "Rule " + "".join(rule_ids)


def report_card_html(fact: dict, conclusion: dict, steps: list, rules_by_id: dict) -> str:
    """Return the HTML of a report card: diagnosis, confidence, fix, reasoning, source.

    Every text from the knowledge base goes through html.escape, so it is shown as
    text and never read as HTML.
    """
    cf = conclusion["cf"]
    word = cli.confidence_in_words(cf)
    level = LEVEL_OF_WORD[word]
    confidence = (f'<div class="confidence level-{level}">'
                  f'<div class="bar" aria-hidden="true">'
                  f'<div class="bar-fill" style="width: {cf * 100:.0f}%"></div></div>'
                  f'<span class="confidence-number">{cf:.2f}</span><span>{word}</span></div>')
    sources = "<br>".join(
        f'{html.escape(rules_by_id[rule_id]["source"]["citation"])}. '
        f'<a href="{html.escape(rules_by_id[rule_id]["source"]["link"])}" target="_blank">'
        f"Read the source</a>"
        for rule_id in conclusion["rules"])
    fix = html.escape(fact["fix"])
    rows = [report_row("Confidence", confidence),
            report_row("How to fix it", f'<p class="report-text">{fix}</p>'),
            report_row("Reasoning",
                       f'<p class="report-text">{html.escape(reasoning_words(steps))}</p>'),
            report_row("Source", f'<p class="report-source">{sources}</p>')]
    return (f'<div class="report-card"><p class="report-title">{html.escape(fact["title"])}</p>'
            f'<p class="report-description">{html.escape(fact["description"])}</p>'
            f'{"".join(rows)}</div>')


def dot_text(text: str) -> str:
    """Escape backslashes and quotes so a text can go inside a Graphviz label."""
    return text.replace("\\", "\\\\").replace('"', '\\"')


def reasoning_graph_dot(steps: list, facts_by_name: dict) -> str:
    """A Graphviz drawing of the reasoning: facts -> rules -> conclusions."""
    lines = ['digraph {', 'rankdir=LR; bgcolor="transparent"; nodesep=0.25; ranksep=0.45;',
             'node [shape=box, style="rounded,filled", fontname="IBM Plex Sans", '
             'fontsize=13, color="#d5dedb", fillcolor="#ffffff", fontcolor="#122120", '
             'margin="0.15,0.07"];',
             'edge [color="#4d5f5c", arrowsize=0.6];']
    concluded = {step["rule"]: facts_by_name[step["rule_then"]] for step in steps}
    for step in steps:
        rule_node = f'rule_{step["rule"]}'
        lines.append(f'"{rule_node}" [label="{step["rule"]}\\nCF {step["rule_cf"]:.2f}", '
                     'fillcolor="#d8eeeb", color="#0b6b66"];')
        for matched in step["matched"]:
            fact = facts_by_name[matched["fact"]]
            if fact["kind"] in ("input", "computed"):
                label = f'{fact_label(fact)} = {value_label(matched["value"])}'
                lines.append(f'"{fact["name"]}" [label="{dot_text(label)}"];')
            lines.append(f'"{fact["name"]}" -> "{rule_node}";')
        conclusion = concluded[step["rule"]]
        style = ('fillcolor="#0b6b66", fontcolor="#ffffff", color="#0b6b66"'
                 if conclusion["kind"] == "diagnosis" else 'fillcolor="#f6f8f7"')
        label = f'{dot_text(fact_label(conclusion))}\\n{step["combined_cf"]:.2f}'
        lines.append(f'"{conclusion["name"]}" [label="{label}", {style}];')
        lines.append(f'"{rule_node}" -> "{conclusion["name"]}";')
    lines.append("}")
    return "\n".join(lines)


def show_diagnosis(name: str, result: dict, facts_by_name: dict, rules_by_id: dict) -> None:
    """Show the report card of a diagnosis and, under it, how it was concluded."""
    steps = cli.find_trace_steps(name, result, rules_by_id)
    st.html(report_card_html(facts_by_name[name], result["conclusions"][name], steps,
                             rules_by_id))
    with st.expander("How did I conclude this?"):
        graph_steps = [dict(step, rule_then=rules_by_id[step["rule"]]["then"])
                       for step in steps]
        st.graphviz_chart(reasoning_graph_dot(graph_steps, facts_by_name))
        for number, step in enumerate(steps, start=1):
            st.code(cli.format_step(number, step, rules_by_id), language=None,
                    wrap_lines=True)


REPORT_NOTE = ("Doctor ML is a rule-based expert system (Knowledge-Based Systems project, "
               "La Salle Barcelona, 2026). It only uses the answers given. Thresholds and "
               "certainty factors are design choices of the team, stated in each rule.")


def summary_sentence(n_diagnoses: int) -> str:
    """One sentence that says how many problems were found."""
    if n_diagnoses == 0:
        return "No rule found a problem in these answers."
    if n_diagnoses == 1:
        return "One possible problem."
    return f"{n_diagnoses} possible problems, the most certain first."


def report_items(diagnoses: list[str], result: dict, facts_by_name: dict,
                 rules_by_id: dict) -> list[dict]:
    """Everything a downloaded report shows about each diagnosis."""
    items = []
    for name in diagnoses:
        fact = facts_by_name[name]
        conclusion = result["conclusions"][name]
        word = cli.confidence_in_words(conclusion["cf"])
        items.append({
            "title": fact["title"], "description": fact["description"],
            "cf": conclusion["cf"], "word": word, "level": LEVEL_OF_WORD[word],
            "fix": fact["fix"],
            "reasoning": reasoning_words(cli.find_trace_steps(name, result, rules_by_id)),
            "sources": [(rules_by_id[r]["source"]["citation"], rules_by_id[r]["source"]["link"])
                        for r in conclusion["rules"]],
        })
    return items


def answer_rows(raw: dict, input_facts: list[dict]) -> list[tuple]:
    """(question, answer in words) for every question."""
    rows = []
    for fact in input_facts:
        answer = raw.get(fact["name"])
        rows.append((fact["question"],
                     CHOICE_LABELS.get(answer, answer) if answer is not None else "I don't know"))
    return rows


def report_markdown(day: str, items: list[dict], answers: list[tuple]) -> str:
    """The report as a Markdown text the user can download and keep."""
    lines = [f"# Doctor ML report ({day})", "", "## Your answers", ""]
    lines += [f"- {question} **{answer}**" for question, answer in answers]
    lines += ["", "## Possible problems", "", summary_sentence(len(items)), ""]
    for item in items:
        lines += [f"### {item['title']}", "",
                  f"- Confidence: {item['cf']:.2f} ({item['word']})",
                  f"- What it means: {item['description']}",
                  f"- How to fix it: {item['fix']}",
                  f"- Reasoning: {item['reasoning']}"]
        lines += [f"- Source: {citation}. {link}" for citation, link in item["sources"]]
        lines.append("")
    lines += ["", REPORT_NOTE]
    return "\n".join(lines)


def show_answers(raw: dict, input_facts: list[dict]) -> None:
    """List every answer, each with a button to change it."""
    with st.expander("Your answers"):
        for index, (fact, (text, shown)) in enumerate(zip(input_facts,
                                                          answer_rows(raw, input_facts))):
            question, value, action = st.columns([6, 3, 1], vertical_alignment="center")
            question.markdown(text)
            value.markdown(f"**{shown}**")
            action.button("Change", key=f"change_{fact['name']}", type="tertiary",
                          on_click=change_one_answer, args=(index,))


def show_report(input_facts: list[dict], rules: list[dict], facts_by_name: dict) -> None:
    """Show the warnings, the diagnoses and the questions left unanswered."""
    raw = st.session_state["raw"]
    answers = read_answers(raw, input_facts)
    unanswered = [fact for fact in input_facts if fact["name"] not in answers]

    st.title("Your report", anchor=False)
    for warning in cli.find_conflicts(answers):
        st.warning(warning)

    try:
        result = infer(rules, compute_facts(answers))
    except NotImplementedError:  # a reasoning part that is missing never shows a traceback
        st.info("The diagnosis is not available yet: the reasoning part is not finished.")
        return

    rules_by_id = {rule["id"]: rule for rule in rules}
    diagnoses = cli.find_diagnoses(result, facts_by_name)
    if len(diagnoses) == 1:
        st.write("One possible problem.")
    elif diagnoses:
        st.write(f"{len(diagnoses)} possible problems, the most certain first.")
    else:
        text = "No rule found a problem in your answers."
        if unanswered:
            text += (f" This does not mean the evaluation is sound: {len(unanswered)} "
                     "questions were answered \"I don't know\", so some checks could not run.")
        st.write(text)
    cards, picture = st.columns([5, 4], gap="large")
    with picture:
        if diagnoses:
            levels = {name: LEVEL_OF_WORD[cli.confidence_in_words(
                          result["conclusions"][name]["cf"])] for name in diagnoses}
            all_facts = list(facts_by_name.values())
            with st.container(key="graph_panel"):
                components.html(graph_html(build_graph(all_facts, rules),
                                           active_parts(result, all_facts, levels),
                                           height=600), height=610)
    with cards:
        for name in diagnoses:
            show_diagnosis(name, result, facts_by_name, rules_by_id)
        show_answers(raw, input_facts)
        show_report_actions(raw, input_facts, diagnoses, result, facts_by_name,
                            rules_by_id)


def show_report_actions(raw, input_facts, diagnoses, result, facts_by_name, rules_by_id):
    """Change the answers, download the report or start again."""
    with st.container(horizontal=True, vertical_alignment="center"):
        st.button("Change my answers", on_click=go_to, args=("questions", 0))
        day = date.today().isoformat()
        items = report_items(diagnoses, result, facts_by_name, rules_by_id)
        answers_shown = answer_rows(raw, input_facts)
        st.download_button("Download PDF",
                           report_pdf(day, summary_sentence(len(items)), items,
                                      answers_shown, REPORT_NOTE),
                           file_name=f"doctor-ml-report-{day}.pdf", mime="application/pdf",
                           on_click="ignore", type="primary")
        st.download_button("Markdown",
                           report_markdown(day, items, answers_shown),
                           file_name=f"doctor-ml-report-{day}.md", mime="text/markdown",
                           on_click="ignore", type="tertiary")
        st.space("stretch")
        st.button("New consultation", type="tertiary", on_click=start_again)


# --- Knowledge base -------------------------------------------------------------------

def rule_html(rule: dict, facts_by_name: dict) -> str:
    """One rule in words: when it applies, what it concludes, how sure and why."""
    conditions = "".join(f"<li>{html.escape(condition_in_words(c, facts_by_name))}</li>"
                         for c in rule["if"])
    certainty = certainty_in_words(rule)
    source = rule["source"]
    return (f'<div class="rule"><div class="report-row"><div class="report-label">When</div>'
            f'<ul class="rule-conditions">{conditions}</ul></div>'
            + report_row("Concludes",
                         f'<p class="report-text">{html.escape(fact_label(facts_by_name[rule["then"]]))}</p>')
            + report_row("Certainty", f'<p class="report-text">{html.escape(certainty)}</p>')
            + report_row("Why", f'<p class="report-text">{html.escape(rule["justification"])}</p>')
            + report_row("Our choices",
                         f'<p class="report-text report-muted">{html.escape(rule["design_choices"])}</p>')
            + report_row("Source",
                         f'<p class="report-source">{html.escape(source["citation"])}, '
                         f'{html.escape(source["location"])}. '
                         f'<a href="{html.escape(source["link"])}" target="_blank">Read the source</a>'
                         f'<br><q>{html.escape(source["quote"])}</q></p>')
            + "</div>")


def show_knowledge(rules: list[dict], facts_by_name: dict) -> None:
    """Every rule of the knowledge base, grouped by family."""
    st.button("Back", type="tertiary", on_click=go_to, args=("start",), key="back_knowledge")
    st.title("How Doctor ML decides", anchor=False)
    st.write(f"Doctor ML has {len(rules)} rules. Each one comes from a published paper or "
             "guide, and its certainty follows a fixed table: the stronger the evidence in "
             "the source and the more specific the symptom, the higher the certainty.")
    for family, family_name in FAMILY_NAMES.items():
        st.subheader(family_name, anchor=False)
        for rule in (r for r in rules if r["family"] == family):
            with st.expander(f"{rule['id']}: {rule['description']}"):
                st.html(rule_html(rule, facts_by_name))


# --- Landing ------------------------------------------------------------------------

def show_landing(all_facts: list[dict], rules: list[dict]) -> None:
    """The first view: what Doctor ML does, example patients and the knowledge graph."""
    n_questions = sum(1 for fact in all_facts if fact["kind"] == "input")
    text, picture = st.columns([2, 3], gap="large", vertical_alignment="center")
    with text:
        st.title("Doctor ML", anchor=False)
        st.html(f'<p class="lead">Answer {n_questions} short questions about how you '
                "evaluated a classifier. Doctor ML tells you which common mistakes it sees, "
                "how sure it is, and how to fix them.</p>")
        with st.container(horizontal=True):
            st.button("Start", type="primary", on_click=go_to, args=("questions", 0))
            st.button("How Doctor ML decides", type="tertiary", on_click=go_to,
                      args=("knowledge",))
        st.html('<p class="section-label">Or open the report of an example:</p>')
        examples = list(EXAMPLE_PATIENTS)
        for row in range(0, len(examples), 2):
            for column, name in zip(st.columns(2), examples[row:row + 2]):
                column.button(name, key=f"example_{name}", on_click=load_example,
                              args=(name,), width="stretch")
        st.html('<p class="footnote">Doctor ML only uses your answers: it never sees your '
                "data or your code. Each rule cites the paper or guide it comes from. "
                "Knowledge-Based Systems project, La Salle Barcelona, 2026.</p>")
    with picture:
        components.html(graph_html(build_graph(all_facts, rules), height=640), height=650)


# --- Page ---------------------------------------------------------------------------

def main() -> None:
    """Show the view the user is in: start, questions, report or knowledge base."""
    st.session_state.setdefault("view", "start")
    wide = st.session_state["view"] in ("start", "report")
    st.set_page_config(page_title="Doctor ML", page_icon=":material/add:",
                       layout="wide" if wide else "centered")
    st.html(STYLESHEET)
    st.session_state.setdefault("step", 0)
    st.session_state.setdefault("raw", {})

    try:
        all_facts = load_facts()
        rules = load_rules()
    except KnowledgeBaseError as error:
        st.error(f"The knowledge base has errors, so Doctor ML cannot start.\n\n{error}")
        return

    input_facts = [fact for fact in all_facts if fact["kind"] == "input"]
    facts_by_name = {fact["name"]: fact for fact in all_facts}

    view = st.session_state["view"]
    if view == "questions":
        step = min(st.session_state["step"], len(input_facts) - 1)
        show_question(input_facts[step], step, len(input_facts), facts_by_name, rules)
    elif view == "report":
        show_report(input_facts, rules, facts_by_name)
    elif view == "knowledge":
        show_knowledge(rules, facts_by_name)
    else:
        show_landing(all_facts, rules)


if __name__ == "__main__":  # true when Streamlit runs this file
    main()
