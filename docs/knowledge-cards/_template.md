---
family: overfitting | misleading_metrics | data_leakage
author: <team member>
date: YYYY-MM-DD
research-row: <row in docs/research/2026-10-24-sources-per-family.md, e.g. O1>
status: draft | reviewed
---

# <Pitfall name in a few words>

## Pitfall in one sentence
<What goes wrong, in your own words, as you would explain it to a classmate.>

## Source
- **Citation:** <authors, title, year>
- **Link:** <DOI, arXiv ID or official URL>
- **Location:** <section and/or page; for scikit-learn, the versioned URL>
- **Quote (verbatim):** "<exact words from the source>"
- **Checked in the original:** <yes/no>, by <name> on <date>

## Symptom
<What can be observed from outside: numbers, code, answers of the user.>

## Cause
<Why it happens, according to the source.>

## Fix
<What the source recommends doing.>

## Facts a rule would need
Proposed names only: Alex merges them into `facts.json` (see `docs/contracts.md`).

| Proposed fact | Kind | Type | Question for the user, or formula |
|---|---|---|---|
| `example_fact` | input | number | <Question the questionnaire would ask> |

## What the source does not say
<Thresholds or numbers the source does not give. These will be our design choices when
the card becomes a rule. Write "no threshold given" if that is the case.>

## Rule idea (optional, plain words)
IF <...> THEN <...>

## Doubts
<Anything you did not understand or could not verify.>
