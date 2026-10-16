---
date: 2026-10-15
status: accepted
deciders: Alex, Bernie, Chacaraz (kickoff meeting, 15 Oct)
---

# Prototype for 27 October: minimum that reasons, mockup as fallback

Supersedes `2026-10-14-reduced-prototype-scope`.

## Context
- The previous decision planned 6 rules (2 per family) for 27 Oct.
- Alex asked the professor by email what level of prototype is expected. The answer
  (15 Oct): "Just a mock up just to see how it will work could be a partially working
  prototype". A mockup or a partially working prototype is therefore enough.
- At the kickoff meeting (15 Oct) the team agreed to start working on Fri 23 Oct, after
  the exams. Before that, only Alex prepares the project skeleton. This leaves about two
  days of work (Fri 23 and Sat 24) before the slides on Sun 25.

## Options considered
1. **Keep the 6-rule prototype.** The most complete demo, but everything depends on two
   days of work right after the exams.
2. **Option B: a minimum that reasons, with extras and a fallback.** Minimum: one rule
   per family plus, if needed, one rule concluding an intermediate fact (3-4 rules),
   forward chaining with certainty factors, terminal output. Extras if time allows.
   Mockup if the minimum does not work in time. Shows real reasoning, which is the best
   evidence of "understanding of expert systems principles", with a fallback the
   professor has accepted.
3. **Mockup only.** Almost no work before 27 Oct, but it only postpones the engine,
   which is needed for the final delivery anyway, and it shows no real reasoning.

## Decision
Option 2 (option B), chosen by Alex and confirmed by the team at the kickoff meeting.
The switch to the fallback is decided at a fixed time: **noon on Sat 24 Oct**. If the
minimum works end to end, the team continues with option B; otherwise it prepares the
mockup. Details in `docs/plan.md`, section 5.

## Consequences
- The morning of Fri 23 Oct (all together) is the bottleneck: approving the contracts,
  choosing one rule each and building `facts.json` must happen before anyone writes
  rules.
- The contracts (pull request #6) are approved on 23 Oct instead of 18 Oct.
- The "how" trace in the terminal, the second demo case and the demo video become
  extras, not requirements.
