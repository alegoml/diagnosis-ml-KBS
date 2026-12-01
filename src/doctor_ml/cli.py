"""Terminal program: the user interface of Doctor ML.

Owner: Joel.
What it will do: ask the questions of the "input" facts in facts.json, build the facts
dict, add the computed facts (computed.py), call the engine (engine.py) and print each
diagnosis with its certainty (CF), fix and source, plus the trace ("how did you
conclude that?").

Joel can start before the engine exists: use the example in docs/contracts.md,
contract 3, "Output", as a fake engine result.

`uv run doctor-ml` runs main() (see [project.scripts] in pyproject.toml).
"""


def main() -> None:
    """Entry point of the terminal program. Placeholder until the team writes it."""
    print("Doctor ML: terminal program not implemented yet.")

