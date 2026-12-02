---
date: 2026-12-01
author: Bernie
area: computed facts, evaluation protocol, evaluation runner, patients, benchmark analysis, testing, learning
task: Implement Bernie's sprint tasks incrementally with explanations
ai_tool: Codex
ai_outcome: accepted for steps 1 to 4 and delegated patient sets; benchmark analysis pending
human_review: patient sets reviewed by Bernie; Alex's outstanding reviews reported complete by Bernie; benchmark analysis review unspecified
decisions: ../decisions/2026-12-01-evaluation-protocol.md, ../decisions/2026-12-01-evaluation-runner.md, ../decisions/2026-12-01-overfitting-patients.md, ../decisions/2026-12-02-complete-patient-families.md
---

# Bernie's final sprint

Latest status (2026-12-02): Bernie reports that Alex completed his outstanding
reviews. This supersedes older pending-status notes for the engine, leakage rules
and protocol; review details and independent verification were not supplied.
The newer web was pulled and tested below; manual visual verification is incomplete.

Latest review update (2026-12-01): Bernie explicitly confirmed reviewing step 4 before
pushing it, following his previous review of steps 1 to 3. Earlier pending-review notes below describe
the status at the time of those entries. The exact review procedure and independent
test execution were not reported; no claim of either is made. Alex's review and review
of other work are not inferred from Bernie's confirmation.

Latest review update (2026-12-02): Bernie confirmed reviewing the new leakage and
metric cases and authorized commit and push. He assigned remaining reviews to Alex;
their completion and the method of Bernie's review have not been reported.

## What was done

### Step 1: computed facts (2026-12-01)

- Bernie explicitly asked Codex to implement the tasks from `docs/sprint-tasks.md`
  together, explain the terminology as work progresses and document the work here.
- Read the sprint tasks, shared instructions, project plan, contracts, knowledge-base
  design and rubric checklist before implementation. Followed the sprint workflow
  requested in this turn, keeping the existing main checkout. Initially left the work
  uncommitted; Bernie subsequently authorized commits at coherent milestones. No push.
- Implemented `compute_facts()` in `src/doctor_ml/computed.py`:
  - return a new dictionary without modifying the input;
  - calculate `train_test_gap = train_score - test_score` when both inputs exist;
  - calculate `accuracy_over_baseline = test_score - majority_class_ratio` when both
    inputs exist;
  - use the minimum certainty factor of each calculation's inputs;
  - round each calculated value to six decimal places;
  - omit calculations whose inputs are unknown.
- Added `tests/test_computed.py` with 18 test cases, including parameterized cases.
- Created this continuous sprint journal as requested by the sprint instructions.
  Earlier onboarding, environment and pull entries remain unchanged.
- At Bernie's subsequent explicit request, prepared two local commits: the existing
  onboarding/setup/pull records, then the computed-facts implementation, tests and this
  sprint journal. Used Bernie's configured Git identity without AI attribution lines.

### Step 2: configurable evaluation protocol (2026-12-01)

Bernie explicitly delegated threshold selection and implementation to Codex, requesting
justification and alternatives for the report and flexibility to change the values.

- Added `evaluation/protocol.json`: detection CF >= 0.5, Q1 >= 0.8, Q2 <= 0.1, with
  protocol ID `2026-12-01-primary-v1`. These match the sprint's proposals, chosen before
  any benchmark outcome. They are engineering goals, not empirically optimal values.
- Added `evaluation/protocol.py` and `evaluation/__init__.py`. Helpers load and validate
  complete configurations, select detected diagnoses and assess Q1/Q2 from raw counts.
  Alternate configuration paths work without code edits. Scoring preserves the active
  protocol, counts and unrounded rates. Missing denominators produce `None`, not a pass.
- Added `tests/test_evaluation.py` for configuration changes, boundaries, invalid input,
  intermediate-fact exclusion, warnings below the cutoff and missing denominators.
- The first test run failed during collection because the separate `evaluation`
  package was not on pytest's import path. Added `pythonpath = ["."]` under pytest's
  settings in `pyproject.toml`; no new dependency or lockfile change was required.
- Created the [decision record](../decisions/2026-12-01-evaluation-protocol.md), including
  tradeoffs, alternative values, definitions, small-sample limitations, a reproducible
  change procedure, reference limits and a paragraph prepared for the IEEE report.
