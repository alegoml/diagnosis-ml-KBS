---
date: 2026-10-14
status: proposed
deciders: Alex (to be confirmed by Bernie and Chacaraz at the kickoff meeting, 15 Oct)
---

# Role split: cross matrix of components and pitfall families

## Context
Three members must work in parallel with few conflicts. Grades are adjusted by peer
evaluation on two criteria (implementation/coding and presentation/report), so every
member needs a visible share of both. The team wants everyone to "touch a bit of
everything" and to learn ML. If the same person writes the rules and designs the test
cases, the evaluation becomes circular.

## Options considered
1. **One component per person** (engine / knowledge base / evaluation). Clear ownership
   and few conflicts, but each member learns less about the rest, and only one person
   deeply understands the ML pitfalls.
2. **One pitfall family per person, end to end** (rules, facts, tests, UI). Everyone
   touches everything, but the shared engine causes conflicts early and each member
   evaluates their own rules.
3. **Cross matrix:** each member owns one technical component **and** one pitfall
   family, and designs the test patients of another member's family.

## Decision
Option 3, with this assignment:

| Member | Component | Writes rules for | Designs test patients for |
|---|---|---|---|
| Alex | Inference engine (and the rule format) | Overfitting | Data leakage |
| Chacaraz | User interface | Data leakage | Misleading metrics |
| Bernie | Evaluation and facts | Misleading metrics | Overfitting |

Pairings balance the load (the heaviest component with the most intuitive family) and
use synergies (understanding metrics helps to evaluate the system).

## Consequences
- All three members study ML pitfalls and write rules, which supports the "understanding
  of domain and knowledge representation" criterion and the Q&A.
- Nobody evaluates their own rules.
- Every member reviews the others' pull requests to understand the whole system.
- Rotating components after 27 Oct remains an open question.
