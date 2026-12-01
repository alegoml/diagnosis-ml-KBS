# Knowledge-base design: rules, sources and facts

> Draft of the whole knowledge base before it is written as JSON. Proposed on 2026-12-01
> by the AI tool (Claude Code) at Alex's request; **each family owner must review and
> approve their rules** (Alex: overfitting, Bernie: misleading metrics, Joel: data
> leakage) and be able to explain them. Status: **approved by the team on 2026-12-01**;
> written as JSON in `src/doctor_ml/knowledge_base/` the same day.
> Decision on how sources were chosen: `decisions/2026-12-01-rule-source-selection.md`.

## 1. How the source of each rule was chosen

Each rule has **one primary source**: the one that best supports that specific rule. The
criteria, applied in this order:

1. **Stated and verified.** The source states the rule's claim, and we have a verbatim
   quote checked in the original (`research/` files). No quote, no rule.
2. **Academic first.** A peer-reviewed paper is preferred over documentation
   (the rubric rewards "high-quality, relevant, correctly cited academic sources").
   Documentation is chosen only when it is the most direct statement of the claim.
3. **Strongest evidence for this claim.** Evidence level A (shown with data) over B
   (consensus or official documentation) over C (one author's reasoning), judged for the
   specific claim, not for the paper as a whole.
4. **Closest to the symptom.** The source talks about the same observable situation the
   rule asks the user about.
5. **Version we read.** The published version when we read it; otherwise the read
   version is named.
6. **Compact bibliography.** When two sources are equally good, reuse one already chosen.
7. **Excluded:** sources read only as abstract or metadata, numbers quoted second-hand,
   unreviewed preprints (MLCheck), and weak sources (Powers 2011: one author, defunct
   journal, no DOI).

Thresholds and certainty factors are **our design choices** (`contracts.md`,
"Certainty-factor criterion"). Convention for diagnoses: the user's answer says that a
practice happened; the CF says how confident we are that **it makes the reported score
misleading**.

## 2. Selected sources (12)

| Key | Reference | Type | Used by |
|---|---|---|---|
| SKL | scikit-learn developers, User Guide 1.9 (§3.5.1 Validation curve; §3.4.8 Dummy estimators), https://scikit-learn.org/1.9/ | Official documentation | OVF-01, OVF-02, MET-05 |
| VS06 | S. Varma, R. Simon, BMC Bioinformatics 7:91, 2006, doi:10.1186/1471-2105-7-91 | Journal, simulation | OVF-03, OVF-04 |
| REFORMS | S. Kapoor et al., Science Advances 10(18):eadk3452, 2024, doi:10.1126/sciadv.adk3452 | Journal, expert consensus | OVF-05 |
| VAR18 | G. Varoquaux, NeuroImage 180:68-77, 2018, doi:10.1016/j.neuroimage.2017.06.061 (arXiv:1706.07581 read) | Journal, experiments | OVF-06 |
| VAB19 | A. Vabalas et al., PLOS ONE 14(11):e0224365, 2019, doi:10.1371/journal.pone.0224365 | Journal, survey + simulation | OVF-07 |
| CJ20 | D. Chicco, G. Jurman, BMC Genomics 21:6, 2020, doi:10.1186/s12864-019-6413-7 | Journal, worked cases | MET-01, MET-02, MET-03 |
| SR15 | T. Saito, M. Rehmsmeier, PLOS ONE 10(3):e0118432, 2015, doi:10.1371/journal.pone.0118432 | Journal, simulation | MET-04 |
| JENI13 | L. A. Jeni, J. F. Cohn, F. De la Torre, IEEE ACII 2013, doi:10.1109/ACII.2013.47 (NIH author manuscript read) | Conference, experiments | MET-06 |
| ROS24 | M. Rosenblatt et al., Nature Communications 15:1829, 2024, doi:10.1038/s41467-024-46150-w | Journal, experiments | LEAK-01, LEAK-02 |
| YANG22 | C. Yang et al., ASE '22, doi:10.1145/3551349.3556918 (arXiv:2209.03345 read) | Conference, corpus analysis | LEAK-03 |
| WHA22 | S. Whalen et al., Nature Reviews Genetics 23:169-181, 2022, doi:10.1038/s41576-021-00434-9 | Journal, review with demos | LEAK-04 |
| KAUF11 | S. Kaufman, S. Rosset, C. Perlich, KDD '11, doi:10.1145/2020408.2020496 | Conference, expert reasoning | LEAK-05, LEAK-06 |

All 12 references were checked on 2026-12-01 against the verified source lists in
`research/2026-10-24-sources-per-family.md` and `research/2026-12-01-sources-pitfalls.md`
(section 4); the Varoquaux 2018 DOI, missing there, was checked directly in Crossref. The
locations of the CJ20, SR15, VS06 and REFORMS quotes were re-checked in the open-access
full texts, and the YANG22 quote in the arXiv PDF (page 3).

## 3. Facts

| Fact | Kind | Type | Question or formula |
|---|---|---|---|
| `train_score` | input | number 0-1 | What score does the model get on the data it was trained on? |
| `test_score` | input | number 0-1 | What is the score you report for the model (same metric)? |
| `reported_score_origin` | input | choice | Where does the reported score come from? `held_out_test`, `training_data`, `best_cv_score_of_search` (e.g. `GridSearchCV.best_score_`), `nested_cv`, `plain_cv` |
| `test_set_reused` | input | boolean | Did you use the test set to choose between models or settings? |
| `n_samples` | input | number ≥ 1 | How many samples does your dataset have? |
| `majority_class_ratio` | input | number 0.5-1 | What fraction of the samples belong to the most frequent class? |
| `main_metric` | input | choice | Which metric do you report? `accuracy`, `balanced_accuracy`, `f1`, `roc_auc`, `pr_auc`, `mcc`, `other` |
| `minority_class_is_target` | input | boolean | Is the rare class the one you most want to detect? |
| `compared_with_different_class_ratio` | input | boolean | Do you compare your score with a result obtained on data with a different class ratio? |
| `feature_selection_before_split` | input | boolean | Did you select features using all the data, before splitting into train and test? |
| `repeated_entities_split_randomly` | input | boolean | Can the same subject (patient, user, ...) appear in both the training and the test data? |
| `preprocessing_before_split` | input | boolean | Did you fit scaling, imputation or PCA on all the data before splitting? |
| `resampling_before_split` | input | boolean | Did you oversample, undersample or balance the classes before splitting? |
| `train_test_gap` | computed | number | `train_score - test_score` |
| `accuracy_over_baseline` | computed | number | `test_score - majority_class_ratio` (meaningful only when the metric is accuracy) |
| `large_generalization_gap` | intermediate | boolean | — |
| `small_sample` | intermediate | boolean | — |
| `imbalanced_classes` | intermediate | boolean | — |
| `suspiciously_high_score` | intermediate | boolean | — |

Diagnoses (15): `overfitting`, `in_sample_evaluation`, `optimistic_model_selection`,
`test_set_overfitting`, `optimistic_small_sample_result`, `misleading_accuracy`,
`misleading_f1`, `roc_auc_hides_false_positives`, `no_better_than_baseline`,
`misleading_cross_dataset_comparison`, `feature_selection_leakage`, `subject_leakage`,
`preprocessing_leakage`, `oversampling_leakage`, `possible_hidden_leakage`.

## 4. Reasoning chains

```
train_score, test_score → train_test_gap → OVF-01 large_generalization_gap → OVF-02 overfitting
n_samples → OVF-06 small_sample ─────────────────────────┐
test_score → LEAK-05 suspiciously_high_score ────────────┼→ OVF-07 optimistic_small_sample_result  (across families)
                                         └───────────────────→ LEAK-06 possible_hidden_leakage
majority_class_ratio → MET-01 imbalanced_classes → MET-02 / MET-03 / MET-04
```

## 5. Rules

Each row: conditions → conclusion; source and why it was chosen (criteria numbers from
section 1) and the main alternative not chosen; verbatim quote and location; `cf_basis`
→ `cf`; design choices.

### Overfitting (owner: Alex)

**OVF-01** `train_test_gap >= 0.10` → `large_generalization_gap` (intermediate).
- Source: SKL §3.5.1 "Validation curve" (research row O1). Why: the most direct
  statement that "training high, validation low" is the signal of overfitting (4). No
  peer-reviewed source we read defines the gap itself.
- Quote: "If the training score is high and the validation score is low, the estimator is overfitting and otherwise it is working very well."
- `cf_basis`: definition → **1.0** (with our threshold, a gap of 0.10 or more *is* a large gap).
- Design: the 0.10 threshold is ours; no source gives one. VAR18 Table 1 shows that
  sampling noise alone is about ±6-10% for 100-300 samples, so a smaller gap can be noise.

**OVF-02** `large_generalization_gap == true` → `overfitting`.
- Source: SKL §3.5.1 (O1). Why: same as OVF-01 (4). Alternative: Lones 2024 §4.1 (C, a
  single author's guide) — lower evidence (3).
- Quote: as OVF-01.
- `cf_basis`: B, other_causes → **0.6**. Other causes of a gap: a test set from a
  different distribution, or a very small test set.

**OVF-03** `reported_score_origin == "training_data"` → `in_sample_evaluation`.
- Source: VS06, Background (O13). Why: peer-reviewed (2), reused from OVF-04 (6).
  Alternative: Kapoor & Narayanan 2023 [L1.1] says the same as a "textbook example", also
  without its own data; VS06 adds "usually zero" error.
- Quote: "Testing the classifier on the same samples that were used to train it gives the re-substitution estimate of the true error, which is known to give falsely low (usually zero) error estimates for small n."
- `cf_basis`: B (VS06 states it citing earlier work, no own data), specific → **0.8**.

**OVF-04** `reported_score_origin == "best_cv_score_of_search"` → `optimistic_model_selection`.
- Source: VS06, Abstract (O11). Why: simulation with numbers (3): mean CV error 37.8% and
  41.7% when the true error is 50%; exactly the "best score of the search" situation (4).
  Alternatives: Cawley & Talbot 2010 (A, but more theoretical), Vabalas 2019 (A).
- Quote: "The CV error estimate for the classifier with the optimal parameters was found to be a substantially biased estimate of the true error that the classifier would incur on independent data."
- `cf_basis`: A, specific → **0.9**.

**OVF-05** `test_set_reused == true` → `test_set_overfitting`.
- Source: REFORMS, item 5d "Model selection method" (L8; the same pitfall as O7). Why: consensus of 19
  experts (3: B over Lones's C). Alternative: Yang 2022 (A) shows how common it is
  (18.5% of notebooks) but not that it inflates the score (4).
- Quote: "Testing multiple models on the holdout set and choosing the one with the best performance on the holdout set can result in an overoptimistic estimate of performance."
- `cf_basis`: B, specific → **0.8**.

**OVF-06** `n_samples < 300` → `small_sample` (intermediate).
- Source: VAR18, Abstract and Table 1 (O15). Why: the only source that turns sample size
  into error bars (3, 4).
- Quote: "Simple experiments show that sample sizes of many neuroimaging studies inherently lead to large error bars, eg ±10% for 100 samples."
- `cf_basis`: definition → **1.0**.
- Design: 300 is ours, from VAR18 Table 1 (n = 300 → ±6%; n = 100 → ±10%; n = 30 → ±15%).

**OVF-07** `small_sample == true` AND `suspiciously_high_score == true` → `optimistic_small_sample_result` (chain across families).
- Source: VAB19, Abstract (O14). Why: survey of 55 studies with a measured relationship
  (r = −0.70) between small samples and higher reported accuracy (3, 4).
- Quote: "Our review of studies which have applied ML to predict autistic from non-autistic individuals showed that small sample size is associated with higher reported classification accuracy."
- `cf_basis`: A, other_causes → **0.7** (one domain; a small, easy problem can score high honestly).

### Misleading metrics (owner: Bernie)

**MET-01** `majority_class_ratio >= 0.8` → `imbalanced_classes` (intermediate).
- Source: CJ20, Conclusions (M5). Why: peer-reviewed with worked cases (2, 3); reused by
  MET-02 and MET-03 (6).
- Quote: "Accuracy and F1 score, although popular, can generate misleading results on imbalanced datasets, because they fail to consider the ratio between positive and negative elements."
- `cf_basis`: definition → **1.0**.
- Design: 0.8 is ours; no source gives a threshold (the 90/10, 91/9 and 99/1 figures in
  the sources are examples). 0.8 is chosen so that a trivial classifier already gets 80%
  accuracy.

**MET-02** `imbalanced_classes == true` AND `main_metric == "accuracy"` → `misleading_accuracy`.
- Source: CJ20, Conclusions (M5). Why: worked use case (accuracy 0.90 for a useless
  classifier) (3). Alternatives: scikit-learn §3.4.4.4 (B), Lones §4.6 (C).
- Quote: as MET-01.
- `cf_basis`: A, specific → **0.9**.

**MET-03** `imbalanced_classes == true` AND `main_metric == "f1"` → `misleading_f1`.
- Source: CJ20, Conclusions (M5). Why: same paper shows F1 = 0.95 for the same useless
  classifier (3, 6). Note: Lones lists F1 as suitable for imbalance; CJ20 shows it is not
  always (research open question 3).
- Quote: as MET-01.
- `cf_basis`: A, other_causes → **0.7** (F1 can be adequate when the positive class is the
  rare one and is defined carefully).

**MET-04** `imbalanced_classes == true` AND `main_metric == "roc_auc"` AND `minority_class_is_target == true` → `roc_auc_hides_false_positives`.
- Source: SR15, Abstract (M6). Why: simulation study comparing ROC and precision-recall
  on imbalanced data (3). Alternative: Whalen 2022 Pitfall 5 states it more directly for
  AUC values but as advice (B).
- Quote: "the visual interpretability of ROC plots in the context of imbalanced datasets can be deceptive with respect to conclusions about the reliability of classification performance"
- `cf_basis`: A, other_causes → **0.7** (ROC-AUC is still valid for ranking).

**MET-05** `main_metric == "accuracy"` AND `accuracy_over_baseline < 0.02` → `no_better_than_baseline`.
- Source: SKL §3.4.8 "Dummy estimators" (M3). Why: the most direct statement (4); the
  conclusion is arithmetic, so the evidence level does not change the CF.
- Quote: "when the accuracy of a classifier is too close to random, it probably means that something went wrong"
- `cf_basis`: definition → **1.0** (accuracy within 2 points of always predicting the
  majority class *is* no better than that baseline).
- Design: the 0.02 margin is ours.

**MET-06** `compared_with_different_class_ratio == true` AND `main_metric != "balanced_accuracy"` AND `main_metric != "roc_auc"` → `misleading_cross_dataset_comparison`.
- Source: JENI13, Abstract and §V (M14). Why: experiments on simulated and real data
  showing that F1, kappa and other scores change with the class ratio (3), and that
  ROC-AUC does not (hence the exclusions). Alternative: Lones §5.1 (C).
- Quote: "Metrics of classifier performance may reveal more about skew than they do about actual performance."
- `cf_basis`: A, other_causes → **0.7**.

### Data leakage (owner: Joel)

**LEAK-01** `feature_selection_before_split == true` → `feature_selection_leakage`.
- Source: ROS24, Abstract (L9). Why: over 400 pipelines measuring how much each leakage
  type inflates the score; feature selection is one of the two large ones (3, 4).
  Alternatives: scikit-learn §12.2.2 (0.76 vs 0.5 on random data, but documentation),
  Vabalas 2019 (A).
- Quote: "Leakage via feature selection and repeated subjects drastically inflates prediction performance, whereas other forms of leakage have minor effects."
- `cf_basis`: A, specific → **0.9**.

**LEAK-02** `repeated_entities_split_randomly == true` → `subject_leakage`.
- Source: ROS24, Abstract (L12). Why: same experiment, the other large effect (3, 6).
  Alternative: Whalen 2022 Pitfall 2 (A, genomics).
- Quote: as LEAK-01.
- `cf_basis`: A, specific → **0.9**.

**LEAK-03** `preprocessing_before_split == true` → `preprocessing_leakage`.
- Source: YANG22, §2, p.3 of arXiv v1 (L10). Why: corpus of 107,603 notebooks (3) and
  the only source that says honestly how small the effect usually is (4). Alternatives:
  scikit-learn §12.2 (B, gives the fix), Whalen 2022 (A/B).
- Quote: "In many practical settings, training and test data have very similar distributions and preprocessing leakage has only marginal influence on training data and hence the model; however, it is easy to construct examples where the mere knowledge about the distribution of test data can lead to substantial overfitting (see Fig. 1) and out-of-distribution predictions are particularly affected."
- `cf_basis`: A, weak_hint → **0.4**. It is a real error and should be fixed, but on its
  own it usually inflates the score only a little (also ROS24: "other forms of leakage
  have minor effects").

**LEAK-04** `resampling_before_split == true` → `oversampling_leakage`.
- Source: WHA22, Fig. 5 caption, p.177 (L11). Why: peer-reviewed review whose demo
  notebook shows the inflation (3, 4). Alternatives: Yang 2022 (how common, not how much),
  Kapoor & Narayanan 2023 [L1.2].
- Quote: "Balancing classes inflates performance when applied outside cross-validation."
- `cf_basis`: A, specific → **0.9**.

**LEAK-05** `test_score >= 0.95` → `suspiciously_high_score` (intermediate).
- Source: KAUF11, §5, pp.561-562 (L16). Why: the classic source of the "surprisingly good
  result" heuristic (4); no source with data gives a number.
- Quote: "A substantial divergence from this expected performance is surprising and merits testing the most informative observations the model is based on more closely for legitimacy."
- `cf_basis`: definition → **1.0** (with our threshold).
- Design: 0.95 is ours. Kaufman compares with the performance *expected* for the task; we
  approximate it with a fixed value because the user rarely knows the expected value.

**LEAK-06** `suspiciously_high_score == true` → `possible_hidden_leakage`.
- Source: KAUF11, §5 (L16). Why: as LEAK-05.
- Quote: as LEAK-05.
- `cf_basis`: C, weak_hint → **0.3** (Kaufman himself lists overfitting, drift and
  sampling bias as other causes; many good models score high honestly).

## 6. Open points for the owners

- Thresholds to confirm: gap 0.10, small sample < 300, imbalance ≥ 0.8, baseline margin
  0.02, suspicious score ≥ 0.95.
- 19 rules (7 + 6 + 6), slightly above the 15-18 agreed; OVF-03 or LEAK-06 could go.
- `test_score` means "the reported score" in whatever metric the user uses; MET-05 only
  fires for accuracy. Joel's terminal should say so in the question.
- Each rule still needs its `fires` / `does_not_fire` examples when written as JSON.
