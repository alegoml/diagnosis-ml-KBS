# Rubric checklist

> The professor's grading rubric (`course/Project_Rubric.pdf`) and paper guide
> (`course/How_to_write_a_paper.pdf`), received on 2026-12-01, turned into a checklist.
> For each criterion: what the top grade ("Excellent") asks, and what we do to reach it.
> Keep the **Status** column up to date during the sprint. Weights are the ones in the
> rubric; the implementation and code grades **also include the interview grade**.

## Knowledge Representation (20%)

| Criterion | Excellent means | What we do | Status |
|---|---|---|---|
| Domain knowledge quality | Strong domain expertise; rules and facts closely resemble real expert reasoning | Rules taken from published guidelines; intermediate facts and chains (symptom → intermediate finding → diagnosis), as an expert reasons; certainty factors from an explicit criterion | to do |
| Knowledge representation | Rules, facts and relationships well structured, consistent, **scalable** and clearly justified | `facts.json` + one rules file per family (contracts); the loader rejects inconsistent rules; adding a rule needs no code; every rule has `justification` and `design_choices` | contracts done |
| Knowledge acquisition & validation | Sources clearly identified and **justified**; validation convincingly explained | Source chosen and justified per family; quotes checked in the original; `fires` / `does_not_fire` examples per rule; cross-review; evaluation patients written by another member | to do |
| Explainability of the knowledge base | Rules and conclusions transparent, interpretable, easily explainable to users | Each rule has a plain-English `description`; the terminal shows the trace ("how?"), the source and the fix for every diagnosis | to do |

## Expert System Implementation (20%, includes interview)

| Criterion | Excellent means | What we do | Status |
|---|---|---|---|
| Inference mechanism | Well-chosen, correctly implemented, robust | Forward chaining with certainty factors (contract 3), chosen because the user gives facts and wants every diagnosis that follows; justified in the report | to do |
| Reasoning accuracy | Consistently correct and explainable conclusions, **including edge cases** | Tests for edge cases: values exactly on a threshold, missing facts, two rules with the same conclusion (CF combination), chains | to do |
| System completeness | Fully meets and **slightly exceeds** stated objectives | State the objectives explicitly (plan section 1) and meet all of them; one visible extra (e.g. ablation mode for Q3, or "why?" explanations) | to do |
| **Robustness & error handling (new)** | Gracefully handles **invalid, incomplete or conflicting** inputs | Invalid: re-ask on out-of-range or wrong-type answers. Incomplete: "I don't know" is allowed; the fact is left out and the terminal says which diagnoses could not be evaluated. Conflicting: detect impossible combinations (e.g. inconsistent answers) and warn. Broken knowledge base: the loader stops with a clear message. Never a Python traceback for the user | to do |

## User Interface (10%)

| Criterion | Excellent means | What we do | Status |
|---|---|---|---|
| Ease of use / interaction quality | Intuitive without explanation; prompts, outputs and explanations clear, coherent, user-friendly | Each question says the expected format and range, with an example; results grouped by diagnosis with confidence in words and number, fix and source; short summary at the end | to do |
| Chatbot / GUI quality (if applicable) | Natural, smooth, robust | Terminal program (plan B). Not a GUI, so this row may not apply; make the terminal interaction as smooth as possible | to do |

## Code Readability & Quality (5%, includes interview)

| Criterion | Excellent means | What we do | Status |
|---|---|---|---|
| Structure & modularity | Clean, modular, extensible, clear separation of concerns | Loader, computed facts, engine and terminal in separate modules; knowledge only in JSON; engine knows nothing about the interface | skeleton done |
| Documentation & comments | Clear, consistent, professional | Module and function docstrings; comments where the logic is not obvious; root `README.md` with how to run it | skeleton done |

## Final presentation (15%)

| Criterion | Excellent means | What we do | Status |
|---|---|---|---|
| Structure & clarity | Exceptionally well organized, logical flow | Follow the research question: problem → system → results → limitations → future work | to do |
| System demonstration | **Flawless** demo clearly showing capabilities | 2-3 prepared demo cases (one per family, one with a chain); rehearsed; recorded video as backup | to do |
| Q&A handling | Precise, confident, deep understanding | Each member can explain their own code and rules; practice questions (`research/2026-10-24-qa-fact-check.md`) | to do |

## IEEE report (15%)

Each criterion is worth up to 1.5 points.

| Criterion | Excellent means | What we do |
|---|---|---|
| Overall structure | Sections flow logically and support the narrative | Narrative = the research question (`report-plan.md`) |
| Abstract & Introduction | Problem, motivation and **contribution explicitly stated** | Abstract: problem, method, main findings, conclusion. Introduction ends with an explicit contributions list |
| Related Work | Well-selected references; **clear comparison with existing systems** | Comparison table: Doctor ML vs existing tools (e.g. Deepchecks, MLCheck; verify first) and classic expert systems (MYCIN) |
| Methodology & knowledge representation | Clearly explained and justified; rules, inference and design decisions explicit | Knowledge acquisition process, rule format, CF criterion, inference algorithm, evaluation design |
| Implementation details | **Linking design to code structure** | Figure of the modules and data flow, naming the real files |
| Results & evaluation | Clearly presented and **critically evaluated; limitations discussed** | Q1-Q3 results in tables; critical reading; limitations |
| Conclusion | Clear summary of contributions and **future work** | Contributions + "how the project can grow" (`report-plan.md`) |
| Formatting & IEEE compliance | Fully compliant (figures, tables, citations, references) | Official IEEE template; IEEE citation style |
| References quality | High-quality, relevant, correctly cited **academic** sources | Peer-reviewed papers first; documentation only where needed; all verified |
| Language & writing | Clear, precise, professional academic English | Spell check and a full proofread before delivery |

### Hard penalties from the paper guide (`course/How_to_write_a_paper.pdf`, p. 14)

- Cover page or table of contents → strong reject, grade 0.1. **No cover page, no index.**
- No abstract → strong reject, grade 0.1.
- No references → reject, grade 2.
- References not cited properly in the text → at most 5.
- A figure or table not referenced in the text → at most 7. **Every figure and table is
  cited in the text** ("as shown in Fig. 2", "Table I").
- **-3 points for each missing key section:** introduction, related work, methods,
  results, discussion, conclusions.
- Spelling mistakes are penalised; many of them can lead to a strong reject.

The guide's recommended structure (p. 3): Abstract (problem statement, methodology,
main findings, principal conclusion) → Introduction (territory, niche, purpose) →
Literature review → Methodology → Results → Discussion (review findings, explain,
limitations, recommendations) → Conclusion → Acknowledgements → References.
