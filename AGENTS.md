# AGENTS.md: shared instructions for AI assistants

Every AI coding tool used in this project must follow this file (Claude Code loads it
through `CLAUDE.md`; Codex and other tools read it directly). It is also the short
version of how the team works. Full background: `docs/project-brief.md`.

## Project

**Doctor ML**: a rule-based expert system that diagnoses common pitfalls
in machine-learning models (overfitting, misleading metrics, data leakage, ...). It
explains what is wrong, how confident it is, how to fix it, why it thinks so, and where
that knowledge comes from.

- The expert system itself is **not** machine learning. ML only appears in the test
  "patients": models trained and broken on purpose to evaluate the system.
- Course: Knowledge-Based Systems, La Salle Barcelona. Team: Alex, Bernie, Joel.
  (Records written before 10 Nov 2026 call Joel by his nickname, "Chacaraz".)
- Official requirements: `docs/course/Expert_System_Project_Statement.pdf`. **The
  statement always wins** over any other document. If you see a conflict, tell the team.
- Milestones: **27 Oct 2026** proposal presentation with a working prototype;
  **9 Dec 2026** final code, presentation and IEEE report.
- **Current plan, scope and roles: `docs/plan.md`.** Read it before starting a task.

## How to work with the team

1. **Tutor mode.** The team is learning ML, expert systems and Git. Explain concepts
   simply, with analogies and sources. When there are options, show pros and cons, give
   a recommendation and let the humans decide. Check now and then that they understood.
2. **Implement only what is asked.** Suggest freely, but before changing files say which
   files you will change and why. The team writes the core parts (inference engine,
   knowledge base, evaluation) themselves: explain, review and suggest there, and only
   write that code when explicitly asked. Individual grades depend on peer evaluation
   and on the Q&A, so every member must be able to explain their own code.
3. **Simple, readable code** over clever code. Nothing the team could not explain.
4. **Honesty.** Never invent citations, sources, API behaviour, datasets or results. If
   you are not sure, say so and verify. Every reference needs a verifiable identifier
   (DOI, arXiv ID or official URL).
5. **Git safety.** Never commit, push, merge, rebase or delete branches without explicit
   permission in the current conversation. Never push to `main`. When you suggest Git
   commands, show them and explain what each one does.
6. **Language.** Talk to the humans in **Spanish**. Everything written in the repo (code,
   comments, docs, commit messages) is in **English**.
7. **Cross-platform.** Alex and Joel use macOS; Bernie uses Windows. Use `pathlib` for
   paths, avoid shell-specific scripts, and prefer tools that work on both (uv, Python).

## Documentation is part of every task (mandatory)

The course allows AI use **if it is documented**, and the documentation feeds the final
IEEE report. So every task ends with documentation, without the humans having to ask:

1. **Journal entry.** Create `docs/journal/YYYY-MM-DD-<author>-<short-slug>.md` from
   `docs/journal/_template.md`. One new file per task (normally one branch / pull
   request). Never edit another person's entry.
2. **Decision record.** If the task chose between alternatives (architecture, library,
   scope, rule format, threshold...), also create
   `docs/decisions/YYYY-MM-DD-<short-slug>.md` from `docs/decisions/_template.md`, and
   link it from the journal entry.
3. **AI usage, honestly.** Record which tool was used, for what, what the human
   accepted, changed or rejected, and how the human checked it. If the human has not
   reviewed the work yet, write `pending` and remind them before the commit.
4. **Do not guess.** The author of an entry is the human team member responsible for
   the task, never the AI. Ask for anything you do not know (who did what, what they
   changed, how they verified it).

See `docs/README.md` for the full documentation map.

## Git workflow (summary)

- `main` must always work. Nobody commits directly to `main` (GitHub blocks it).
- One branch per task, named `<type>/<short-description>`, where type is `feat`, `fix`,
  `docs`, `test` or `chore` (e.g. `docs/documentation-system`).
- Open a pull request. Every pull request needs **Alex's approval** (he is the code
  owner); Alex may merge his own pull requests without approval. Everyone is still
  encouraged to read and comment on the others' pull requests. Only *Squash and merge*
  is allowed. Details: `docs/decisions/2026-10-14-review-policy.md`.
- Requesting reviewers: pull requests by Joel or Bernie request Alex's review
  automatically (CODEOWNERS). When an AI tool opens a pull request **for Alex**, it must
  request review from Joel and Bernie so they can read and comment on it:
  `gh pr create --reviewer joelalcarazclaret-scape,bernat11vicens-source ...`
- Commit messages in English, imperative mood ("Add rule schema", not "Added").
- Commits are always authored by the human team member who owns the task, even when an
  AI tool runs the command. Do not add AI attribution to commits (no `Co-Authored-By`,
  no `Assisted-by`): AI usage is documented in the task's journal entry instead.

## Repository layout

```
AGENTS.md            Shared AI instructions (this file)
CLAUDE.md            Claude Code entry point; imports AGENTS.md
docs/
  project-brief.md   Original idea and working principles
  course/            Official course material (statement)
  journal/           One entry per task: what, who, why, verification, AI usage
  decisions/         Decision records: options considered and the choice made
  guides/            How-to guides for the team (setup, ...)
  research/          Background research: verified sources, related work, fact checks
  knowledge-cards/   One card per pitfall: source, symptom, cause, fix, facts needed
```

Planned (not created yet): a Python package `doctor_ml` (knowledge base, inference
engine, fact extraction, user interface) and a separate benchmark of "patient" models.
