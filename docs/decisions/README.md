# Decision records

A decision record captures **one decision**: its context, the options considered, what
was chosen and what follows from it. They explain the *why* behind the project, which
the IEEE report (Methodology, Discussion) and the Q&A will ask about.

The format is a lightweight version of Architecture Decision Records, as described by
Michael Nygard in "Documenting Architecture Decisions" (2011),
https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions

## How to add one

1. Copy `_template.md` to `YYYY-MM-DD-<short-slug>.md` (date-based names avoid two
   people picking the same number in parallel branches).
2. Fill every section and link it from the journal entry of the same task.
3. Decisions are not edited once accepted. To change one, write a new record and set the
   old one's status to `superseded by <new file>`.

## Status values

`proposed` (under discussion), `accepted`, `superseded by <file>`, `rejected`.
