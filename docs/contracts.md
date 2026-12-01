# Contracts: knowledge base and inference engine

> **Status: accepted.** Proposed by Alex on 2026-10-15, read by Bernie and Joel on
> 25 Oct and merged on 2026-11-10. Changed on 2026-12-01: one rules file per family
> instead of a single `rules.json` (`decisions/2026-12-01-final-sprint-cuts.md`).
> Changes go through a pull request that the whole team reads before it is merged,
> because every part of the system depends on these formats.

A *contract* is an agreement on the shape of the data that passes between two parts of
the system. With it, each member can build their part in parallel using fake data,
and the parts fit together on integration day. Rationale for the choices:
`decisions/2026-10-15-knowledge-base-contracts.md`.

```
   facts.json  ──┐                                 ┌── conclusions (diagnoses + CF)
   (contract 1)  ├──> INFERENCE ENGINE (contract 3)┤
   rules/*.json──┘     input facts (from the UI)   └── trace (for "how?")
   (contract 2)
```

The knowledge base is a set of JSON files inside the `doctor_ml` package (planned
location: `src/doctor_ml/knowledge_base/`; the project skeleton may adjust it):

```
knowledge_base/
  facts.json                     fact vocabulary, shared by all families (Bernie)
  rules/
    overfitting.json             Alex
    misleading_metrics.json      Bernie
    data_leakage.json            Joel
```

Each member edits only their own rules file, so parallel branches do not collide. The
loader reads the rules files in the order listed above and joins them into one list.
The engine never contains domain knowledge: adding a rule means editing JSON, not
Python.

All examples in this document are **illustrations of the format**. The real facts and
rules are written by the team (see *Fact vocabulary* below).

---

## Contract 1: `facts.json` (fact vocabulary)

Every fact the system can know is declared here, once. Rules may only use declared
facts, so the three rule authors share the same names.

### Kinds of fact

| Kind | Where its value comes from | Example |
|---|---|---|
| `input` | The user (questionnaire); later, automatic extractors | `train_score` |
| `computed` | Arithmetic on other facts, done in Python **before** inference | `train_test_gap` |
| `intermediate` | Concluded by a rule and used by other rules (this makes chaining) | `imbalanced_classes` |
| `diagnosis` | Concluded by a rule and shown to the user | `misleading_accuracy` |

`computed` facts exist because rule conditions only compare a fact with a value; they
cannot subtract two facts. Arithmetic is not reasoning, so it does not belong in rules.

### Fields

| Field | Required for | Meaning |
|---|---|---|
| `name` | all | Unique `snake_case` identifier, used by rules |
| `kind` | all | `input`, `computed`, `intermediate` or `diagnosis` |
| `type` | all | `number`, `boolean` or `choice`. Intermediate and diagnosis facts are always `boolean` |
| `description` | all | One sentence explaining the fact |
| `question` | `input` | Text the questionnaire shows |
| `min`, `max` | `number` inputs (optional) | Allowed range, so the UI can validate answers |
| `choices` | `choice` | List of allowed values |
| `formula` | `computed` | The formula in words; implemented in one Python function |
| `title`, `fix` | `diagnosis` | Short name shown to the user, and how to fix the problem |

### Example (excerpt)

```json
[
  {
    "name": "majority_class_ratio",
    "kind": "input",
    "type": "number",
    "description": "Fraction of the samples that belong to the most frequent class.",
    "question": "What fraction of the samples belong to the most frequent class (0 to 1)?",
    "min": 0,
    "max": 1
  },
  {
    "name": "train_score",
    "kind": "input",
    "type": "number",
    "description": "Score of the model on the training data, between 0 and 1.",
    "question": "What score does the model get on the training data (0 to 1)?",
    "min": 0,
    "max": 1
  },
  {
    "name": "train_test_gap",
    "kind": "computed",
    "type": "number",
    "description": "How much better the model does on training data than on test data.",
    "formula": "train_score - test_score"
  },
  {
    "name": "main_metric",
    "kind": "input",
    "type": "choice",
    "description": "Metric used to report the model's performance.",
    "question": "Which metric do you use to report the model's performance?",
    "choices": ["accuracy", "balanced_accuracy", "f1", "roc_auc", "other"]
  },
  {
    "name": "imbalanced_classes",
    "kind": "intermediate",
    "type": "boolean",
    "description": "One class is much more frequent than the other."
  },
  {
    "name": "misleading_accuracy",
    "kind": "diagnosis",
    "type": "boolean",
    "description": "Accuracy looks good only because the model predicts the majority class.",
    "title": "Misleading accuracy",
    "fix": "Report a metric that accounts for class imbalance, such as balanced accuracy."
  }
]
```

