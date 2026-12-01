---
date: 2026-10-14
status: superseded by 2026-12-01-final-sprint-cuts.md
deciders: Alex
---

# Protection of `main` and review policy

## Context
Until now, "everything goes through a pull request" was only a convention written in
`AGENTS.md`; GitHub did not enforce it, so an accidental `git push` to `main` (by a
person or an AI tool) would have gone through. The repository is private; Alex has
GitHub Pro through the GitHub Student Developer Pack, which allows protecting branches
in private repositories. Alex, as repository owner, wants to be the one who approves
what enters `main`. GitHub never lets the author of a pull request approve it.

## Options considered
1. **Any teammate approves any pull request** (1 approval, no exceptions). Most
   transparent and no bottleneck, but Alex has to wait for a review of his own work.
2. **Alex merges his own pull requests without approval; the others need 1 approval
   from anyone.** Faster for Alex, but his code enters `main` unreviewed.
3. **Only Alex's approval counts, and Alex merges his own pull requests without
   approval.** Alex controls everything that enters `main`, but he becomes a bottleneck
   (nothing is merged when he is unavailable) and his own code is not reviewed.

## Decision
Option 3, enforced on GitHub:
- Ruleset `protect-main` on the default branch: no deletion, no force push, pull request
  required with 1 approval, review threads must be resolved, only squash merge,
  **review from code owners required**.
- `.github/CODEOWNERS` makes `@alegoml` the owner of every file.
- Bypass list: the *Repository admin* role (only Alex), in **pull-request-only** mode: he
  can merge his own pull requests without approval, but cannot push directly to `main`.
- Repository settings: only squash merging allowed; branches deleted automatically
  after merge.

## Consequences
- Joel (Chacaraz) and Bernie need Alex's approval to merge; their reviews of each other
  are still useful (comments, learning) but do not unblock a merge.
- Risk: during the 23-25 Oct work window, merges depend on Alex being available. If
  this becomes a problem, add another code owner or move to option 1.
- Recommendation (not enforced): Alex still asks a teammate to review his pull requests
  when time allows, so the core code is seen by at least two people (useful for the Q&A
  and for peer evaluation).
