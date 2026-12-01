# IEEE report: requirements and plan

> Notes for writing the final report (due with the delivery on Wed 9 Dec, 11:30).
> Requirements set by Alex on 2026-12-01, plus the structure the course statement
> requires. Collected during the sprint so that nothing is forgotten when writing.

## 1. Required by the course statement

IEEE journal format with these sections: Abstract, Introduction, Related Work,
Methodology, Implementation and Results, Discussion, Conclusion, Contribution of
Authors and References (`course/Expert_System_Project_Statement.pdf`). The statement
also asks for a clear justification of how knowledge was **acquired, represented and
validated**, and for citing any external API used (none planned).

**Grading:** the report is graded with the professor's rubric (10 criteria) and the
hard penalties of the paper guide (no cover page or index, abstract, references cited in
the text, every figure and table referenced, -3 per missing key section, spelling). Both
are written out in `rubric-checklist.md`; check them before delivery.

## 2. Required by Alex (2026-12-01)

1. **Framed as a research question with hypotheses.** The thread of the whole report is
   the question in `plan.md`, section 1, and its sub-questions Q1-Q3
   (`decisions/2026-10-24-research-question.md`):
   - Main question: can an expert system be a useful check-up for machine-learning
     models, telling when reported performance is misleading and explaining why?
   - Q1 detection, Q2 few false alarms on healthy models, Q3 reasoning (chaining and
     certainty factors) helps compared with a plain checklist of the same rules.
   - Introduction states the question; Methodology says how each sub-question is
     measured and the success thresholds fixed **before** running the evaluation;
     Results answers each one; Discussion says what the answers mean, including a
     "no" if that is the result. Hypotheses are *supported* or *not supported*, never
     "proved".
2. **A section on how the project can grow** (future work), with concrete directions,
   not a vague list. Material collected so far (add to it during the sprint):
   - the parts cut on 1 Dec (`decisions/2026-12-01-final-sprint-cuts.md`): custom web
     interface with a reasoning graph, automatic fact extractors that read a real model
     and its data, optional LLM for explanations;
   - more pitfall families and more rules per family;
   - negative certainty factors (evidence against a diagnosis) and OR conditions
     (`decisions/2026-10-15-knowledge-base-contracts.md`);
   - asking only the questions a rule needs and answering "why are you asking this?"
     (backward reasoning; `contracts.md`, contract 3);
   - calibrating certainty factors with data instead of a rubric;
   - test patients built from real models trained and broken on purpose, instead of
     hand-written facts.
3. **A good bibliography.** Every reference has a verifiable identifier (DOI, arXiv ID
   or official URL) and was opened by a team member or checked in
   `research/` before being cited. IEEE citation style, numbered in order of
   appearance. Starting material:
   - pitfall sources: `research/2026-10-24-sources-per-family.md` (Lones 2024, Kapoor &
     Narayanan 2023, REFORMS 2024, Chicco & Jurman 2020, Saito & Rehmsmeier 2015,
     Cawley & Talbot 2010, scikit-learn user guide 1.9);
   - expert systems and certainty factors: Shortliffe & Buchanan 1975 / Buchanan &
     Shortliffe 1984 and the checks in `research/2026-10-24-qa-fact-check.md`;
   - related tools for Related Work: `research/2026-10-24-related-work.md` (verify each
     one before citing);
   - the source of the certainty-factor criterion, once it is chosen;
   - **1 Dec deep research** (verified, quotes checked by script, three spot-checked
     again by hand):
     - `research/2026-12-01-sources-pitfalls.md`: 10 new pitfall sources (Varma & Simon
       2006, Vabalas 2019, Varoquaux 2018, Chicco et al. 2021, Jeni et al. 2013,
       Rosenblatt 2024, Yang 2022, Whalen 2022, Roberts 2021, Kaufman 2011) with
       numbers useful for rules and Results;
     - `research/2026-12-01-sources-foundations.md`: 17 references for Methodology
       (MYCIN's probabilistic definition of MB/MD, how MYCIN's experts set CFs, the CF
       sensitivity experiment, GRADE, explanation, knowledge acquisition, V&V, MYCIN's
       evaluation with cases chosen by an outsider);
     - `research/2026-12-01-sources-related-systems.md`: 10 related systems with a
       comparison table and a draft positioning paragraph.

4. **Format and authorship of the text.** LaTeX with the official IEEE template
   (`IEEEtran`, journal mode), edited in Overleaf; Alex asked the AI tool (Claude Code)
   to write the whole report from the journals, decision records, code and results.
   This must be stated in the AI-usage notes and checked by the team before delivery.
5. **Certainty factors:** explain the evidence × specificity table, and present
   empirical calibration (MYCIN's probability definition of belief) as the way to
   ground them in data (`decisions/2026-12-01-certainty-factor-criterion.md`).

6. **Points found in the research that the text must get right:**
   - MYCIN used **backward** chaining; Doctor ML uses **forward** chaining with
     MYCIN's certainty-factor calculus. Never write that Doctor ML works "like MYCIN"
     without that distinction.
   - Dataiku's ML Diagnostics already flags the same three families automatically; the
     contribution of Doctor ML is the knowledge-based design (separate knowledge base,
     chained rules, CFs, trace, cited source per rule), not the list of pitfalls.
   - GRADE (Guyatt 2008) was read only as abstract; cite the GRADE Handbook for the
     definitions of the levels. GRADE gives no numbers: our CF table is our design.

## 3. Things the report must say honestly

- The scope that was presented on 27 Oct and what was cut on 1 Dec, and why.
- Thresholds and certainty factors are our design choices, with the criterion used.
- How the test patients were built (hand-written facts, cross matrix) and why that is a
  weaker test than real models.
- How AI tools were used (from the journal entries and decision records).

## 4. Where the material is

| Report section | Material |
|---|---|
| Introduction | `plan.md` section 1; `project-brief.md` |
| Related Work | `research/2026-10-24-related-work.md` |
| Methodology | `plan.md` sections 2-4; `contracts.md`; decision records |
| Implementation and Results | code in `src/doctor_ml/`; evaluation results; journal entries |
| Discussion | decision records (what changed and why); limitations above |
| Future work | section 2.2 above |
| Contribution of Authors | journal entries (one per member for the sprint); `plan.md` section 4 |
| References | section 2.3 above |
