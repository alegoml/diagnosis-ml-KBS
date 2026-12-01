---
date: 2026-12-01
status: accepted
deciders: Alex
---

# Certainty-factor criterion and rule traceability

## Context
The sources almost never give certainty factors, so the team has to set them. Earlier on
1 Dec a four-level scale was adopted (point 5 of `2026-12-01-final-sprint-cuts.md`), but
it only orders the team's opinion. Alex asked for a concrete, professional criterion
based on evidence. The professor's rubric (`docs/rubric-checklist.md`) rewards knowledge
that is "clearly justified" and validation that is "convincingly explained". Alex also
asked that it is always possible to know exactly where each rule comes from.

## Options considered
1. **Rubric with two axes.** Each rule gets a level of evidence (what the source gives
   for that claim: data, consensus or documentation, or one author's reasoning) and a
   level of specificity (how strongly the symptom points to the conclusion); a fixed
   table turns the pair into a CF. Quick, reproducible (another person reading the same
   source reaches the same CF) and easy to explain. Still a judgement, but a structured
   and documented one.
2. **Empirical calibration.** Build many labelled cases (models with and without each
   pitfall) and estimate, for each rule, how much the conclusion's probability rises
   when the rule's conditions hold, as in MYCIN's definition of a measure of belief in
   terms of probabilities. The most evidence-based option, but it needs real trained
   models (cut on 1 Dec), time, and a set of cases kept apart from the evaluation.
3. **Hybrid.** Option 1 for every rule now; option 2 for one or two key rules at the end
   if time allows, comparing the rubric CF with the measured one.

## Decision
Chosen by Alex on 2026-12-01: **option 1 now**, and option 2 is explained in the report
(Methodology or future work) as the way to calibrate the CFs with data. It may still be
done for one or two rules at the end if there is time.

The table (written in `docs/contracts.md`, "Certainty-factor criterion"):

| Evidence \ specificity | specific | other causes | weak hint |
|---|---|---|---|
| A: shown with data | 0.9 | 0.7 | 0.4 |
| B: consensus or official documentation | 0.8 | 0.6 | 0.3 |
| C: one author's reasoning | 0.7 | 0.5 | 0.3 |

True by definition: 1.0. This replaces the four-level scale (point 5 of
`2026-12-01-final-sprint-cuts.md`).

**Traceability**, requested by Alex: every rule records `source.quote` (the exact words
that support it, checked in the original) and optionally `source.research_row` (the row
of the research file it came from), next to the citation, link and location that were
already required. The chain is: rule → quote and location → original document.

Contract change: new `cf_basis` field (evidence and specificity) and the two source
fields. The loader rejects a rule whose `cf` does not match the table, so the criterion
cannot be skipped by accident.

The two-axis rubric was proposed by the AI tool. The numbers in the table are a design
choice: they keep the order "more evidence and more specific symptom → higher CF", but
no source gives them. The idea of grading the quality of the evidence is inspired by
evidence-grading systems in medicine (GRADE); that reference must be verified before it
is cited in the report.

## Consequences
- Every rule needs two more lines (`cf_basis`, `quote`), and the author must open the
  source to classify the evidence. That is the same step as checking the quote.
- CFs are consistent across the three families and can be explained in one sentence in
  the Q&A.
- The evaluation's Q3 (with and without certainty factors) shows whether the CFs add
  anything.
- To cite in the report, verify first: the GRADE paper, and MYCIN's probability
  definition of the measure of belief (Buchanan and Shortliffe 1984, ch. 11) for the
  calibration option.
