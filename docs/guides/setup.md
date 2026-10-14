# Setup guide: from zero to your first pull request

Follow this once on your own computer. Estimated time: 20-30 minutes.
Commands go in **Terminal** (macOS) or **PowerShell** (Windows).

## 0. Get access to the repository

The repository owner (Alex) invites you in *Settings → Collaborators → Add people*.
Accept the invitation from the email or at
https://github.com/alegoml/diagnosis-ml-KBS/invitations

## 1. Install Git

- **macOS:** `xcode-select --install` (installs Git with Apple's developer tools).
- **Windows:** download **Git for Windows** from https://git-scm.com/download/win and
  install it with the default options (it includes Git Bash and a credential manager).

Check: `git --version` prints a version number.

## 2. Tell Git who you are (once per computer)

```bash
git config --global user.name "Your Name Surname"
git config --global user.email "your-email@example.com"
git config --global pull.ff only
```

- **The email must be registered in your GitHub account** (*GitHub → Settings →
  Emails*). Otherwise your commits are not linked to your profile and do not count as
  your contributions.
- `pull.ff only` makes `git pull` stop with a clear message instead of silently mixing
  histories when something unexpected happened. The safest option for beginners.

## 3. Connect your computer to GitHub

We use the **GitHub CLI** (`gh`), which also lets you create pull requests from the
terminal.

- **macOS:** install Homebrew (copy the command from https://brew.sh), then
  `brew install gh`.
- **Windows:** `winget install --id GitHub.cli -e`, then close and reopen PowerShell.

Then, on both systems:

```bash
gh auth login
```

Answer: **GitHub.com → HTTPS → Yes** (authenticate Git with your GitHub credentials)
**→ Login with a web browser**, and paste the code it shows into the browser.

## 4. Download the project (clone)

```bash
cd ~/Documents          # or any folder you prefer
git clone https://github.com/alegoml/diagnosis-ml-KBS.git
cd diagnosis-ml-KBS
```

Check: `git log --oneline` shows the commit
`Add documentation system and shared AI instructions (#1)`.

To open the project in VS Code, run `code .` inside the project folder (`.` means "this
folder"). If you get `command not found: code` on macOS: open VS Code, press
`Cmd + Shift + P`, run **Shell Command: Install 'code' command in PATH**, and reopen the
terminal. Alternatively use *File → Open Folder…*. Always open the **project folder**,
not a single file, so that Git and your AI tool see the whole repository.

## 5. Install uv (the project's Python manager)

uv installs the right Python version by itself; you do not need to install Python
manually.

- **macOS:** `brew install uv`
- **Windows:** `winget install --id astral-sh.uv -e`, then reopen PowerShell.

Check: `uv --version`.

## 6. Install your AI coding tool

Always start it **from inside the project folder**: that is how it finds `CLAUDE.md` /
`AGENTS.md`, the shared rules of the team.

**Claude Code**

- **macOS:** `curl -fsSL https://claude.ai/install.sh | bash`
- **Windows (PowerShell):** `irm https://claude.ai/install.ps1 | iex`
- Run `claude` inside the project folder and log in with your account.
- Optional (tutor-style explanations): inside Claude Code, run `/output-style` and choose
  **Explanatory**. It is saved only on your computer.

**Codex**

- Follow the official instructions at https://github.com/openai/codex. Check what they
  currently recommend for **Windows** (native, WSL or the VS Code extension); we have not
  verified it ourselves.
- Start it inside the project folder.

## 7. Check that your AI knows the project rules

Inside the project folder, ask your AI tool:

> "What rules do you have to follow in this project about Git and documentation?"

It should mention: no commits without permission, never push to `main`, talk in Spanish
and write the repo in English, and create a `docs/journal/` entry for every task. If it
does not, it has not read `AGENTS.md`: tell the team.

## 8. Your first pull request (practice)

Practise the whole cycle with something harmless: document your own setup.

```bash
git switch main && git pull              # go to main and get the latest changes
git switch -c docs/setup-<yourname>      # create your branch for this task
```

1. Ask your AI tool: *"Create my journal entry about setting up my environment"*. It
   should create `docs/journal/YYYY-MM-DD-<yourname>-setup.md`. Read it and fix anything
   that is not true.
2. Save and upload:
   ```bash
   git add docs/journal/
   git commit -m "Add setup journal entry for <yourname>"
   git push -u origin docs/setup-<yourname>
   ```
3. Open the pull request on GitHub (the link appears in the `git push` output). You do
   **not** need to add a reviewer: GitHub requests Alex's review automatically (he is
   the code owner, see `.github/CODEOWNERS`), and his approval is required to merge.
   You may also add the other teammate so they can read and comment.
4. After Alex approves: **Squash and merge** (the only option allowed; the branch is
   deleted automatically). Locally: `git switch main && git pull`.

Note: `main` is protected. `git push` to `main` is rejected by GitHub; always work on a
branch.

## Daily routine

`git clone` is done only once. After that, `git pull` downloads only the new changes.

```bash
git status                     # first thing: which branch am I on? unsaved changes?
```

**Starting a new task:** always start from an up-to-date `main`.

```bash
git switch main && git pull    # get what teammates have merged
git switch -c feat/my-task     # create your branch from that fresh main
```

**Continuing a task:** stay on your branch (`git switch feat/my-task`). Only if you need
something that was merged into `main` meanwhile, bring it into your branch:

```bash
git switch main && git pull    # update main
git switch feat/my-task        # back to your branch
git merge main                 # bring main's new changes into your branch
```

## Troubleshooting

- **`git pull` says "Not possible to fast-forward"**: someone (maybe you) committed on
  `main`. Do not force anything; ask the team.
- **Whole files appear as modified without changes (Windows)**: line-ending problem.
  The repository's `.gitattributes` should prevent it; ask the team if it happens.
- **Your commits on GitHub show a grey avatar**: the email from step 2 is not in your
  GitHub account. Add it in *Settings → Emails*.
