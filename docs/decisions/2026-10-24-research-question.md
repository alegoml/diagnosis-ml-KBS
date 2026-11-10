---
date: 2026-10-24
status: accepted
deciders: Alex
---

# Frame the project as a research question

## Context
From the start Alex wanted the project framed as a hypothesis to test, not only as a
tool to build. A research question and three sub-questions were agreed with the AI on
14 Oct, but they were never written into `plan.md`, so the first draft of the proposal
deck (24 Oct) did not show them. This record fixes that.

## Options considered
- **No research question:** present Doctor ML only as a tool. Simpler, but the
  evaluation becomes "we checked that it works", which cannot fail.
- **A broad question** ("Is it possible to detect ML failures and fix them?"): too easy
  to answer "yes" with one example, and fixing models is out of scope.
- **One main question with three measurable sub-questions.** **Chosen.**
  - Q1 detection, Q2 few false alarms, Q3 reasoning (chaining + certainty factors)
    helps compared with a plain checklist of the same rules (an ablation).
  - A fourth sub-question (do the recommended fixes reduce the misleading performance?)
    was dropped on 14 Oct: it needs retraining every patient and does not fit the time.

**Thresholds in the proposal deck**
- Show example targets (for instance 80% detection, 10% false alarms): more concrete.
- No numbers; present it as an open question and say clearly that the answer may be
  "no". **Chosen** by Alex: the team has not agreed thresholds yet, and the honest
  framing matters more for the proposal.

## Decision
Main question: "Can an expert system be a useful check-up for machine-learning models?
Can it tell when a model's reported performance is misleading, and explain why?",
with sub-questions Q1-Q3. The proposal deck presents it without numeric thresholds.
Hypotheses are described as tested, supported or refuted, never "proved".

## Consequences
- The evaluation plan (Bernie) is organised around Q1-Q3.
- The inference engine (Alex) must be able to disable chaining and certainty factors
  for Q3.
- Success thresholds for Q1 and Q2 must be fixed in a dated decision record before the
  benchmark is run.
- The IEEE report can use the question as its thread: Introduction (question), Results
  (answer), Discussion (limits, including that injected pitfalls may be cleaner than
  real ones).
