# Project journal

One entry per task (normally one branch / pull request). Entries are the raw material for
the IEEE report: methodology, results, author contributions and AI-usage statement.

## How to add an entry

1. Copy `_template.md` to `YYYY-MM-DD-<author>-<short-slug>.md`
   (e.g. `2026-10-20-bernie-rule-schema.md`). Use lowercase and hyphens.
2. Fill the header and every section. Write "None" rather than deleting a section.
3. Commit it in the same branch as the work it describes.

## Rules

- **One new file per task.** Never edit someone else's entry; if something changes
  later, write a new entry that refers to the old one.
- **The author is a human**: the team member responsible for the task. AI tools are
  recorded in the `ai_tool` field, never as authors.
- **Be honest about AI use.** Say what the AI produced and what you accepted, changed or
  rejected. If you have not reviewed it yet, write `pending` and update it before merging.
- **Write in English** (the team talks in Spanish, the repo is in English).

## Header fields

Keep every field on one line as `key: value`, so a simple script can parse them.

| Field | Meaning | Example |
|---|---|---|
| `date` | Day the task was finished | `2026-10-14` |
| `author` | Responsible team member(s), comma-separated | `Alex` |
| `area` | Project areas touched, comma-separated (see below) | `docs, process` |
| `task` | One-line summary | `Set up the documentation system` |
| `ai_tool` | Tool and model, or `none` | `Claude Code (claude-opus-5-5)` |
| `ai_outcome` | `accepted`, `modified`, `rejected`, `mixed` or `none` | `mixed` |
| `human_review` | `done` or `pending` | `done` |
| `decisions` | Linked decision records (file names without `.md`), or `none` | `2026-10-14-documentation-system` |

Areas: `knowledge-base`, `engine`, `facts`, `ui`, `evaluation`, `tooling`, `docs`,
`report`, `presentation`, `process`.
