---
date: 2026-12-01
status: accepted
deciders: Bernie (selection delegated to Codex)
---

# Configurable evaluation thresholds fixed before the benchmark

## Context

The final sprint requires an explicit protocol before running the evaluation. Bernie
authorized Codex to select and implement appropriate values, document their rationale
and alternatives for the IEEE report, and make them easy to change. This record accepts
the implementation under that authorization; Alex's review has not been reported and
must not be claimed. No benchmark results were available or generated for this choice.

These are evaluation thresholds, not new certainty factors for individual rules.
Rule CFs remain governed by `2026-12-01-certainty-factor-criterion.md`. They are not
calibrated probabilities, so CF 0.5 does not mean a 50% chance of being correct.

## Options considered

| Parameter | Alternatives and tradeoffs | Choice and rationale |
|---|---|---|
| Minimum diagnosis CF | 0.3 includes weak warnings and may catch more expected problems, but can flag more healthy cases. 0.8 requires strong support and can miss moderate diagnoses, including an isolated overfitting conclusion at CF 0.6. | **0.5** separates the current rubric's weak hints (0.3-0.4) from moderate support (0.5 and above). It matches the sprint proposal and proposed CLI wording. This is a semantic operating point, not an empirically optimal cutoff. |
| Minimum Q1 detection rate | 0.7 is more permissive; 0.9 or 1.0 is a more demanding coverage goal. These goals change the success verdict, not which diagnoses the system produces. | **0.8** requires four out of five expected diagnoses to be detected while allowing some misses in an exploratory prototype. It is the sprint's proposed engineering target, not a result predicted from evidence. |
| Maximum Q2 false-alarm rate | 0.0 demands no observed alarms on healthy cases; 0.2 tolerates one in five and weakens the aim of staying quiet on healthy models. | **0.1** allows alarms on no more than one in ten healthy cases. This deliberately sets a stricter tolerance for healthy-case alarms than for missed expected diagnoses. It is a project target, not a validated deployment standard. |
| Where values live | Python constants require code edits. Command-line overrides alone are easy to lose. JSON stores a complete, reviewable configuration with no extra dependency. | One **JSON protocol file**, loaded explicitly, with a unique ID and validated fields. Alternate files support separate experiments without replacing the primary protocol. |

The numerical goals are transparent design choices for a student prototype; there is
no empirical or literature basis for claiming that exactly 0.8 and 0.1 are optimal.
Observed results must be reported even if these goals are not met.

## Decision

The primary configuration is `evaluation/protocol.json`:

```json
{
  "protocol_id": "2026-12-01-primary-v1",
  "detection_cf_min": 0.5,
  "q1_min_detection_rate": 0.8,
  "q2_max_false_alarm_rate": 0.1
}
```

Detection uses **CF >= detection_cf_min**, and only facts of kind `diagnosis` count.
Intermediate facts do not count as diagnoses. Lower-CF conclusions remain available
as warnings; excluding them from detection does not mean the underlying practice is
safe. In particular, if a low-CF diagnosis is expected, it remains in the Q1 denominator
and counts as missed when below threshold. Do not remove difficult expected diagnoses
to improve the score.

- **Q1:** detected expected diagnoses / all expected diagnoses in sick patients. Each
  expected diagnosis counts once per patient. It is not the fraction of patients with
  any alarm. Pass when Q1 >= the configured minimum.
- **Q2:** healthy patients with at least one detected diagnosis / all healthy patients.
  A healthy patient with multiple alarms still counts once. Pass when Q2 <= the maximum.
  This is a patient-level false-alarm rate, not a pooled per-diagnosis false-positive rate.
- **Unexpected diagnoses on sick patients:** report separately; correct detections must
  not conceal extra alarms. The runner implements this accounting in the next step.
- **Q3:** use the same patients and protocol for all four chaining/CF configurations.
  With CF disabled, fired conclusions have CF 1.0 under the engine contract; discuss
  that consequence rather than interpreting it as measured certainty.
- Compare unrounded rates. Preserve numerator and denominator. An empty denominator
  means undefined (`None`), not zero errors or automatic success.

### Flexibility and reproducibility

