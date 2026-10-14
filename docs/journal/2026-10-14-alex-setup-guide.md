---
date: 2026-10-14
author: Alex
area: docs, tooling, process
task: Write the environment setup guide and normalise line endings
ai_tool: Claude Code (claude-opus-5-5)
ai_outcome: accepted
human_review: pending
decisions: none
---

# Environment setup guide and line-ending normalisation

## What was done
- Added `docs/guides/setup.md`: step-by-step setup for macOS (Alex, Chacaraz) and
  Windows (Bernie): Git, identity, GitHub CLI authentication, cloning, uv, AI tool
  (Claude Code or Codex), a check that the AI loaded `AGENTS.md`, and a practice pull
  request. Added later in the same pull request: how to open the project in VS Code
  (`code .`) and a "daily routine" section (when to `pull` and how to update a branch
  with `main`). Later still: step 8 updated to the review policy (Alex is requested
  automatically as code owner; `main` is protected; branches are deleted on merge).
- Added `.gitattributes` with `* text=auto` so line endings are stored as LF and
  converted per OS on checkout.
- Updated the documentation map (`docs/README.md`) and the layout in `AGENTS.md`.

## Why
- Bernie (Windows) and Chacaraz (macOS) need to set up their environments; a written
  guide avoids repeating instructions and works for both systems.
- GitHub CLI was chosen for authentication because it works the same on macOS and
  Windows and is also useful to create pull requests. Alternative: Git Credential
  Manager (bundled with Git for Windows), which only covers authentication.
- `pull.ff only` is recommended so that `git pull` fails loudly instead of creating
  unexpected merge commits.
- Without `.gitattributes`, Windows (CRLF) and macOS (LF) line endings could make whole
  files appear modified.

## How it was verified
- `gh api` confirmed that commits authored with `alegoml_@outlook.com` are now linked
  to Alex's GitHub account (user `alegoml`) after he added and verified that email.
- The guide has not been tested on a fresh machine yet: Bernie and Chacaraz will test it
  and report problems.
- Codex installation on Windows was not verified; the guide points to the official
  instructions.

## What we learned
- GitHub links commits to accounts by the author email. Alex had two identities
  (`alegoml_@outlook.com` locally, `agomeezz@outlook.es` on the web), which made the
  squash merge of PR #1 list him as his own co-author. Adding the local email to the
  GitHub account fixed the link, including past commits.
- After a squash merge, `git diff --stat main <branch>` returning nothing confirms that
  no content was lost even though the commit history differs.
- AI coding tools load `CLAUDE.md` / `AGENTS.md` from the folder where they are started.

## AI usage
- Tool: Claude Code (model claude-opus-5-5), used by Alex.
- The AI wrote a Spanish version of the guide in chat, which Alex accepted; then it wrote
  the English version in the repository, `.gitattributes`, the doc updates and this entry.
- Alex provided the facts the AI did not know (who uses Windows, that the email was
  verified). Review of the written files: pending.

## Next steps and open questions
- Invite Bernie as a collaborator; Bernie and Chacaraz follow the guide and do their
  practice pull request.
- Draft the project plan as a team (knowledge acquisition, milestones, role split).
