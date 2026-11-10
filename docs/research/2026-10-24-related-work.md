> Background research for the proposal presentation, written by an AI research agent
> (Claude Code) on 2026-10-24 at Alex's request. Every source and quote was checked
> against the original during the research, but the team has not reviewed this file
> yet: check a quote in the source before citing it. Context:
> `../journal/2026-10-24-alex-proposal-presentation.md`.

# Related work map for Doctor ML (verified 2026-10-24)

Scope: tools, papers and classic references the Related Work section of the IEEE report
can cite, and that the team can use to answer "how is this different from existing
tools?" in Q&A.

How things were checked: every identifier below was opened during this session, using
the publisher/arXiv/PyPI/official page, the Crossref metadata API
(`api.crossref.org/works/<DOI>`), or the project's GitHub repository. Descriptions are
limited to what those pages say. Anything not confirmed is marked **UNVERIFIED**.
Popularity numbers (GitHub stars, last push) were read from the GitHub API on
2026-10-24 and will change.

---

## 1. Comparison table

"Explanation/trace?" means: does the tool show *why* it reached a conclusion (a chain of
reasoning), not just a result plus a fixed message. "Sources cited?" means: does each
check/rule point to the literature it is based on.

| Tool / work | Type | What it checks (relevant part) | Explanation / trace? | Sources cited per check? | Identifier |
|---|---|---|---|---|---|
| **Doctor ML** (this project) | Rule-based expert system: JSON knowledge base + forward-chaining engine + MYCIN certainty factors | Overfitting, misleading metrics, data leakage in scikit-learn binary classifiers on tabular data | Yes: "how?" trace of fired rules, plus CF per conclusion | Yes, by design: every rule carries a citation | (this project) |
| Deepchecks | Python validation library (open source, AGPLv3+) | ~45 tabular checks: data integrity, train-test validation (incl. Index Leakage, Date Train-Test Leakage, Train Test Samples Mix, drift), model evaluation (Train Test Performance, Boosting Overfit, Simple Model Comparison, ...) | Per-check result plus user-set pass/fail conditions; no chaining between checks | Not observed on the pages opened | JMLR 23(285):1-6, 2022, https://jmlr.org/papers/v23/22-0281.html ; arXiv:2203.08491 ; https://pypi.org/project/deepchecks/ |
| MLCheck (Sharma et al.) | Research tool: property-driven testing | User-specified properties (e.g. fairness, security requirements) tested by generated test cases | Counterexamples / test results; no diagnostic chain | N/A (not a pitfall catalogue) | arXiv:2105.00741 (DOI 10.48550/arXiv.2105.00741) |
| `mlcheck` (PyPI package) | Early-stage "linter for ML" library, unrelated to the paper above | Claims: data leakage, schema mismatch, shape inconsistencies, invalid training setups | Not documented | Not documented | https://pypi.org/project/mlcheck/ (v0.0.1, 2026-01-25) |
| Evidently | Evaluation and monitoring framework (Apache-2.0) | Data drift (20+ tests), data quality, model quality (classification etc.), LLM evals; reports become test suites with pass/fail conditions | Pass/fail per test; no chaining | Not observed | https://github.com/evidentlyai/evidently |
| TensorFlow Data Validation (TFDV) | Data validation component of TFX | Schema inference, anomaly detection, training-serving skew, drift between data spans | Anomaly reports; no diagnostic chain | Not observed | https://www.tensorflow.org/tfx/guide/tfdv ; paper: Polyzotis et al., MLSys 2019 |
| Great Expectations (GX Core) | Data-quality testing library (Apache-2.0) | "Expectations" as unit tests on datasets in pipelines; no model evaluation | Plain-language "Data Docs" of failed expectations | Not observed | https://greatexpectations.io/ ; https://github.com/great-expectations/great_expectations |
| Leakage analysis (Yang et al.) | Static analysis of notebook *code* (Datalog rules over code facts) | Overlap leakage, multi-test leakage, preprocessing leakage | Highlights leaking code locations in an HTML report | No (the paper motivates each leakage type from literature) | ASE 2022, DOI 10.1145/3551349.3556918 ; arXiv:2209.03345 |
| UMLAUT (Schoop et al.) | Heuristic debugger for Keras deep-learning training | Expert-derived heuristics incl. overfitting (val loss up while train loss flat/down), suspiciously high validation accuracy, learning rate range, input normalization, missing activations | Readable error message + suggested fix + links to docs / Stack Overflow; no chaining, no CF | Links to docs, not literature | CHI 2021, DOI 10.1145/3411764.3445538 |
| DeepDiagnosis (Wardat et al.) | Runtime fault diagnosis for DNN training | Eight types of error conditions monitored during training; localizes faults and suggests fixes | Symptom + recommended fix | Not verified | ICSE 2022, DOI 10.1145/3510003.3510071 ; arXiv:2112.04036 |
| mllint (van Oort et al.) | Static analysis / linter for ML *projects* | "Project smells": project management and software-quality practices (not model evaluation) | Linter report | Not verified | ICSE-SEIP 2022, DOI 10.1109/ICSE-SEIP55303.2022.9794115 ; arXiv:2201.08246 |
| ML Test Score (Breck et al.) | Checklist / rubric (Google) | 28 tests and monitoring needs for production ML readiness | N/A (manual rubric) | N/A | IEEE Big Data 2017, DOI 10.1109/BigData.2017.8258038 |
| REFORMS (Kapoor et al.) | Consensus checklist for ML-based science | 32 items in 8 modules incl. data leakage (module 6) and metrics/uncertainty (module 7) | N/A (manual checklist with guidelines) | Yes (guidelines grounded in literature review) | Science Advances 10(18):eadk3452, 2024, DOI 10.1126/sciadv.adk3452 |
| Kapoor & Narayanan | Survey + leakage taxonomy | 8 types of leakage; errors found in 329 papers across 17 fields; "model info sheets" | N/A | N/A | Patterns 4(9):100804, 2023, DOI 10.1016/j.patter.2023.100804 ; arXiv:2207.07048 |
| Lones | Practitioner guide | Common ML pitfalls in five stages (before building, building, evaluating, comparing, reporting) | N/A | N/A | Patterns 5(10):101046, 2024, DOI 10.1016/j.patter.2024.101046 ; arXiv:2108.02497 |
| Consultant-2 (Sleeman et al.) | Expert system / advisor for the ESPRIT Machine Learning Toolbox | Advice on pre- and post-processing of ML runs (data, parameters) | UNVERIFIED (full text not read) | UNVERIFIED | Int. J. Human-Computer Studies 43(1):43-63, 1995, DOI 10.1006/ijhc.1995.1035 |
| Intelligent Discovery Assistants survey (Serban et al.) | Survey | ~30 years of systems that assist users in data analysis, incl. knowledge-based ones | N/A | N/A | ACM Computing Surveys 45(3), Art. 31, 2013, DOI 10.1145/2480741.2480748 |
| Expert systems in statistics (Hand) | Review | Early statistical expert systems | N/A | N/A | Knowledge Engineering Review 1(3):2-10, 1984, DOI 10.1017/S0269888900000576 |
| MYCIN CF model (Shortliffe & Buchanan) | Classic paper | Certainty-factor model of inexact reasoning | — | — | Mathematical Biosciences 23(3-4):351-379, 1975, DOI 10.1016/0025-5564(75)90047-4 |
| MYCIN book (Buchanan & Shortliffe, eds.) | Classic book | Rule-based expert systems, CFs, EMYCIN, explanation | — | — | Addison-Wesley, 1984; free online: https://people.dbmi.columbia.edu/~ehs7001/Buchanan-Shortliffe-1984/MYCIN%20Book.htm |

