# Doctor ML

A rule-based expert system that diagnoses common pitfalls in machine-learning models
(overfitting, misleading metrics, data leakage). It explains what is wrong, how
confident it is, how to fix it, why it thinks so and where that knowledge comes from.
The expert system itself is not machine learning.

Course project for Knowledge-Based Systems, La Salle Barcelona. Plan and roles:
`docs/plan.md`. Data formats: `docs/contracts.md`. Documentation map: `docs/README.md`.

## Run it

Install [uv](https://docs.astral.sh/uv/) first (`docs/guides/setup.md`). Then, from the
repository folder:

```
uv sync                                     # create .venv and install everything
uv run doctor-ml                            # start the terminal program
uv run streamlit run src/doctor_ml/web.py   # start the web page (http://localhost:8501)
uv run pytest                               # run the tests
```

`uv sync` downloads Streamlit and its dependencies the first time, so run it once with
an internet connection before a demo.

## Where things go

| File | What goes there | Owner |
|---|---|---|
| `src/doctor_ml/knowledge_base/facts.json` | Fact vocabulary (contract 1) | Bernie |
| `src/doctor_ml/knowledge_base/rules/overfitting.json` | Overfitting rules (contract 2) | Alex |
| `src/doctor_ml/knowledge_base/rules/misleading_metrics.json` | Misleading-metrics rules (contract 2) | Bernie |
| `src/doctor_ml/knowledge_base/rules/data_leakage.json` | Data-leakage rules (contract 2) | Joel |
| `src/doctor_ml/loader.py` | Reads and checks facts and rules (contract 2, "What the loader checks") | Alex |
| `src/doctor_ml/computed.py` | Computed facts, e.g. `train_test_gap` (contract 1) | Alex, Bernie |
| `src/doctor_ml/engine.py` | Inference engine: forward chaining with certainty factors (contract 3) | Alex |
| `src/doctor_ml/cli.py` | Terminal program: questions, diagnosis, CF, fix, source, trace | Joel |
| `tests/` | Tests, run with `uv run pytest` | Everyone |
