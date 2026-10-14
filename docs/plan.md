# Project plan

> Living document: it describes the **current** plan. When the plan changes, update this
> file in a pull request and record the reason in a decision record (`docs/decisions/`).
> Last updated: 2026-10-14 (first version, to be confirmed at the kickoff meeting on
> 15 Oct).

## 1. Goal

Doctor ML is a rule-based expert system that diagnoses common pitfalls in
machine-learning models: it says what is wrong, how confident it is, how to fix it, why
it thinks so and which source the knowledge comes from. ML only appears in the test
"patients" (models trained and broken on purpose).

Pitfall families in scope:

| Family | Example | Starting sources (to be verified before citing) |
|---|---|---|
| **Overfitting** | Train score far above test score | Lones (2024); scikit-learn user guide |
| **Misleading metrics** | 95% accuracy when 95% of samples are one class | Lones (2024); scikit-learn user guide (model evaluation) |
| **Data leakage** | Scaling the whole dataset before the train/test split | Kapoor & Narayanan (2023); scikit-learn *Common pitfalls and recommended practices* |

## 2. Architecture

```
  Questionnaire (UI)          Automatic fact extractors (after 27 Oct)
          \                       /
           v                     v
        FACTS (working memory: name, value, certainty)
                    |
  KNOWLEDGE BASE -> INFERENCE ENGINE: forward chaining, certainty factors,
  (rules file)      trace of every fired rule (for "how?" / "why?")
                    |
                    v
        DIAGNOSIS + confidence + fix + source  ->  shown by the UI
```

Design rules:

- **The knowledge base is data, not code.** Rules live in a JSON file; adding a rule
  never requires changing the engine.
- **The engine knows nothing about the interface.** It receives facts and returns
  conclusions plus a trace. The terminal prototype, the future web and the tests all use
  the same engine.
- **Two contracts are agreed before parallel work starts:** (1) the JSON format of a
  rule; (2) the engine's input/output (facts in, conclusions + trace out). With them,
  each person can work on their part using fake data.

## 3. How rules are obtained (knowledge acquisition)

1. **Source → knowledge card.** For each pitfall, a short note: quote and page/section
   of the source, symptom, cause, fix.
2. **Card → rule.** `IF facts THEN conclusion (CF)`, with source ID and justification.
   Thresholds and certainty factors are **our design choices**, not taken from the
   sources; each rule says so explicitly.
3. **Rule → tests.** At least one case where the rule must fire and one where it must not.
4. **Cross-review.** Another team member reviews the rule in the pull request.

Rules should conclude intermediate facts when it makes sense (e.g. "suspiciously high
score" → used by a leakage rule), so the system chains reasoning instead of being a
checklist.

## 4. Roles (cross matrix)

Each member owns **one technical component** and **one pitfall family**, and designs the
test cases of **another member's family**, so nobody evaluates their own rules.

| Member | Component | Writes rules for | Designs test patients for |
|---|---|---|---|
| **Alex** | Inference engine (and the rule format) | Overfitting | Data leakage |
| **Chacaraz** | User interface (terminal now, custom web later) | Data leakage | Misleading metrics |
| **Bernie** | Evaluation and facts (fact list, demo cases, extractors, benchmark) | Misleading metrics | Overfitting |

Everyone: reviews the others' pull requests, presents their own component and family,
writes the report sections of their component, and writes a journal entry per task.
Status: proposed by Alex on 14 Oct, to be confirmed at the kickoff meeting (15 Oct).

## 5. Prototype for 27 October (very simple)

The proposal presentation evaluates the idea: clarity, feasibility, understanding of
expert systems and visual quality. The prototype only has to show that the system
reasons.

- **6 rules** (2 per family) in a JSON file, at least one chain through an intermediate fact.
- **Engine:** forward chaining, certainty-factor combination, "how" trace.
- **Terminal program:** asks the questions, prints the diagnosis, confidence, fix,
  source and how it got there.
- **2 demo cases**, plus a recorded video of the demo as a backup.
- **Slides:** domain and motivation, objectives and scope, knowledge base, a **mockup of
  the future web interface** (including the reasoning graph), planned APIs (none
  required; optional LLM), evaluation plan, prototype demo.

## 6. Calendar

Availability: 4-8 h per person per week. Exams until **Thursday 22 Oct**, so most of the
prototype work happens on **Fri 23 - Sun 25**. The days before only prepare the ground,
so that nobody waits for anybody on the 23rd.

| When | What | Who |
|---|---|---|
| **Thu 15 Oct** | Kickoff meeting: confirm plan, roles and calendar | All |
| 15-18 Oct (light) | Setup + practice pull request | Bernie, Chacaraz |
| 15-18 Oct (light) | Propose contract 1 (rule JSON format) and contract 2 (engine input/output) | Alex (all review) |
| 15-18 Oct (light) | Project skeleton (uv, `doctor_ml` package, pytest) | To decide at kickoff |
| 15-22 Oct (light) | Skim the sources of your family; pick 2 candidate rules (knowledge cards) | Each member |
| 19-22 Oct | Exams: only short messages in the group chat | All |
| **Fri 23 Oct** | Engine + tests · terminal program (with fake engine output first) · fact list + demo cases · 2 rules + tests each | Alex · Chacaraz · Bernie · all |
| **Sat 24 Oct** | Integration: demo working end to end. Web mockup. Evaluation plan. **Feature freeze at night.** | All |
| **Sun 25 Oct** | Slides (each member their part), demo video | All |
| **Mon 26 Oct** | Timed rehearsal + practice questions | All |
| **Tue 27 Oct** | **Proposal presentation** | All |

After 27 Oct (tentative, to be reviewed after the presentation):

| When | What |
|---|---|
| 28 Oct - 15 Nov | All families completed with more rules; engine asks only what it needs and answers "why?"; custom web v1 with reasoning graph; automatic fact extractors and first datasets |
| 16 Nov - 29 Nov | Benchmark with injected errors (cross matrix), evaluation results, web polish, optional LLM; report sections drafted |
| 30 Nov - 8 Dec | IEEE report, final presentation, README, code freeze |
| **Wed 9 Dec, 11:30** | **Final delivery** (zip: code, slides, report) |

## 7. Coordination

- Group chat: a short message every 2 days: *done X, next Y, blocked by Z*.
- Short syncs: Mon 19 Oct (messages only, exams) and Sat 24 Oct (integration check).
- All work through branches and pull requests (`docs/guides/setup.md`).

## 8. Risks

| Risk | Mitigation |
|---|---|
| Only 3 working days before the presentation | Contracts and skeleton ready before the exams; very small scope; feature freeze on Sat 24 |
| Custom web is too ambitious | Not needed for 27 Oct (mockup only); engine stays independent; Streamlit as fallback |
| AI-generated code nobody can explain | Each owner must be able to explain their code in the Q&A; review every pull request |
| Thresholds presented as if they came from papers | Every rule separates the source of the concept from our threshold choice |
| Evaluation biased by the rule authors | Cross matrix: test patients designed by another member |
| Windows/Codex setup untested | Bernie follows the setup guide early and reports problems |

## 9. Open questions

- Who builds the project skeleton?
- Do we rotate components after 27 Oct?
- Are there exams or other deadlines in late November / early December?
