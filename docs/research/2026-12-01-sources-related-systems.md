# Related systems for the comparison table of Doctor ML

> Background research written by AI research agents on 2026-12-01 at Alex's request (started with Claude Opus 5.5 via Antigravity, finished with Claude Code subagents). Check a quote in its source before citing it.

Status: complete (2026-12-01). Ten related works were opened and checked (sections 3.1-3.10); reporting checklists are listed in 3.11; leads that could not be verified are in section 5. The team has not reviewed this file yet.

Extends (does not redo) `2026-10-24-related-work.md`. Scratch copies of the PDFs read are outside the repository.

## 1. Summary

**Systems to cite in Related Work (9, plus 1 for motivation).** Grouped as the report could present them:

1. *Automatic checkers that look at the data/model:* Deepchecks [1] (3.1), TFX Data Validation [3] (3.3), Dataiku ML Diagnostics [10] (3.10, commercial; the closest in scope: same three pitfall families).
2. *Checkers that look at code or training:* Yang et al.'s leakage analysis [8] (3.8, rule-based over code, Datalog) and UMLAUT [9] (3.9, expert heuristics with explanations; the closest in spirit).
3. *Testing methodologies:* CheckList [6] (3.6); MLCheck [2] (3.2) only if space allows (arXiv preprint).
4. *Manual rubrics and reporting checklists (humans answer questions, like Doctor ML's input):* the ML Test Score [4] (3.4), Model Cards [7] (3.7), REFORMS [11] (3.11).
5. *Motivation only:* Sculley et al. [5] (3.5), "hidden technical debt".
6. *Historical precedent (bibliographic data only, content not read):* Consultant-2 [14] and REX [15], knowledge-based advisors for ML and statistics from the 1980s-90s. Cite them only as "earlier work existed", without describing how they worked.

**Positioning paragraph (draft for the report; the team should rewrite it in their own words).**
Doctor ML is not the first tool to warn about overfitting, data leakage or misleading metrics: Dataiku's ML Diagnostics flags all three automatically from the data and the trained model, Deepchecks offers dozens of train-test checks, Yang et al. detect leakage directly in notebook code (also with rules, written in Datalog), and UMLAUT turns expert heuristics into explained error messages. Nor is the idea of an expert system that advises on ML or statistics new (Consultant-2, REX). What Doctor ML adds is a combination that we did not find in the systems we checked: the expert knowledge is kept as data in a knowledge base separate from a general forward-chaining engine; rules chain from basic facts to intermediate findings to diagnoses across the three families; every conclusion carries a MYCIN-style certainty factor, a fix, a reasoning trace and the published source the rule comes from; and it needs only the user's answers, so it can be used when the model, data or code cannot be shared, in the same spirit as the ML Test Score interviews and model cards. It also does much less than those tools: it does not inspect the model, data or code, so its diagnoses are only as good as the user's answers; it covers three families with a small rule base (15-18 rules planned) instead of dozens of checks; its thresholds and certainty factors are our design choices and are not calibrated on data; and it has no user study or large-scale evaluation like UMLAUT, CheckList or Yang et al. That is why the project asks, as an open question, whether chaining and certainty factors help compared with the same rules used as a plain checklist (`docs/plan.md`, Q3).

**Caveats.** "We did not find" is not "it does not exist": the search was a few targeted web searches plus the leads in the brief. Dataiku is described only from its public documentation. Consultant-2 and REX full texts could not be opened.

## 2. Comparison table

"Explains?" = shows why it concluded something (a message, a highlight or a trace). "Confidence?" = a graded confidence per conclusion. "Cites sources?" = each result points to the literature its knowledge comes from. "not verified" = nothing read supports a yes or a no. Section numbers point to the quotes in section 3.

| System | Year / venue | What it checks | Rule / knowledge-based? | Explains? | Confidence? | Cites sources? | Input needed | Identifier |
|---|---|---|---|---|---|---|---|---|
| Deepchecks (3.1) | 2022, JMLR (MLOSS) | Data integrity, train-test mismatch and leakage, model performance and overfitting (62 checks) | No knowledge base: hand-coded checks with threshold conditions | Partly: pass/fail/warning plus a status statement | No (three-valued status) | Not verified per result | Raw/train/test data and the model | JMLR 23(285); arXiv:2203.08491 |
| MLCheck (3.2) | 2021, arXiv preprint | User-specified properties (fairness, security, ...) | No: formal verification of a surrogate model | Counterexamples only | Not verified | No | Black-box model + user-written property | arXiv:2105.00741 |
| TFX Data Validation (3.3) | 2019, MLSys | Anomalies in input data, schema violations, training/serving skew | Schema (declarative constraints), not methodological knowledge | Templated anomaly messages and suggested schema updates | Not verified | Not verified | Data batches + schema | MLSys 2019 proceedings URL (no DOI) |
| ML Test Score (3.4) | 2017, IEEE Big Data | 28 tests for production readiness (data, model, infrastructure, monitoring) | Manual rubric written from experience | N/A (no automated conclusions) | No: adoption score (0, 0.5, 1 point per test) | Partly (some tests cite references) | Team self-assessment / interview | DOI 10.1109/BigData.2017.8258038 |
| CheckList (3.6) | 2020, ACL | Behavioural capabilities of NLP models (MFT, INV, DIR tests) | No: user-written test templates guided by a matrix | Failing cases and failure rate | No (failure rate) | Not verified | Model (predictions) + user tests; NLP only | DOI 10.18653/v1/2020.acl-main.442 |
| Model Cards (3.7) | 2019, FAT* | Nothing automatically: documentation template for model reporting | No: list of sections to fill in | N/A | N/A (asks authors to report metric uncertainty) | N/A | Human-written content | DOI 10.1145/3287560.3287596; arXiv:1810.03993 |
| Yang et al. leakage analysis (3.8) | 2022, ASE | Pre-processing, overlap and multi-test leakage in notebook code | Yes, rules over code facts (Datalog) + API specifications | Highlights code locations; HTML report with summary table | No per-warning confidence (tool precision reported in evaluation) | Not verified per warning | Notebook code (as Python files) | DOI 10.1145/3551349.3556918; arXiv:2209.03345 |
| UMLAUT (3.9) | 2021, CHI | 10 expert heuristics for Keras training, incl. overfitting | Expert heuristics coded as checks; no separate knowledge base or chaining described | Yes: error messages with context, suggestions, code hints, doc links | No: manual severity label (Critical / Error / Warning) | Partly: heuristics drawn from cited sources; per-message references not verified | Running Keras program | DOI 10.1145/3411764.3445538 |
| Dataiku ML Diagnostics (3.10) | current docs (DSS 14), commercial | Misleading metrics (imbalance, small test set), overfitting, leakage, weak baselines | Fixed threshold heuristics; knowledge base / chaining not verified | Warning text with explanation and fix | No (some checks use a p < 0.05 test) | No (none on the page) | Data and model inside Dataiku DSS | Official docs URL |
| **Doctor ML** (this project) | 2026, course project | Overfitting, misleading metrics, data leakage (scikit-learn binary classifiers on tabular data, per `docs/project-brief.md`) | Yes: JSON knowledge base + forward-chaining engine | Yes: reasoning trace of fired rules ("how?") + fix | Yes: MYCIN-style certainty factor per conclusion (values are design choices) | Yes: every rule cites its source | User's answers only (no model, data or code) | (this project) |

The Doctor ML row describes the design in `docs/plan.md`; it is a plan, not a measured result.

## 3. Per-system evidence

Quotes are exact substrings of the text extracted with `pdftotext` (whitespace, hyphenation, ligatures and curly quotes normalised). "p." = page number printed on the PDF page or PDF page index when none is printed.

### 3.1 Deepchecks (Chorev et al., JMLR 2022)

Read: JMLR PDF https://jmlr.org/papers/volume23/22-0281/22-0281.pdf (full text, 6 pp.); arXiv abs page 2203.08491 (metadata: same title and 10 authors, dated 2022-03-16). JMLR papers have no DOI; arXiv DOI is 10.48550/arXiv.2203.08491. Both leads in the brief are correct: arXiv:2203.08491 is the preprint of the JMLR MLOSS paper.

- **What it checks** (p. 1, Abstract): "a Python library for comprehensively validating machine learning models and data ... many checks related to various issues, such as model predictive performance, data integrity, data distribution mismatches, and more." (p. 4, §3.1): "To date, the Deepchecks library contains 62 checks, 42 of which support classification and regression models trained on tabular data". Leakage (p. 4, §3.1): "this model contains checks for detecting leakage, such as: Calculating the difference between the train set and test set and detecting samples in the test set that also appear in the training set". Overfitting (p. 5, §3.1): "checks for methodological flaws in the model building process, such as: Checking for overfitting caused by using too many iterations in a gradient boosted model".
- **Rule/knowledge-based?** No separate knowledge base: checks are code; thresholds via conditions (p. 5, §3.2): "A condition is a function that can be added to a check to validate if the check's return value complies with a predefined threshold or logic." Classed as "hand-coded checks with threshold conditions", not a knowledge-based system.
- **Explains?** Partially: a status plus a statement (p. 5, §3.2): "A condition returns a status of either pass, fail, or warning result, as well as a statement that describes the status (e.g. "found 7% duplicate samples")." No reasoning chain is described.
- **Confidence?** No graded confidence; three-valued status (same quote). The paper describes no certainty/uncertainty for its conclusions.
- **Cites sources?** The paper cites literature for some techniques (e.g. permutation importance "(Breiman, 2001)", trust score "(Jiang et al., 2018)", p. 4), but the paper does not say that check results show a literature source to the user: "not verified" for per-result citations.
- **Input needed** (p. 3, §3): "some of the following objects should be provided as input: Raw data (before pre-processing) with optional labels, the training data (after pre-processing) with the target attribute, test data (which the model is not exposed to), with optional labels, and the model to be checked."

### 3.2 MLCheck (Sharma et al., arXiv 2021)

Read: arXiv PDF https://arxiv.org/pdf/2105.00741 (v1, "[cs.SE] 3 May 2021"); arXiv abs metadata (citation_date 2021/05/03; no journal/conference metadata on the page). The PDF header still shows the ACM template placeholder "Conference'DD, MM YYYY, XX", so it is a preprint; no peer-reviewed venue was verified.

- **What it checks** (p. 1, Abstract): "how can we validate whether specified requirements are fulfilled by a machine learned software?" ... "Our approach MLCheck encompasses (1) a language for property specification, and (2) a technique for systematic test case generation." Evaluated on "software discrimination, learning on knowledge graphs and security" (Abstract). It does not target overfitting, leakage or metric choice.
- **Rule/knowledge-based?** No pitfall knowledge base. It uses formal verification on a surrogate (p. 1-2, §1): "we train a second white-box model approximating the MUT by using its predictions as training data. Knowing the white-box's internal structure, we can apply state-of-the-art verification technology to verify the property on it."
- **Explains?** Only by counterexamples (p. 1-2, §1): "A verification result of "failure" (property not satisfied) is then accompanied by (one or more) counterexamples, which we subsequently store as test inputs". No reasoning trace.
- **Confidence?** not verified (no confidence per conclusion was seen).
- **Cites sources?** No (properties are user-written; nothing on literature-backed knowledge).
- **Input needed** (p. 1, §1): "We consider the model under test (MUT) as a black-box of which we just observe the input-output behaviour." Needs the model (query access) plus a user-written property.

### 3.3 Data Validation for Machine Learning / TFX Data Validation (MLSys 2019)

Read: MLSys proceedings abstract page https://proceedings.mlsys.org/paper_files/paper/2019/hash/928f1160e52192e3e0017fb63ab65391-Abstract.html and the paper PDF from the same site. **Author-order discrepancy**: the PDF lists "Eric Breck, Neoklis Polyzotis, Sudip Roy, Steven Euijong Whang, Martin Zinkevich" (so "Breck et al. 2019" in the brief matches the PDF), while the proceedings page lists "Neoklis Polyzotis, Martin Zinkevich, Sudip Roy, Eric Breck, Steven Whang". Recommended: cite with the PDF order (the authors' own byline) and the proceedings URL. No DOI found on the proceedings page.

- **What it checks** (p. 1, Abstract): "we tackle this problem and present a data validation system that is designed to detect anomalies specifically in data fed into machine learning pipelines. This system is deployed in production as an integral part of TFX". Also (Abstract) challenges include "unexpected patterns, schema-free data, or training/serving skew".
- **Rule/knowledge-based?** Schema-based constraint checking (p. 5, §3): "The Data Validator component of our system validates each batch of data by comparing it against the schema. Any disagreement is flagged as an anomaly and triggers an alert to the on-call for further investigation." The schema is a declarative constraint set (partly inferred from data), not expert knowledge about methodology.
- **Explains?** Templated messages plus suggested fixes (p. 5, §3): "Each anomaly corresponds to a violation of some property specified in the schema and has an associated description template that is populated with concrete values from the detected anomaly before being presented to the user." and "include suggested updates to the schema to "eliminate" anomalies that correspond to the natural evolution of the data." No chained reasoning trace.
- **Confidence?** not verified (anomalies are flagged; no per-alert confidence was seen). Design goal (p. 2, §1): "the need to surface high-precision, actionable alerts to a human operator has influenced the type of properties that we can check."
- **Cites sources?** No per-alert literature source seen ("not verified").
- **Input needed:** the data batches themselves (training/serving data) and a schema (p. 5, §3, quote above).
- **Note on fairness:** the paper is honest about limits (p. 5, §3): "we note that we do not make any claims on completeness – there are reasonable data properties that our schema cannot encode."

### 3.4 The ML Test Score (Breck et al., IEEE Big Data 2017)

Read: full PDF from Google Research https://research.google.com/pubs/archive/46555.pdf (10 PDF pages, matching the Crossref page range 1123-1132; "p." below = PDF page, so p. 1 = 1123). Crossref for DOI 10.1109/BigData.2017.8258038: same title, the five authors "Eric Breck, Shanqing Cai, Eric Nielsen, Michael Salib, D. Sculley", container "2017 IEEE International Conference on Big Data (Big Data)", pages 1123-1132, Dec 2017.

- **What it checks** (p. 1, Abstract): "we present 28 specific tests and monitoring needs, drawn from experience with a wide range of production ML systems". Four areas (section titles II-V): tests for features and data, model development, ML infrastructure, monitoring. The closest test to Doctor ML (p. 3, §III): "Model 5: A simpler model is not better: Regularly testing against a very simple baseline model, such as a linear model with very few features". It does not target data leakage or metric choice specifically.
- **Rule/knowledge-based?** No: it is a manual rubric, i.e. expert knowledge written as a checklist for humans (p. 1, §I): "Each test is written as an assertion; our recommendation is to test that the assertion is true, the more frequently the better, and to fix the system if the assertion is not true." Its knowledge comes from experience (p. 1, §I): "based on engineering decades of production-level ML systems at Google". The authors themselves frame it as a checklist (p. 8, §VII.A): "Checklists are helpful even for expert teams".
- **Explains?** Each test comes with a short rationale and "How?" text written for humans; there is no automated conclusion to explain (N/A).
- **Confidence?** No per-diagnosis confidence. It produces an adoption score, not a confidence (p. 7, §VI.A): "For each test, half a point is awarded for executing the test manually, with the results documented and distributed." / "A full point is awarded if there is a system in place to run that test automatically on a repeated basis." / "The final ML Test Score is computed by taking the minimum of the scores aggregated for each of the 4 sections."
- **Cites sources?** Partially: some tests point to references in the text, e.g. (p. 3, §III) "see Rule 8 in [6] for related discussion", where [6] is Zinkevich, "Rules of machine learning". Not systematic per test.
- **Input needed:** a team's answers about its own practices (self-assessment or interview) (p. 8, §VII): "evaluating their performance in a structured interview based on the rubric detailed above. We met with 36 teams from across Google". This is the system in the table closest to Doctor ML's input style (a human answers questions), but the output is a score, not a diagnosis.

### 3.5 Hidden Technical Debt in Machine Learning Systems (Sculley et al., NeurIPS 2015)

Read: full PDF https://proceedings.neurips.cc/paper_files/paper/2015/file/86df7dcfd896fcaf2674f757a2463eba-Paper.pdf (9 pp.) and the proceedings abstract page https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html (metadata: same title, 10 authors starting "Sculley, D.", "Advances in Neural Information Processing Systems", volume 28, 2015). No DOI on the page.

- **What it is:** a position paper, not a tool. It is a catalogue of risks (p. 1, Abstract): "We explore several ML-specific risk factors to account for in system design. These include boundary erosion, entanglement, hidden feedback loops, undeclared consumers, data dependencies, configuration issues, changes in the external world, and a variety of system-level anti-patterns." (p. 1, §1): "This paper does not offer novel ML algorithms, but instead seeks to increase the community's awareness of the difficult tradeoffs that must be considered in practice over the long term."
- **Rule/knowledge-based?** No system. It ends with open questions for humans (p. 8, Conclusions): "A few useful questions to consider are:" followed by five questions.
- **Explains? / Confidence? / Cites sources?** N/A (no automated conclusions). The authors state the concept has no metric (p. 8, Conclusions): "Technical debt is a useful metaphor, but it unfortunately does not provide a strict metric that can be tracked over time."
- **Input needed:** N/A.
- **Use in the report:** motivation (why ML systems fail in ways normal code reviews miss), and the origin of the ML Test Score (3.4), which shares the last author. Not a row competitor in the comparison table; keep it in the text only.

### 3.6 CheckList (Ribeiro et al., ACL 2020)

Read: ACL Anthology PDF https://aclanthology.org/2020.acl-main.442.pdf (11 PDF pages, printed pages from 4902). Crossref for DOI 10.18653/v1/2020.acl-main.442: same title, authors "Marco Tulio Ribeiro, Tongshuang Wu, Carlos Guestrin, Sameer Singh", container "Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics", pages 4902-4912, 2020.

- **What it checks** (p. 4902, Abstract): "Inspired by principles of behavioral testing in software engineering, we introduce CheckList, a task-agnostic methodology for testing NLP models. CheckList includes a matrix of general linguistic capabilities and test types that facilitate comprehensive test ideation, as well as a software tool to generate a large and diverse number of test cases quickly." Its motivation overlaps with Doctor ML's "misleading metrics" family (Abstract): "Although measuring held-out accuracy has been the primary approach to evaluate generalization, it often overestimates the performance of NLP models".
- **Rule/knowledge-based?** No inference: test types are templates written by users (p. 4904, §2.2): "A Minimum Functionality test (MFT), inspired by unit tests in software engineering, is a collection of simple examples (and labels) to check a behavior within a capability." The knowledge is a guiding matrix for humans (p. 4903, §2): "the matrix works as a guide, prompting users to test each capability with different test types."
- **Explains?** Shows failing test cases and a failure rate (p. 4903, §2): "compute the model's failure rate on such examples". No reasoning trace.
- **Confidence?** No per-conclusion confidence; output is a failure rate per test (same quote).
- **Cites sources?** No per-test literature source to the user ("not verified").
- **Input needed:** the model (black-box predictions) plus user-written tests; NLP only. Evidence of usefulness (Abstract): "In another user study, NLP practitioners with CheckList created twice as many tests, and found almost three times as many bugs as users without it." Tool: https://github.com/marcotcr/checklist (footnote 1, p. 4902; repository not opened).

### 3.7 Model Cards for Model Reporting (Mitchell et al., FAT* 2019)

Read: arXiv PDF https://arxiv.org/pdf/1810.03993 (v2, "[cs.LG] 14 Jan 2019", 10 PDF pages; "p." = PDF page). Its ACM reference block says "In FAT* '19: Conference on Fairness, Accountability, and Transparency, January 29-31, 2019, Atlanta, GA, USA" with DOI 10.1145/3287560.3287596. Crossref: same title and nine authors, "Proceedings of the Conference on Fairness, Accountability, and Transparency", pages 220-229, 2019.

- **What it is:** a documentation framework, not a checking tool (p. 1, Abstract): "Model cards are short documents accompanying trained machine learning models that provide benchmarked evaluation in a variety of conditions".
- **Rule/knowledge-based?** No: a list of sections a human fills in (p. 3, §4): "The proposed set of sections below are intended to provide relevant details to consider, but are not intended to be complete or exhaustive".
- **Explains? / Confidence?** It asks authors to report uncertainty of metrics, not a confidence in a diagnosis (p. 5, §4.4): "Approaches to uncertainty and variability: How are the measurements and estimations of these metrics calculated?"
- **Cites sources?** N/A (no conclusions are produced).
- **Input needed:** human-written content; nothing is checked automatically. The authors admit (p. 9, §6): "Therefore the usefulness and accuracy of a model card relies on the integrity of the creator(s) of the card itself."
- **Use in the report:** related work on reporting (with REFORMS); a possible future-work link: Doctor ML's questions could be answered from a model card.

### 3.8 Data leakage static analysis (Yang et al., ASE 2022) and its tool

Read: arXiv PDF https://arxiv.org/pdf/2209.03345 (v1, "[cs.SE] 7 Sep 2022", 12 pp.) and the tool's README https://raw.githubusercontent.com/malusamayo/leakage-analysis/main/README.md. Crossref for DOI 10.1145/3551349.3556918: same title, authors "Chenyang Yang, Rachel A Brower-Sinning, Grace Lewis, Christian Kästner" (Crossref garbles the "ä"), container "Proceedings of the 37th IEEE/ACM International Conference on Automated Software Engineering", pages 1-12, Oct 2022.

- **What it checks** (p. 1, Abstract): "We develop a static analysis approach to detect common forms of data leakage in data science code." Three leakage types, all illustrated in one caption (p. 4, Fig. 4a): pre-processing leakage, overlap leakage and multi-test leakage. Overlaps Doctor ML's leakage family; it does not cover overfitting diagnosis or metric choice.
- **Rule/knowledge-based?** Yes, rules over facts, but about *code* (p. 6, §3.4): "To make our analysis easy to extend and modify, our implementation uses datalog, a language commonly used in declarative program analysis". Domain knowledge lives in API specifications (p. 6, §3.4): "Specifications are mainly used to provide domain knowledge (e.g., which APIs are used for training/testing, which APIs behave reduce-like)."
- **Explains?** Points to code, no reasoning trace. Paper (p. 4, Fig. 4a): "train/test locations are highlighted in red/yellow". README: "In `test.html`, we show the analysis results alongside input code. A summary table on detected leakage issues is shown on the top. Users could also utilize the interactive buttons to highlight relevant code and navigate through different code segments." Fix suggestions per warning: "not verified" (the paper gives process recommendations, p. 2, contributions list: "Recommendations on process designs that prevent data leakage.").
- **Confidence?** No per-warning confidence seen; the tool's accuracy is reported as an evaluation result (p. 2, §1): "we show that our analysis is accurate (92.9%) with very few false positives" and (p. 8) "yielding a precision of 97.6%".
- **Cites sources?** The paper motivates leakage types with literature; per-warning sources in the HTML report: "not verified".
- **Input needed:** the notebook code only, converted to Python (README: "All to-be-analyzed notebooks should be converted to Python files"). Scale (p. 2, §1): "Applying our analysis to over 100,000 public notebooks, we detect data leakage issues in nearly 30 percent of them."
- **Tool:** https://github.com/malusamayo/leakage-analysis (README: "This is the tool of the ASE'22 paper"; it uses the Soufflé Datalog engine and a customised pyright).

### 3.9 UMLAUT (Schoop et al., CHI 2021): closest research tool in spirit

Read: full PDF from the NSF Public Access Repository https://par.nsf.gov/servlets/purl/10309311 (16 pp.; PDF title metadata matches). Crossref for DOI 10.1145/3411764.3445538: same title, authors "Eldon Schoop, Forrest Huang, Bjoern Hartmann", container "Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems", pages 1-16, May 2021. The PDF text lost the "fi"/"fl" ligatures; quotes below restore them.

- **What it checks** (p. 1, Abstract): "we identify DL debugging heuristics and strategies used by experts, and use them to guide the design of Umlaut. Umlaut checks DL program structure and model behavior against these heuristics; provides human-readable error messages to users; and annotates erroneous model output to facilitate error correction." Includes an overfitting check (p. 7, §5.3.2): "Umlaut determines if the generalization error of its model has started to increase while the training error continues to drop". Scope: Keras / TensorFlow 2 deep-learning training, not tabular evaluation.
- **Rule/knowledge-based?** Expert heuristics coded as checks (p. 6, §5): "we identify and implement 10 preliminary heuristics based on commonalities in various sources". No separate knowledge base or inference engine was described (heuristics are implemented as checks in code; see the pseudocode `DetectOverfitting` on p. 7). No chaining between checks was described.
- **Explains?** Yes, through rich error messages (p. 6-7, §5): "These error messages include context and suggestions summarized from the heuristic's sources, and are described in Appendix A." Plus code hints and links (p. 4, §3): "Umlaut also suggests code examples from official documentation and best practices pulled from StackOverflow". No reasoning trace (one check, one message).
- **Confidence?** No numeric confidence; a manual severity label (p. 6, §5): "Each heuristic check has an associated severity qualifier (Critical, Error, Warning) and error message written by the authors." and (p. 5, §4.3.1) "Severity qualifiers are added manually to error message titles, but future iterations of Umlaut could automatically assign them based on predicted impact." The authors admit uncertainty only in prose (p. 6, §5): "Although the heuristics we select are widely-accepted and often apply to common use cases, they may not always apply to a user's specific context (resulting in a false positive or negative)."
- **Cites sources?** Partly: the heuristics come from cited lecture notes, textbooks, courses and blogs (p. 6, §5, same sentence as the "10 preliminary heuristics" quote), and error messages link to TensorFlow docs and Stack Overflow searches. Whether each message shows a literature reference to the user: "not verified".
- **Input needed:** the running Keras program (a training callback; p. 8: "can be imported and configured for use with a Keras program in 3 lines"). Evaluation (p. 1, Abstract): "Participants using Umlaut found and fixed significantly more bugs compared to a baseline condition."

### 3.10 Dataiku DSS ML Diagnostics (commercial product): closest in scope

Found by web search ("rule-based expert system diagnose overfitting data leakage ..."). Read: official documentation page https://doc.dataiku.com/dss/14/machine-learning/diagnostics.html (page title "ML Diagnostics — Dataiku DSS 14 documentation"; equivalent pages exist for DSS 11-13). No paper; cite the documentation URL with an access date. Proprietary product, so only the documented behaviour can be described.

- **What it checks** (intro): "Some checks are based on the characteristics of the datasets and serve as warnings to avoid common pitfalls when interpreting the evaluation metrics. Other checks run additional tests after training to identify overfitting or potential data leakage, allowing you to fix these issues before deployment." This is the same three families as Doctor ML (misleading metrics, overfitting, leakage). Examples: "The dataset is imbalanced, metrics can be misleading"; overfitting for trees "This can be detected if all the leaves in the model are pure."; leakage "One indicator that data leakage might have occurred is an extremely high performance metric such as > 98% AUC." and "Dataiku will warn you if it identifies that a single feature accounts for more than 80% of the feature importance."
- **Rule/knowledge-based?** Fixed heuristic checks with thresholds (the >98% AUC and >80% importance quotes above). The page does not describe a separate knowledge base, an inference engine or chaining: "not verified".
- **Explains?** Each warning has a documented explanation and a fix, e.g. "In this case it is best to use metrics that balance precision and recall, such as AUC or F1-score." and "If the trained model does not outperform the dummy classifier it could be indicative of problems in the data preparation or a lack of data for underrepresented classes." No reasoning trace described.
- **Confidence?** No graded confidence per warning. Some checks use a statistical test (Dataset sanity checks): "A p-value of less than 0.05 means that the difference was considered statistically significant."
- **Cites sources?** No literature references on the page.
- **Input needed:** the dataset and the model trained inside Dataiku DSS (checks run "at different stages of training and building machine learning models", intro).
- **Use in the report:** the honest answer to "does something like Doctor ML already exist?" is "partly, inside a commercial AutoML platform": Dataiku covers the same pitfalls automatically from data, but without separate knowledge base, certainty factors, reasoning trace or cited sources (as far as its documentation shows).

### 3.11 Reporting checklists (reference only)

These are manual checklists for authors and reviewers, not systems. They matter for Related Work because, like Doctor ML, they rely on a human answering questions about a model, and because REFORMS is already a knowledge source for Doctor ML's leakage and metric rules.

- **REFORMS** [11]: already verified in `2026-10-24-related-work.md` (§2.3: 32 items in eight modules; module 6 data leakage, module 7 metrics and uncertainty). Crossref re-checked on 2026-12-01 for DOI 10.1126/sciadv.adk3452: same title, *Science Advances* vol. 10, no. 18, article eadk3452, 2024, 19 authors starting with Sayash Kapoor. Recommended as the one checklist to cite.
- **TRIPOD+AI** [12]: Crossref only (title "TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods", *BMJ* vol. 385, e078378, 2024, 34 authors starting with Gary S Collins). Content not read in this session (abstract services did not return text). Cite only if the report mentions clinical prediction models.
- **CLAIM** [13]: Crossref only (title "Checklist for Artificial Intelligence in Medical Imaging (CLAIM): A Guide for Authors and Reviewers", *Radiology: Artificial Intelligence* vol. 2, no. 2, e200029, 2020, authors John Mongan, Linda Moy, Charles E. Kahn; Europe PMC lists PMID 33937821 with no abstract). Content not read. Probably not needed (medical imaging).

## 4. Sources

IEEE style. "Verified" says what was opened in this session (or by the first agent for [1]-[3]).

[1] S. Chorev, P. Tannor, D. Ben Israel, N. Bressler, I. Gabbay, N. Hutnik, J. Liberman, M. Perlmutter, Y. Romanyshyn and L. Rokach, "Deepchecks: A library for testing and validating machine learning models and data," *J. Mach. Learn. Res.*, vol. 23, no. 285, pp. 1-6, 2022. [Online]. Available: https://jmlr.org/papers/v23/22-0281.html. arXiv:2203.08491. *Verified:* JMLR PDF read in full and arXiv metadata (3.1); volume/number from the JMLR page opened on 2026-10-24.

[2] A. Sharma, C. Demir, A.-C. Ngonga Ngomo and H. Wehrheim, "MLCheck: Property-driven testing of machine learning models," arXiv:2105.00741, May 2021, doi: 10.48550/arXiv.2105.00741. *Verified:* arXiv PDF and abs page; no peer-reviewed venue found.

[3] E. Breck, N. Polyzotis, S. Roy, S. E. Whang and M. Zinkevich, "Data validation for machine learning," in *Proc. Machine Learning and Systems (MLSys)*, vol. 1, 2019. [Online]. Available: https://proceedings.mlsys.org/paper_files/paper/2019/hash/928f1160e52192e3e0017fb63ab65391-Abstract.html. *Verified:* proceedings page and PDF. Author order follows the PDF byline; the proceedings page lists a different order (see 3.3). No DOI.

[4] E. Breck, S. Cai, E. Nielsen, M. Salib and D. Sculley, "The ML test score: A rubric for ML production readiness and technical debt reduction," in *Proc. 2017 IEEE Int. Conf. Big Data (Big Data)*, 2017, pp. 1123-1132, doi: 10.1109/BigData.2017.8258038. *Verified:* Crossref metadata; full PDF https://research.google.com/pubs/archive/46555.pdf read.

[5] D. Sculley, G. Holt, D. Golovin, E. Davydov, T. Phillips, D. Ebner, V. Chaudhary, M. Young, J.-F. Crespo and D. Dennison, "Hidden technical debt in machine learning systems," in *Advances in Neural Information Processing Systems 28 (NeurIPS 2015)*, 2015. [Online]. Available: https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html. *Verified:* proceedings page metadata and full PDF. Page range not shown on the page: not verified, omit it.

[6] M. T. Ribeiro, T. Wu, C. Guestrin and S. Singh, "Beyond accuracy: Behavioral testing of NLP models with CheckList," in *Proc. 58th Annu. Meeting Assoc. Comput. Linguistics (ACL)*, 2020, pp. 4902-4912, doi: 10.18653/v1/2020.acl-main.442. *Verified:* Crossref metadata; ACL Anthology PDF read.

[7] M. Mitchell, S. Wu, A. Zaldivar, P. Barnes, L. Vasserman, B. Hutchinson, E. Spitzer, I. D. Raji and T. Gebru, "Model cards for model reporting," in *Proc. Conf. Fairness, Accountability, and Transparency (FAT\* '19)*, Atlanta, GA, USA, 2019, pp. 220-229, doi: 10.1145/3287560.3287596. arXiv:1810.03993. *Verified:* Crossref metadata; arXiv v2 PDF read (location and dates from its ACM reference block).

[8] C. Yang, R. A. Brower-Sinning, G. Lewis and C. Kästner, "Data leakage in notebooks: Static detection and better processes," in *Proc. 37th IEEE/ACM Int. Conf. Automated Software Engineering (ASE '22)*, 2022, pp. 1-12, doi: 10.1145/3551349.3556918. arXiv:2209.03345. Tool: https://github.com/malusamayo/leakage-analysis. *Verified:* Crossref metadata; arXiv v1 PDF read; tool README read.

[9] E. Schoop, F. Huang and B. Hartmann, "UMLAUT: Debugging deep learning programs using program structure and model behavior," in *Proc. 2021 CHI Conf. Human Factors in Computing Systems (CHI '21)*, 2021, pp. 1-16, doi: 10.1145/3411764.3445538. *Verified:* Crossref metadata; full PDF from https://par.nsf.gov/servlets/purl/10309311 read.

[10] Dataiku, "ML Diagnostics," *Dataiku DSS 14 documentation*. [Online]. Available: https://doc.dataiku.com/dss/14/machine-learning/diagnostics.html (accessed Dec. 1, 2026). *Verified:* page read in full.

[11] S. Kapoor *et al.*, "REFORMS: Consensus-based recommendations for machine-learning-based science," *Science Advances*, vol. 10, no. 18, eadk3452, 2024, doi: 10.1126/sciadv.adk3452. *Verified:* Crossref (2026-12-01); content verified in `2026-10-24-related-work.md`.

[12] G. S. Collins *et al.*, "TRIPOD+AI statement: Updated guidance for reporting clinical prediction models that use regression or machine learning methods," *BMJ*, vol. 385, e078378, 2024, doi: 10.1136/bmj-2023-078378. *Verified:* Crossref metadata only.

[13] J. Mongan, L. Moy and C. E. Kahn, "Checklist for Artificial Intelligence in Medical Imaging (CLAIM): A guide for authors and reviewers," *Radiology: Artificial Intelligence*, vol. 2, no. 2, e200029, 2020, doi: 10.1148/ryai.2020200029. *Verified:* Crossref metadata only.

[14] D. Sleeman, M. Rissakis, S. Craw, N. Graner and S. Sharma, "Consultant-2: Pre- and post-processing of machine learning applications," *Int. J. Human-Computer Studies*, vol. 43, no. 1, pp. 43-63, 1995, doi: 10.1006/ijhc.1995.1035. *Verified:* Crossref and Semantic Scholar metadata only (full text blocked, see section 5).

[15] D. Pregibon and W. A. Gale, "REX: An expert system for regression analysis," in *Compstat 1984*, 1984, pp. 242-248, doi: 10.1007/978-3-642-51883-6_33. *Verified:* Crossref metadata only (book chapter; full text not read). Note the author order: Crossref lists Pregibon first.

## 5. Unverified / discarded

1. **Consultant-2 (Sleeman et al. 1995): content not verified.** Semantic Scholar and Unpaywall point to an open-access copy at the Robert Gordon University repository (`rgu-repository.worktribe.com/file/247612/...`), but it returned a Cloudflare "Enable JavaScript and cookies" page; the repository's output page returned HTTP 403; the handle `hdl.handle.net/10059/61` returned HTTP 500. Crossref has no abstract. So only the bibliographic data is verified: do not describe how its knowledge was represented, whether it used rules or certainty, or what it explained. A team member could try opening the RGU link in a normal browser.
2. **REX (Gale and Pregibon): partly resolved.** The 1984 Compstat chapter [15] exists (Crossref). The 1982 "Proc. 14th Symposium on the Interface" version (pp. 110-117) and the 1986 book *Artificial Intelligence and Statistics* (ed. Gale) were seen only in secondary bibliographies from a web search: not verified. The Springer chapter page did not return readable content. Content of REX not read.
3. **Gale's "Student" system:** not searched in time; not verified. Do not cite.
4. **TRIPOD+AI and CLAIM:** metadata verified, content not read (3.11). Cite as reporting guidelines only, without describing items.
5. **Sculley et al. 2015:** verified, but **discarded from the comparison table**: it is a position paper with no system to compare. Keep it in the motivation.
6. **MLCheck:** verified, but weak for the table (preprint; different goal). Optional.
7. **DeepDiagnosis (ICSE 2022), mllint, Evidently, Great Expectations:** covered in `2026-10-24-related-work.md`; not re-read here, so they are not in the table above. DeepDiagnosis is the one most worth adding if the team wants another "debugging assistant" row (its eight error conditions were not verified).
8. **Search for a modern rule-based expert system with certainty factors for ML pitfalls:** two extra web searches on 2026-12-01 found no such system (one returned the Dataiku documentation, now 3.10; the other returned patents and unrelated knowledge-acquisition papers). This supports "we did not find one", not "none exists".
9. **Dataiku internals:** proprietary; whether its checks are implemented as a rule base, and whether it chains checks, is not documented on the page read.
10. **Page and section numbers:** for PDFs without printed page numbers (ML Test Score Google copy, Model Cards arXiv, Yang arXiv, UMLAUT) "p." is the PDF page index, which may differ from the published proceedings pages. Re-check against the publisher version before quoting with page numbers in the report.
