---
date: 2026-10-14
author: Alex
area: process, docs
task: Draft the project plan (scope, architecture, roles, calendar)
ai_tool: Claude Code (claude-opus-5-5)
ai_outcome: mixed
human_review: done
decisions: 2026-10-14-reduced-prototype-scope, 2026-10-14-user-interface, 2026-10-14-role-split, 2026-10-15-prototype-scope-option-b
---

# Project plan, first version

## What was done
- Wrote `docs/plan.md`: goal and pitfall families, architecture, knowledge-acquisition
  process, roles, prototype scope, calendar until 9 Dec, coordination, risks and open
  questions.
- Recorded three decisions (reduced prototype scope, user interface, role split) and
  marked the first scope decision as superseded.
- Linked the plan from `AGENTS.md` and `docs/README.md`.
- Updated on 16 Oct with the outcome of the kickoff meeting (15 Oct) and the professor's
  answer: new scope decision (`2026-10-15-prototype-scope-option-b`, superseding the
  reduced scope), role split accepted, owners for the remaining tasks, new calendar
  (work starts on Fri 23 Oct), three contracts instead of two, and updated risks and
  open questions.

## Why
The plan was built in a conversation between Alex and the AI, block by block:
- **Families:** the AI recommended 3 families (overfitting, misleading metrics, data
  leakage) over 2, so the demo includes leakage; Alex agreed.
- **Interface:** the AI recommended Streamlit. Alex preferred a custom web built with AI
  help, with strict separation from the engine and Streamlit as fallback; he also liked
  the AI's idea of drawing the reasoning as a graph.
- **Roles:** the AI proposed one component per person; Alex wanted everyone to touch a
  bit of everything, so the AI proposed the cross matrix, which Alex accepted and filled
  with names (Alex: engine, Chacaraz: interface, Bernie: evaluation).
- **Calendar and scope:** the AI's first calendar was too heavy. With the real
  availability (4-8 h/week, exams until 22 Oct) the prototype was reduced to 6 rules in
  a terminal program, with most of the work on 23-25 Oct.
- **Kickoff meeting (15 Oct), with Bernie and Chacaraz:** plan and role split confirmed.
  Owners: skeleton Alex, web mockup Chacaraz, evaluation plan Bernie, slide template
  Bernie, demo video Chacaraz. The team will start working on Fri 23 Oct, after the
  exams; no practice pull requests.
- **Professor's answer (15 Oct):** a mockup or a partially working prototype is enough.
  The team chose option B: a minimum that reasons (3-4 rules), extras if time allows,
  and a mockup as fallback, decided at noon on Sat 24 Oct.

## How it was verified
- Dates checked against the statement (27 Oct proposal, 9 Dec 11:30 delivery).
- Alex reviewed the first version of the plan on 15 Oct; Bernie and Chacaraz discussed
  it at the kickoff meeting the same day (notes kept in a shared meeting document).
- The changes of 16 Oct, written by the AI from the meeting notes, were reviewed and
  accepted by Alex on 16 Oct.

## What we learned
- **Contracts first:** agreeing on the rule format and on the engine's input/output lets
  three people build their parts in parallel using fake data (mocks).
- **MYCIN used backward chaining**, which naturally answers "why are you asking this?".
  Our "ask only what is needed" idea fits that style; a hybrid (forward chaining that
  asks for the missing condition of the most promising rule) is an option for the engine.
- A plan should be adjusted to the real number of hours, not to the ideal scope.
- A **go/no-go checkpoint** decides in advance when and by which criterion the plan
  changes (here: noon on Sat 24, "does it work end to end?"), so the decision is not
  taken in a rush at the last moment.
- Asking the professor early removed the biggest uncertainty of the scope.

## AI usage
- Tool: Claude Code (model claude-opus-5-5), used by Alex.
- The AI proposed the structure, options and recommendations of every block and wrote
  all the files of this task.
- Alex changed: the interface (custom web instead of Streamlit), the role structure
  (cross matrix after asking that everyone touches everything), the calendar (exams until
  22 Oct, main window 23-25 Oct) and the scope ("very, very simple" prototype).
- Alex decided the role assignment.
- For the kickoff meeting, the AI listed open questions and gaps in the plan (fact
  vocabulary, tasks without an owner, contract deadline), prepared the agenda as a
  shared document, suggested asking the professor about the prototype and drafted the
  email (Alex wrote his own version). After the meeting it proposed option B with a
  go/no-go checkpoint, which Alex accepted, and it wrote the updates of 16 Oct from
  Alex's meeting notes.
- Alex reviewed all the files of this task on 15-16 Oct and accepted them.

## Next steps and open questions
- Alex: project skeleton before 23 Oct.
- Bernie and Chacaraz: read the contracts (pull request #6) if they can; approval at the
  latest on the morning of 23 Oct.
- Open: rotating components after 27 Oct; dates of the exams in late November / early
  December; owners of the general report sections.
