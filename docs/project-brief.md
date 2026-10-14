# Project brief

> Starting point of the project, written by the team before any code existed.
> It describes the idea and how we want to work. It is NOT a fixed spec:
> everything marked as a suggestion can be challenged and changed.

## Who we are
Three 2nd-year AI & Data Science students at La Salle Barcelona (Alex, Bernie,
Chacaraz). This is our group project for the Knowledge-Based Systems course and we
also want it to become a portfolio project we're proud of. We know basic Python and
little machine learning: **one of our main goals is to learn ML concepts by building
this.**

The official requirements are in `docs/course/Expert_System_Project_Statement.pdf`.
**The statement always wins** over this brief; if they conflict, tell us.

## The idea
An **expert system that acts like a doctor for machine-learning models**. You give it
a model and its data (or answer its questions), and it finds out whether the model is
fooling you: overfitting, misleading metrics, data leakage and similar common
pitfalls. Then it tells you **what is wrong, how sure it is, how to fix it and why it
thinks so**, citing where that knowledge comes from.

Key point: **the system itself is rule-based, not machine learning.** Its knowledge
comes from published guidance on ML pitfalls, turned into rules. ML only appears in
the "patients": models we train and break on purpose to test the system.

What would make it stand out:
- **Knowledge with sources:** every rule is traceable to a paper or official doc.
- **Explainability:** it can always answer "why are you asking this?" and "how did you
  conclude that?".
- **Real evaluation:** we inject known errors into real public datasets, so we know the
  correct answer and can measure how often the system gets it right.

## How we want to work (principles)
1. **Tutor mode.** Explain concepts simply, with analogies and sources. When there are
   options, show them with pros and cons and a recommendation, and let us decide.
   Check now and then that we understood.
2. **Implement only what we ask.** Suggest freely, but don't do large unrequested work.
   Say what you'll change before changing it. We want to write the core parts
   ourselves; individual grades depend on peer evaluation and the Q&A.
3. **Simple, readable code** over clever code. Nothing we couldn't explain.
4. **Honesty.** If you're not sure about something (a paper, an API, a dataset), say so
   and check. Never invent citations, sources or results.
5. **Git safety.** Never commit, push, merge or delete branches without asking; never
   push to `main`. Show and explain Git commands: we're learning Git from the terminal.
6. **Language.** Talk to us in Spanish; everything in the repo (code, docs, commits) in
   English.

## Documentation is a first-class deliverable
We must document **the whole project as it happens**, including **how we use AI**,
because it feeds the final IEEE report (methodology, decisions, author contributions)
and we want full transparency about AI assistance. This should happen
**automatically**, as part of every task, without us having to ask.

What must be captured (you propose how):
- **What** was done, **by whom**, **when**, and in which part of the project.
- **Why**: decisions taken and alternatives considered.
- **How it was verified** (tests, results).
- **What we learned** (concepts).
- **AI usage**: which tool, for what, what the human accepted, changed or rejected, and
  how the human checked it.
- **Next steps** and open questions.

Constraints: three people working in parallel with different AI tools, so the system
must not cause merge conflicts and must be easy to compile into the report later.
We'll also need to confirm the course's policy on AI use with the professor.

## Team setup and constraints
- **Roles are not decided yet.** Organise the work so it can be split between three
  people working in parallel with few conflicts, and help us decide the split.
- Two Macs and one Windows: everything must work on both.
- Each of us uses our own AI coding tool (Claude Code, Codex…) on a local clone of the
  same GitHub repo (on Alex's account, the others as collaborators). We need shared
  instructions that any AI tool can read, so all of them work the same way.
- We're beginners with Git: we need a simple, safe workflow and a guide.

## Milestones (from the statement)
- **27 Oct:** proposal presentation (15 min) with a working prototype.
- **9 Dec:** final code, presentation and IEEE report.

## Suggestions (ideas, not decisions)
Things we've thought about. Use them as a starting point; improve or replace them if
you see better options, and explain why.

- **Scope:** scikit-learn models, tabular data, binary classification. Pitfall
  families: overfitting, misleading metrics, data leakage (target leakage, train/test
  duplicates, same entity in both sets, temporal leakage, preprocessing before the
  split), missing scaling.
- **Input:** a simple questionnaire first; later, automatic fact extraction from a model
  plus its train/test data. The system only asks what it can't compute, and only when a
  rule needs it.
- **Reasoning:** forward chaining with certainty factors (MYCIN-style), plus "why/how"
  explanations. Rules could conclude intermediate facts, so it's real chaining and not
  a checklist.
- **Knowledge base:** rules in JSON, each with source, justification and test examples.
- **Sources to start from** (feel free to propose more, with verifiable references):
  Lones (2024) *Avoiding common machine learning pitfalls* (Patterns; arXiv:2108.02497);
  Kapoor & Narayanan (2023) *Leakage and the reproducibility crisis in ML-based
  science* (Patterns); Kapoor et al. (2024) *REFORMS* (Science Advances); scikit-learn
  *Common pitfalls and recommended practices*.
- **Evaluation:** datasets such as Credit Card Fraud, Breast Cancer, Wine, Bike Sharing,
  Parkinsons; measure detection rate, correct diagnosis and false positives on clean
  models.
- **Interface:** Streamlit (questions, diagnosis, a panel showing the reasoning).
- **Optional LLM:** only to translate free text into facts the user confirms; never to
  diagnose. The system must work without it.
- **Tooling:** uv, ruff, pytest, CI on Mac/Windows-compatible tooling.
- **Portfolio:** a strong README (problem, demo, architecture, worked example, results,
  limitations, authors) and a clean, reviewed history.

## How to start
1. Read the statement and this brief.
2. Tell us, in Spanish, what you understood, what's unclear or risky, and **ask us the
   questions** you need answered.
3. Propose 2-3 options for how to organise the project (structure, workflow,
   documentation system, shared AI instructions) with a recommendation.
4. Once we decide, set up **the documentation system first**, then the rest step by step.
   Record the first decisions and this session itself as the first entries.
