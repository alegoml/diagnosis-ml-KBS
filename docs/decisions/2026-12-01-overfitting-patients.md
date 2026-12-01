---
date: 2026-12-01
status: reviewed by Bernie before benchmark
deciders: Bernie (case drafting delegated to Codex)
---

# Overfitting patient set and expected-label rationale

## Context

Bernie authorized moving to step 4 after reviewing and publishing the evaluation
runner. The cross matrix assigns Bernie the overfitting cases, while Alex owns that
rule family. The sprint requires at least ten cases, at least three healthy controls,
coverage of every diagnosis in the family and boundary cases designed before outcomes.

Codex drafted these cases at Bernie's request. `designed_by: Bernie` records the human
responsible, not a claim that Bernie manually authored them. Every case is marked
`review_status: reviewed` following Bernie's confirmation and includes `label_rationale`. No real model was trained and
no score is a measured experimental result.

Review update (2026-12-01): Bernie confirmed that he reviewed step 4 before pushing
commit `908b554`. The remote commit was verified against the local commit. The exact
review method and independent test execution were not reported; neither is inferred.

## Options considered

- **Copy rule examples:** quick, but repeats the knowledge-base checks and weakens the
  intended cross-review. Instead, use distinct scenario descriptions and input sets.
- **Only clear positive cases:** simple, but cannot assess false alarms, thresholds
  or partially correct multi-diagnosis responses. Include controls and paired edges.
- **Train real models:** provides stronger empirical evidence, but is optional under
  the sprint scope. Use hand-written facts now and explicitly report their limits.
- **Sparse versus complete controls:** omitted facts can prevent alarms merely because
  rules lack information. Supply all 13 currently declared input facts, including
  explicit false answers for leakage practices not present in the scenario.
- **Label by engine output versus label before execution:** adopt expected labels from
  the scenario and documented operational definitions before calling the engine.
  An unexpected output must be analysed, not silently turned into a new expected label.

## Decision

Create `evaluation/patients/overfitting.json` with **15 cases**: eight with expected
diagnoses and seven with an empty expected list. There are ten expected diagnosis
instances across the eight non-empty cases, covering all five diagnoses in the family.

The definitions come from `docs/knowledge-base-design.md`, sections 3-5, and the
overfitting descriptions in `docs/research/2026-12-01-sources-pitfalls.md`. The research
file's worked examples and the rule JSON `examples` are not copied as patients.
No new source quote or externally measured number is claimed by this task.

| ID | Scenario or contrast | Expected diagnoses |
|---|---|---|
| OVF-P01 | High-capacity model, 0.98 train versus 0.75 untouched test | overfitting |
| OVF-P02 | Report the score on the training examples themselves | in_sample_evaluation |
| OVF-P03 | Report the winning inner-CV score from a parameter search | optimistic_model_selection |
| OVF-P04 | Repeatedly inspect the test set while selecting settings | test_set_overfitting |
| OVF-P05 | Very high score on a 120-record pilot presented as stable performance | optimistic_small_sample_result |
| OVF-P06 | Regularized model and a single untouched final evaluation | none |
| OVF-P07 | Nested CV and balanced accuracy in a controlled imbalanced setting | none |
| OVF-P08 | Plain CV with settings fixed in advance and preprocessing inside folds | none |
| OVF-P09 | Gap boundary: 0.90 minus 0.80 = 0.10 | overfitting |
| OVF-P10 | Paired gap control: 0.90 minus 0.81 = 0.09 | none |
| OVF-P11 | 299 records and reported score exactly 0.95 | optimistic_small_sample_result |
| OVF-P12 | Paired size control: 300 records, otherwise identical to P11 | none |
| OVF-P13 | Paired score control: 0.949, otherwise identical to P11 | none |
| OVF-P14 | Large gap, winning-CV reporting and repeated test inspection together | overfitting, optimistic_model_selection, test_set_overfitting |
| OVF-P15 | High performance on a stipulated easy, large and correctly evaluated task | none |

### Meaning of the labels

These are **expected warnings under stipulated scenarios and the project's operational
definitions**, not empirically established ground truth about trained models. A score
gap can have other causes, and a small dataset with a high score is not proof of bias.
The assumptions about evaluation practice and sampling are explicit in each description.

The boundary cases deliberately test the chosen cutoffs. The negative label at 300
records does not imply that one more record makes an estimate reliable. Likewise a
gap of 0.09 does not scientifically prove absence of overfitting. Discuss these paired
cases as sensitivity to operational definitions, not independent validation of those
thresholds. No threshold is changed in this task.

P15 stipulates a legitimate high-performing model: its expected list stays empty even
if the system emits a high-score warning. Under the primary protocol, below-threshold
warnings remain visible without counting; under another CF cutoff or the no-CF modes,
they may become counted false alarms. Do not change the label between modes. The
same principle applies to all negative controls, including boundary controls.

### Validation and preservation

`tests/test_patients.py` checks the real case file's schema, minimum coverage, five
diagnoses, complete healthy inputs, label rationale and the three controlled contrasts.
It does not invoke `infer`, `evaluate` or `run_modes`, nor derive labels from outputs.
Arithmetic and dataset summaries are allowed preparation checks, not benchmark runs.

The cases are saved in Git before any benchmark. Record corrections and their reasons
before evaluation; Bernie has now reported reviewing the scenarios/labels. After examining
outcomes, preserve the original set and results; disclose any revised set as a new
experiment. The runner snapshots the exact parsed cases for traceability.

## Consequences

- All five overfitting-family diagnoses are represented, but coverage is small and
  intentionally structured. Seven healthy controls and the paired edge cases are not
  a random sample of real-world workflows. Their counts affect aggregate Q1/Q2.
- The authoring agent has seen the design and thresholds. The cases are not blind,
  and rule-aware boundary checks cannot establish generalization. Cross ownership and
  distinct examples improve review organization but do not remove this dependence.
- `review_status` is review metadata; the runner retains it in snapshots but currently
  does not prevent executing pending cases. Human review before the primary benchmark
  is a workflow requirement, not an implemented lock.
- No changes to rules, source evidence, thresholds or other members' patient files.
  Missing families and the unfinished engine still prevent claiming a complete final
  evaluation. The unit tests of the current code must not be reported as Q1-Q3 results.
- Bernie has reported review and acceptance. Independent test execution and the
  review method remain unspecified; no benchmark validation is claimed.
