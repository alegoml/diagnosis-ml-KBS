# Doctor ML

A rule-based expert system that checks how a machine-learning classifier was evaluated.
You answer 13 short questions; Doctor ML tells you which common pitfalls it sees
(overfitting, misleading metrics, data leakage), how sure it is, how to fix each one,
how it reached that conclusion and which paper or guide the rule comes from.

The expert system itself is not machine learning: it is a forward-chaining inference
engine with MYCIN-style certainty factors over 19 rules written in JSON.

Knowledge-Based Systems, La Salle Barcelona, 2026.
Alejandro Gómez, Bernat Vicens and Joel Alcaraz.

## Try the web app

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/), the Python
   package manager:
   - macOS or Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - Windows (PowerShell): `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`

2. Open a terminal **in this folder** and run:

   ```
   uv sync
   uv run streamlit run src/doctor_ml/web.py
   ```

   `uv sync` installs Python 3.12 or newer if needed, plus Streamlit and fpdf2 (it needs
   an internet connection the first time). Run the second command from this folder, so
   Streamlit reads `.streamlit/config.toml`.

3. Open <http://localhost:8501> in a browser. To stop the app, press Ctrl+C in the
   terminal.

### What to try (about 5 minutes)

- **Example patients.** On the start page, click one of the four examples, for example
  *A model with data leakage*. The report shows each problem with its confidence, the fix
  and the source. Open **How did I conclude this?** to see the rules that fired and the
  certainty calculation. The graph on the right highlights the same reasoning; click any
  point to read what it is.
- **A sound evaluation.** The example *A sound evaluation* gets no diagnosis: the system
  stays quiet when nothing is wrong.
- **Chaining.** In the leakage example, open **Your answers**, click **Change** next to
  the number of samples and type `200`. A new diagnosis appears (optimistic small-sample
  result, 0.70), reached through two intermediate facts from different families.
- **Uncertain answers.** Click **Start** and answer the questions yourself. Yes/no
  questions accept *Probably yes* and *Probably no* (certainty 0.6), and every question
  accepts *I don't know*. **Why am I asked this?** shows which rules use each answer.
- **The knowledge base.** **How Doctor ML decides** lists all 19 rules with their
  conditions, certainty factor and a verbatim quote from their source.
- **Download.** Every report can be downloaded as PDF or Markdown.

## Other commands

```
uv run doctor-ml       # the same consultation in the terminal
uv run pytest          # 292 automated tests
uv run python -m evaluation.run_evaluation --output new-run/results.md
```

The last command runs the evaluation again: 46 hand-written test patients in four modes
(full system, without certainty factors, without chaining, plain checklist). The run
reported in the paper is in `evaluation/results.md` and `evaluation/results.json`; the
script never overwrites an earlier run, so it needs a new `--output` path.

## Where things are

| Path | What it holds |
|---|---|
| `src/doctor_ml/knowledge_base/` | The knowledge: `facts.json` (34 facts) and `rules/` (19 rules in three files) |
| `src/doctor_ml/loader.py` | Reads the knowledge base and checks it before anything runs |
| `src/doctor_ml/computed.py` | The two computed facts (train-test gap, margin over the baseline) |
| `src/doctor_ml/engine.py` | Inference engine: forward chaining with certainty factors |
| `src/doctor_ml/cli.py` | Terminal program |
| `src/doctor_ml/web.py`, `graph.py`, `report_pdf.py`, `words.py` | Web app, knowledge graph, PDF report, plain-language wording |
| `evaluation/` | Test patients, evaluation protocol, runner and results |
| `tests/` | Automated tests |