- No benchmark or patient evaluation was run. The full runner remains the next task.
  Alex's review has not been reported; Bernie's delegation is recorded without inventing
  team approval. Implementation and documentation are saved under the standing commit
  authorization; no push is authorized or performed.

### Repository maintenance: finish the user's pull (2026-12-01)

- Bernie reported a pull problem and asked Codex to repair it, suspecting missing
  commits. Inspection showed all three local commits already existed (`e9bc412`,
  `c78794e`, `f48bf17`). The pull had started a merge with two remote commits:
  `73a1ead` (terminal interface) and `c9da8ce` (Streamlit interface).
- Git reported an active merge with no unresolved index entries. Incoming files
  matched `MERGE_HEAD`; the computed-facts implementation, evaluation policy, their
  tests and local package settings were unchanged from the local HEAD.
- At Bernie's request, completed the pending merge with a human-authored commit,
  preserving both histories and documenting the repair here. No reset, rebase,
  branch deletion or push was performed. No missing implementation commit was needed.
- Verification before completing the merge: `uv run --locked pytest` reported
  **140 passed, 1 skipped in 1.43s**. The Streamlit test module was skipped because
  the optional dependency is absent; the web interface was not verified in this run.
  `git diff --cached --check` passed and `git ls-files -u` returned no entries.
- Codex explained that a merge commit joins the local and remote lines of history;
  the earlier commits remain intact. Human review of this repair record is pending.

### Living learning guide (2026-12-01)

- Bernie requested one continuously maintained Catalan explanation of the project,
  implemented work, reasons and goals, rather than a new document for each update.
- Created `docs/guides/guia-projecte-ca.md` and linked it in `docs/README.md`. The
  explicit request authorizes Catalan for this guide; other repository documentation
  remains in English. Future explanations and progress should update the same guide.
- Covered the project architecture, facts/rules/CFs, score terminology, computed-fact
  code walkthrough, missing data, rounding, docstrings/comments, evaluation policy,
  configuration alternatives, tests versus benchmarks, environment, Git and next tasks.
- Cross-checked the current implementation and existing records. Clearly distinguished
  the received terminal/web code from the unfinished engine and evaluation runner,
  and historical test results from a new test execution. No new test run was needed
  for this documentation-only task. Guide review and confirmation of understanding
  remain pending. The user explicitly requires waiting for authorization before push.
- This guide is educational documentation, not a new experiment or a change to the
  agreed architecture or evaluation choices. No additional decision record was needed.
- Documentation checks passed: UTF-8 text, balanced fenced code blocks and 27 local
  links across the three changed documents. Confirmed 34 facts and 19 rules from the
  JSON files; `git diff --check` passed. Human review remains pending before committing
  under Bernie's standing authorization; no push is performed.

### Review confirmation and authorized publication (2026-12-01)

- Bernie confirmed reviewing steps 1 and 2 and explicitly authorized pushing the
  current work, lifting the previous instruction to wait for this publication.
- Updated this journal, the living Catalan guide and the protocol decision's review
  note to reflect the reported review without inventing how it was performed.
- `git fetch origin` found no new remote commits. Before publication,
  `uv run --locked pytest` reported **140 passed, 1 skipped in 0.98s**; the optional
  Streamlit test module remains skipped. The implementation was unchanged.
- Prepared a documentation commit under Bernie's standing authorization, followed
  by a normal push of local main to origin/main. No force-push or history rewrite.

### Step 3: evaluation runner (2026-12-01)

- Bernie requested the next step after reviewing and publishing steps 1 and 2.
  Implemented `evaluation/run_evaluation.py` under that authorization. This does not
  imply human acceptance or review of the new code, nor authorization for another push.
- Added patient loading and validation across JSON files, including duplicate IDs,
  declared input facts, types/ranges and unique expected diagnoses. No benchmark
  patients were written; step 4 remains separate.
- Implemented `evaluate(patients, rules, infer_fn, ...)` for one mode and `run_modes`
  for full, without-CF, without-chaining and checklist comparisons. Each invocation
  builds input facts with CF 1.0, calls the real computed-facts function, then calls the
  supplied engine with the required switches. Copies isolate calls from mutation.
- Counts expected diagnoses for Q1, healthy patients with any alarm for Q2, and
  unexpected diagnoses on sick patients separately. Retains matched/missed/unexpected
  lists and all conclusions, including warnings below threshold.
