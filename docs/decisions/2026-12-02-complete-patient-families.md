---
date: 2026-12-02
status: reviewed by Bernie before benchmark; Alex follow-up pending
deciders: Bernie (explicitly delegated drafting to Codex)
---

# Complete the leakage and misleading-metrics patient sets

## Context

Bernie explicitly requested generating the patients originally assigned to Alex
(data leakage) and Joel (misleading metrics), because they could not do it. This
authorizes these two file additions despite the sprint's normal file-ownership rule.
It does not establish their authorship or approval. No other member's journal,
rules, or shared plan is edited.

Before writing cases, `git pull --ff-only` updated the checkout from `a248ee7` to
`a9e407d`, bringing Alex's engine and its tests. The two patient files were still
absent. No benchmark was run or inspected when selecting the labels.

## Options considered

- Wait for the original owners: preserves the planned division of work but conflicts
  with Bernie's explicit request to complete the missing cases now.
- Attribute the drafts to the original owners: misleading. Record Bernie as the
  responsible delegating human, Codex as the drafting tool and the original owner
  separately; leave human review pending.
- Copy rule examples or label by engine outputs: fast but circular. Draft original
  scenarios from the documented pitfalls and state each expected-label rationale.
- Exclude weak-CF problems to improve Q1: would conceal the protocol's tradeoff.
  Include them and retain the same expected list in all four modes.
- Use only cases perfectly represented by current questions: easier but hides
  vocabulary limitations. Include contextual controls and a missing-input-vocabulary
  example, clearly distinguished from operational boundary checks.

## Decision

Add **15 leakage cases** (8 non-empty expected lists, 7 empty) and **16 metric cases**
(8 non-empty, 8 empty). With the unchanged 15 overfitting patients, there are **46
cases: 24 with expected problems and 22 controls**, and **32 expected diagnosis
instances** (10 overfitting, 12 leakage, 10 metrics).

Each file covers its five diagnoses, includes more than three healthy controls,
multi-problem cases and paired numerical boundary cases. Every case supplies all
13 input facts, never computed facts or manually chosen CFs. Scores and circumstances
are stipulated synthetic examples, not measured training runs.

Every new case records `designed_by: Bernie`, `generation_tool: Codex`,
`planned_owner: Alex` or `Joel`, and `review_status: reviewed`. These fields describe
responsibility and provenance, not a claim that Bernie manually wrote the scenarios.
Bernie has confirmed reviewing all 31 new cases and authorized publication. He has
assigned the remaining reviews to Alex; completion of Alex's review is not claimed.
The exact review method and independent test execution were not reported.

### Coverage

| Case | Group | Expected diagnoses |
|---|---|---|
| LEAK-P01 | ordinary_problem | feature_selection_leakage |
| LEAK-P02 | ordinary_problem | subject_leakage |
| LEAK-P03 | weak_warning | preprocessing_leakage |
| LEAK-P04 | ordinary_problem | oversampling_leakage |
| LEAK-P05 | unrepresented_cause | possible_hidden_leakage |
| LEAK-P06 | healthy_control | none |
| LEAK-P07 | healthy_control | none |
| LEAK-P08 | healthy_control | none |
| LEAK-P09 | score_boundary | possible_hidden_leakage |
| LEAK-P10 | score_boundary | none |
| LEAK-P11 | multiple_problems | feature_selection_leakage, subject_leakage, preprocessing_leakage, oversampling_leakage |
| LEAK-P12 | healthy_control | none |
| LEAK-P13 | healthy_control | none |
| LEAK-P14 | multiple_problems | feature_selection_leakage, preprocessing_leakage |
| LEAK-P15 | healthy_high_score | none |
| MET-P01 | ordinary_problem | misleading_accuracy |
| MET-P02 | ordinary_problem | misleading_f1 |
| MET-P03 | ordinary_problem | roc_auc_hides_false_positives |
| MET-P04 | ordinary_problem | no_better_than_baseline |
| MET-P05 | ordinary_problem | misleading_cross_dataset_comparison |
| MET-P06 | healthy_control | none |
| MET-P07 | healthy_control | none |
| MET-P08 | healthy_control | none |
| MET-P09 | imbalance_boundary | misleading_accuracy |
| MET-P10 | imbalance_boundary | none |
| MET-P11 | baseline_boundary | none |
| MET-P12 | baseline_boundary | no_better_than_baseline |
| MET-P13 | multiple_problems | misleading_accuracy, no_better_than_baseline, misleading_cross_dataset_comparison |
| MET-P14 | healthy_control | none |
| MET-P15 | healthy_metric_context | none |
| MET-P16 | healthy_control | none |

