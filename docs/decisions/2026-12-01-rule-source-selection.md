---
date: 2026-12-01
status: accepted
deciders: Alex
---

# How the source of each rule is chosen

## Context
After the deep research of 1 Dec, the team has about 20 verified sources covering the
three pitfall families (`docs/research/`). Earlier the same day it was decided that each
member would choose their own sources (point 9 of `2026-12-01-final-sprint-cuts.md`);
then Alex said he would choose for everyone, and finally asked the AI tool to choose the
source of every rule "with criteria", documenting why each source was chosen. The rubric
rewards knowledge sources that are "clearly identified, justified" and "high-quality,
relevant, correctly cited academic sources".

## Options considered
1. **A fixed set of 2-3 sources per family**, and every rule of that family must come
   from them. Short bibliography, but some rules would use a weaker source when a
   better one exists for that specific claim.
2. **The best source per rule, chosen by explicit criteria.** Each rule cites the source
   that best supports its specific claim. Stronger and easier to defend rule by rule;
   the bibliography grows a little, which is limited by a "reuse when equally good"
   criterion.
3. **Each member chooses freely.** Fast, but inconsistent and hard to justify in the
   report.

## Decision
Chosen by Alex on 2026-12-01: **option 2**, with the selection done by the AI tool and
reviewed by the owner of each family. Criteria, in order:

1. the claim is stated in the source and the quote was verified in the original;
2. peer-reviewed academic sources before documentation;
3. the strongest evidence level (A, B, C) for that specific claim;
4. the source that talks about the same observable symptom the rule asks about;
5. the version we actually read is named;
6. reuse an already chosen source when two are equally good;
7. excluded: sources read only as abstract or metadata, second-hand numbers, unreviewed
   preprints and weak sources.

Result: 19 rules from 12 sources (9 peer-reviewed journal or conference papers with
data, 1 expert consensus, 1 conference paper of expert reasoning, and the scikit-learn
documentation for three rules). For every rule, `docs/knowledge-base-design.md` gives
the chosen source, the criteria that decided it, the main alternative not chosen, the
verbatim quote and location, and the certainty factor.

## Consequences
- This supersedes point 9 of `2026-12-01-final-sprint-cuts.md`.
- The rules were drafted by the AI tool. Each owner must review their family before the
  rules are written as JSON, and must be able to explain each choice in the Q&A.
- The report's Methodology describes these criteria as the knowledge-acquisition method,
  and the References list contains exactly the sources the rules cite plus the
  background ones.
