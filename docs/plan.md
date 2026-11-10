# Project plan

> Living document: it describes the **current** plan. **Only Alex edits this file**; the
> other members propose changes in the group chat. Every change goes through a pull
> request and its reason is recorded in a decision record (`docs/decisions/`).
> Last updated: 2026-11-10 (calendar until the final delivery, team workflow, plan B and
> who writes `rules.json`; previous update on 24 Oct).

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
  their part using fake data. They are in `docs/contracts.md` (accepted on 10 Nov).

## 3. How rules are obtained (knowledge acquisition)

1. **Source → knowledge card.** For each pitfall, a short note: quote and page/section
   of the source, symptom, cause, fix, and the facts a rule would need. One card per
   file in `docs/knowledge-cards/`, written by the owner of the family.
2. **Card → rule.** `IF facts THEN conclusion (CF)`, with source ID and justification.
   Thresholds and certainty factors are **our design choices**, not taken from the
   sources; each rule says so explicitly. The **owner of the family decides** the
   conditions, the threshold, the certainty factor and the examples, and writes them in
   the card. **Bernie translates** the finished cards into the single `rules.json`
   without changing their content; the rule's `author` is the owner of the family.
   Decision: `decisions/2026-11-10-rules-file-integration.md`.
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
| **Joel** | User interface (terminal now, custom web later) | Data leakage | Misleading metrics |
| **Bernie** | Evaluation and facts (fact list, demo cases, extractors, benchmark) | Misleading metrics | Overfitting |

Everyone: reviews the others' pull requests, presents their own component and family,
writes the report sections of their component, and writes a journal entry per task.
Status: confirmed at the kickoff meeting (15 Oct).

Since 10 Nov, Bernie also keeps `rules.json`: he is the only one who edits that file,
translating the cards of the three families (section 3).

Other owners for 27 Oct, agreed at the same meeting:

| Task | Owner |
|---|---|
| Project skeleton (uv, `doctor_ml` package, pytest) | Alex |
| Mockup of the future web interface | Joel |
| Evaluation plan (for the slides) | Bernie |
| Slide template | Bernie |
| Demo video | Joel |

## 5. Prototype for 27 October (option B, mockup as fallback)

> **Closed.** The presentation took place on 27 Oct and used the mockup fallback. This
> section is kept as a record of what was planned.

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

Availability: 4-8 h per person per week. Status on 10 Nov: the documentation, the plan
and the contracts are in `main`; there is no code yet.

Done so far:

| When | What |
|---|---|
| Thu 15 Oct | Kickoff meeting: plan, roles, scope and calendar confirmed |
| Tue 27 Oct | Proposal presentation (mockup fallback) |
| Tue 10 Nov | Contracts accepted; presentation records and background research merged |

From 10 Nov to the final delivery. The first week is fixed; the following weeks are a
guide, and Alex assigns the concrete tasks of each week in the group chat (section 7).

| Week | Alex | Bernie | Joel |
|---|---|---|---|
| **10-15 Nov** | Card template and one example card; this plan; project skeleton (uv, `doctor_ml` package, pytest); first `facts.json` from the cards | 3 knowledge cards (misleading metrics) | 3 knowledge cards (data leakage) |
| **16-22 Nov** | Engine, knowledge-base loader and the generic rule test; own cards → rules | Own cards → rules; translate all cards into `rules.json`; demo cases | Own cards → rules; terminal program (with fake engine output first) |
| **23-29 Nov** | Engine asks only what it needs and answers "why?"; test patients for data leakage | Fact extractors and first datasets; test patients for overfitting | Custom web v1 with reasoning graph; test patients for misleading metrics |
| **30 Nov - 6 Dec** | Benchmark run with Bernie; report sections | Benchmark and evaluation results; report sections | Web polish; optional LLM; report sections |
| **7-8 Dec** | IEEE report, final presentation, README, rehearsal, **code freeze** | same | same |
| **Wed 9 Dec, 11:30** | **Final delivery** (zip: code, slides, report) | | |

Before the benchmark is run, the success thresholds for Q1 and Q2 are written in a dated
decision record (section 1).

### Plan B (scope cut)

The full scope stays: custom web, automatic fact extractors and optional LLM. If the
project is late, the scope is cut to **plan B**:

- terminal interface only (no custom web);
- no general fact extractors (facts come from the questionnaire and from the benchmark's
  own scripts);
- no LLM.

**Checkpoint:** the engine and the terminal program work end to end (questions in,
diagnosis with confidence, fix and source out). If they do not on the checkpoint date,
plan B applies from that day. The date is set by Alex in the group chat; the proposal
is Sun 22 Nov, not confirmed yet. Decision: `decisions/2026-11-10-team-workflow-and-plan-b.md`.

## 7. Coordination

- **Tasks are assigned in the group chat** by Alex, not with GitHub Issues. Each task
  says what to do, by when and when it counts as done.
- **Delivery is always a pull request**: one branch per person and task, created from an
  up-to-date `main` (`docs/guides/setup.md`).
- **Weekly rhythm:**
  - a short team meeting at the start of the week (day set in the chat);
  - **Thursday:** anyone who is blocked says so in the chat, without waiting for Sunday;
  - **Sunday:** the pull requests of the week are open;
  - Alex reviews every pull request within 24 hours.
- **This plan is edited only by Alex.** Proposals to change it go to the chat.

## 8. Risks

| Risk | Mitigation |
|---|---|
| Four weeks left and no code yet | Fixed first week with small tasks; plan B with a checkpoint (section 6) |
| Alex is the only approver and becomes the bottleneck | Reviews within 24 hours; small pull requests; Alex merges his own pull requests |
| Members stall because they do not know what to do next | Concrete weekly tasks in the chat; blockers reported on Thursday |
| Custom web is too ambitious | Engine stays independent of the interface; plan B keeps the terminal only |
| AI-generated code nobody can explain | Each owner must be able to explain their code in the Q&A; review every pull request |
| One person writes all the rules and the others cannot explain theirs | The owner of each family decides the rule in the card; Bernie only translates it to JSON |
| Thresholds presented as if they came from papers | Every card and rule separates the source of the concept from our threshold choice |
| Evaluation biased by the rule authors | Cross matrix: test patients designed by another member |

## 9. Open questions

- Date of the plan B checkpoint and day of the weekly meeting (Alex, in the chat).
- Exams or deadlines in late November / early December: dates not known yet. Adjust the
  calendar when they are.
- How certainty factors are chosen: do we agree on a common scale for all rules? No
  source gives them. To be decided, with a decision record, before the first rules are
  written.
- Who writes the general sections of the IEEE report (Abstract, Introduction, Related
  Work, Discussion, Conclusion)?
- Do we rotate components? (Open since the kickoff meeting; not discussed yet.)
