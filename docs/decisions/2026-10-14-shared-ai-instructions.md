---
date: 2026-10-14
status: accepted
deciders: Alex
---

# Shared AI instructions in AGENTS.md

## Context
Alex and Chacaraz use Claude Code; Bernie will probably use Codex. All AI tools must
follow the same working principles (tutor mode, Git safety, honesty about sources,
mandatory documentation). Claude Code reads `CLAUDE.md`; Codex reads `AGENTS.md`.

## Options considered
1. **Separate files per tool** (`CLAUDE.md`, `AGENTS.md`, ...) with duplicated content.
   Works everywhere, but the copies drift apart over time.
2. **`AGENTS.md` as the single source, `CLAUDE.md` importing it** with Claude Code's
   `@path` import syntax. One place to edit; tool-specific notes can still be added.
3. **Instructions only in the project brief.** No tool loads it automatically, so the
   rules would be forgotten.

## Decision
Option 2. `AGENTS.md` holds all shared rules; `CLAUDE.md` contains `@AGENTS.md` plus,
if ever needed, Claude-specific notes only.

## Consequences
- Any change to the working rules goes to `AGENTS.md`, through a pull request, so the
  whole team sees it.
- If a new tool joins (Cursor, Copilot...), check how it loads project instructions and
  point it to `AGENTS.md`.
