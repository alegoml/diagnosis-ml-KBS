# Setup guide: from zero to your first push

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

We use the **GitHub CLI** (`gh`) only to log in to GitHub once, so that `git push`
works without typing a password.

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

## 8. Run the project

```bash
uv sync            # creates .venv and installs the project and pytest
uv run doctor-ml   # starts the terminal program
uv run pytest      # runs the tests
```

## Daily routine (final sprint: no branches, no pull requests)

Since 1 Dec everyone works directly on `main` and edits **only their own files** (the
table in `README.md`). Because nobody touches the same lines, Git can always join the
work of the three of you automatically.

```bash
git switch main                # make sure you are on main
git pull                       # 1. get what the others pushed
# ... work on YOUR files ...
uv run pytest                  # 2. check that nothing is broken
git add <your files>           # 3. choose what to save (never "git add ." blindly)
git commit -m "Add overfitting rules OVF-01 and OVF-02"
git pull --rebase              # 4. get the others' new commits and put yours on top
git push                       # 5. upload
```

- `git pull --rebase` is needed in step 4 because the others may have pushed while you
  were working. It downloads their commits and replays yours after them, so the history
  stays a straight line.
- If `git push` is rejected with "fetch first" or "non-fast-forward", someone pushed in
  the meantime: repeat steps 4 and 5.
- GitHub blocks force-pushes (`git push --force`) and deleting `main`. Never try them.

## Troubleshooting

- **`git pull` says "Not possible to fast-forward"**: you have local commits and the
  others pushed new ones. Run `git pull --rebase` instead. If it reports a conflict,
  someone edited your file: run `git rebase --abort` and ask the team.
- **Whole files appear as modified without changes (Windows)**: line-ending problem.
  The repository's `.gitattributes` should prevent it; ask the team if it happens.
- **Your commits on GitHub show a grey avatar**: the email from step 2 is not in your
  GitHub account. Add it in *Settings → Emails*.