- Added Markdown tables and a companion JSON snapshot with inputs, protocol, results,
  UTC timestamp, Git provenance and SHA-256 fingerprints. Existing outputs are refused
  before running cases. No final files are written if inference fails in any mode.
- CLI: `uv run python -m evaluation.run_evaluation`, with `--patients`, `--protocol`
  and `--output`. No CLI fake-engine option is provided. Missing patients and an engine
  lacking the contract's ablation switches are reported clearly.
- Expanded `tests/test_evaluation.py` with 34 synthetic runner cases; updated the
  protocol module's introductory docstring to reflect its new caller. No inference
  code, rules, dependencies or policy values changed.
- Added the [runner decision](../decisions/2026-12-01-evaluation-runner.md), including
  alternatives and limits of snapshots, partial datasets and fake-engine verification.
- Updated the same Catalan learning guide with the new implementation, examples,
  commands, output explanations and current status. No new learning guide was created.

### Step 3 review and publication (2026-12-01)

- Bernie reported reviewing the evaluation runner, explicitly authorized its push
  and requested the next step. Review method and independent tests were not reported.
- `git fetch origin` found no new remote commits. Before publication the full suite
  reported **174 passed, 1 skipped in 2.64s**; the optional Streamlit module was skipped.
- Updated the guide and decision review status and prepared the publication of step 3.
  This authorization covers step 3, not the subsequent patient work.
- Push completed through commit `486c177`, including runner commit `70bae47`.

### Step 4: overfitting patients (2026-12-01)

- Created `evaluation/patients/overfitting.json`: 15 hand-written synthetic scenarios,
  eight with expected diagnoses and seven with an empty expected list. Ten expected
  diagnosis instances cover all five diagnoses in the overfitting family.
- Included ordinary problems, healthy controls, a multi-problem case and three paired
  contrasts: gap 0.10/0.09, sample size 299/300 and reported score 0.95/0.949.
  All cases supply the 13 input facts; computed facts remain the runner's job.
- Expected labels were written before running inference, from scenario descriptions
  and documented operational definitions, not copied from rule examples or engine
  outputs. Scores are stipulated, not measurements from trained models.
- Each case includes its rationale, group and pending review status. Bernie is the
  responsible owner; Codex drafted the cases under the instruction to continue.
- Added `tests/test_patients.py` for format, coverage, complete healthy inputs and
  controlled boundary contrasts. These tests do not invoke the engine.
- Recorded alternatives and limitations in the
  [patient decision](../decisions/2026-12-01-overfitting-patients.md) and expanded the
  existing Catalan guide. Boundary checks verify chosen definitions, not their
  scientific validity. Labels remain fixed across the four evaluation modes.
- Step 4 review and acceptance are pending. Save this block locally under Bernie's
  standing commit authorization; its push needs a new explicit instruction.

### Step 4 review and publication (2026-12-01)

- Bernie confirmed that he had reviewed step 4 before pushing it. The previous
  direct remote check found `908b5548c41e6f73d5eab909f8f3561f37320dcb` on both local
  HEAD and GitHub main, confirming publication of the patient set and its documents.
- At his request, Codex updated the existing guide, this journal, the patient decision
  and all 15 `review_status` fields to reflect his reported review. Facts, expected
  diagnoses and their rationales are unchanged.
- No review method, corrections or independent test execution were reported. No
  empirical diagnostic result is inferred from acceptance or publication.
- This follow-up records the review locally under the standing commit authorization;
  it does not perform another push.
- Verification: parsed the JSON and confirmed all 15 statuses are `reviewed`; compared
  against the committed version after removing that field and confirmed all other
  patient data are identical. `git diff --check` passed. No benchmark or test suite
  rerun was needed for this documentation and review-metadata update.

### Delegated patient families (2026-12-02)

- Bernie explicitly asked Codex to create the patient sets assigned to Alex and Joel
  because they could not do it, and required a pull first. The interrupted attempts
  only read files or pulled; no patient drafts were left by those attempts.
- The final `git pull --ff-only` advanced `a248ee7` to `a9e407d`, adding Alex's real
  engine, engine tests, generic rule tests and his journal update. Those are Alex's
  contributions, not this task's implementation. No merge conflict occurred.
