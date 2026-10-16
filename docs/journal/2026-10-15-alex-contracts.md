---
date: 2026-10-15
author: Alex
area: knowledge base, inference engine, docs
task: Propose the contracts for the knowledge base and the inference engine
ai_tool: Claude Code (claude-opus-5-5)
ai_outcome: accepted
human_review: done
decisions: 2026-10-15-knowledge-base-contracts
---

# Knowledge-base and engine contracts (proposal)

## What was done
- Wrote `docs/contracts.md` with three contracts: the fact vocabulary (`facts.json`),
  the rule format (`rules.json`) and the inference engine's input and output, including
  how forward chaining with certainty factors works, a worked example of a two-rule
  chain and the checks the loader must make.
- Recorded the design choices in `docs/decisions/2026-10-15-knowledge-base-contracts.md`.
- Added the contracts to the documentation map (`docs/README.md`).

## Why
- The plan (`docs/plan.md`, pull request #3) requires the contracts before the three
  members work in parallel on 23 Oct. At the kickoff meeting (15 Oct) the team agreed
  to start working after the exams, so the contracts are written now and approved on
  the morning of 23 Oct.
- Alex chose four options proposed by the AI: CF from 0 to 1, AND-only conditions,
  two knowledge-base files and rule examples inside the JSON. See the decision record.
- The prototype scope is still being confirmed (option "B": a minimum of 3 rules with
  one chain, extras if time allows). The professor answered by email on 15 Oct that a
  mockup or a partially working prototype is enough for 27 Oct. The contracts work for
  any number of rules.

## How it was verified
- Every JSON example in `docs/contracts.md` was parsed with Python's `json` module.
- Sources checked by the AI: the DOI of Shortliffe and Buchanan (1975) against Crossref;
  the combination formula, the min rule for AND, the "strength of evidence" product,
  the missing-information criterion and the default answer CF of +1 against the text of
  chapter 11 of Buchanan and Shortliffe (1984); the scikit-learn balanced-accuracy
  sentence against the online user guide.
- Reviewed by Alex on 2026-10-16, accepted without changes. Review by Bernie and
  Chacaraz: in the pull request.

## What we learned
- A **contract** fixes the shape of the data between two parts of a system so they can
  be built in parallel with fake data.
- In MYCIN, an AND of conditions is only as certain as its weakest condition (minimum),
  the rule's CF is multiplied by that premise CF, and two rules supporting the same
  conclusion combine as `CF1 + CF2 * (1 - CF1)`, which never exceeds 1 and does not
  depend on order.
- Arithmetic (a train/test gap) is not reasoning, so it is computed before inference
  instead of being written as a rule.

## AI usage
- Tool: Claude Code (model claude-opus-5-5), used by Alex.
- The AI asked Alex four design questions with a recommendation each; Alex chose the
  recommended option in all four. The AI then verified the sources and wrote all the
  files of this task, including proposals Alex did not choose explicitly (computed
  facts, each rule fires once in file order, the output dict); they are listed in the
  decision record for review.
- Alex reviewed the written files on 2026-10-16 and accepted them without changes.

## Next steps and open questions
- Bernie and Chacaraz review and approve the contracts, at the latest in the team
  session on the morning of Fri 23 Oct.
- In that session each member picks their rule and lists the facts it needs; Alex
  builds the real `facts.json`.
- Alex builds the project skeleton (uv, `doctor_ml` package, pytest), which fixes the
  final location of the knowledge-base files.
- Open: should the engine support negative CFs or "why?" questions after 27 Oct?
