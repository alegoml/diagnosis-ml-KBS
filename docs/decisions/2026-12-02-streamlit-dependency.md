---
date: 2026-12-02
status: accepted
deciders: Alex
---

# Streamlit as a project dependency

## Context
On 1 Dec the Streamlit web page was added without making Streamlit a project
dependency: it was started with `uv run --with streamlit==1.67.0 ...`
(`2026-12-01-streamlit-interface.md`, "How to install Streamlit"). That kept
`pyproject.toml` and `uv.lock` unchanged, but the command was long, the web tests were
skipped by `uv run pytest`, and the versions of Streamlit's own dependencies were not
fixed. The web page will be shown live in the final presentation.

## Options considered
- **Keep `--with`:** no change, but a long command, untested web code in the normal test
  run, and unpinned sub-dependencies that could change before the demo.
- **Add Streamlit to the project dependencies:** `uv sync` installs it, the web tests run
  with everything else, and `uv.lock` fixes every version on macOS and Windows. Everyone
  downloads Streamlit (about 30 packages), even to use only the terminal.

## Decision
Chosen by Alex on 2026-12-02: **add `streamlit==1.67.0` to the project dependencies.**
This supersedes the "How to install Streamlit" choice of
`2026-12-01-streamlit-interface.md`; the rest of that decision stays.

## Consequences
- Start the web page with `uv run streamlit run src/doctor_ml/web.py` (README). The old
  `--with` command still works.
- `uv run pytest` now also runs the web tests (266 tests pass on 2 Dec).
- Before the demo, run `uv sync` once with an internet connection.
- Joel's docstring in `web.py` still shows the `--with` command; he can update it.