- Created `evaluation/patients/data_leakage.json` (15 cases, 7 controls) and
  `evaluation/patients/misleading_metrics.json` (16 cases, 8 controls). Each covers
  five family diagnoses, ordinary cases, multiple problems and numerical boundaries.
  The combined dataset has 46 cases, 22 controls and 32 expected diagnosis instances.
- New cases supply all 13 inputs and include scenario/label rationales. They retain
  weak-CF expected problems and include deliberate limits of the input vocabulary,
  rather than deriving labels from the engine or copying rule examples.
- `designed_by` records Bernie as the delegating human, `generation_tool` records
  Codex and `planned_owner` records Alex or Joel. All new review statuses are pending.
  The original overfitting patients and other members' journals remain unchanged.
- Expanded patient checks from 6 to 20, documented the design in the
  [decision record](../decisions/2026-12-02-complete-patient-families.md), and updated
  the living Catalan guide, including the newly available engine.
- The deviation from independent cross-author patient design is explicit: Bernie
  also owns the metric rules and the assistant has seen the design. Do not describe
  these cases as an independent or blind evaluation in the report.
- Human review is pending; prepare a local milestone commit under the standing
  authorization. No new push or benchmark execution is part of this task.

### Review and publication of delegated patients (2026-12-02)

- Bernie confirmed that the 31 new patients had been reviewed and explicitly requested
  commit and push. Updated their review metadata, the decision and the living guide.
  The scenarios, facts, expected labels and rationales remain unchanged.
- Bernie assigned the remaining reviews to Alex. Record this as pending work, not as
  Alex's approval of the engine, leakage rules or evaluation protocol.
- A fetch found `bb58cfd` from Alex, adding Streamlit as a locked project dependency.
  Rebased the unpublished patient commit onto it without conflicts: `ab65fda` became
  `fb9596a`. No published history was rewritten. Verify the combined suite, including
  web tests, before the authorized push.
- Pre-publication verification: `uv run --locked pytest -q` installed the newly locked
  dependencies and reported **280 passed in 16.18s**, including the nine web tests;
  nothing skipped. Compared the 31 patients against HEAD and confirmed that only
  `review_status` changed. `git diff --check` passed.
- No benchmark or patient inference run is performed by this publication task.

### First benchmark and interpretation (2026-12-02)

- Bernie explicitly requested executing the evaluation and analysing its results.
  Fetched the remote: no newer commits. Alex's remaining reviews are still unreported;
  this execution under Bernie's instruction is not recorded as Alex's approval.
- Ran `uv run --locked python -m evaluation.run_evaluation` once, with the frozen
  protocol `2026-12-01-primary-v1` and all 46 reviewed patients. Code revision
  `9ced94b8a0e29d9cd1a20745ebf594e859667636`, clean working tree at execution.
- Created `evaluation/results.md` and `evaluation/results.json`; the snapshot records
  2026-12-02T09:23:33.389562+00:00, input hashes, all inputs and per-case conclusions.
- Full mode: **27/32 expected diagnoses detected (84.375%)**, **1/22 healthy cases
  with counted alarms (4.54545...%)**, zero unexpected diagnoses on sick cases.
  Both predeclared aggregate targets are met.
- Without CF: 32/32, 4/22, two unexpected diagnoses on sick cases. Without chaining:
  17/32, 0/22, zero unexpected. Checklist: 20/32, 0/22, zero unexpected.
- Full-mode misses are three preprocessing warnings at CF 0.4 (LEAK-P03/P11/P14)
  and two hidden-leakage warnings at CF 0.3 (LEAK-P05/P09), all below the fixed 0.5
  cutoff. The one healthy alarm is misleading F1 on MET-P15, CF 0.7.
- Drafted `evaluation/analysis.md` with subgroup results, named error cases, Q3
  comparisons and report limitations; expanded the Catalan guide with an explanation.
  No labels, thresholds, rules or implementation were adjusted after observing results.
- The result is descriptive of the constructed case set, not population accuracy,
  statistical significance or proof of independently validated diagnostic usefulness.
  Human review of this analysis is pending. Save locally under standing authorization;
  no new push is authorized in this task.

### Pull and local web readiness check (2026-12-02)