### Fact vocabulary for the prototype

Agreed by the whole team at the start of the final sprint (1 Dec): each member lists
the facts their rules need, and Bernie writes them into `facts.json`. A member who needs
a new fact asks Bernie to add it, so the three families share the same names. Nobody
invents fact names on their own.

---

## Contract 2: rules files (rule format)

Each rules file (`rules/<family>.json`) is a JSON list of rules. A rule says: **IF all conditions hold, THEN the conclusion is true with certainty
`cf`**. Conditions are joined by AND only. An OR is written as two rules with the same
conclusion (MYCIN did the same).

### Fields

| Field | Meaning |
|---|---|
| `id` | Unique: family prefix + number. `OVF-01` overfitting, `MET-01` misleading metrics, `LEAK-01` data leakage |
| `family` | `overfitting`, `misleading_metrics` or `data_leakage` |
| `author` | Team member who wrote the rule |
| `description` | The rule in one plain-English sentence |
| `if` | List of conditions `{"fact", "op", "value"}`; all must hold |
| `then` | Name of an `intermediate` or `diagnosis` fact |
| `cf` | Certainty factor of the rule, a number in (0, 1], taken from the table in *Certainty-factor criterion* below |
| `cf_basis` | Why the rule has that `cf`: `evidence` (`A`, `B`, `C` or `definition`) and `specificity` (`specific`, `other_causes` or `weak_hint`; left out when `evidence` is `definition`) |
| `justification` | Why the conditions suggest the conclusion, in our words |
| `source` | Where the rule comes from: `citation`, `link` (DOI, arXiv ID or official URL), `location` (section or page), `quote` (the exact words of the source that support the rule, checked in the original) and `research_row` (the row of `docs/research/2026-10-24-sources-per-family.md` it was taken from, e.g. `O1`; optional) |
| `design_choices` | What **we** chose and the source does not say: thresholds, and the reasoning behind `cf_basis` |
| `examples` | `fires` and `does_not_fire`: lists of input-fact sets (at least one each) |

Allowed operators: `==`, `!=`, `<`, `<=`, `>`, `>=`. The `value` must match the fact's
`type` (a number for `number`, `true`/`false` for `boolean`, one of the `choices` for
`choice`). To use an intermediate fact, write `{"fact": "imbalanced_classes", "op": "==",
"value": true}`.

### Example: a chain of two rules

`MET-01` concludes an intermediate fact that `MET-02` uses. The sources and thresholds
are real but the rules are only illustrations; the misleading-metrics author decides the
actual rules.

