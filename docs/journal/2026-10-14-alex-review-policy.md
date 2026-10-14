---
date: 2026-10-14
author: Alex
area: process, tooling
task: Protect main on GitHub and define who approves pull requests
ai_tool: Claude Code (claude-opus-5-5)
ai_outcome: modified
human_review: pending
decisions: 2026-10-14-review-policy
---

# Protection of `main` and review policy

## What was done
- Alex created the GitHub ruleset `protect-main` through the web interface (no
  deletion, no force push, pull request with 1 approval, resolved conversations, squash
  only) and changed the pull-request settings (squash only, auto-delete branches).
- The AI then updated the ruleset through the GitHub API: added the *Repository admin*
  role as a pull-request-only bypass and enabled "require review from code owners".
- Added `.github/CODEOWNERS` (`* @alegoml`), the decision record and an update of the
  Git workflow section in `AGENTS.md`.
- Reviewer requests: GitHub requests Alex automatically on his teammates' pull requests
  (CODEOWNERS), but nobody on Alex's own. `AGENTS.md` now tells AI tools to request
  Chacaraz and Bernie when opening a pull request for Alex (reading and commenting only;
  their approval does not unblock merges). Adding them to CODEOWNERS was rejected
  because it would make their approval count.

## Why
The AI checked the repository and found that `main` was not protected: pull requests
were only a convention. Alex has GitHub Pro (Student Developer Pack), so protection is
available in the private repository. Alex wanted to be the only approver while being
able to merge his own pull requests. Options and trade-offs are in the decision record.

## How it was verified
- `gh api .../branches/main/protection` and `.../rulesets` before: no protection.
- After Alex's web configuration and the AI's API update, `gh api .../rulesets/<id>`
  shows: bypass `RepositoryRole 5` (admin) in `pull_request` mode,
  `require_code_owner_review: true`, `required_approving_review_count: 1`,
  `allowed_merge_methods: ["squash"]`.
- Repository roles checked: Alex `admin`, Joel `write`, so the bypass only applies to Alex.
- The code-owner requirement takes effect once `.github/CODEOWNERS` is on `main`
  (GitHub reads it from the base branch).

## What we learned
- Branch protection on private repositories requires a paid plan (GitHub Pro is free
  with the Student Developer Pack).
- GitHub never lets the author of a pull request approve it; "the owner approves
  everything" therefore needs two pieces: CODEOWNERS for the others' pull requests and a
  bypass for the owner's own pull requests.
- A convention (written rule) explains *why*; a protection (enforced rule) guarantees
  it is followed.

## AI usage
- Tool: Claude Code (model claude-opus-5-5), used by Alex.
- The AI found the missing protection, explained the options and gave web
  instructions, which Alex followed. Alex then changed the AI's recommendation
  (everyone needs an approval, no bypass) to "only Alex approves; Alex merges his own".
  The AI implemented that through the API and wrote the files of this pull request.
- Review of the written files: pending.

## Next steps and open questions
- Merge this pull request (Alex can merge it without approval thanks to the bypass).
- Update the setup guide (pull request #2): reviewers should be Alex, not "a teammate".
- Revisit the policy if Alex becomes a bottleneck on 23-25 Oct.
