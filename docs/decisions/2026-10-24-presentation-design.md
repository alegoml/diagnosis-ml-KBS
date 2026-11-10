---
date: 2026-10-24
status: accepted
deciders: Alex
---

# Design and structure of the proposal presentation

## Context
The proposal presentation (27 Oct, 15 min + 5 min Q&A, 15% of the grade) must cover the
statement's content list and is graded on clarity, feasibility and originality,
understanding of expert systems and visual quality. At the go/no-go point (noon,
Sat 24 Oct) no code worked end to end, and the slides had to be ready by Sunday 25 Oct.

## Options considered
**Where to build the slides**
- Bernie's slide template: planned owner, but not ready in time.
- A deck built with Claude (Slides artifact, exports to PPTX and PDF): fastest; every
  member can still edit their slides in the editor. **Chosen.**
- A `.pptx` file generated directly: harder to edit together.

**Visual style**
- Clinical-technical (report-like, light background, one teal accent): matches the
  "doctor" metaphor and projects well. **Chosen.**
- Terminal / hacker (dark, monospace): recalls the CLI but tires the eye in 15 minutes.
- Academic La Salle blue: safe but not memorable.

**Confidence colours**
- Three accessible levels (blue, amber, dark orange), always shown with a word and a
  number: readable for colour-blind viewers and on washed-out projectors. **Chosen.**
- Red/amber/green traffic light: intuitive, but red and green are often confused.

**Speaker split**
- By component only (Alex 7 slides, Chacaraz 3, Bernie 2): unbalanced.
- Balanced (Bernie also presents facts, rules and knowledge acquisition): about 5 min
  each, and each member presents their own area. **Chosen.**

**Prototype**
- Live demo of working code: not possible, nothing ran end to end on 24 Oct.
- Simulated walkthrough of the planned behaviour plus a hand-computed reasoning chain:
  the fallback already accepted in `2026-10-15-prototype-scope-option-b.md`, and the
  professor said a mockup is enough. **Chosen.**

**Roadmap slide** (revisited on 26 Oct, after the "Responsible AI use" slide pushed the
talk to about 15:05)
- Keep the detailed roadmap: concrete, but it promised dates for uncertain features (web
  app, automatic fact extraction).
- A lighter roadmap with priorities (core first, extras if time allows).
- Remove it: the statement does not require a roadmap, and it saves about 30 s.
  **Chosen** by Alex. The plan stays as a prepared Q&A answer.

## Decision
A deck built with Claude, in English (the statement and the IEEE report are in English),
on a small "Doctor ML" design system with a clinical-technical style, accessible
confidence colours, IBM Plex Sans + Mono, a balanced speaker split, a simulated
prototype walkthrough, and no roadmap slide.

## Consequences
- The design system can be reused for the future web interface and the final
  presentation.
- Each member must be able to explain their slides, including the AI-written speaker
  notes, in the Q&A.
- The prototype slide must be presented honestly as planned behaviour; showing working
  code moves to the final delivery.
- The deck and the design system are private artifacts until Alex shares them.
