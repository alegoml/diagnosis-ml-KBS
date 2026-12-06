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

- **2 Dec - web redesign, first iteration.** Alex and the AI tool redesigned Joel's
  Streamlit page (with Joel's file ownership noted) following the team's design system:
  exact colour tokens and IBM Plex in `.streamlit/config.toml`; a new `web.css` (own class
  names only) with the "diagnosis report card" (diagnosis, confidence bar + number +
  word, fix, why = rule chain, source with link) and subtle motion (card rises, rows fade
  in one after another, the bar grows; none with `prefers-reduced-motion`); a landing view
  (what it does, an example report computed live by the engine, what it checks, what it
  does not do); no emoji; confidence colours fixed to the design system (blue = low,
  amber = medium, dark orange = high; they were inverted). Based on a design research by
  a Claude Code subagent (anti-slop checklist from Anthropic's frontend-design skill,
  pbakaus/impeccable and Streamlit's own guide; a throwaway prototype). 268 tests pass.

- **2 Dec - web, second and third iterations.** At Alex's request: one question at a
  time instead of three tabs (progress bar, big answer buttons, Enter to continue, Back
  and "I don't know"); AI-looking details removed (mono capital labels, arrows, hairline
  separators, wordy landing). Then, chosen by Alex from a list of ideas: example patients
  on the landing for the demo; "Why am I asked this?" on every question (rules that use
  the answer and the diagnoses they can lead to, MYCIN's WHY explanation); a Graphviz
  reasoning graph under "How did I conclude this?"; a "How Doctor ML decides" view with
  all 19 rules, their conditions in words, certainty and its basis, our design choices,
  source and quote; IBM Plex fonts served from the package (`src/doctor_ml/static/fonts`,
  OFL licence) so the demo works offline; "Your answers" with a Change button for each;
  "Download the report" (Markdown); keyboard shortcuts (1-9, 0 = I don't know) and
  left-aligned answers; a short help line under questions with technical words. The
  reported-score question in `facts.json` no longer shows the internal name
  `train_score`. 289 tests pass. Alex reviewed Bernie's 46 patients on 2 Dec and found
  them correct.

- **2 Dec - PDF report and knowledge graph.** At Alex's request: "Download PDF" with the
  look of the web report (`src/doctor_ml/report_pdf.py`, fpdf2 2.9.0 added as a
  dependency, IBM Plex TTF fonts in `static/fonts`), next to the Markdown download; both
  are built from the same `report_items()`. An interactive graph of the knowledge base in
  the style of a notes graph (Obsidian), drawn with D3 7.9.0 bundled in `static/js` so it
  works offline (`src/doctor_ml/graph.py`): on the landing it shows all 34 facts and 19
  rules (drag, hover shows neighbours, Ctrl/Cmd + wheel zooms); in a report the facts,
  rules and conclusions used are highlighted, the links are animated and each diagnosis
  takes the colour of its confidence level, and the view zooms in on the reasoning.
  Problems found while checking in the browser and fixed: a "<key>" inside a CSS comment
  broke the whole stylesheet (Streamlit's HTML sanitiser), a literal "\n" in graph
  labels, the graph leaving its box, and the mouse wheel zooming the graph instead of
  scrolling the page. 291 tests pass.

- **2 Dec - landing and report around the graph.** At Alex's request the graph became the
  centre of the landing (wide layout: short text, Start and example patients on the left,
  a large graph on the right) and of the report (diagnosis cards on the left, the graph
  on the right, staying in view while scrolling). The graph now reads from left to right
  without explanation: answers in an ordered column on the left, rules and findings in the
  middle, diagnoses on the right grouped under their family name; pulses travel from the
  answers through the rules to the conclusions. Clicking any point opens a card (a rule
  shows when it applies, what it concludes, its certainty and basis, source and quote,
  with a link). A small legend explains the kinds of point (and, in a report, the
  confidence colours). Shared wording helpers moved to `src/doctor_ml/words.py`.
- **2 Dec - graph polish.** Alex liked dragging the points but not a graph split into
  sections, so the column layout was replaced by an organic one: points repel each other,
  links pull related points together and each family gathers loosely in its own area. The
  legend only names the three kinds of point (your answers, rules, diagnoses). Following
  Alex's feedback: colours of rules (dark ink) and diagnoses (clinic green) swapped; links
  drawn as soft, thin curves so crossings look calmer; zoom buttons (+, -, fit) added;
  each example patient is its own small box under the sentence "Or open the report of an
  example:". Labels that overlapped were fixed by centring them under their point and
  splitting long ones into lines of at most 16 characters, so the space each point keeps
  free matches its text. Checked by measuring the page in the browser (the screenshot
  tool timed out on this page): no visible labels overlap and none leave the box, on the
  landing and on the reports of three example patients. 291 tests pass.
- **2 Dec - review and paper.** Alex reported that the team has reviewed and understood
  all the work, and that Joel agrees with the web redesign. Paper structure agreed with
  Alex (8-10 pages, IEEEtran journal, names without e-mails, the "Use of AI Tools" text
  approved by Alex). At Alex's request the paper is being drafted by Gemini 4 Neon
  (Antigravity, thinking level xhigh) after reading all the code and documentation; Claude
  Code will check its references and numbers against the repository.
- **2 Dec - Fig. 3 and a graph fix.** The screenshot of the web report for the paper
  (`report/figures/web-report.png`) was taken with a headless Chromium (Playwright),
  because the preview tool timed out on pages with the graph. The first real screenshot
  showed what the measurements had missed: in a report the legend covered the lowest
  group of points. The graph's framing now leaves the legend's strip free.
- **3 Dec - analysis and presentation split.** At Alex's request, Claude Code analysed
  the whole project (code, knowledge base, evaluation and paper) and proposed ways to
  split the final presentation. Findings worth knowing for the questions: no conclusion
  is produced by two rules, so MYCIN's combination is implemented and tested but never
  used by the current knowledge base; results do not depend on rule order (checked by
  shuffling the rules 200 times); a "probably yes" answer can move a diagnosis below
  0.5. Paper issues found: it says LEAK-05 fires at 0.30 (it is 1.0, only LEAK-06 is
  0.3), its main question differs from `plan.md`, and Fig. 3 is small. Alex asked for a
  split balanced in study time and chose A2
  (`../decisions/2026-12-03-presentation-split.md`).
- **3 Dec - paper fixes.** At Alex's request Claude Code fixed the paper: LEAK-05 is
  now described as the definitional rule (CF 1.0) and only LEAK-06 at 0.30; the main
  research question uses the wording of `plan.md`; Fig. 3 spans both columns with a
  caption that describes only what the screenshot shows; the conclusion now answers the
  research question explicitly ("a qualified yes"). Rebuilt with Tectonic: 9 pages, no
  errors, no overfull boxes.
- **3 Dec - presentation and a web fix for the live demo.** The final presentation is
  framed as the three research questions put to the test, with a live demo of one case
  per question. Rehearsing the demo with a script (Playwright on the real web app)
  showed that changing one answer from the report walked through every remaining
  question (about 8 extra clicks on stage). At Alex's request, `web.py` now returns to
  the report after a single "Change"; "Change my answers" still goes through all of
  them. New test in `tests/test_web.py`; 292 tests pass; the script confirmed 0 extra
  clicks. The slide texts were drafted by Gemini 4 Neon (Antigravity) at Alex's request
  and checked against the repository by Claude Code, which designs the deck.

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
