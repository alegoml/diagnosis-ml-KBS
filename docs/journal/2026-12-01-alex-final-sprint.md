---
date: 2026-12-01
author: Alex
area: planning, inference-engine, knowledge-base, documentation
task: Final sprint (1-9 Dec) - restructure the project, then engine, loader and overfitting rules
ai_tool: Claude Code
ai_outcome: accepted
human_review: pending
decisions: 2026-12-01-final-sprint-cuts
---

# Final sprint (Alex)

Running entry for the whole final sprint, updated as work happens. Newest notes at the
end of each section.

## What was done
- **1 Dec - restructure.** No code existed and nothing had been merged since 10 Nov.
  Plan B applied; knowledge cards dropped (rules written directly in JSON); one rules
  file per family; hand-written test patients for the evaluation; common
  certainty-factor scale; one journal entry per member for the sprint. Updated
  `docs/plan.md`, `docs/contracts.md` (rules files per family, Bernie writes
  `facts.json`), `AGENTS.md` and `docs/README.md`; removed `docs/knowledge-cards/`.
- **1 Dec - no pull requests.** Everyone commits directly to `main`, editing only their
  own files. On GitHub, the pull-request rule was removed from the `protect-main`
  ruleset; force-push and deletion of `main` stay blocked. `AGENTS.md` and
  `docs/guides/setup.md` (new "Daily routine") updated; the 14 Oct review policy is
  superseded.
- **1 Dec - members choose their own sources** for their rules; the research file is
  only a starting point.
- **1 Dec - project skeleton.** `pyproject.toml` (uv, Python >= 3.12, pytest as dev
  dependency, `doctor-ml` command), `uv.lock`, package `src/doctor_ml/` with empty
  knowledge-base files (`facts.json` and one rules file per family), stubs for
  `loader.py`, `computed.py` and `engine.py` (signatures from the contracts, no logic),
  a placeholder `cli.py`, one test that every knowledge-base file is a JSON list, and a
  root `README.md` with how to run it and who owns each file.
- **1 Dec - report requirements.** Alex set three requirements for the IEEE report: frame
  it as the research question with Q1-Q3, include a section on how the project can grow,
  and have a good bibliography. Written in `docs/report-plan.md`.
- **1 Dec - grading rubric.** The professor sent the project rubric and a guide on how to
  write the paper. Both saved in `docs/course/` and turned into
  `docs/rubric-checklist.md`. New requirement found there: robustness and error handling
  (invalid, incomplete or conflicting inputs) is graded inside the implementation.
- **1 Dec - certainty-factor criterion.** Alex chose a rubric (evidence level of the
  source × specificity of the symptom → CF from a fixed table) over empirical
  calibration, which will be explained in the report and maybe tried at the end. New
  contract fields `cf_basis`, `source.quote` and `source.research_row`, so that the origin
  of every rule can be traced; the loader must check that `cf` matches the table.
  Knowledge-base size agreed: 5-6 rules per family, 2-3 sources per family, chains
  inside and across families. The report will be written in LaTeX (IEEEtran, Overleaf)
  by the AI tool, at Alex's request.
- **1 Dec - deep research for sources.** Three research files in `docs/research/`
  (`2026-12-01-sources-pitfalls.md`, `-foundations.md`, `-related-systems.md`): 10 new
  pitfall sources, 17 references on expert-system foundations and evaluation, 10 related
  systems with a comparison table. Main findings: MYCIN's probabilistic definition of
  MB/MD (B&S 1984 ch. 11, p. 248) for the calibration option; MYCIN's CFs were mostly
  expert judgement and the system was not sensitive to coarse CF scales (ch. 10,
  pp. 217-219); MYCIN's evaluation cases were chosen by a physician who did not know the
  knowledge base (ch. 31, p. 590), a precedent for our cross matrix; MYCIN used backward
  chaining; Dataiku ML Diagnostics covers the same three families automatically.

- **1 Dec - rule sources and knowledge-base design.** Alex asked the AI tool to choose
  the source of each rule with explicit criteria and to extract the rules. Result in
  `docs/knowledge-base-design.md`: 19 rules (7 overfitting, 6 misleading metrics,
  6 data leakage), 15 diagnoses, 4 intermediate facts, 2 computed facts, 13 questions,
  12 sources; chains inside each family and one across families (small sample +
  suspiciously high score). Decision: `../decisions/2026-12-01-rule-source-selection.md`.
  Status: draft, to be reviewed by each family owner before the JSON is written.

- **1 Dec - sprint task list and loader.** `docs/sprint-tasks.md` (temporary) tells Bernie,
  Joel and their AI tools what to do and how to work; `AGENTS.md` points to it. Contract 3
  now has `infer(rules, facts, chaining=True, use_cf=True)` for the Q3 ablation.
  `loader.py` written (option c: the AI writes the loader, Alex writes the engine), with
  11 tests; it collects every problem into one `KnowledgeBaseError`.
