---
date: 2026-10-14
status: superseded by 2026-10-14-reduced-prototype-scope
deciders: Alex
---

# Minimal scope for the 27 October prototype

## Context
The proposal presentation on 27 Oct 2026 (15% of the grade) must include a prototype.
On 14 Oct there are 13 days left, the team is new to ML and Git, and roles are not yet
assigned. The final deliverable is due on 9 Dec 2026, so most features can wait.

## Options considered
1. **Minimal but real expert system:** a small knowledge base, a working inference
   engine and a simple interface. Shows the expert-system principles the proposal is
   evaluated on, with low risk of not finishing.
2. **Ambitious prototype:** add automatic fact extraction from models and data and a
   first evaluation on real datasets. More impressive, but high risk of an unfinished or
   unexplained prototype.
3. **Mock-up only** (slides or a fake interface). Lowest effort, but it would not
   demonstrate reasoning, which the statement asks for.

## Decision
Option 1, without going beyond it:
- About 10 rules from 2-3 pitfall families (to be chosen by the team), each with a
  source and a justification, stored in a knowledge-base file.
- Forward chaining with certainty factors (MYCIN-style), including at least one rule
  that concludes an intermediate fact used by another rule (real chaining).
- Facts entered through a short questionnaire (no automatic extraction yet).
- "Why?" and "how?" explanations.
- A simple interface (command line or Streamlit, to be decided).

## Consequences
- Automatic fact extraction, the patient benchmark and the LLM option are planned for
  after 27 Oct. The proposal presents them as the plan, together with the evaluation plan.
- Rule thresholds (e.g. "large" train/test gap) are our own design choices, not taken
  from the sources; each rule must say so explicitly.