`load_protocol(path)` reads a complete configuration. `detected_diagnoses(...)` applies
the detection threshold; `assess_targets(...)` applies Q1/Q2 goals and returns counts,
rates, verdicts and a copy of the exact active configuration. The future runner must
save that configuration, knowledge-base/code revision and patient set with each result.
These helpers are implemented now; the end-to-end runner and results file are not.

To propose a different operating point, copy the JSON file, give it a different
`protocol_id`, and change the desired values. All proportions use 0-1, not 0-100.
The CF threshold must be in (0, 1]; Q1/Q2 targets may be in [0, 1]. Missing keys,
unknown keys, non-finite numbers, booleans and numeric strings are rejected.

Example for the future runner or a Python caller:

```python
from evaluation.protocol import load_protocol

protocol = load_protocol("evaluation/protocol-strict.json")
```

That alternate file is an example, not a generated artifact. No CLI override is
claimed to exist yet. JSON defaults are the single source of the numeric policy.

Before seeing benchmark outcomes, a revised primary protocol may be recorded in a
new dated decision with its reason and a new ID. Once outcomes are inspected, keep
the original primary result and label later changes as exploratory/sensitivity work;
do not overwrite the original to obtain a passing verdict. Candidate sensitivity
cutoffs are **0.3, 0.5 and 0.8**, holding Q1/Q2 goals and patients fixed. Report all
three if this analysis is performed, not just the best. Empirical selection of an
operating point would require separate development cases and untouched evaluation
cases; it is future work, not a property of the chosen defaults.

## Consequences

- The three values can change through data files without rewriting calculation code.
  Changes to evaluation goals affect verdicts only; changes to the CF cutoff affect
  counts. Neither changes inference, rule CFs or the underlying conclusions.
- Small samples give coarse rates: with nine healthy cases, one alarm is 11.1% and
  fails the 10% target. With ten, one is 10% and passes. Do not round a failure into
  a pass or add easy cases after seeing results. Always report the raw counts.
- These hand-written cases do not establish population-level reliability or statistical
  significance. Report descriptive results and limited coverage, even if targets pass.
- JSON and validation use only the standard library. `pyproject.toml` adds the project
  root to pytest's Python path so tests can import the separate `evaluation` package;
  this does not add a runtime dependency or change the lockfile.
- Review update (2026-12-01): Bernie reported reviewing steps 1 and 2 and authorized
  pushing the current work. The exact review procedure was not reported. The sprint
  originally requests agreement with Alex; Alex's agreement is not inferred from
  Bernie's review. No benchmark has been run.

### Text prepared for the IEEE report (Methodology and Discussion)

Before evaluating the system, we specified a primary operating point with a minimum
diagnosis certainty factor of 0.5. This cutoff separates weak hints from moderate
support in our existing certainty-factor rubric; it is not a probability threshold
calibrated from data. We set engineering targets of at least 80% detection of expected
diagnoses and alarms on at most 10% of healthy patients. These targets express the
prototype's intended balance between coverage and unnecessary warnings rather than
literature-derived optimal values. Thresholds are externalized in a versioned JSON
configuration, and the scoring helpers preserve the active values and raw counts.
Changing the detection cutoff affects which conclusions count, whereas changing the
success targets affects only the evaluation verdict. Small, hand-written patient sets
limit the generality of any observed performance. Sensitivity analyses, if performed,
will retain the primary result and separately report the predeclared CF cutoffs of
0.3, 0.5 and 0.8. No evaluation outcomes are claimed in this protocol record.

### Supporting references and their limits

- Project requirements: `docs/sprint-tasks.md`, section 4; `docs/contracts.md`, contract
  3; `docs/plan.md`, research questions; `2026-12-01-certainty-factor-criterion.md`.
- scikit-learn User Guide, section 3.3, "Tuning the decision threshold for class
  prediction", https://scikit-learn.org/stable/modules/classification_threshold.html
  (consulted 2026-12-01). Explains that threshold choices depend on the objective and
  change decision outcomes, and discusses validation data for tuning. Applying those
  methodological principles to this rule-based system is our design judgment. The
  page does **not** justify our particular numeric values or turn CFs into probabilities.
