# Analysis of the first four-mode evaluation

Run date: 2026-12-02, 09:23:33 UTC. Responsible member: Bernie; analysis drafted by
Codex at his explicit request. Human review of this analysis is pending. Bernie
reviewed the patient sets before execution; Alex's remaining engine/rule/protocol
reviews have not been reported complete. This run must not be described as his approval.

Subsequent status update (2026-12-02): Bernie reports that Alex has now completed
those outstanding reviews. No details of his review procedure were provided. This
updates review status only; the recorded run, its input snapshot and conclusions
remain unchanged, and review of this analysis itself has not been explicitly reported.

## Evidence and scope

- Raw outputs: [results.md](results.md) and [results.json](results.json).
- Code revision: `9ced94b8a0e29d9cd1a20745ebf594e859667636`; working tree clean at
  execution. All 46 cases had `review_status: reviewed`.
- Fixed protocol: `2026-12-01-primary-v1`; detection CF >= 0.5, Q1 >= 0.8, Q2 <= 0.1.
- 24 cases with expected problems and 22 controls; 32 expected diagnosis instances.
  Q1's denominator is 32 diagnoses, not 24 cases or 46 cases. Q2's denominator is
  22 controls; several alarms on one control count only once.
- The JSON records parsed patients, rule definitions, fact definitions, protocol,
  SHA-256 hashes, per-patient conclusions/CFs and code provenance. It does not store
  the engine's full firing trace. The Markdown contains counts and per-case errors.
- No patient labels, rules, CFs, code or thresholds were changed after seeing outcomes.
  These are results on stipulated synthetic cases, not measured trained models.

## Q1 and Q2

| Mode | Expected diagnoses detected (Q1) | Healthy cases with alarms (Q2) | Unexpected diagnoses on sick cases | Targets |
|---|---:|---:|---:|---|
| Full | 27/32 = 84.38% | 1/22 = 4.55% | 0 | Both met |
| Without CF | 32/32 = 100.00% | 4/22 = 18.18% | 2 | Q1 met; Q2 not met |
| Without chaining | 17/32 = 53.12% | 0/22 = 0.00% | 0 | Q1 not met; Q2 met |
| Checklist (both off) | 20/32 = 62.50% | 0/22 = 0.00% | 0 | Q1 not met; Q2 met |

Percentages are rounded for display only. Verdicts use exact ratios. The full mode
is the only configuration that meets both predefined aggregate targets on this set.
This is not 84.38% overall accuracy and does not establish real-world usefulness.

Grouping the full mode by **patient-file family**, not by inferred diagnosis:

| Patient family | Expected diagnoses detected | Controls with alarms |
|---|---:|---:|
| Overfitting | 10/10 = 100% | 0/7 |
| Misleading metrics | 10/10 = 100% | 1/8 |
| Data leakage | 7/12 = 58.33% | 0/7 |

The protocol's goals apply to the aggregate. These descriptive subgroup counts show
what that aggregate hides: missed expected diagnoses concentrate in leakage, and the
only counted full-mode false alarm is in metrics. There are too few cases to estimate
population error rates or claim statistically significant differences.

## Full-mode errors and their causes

| Cases | Expected or unexpected diagnosis | Observed result | Interpretation |
|---|---|---|---|
| LEAK-P03, LEAK-P11, LEAK-P14 | Expected `preprocessing_leakage` | Emitted by LEAK-03 with CF 0.4; not counted | Three Q1 misses caused by the fixed detection cutoff, not failure to fire the rule. |
| LEAK-P05, LEAK-P09 | Expected `possible_hidden_leakage` | Emitted by LEAK-06 with CF 0.3; not counted | Two more below-cutoff misses. P05 stipulates a post-outcome proxy absent from the input vocabulary; P09 is an operational screening-boundary case, not confirmed leakage. |
| MET-P15 | Unexpected `misleading_f1` on a healthy control | Emitted by MET-03 with CF 0.7; counted | The broad imbalance-plus-F1 rule cannot represent minority-positive-class choice or complementary reporting. The scenario stipulates a valid limited claim. |

All five full-mode misses are present as weak warnings. That distinction matters:
the program did warn, but those warnings do not meet the agreed definition of detected.
Keep them as misses and preserve their expected labels. CF 0.3/0.4 is not a calibrated
probability, and being below cutoff does not mean the underlying practice is safe.

