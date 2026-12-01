---
date: 2026-12-01
status: accepted (point 5 superseded by 2026-12-01-certainty-factor-criterion.md; point 9 superseded by 2026-12-01-rule-source-selection.md)
deciders: Alex
---

# Cuts and working rules for the final sprint

## Context
On 1 Dec 2026 the final delivery (Wed 9 Dec, 11:30) is eight days away and there is no
code. Between 10 Nov and 1 Dec no knowledge card and no pull request was merged. The
plan B checkpoint proposed for 22 Nov passed without an engine or a terminal program.
The three members decided to work together from 1 Dec, and Alex asked to restructure
whatever makes the team faster.

What the course statement requires for the final delivery: Python code with a knowledge
base file, an inference mechanism and a text or graphical interface; documentation of how
knowledge was acquired, represented and validated; a 20-minute presentation with a demo;
and an IEEE report. A web interface, an LLM and automatic fact extractors are not
required.

## Options considered
1. **Scope.**
   - Keep trying for the full scope: not reachable in eight days from zero.
   - Apply plan B (terminal only, no custom web, no automatic fact extractors, no LLM),
     already defined on 10 Nov (`2026-11-10-team-workflow-and-plan-b.md`).
2. **Knowledge acquisition.**
   - Keep knowledge cards as a separate step before each rule: a useful draft, but one
     more step and one more review for every rule.
   - Write rules directly in JSON: the contract's `source`, `justification` and
     `design_choices` fields already hold what a card would say.
3. **Rules files.**
   - One `rules.json` translated by Bernie (`2026-11-10-rules-file-integration.md`): no
     merge conflicts, but every rule waits for Bernie.
   - One rules file per family, edited only by its owner: no conflicts and no waiting.
     The loader joins the files in a fixed order. Requires a small contract change.
4. **Evaluation.**
   - Test patients built from real models trained and broken on purpose: closer to real
     use, but needs fact extractors, which plan B cuts.
   - Test patients written by hand as sets of input facts, designed with the cross
     matrix: fast, and tests exactly what the expert system does (reason from facts).
     Easier than real models, which the report must say.
5. **Certainty factors.**
   - Discuss each value rule by rule: slow, and values become inconsistent between
     families.
   - A common four-level scale for all rules (1.0, 0.8, 0.6, 0.4).
6. **Git workflow.**
   - Keep branches and pull requests approved by Alex
     (`2026-10-14-review-policy.md`): safe, but every change waits for a review, and
     Bernie and Joel are still learning the GitHub flow.
   - Commit directly to `main`, each member editing only their own files: fastest and
     simplest; mistakes reach `main` without review.
7. **Documentation.**
   - One journal entry per pull request: complete, but many small files under time
     pressure.
   - One journal entry per member for the whole sprint, updated as work happens.

## Decision
Chosen by Alex on 2026-12-01. Points 1-5, 7 and 8 were recommended by the AI tool;
points 6 (no pull requests) and 9 (members choose their sources) were Alex's own
proposals:

1. **Plan B applies.** No fixed calendar: the team works until the delivery.
2. **Knowledge cards are dropped.** Rules are written directly in JSON from
   `docs/research/2026-10-24-sources-per-family.md`, after checking each quote in the
   original source. The unused card template was removed (it remains in the Git history,
   pull request #8).
3. **One rules file per family** (`rules/overfitting.json` Alex,
   `rules/misleading_metrics.json` Bernie, `rules/data_leakage.json` Joel). This
   supersedes `2026-11-10-rules-file-integration.md`. `facts.json` stays a single shared
   file written by Bernie (his component is "evaluation and facts"); the others ask him
   to add facts. `docs/contracts.md` is updated accordingly.
4. **Evaluation with hand-written test patients** (sets of input facts), keeping the
   cross matrix. Real trained models are an optional extra.
5. **Common certainty-factor scale:** 1.0 true by definition; 0.8 the source states it
   clearly; 0.6 reasonable sign with other possible explanations; 0.4 weak hint, useful
   only with other evidence. The scale is our design choice; no source gives it. It
   follows the MYCIN practice of one expert judgement per rule (Buchanan and Shortliffe
   1984, ch. 11; see `docs/research/2026-10-24-qa-fact-check.md`, row 7).
6. **No branches and no pull requests.** Everyone commits directly to `main`, editing
   only their own files, and runs the tests before pushing. On GitHub, the
   `protect-main` ruleset keeps blocking force-pushes and deletion of `main`; only the
   pull-request requirement was removed (1 Dec). This supersedes
   `2026-10-14-review-policy.md`.
7. **One journal entry per member for the sprint**, updated as work happens
   (`AGENTS.md`). Decision records are still written for every choice between
   alternatives.
8. **AI tools write code when a member asks for it explicitly**; the member reads it and
   must be able to explain it. Members do not need to touch every part of the system.
9. **Each member chooses the sources for their own rules.** The AI tool's research file
   is a starting point, not an assignment.

## Consequences
- Each member can start their rules file today without waiting for anyone, as long as
  the fact names are agreed first.
- The report cannot show cards as an intermediate artefact; the knowledge-acquisition
  method is: verified source table (research file) → rule with source, justification and
  design choices → examples → cross-review.
- The custom web, the extractors and the LLM shown or mentioned in the proposal are not
  delivered; the report and the final presentation must say so and explain why.
- Hand-written test patients are a weaker test than real models; the Discussion must
  say so.
- Without pull requests there is no review before code reaches `main`; the tests and
  the rule that each member edits only their own files are the safety net.
- The CF scale makes values comparable, but it is still a judgement; the evaluation
  (Q3) shows whether the certainty factors add anything.
