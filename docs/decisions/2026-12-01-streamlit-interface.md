---
date: 2026-12-01
status: accepted
deciders: Alex, Bernie, Joel
---

# Streamlit web interface, next to the terminal program

## Context
Plan B (`2026-12-01-final-sprint-cuts.md`, point 1) left out the web interface because of
the lack of time. After uploading the terminal program, Joel wanted a more attractive
interface. The course accepts a text or graphical interface, so a web page is optional.
Joel chose Streamlit and reported, on 1 Dec, that Alex and Bernie agree with adding a
web interface.

## Options considered
**Interface**
- **Terminal only:** already works and needs no installation, but it is less attractive.
- **Terminal with colours:** little extra work, but it is still a terminal.
- **Streamlit:** only Python, so there is less code to explain, and it was the team's
  fallback option (`2026-10-14-user-interface.md`). Less design freedom, and it must be
  downloaded. Recommended by the AI tool and **chosen** by Joel.
- **Custom web (HTML, CSS and JavaScript):** full design freedom and nothing to install,
  but more code to write and explain.

**How to install Streamlit** (proposed by the AI tool; Joel saw it when choosing)
- **As a project dependency:** a shorter command, but it changes `pyproject.toml` and
  `uv.lock`, which are not Joel's files, and everyone must download it.
- **Only when it is used** (`uv run --with streamlit==1.67.0`): no changes to those
  files, but the command is longer and `uv run pytest` skips the web tests. The version
  of Streamlit is fixed, but the versions of its own dependencies are not. **Chosen.**

**Number boxes** (chosen by the AI tool while testing the page)
- **`st.number_input`:** has limits and buttons, but in the browser test it changed
  "1,000" samples to 1 without a warning, and an error in another tab was hidden.
- **`st.text_input`, checked by `cli.py`:** the same checks and messages as the
  terminal, and the errors are visible from every tab. **Chosen.**

## Decision
Add a Streamlit page (`src/doctor_ml/web.py`) that reuses the functions of `cli.py`. Keep
the terminal program, also as a backup for the demo. This supersedes "terminal only, no
custom web" in point 1 of `2026-12-01-final-sprint-cuts.md` only for this Streamlit page.
The custom web, the reasoning graph, the fact extractors and the LLM are still left out.

The page uses a light background and a teal accent, like the proposal presentation
(`2026-10-24-presentation-design.md`). That decision lists blue, amber and dark orange as
confidence colours, but not which level each one means. The page uses blue for high,
Streamlit's yellow for moderate and its orange for low, always with the word and the
number. This order and these shades must be checked against the slides.

## Consequences
- Both interfaces check the answers and explain the results in the same way.
- A change in the functions of `cli.py` that the page uses also changes the page.
- The first run needs an internet connection to download Streamlit. Before the demo, run
  the page once on the computer that will be used.
- Joel must be able to explain `web.py`, which was written by the AI tool.
- The owners of the shared documents that say "terminal only" (for example
  `docs/plan.md`, `docs/rubric-checklist.md`, `docs/report-plan.md` and the file table in
  `README.md`) need to update them.
