# Project plan

> Living document: it describes the **current** plan. **Only Alex edits this file**; the
> other members propose changes in the group chat. Every change goes through a pull
> request and its reason is recorded in a decision record (`docs/decisions/`).
> Last updated: 2026-12-01 (final sprint: plan B applies, knowledge cards dropped,
> one rules file per family; previous update on 10 Nov).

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
            Questionnaire (terminal)
                    |
                    v
        FACTS (working memory: name, value, certainty)
                    |
  KNOWLEDGE BASE -> INFERENCE ENGINE: forward chaining, certainty factors,
  facts.json +      trace of every fired rule (for "how?")
  one rules file
  per family
                    |
                    v
        DIAGNOSIS + confidence + fix + source  ->  shown by the terminal
```

Design rules:

- **The knowledge base is data, not code.** Rules live in JSON files, one per family;
  adding a rule never requires changing the engine.
- **The engine knows nothing about the interface.** It receives facts and returns
  conclusions plus a trace. The terminal program, the evaluation and the tests all use
  the same engine.
- **Three contracts:** (1) the fact vocabulary (`facts.json`); (2) the JSON format of a
  rule; (3) the engine's input/output (facts in, conclusions + trace out). With them,
  each person works on their part using fake data. They are in `docs/contracts.md`.

## 3. How rules are obtained (knowledge acquisition)

1. **Source → rule.** Each rule takes its source from the verified research files,
   choosing per rule the best source by fixed criteria (academic first, strongest
   evidence for that claim, closest to the symptom); chosen by the AI tool at Alex's
   request and reviewed by the family owner (`docs/knowledge-base-design.md`,
   `decisions/2026-12-01-rule-source-selection.md`). The quote is checked in the original
   source before the rule is written in its family's rules file. The rule's
   `source`, `justification` and `design_choices` fields record what the source says and
   what we chose. (Separate knowledge cards were dropped on 1 Dec to save time:
   `decisions/2026-12-01-final-sprint-cuts.md`.)
2. **Thresholds and certainty factors are our design choices**, not taken from the
   sources; each rule says so in `design_choices`. The certainty factor comes from a
   fixed table: level of evidence in the source (A data, B consensus or documentation,
   C one author) × specificity of the symptom; 1.0 when true by definition
   (`docs/contracts.md`, "Certainty-factor criterion";
   `decisions/2026-12-01-certainty-factor-criterion.md`). Calibrating them with data is
   described in the report and may be tried at the end.
   Every rule records the exact quote and location that support it, so its origin can
   always be traced.
3. **Rule → tests.** Each rule has at least one `fires` and one `does_not_fire`
   example, run by one generic test.
4. **Cross-review.** Another team member reads the rule (in person or after the push).

**Size of the knowledge base:** 5-6 rules per family (at least 4), 15-18 in total, from
2-3 sources per family (at least one peer-reviewed paper). Each family has at least one
chain (a rule that concludes an intermediate fact, used by another rule), and the whole
system has at least one chain across families (e.g. "suspiciously high score" concluded
by one family and used by a leakage rule), so the system reasons instead of being a
checklist.

## 4. Roles (cross matrix)

Each member owns **one technical component** and **one pitfall family**, and designs the
test cases of **another member's family**, so nobody evaluates their own rules.

| Member | Component | Rules file | Designs test patients for |
|---|---|---|---|
| **Alex** | Inference engine and knowledge-base loader | Overfitting | Data leakage |
| **Joel** | User interface (terminal) | Data leakage | Misleading metrics |
| **Bernie** | Evaluation and facts (`facts.json`, evaluation cases and results) | Misleading metrics | Overfitting |

Everyone: presents their own component and family, writes the report sections of their
component and family, and writes one journal entry at the end of the final sprint.
Members do not need to touch every part of the system.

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

## 6. Final delivery (Wed 9 Dec, 11:30)

No code existed on 1 Dec, so **plan B applies** (decided on 10 Nov,
`decisions/2026-11-10-team-workflow-and-plan-b.md`): terminal interface only, no custom
web, no automatic fact extractors and no LLM. There is no fixed calendar: the team works
together and in parallel until the delivery.

What is delivered (single zip):

- **Python code:** `doctor_ml` package with the knowledge base (`facts.json` and one
  rules file per family), the inference engine, the terminal program and tests.
- **Evaluation:** test patients written by hand as sets of input facts, designed with
  the cross matrix (section 4). They answer Q1, Q2 and Q3 (section 1). Success
  thresholds for Q1 and Q2 are written in a dated decision record before the evaluation
  is run. Patients built from real trained models are an optional extra.
- **Final presentation** (20 min + 5 min Q&A) with a live demo of the terminal program.
- **IEEE report:** Abstract, Introduction, Related Work, Methodology, Implementation and
  Results, Discussion, Conclusion, Contribution of Authors and References.

## 7. Coordination

- Tasks are agreed in person or in the group chat.
- **No branches and no pull requests:** everyone commits directly to `main`, editing
  only their own files (owners in `README.md`), and runs `uv run pytest` before every
  push (`docs/guides/setup.md`, "Daily routine").
- AI tools write code only when a member asks for it explicitly; the member who asked
  must read it and be able to explain it.
- **This plan is edited only by Alex.**

## 8. Risks

| Risk | Mitigation |
|---|---|
| Very little time and no code on 1 Dec | Plan B; knowledge cards dropped; contracts already accepted so the three parts are built in parallel |
| The parts do not fit together | Contracts; the terminal is built first against a fake engine output |
| AI-generated code nobody can explain | AI writes code only when asked; the owner reads it and explains it in the Q&A |
| Thresholds presented as if they came from papers | Every rule separates the source of the concept from our threshold choice (`design_choices`) |
| Evaluation biased by the rule authors | Cross matrix: test patients designed by another member |
| Hand-written patients are easier than real models | Said openly in the report's Discussion; real models as optional extra |

## 9. Open questions

- Success thresholds for Q1 and Q2 (before running the evaluation).
- Who writes the general sections of the IEEE report (Abstract, Introduction, Related
  Work, Discussion, Conclusion)?
