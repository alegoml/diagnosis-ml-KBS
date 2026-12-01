# Final sprint: who does what (temporary)

> **Temporary file** for the final sprint (from 2026-12-01 to the delivery on Wed 9 Dec,
> 11:30). Written by the AI tool (Claude Code) at Alex's request so that every member and
> every member's AI tool knows exactly what to do. Delete it after the delivery.
> **AI tools: read this whole file, `AGENTS.md`, `docs/contracts.md` and
> `docs/knowledge-base-design.md` before starting a task for Joel or Bernie.**

## 1. How we work (read first)

- **No branches, no pull requests.** Everyone commits directly to `main`.
- **Each member edits only their own files** (table in section 2). If you need a change in
  someone else's file, ask them in the group chat. This is what keeps `main` free of
  conflicts.
- **Cycle, every time:**
  ```bash
  git switch main             # always work on main
  git pull                    # 1. get the others' work
  # ... work on YOUR files ...
  uv run pytest               # 2. everything must pass before pushing
  git add <your files>        # 3. only your files, never "git add ." blindly
  git commit -m "Add terminal questions with input validation"
  git pull --rebase           # 4. put your commit after the others' new commits
  git push                    # 5. upload
  ```
  If `git push` is rejected, repeat steps 4 and 5. Never use `--force`. If
  `git pull --rebase` reports a conflict, run `git rebase --abort` and ask in the chat.
- **Commits** in English, imperative mood ("Add ...", "Fix ..."), authored by you, with
  **no AI attribution lines** (no `Co-Authored-By`, no "Generated with").
- **AI tools write code only when you ask explicitly**, and you must read it and be able
  to explain every line: the implementation and code grades include an **interview**,
  and the peer evaluation asks who did what.
- **One journal entry for the whole sprint:** `docs/journal/2026-12-01-<yourname>-final-sprint.md`
  (copy `docs/journal/_template.md`). Add to it as you work: what you did, decisions,
  problems, numbers, and **AI usage** (tool, what for, what you accepted or changed, how
  you checked it). It is the raw material for the IEEE report.
- **Rubric:** the professor grades with `docs/rubric-checklist.md`. Look at the rows of
  your component before you start.

## 2. Files and owners