- Bernie requested pulling the latest version, opening the completed project web
  and checking readiness. The checkout already contained the published benchmark
  commit `4d422a8`. `git pull --rebase` fast-forwarded to `bc3d1eb` without conflicts,
  receiving Alex's redesigned web, graph, PDF report, fonts and updated dependencies.
- `uv run --locked pytest -q`: **291 passed in 28.99s**, no skips. Dependencies
  were synchronized by uv. Existing tests cover validation, examples using the real
  engine, report data, PDF generation and knowledge-base views. They do not prove
  browser layout quality or PDF visual layout.
- An additional Streamlit AppTest smoke check traversed all 13 questions using
  OVF-P01's inputs, reached an actual-engine Overfitting report with CF 0.6, and
  returned to the landing through New consultation. No engine/computed mocks;
  no exceptions or user-facing errors. This was an interface integration check,
  not another benchmark or a revision of expected labels.
- Started the local Streamlit service on `127.0.0.1:8501`, bound to loopback.
  Its `/_stcore/health` endpoint returned `ok`; the server is left running for Bernie.
- Browser verification was attempted with the computer-use tools. The browser access
  host was unavailable; selecting Edge through native computer use then returned
  `Computer Use app approval timed out`. No visually confirmed browser opening is
  claimed. Bernie was given the local URL to open directly.
- AppTest emitted an upstream deprecation warning about `st.components.v1.html`.
  The pinned version still passed the checks; graph-component migration remains
  maintenance work to coordinate with its owner, not a diagnosed runtime failure.
- The first benchmark remains tied to `9ced94b`; its raw files were not overwritten.
  The pull changes the displayed test-score question, not its numeric contract.
- Readiness limits: visual/browser and actual download inspection remain incomplete,
  and no final IEEE report or final presentation artifact was found in the repository
  inventory. This does not claim that teammates have no external drafts. Documentation
  status tables also contain older entries that need reconciliation for submission.
- Alex's reported review completion is recorded from Bernie's message, without
  editing Alex's historical journal or inventing a review method. This verification
  entry is saved locally; no push is requested in this task.

## Why

Step 2 separates the evaluation policy from inference and records the rationale before
benchmarking. Its alternatives and report justification are in the linked decision.

### Rationale for step 1

Rules compare a fact against a fixed value; they do not subtract facts. This module
prepares the arithmetic before inference, as already specified in the sprint tasks.
It does not diagnose overfitting or change any rule, threshold or source.

No new design decision was made. Missing-data handling, minimum CF and rounding follow
the existing contracts and sprint instructions; no separate decision record is needed
for implementing them.

## How it was verified

### First benchmark (2026-12-02)

- CLI exited successfully after all four modes and wrote both new result files.
- Independently recounted detected/matched/missed/unexpected diagnoses from saved
  conclusions and frozen labels, verifying all counts, rates and target verdicts.
  Recomputed all input SHA-256 hashes and checked the patients/protocol against disk.
- Verified each mode has all 46 unique case IDs and all input review statuses are
  `reviewed`. Source revision and clean-tree provenance are preserved in the snapshot.
- The unchanged code's last suite had 280 passing tests. No code change required
  another test run; no second benchmark or sensitivity search was performed.

### Delegated patient families (2026-12-02)

- `uv run --locked pytest tests/test_patients.py -q`: **20 passed in 0.32s**.
- `uv run --locked pytest -q`: **271 passed, 1 skipped in 2.56s** on Windows.
  The skipped module requires optional Streamlit. The increased count also includes
  Alex's engine and rule tests received in the pull.
- Patient tests check format, complete healthy inputs, per-family coverage, origin
  metadata, paired boundaries/practices and joint loading with unique IDs. They do
  not run inference on any benchmark patient or measure diagnostic accuracy.
- `git diff --check` passed; the existing overfitting set is unchanged.
- No trained-model experiment or Q1-Q3 result is claimed. The real engine is now
  present, but the reviewed benchmark and an end-to-end consultation remain next work.

### Step 4

- Focused patient checks: **6 passed in 0.12s**.
- Full suite: `uv run --locked pytest -q`: **180 passed, 1 skipped in 2.25s** on
  Windows. The optional Streamlit module remains skipped.
- No real inference, benchmark run, Q1-Q3 result or trained-model experiment was
  produced. The remaining patient families and actual engine are still needed.
- Human review of scenario realism and expected labels is pending; passing these
  checks cannot establish that the labels are correct.

