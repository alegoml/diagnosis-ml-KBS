---
date: 2026-10-14
status: accepted
deciders: Alex
---

# Documentation system: one journal entry per task plus decision records

## Context
Documentation is a deliverable: the IEEE report needs a methodology, the reasoning
behind design decisions and a *Contribution of Authors* section, and individual grades
are adjusted by peer evaluation. The course allows AI use if it is documented (reported
by Alex). Three people work in parallel, each with their own AI tool, so the system must
not cause merge conflicts and must be easy to compile into the report. Documentation
should happen as part of every task, without having to ask for it.

## Options considered
1. **Single shared log file** (`JOURNAL.md` or `CHANGELOG.md`). Simple, but every task
   edits the same file, so parallel branches conflict constantly.
2. **Git history only** (commit messages and pull request descriptions). No extra files,
   but too short to capture rationale, verification, learning and AI usage, and harder
   to edit once written.
3. **One file per task with a small structured header, plus separate decision records.**
   New files never conflict; the header can be parsed into report tables; decisions get
   their own place with alternatives. Costs a few minutes per task.

## Decision
Option 3. Journal entries live in `docs/journal/` (named `YYYY-MM-DD-<author>-<slug>.md`)
and decision records in `docs/decisions/` (named `YYYY-MM-DD-<slug>.md`). Granularity:
one entry per task, normally one branch / pull request. `AGENTS.md` makes writing them a
mandatory last step for every AI assistant.

## Consequences
- Every pull request should contain a journal entry; reviewers check it.
- A small script to compile the headers into report tables can be written later.
- Bernie and Chacaraz should confirm the format when they first review the repository.