```json
[
  {
    "id": "MET-01",
    "family": "misleading_metrics",
    "author": "Example",
    "description": "If 90% or more of the samples belong to one class, the classes are imbalanced.",
    "if": [
      {"fact": "majority_class_ratio", "op": ">=", "value": 0.9}
    ],
    "then": "imbalanced_classes",
    "cf": 1.0,
    "cf_basis": {"evidence": "definition"},
    "justification": "With so few minority samples, a model can score well by ignoring the minority class.",
    "source": {
      "citation": "scikit-learn User Guide, Model evaluation, 'Balanced accuracy score'",
      "link": "https://scikit-learn.org/stable/modules/model_evaluation.html",
      "location": "Section 3.4.4.4 (accessed 2026-10-15)",
      "quote": "avoids inflated performance estimates on imbalanced datasets",
      "research_row": "M2"
    },
    "design_choices": "The 0.9 threshold is our choice; the source does not give one. CF 1.0 because, with our threshold, 'imbalanced' is true by definition.",
    "examples": {
      "fires": [{"majority_class_ratio": 0.95}],
      "does_not_fire": [{"majority_class_ratio": 0.6}]
    }
  },
  {
    "id": "MET-02",
    "family": "misleading_metrics",
    "author": "Example",
    "description": "Accuracy on imbalanced classes is likely to be misleading.",
    "if": [
      {"fact": "imbalanced_classes", "op": "==", "value": true},
      {"fact": "main_metric", "op": "==", "value": "accuracy"}
    ],
    "then": "misleading_accuracy",
    "cf": 0.8,
    "cf_basis": {"evidence": "B", "specificity": "specific"},
    "justification": "Accuracy rewards predicting the majority class; balanced accuracy corrects for this.",
    "source": {
      "citation": "scikit-learn User Guide, Model evaluation, 'Balanced accuracy score'",
      "link": "https://scikit-learn.org/stable/modules/model_evaluation.html",
      "location": "Section 3.4.4.4 (accessed 2026-10-15)",
      "quote": "avoids inflated performance estimates on imbalanced datasets",
      "research_row": "M2"
    },
    "design_choices": "Evidence B: official documentation, no data. Specific: accuracy on imbalanced classes is the textbook case of this problem. Table gives 0.8.",
    "examples": {
      "fires": [{"majority_class_ratio": 0.95, "main_metric": "accuracy"}],
      "does_not_fire": [
        {"majority_class_ratio": 0.95, "main_metric": "balanced_accuracy"},
        {"majority_class_ratio": 0.5, "main_metric": "accuracy"}
      ]
    }
  }
]
```

### Certainty-factor criterion

The `cf` of a rule is not chosen freely: it comes from two questions about the rule,
recorded in `cf_basis` (`decisions/2026-12-01-certainty-factor-criterion.md`).

1. **Evidence:** what does the source give for this specific claim?
   - `A`: it shows it with data (an experiment, a measured example, a survey of
     published studies);
   - `B`: expert consensus or official documentation, without data;
   - `C`: the recommendation or reasoning of a single author, without data.
2. **Specificity:** how strongly does the observed symptom point to this conclusion?
   - `specific`: it points almost only to this conclusion;
   - `other_causes`: usually this conclusion, but other explanations are possible;
   - `weak_hint`: only useful together with other evidence.

| Evidence \ specificity | `specific` | `other_causes` | `weak_hint` |
|---|---|---|---|
| `A` | 0.9 | 0.7 | 0.4 |
| `B` | 0.8 | 0.6 | 0.3 |
| `C` | 0.7 | 0.5 | 0.3 |

A rule whose conclusion is true **by definition** of its conditions (for example
"95% of the samples are one class" → "imbalanced classes") uses
`{"evidence": "definition"}` and `cf` 1.0.

### Rule tests

`examples` contain **input facts only**. One generic pytest test runs the whole
knowledge base on every example and checks that the rule appears (`fires`) or does not
appear (`does_not_fire`) in the trace. This also tests chaining: `MET-02` only fires if
`MET-01` fired first. Rule authors write examples, not Python.

### What the loader checks

When the knowledge base is loaded, the program stops with a clear error if:
- two rules or two facts share an `id` / `name` (rule ids must be unique across all
  rules files);
- a rule's `family` does not match the file it is in;
- a rule uses a fact that is not in `facts.json`;
- `then` is not an `intermediate` or `diagnosis` fact;
- `cf` is not in (0, 1], an operator is not allowed, or a `value` does not match the
  fact's type;
- a rule has no `fires` or no `does_not_fire` example, or is missing `source` (with
  `citation`, `link`, `location` and `quote`), `cf_basis` or `design_choices`;
- `cf` is not the value that the certainty-factor table gives for its `cf_basis`.

---

## Contract 3: inference engine input and output

### Input

```python
result = infer(rules, facts, chaining=True, use_cf=True)
```

- `rules`: the loaded rules of all families, joined into one list in the loader's
  order (a list of dicts).
- `facts`: a dict from fact name to `{"value": ..., "cf": ...}` with the **input and
  computed** facts. The UI fills it from the questionnaire. An answer the user is sure
  about has `cf` 1.0 (MYCIN's default); the UI may offer less certain answers (for
  example "I think so" = 0.6). Unknown facts are simply left out.