### Step 3

- Focused run: `uv run --locked pytest tests/test_evaluation.py`: **73 passed in 1.91s**.
- Full suite: `uv run --locked pytest`: **174 passed, 1 skipped in 2.20s** on Windows,
  Python 3.12.10. The optional Streamlit module remains skipped, as before.
- Synthetic cases check multi-diagnosis counting, two alarms on one healthy patient,
  low-CF expected misses, unexpected diagnoses, missing inputs, computed-fact rounding,
  all four switches, engine mutation isolation, alternate protocols and input snapshots.
- CLI tests inject a fake engine and write only to pytest temporary directories. They
  check custom paths, missing cases, unfinished inference, output preservation and
  successful Markdown/JSON generation. Real-engine performance is not measured.
- `uv run --locked python -m evaluation.run_evaluation --help`: exit code 0; displayed
  the three path options. No `evaluation/results.md` or `.json` result was generated
  in the repository. No actual benchmark was run.
- `git diff --check` passed. Implementation is ready for human review and a local
  milestone commit under Bernie's standing authorization; no push is authorized.

### Step 2

- After the import-path correction, `uv run --locked pytest`: **69 passed in 0.74s**
  on Windows with Python 3.12.10, including 39 protocol tests and 30 previous cases.
- An alternate JSON fixture with CF 0.8, Q1 0.9 and Q2 0.05 changes detection and
  success verdicts without changing the primary file. These are artificial unit-test
  values and counts, not measured system performance.
- A diagnosis exactly at CF 0.5 counts; one at 0.499999 does not. Intermediate facts
  do not count, and warnings remain in the original conclusions.
- Tests reject invalid types, values outside the allowed ranges, non-finite numbers,
  missing/unknown keys and unreadable/malformed files instead of silently falling back.
- Tests cover inclusive Q1/Q2 boundaries, rates just outside targets, zero denominators,
  impossible counts and one false alarm in three healthy cases.

### Step 1

- `uv run --locked pytest`: **30 passed in 0.39s** on Windows, Python 3.12.10.
  This includes 18 computed-fact cases and the existing 12 JSON/loader cases.
- Checks cover both calculations, preservation of input data and unrelated facts,
  missing inputs, either operand carrying the minimum CF, CF zero, zero scores,
  negative differences and values at or beside rule thresholds.
- Regression cases verify that `0.90 - 0.80` becomes `0.10`, and `0.58 - 0.56`
  becomes `0.02`, preserving the intended `>= 0.10` and `< 0.02` comparisons.
- `git diff --check`: passed.
- The inference engine is still a placeholder. These are unit tests, not benchmark
  results, and no diagnostic performance claim is made.

## What we learned

The following explanations were provided by Codex. Bernie's independent explanation
and confirmation of understanding remain pending.

### Terms used in this step

| Term | Meaning in this project | Example |
|---|---|---|
| Fact | A named piece of information available to the system | `train_score` with value `0.90` |
| Computed fact | Information calculated from other facts before inference | `0.90 - 0.80 = 0.10` |
| Gap | Difference between two scores measured with the same metric | 90% versus 80%: 10 percentage points |
| Baseline | A simple reference prediction to compare against | Always predict the majority class; a 60% majority gives 60% accuracy |
| Accuracy over baseline | The reported accuracy minus that reference accuracy | `0.75 - 0.60 = 0.15` |
| CF | Certainty factor attached to a fact; not automatically a calibrated probability | Inputs with CF 1.0 and 0.6 give a computed CF of 0.6 |
| Dictionary (`dict`) | Python's mapping of names to values | A fact name maps to a record with `value` and `cf` |
| Unit test | A small automated check of a component's expected behavior | Missing test score must not produce a gap |
| Edge case | An input at a boundary or unusual but valid condition | Gap exactly 0.10, missing score, zero or negative difference |
| Floating-point rounding | Limiting decimal noise from number representation | Round `0.09999999999999998` to `0.10` |

The baseline subtraction is computed whenever its numeric inputs exist, as specified.
Its interpretation is meaningful for accuracy; rule MET-05 checks `main_metric`
before using it. Score values and certainty are different: a score of zero is a
known value, while a missing fact is unknown.

### Walkthrough of the function

1. `result = facts.copy()` creates a new outer dictionary. The function only adds
   new calculated records; it never edits existing input records. This is a shallow
   copy, so it does not promise fully independent nested input records for later edits.