The MET-P15 false alarm is consistent with the previously documented representation
limit. Its expected label remains empty. Its narrative is used to establish the
intended case, but the engine sees only `facts`; it cannot read contextual prose.

## Q3: what the ablations show

**Chaining, with CF retained:** full mode detects 27 rather than 17 expected diagnoses,
a gain of 10/32 or 31.25 percentage points. The additional counted diagnoses are:

- `overfitting`: OVF-P01, OVF-P09, OVF-P14;
- `optimistic_small_sample_result`: OVF-P05, OVF-P11;
- `misleading_accuracy`: MET-P01, MET-P09, MET-P13;
- `misleading_f1`: MET-P02;
- `roc_auc_hides_false_positives`: MET-P03.

These diagnoses depend on intermediate facts. Chaining also enables the MET-P15
false alarm, so the Q2 change is 0/22 to 1/22, not a pure improvement on every axis.
The disabled-chaining mode still computes arithmetic input facts, but excludes
rules requiring inferred intermediate facts.

**CF filtering, with chaining retained:** without CF, all fired conclusions receive
CF 1.0 by contract. Five expected weak warnings now count, increasing Q1 from 27/32
to 32/32. However, the extra healthy alarms are LEAK-P15, OVF-P12 and OVF-P15, all
`possible_hidden_leakage`; MET-P15 remains an alarm in both modes. Q2 rises from
1/22 to 4/22. OVF-P05 and OVF-P11 also acquire unexpected hidden-leakage diagnoses
on cases whose expected problem is small-sample optimism. Those two alarms are
reported separately and are not added to Q2's healthy-case denominator.

**Compared with the plain checklist:** full mode detects seven more expected diagnoses
(27 versus 20), at the cost of one additional healthy-case alarm. The checklist gains
three direct preprocessing warnings by removing CF filtering, but loses the ten
counted chain-dependent detections above; hidden-leakage reasoning is also disabled.
Thus zero observed false alarms in the checklist does not establish a better system:
its Q1 is only 62.50% and fails the target.

The supported conclusion is that chaining improves coverage and CF filtering reduces
counted alarms on this constructed benchmark, with an explicit sensitivity cost.
It does not prove that the selected CF values are calibrated or that a rule system
outperforms every possible checklist: the comparison disables parts of this same
knowledge-base representation, without flattening chains into equivalent direct rules.

## Limitations and follow-up

1. The cases are small, hand-written, rule-aware and intentionally include boundaries.
   Their mix is not a random sample. One additional healthy alarm changes Q2 by about
   4.55 percentage points. A zero in a small subgroup is not proof of absence of risk.
2. Cross-author independence is incomplete: Bernie delegated all patient sets to
   Codex, including the metric family whose rules he owns. Human review is recorded,
   but neither that review nor distinct narratives makes the original design blind.
3. Some labels are operational expected warnings; others rely on contextual information
   absent from the facts. These limitations were declared before outcomes and must
   accompany any aggregate result. Do not equate every expected warning with proven
   real-world bias or leakage.
4. All known inputs use CF 1.0 in the runner. This experiment does not evaluate missing
   or uncertain user answers, questionnaire usability, macOS integration or real models.
5. Alex still needs to complete the assigned reviews. LEAK-03's evidence/CF rationale
   and MET-03's broad applicability deserve discussion; outcomes alone do not justify
   changing their CFs. Adding context questions or trying a different operating point
   are future experiments, not changes to this primary run.

Preserve these raw outputs. If the team changes rules, inputs or thresholds, version
the change and use a new `--output` path. Report it as a subsequent experiment with
the reason disclosed; do not overwrite the baseline or relabel errors to improve it.

## Verification

The CLI completed all four modes. An independent recount from saved conclusions and
the frozen expected labels reproduced every matched/missed/unexpected list, all four
aggregate counts, rates and target verdicts. All four input hashes were recomputed;
the snapshot patients and protocol match the current files, with unique case IDs.
The latest unchanged code suite had 280 passing tests before this run. No implementation
change or additional test suite rerun was needed to generate and analyse these outputs.

No additional inference runs or threshold searches were used to produce this analysis.