---

## 2. Per-item notes

### 2.1 ML model/data validation libraries

**Deepchecks.**
Reference: S. Chorev, P. Tannor, D. Ben Israel, N. Bressler, I. Gabbay, N. Hutnik,
J. Liberman, M. Perlmutter, Y. Romanyshyn and L. Rokach, "Deepchecks: A Library for
Testing and Validating Machine Learning Models and Data," *Journal of Machine Learning
Research*, vol. 23, no. 285, pp. 1-6, 2022.
Verified at: https://jmlr.org/papers/v23/22-0281.html (JMLR page opened); arXiv:2203.08491
(seen in search results, not opened); PyPI page opened (latest version 0.19.1, released
15 Dec 2024, license AGPLv3+). GitHub: ~4,000 stars, last push Dec 2025.
What it does: a Python library with many ready-made checks run on a dataset and a model.
The tabular check gallery (opened at docs.deepchecks.com/stable/tabular/) lists three
groups: *data integrity* (nulls, duplicates, conflicting labels, class imbalance,
feature-label correlation, identifier-label correlation, ...), *train-test validation*
(Train Test Samples Mix, Index Leakage, Date Train Test Leakage Overlap/Duplicates,
feature/label/multivariate drift, ...) and *model evaluation* (Train Test Performance,
Boosting Overfit, Simple Model Comparison against dummy/tree baselines, ROC report,
calibration, weak segments, ...). Checks can be grouped in suites and given
user-defined conditions (e.g. `add_condition_train_test_relative_degradation_less_than(0.15)`,
which the docs show as an example, not as a default).
How Doctor ML differs: Deepchecks checks are hand-coded Python functions, each
independent and each producing its own pass/fail; there is no separate knowledge base,
no chaining (one check's result does not feed another), no graded confidence, and no
per-check literature source on the pages opened. Doctor ML separates knowledge (JSON
rules with sources) from the engine, combines evidence from several facts with
certainty factors, chains intermediate conclusions into diagnoses, and explains "how".
What Deepchecks does better: far broader coverage (tabular, NLP, vision; drift,
integrity), automatic computation directly from data and model objects, maturity,
community and documentation. Several Deepchecks checks (train-test performance gap,
simple-model comparison, train/test sample mix) compute exactly the kind of *facts*
Doctor ML reasons over, so it can be presented as complementary (a possible fact
source), not as a competitor.

**MLCheck (research tool).**
Reference: A. Sharma, C. Demir, A.-C. Ngonga Ngomo and H. Wehrheim, "MLCheck:
Property-Driven Testing of Machine Learning Models," arXiv:2105.00741, May 2021.
Verified at: https://arxiv.org/abs/2105.00741 (DOI 10.48550/arXiv.2105.00741). The arXiv
page lists no journal/conference venue; treat it as a preprint unless a published
version is found.
What it does: the user writes the requirement the model must satisfy in a property
specification language; MLCheck generates test cases systematically using verification
techniques, without user-written generators. Evaluated on fairness (software
discrimination), learning on knowledge graphs and security.
How Doctor ML differs: MLCheck tests *behavioural properties of a model* that the user
specifies; it does not encode expert knowledge about methodological pitfalls, and it
does not diagnose overfitting, leakage or misleading metrics. Doctor ML is a diagnosis
system with built-in expert knowledge. What MLCheck does better: formal, systematic test
generation and generality across requirement types.

**`mlcheck` (PyPI package).** Not the same thing as the paper above (name collision).
Verified via the official PyPI JSON API (`https://pypi.org/pypi/mlcheck/json`; the HTML
page https://pypi.org/project/mlcheck/ did not render in the fetch tool): author Amaresh
Maity, only version 0.0.1 (uploaded 2026-01-25), summary "Pre-flight validation and
reliability checks for ML pipelines", README marked "Early development", claims to
detect data leakage, schema mismatches, shape inconsistencies and invalid training
setups, describes itself as "a linter for ML systems". No repository or paper link.
Recommendation: mention at most in passing (or not at all) in the report; it is too
immature to be a fair comparison, and its claims were not tested.

**Evidently.** https://github.com/evidentlyai/evidently (Apache-2.0, ~8,000 stars, active
in Sep 2026). "An open-source framework to evaluate, test and monitor ML and
LLM-powered systems": 100+ metrics, data drift preset with 20+ statistical tests, data
quality and model quality metrics, and test suites with pass/fail conditions (can be
auto-generated from a reference dataset). The README does not mention leakage or
overfitting. Difference: focus on monitoring/drift in production, not methodological
diagnosis; no reasoning chain or CF. Better at: production monitoring, dashboards,
breadth. No paper found to cite; cite the official repository URL.

**TensorFlow Data Validation (TFDV).** Official guide opened:
https://www.tensorflow.org/tfx/guide/tfdv. Schema inference, schema-based anomaly
detection, training-serving skew detection and drift detection (L-infinity distance for
categorical, approximate Jensen-Shannon divergence for numeric features). Citable paper:
N. Polyzotis, M. Zinkevich, S. Roy, E. Breck and S. Whang, "Data Validation for Machine
Learning," *Proceedings of Machine Learning and Systems* 1 (MLSys 2019), opened at
https://proceedings.mlsys.org/paper_files/paper/2019/hash/928f1160e52192e3e0017fb63ab65391-Abstract.html
(no DOI found). Difference: validates input *data* at Google scale; does not look at
evaluation methodology or metrics. Better at: scale, automation, production use.

**Great Expectations (GX Core).** https://greatexpectations.io/ and GitHub repo
(Apache-2.0). Data-quality "Expectations" act as unit tests for datasets, with
plain-language "Data Docs" and pipeline actions. Nothing about model evaluation,
overfitting or leakage. **Only marginally relevant**: cite only if the report discusses
data-quality tooling in general.

### 2.2 Static / automatic detection of data leakage

**Yang et al. (the paper the team believed exists: confirmed).**
Reference: C. Yang, R. A. Brower-Sinning, G. Lewis and C. Kästner, "Data Leakage in
Notebooks: Static Detection and Better Processes," in *Proc. 37th IEEE/ACM Int. Conf. on
Automated Software Engineering (ASE '22)*, Rochester, MI, USA, Oct. 2022, pp. 1-12.
Verified: DOI 10.1145/3551349.3556918 (Crossref), arXiv:2209.03345 (opened), ASE 2022
research-track page (opened), PDF text read.
What it does: a static analysis of notebook code that detects three leakage types:
*overlap leakage* (test rows used for training, including oversampling/augmentation
before the split), *multi-test leakage* (the same test data evaluated repeatedly, e.g.
for model selection), and *preprocessing leakage* (train and test transformed together,
e.g. scaling, feature selection, PCA, vectorizing before splitting). Pipeline: Python
AST -> SSA -> type inference with a customised pyright -> facts -> **Datalog rules** run
by the Soufflé engine; output is an HTML report highlighting code locations
(repo: https://github.com/malusamayo/leakage-analysis, MIT). Reported accuracy on a
labelled sample of 100 notebooks: precision 97.6% (40/41), recall 67.8% (40/59). On
107,603 GitHub notebooks they report preprocessing leakage in 12.3%, multi-test leakage
in 18.5% and overlap leakage in 6.5% of notebooks.
How Doctor ML differs: Yang et al. reason over the *code* (how data flows), Doctor ML
reasons over *facts about the trained model and its evaluation* (scores, splits,
metrics, dataset properties) and covers overfitting and misleading metrics as well as
leakage. Their output is a yes/no detection per code location; Doctor ML gives a graded
certainty, a fix, a reasoning trace and a cited source. Note, to be fair and accurate:
their analysis is itself rule-based (Datalog), so "rules" alone is not what makes Doctor
ML different; the differences are what is reasoned about, certainty factors,
explanation and the cited knowledge base. What they do better: catches leakage that
leaves no trace in the final metrics, is fully automatic on code, evaluated at large
scale.

**Related (optional).** Kapoor & Narayanan (Patterns 2023, below) is the best citation for
*why* leakage matters and for a leakage taxonomy. A later abstract-interpretation
approach (Drobnjaković et al., NBLyzer) and a 2025 "LeakageDetector 2.0"
(arXiv:2509.15971) appeared in search results only: **UNVERIFIED**, not opened.

### 2.3 Checklists and rubrics

**The ML Test Score.**
Reference: E. Breck, S. Cai, E. Nielsen, M. Salib and D. Sculley, "The ML Test Score: A
Rubric for ML Production Readiness and Technical Debt Reduction," in *2017 IEEE Int.
Conf. on Big Data (Big Data)*, Dec. 2017, pp. 1123-1132.
Verified: DOI 10.1109/BigData.2017.8258038 (Crossref) and Google Research page
https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/
(opened; lists the same five authors and "Proceedings of IEEE Big Data (2017)").
What it is: 28 concrete tests and monitoring needs, drawn from production ML systems at
Google, used as a scored rubric for production readiness.
Difference: a manual checklist for production engineering (data, model, infrastructure,
monitoring); Doctor ML automates reasoning over a narrower set of evaluation pitfalls.
Better at: breadth over the whole ML lifecycle; industrial grounding.

**REFORMS.**
Reference: S. Kapoor, E. M. Cantrell, K. Peng, T. H. Pham, C. A. Bail, O. E. Gundersen,
J. M. Hofman, J. Hullman, M. A. Lones, M. M. Malik, P. Nanayakkara, R. A. Poldrack,
I. D. Raji, M. Roberts, M. J. Salganik, M. Serra-Garcia, B. M. Stewart, G. Vandewiele
and A. Narayanan, "REFORMS: Consensus-based Recommendations for Machine-learning-based
Science," *Science Advances*, vol. 10, no. 18, eadk3452, May 2024.
Verified: DOI 10.1126/sciadv.adk3452 (Crossref), PMC11092361 (opened), project site
https://reforms.cs.princeton.edu/ (search result).
What it is: a 32-item checklist in eight modules agreed by 19 researchers; module 6 is
data leakage (e.g. 6a "Train-test separation is maintained"), module 7 metrics and
uncertainty quantification.
Difference and relation: REFORMS is a human checklist for authors and reviewers;
Doctor ML can use REFORMS items as **sources** for its rules (it is a strong citation
for leakage and metric rules). Better at: breadth, consensus authority.

**Also worth citing as knowledge sources (verified):**
- S. Kapoor and A. Narayanan, "Leakage and the reproducibility crisis in
  machine-learning-based science," *Patterns*, vol. 4, no. 9, 100804, 2023.
  DOI 10.1016/j.patter.2023.100804 (Crossref); arXiv:2207.07048 (opened). Taxonomy of 8
  leakage types; errors found in 329 papers across 17 fields; proposes model info sheets.
- M. A. Lones, "Avoiding common machine learning pitfalls," *Patterns*, vol. 5, no. 10,
  101046, 2024. DOI 10.1016/j.patter.2024.101046 (Crossref). Preprint title: "How to avoid
  machine learning pitfalls: a guide for academic researchers," arXiv:2108.02497
  (opened; v5, Aug 2024). Note the title differs between the two versions.

### 2.4 Expert systems / rule-based advisors for ML and data-science methodology

Honest summary: **no modern rule-based expert system with certainty factors that
diagnoses overfitting, leakage and misleading metrics of trained tabular classifiers
was found** in the searches done here. That is not proof that none exists; the search
was limited (web search + a few targeted queries). The closest relatives found:

- **Heuristic ML debuggers (closest in spirit).**
  E. Schoop, F. Huang and B. Hartmann, "UMLAUT: Debugging Deep Learning Programs using
  Program Structure and Model Behavior," in *Proc. CHI '21*, Yokohama, Japan, 2021,
  Art. 310, 16 pp. DOI 10.1145/3411764.3445538 (Crossref + authors' BibTeX).
  Expert-derived debugging heuristics for Keras training. The source code
  (https://github.com/BerkeleyHCI/umlaut, read during this session) includes
  `check_overfitting` (validation loss rising while training loss is flat or falling),
  a check for validation accuracy that is very high (>95%) or higher than training
  accuracy, learning-rate range, input normalization and missing activations; each
  error has a title, an explanation, suggested fixes and links to TensorFlow docs and a
  Stack Overflow query. A 15-participant study found users fixed more bugs.
  Difference: heuristics are hard-coded Python `if` statements, each fires
  independently with a binary result; no knowledge base separate from code, no
  certainty factors, no chaining, links to docs rather than literature; deep learning
  (Keras) training, not scikit-learn evaluation. Better at: live integration in
  training, user study evidence, UI.
  M. Wardat, B. D. Cruz, W. Le and H. Rajan, "DeepDiagnosis: Automatically Diagnosing
  Faults and Recommending Actionable Fixes in Deep Learning Programs," in *Proc. 44th
  ICSE*, 2022, pp. 561-572. DOI 10.1145/3510003.3510071 (Crossref); arXiv:2112.04036
  (opened). Monitors training for eight types of error conditions, localizes faults,
  suggests fixes; evaluated on 444 models. The eight conditions were not listed on the
  abstract page (**UNVERIFIED** which ones).
- **Older knowledge-based advisors for ML/statistics.**
  D. Sleeman, M. Rissakis, S. Craw, N. Graner and S. Sharma, "Consultant-2: pre- and
  post-processing of Machine Learning applications," *Int. J. Human-Computer Studies*,
  vol. 43, no. 1, pp. 43-63, 1995. DOI 10.1006/ijhc.1995.1035 (Crossref). An advisory
  system for the ESPRIT Machine Learning Toolbox that encoded expert knowledge on how to
  prepare data and adjust parameters across runs. Only bibliographic data and abstract
  snippets were seen; the full text was not read (the repository page returned 403), so
  details of its knowledge representation are **UNVERIFIED**.
  F. Serban, J. Vanschoren, J.-U. Kietz and A. Bernstein, "A survey of intelligent
  assistants for data analysis," *ACM Computing Surveys*, vol. 45, no. 3, Art. 31,
  pp. 1-35, 2013. DOI 10.1145/2480741.2480748 (Crossref). Best single citation to show
  that "assistants for data analysis" (including expert-system-based ones) is a known
  research line.
  D. J. Hand, "Expert systems in statistics," *The Knowledge Engineering Review*, vol. 1,
  no. 3, pp. 2-10, 1984. DOI 10.1017/S0269888900000576 (Crossref). Early review of
  statistical expert systems.
  REX (Gale and Pregibon, regression expert system, early 1980s): only secondary
  bibliographic mentions found, no DOI, page range garbled: **UNVERIFIED**, do not cite
  without finding the original.
- **Linters for ML projects.** B. van Oort, L. Cruz, B. Loni and A. van Deursen,
  "'Project smells' - Experiences in Analysing the Software Quality of ML Projects with
  mllint," in *Proc. ICSE-SEIP 2022*, pp. 211-220. DOI 10.1109/ICSE-SEIP55303.2022.9794115
  (Crossref). Rule-based static analysis of ML *projects* (software engineering
  practices), not of model evaluation. Useful only to show the "linter for ML" idea.

### 2.5 Classic expert-system references with certainty factors

- E. H. Shortliffe and B. G. Buchanan, "A model of inexact reasoning in medicine,"
  *Mathematical Biosciences*, vol. 23, no. 3-4, pp. 351-379, Apr. 1975.
  DOI 10.1016/0025-5564(75)90047-4 (**verified** via Crossref; doi.org resolves to
  Elsevier). The original certainty-factor paper: cite it for the CF definition and the
  combination function.
- B. G. Buchanan and E. H. Shortliffe, Eds., *Rule-Based Expert Systems: The MYCIN
  Experiments of the Stanford Heuristic Programming Project*. Reading, MA:
  Addison-Wesley, 1984. Official free online copy (Columbia / AAAI Classic Books page,
  opened): https://people.dbmi.columbia.edu/~ehs7001/Buchanan-Shortliffe-1984/MYCIN%20Book.htm .
  Useful chapters: Ch. 11 (reprint of the 1975 CF paper), Ch. 12 (J. B. Adams,
  "Probabilistic Reasoning and Certainty Factors", a known critique of CFs), Ch. 15
  (EMYCIN: shell that separates knowledge base from engine, the same idea Doctor ML
  uses), Ch. 18 (Scott, Clancey, Davis, Shortliffe, "Methods for Generating
  Explanations", the basis for "how?"/"why?" explanations). ISBN 0-201-10172-6 appeared
  only in a search snippet (**UNVERIFIED** on an opened page).

---

## 3. Suggested 3-sentence answer to "How is Doctor ML different?"

> Existing tools such as Deepchecks or Evidently are mature libraries of hand-coded,
> independent checks that return pass/fail results, and research tools like the
> leakage analysis of Yang et al. or UMLAUT detect specific problems in code or during
> training, but none of them, as far as we found, keep the expert knowledge in a
> separate knowledge base that a general inference engine reasons over. Doctor ML is a
> classic expert system: its rules live in a JSON knowledge base apart from the
> engine, they chain from measured facts to intermediate findings to diagnoses, every
> conclusion carries a MYCIN-style certainty factor, and every rule cites the paper or
> guideline (e.g. REFORMS, Kapoor & Narayanan) it comes from, so the system can explain
> *how* it reached each diagnosis and *where* that knowledge comes from. Those tools
> are broader, more automatic and battle-tested; we see them as complementary, since
> checks like Deepchecks' train-test performance gap compute exactly the kind of facts
> our rules reason about.

---

## 4. Unverified / open questions

1. **Deepchecks per-check citations and leakage wording.** The Feature Label Correlation
   docs page opened here does not mention leakage, and no literature citations were
   seen on the check pages opened. Not checked across all ~45 checks.
2. **Deepchecks license detail.** PyPI says AGPLv3+; the GitHub API reports
   "NOASSERTION" (license not auto-detected). Use the JMLR/PyPI wording (AGPL).
3. **Deepchecks maintenance.** Last PyPI release 0.19.1 (Dec 2024), last GitHub push
   Dec 2025. Whether it is still actively maintained in Oct 2026 was not checked.
4. **MLCheck publication venue.** arXiv lists none; a later peer-reviewed version may
   exist but was not searched for. Cite as arXiv preprint.
5. **`mlcheck` PyPI package.** Claims (leakage detection etc.) were read from its
   README only; nothing was installed or tested. HTML PyPI page did not render in the
   fetch tool; data come from the official PyPI JSON API.
6. **Consultant-2** full text not read; how its knowledge was represented (rules?
   certainty?) is UNVERIFIED.
7. **DeepDiagnosis**: the list of its eight error conditions was not verified.
8. **NBLyzer / Drobnjaković et al.** and **LeakageDetector 2.0 (arXiv:2509.15971)**:
   seen only in search results; not opened.
9. **REX (Gale & Pregibon)**: only secondary mentions; no verified identifier.
10. **TFDV paper** has no DOI on the MLSys proceedings page; cite with the official URL.
11. **"No expert system for ML pitfalls exists"** must not be claimed as fact; say "we
    did not find one" and describe the search. A more systematic search (Google
    Scholar, IEEE Xplore, ACM DL with terms such as "expert system" + "model
    validation", "knowledge-based" + "data leakage") is recommended before the final
    report (9 Dec 2026).
12. **AUTOTRAINER** (ICSE 2021, DNN training problem detection and repair) is cited by
    DeepDiagnosis but its metadata could not be retrieved in this session (Crossref
    query failed): UNVERIFIED.
