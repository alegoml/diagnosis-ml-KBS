---
date: 2026-10-14
status: accepted
deciders: Alex
---

# User interface: custom web after the prototype, engine fully separated

## Context
The team wants an attractive interface for the presentations and the portfolio. Usability
is 10% of the final grade. The team has little web-development experience but plans to
use AI assistance. Time before 27 Oct is very limited.

## Options considered
1. **Streamlit:** web page generated from Python only. Fast to build and easy to publish,
   but limited control over the design.
2. **NiceGUI / Gradio:** similar Python-only libraries; a bit more control (NiceGUI) or
   oriented to model demos (Gradio). Smaller communities.
3. **Custom web** (Python backend + HTML/CSS/JavaScript frontend): full design freedom,
   but requires learning web technologies and takes more time.
4. **Terminal only:** simplest, but not attractive enough for the final presentation.

## Decision
- **Prototype (27 Oct):** terminal program; the future web is shown as a mockup in the
  slides.
- **Final system:** custom web built with AI assistance, including a **graph of the
  reasoning** (facts → rules → conclusions with certainty factors), confidence bars and
  expandable sources.
- **The inference engine is strictly separated from any interface.** If the custom web
  turns out to be too costly, the team falls back to Streamlit without touching the engine.

## Consequences
- The engine's input/output format (contract 2 in `docs/plan.md`) must be designed so a
  web backend can call it directly.
- Whoever builds the web must be able to explain the AI-generated code in the Q&A.
- The fallback decision should be taken early (target: mid-November) if the web is not
  progressing.