| File | Owner | Status on 1 Dec |
|---|---|---|
| `src/doctor_ml/knowledge_base/facts.json` and `rules/*.json` | Rules: Alex (overfitting), Bernie (misleading metrics), Joel (data leakage); written from the approved design | being written by an AI tool |
| `src/doctor_ml/loader.py` | Alex (drafted by the AI tool at Alex's request) | in progress |
| `src/doctor_ml/engine.py` | Alex | to do |
| `src/doctor_ml/computed.py` + `tests/test_computed.py` | **Bernie** | to do |
| `src/doctor_ml/cli.py` + `tests/test_cli.py` | **Joel** | to do |
| `evaluation/run_evaluation.py` + `tests/test_evaluation.py` | **Bernie** | to do |
| `evaluation/patients/overfitting.json` | **Bernie** (cross matrix) | to do |
| `evaluation/patients/misleading_metrics.json` | **Joel** (cross matrix) | to do |
| `evaluation/patients/data_leakage.json` | Alex (cross matrix) | to do |
| `docs/journal/2026-12-01-<name>-final-sprint.md` | each member | to do |

Interfaces you can rely on (do not wait for them, use the fake versions described below):

- `loader.load_facts() -> list[dict]` and `loader.load_rules() -> list[dict]` (contract 1
  and 2). They stop with a `KnowledgeBaseError` and a clear message if a JSON file is wrong.
- `computed.compute_facts(facts: dict) -> dict` (Bernie, section 4).
- `engine.infer(rules, facts, chaining=True, use_cf=True) -> dict` (contract 3): returns
  `{"conclusions": {name: {"cf": float, "rules": [ids]}}, "trace": [...]}`.

## 3. Joel: the terminal program (`cli.py`)

Goal: a user who has never seen Doctor ML can answer the questions and understand the
result without help (rubric: "intuitive without explanation"; "gracefully handles
invalid, incomplete or conflicting inputs").

1. **Load the questions** with `loader.load_facts()`; ask only the facts with
   `"kind": "input"`, in file order, showing their `question`.
2. **Read and validate each answer** (one small function per type, so they are easy to
   test):
   - `number`: accept `0.85` (also `0,85`); reject text and values outside `min`/`max`
     and ask again, saying what is allowed.
   - `choice`: show a numbered menu of `choices`; accept the number or the exact text.
   - `boolean`: accept `y`/`yes`/`n`/`no`.
   - Every question accepts `?` or an empty answer = "I don't know": the fact is simply
     left out of `facts` (the engine then does not use the rules that need it).
   - Optional extra: for booleans, "probably" = `cf` 0.6 (contract 3 allows less certain
     answers); otherwise every answer has `cf` 1.0.
3. **Build** `facts = {name: {"value": ..., "cf": ...}}`, then
   `facts = computed.compute_facts(facts)`.
4. **Check conflicting answers** before inferring, and warn (do not crash):
   - `test_score` much higher than `train_score` (e.g. more than 0.05 higher): unusual;
   - `reported_score_origin == "training_data"` but `train_score != test_score`.
   Write each check as a small function with a test.
5. **Infer.** Until `engine.infer` exists, use the fake result of contract 3 (copy the
   JSON example "Output" into a constant `FAKE_RESULT`). Replace it with
   `engine.infer(loader.load_rules(), facts)` when Alex pushes the engine.
6. **Show the result:**
   - only conclusions whose fact has `"kind": "diagnosis"`, sorted by `cf` (highest first);
   - for each: `title`, confidence as a number and in words (≥ 0.8 "high", ≥ 0.5
     "moderate", otherwise "low — worth checking"), the `fix`, and the source of each
     rule that concluded it (`source.citation` + `source.link` of those rule ids);
   - if there is no diagnosis: say that no problem was found **with the information
     given**, and list the questions answered "I don't know";
   - then offer "how did you conclude this?": print the `trace` steps of that diagnosis
     in plain words (rule `description`, facts used, `premise_cf × rule_cf = new_cf`, and
     the combination if there was a previous value).
7. **Never show a Python traceback:** catch `KeyboardInterrupt` / `EOFError` (exit with
   a short goodbye) and `KnowledgeBaseError` (print its message).
8. **Tests** (`tests/test_cli.py`): the validation functions, the conflict checks and the
   formatting of a result, with fake inputs (pytest `monkeypatch` for `input`).
9. **Patients for misleading metrics** (section 5).
10. **Journal**.

## 4. Bernie: computed facts and the evaluation

0. **Windows check** (if not done): `git pull`, `uv sync`, `uv run doctor-ml`,
   `uv run pytest`. Report any error in the chat.
1. **`computed.py`**, function `compute_facts(facts)`:
   - returns a **new** dict with the input facts plus:
     - `train_test_gap = train_score - test_score`, if both are known;
     - `accuracy_over_baseline = test_score - majority_class_ratio`, if both are known;
   - the `cf` of a computed fact is the **minimum** of the `cf` of the facts it uses;
   - a computed fact whose inputs are unknown is left out;
   - **round the result to 6 decimals** (`round(x, 6)`): in floating point,
     `0.90 - 0.80` is `0.09999999999999998`, which would wrongly fail the `>= 0.10`
     threshold of OVF-01 (same for `accuracy_over_baseline` and MET-05). Add a test
     for exactly this case.
   - Tests in `tests/test_computed.py`: both known, one unknown, the minimum CF.
2. **Decision record before running anything**:
   `docs/decisions/2026-12-0X-evaluation-protocol.md` (agree it with Alex):
   - from which `cf` a diagnosis **counts** as detected (proposal: **0.5**, so the weak
     warnings LEAK-03 at 0.4 and LEAK-06 at 0.3 do not count as false alarms);
   - the success thresholds of **Q1** (proposal: ≥ 80% detected) and **Q2** (proposal:
     ≤ 10% false alarms), with the reason; they cannot be changed after seeing results.
3. **`evaluation/run_evaluation.py`**:
   - loads every `evaluation/patients/*.json` (format in section 5);
   - for each patient builds `facts = {name: {"value": v, "cf": 1.0}}`, applies
     `compute_facts`, and calls `infer(rules, facts, chaining=..., use_cf=...)`;
   - a diagnosis is **detected** if its `cf` ≥ the threshold of the decision record
     (with `use_cf=False` every fired diagnosis has `cf` 1.0);
   - **Q1** = detected expected diagnoses / all expected diagnoses (sick patients);
   - **Q2** = healthy patients with at least one detected diagnosis / healthy patients;
   - also report **unexpected** diagnoses on sick patients;
   - **Q3**: run the three numbers for four configurations: full engine; `use_cf=False`;
     `chaining=False`; both off (plain checklist);
   - print a table and write it to `evaluation/results.md`, with the date.
   - Write the core as a function that receives the infer function as a parameter
     (`evaluate(patients, rules, infer_fn)`), so it can be tested now with a fake
     `infer_fn` (`tests/test_evaluation.py`), before the engine exists.
4. **Patients for overfitting** (section 5).
5. **Journal**.

## 5. Test patients (cross matrix: nobody tests their own family)

One JSON list per family in `evaluation/patients/`:

```json
[
  {
    "id": "OVF-P01",
    "designed_by": "Bernie",
    "description": "Deep tree: train accuracy 1.0, test 0.78, 5,000 samples.",
    "facts": {"train_score": 1.0, "test_score": 0.78, "n_samples": 5000,
              "reported_score_origin": "held_out_test", "main_metric": "accuracy",
              "majority_class_ratio": 0.55},
    "expected_diagnoses": ["overfitting"]
  }
]
```

- `facts`: **input facts only**, with plain values (no `cf`), names exactly as in
  `facts.json` / `docs/knowledge-base-design.md` section 3.
- `expected_diagnoses`: the diagnoses that **should** be detected; `[]` = a healthy model.
- Per file: **at least 10 patients**: every diagnosis of the family at least once,
  **at least 3 healthy** patients (realistic good models, which must get no diagnosis
  from any family), and **2 edge cases** just on each side of a threshold (e.g. gap 0.10
  and 0.09).
- Write them as **realistic situations** a student could bring, from the descriptions
  of the pitfalls (`docs/knowledge-base-design.md` and the research files), **not** by
  copying the rules' `examples`. Patients are only valid if written before seeing the
  evaluation results; do not edit them afterwards to make the system look better.
- File owners: `overfitting.json` Bernie, `misleading_metrics.json` Joel,
  `data_leakage.json` Alex.

## 6. Alex (for reference)

`engine.py` (forward chaining with CFs, contract 3, with `chaining` and `use_cf`), the
generic rule test (`tests/test_rules.py`: every `fires` / `does_not_fire` example),
patients for data leakage, and integration. The AI tool writes `loader.py` and, at the
end, the IEEE report.

## 7. When is the code done?

`uv run doctor-ml` runs a full consultation with the real engine and knowledge base;
`uv run pytest` passes on macOS and Windows; `evaluation/results.md` has the Q1-Q3 table.
