---
date: 2026-10-14
author: Alex
area: process, docs
task: Project kickoff and documentation system set-up
ai_tool: Claude Code (claude-opus-5-5)
ai_outcome: mixed
human_review: pending
decisions: 2026-10-14-documentation-system, 2026-10-14-shared-ai-instructions, 2026-10-14-prototype-scope
---

# Project kickoff and documentation system set-up

## What was done
- The AI assistant read the project brief and the course statement, summarised its
  understanding, listed risks and asked the team questions.
- Alex answered the questions (see *Why*) and the documentation system was created:
  `AGENTS.md`, `CLAUDE.md`, `docs/README.md`, `docs/journal/` and `docs/decisions/`
  (each with a README and a template), three decision records and this entry.
- Added a `.gitignore` (personal AI settings, Python caches, `.env`, OS files). The AI
  first assumed `.claude/settings.local.json` had been committed; `git ls-files` showed
  it never was (it was ignored by a global setting on Alex's machine), so the project
  `.gitignore` now ignores it for everyone.
- Agreed commit convention: commits are authored by the human who owns the task and
  carry no AI attribution; AI usage is documented in the journal entries. (The first two
  commits of this branch still have an `Assisted-by:` trailer from an earlier version
  of the convention.)

## Why
- No conflicts were found between the brief and the statement.
- Working name: **Doctor ML** (Python package `doctor_ml`, not created yet).
- The course allows AI use if it is documented (reported by Alex).
- Journal granularity: one entry per task.
- Organisation option chosen: "balanced" (Python package, GitHub Flow with pull
  requests, per-task journal plus decision records, shared `AGENTS.md`). The rejected
  alternatives were a lightweight option (scripts, a single shared log, everyone on
  `main`), which would cause merge conflicts, and a complete option (docs website,
  releases, strict tooling), which is too much for 13 days and a team new to Git.
- Details: `docs/decisions/2026-10-14-*.md`.

Risks identified for later work:
- Rule thresholds are design choices, not taken from the cited papers; rules must
  separate the source of the concept from the threshold.
- Evaluation could become circular if the same person writes the rules and designs
  the injected errors.
- Some suggested datasets do not match the binary-classification scope (Bike Sharing is
  regression; Wine is multiclass). Parkinsons (UCI) has several recordings per subject,
  which makes it useful for the "same entity in train and test" leakage.
- The arXiv preprint of Lones (arXiv:2108.02497) and the 2024 *Patterns* article have
  different titles; references must be checked before being cited.

## How it was verified
- Files reviewed by Alex: pending.
- No code was written, so there are no tests yet.

## What we learned
- Expert systems separate the knowledge base (facts and rules) from the inference
  engine; rules that conclude intermediate facts make forward chaining more than a
  checklist.
- MYCIN certainty factors combine two pieces of positive evidence as
  `CF = CF1 + CF2 * (1 - CF1)`, so confidence grows but never exceeds 1.
- Creating one new file per task (instead of editing a shared file) avoids Git merge
  conflicts when several people work in parallel.

## AI usage
- Tool: Claude Code (model claude-opus-5-5), used by Alex.
- The AI read the statement and the brief, proposed three organisation options with a
  recommendation, flagged risks and questions, and wrote all the files listed above.
- Accepted by Alex: the recommended option, per-task journal entries, minimal prototype
  scope. Decided by Alex: the working name and the answers to the AI's questions.
  Changed or rejected: nothing yet; review of the written files is pending.

## Next steps and open questions
- Alex reviews these files and updates `human_review` (and this section if anything changes).
- Add Bernie as a GitHub collaborator (Chacaraz was added on 2026-10-14); decide
  whether to protect `main`.
- Draft the project plan as a team: knowledge-acquisition process (how rules are
  extracted from the sources), milestones and role split.
- Write a short Git guide for the team (branch, commit, pull request, review).
- Choose the 2-3 pitfall families and the interface for the prototype.
