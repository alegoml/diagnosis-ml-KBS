---
date: 2026-12-01
author: Joel
area: ui, knowledge-base, evaluation
task: Final sprint (1-9 Dec) - terminal program, data-leakage rules and misleading-metrics patients
ai_tool: Claude Code (claude-opus-5-5)
ai_outcome: pending
human_review: pending
decisions: 2026-12-01-streamlit-interface
---

# Final sprint (Joel)

Running entry for the whole final sprint, updated as work happens. Newest notes at the
end of each section.

## What was done
- **1 Dec - terminal program, first version** (`src/doctor_ml/cli.py`). It asks the 13
  input questions, asks again after an invalid answer, accepts "I don't know", warns
  about two kinds of conflicting answers, and shows the diagnoses (confidence, fix and
  sources), the unanswered questions and the explanation of each diagnosis.
- **1 Dec - terminal tests** (`tests/test_cli.py`): 71 test cases.
- **1 Dec - fake result removed.** While the engine or the computed facts are not
  written, the program says that the diagnosis is not available yet.
- **1 Dec - first upload.** Joel set up Git, then committed and pushed `cli.py`,
  `test_cli.py` and this entry (commit `73a1ead`).
- **1 Dec - web interface** (`src/doctor_ml/web.py`, `.streamlit/config.toml`). A
  Streamlit page with the questions in three tabs, and the errors, warnings and results
  next to them. Each diagnosis is a card with its confidence, fix, explanation and
  sources. It reuses `cli.py`, and the terminal program stays. Tests:
  `tests/test_web.py` (9 test cases).
- **Not done yet:** review of the data-leakage rules, misleading-metrics patients, and
  the test of the terminal with the real engine.

## Why
- **No fake result.** `docs/sprint-tasks.md` says to use the example of contract 3 until
  the engine exists, and the first version did, with a "DEMO" warning. Joel asked to
  upload the work without the AI tool's "tests" ("pruebas"), because the diagnosis
  depends on the teammates' work. The AI tool understood this as the fake result, not
  `test_cli.py`, and removed it. The terminal now always calls the real
  `compute_facts()` and `infer()`. If either one raises `NotImplementedError`, it shows
  a message and no results.
- **Web interface.** Joel wanted a more attractive interface, chose Streamlit and
  reported that Alex and Bernie agree. Options and reasons:
  `docs/decisions/2026-12-01-streamlit-interface.md`.
- **The web uses text boxes for numbers.** The first version used Streamlit's number
  boxes. In the browser, 0.955 became 0.95 (fixed with another number format), "1,000"
  samples became 1, and an error in another tab was hidden. With text boxes, `cli.py`
  checks the answers, and there is no diagnosis until the errors are corrected.
- **`n_samples` accepts only digits.** The contract only has the type `number`, and
  accepting a decimal comma would read "1,000" as 1.0. Proposed by the AI tool.
- **`nan` and `inf` are rejected.** Python's `float()` accepts both, and `nan` passes a
  check such as `value < min or value > max`.
- **"probably yes" and "probably no" have `cf` 0.6**, the optional extra in
  `docs/sprint-tasks.md`. The other known answers have `cf` 1.0.
- **Conflicting answers only give a warning.** The program does not change them.
- **The difference between scores is rounded to 6 decimals**, because `0.90 - 0.85` is
  `0.050000000000000044` in floating point and would give a false warning.

## How it was verified
- 1 Dec, Windows, Python 3.12.10, uv 0.13.10: `uv run pytest` gives **83 passed** (71
  for the terminal and the 12 that already existed), also after removing the fake
  result. `uv run doctor-ml` starts. These
  commands were run by the AI tool, with `uv sync --locked` and `--locked` in
  `uv run`; `uv.lock` did not change.
- 1 Dec: the AI tool ran a full demo consultation with valid, invalid, unknown and
  conflicting answers. Joel tried the program and, after getting a list of answers to
  test, reported that it works. This was before the fake result was removed.
- 1 Dec, after removing it: the AI tool ran a full consultation. It showed both conflict
  warnings and the "not available yet" message, with no diagnosis.
