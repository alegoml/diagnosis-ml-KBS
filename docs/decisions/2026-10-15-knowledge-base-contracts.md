---
date: 2026-10-15
status: accepted
deciders: Alex (Bernie and Chacaraz read the contracts on 25 Oct; merged on 2026-11-10)
---

# Knowledge-base and engine contracts

## Context
On Fri 23 Oct three members write rules, the inference engine and the terminal program
in parallel. If they do not agree beforehand on how a rule, a fact and the engine's
output look, the parts will not fit on integration day (Sat 24). The formats must be
simple enough for beginners to implement and to explain in the Q&A. The full contracts
are in `docs/contracts.md`.

## Options considered
1. **Certainty-factor range.**
   - 0 to 1, evidence in favour only: one combination formula, easy to test.
   - -1 to 1, as in full MYCIN: allows evidence against a diagnosis, but the combination
     has three cases and is harder to explain.
2. **Rule conditions.**
   - AND only; an OR is written as two rules with the same conclusion (as in MYCIN).
     Simple engine and simple traces.
   - Nested AND/OR: fewer duplicated rules, but the engine needs recursion and the
     traces are harder to read.
3. **Knowledge-base files.**
   - `facts.json` (fact vocabulary, questions, fixes) plus `rules.json`: every fact is
     declared once, and the fix of a diagnosis is not repeated in each rule.
   - A single `rules.json`: one file less, but questions and fixes end up repeated or
     mixed inside the rules.
4. **Rule tests.**
   - Examples inside each rule in the JSON, run by one generic pytest test: rule
     authors do not need to write Python, and the examples also test chaining.
   - A separate pytest function per rule: more flexible, but more Python for every rule.

## Decision
Chosen by Alex on 2026-10-15: CF from 0 to 1, AND-only conditions, `facts.json` plus
`rules.json`, and examples inside the JSON. All four favour simplicity for the 27 Oct
prototype and can be extended later (negative CFs, OR) without changing the overall
design.

Also proposed by the AI and included in the contracts for review: `computed` facts
(arithmetic such as `train_score - test_score` done in Python before inference, since
conditions cannot do arithmetic); each rule fires at most once, in file order; the
engine's output is a plain JSON-compatible dict with `conclusions` and `trace`.

## Consequences
- Bernie and Chacaraz must review and approve `docs/contracts.md`, at the latest in the
  team session on the morning of Fri 23 Oct (the team agreed on 15 Oct to start working
  after the exams).
- In that session each member picks their rule and lists the facts it needs, so that
  Alex can build the real `facts.json`. Until then, nobody can write rules: this
  session is the bottleneck of 23 Oct.
- Diagnoses cannot be lowered by evidence against them until negative CFs are added.
- Known limitation: a rule that already fired is not recomputed if one of its
  intermediate facts later gains certainty. Ordering the rules avoids it for now.

## Update (2026-11-10)
The team session of 23 Oct did not take place as planned and the proposal presentation
used the mockup fallback. The contracts were not changed. They are accepted as written,
and the fact vocabulary will be completed from the first knowledge cards instead.