- **1 Dec - knowledge base in JSON.** `facts.json` (13 input, 2 computed, 4 intermediate,
  15 diagnosis facts) and the three rules files (19 rules, 64 examples) written from the
  approved design. The loader accepts them. A floating-point issue was found:
  `0.90 - 0.80` is `0.09999999999999998` in Python, so computed facts must be rounded
  (added to Bernie's task for `computed.py`).

- **2 Dec - inference engine.** `engine.py` finished: `condition_holds` (fact known,
  comparison true, CF > 0), `rule_can_fire` (AND of conditions, each rule fires once,
  `chaining=False` only allows input and computed facts), `combine` (MYCIN's
  old + new × (1 − old)) and `infer` (first rule in file order that can fire; premise CF =
  minimum; new CF = premise × rule CF; conclusion written to working memory; trace step).
  CFs are rounded to 6 decimals. Tests: `tests/test_engine.py` (13, including the exact
  output of the contract-3 example, combination 0.74, both ablation switches, inputs not
  changed) and `tests/test_rules.py` (the 64 examples of the real knowledge base run
  through the real engine). 257 tests pass. Full consultations in the terminal work end to
  end, including the cross-family chain (OVF-07) and the "how?" explanation.

- **2 Dec - Streamlit dependency.** `streamlit==1.67.0` added to the project dependencies
  (`uv add`), so `uv sync` installs it, the web tests run with the others (266 pass) and
  `uv.lock` pins every version. README updated. Decision:
  `../decisions/2026-12-02-streamlit-dependency.md`.

## Why
- Eight days left and no code: every step that did not produce part of the delivery was
  removed. Details and alternatives: `../decisions/2026-12-01-final-sprint-cuts.md`.

## How it was verified
- 1 Dec: documentation only. Checked the cuts against the course statement
  (`docs/course/Expert_System_Project_Statement.pdf`): a knowledge base file, an
  inference mechanism and a text interface are required; web, LLM and extractors are
  not.
- 1 Dec, skeleton: `uv sync`, `uv run doctor-ml` (prints the placeholder line) and
  `uv run pytest` (1 passed) work on macOS with Python 3.14; the test also passed on
  Python 3.12. `uv.lock` includes the Windows-only dependency of pytest (`colorama`).
  Not yet tried on Bernie's Windows machine.

## What we learned
- Contracts agreed early let three people build the knowledge base, the engine and the
  interface in parallel, even starting late.

## AI usage
- 1 Dec: Claude Code (Opus 5.5) checked the repository and the course statement,
  proposed the cuts, and wrote the plan, contract and AGENTS.md changes, the decision
  record and this entry. Alex accepted all the cuts and decided that the AI writes code
  only when a member asks for it. Human review of the written text: pending.
- 1 Dec: Alex proposed dropping pull requests and choosing sources themselves; Claude
  Code changed the GitHub ruleset (keeping force-push and deletion protection) and
  updated the docs.
- 1 Dec: at Alex's request, a Claude Code subagent created the project skeleton. Alex
  asked for it to be simple and understandable; it contains no engine, loader or rule
  logic (only stubs). The main agent reviewed every file. The subagent wrote
  `pyproject.toml` by hand instead of keeping `uv init`'s output, which pinned Python
  3.14 and added personal data. Human review: pending.

- 1 Dec: deep research. Alex asked for it to run with Claude Opus 5.5 through the
  Antigravity provider. The first single task stalled after 15 minutes with no output;
  it was split into three parallel tasks that saved as they went, which ran out of
  Antigravity quota after partial results. Alex then asked to finish with native Claude
  Code subagents, which completed the three files from the partial ones. Quotes were
  checked by script by the agents; the main agent re-checked three more against freshly
  downloaded originals (Varma & Simon 2006, Yang 2022, B&S 1984 ch. 31): all exact. The
  team has not reviewed the files yet.

- 1 Dec: the AI tool chose the source of every rule and drafted all 19 rules, at Alex's
  explicit request. It re-checked the reference details of the 12 sources against the
  verified research files and Crossref, and the location of five quotes in the original
  texts. Pending: review by each family owner.

- 1 Dec: the JSON files were written by an AI agent (Gemini 4 Neon through Antigravity,
  chosen by Alex to save credits) from the approved design, with a throwaway checker
  that simulated every example. Claude Code re-checked the result: loader and tests pass,
  every quote is in the design, every CF matches the table; it rewrote the `overfitting`
  fix text (too narrow) and documented why MET-06 excludes balanced accuracy (source:
  Chicco, Tötsch & Jurman 2021). `loader.py` and its tests were written by Claude Code at
  Alex's request; Alex has not reviewed them yet.

- 2 Dec: Alex wrote the first idea of `condition_holds` (an unknown fact means the rule
  does not fire) and asked Claude Code to write the function, then the rest of the engine
  and its tests, and to explain them. Human review: pending (Alex to go through the
  explanation).

## Next steps and open questions
- Agree the fact vocabulary with Bernie and Joel; engine and loader; overfitting rules;
  test patients for data leakage.
- Bernie: check that `uv sync` and `uv run pytest` work on Windows.
- Success thresholds for Q1 and Q2 before running the evaluation.
