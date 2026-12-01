---
date: 2026-11-10
status: superseded by 2026-12-01-final-sprint-cuts.md
deciders: Alex
---

# One `rules.json`, translated from the knowledge cards by Bernie

## Context
The contracts (`docs/contracts.md`) define the knowledge base as `facts.json` plus one
`rules.json` that holds the rules of the three families. The three members write rules
in parallel, each on their own branch. If all of them append rules to the same file,
Git reports merge conflicts when the pull requests are merged, and the team is still
learning Git. The order of the rules in the file also matters, because the engine fires
them in file order.

## Options considered
1. **One `rules.json`, edited by everyone.** Follows the contract as it is, but causes
   merge conflicts that Alex would have to solve.
2. **One rules file per family.** Each member edits only their own file, so there are no
   conflicts. It requires changing the contract and defining the order in which the
   files are loaded.
3. **One `rules.json`, edited by one person** who translates the knowledge cards (one
   file per card) into JSON. No conflicts and no contract change. Risk: the translator
   ends up being the real author of every rule, and the other members cannot explain
   their own rules in the Q&A.

## Decision
Chosen by Alex on 2026-11-10: **option 3, with Bernie as the translator.**

To limit the risk, the content and the format are separated:

- The **owner of each family decides the rule**: conditions, threshold, certainty factor
  and examples, written in the knowledge card.
- **Bernie only translates** the finished card into `rules.json`, without changing its
  content. The rule's `author` field names the owner of the family.

The split between "who decides" and "who translates" was proposed by the AI tool; Alex
chose the translator.

## Consequences
- The contracts do not change.
- The card template will need a section for the threshold, the certainty factor and the
  examples when cards start to become rules (now it only has an optional *Rule idea*).
- Bernie depends on the cards being complete; a card he cannot translate without asking
  goes back to its author.
- Bernie's workload grows; the weekly tasks must take it into account.
- How certainty factors are chosen is still open (`docs/plan.md`, section 9).
