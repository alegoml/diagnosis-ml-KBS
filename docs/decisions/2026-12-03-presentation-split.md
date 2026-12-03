---
date: 2026-12-03
status: accepted
deciders: Alex (Bernie and Joel to confirm)
---

# How the final presentation and its preparation are split

## Context
The final presentation (9 Dec) is 20 minutes plus 5 minutes of questions, and the
interview counts towards the implementation and code grades. The team decided that each
member studies one part in depth so that, between the three, the whole system is
understood. Alex asked for a split that is balanced in **study time** (how long it takes
to understand each part, whoever wrote it), not only in presentation minutes. The
frontend code itself does not need to be understood, but how the interfaces connect to
the rest of the system does.

The work was divided into seven study blocks: ML domain, representation, sources and
CF criterion, engine, integration and robustness, evaluation, and context (MYCIN,
related tools, limitations, future work).

## Options considered
- **A. Knowledge / reasoning / validation**, with one member presenting the whole ML
  domain. Matches the rubric, but the domain is the largest block and Alex did not want
  one person to carry all of it.
- **B. One pitfall family plus one cross-cutting part each.** Balanced, but each member
  carries two unrelated topics and the talk repeats one structure three times.
- **C. Following one consultation (input / reasoning / validation).** Easiest talk to
  follow, but it gives Alex both technical parts.
- **A2. Option A with the ML domain split by family**, each family to the member who
  owns its rules.

## Decision
**A2.**
- **Alex:** overfitting, inference engine, MYCIN, related tools and future work.
- **Joel:** data leakage, representation (facts, rules, loader), source selection, and
  integration and robustness. He also runs the demo.
- **Bernie:** misleading metrics, the certainty-factor criterion, evaluation and
  limitations.

The talk runs about 7 minutes per person, with the three families presented together
at the start, one minute each. A2 keeps the balance of option A while no member has to
explain the whole ML domain. A question about one family is answered by the member who
wrote its rules.

## Consequences
- Before 9 Dec, each member explains their part to the other two, with the code open.
- Everyone also studies a common core: the path of one consultation, one example per
  family, the key numbers and the main limitations.
- The analysis, the 20-minute script and the likely questions with their owners are in
  the team's shared page "Doctor ML a fondo" (outside the repository).
