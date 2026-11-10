# Project plan

> Living document: it describes the **current** plan. When the plan changes, update this
> file in a pull request and record the reason in a decision record (`docs/decisions/`).
> Last updated: 2026-10-24 (research question added; previous update on 16 Oct after the
> kickoff meeting and the professor's answer about the prototype).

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

### Research question

The project is framed as a question to **test**, not a result to prove. A "no" is also a
valid result and will be reported. Decision: `decisions/2026-10-24-research-question.md`.

> **Can an expert system be a useful check-up for machine-learning models?** Can it
> tell when a model's reported performance is misleading, and explain why?

| | Sub-question | How it is measured |
|---|---|---|
| **Q1** | Does it catch the pitfalls we inject on purpose? | Share of broken patients that get the right diagnosis |
| **Q2** | Does it stay quiet on healthy models? | Share of healthy patients that get any diagnosis |
| **Q3** | Does reasoning help? | Same rules with chaining and certainty factors switched off (a plain checklist), compared with the full engine |

- Success thresholds for Q1 and Q2 are **not** set yet. They must be written in a dated
  decision record **before** the benchmark is run, so they cannot be adjusted after
  seeing the results.
- Q3 is a requirement for the engine: it must be able to run with chaining and
  certainty factors disabled.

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
- **Three contracts are agreed before parallel work starts:** (1) the fact vocabulary
  (`facts.json`); (2) the JSON format of a rule (`rules.json`); (3) the engine's
  input/output (facts in, conclusions + trace out). With them, each person can work on
  their part using fake data. Proposal: `docs/contracts.md` (pull request #6).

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
Status: confirmed at the kickoff meeting (15 Oct).

Other owners for 27 Oct, agreed at the same meeting:

| Task | Owner |
|---|---|
| Project skeleton (uv, `doctor_ml` package, pytest) | Alex |
| Mockup of the future web interface | Chacaraz |
| Evaluation plan (for the slides) | Bernie |
| Slide template | Bernie |
| Demo video | Chacaraz |

## 5. Prototype for 27 October (option B, mockup as fallback)

The proposal presentation evaluates the idea: clarity, feasibility, understanding of
expert systems and visual quality. The professor answered by email on 15 Oct that a
mockup or a partially working prototype is enough. We still aim for a small system that
really reasons, because it shows the expert-system principles best and the engine is
needed for the final delivery anyway. Decision:
`decisions/2026-10-15-prototype-scope-option-b.md`.

- **Minimum:** one rule per family (3 rules), plus one rule that concludes an
  intermediate fact if none of them does, so there is at least one chain (3-4 rules in
  total). Engine with forward chaining and certainty factors. Terminal program that asks
  the questions and prints the diagnosis, confidence, fix and source.
- **Extras, if time allows:** up to 6 rules, the "how did you conclude that?" trace in
  the terminal, 2 demo cases, a recorded video of the demo.
- **Fallback:** if the minimum does not work end to end at noon on Sat 24 Oct, we
  present a mockup of the workflow instead.
- **Slides:** domain and motivation, objectives and scope, knowledge base, a **mockup of
  the future web interface** (including the reasoning graph), planned APIs (none
  required; optional LLM), evaluation plan, prototype demo.

## 6. Calendar

Availability: 4-8 h per person per week. Exams until **Thursday 22 Oct**. At the kickoff
meeting the team agreed to start working on **Fri 23 Oct**; before that, only Alex
prepares the project skeleton. The contracts are already written (pull request #6), so
the morning of the 23rd only has to approve them.

| When | What | Who |
|---|---|---|
| **Thu 15 Oct** | Kickoff meeting: plan, roles, scope and calendar confirmed (done) | All |
| 16-22 Oct | Project skeleton (uv, `doctor_ml` package, pytest) | Alex |
| 16-22 Oct | Exams. Reading the contracts (pull request #6) is optional | All |
| 16-22 Oct (recommended, 20 min) | Check that the setup guide works on Windows | Bernie |
| **Fri 23 Oct, morning** (together, about 2 h) | Approve the contracts · each member picks 1 rule of their family and writes its knowledge card · Alex builds `facts.json` | All · Alex |
| **Fri 23 Oct, afternoon** | Engine + tests · terminal program (with fake engine output first) · demo cases · each member's rule with its examples | Alex · Chacaraz · Bernie · all |
| **Sat 24 Oct** | Integration. **Noon: go/no-go** (works end to end: option B; otherwise: mockup). Afternoon: web mockup, evaluation plan. **Feature freeze at night.** | All · Chacaraz · Bernie |
| **Sun 25 Oct** | Slides on Bernie's template (each member their part), demo video | All · Chacaraz |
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
- Working sessions: Fri 23 Oct morning (all together: contracts, rules, facts) and
  Sat 24 Oct noon (integration check and go/no-go).
- All work through branches and pull requests (`docs/guides/setup.md`).

## 8. Risks

| Risk | Mitigation |
|---|---|
| Only 2-3 working days before the presentation | Contracts written and skeleton ready before 23 Oct; minimum of 3-4 rules; go/no-go at noon on Sat 24 with a mockup as accepted fallback; feature freeze on Sat 24 |
| The Fri 23 morning session runs long (nobody can write rules before it ends) | Contracts readable in advance (pull request #6); one rule per member; work together, not over chat |
| Custom web is too ambitious | Not needed for 27 Oct (mockup only); engine stays independent; Streamlit as fallback |
| AI-generated code nobody can explain | Each owner must be able to explain their code in the Q&A; review every pull request |
| Thresholds presented as if they came from papers | Every rule separates the source of the concept from our threshold choice |
| Evaluation biased by the rule authors | Cross matrix: test patients designed by another member |
| Windows/Codex setup untested | Bernie checks the setup guide before 23 Oct (recommended) and reports problems |

## 9. Open questions

- Do we rotate components after 27 Oct? (Decide after the presentation.)
- There will be some exams or deadlines in late November / early December; dates not
  known yet. Adjust the calendar after 27 Oct when they are.
- Who writes the general sections of the IEEE report (Abstract, Introduction, Related
  Work, Discussion, Conclusion)? (Decide after 27 Oct.)