2. Each `if` checks that both required fact names exist.
3. `round(..., 6)` calculates and rounds the difference.
4. `min(...)` keeps the less certain input's CF.
5. `return result` hands the augmented facts back to the caller.

### Why unknown is different from zero

Codex asked what to do if `train_score` is 0.90 but `test_score` is unknown. Bernie
requested an explanation of how the alternatives would affect the result, rather than
choosing an answer. The alternatives were explained as follows:

| Handling | What it asserts | Effect on downstream rules |
|---|---|---|
| Leave the gap absent | There is insufficient information to calculate it | Rules requiring the gap cannot fire; unrelated rules may still fire |
| Set the gap to 0.90 | Treat the missing test score as zero | Can create unsupported overfitting evidence and a false alarm |
| Set the gap to zero | Treat the train and test scores as equal | Can hide a real gap and miss overfitting evidence |

Both invented numbers replace ignorance with an unsupported assertion. Omitting the
gap preserves the distinction between "not evaluated" and "evaluated with no gap".
For example, the missing test score could really be 0.89 (gap 0.01) or 0.50 (gap 0.40).
The same known training score is compatible with either case.

## AI usage

For the first benchmark, Codex ran the evaluation at Bernie's request, independently
audited its arithmetic from the saved data, and drafted the interpretation and learning
guide update. Human review of the analysis is pending. Earlier reported patient
review does not imply acceptance of these new conclusions or completion of Alex's reviews.

On 2 December, Bernie explicitly delegated the missing leakage and metrics patients
to Codex. Codex drafted the cases, tests, decision and guide/journal updates, and ran
the automated checks. No review or authorship is attributed to Alex or Joel. Bernie's
earlier approval covers the existing overfitting set, not these new cases. Human
acceptance, changes, review method and independent verification of the new work are
pending. No engine output was used to set or revise its expected labels.

For step 4, Codex drafted the 15 synthetic cases, label rationales, six checks,
decision record and guide/journal additions, and ran the automated checks. Bernie
authorized continuing after reporting review of step 3. That confirmation does not
cover the new cases: their acceptance, corrections and independent review are pending.

For step 2, Codex selected the thresholds under Bernie's explicit delegation, implemented
the policy helpers, tests and pytest import setting, researched the official scikit-learn
threshold guide, and wrote the decision/report material. The source supports the general
methodological discussion, not these numeric choices. Human review of the particular
values, code and report wording remains pending; authorization is not recorded as review.

Codex wrote the computed-facts implementation and tests at Bernie's explicit request,
ran the test suite, explained the concepts, and drafted this record. Bernie asked for
the consequences of alternative missing-data treatments. No answer or understanding
was inferred from that question. Human acceptance, code review, changes or rejection,
and independent verification remain pending.

Bernie later requested further explanation of the score names; Codex used a spam
classification example to distinguish training score, reported evaluation score,
majority-class proportion, baseline improvement and certainty. Bernie authorized
commits when appropriate. This authorizes saving the work but does not establish that
the code or journal has been independently reviewed; `human_review` remains pending.

## Next steps and open questions

- Bernie has reported reviewing steps 1 to 4. Continue explanations and review as
  new work is implemented; this confirmation does not cover future changes.
- Step 2 now has an implemented primary configuration and a decision record under
  Bernie's explicit delegation and reported review. Bernie now reports Alex's review complete;
  the final report wording still needs review. Do not claim empirical calibration.
- Step 3 is implemented and tested with a fake engine; Bernie reported reviewing it.
  Its authorized push is complete. Step 4 has 15 reviewed and published overfitting
  patients. The 2 December pull brought the engine; both other patient families are
  now drafted under Bernie's delegation and reviewed by him. Remaining reviews of
  the engine, leakage rules and protocol have been reported complete by Bernie on Alex's behalf.
  The first four-mode evaluation and draft analysis are now complete. Review that
  interpretation and complete browser/manual interface checks. The new web passes
  a 13-question headless integration check, but visual inspection remains incomplete.
  Prepare the report and presentation with these preserved results and limitations;
  any later model/rule/protocol variant must be a separately recorded experiment.
- The scope and method of any broader documentation review or independent verification
  remain unspecified. Preserve honest review notes for future report preparation.
