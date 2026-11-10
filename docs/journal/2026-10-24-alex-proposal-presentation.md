---
date: 2026-10-24
author: Alex
area: presentation, design
task: Build the design system and the slide deck for the 27 Oct proposal presentation
ai_tool: Claude Code (claude-opus-5-5)
ai_outcome: mixed
human_review: done
decisions: 2026-10-24-presentation-design, 2026-10-24-project-name, 2026-10-24-research-question
---

# Proposal presentation: design system and slide deck

## What was done
- **Design system "Doctor ML"** (private Claude artifact:
  https://claude.ai/artifact/BaVtdJsTFmt2UVyPMZuQen): colour tokens for a light and a
  dark theme, three confidence levels (low, medium, high), IBM Plex Sans and IBM Plex
  Mono, spacing and radius scales, a README with usage rules and the "diagnosis report
  card" pattern, and a cover. Every text/background pair was checked with a small
  script against WCAG contrast (4.5:1 for text, 3:1 for marks) in both themes.
- **Slide deck** (private Claude artifact:
  https://claude.ai/artifact/TYffPT1hGSdeYh3cutDmNG), 19 slides in English with
  speaker notes (speaker and timing on every slide), about 14:35 in total:

  | # | Slide | Speaker |
  |---|---|---|
  | 1-3 | Cover, problem, research question | Chacaraz |
  | 4-7 | Why this domain, idea, objectives and scope, architecture | Alex |
  | 8-10 | Facts, anatomy of a rule, knowledge acquisition | Bernie |
  | 11-12 | Forward chaining with certainty factors, worked two-rule chain | Alex |
  | 13-16 | Terminal interface, web mockup with reasoning graph, APIs, prototype walkthrough | Chacaraz |
  | 17 | Evaluation plan (organised by the research question) | Bernie |
  | 18 | Responsible AI use (added 26 Oct) | Alex |
  | 19 | Questions | Bernie |

- **Presentation script** (shared Claude doc:
  https://claude.ai/artifact/Hc3a1fPcQbv5oQWywZuYCs): the speaker notes of every slide
  in English and Spanish, a timing table with cumulative times, the handover lines and
  twelve likely Q&A questions with prepared answers.
- **"Responsible AI use" slide** (added 26 Oct at Alex's request): the team's AI
  workflow as a loop (branch, the AI explains and we decide, we write the core, a
  teammate reviews, we document), plus the shared `AGENTS.md`, the protected `main`
  branch and "each of us can explain every decision". Q&A 11 ("Did the AI do the
  project for you?") prepares the question it invites.
- **Roadmap slide removed** (26 Oct, Alex's decision): the statement does not ask for
  one, and its fixed dates promised features that are not certain (web app, automatic
  fact extraction). The plan is kept as Q&A 12 ("What is your plan until December?"),
  core first and extras if time allows. The architecture slide now says the
  questionnaire comes first and the fact extractors later, if feasible, and slides 8,
  13, 14 and 15 present the terminal as the first step and the web app and the
  extractors as "if time allows" or "if feasible".
- **Research question** added to `plan.md` (it had been agreed on 14 Oct but never
  written down), with its decision record.
- **Background research** (`docs/research/`): three reports, each checked against the
  original sources: verified sources per pitfall family, a map of related work, and a
  fact check of the claims about MYCIN and certainty factors used in the script. After
  reading them, the script was changed on 25 Oct: "MYCIN *mainly* used backward chaining"
  (Q&A 1), and a new Q&A 10 explains that writing an OR as two rules does not give the
  same certainty as one OR rule (two 0.8 rules combine to 0.96).

- The deck covers every content item the statement asks for (domain and motivation,
  objectives and scope, knowledge base, interface, APIs, evaluation plan, prototype).

## Why
- **Prototype:** at the go/no-go point (noon, Sat 24 Oct) no code worked end to end, so
  the team used the accepted fallback: a simulated walkthrough of the planned behaviour
  (terminal session and "how?" trace) plus a hand-computed reasoning chain.
- **Deck tool, style, language and speaker split:** see
  `decisions/2026-10-24-presentation-design.md`.
- **"Why this domain" slide:** added at Alex's request. When choosing the topic the team
  considered classic domains such as medicine, but chose its own field, ML, which it is
  starting to learn, instead of learning an unrelated field. The slide also states the
  originality of the idea ("most tools give you metrics; Doctor ML gives you a diagnosis,
  with its reasoning and its source").
- **Project name:** see `decisions/2026-10-24-project-name.md`.

## How it was verified
- Alex wrote the task with the AI and reviewed each step in the conversation.
- Bernie and Chacaraz reviewed Alex's work.
- Citations: the DOI of Kapoor & Narayanan (2023), 10.1016/j.patter.2023.100804, and the
  figure "294 papers in 17 fields" (published version) were checked with a web search.
  Lones is cited on the slides by arXiv ID 2108.02497; the background research later
  confirmed the DOI of the published version, 10.1016/j.patter.2024.101046. The
  Shortliffe & Buchanan DOI comes from `docs/contracts.md` (pull request #6). The
  scikit-learn section "Balanced accuracy score" is still 3.4.4.4 in the stable
  documentation (version 1.9.1, checked on 24 Oct).
- Outcome: the team gave the presentation on 27 Oct. According to Alex it went well and
  the professor made no comments.

## What we learned
- A **design system** keeps slides, documents and the future web consistent: colours
  have meaning-based names (`clinic`, `level-high`) instead of literal ones
  (`teal-600`), the same idea as separating the knowledge base from the engine.
- Colour alone must never carry meaning: a confidence level is always shown as a word,
  a number and a bar.
- In a proposal, showing that you understand **how** the system will reason (a worked
  chain with certainty factors) matters more than the amount of code.
- Checking whether a name is free doubles as a quick look at the state of the art:
  it surfaced Deepchecks and MLCheck, which belong in the report's Related Work.

## AI usage
- Tool: Claude Code (model claude-opus-5-5), used by Alex, with the Claude Slides and
  Design System artifact types.
- The AI proposed the deck structure, the speaker split and the visual style, built the
  design system and wrote every slide and all speaker notes, and ran web searches to
  verify citations and check the project name. Three background research agents
  wrote the reports in `docs/research/`.
- Alex chose the clinical-technical style, the accessible three-level confidence scale
  and the sans + mono type pair from the options the AI offered, asked for a more
  balanced speaker split (about 4:50-4:55 each; Chacaraz opens with slides 1-2), decided that English is the presentation language, asked for
  the "why this domain" slide (with the team's real reasons), asked for the research
  question to be visible in the deck, chose to show it without numeric thresholds and
  stressing that the answer may be "no", asked for the bilingual script, asked for the
  responsible-AI slide and its message (the AI drafted the wording and the diagram), accepted the simulated
  prototype and chose the name. Alex rearranged the scope slide in the slide editor.
- Rejected: renaming the project to ML Checkup (see the name decision).
- Postponed by Alex: two rewordings the research suggested for the script, Q&A 3
  (rule-based leakage detection already exists, Yang et al., ASE 2022,
  doi:10.1145/3551349.3556918) and Q&A 7 (certainty factors assume conditionally
  independent evidence, Heckerman, arXiv:1304.3419).
- Human review: done by Alex (confirmed on 10 Nov 2026, after the presentation).

## Next steps and open questions
- Done on 25 Oct: the deck, the script and the design system are shared with Bernie
  and Chacaraz; the team confirmed the scope on slide 6 (scikit-learn, tabular data,
  binary classification); Bernie and Chacaraz read the contracts (pull request #6),
  which slides 8, 9, 11 and 12 present.
- The checklist written on 26 Oct for the days before the presentation (each speaker
  rewrites their notes, a timed rehearsal, a PDF backup) is closed: the presentation
  took place on 27 Oct. This entry does not record which of those items were done.
- No project work was done between 27 Oct and 10 Nov. Next: merge the contracts (pull
  request #6), create the project skeleton and write the first knowledge cards.
- The team reviews the reports in `docs/research/` before using them for knowledge
  cards. Bernie decides how the metrics rules handle the two points where the sources
  disagree (F1 and Cohen's kappa with imbalanced classes).
