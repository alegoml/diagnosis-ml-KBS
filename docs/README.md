# Documentation map

| Path | What it contains | Who writes it |
|---|---|---|
| `project-brief.md` | Original idea and working principles (written before any code) | Team |
| `plan.md` | Current plan: scope, architecture, roles, calendar, risks. Kept up to date. | Alex (the others propose changes in the group chat) |
| `contracts.md` | Formats every part of the system relies on: facts, rules, engine input/output | Alex proposes; whole team approves |
| `rubric-checklist.md` | The professor's grading rubric and paper-guide penalties as a checklist: what each top grade asks and what we do about it | Alex |
| `knowledge-base-design.md` | Every rule before it becomes JSON: conditions, conclusion, chosen source and why, quote, certainty factor; the fact list and the reasoning chains | AI draft; each family owner reviews |
| `report-plan.md` | Requirements and plan for the final IEEE report: framing, future work, bibliography, where the material is | Alex |
| `course/` | Official course material: statement, grading rubric, paper guide. The statement always wins. | Professor |
| `journal/` | One entry per task: what was done, by whom, why, how it was verified, what we learned, AI usage, next steps | The member responsible for the task (with AI help) |
| `decisions/` | Decision records: context, options considered, the choice and its consequences | Whoever takes the decision |
| `guides/` | How-to guides for the team (e.g. `setup.md`: environment set-up on macOS and Windows) | Team |
| [guides/guia-projecte-ca.md](guides/guia-projecte-ca.md) | Living Catalan learning guide requested by Bernie: project concepts, implemented steps, rationale and remaining work. Update this same file as work progresses. | Bernie (with AI help) |
| `research/` | Background research (verified sources, related work, fact checks), dated. Raw material for knowledge cards and the report; check a quote in its source before citing it | Whoever asked for it (often with AI help, stated at the top of each file) |

## Why this structure

- **No merge conflicts.** Every task creates *new* files named by date and author, so
  three people working in parallel never edit the same file.
- **Easy to compile into the IEEE report.** Each journal entry starts with a small
  header of `key: value` lines (date, author, area, AI tool...). A script can collect
  them into tables for the *Methodology* and *Contribution of Authors* sections.
- **Transparent AI use.** The course allows AI if it is documented; every entry says
  which tool helped, what the human accepted, changed or rejected, and how they checked it.

The full rules for AI assistants are in `../AGENTS.md`. The rationale is in
`decisions/2026-10-14-documentation-system.md`.
