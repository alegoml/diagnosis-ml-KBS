---
date: 2026-10-24
status: accepted
deciders: Alex
---

# Project name: Doctor ML

## Context
"Doctor ML" was a working name. Before the proposal presentation the team had to decide
whether to keep it, because the name appears on the cover, in the design system and in
every document.

## Options considered
- **Doctor ML**: short, easy to remember, carries the whole medical metaphor (patients,
  diagnosis, report) and gives the system a "voice" that explains itself. Downside: it
  can be read as "ML for doctors" (a web search for the name returns medical ML tools).
- **Model Doctor**: no ambiguity, but longer and less catchy.
- **Dr. Model**: short, but sounds like a joke.
- **ML Checkup**: clear ("a medical check-up of an ML model"), but very close to existing
  tools called MLCheck (arXiv:2105.00741; https://pypi.org/project/mlcheck/), one of
  which also checks for data leakage.

## Decision
Keep **Doctor ML**. The ambiguity is solved by the subtitle ("An expert system that
diagnoses the pitfalls of machine-learning models") and by the first sentence of the
talk; ML Checkup would weaken originality because of the similar existing tools.

## Consequences
- Remove "(working name)" from `AGENTS.md`.
- The Python package keeps the planned name `doctor_ml`.
- The tools found while checking names (MLCheck, Deepchecks:
  https://pypi.org/project/deepchecks/) are candidates for the report's Related Work and a
  likely Q&A question ("how is this different?"). Verify them before citing.
