---
date: 2026-11-10
author: Alex
area: planning, knowledge-base, documentation
task: Restart the project after the proposal - team workflow, plan until 9 Dec and knowledge-card template
ai_tool: Claude Code
ai_outcome: accepted with changes
human_review: pending
decisions: 2026-11-10-team-workflow-and-plan-b, 2026-11-10-rules-file-integration
---

# Team workflow, updated plan and knowledge-card template

## What was done
- New folder `docs/knowledge-cards/` with a card template (`_template.md`) and a short
  README: what a card is, how to write one and when it is done.
- `docs/plan.md` updated: calendar from 10 Nov to the final delivery on 9 Dec, plan B
  (scope cut) with its checkpoint, tasks assigned in the group chat and delivered by
  pull request, weekly rhythm, risks and open questions. The 27 Oct prototype section is
  marked as closed.
- Two decision records: `2026-11-10-team-workflow-and-plan-b.md` and
  `2026-11-10-rules-file-integration.md`.
- `docs/README.md` and `AGENTS.md`: new folder added; `plan.md` is now edited only by
  Alex.
- The living documents (`AGENTS.md`, `docs/plan.md`, `docs/contracts.md`) now say "Joel"
  instead of his nickname "Chacaraz". Older journal entries and decision records were
  not changed.
- A message for the group chat (in Spanish) with the first task for Bernie and Joel:
  three knowledge cards of their family by Sun 15 Nov.

## Why
Nobody worked on the project between 27 Oct and 10 Nov, and there is no code yet. The
calendar in the plan had expired, and Bernie and Joel needed a small, concrete first
task. Decisions and alternatives:
- Full scope with a plan B, tasks by chat, plan edited only by Alex:
  `../decisions/2026-11-10-team-workflow-and-plan-b.md`.
- One `rules.json` translated from the cards by Bernie, while the owner of each family
  decides the content of the rule: `../decisions/2026-11-10-rules-file-integration.md`.
- Each member works on their own branch created from `main`, not on a shared branch or
  on sub-branches: with *Squash and merge*, branches created from another branch cause
  conflicts that are hard to solve for beginners. Cards are one file each, so parallel
  branches do not collide.

## How it was verified
- Documentation only; there is no code to test.
- The template sections were compared with the fields of `rules.json` and `facts.json`
  in `docs/contracts.md`, so that a card can later become a rule.
- Pending: Alex reads the full diff of `docs/plan.md` and the two decision records.

## What we learned
- A knowledge card is the step between a source and a rule: it keeps what the source
  says apart from what we choose (thresholds and certainty factors).
- Sources almost never give certainty factors. They are the judgement of whoever writes
  the rule, as in MYCIN, and each rule must say so in `design_choices`.
- Why sub-branches and squash merges do not mix well, and why one file per card avoids
  merge conflicts.

## AI usage
Claude Code (Fable 5) proposed the card template, drafted the plan update, both decision
records, the chat message and this entry, and explained the branch options and how
rules and certainty factors are obtained.
- Accepted by Alex: the template as proposed; one branch per person from `main`.
- Decided by Alex, against the AI's recommendation: a single `rules.json` (the AI
  preferred one file per family) with Bernie as translator.
- Changed by Alex: "Joel" instead of "Chacaraz"; the checkpoint date and the meeting day
  stay open instead of being fixed now.
- Proposed by the AI and not yet reviewed by Alex: the week-by-week split of tasks from
  16 Nov in `docs/plan.md`, and the rule "the owner decides, Bernie only translates".
- The AI also suggested a common scale of certainty factors (1.0 / 0.8 / 0.6 / 0.4). It
  is **not** adopted and comes from no source; it is listed as an open question.
- Human check: pending (see *How it was verified*).

## Next steps and open questions
- Alex: write the example overfitting card (separate pull request).
- Alex: send the chat message once this pull request is merged.
- Bernie and Joel: three cards each by Sun 15 Nov.
- Alex: project skeleton in `chore/project-skeleton`.
- Open: checkpoint date, meeting day, exam dates, how certainty factors are chosen.