- `chaining` and `use_cf` (added on 2026-12-01 for the ablation, research question Q3;
  both `True` by default):
  - `chaining=False`: conclusions are not reused. A rule fires only if all its
    conditions are about input or computed facts; rules that need an intermediate fact
    never fire. This turns the knowledge base into a plain checklist.
  - `use_cf=False`: every certainty is treated as 1.0 (facts and rules), so every fired
    conclusion has `cf` 1.0.
  The output has the same format in all cases.

### Output

A plain dict that can be turned into JSON as is, so the terminal program, the tests and
the future web can all use it:

```json
{
  "conclusions": {
    "imbalanced_classes": {"cf": 1.0, "rules": ["MET-01"]},
    "misleading_accuracy": {"cf": 0.8, "rules": ["MET-02"]}
  },
  "trace": [
    {
      "step": 1,
      "rule": "MET-01",
      "matched": [{"fact": "majority_class_ratio", "value": 0.95, "cf": 1.0}],
      "premise_cf": 1.0,
      "rule_cf": 1.0,
      "new_cf": 1.0,
      "previous_cf": 0.0,
      "combined_cf": 1.0
    },
    {
      "step": 2,
      "rule": "MET-02",
      "matched": [
        {"fact": "imbalanced_classes", "value": true, "cf": 1.0},
        {"fact": "main_metric", "value": "accuracy", "cf": 1.0}
      ],
      "premise_cf": 1.0,
      "rule_cf": 0.8,
      "new_cf": 0.8,
      "previous_cf": 0.0,
      "combined_cf": 0.8
    }
  ]
}
```

- `conclusions` holds every concluded fact (intermediate and diagnosis). The UI uses
  `kind` in `facts.json` to show diagnoses with their `title` and `fix`.
- `trace` lists every rule that fired, in order. It is the basis of the "how did you
  conclude that?" explanation.

### How the engine reasons (forward chaining with certainty factors)

1. Working memory starts with the input and computed facts.
2. Look for the **first rule, in file order**, that has not fired yet and whose
   conditions all hold. A condition holds if its fact is in working memory, the
   comparison is true, and the fact's CF is above 0. If no rule qualifies, stop.
3. Compute the certainty of the conclusion (formulas below), store it in working
   memory, add a step to the trace and mark the rule as fired. Go back to step 2.

Each rule fires at most once. A rule whose facts are unknown is simply not used, as in
MYCIN's "missing information" criterion (Shortliffe and Buchanan, p. 254).

Certainty formulas (all from Shortliffe and Buchanan, pp. 255-256):

| Step | Formula | Example |
|---|---|---|
| Premise (AND of conditions) | `premise_cf = min(cf of matched facts)` | min(1.0, 0.6) = 0.6 |
| Conclusion of one rule | `new_cf = premise_cf × rule_cf` | 0.6 × 0.8 = 0.48 |
| Two rules, same conclusion | `combined = old + new × (1 − old)` | 0.48 + 0.5 × 0.52 = 0.74 |

The combination formula makes confidence grow with each piece of supporting evidence but
never exceed 1, and the order in which the rules fire does not change the final value.

**Known limitation (accepted for the prototype):** if a rule raises the CF of an
intermediate fact *after* another rule has already used it, the second rule is not
recomputed. Writing the rules that conclude intermediate facts before the rules that use
them avoids this. Revisit after 27 Oct.

**After 27 Oct (not part of this contract yet):** asking only for the facts a rule needs,
and answering "why are you asking this?". Both will extend contract 3.

---

## References

- E. H. Shortliffe and B. G. Buchanan, "A model of inexact reasoning in medicine,"
  *Mathematical Biosciences*, vol. 23, pp. 351-379, 1975,
  doi:10.1016/0025-5564(75)90047-4. Page numbers above refer to its reprint as
  chapter 11 of B. G. Buchanan and E. H. Shortliffe (eds.), *Rule-Based Expert Systems*,
  Addison-Wesley, 1984:
  https://people.dbmi.columbia.edu/shortliffe/Buchanan-Shortliffe-1984/Chapter-11.pdf
- scikit-learn developers, "Model evaluation: quantifying the quality of predictions,"
  section 3.4.4.4 "Balanced accuracy score,"
  https://scikit-learn.org/stable/modules/model_evaluation.html (accessed 2026-10-15).
