---
date: 2026-10-14
status: superseded by 2026-10-15-prototype-scope-option-b
deciders: Alex
---

# Reduced scope for the 27 October prototype

Supersedes `2026-10-14-prototype-scope`.

## Context
The first scope decision (about 10 rules, interface undecided) was taken before knowing
the team's availability: 4-8 hours per person per week, with exams until Thursday
22 Oct. Most of the prototype work must therefore happen on Fri 23 - Sun 25 Oct. The
proposal presentation evaluates the idea (clarity, feasibility, understanding of expert
systems, visual quality) more than the code.

## Options considered
1. **Keep the first scope** (about 10 rules, web or Streamlit interface, 3 demo
   patients). Too much work for three days.
2. **Very simple prototype that reasons, in the terminal,** with the future web shown as
   a mockup. Feasible, demonstrates the expert-system principles, and the terminal
   program stays useful afterwards for testing the engine.
3. **Slides only, no prototype.** The statement requires a prototype.

## Decision
Option 2: 3 pitfall families (overfitting, misleading metrics, data leakage) with
2 rules each (6 rules), at least one chain through an intermediate fact; forward
chaining with certainty factors and a "how" trace; a terminal program; 2 demo cases and
a backup video of the demo. Details in `docs/plan.md`.

## Consequences
- Contracts (rule format, engine input/output) and the project skeleton must be ready
  before the exams, so the three members can work in parallel on Fri 23 Oct.
- The custom web interface is presented as a mockup and built after 27 Oct
  (see `2026-10-14-user-interface`).
