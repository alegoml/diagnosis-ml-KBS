---
date: 2026-11-10
status: accepted
deciders: Alex
---

# Team workflow and plan B for the final delivery

## Context
The proposal presentation was on 27 Oct. Between 27 Oct and 10 Nov nobody worked on the
project, and on 10 Nov there is no code yet. The final delivery is on Wed 9 Dec at
11:30, about four weeks away. Bernie and Joel are beginners with Git and GitHub and
need concrete tasks to get started. Alex is the only approver of pull requests
(`2026-10-14-review-policy.md`), so he can become the bottleneck. The calendar in
`docs/plan.md` ended on 27 Oct and had to be rewritten.

## Options considered
1. **Scope.**
   - Keep the full scope (custom web, automatic fact extractors, optional LLM): the
     project the team presented, but hard to finish in four weeks starting from zero.
   - Cut the scope now (terminal only, no general extractors, no LLM): safer, but gives
     up the most visible parts before knowing whether they are reachable.
   - Keep the full scope and prepare the cut as a plan B with a checkpoint: the decision
     to cut is taken with real information, on a known condition.
2. **How tasks are assigned.**
   - GitHub Issues: everything in one place and linked to pull requests, but one more
     tool to learn for members who are still learning Git.
   - Group chat: the tool everybody already uses every day. Tasks are less traceable, so
     each one must say what, by when and when it is done.
3. **Who edits `docs/plan.md`.**
   - Anyone, through a pull request: more shared ownership, but changes to the plan can
     cross each other.
   - Only Alex; the others propose changes in the chat: one consistent plan, and Alex
     already coordinates the tasks.

## Decision
Chosen by Alex on 2026-11-10:

1. The **full scope stays**. The cut is **plan B**: terminal interface only, no general
   fact extractors and no LLM. It applies if the engine and the terminal program do not
   work end to end on the checkpoint date. Alex sets that date in the group chat; the
   proposal is Sun 22 Nov and it is not confirmed yet.
2. Tasks are **assigned in the group chat** and **delivered by pull request**, one
   branch per person and task. In the first batch (until Sun 15 Nov) Bernie and Joel
   only write three knowledge cards of their family; Alex does everything else.
3. **Only Alex edits `docs/plan.md`.**

Weekly rhythm: a short team meeting at the start of the week (day set in the chat),
blockers reported on Thursday, pull requests open on Sunday, and Alex reviews within 24
hours.

## Consequences
- Tasks in the chat are not recorded in the repository. The record of who did what is
  the pull requests and the journal entries.
- The 24-hour review is a commitment by Alex; if he cannot keep it, the others are
  blocked.
- The checkpoint date and the meeting day are still open (`docs/plan.md`, section 9).
- If plan B applies, the custom web shown in the proposal is not delivered; the report
  must say so and explain why.
