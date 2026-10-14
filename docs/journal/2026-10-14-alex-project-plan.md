---
date: 2026-10-14
author: Alex
area: process, docs
task: Draft the project plan (scope, architecture, roles, calendar)
ai_tool: Claude Code (claude-opus-5-5)
ai_outcome: mixed
human_review: pending
decisions: 2026-10-14-reduced-prototype-scope, 2026-10-14-user-interface, 2026-10-14-role-split
---

# Project plan, first version

## What was done
- Wrote `docs/plan.md`: goal and pitfall families, architecture, knowledge-acquisition
  process, roles, prototype scope, calendar until 9 Dec, coordination, risks and open
  questions.
- Recorded three decisions (reduced prototype scope, user interface, role split) and
  marked the first scope decision as superseded.
- Linked the plan from `AGENTS.md` and `docs/README.md`.

## Why
The plan was built in a conversation between Alex and the AI, block by block:
- **Families:** the AI recommended 3 families (overfitting, misleading metrics, data
  leakage) over 2, so the demo includes leakage; Alex agreed.
- **Interface:** the AI recommended Streamlit. Alex preferred a custom web built with AI
  help, with strict separation from the engine and Streamlit as fallback; he also liked
  the AI's idea of drawing the reasoning as a graph.
- **Roles:** the AI proposed one component per person; Alex wanted everyone to touch a
  bit of everything, so the AI proposed the cross matrix, which Alex accepted and filled
  with names (Alex: engine, Chacaraz: interface, Bernie: evaluation).
- **Calendar and scope:** the AI's first calendar was too heavy. With the real
  availability (4-8 h/week, exams until 22 Oct) the prototype was reduced to 6 rules in
  a terminal program, with most of the work on 23-25 Oct.

## How it was verified
- Dates checked against the statement (27 Oct proposal, 9 Dec 11:30 delivery).
- The plan has not been reviewed by Bernie and Chacaraz yet: it will be discussed at the
  kickoff meeting on 15 Oct and in this pull request.

## What we learned
- **Contracts first:** agreeing on the rule format and on the engine's input/output lets
  three people build their parts in parallel using fake data (mocks).
- **MYCIN used backward chaining**, which naturally answers "why are you asking this?".
  Our "ask only what is needed" idea fits that style; a hybrid (forward chaining that
  asks for the missing condition of the most promising rule) is an option for the engine.
- A plan should be adjusted to the real number of hours, not to the ideal scope.

## AI usage
- Tool: Claude Code (model claude-opus-5-5), used by Alex.
- The AI proposed the structure, options and recommendations of every block and wrote
  all the files of this task.
- Alex changed: the interface (custom web instead of Streamlit), the role structure
  (cross matrix after asking that everyone touches everything), the calendar (exams until
  22 Oct, main window 23-25 Oct) and the scope ("very, very simple" prototype).
- Alex decided the role assignment. Review of the written files: pending.

## Next steps and open questions
- Kickoff meeting (15 Oct): confirm plan, roles and calendar; decide who builds the
  project skeleton; then set `2026-10-14-role-split` to `accepted` or update it.
- Alex: propose the rule JSON format and the engine input/output before the exams.
- Open: rotating components after 27 Oct; exams in late November / early December.