### Meaning of expected labels

- LEAK-P03, P11 and P14 retain `preprocessing_leakage`. The current rule CF is 0.4,
  below the primary 0.5 cutoff. An emitted weak warning can therefore still be a
  missed expected diagnosis in Q1. This is a declared scoring tradeoff, not a reason
  to erase the problem, lower the threshold after evaluation or count it as healthy.
- LEAK-P05 stipulates a post-outcome proxy. The current questionnaire has no field
  for that cause. Its narrative justifies expecting investigation, but the engine
  only sees `facts`, not the narrative; the high-score heuristic has CF 0.3.
- LEAK-P09/P10 exercise the operational 0.95 screening boundary, not established
  leakage. The labels represent expected screening under that convention.
  In contrast, LEAK-P15 is stipulated clean despite a high score.
- MET-P15 stipulates correctly contextualized minority-class F1 and stays healthy.
  MET-P02 stipulates misleading majority-class F1. The input vocabulary cannot
  represent positive-class choice or complementary reporting. This intentionally
  tests a limitation of the broad F1 warning; do not relabel after observing an alarm.
- MET-P09/P10 use majority ratio 0.80/0.79. MET-P12/P11 use accuracy 0.649/0.65
  with majority ratio 0.63: baseline margins 0.019/0.020. These test chosen cutoffs,
  not scientific discontinuities or statistical significance.
- Paired leakage controls change only feature-selection timing, entity overlap,
  preprocessing timing or resampling timing. The descriptions explain the matched
  workflow changes. All empty lists remain empty in every engine mode.

The design follows the local pitfall descriptions in `docs/knowledge-base-design.md`
and `docs/research/2026-12-01-sources-pitfalls.md`, with the existing protocol and
contracts. It makes no new bibliographic verification, source quote or empirical
claim. Existing source/CF concerns, including LEAK-03, remain for the rule owners.

## Consequences

The planned independent cross-author evaluation is **not fully preserved**:
Bernie owns the metric rules and delegated these metric patients to the same assistant
that has seen the design. This must be disclosed in the report. Different narratives
do not establish blindness or independence; a later independent review strengthens
scrutiny but cannot retroactively make the original drafting blind.

The benchmark mixes ordinary scenarios, operational boundary checks and deliberate
representation-limit cases. Aggregate Q1/Q2 describe this constructed case mix, not
estimated performance on a random population. Report case-level errors and groups
alongside aggregates. The diagnosis name `no_better_than_baseline` denotes a small
practical margin here, not a statistical test.

Validation: 20 patient checks pass; the full Windows suite reports **271 passed,
1 skipped** (optional Streamlit module). New checks validate both files, family
coverage, provenance, complete controls, paired contrasts and joint loading without
duplicate IDs. Engine/rule unit tests from the pull run on their own fixtures; none
of these checks evaluates the new patient sets. No `evaluation/results.md` or
`results.json` is generated.

Publication check after integrating Alex's Streamlit dependency: **280 tests passed**,
including the nine web tests, with none skipped. Only review metadata changed in the
31 new cases; their facts and expected labels remain identical to the drafted version.

Save the cases before the first benchmark. Bernie has reported reviewing these drafts.
Corrections before evaluation need recorded reasons; changes after outcomes require
a disclosed new experiment. No rules, CFs, protocol thresholds or engine code change.