- No test runs the real `infer()` or `compute_facts()`, so **the tests do not check any
  real diagnosis**. Not tried on macOS.
- 1 Dec, web interface, Streamlit 1.67.0 (run by the AI tool): `uv run pytest` gives
  **83 passed, 1 skipped** (all of `test_web.py` is skipped without Streamlit), and
  `uv run --with streamlit==1.67.0 pytest` gives **92 passed**.
- 1 Dec: the AI tool also checked the page in a browser. With the number boxes, it saw
  the conflict warning, the "not available yet" message and that the page fits a phone
  screen. With the final text boxes, it checked the errors for 1.5 and "1,000" from
  another tab, only at computer size. It checked the result cards with invented
  results, in a temporary file outside the project. **Joel has not tried the page yet,
  and it has not been tested with the real engine or on macOS.**
- `uv sync` warns that uv 0.13.10 is outside the `uv_build` range in `pyproject.toml`
  (`>=0.11.28,<0.12.0`). The project still builds correctly.

## What we learned
<!-- Joel: write this in your own words. -->
Pending (Joel).

## AI usage
- 1 Dec: Claude Code read the whole repository at Joel's request and listed possible
  problems. Joel has not checked them yet:
  - **LEAK-03** has evidence A, but row L10 of
    `docs/research/2026-12-01-sources-pitfalls.md` gives evidence C to the quoted remark
    about the "marginal" effect. Evidence C with `weak_hint` would give 0.3, not 0.4.
    Check it in the paper and discuss it with Alex before the evaluation.
  - **LEAK-01 and LEAK-02:** according to the research file, their source measures
    regression in neuroimaging, while the project is about classification with tabular
    data.
  - **LEAK-04** also covers undersampling, but the part of its justification about
    synthetic or duplicated points only explains oversampling.
  - **With the proposed detection threshold of 0.5**, `preprocessing_leakage` (at most
    0.4) and `possible_hidden_leakage` (at most 0.3) can never be detected. This affects
    Q1 and Q3, so it must be discussed before the evaluation.
- **Independence of the patients:** before Joel wrote the misleading-metrics patients,
  the AI tool told Joel about possible problems in **MET-03** (it does not check which
  class is the positive one for F1) and **MET-05** (if the majority class is above 98%,
  even a perfect model gets the diagnosis). Joel's evaluation of this family is
  therefore not fully independent. Bernie must be told, and the report must say it.
- 1 Dec: Joel asked to build the program quickly. Claude Code wrote **all** of `cli.py`
  and `test_cli.py`, and explained what the program does and why its first result
  was fake. It also drafted this entry and, with Joel's permission, installed uv.
- 1 Dec: after Joel's request, the AI tool removed the fake result and adapted its test.
  It also corrected the docstring of `test_cli.py`, which wrongly said that the engine
  was always replaced.
- 1 Dec: the AI tool explained Git step by step. Joel ran the Git setup, commit and push
  commands. After Joel reported the push, the AI tool checked it on GitHub.
- 1 Dec: at Joel's request, Claude Code wrote **all** of `web.py`, its settings, its
  tests and the decision record. With Joel's permission, it downloaded Streamlit. Joel's
  review of these files: pending.
- What else Joel accepted, changed or rejected in the code: pending. Review of the code
  and of this entry: pending.

## Next steps and open questions
- Joel: read `cli.py`, `test_cli.py`, `web.py`, `test_web.py`, the decision record and
  this entry, and complete the pending parts before the delivery.
- Joel: try the web page and check its confidence colours against the slides.
- Joel: ask the owners to update the shared documents that still say "terminal only".
- Joel: review the six data-leakage rules and discuss LEAK-03 with Alex.
- Joel: tell Bernie about MET-03, MET-05 and the independence of the patients.
- Joel: write at least 10 misleading-metrics patients before seeing any evaluation
  result.
- When the engine and the computed facts are ready: test the full program with them. If
  they follow the contracts, `cli.py` and `web.py` should not need changes. Then
  their `NotImplementedError` messages can be removed.
- Joel: try both interfaces on macOS.
