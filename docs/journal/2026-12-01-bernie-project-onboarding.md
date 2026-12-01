---
date: 2026-12-01
author: Bernie
area: onboarding, documentation, environment
task: Synchronize the repository and explain the project and Windows setup
ai_tool: Codex
ai_outcome: pending
human_review: pending
decisions: none
---

# Repository synchronization and project onboarding

## What was done

- Confirmed Bernie as the responsible team member through an explicit user reply.
- Checked that the working tree was clean. The initial branch, `docs/project-plan`,
  tracked a remote branch that no longer existed.
- Ran `git fetch --all --prune`. Git initially needed permission to write its metadata
  and then waited for GitHub authentication; the user confirmed signing in, and the
  fetch completed successfully.
- Switched to `main` and ran `git pull --ff-only origin main`: already up to date at
  `368d4eb` (`Add verified research on pitfall sources, expert-system foundations and
  related systems`). The only fetched remote branch was `origin/main`.
- Read the current plan, contracts, README, setup guide, package configuration,
  Python modules and knowledge-base files to prepare a Spanish project explanation.
- Prepared Windows setup instructions using the repository guide and the official
  uv documentation: https://docs.astral.sh/uv/getting-started/installation/ and
  https://docs.astral.sh/uv/guides/projects/.
- Created local branch `docs/project-onboarding` for this entry. No implementation
  files were changed, and no commit or push was made.

## Why

The user asked to pull the repository, understand the project and learn how to prepare
the environment. The explanation distinguishes the agreed design from implemented
behavior: the current package is a skeleton, not a working diagnostic system.

The user-supplied instructions require a branch and one journal entry per task, while
the fetched instructions allow direct work on main and one journal per final sprint.
This conflict was reported; the explicit instructions supplied in the conversation
were followed. No architecture, dependency or scope decision was made.

## How it was verified

- Git reported a successful pull with `Already up to date`.
- The available Python reports version 3.12.11; `pyproject.toml` requires >=3.12.
- Neither `uv` nor `winget` was found in the agent terminal's PATH. This does not
  establish whether they are installed elsewhere on the computer.
- Called `doctor_ml.cli.main()` directly using Python: it printed
  `Doctor ML: terminal program not implemented yet.`
- Called the existing JSON-list test function directly using Python: it passed.
  The pytest runner was not used, and the uv environment was not installed or tested.
- Confirmed that all four knowledge-base JSON files contain empty lists.
- Inspected the loader, computed-facts and inference functions: they raise
  `NotImplementedError`.

## What we learned

Topics covered: facts versus rules, forward chaining, certainty factors, explanation
traces, the three pitfall families, the final terminal-only scope, Bernie's ownership,
and the purpose of uv, `.venv`, `pyproject.toml` and `uv.lock`.
Bernie's own explanation and confirmation of understanding: pending.

## AI usage

Codex inspected Git and project files, performed the requested synchronization, ran
the checks above, drafted this entry and prepared the explanation and setup commands.
Bernie confirmed task ownership and reported completing GitHub sign-in.
Acceptance, changes or rejection of the explanation and documentation: pending.
Human verification of the setup and AI output: pending.

## Next steps and open questions

- Bernie reviews this entry before any commit.
- Install uv, then run `uv sync`, `uv run doctor-ml` and `uv run pytest` from the
  repository folder. An unimplemented-program message is currently expected.
- Agree the shared fact vocabulary with Alex and Joel before filling `facts.json`.
- Clarify which Git/documentation workflow the team intends to follow, given the
  difference between the supplied instructions and the fetched final-sprint rules.
