"""Evaluate hand-written patients in four engine modes (owner: Bernie).

Run from the repository root: uv run python -m evaluation.run_evaluation
The real engine and patient files must exist; tests inject a simulated engine.
"""

import argparse
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import inspect
import json
import math
from pathlib import Path
import subprocess
import sys

from doctor_ml.computed import compute_facts
from doctor_ml.engine import infer
from doctor_ml.loader import KnowledgeBaseError, load_facts, load_rules
from evaluation.protocol import (
    DEFAULT_PROTOCOL_PATH, assess_targets, detected_diagnoses, load_protocol,
    validate_protocol,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PATIENTS = Path(__file__).with_name("patients")
DEFAULT_OUTPUT = Path(__file__).with_name("results.md")
MODES = [
    ("full", True, True),
    ("without_cf", True, False),
    ("without_chaining", False, True),
    ("checklist", False, False),
]


def validate_patients(patients: list[dict], fact_definitions: list[dict]) -> None:
    """Reject invalid cases before any engine call; an empty expected list means healthy."""
    if not isinstance(patients, list) or not patients:
        raise ValueError("Patients must be a non-empty JSON list.")
    facts_by_name = {fact["name"]: fact for fact in fact_definitions}
    diagnosis_names = {fact["name"] for fact in fact_definitions if fact["kind"] == "diagnosis"}
    seen = set()
    for patient in patients:
        if not isinstance(patient, dict):
            raise ValueError("Each patient must be an object.")
        for field in ("id", "description", "designed_by"):
            if not isinstance(patient.get(field), str) or not patient[field].strip():
                raise ValueError(f"Each patient needs a non-empty {field}.")
        patient_id = patient["id"]
        if patient_id in seen:
            raise ValueError(f"Duplicate patient id: {patient_id}.")
        seen.add(patient_id)
        if not isinstance(patient.get("facts"), dict):
            raise ValueError(f"{patient_id}: facts must be an object.")
        expected = patient.get("expected_diagnoses")
        if not isinstance(expected, list) or any(not isinstance(name, str) for name in expected):
            raise ValueError(f"{patient_id}: expected_diagnoses must be a list of names.")
        if len(set(expected)) != len(expected) or not set(expected) <= diagnosis_names:
            raise ValueError(f"{patient_id}: expected diagnoses must be unique declared diagnoses.")
        for name, value in patient["facts"].items():
            fact = facts_by_name.get(name)
            if fact is None or fact["kind"] != "input":
                raise ValueError(f"{patient_id}: {name} is not a declared input fact.")
            if fact["type"] == "number":
                valid = type(value) in (int, float) and math.isfinite(value)
                if valid:
                    valid = fact.get("min", -math.inf) <= value <= fact.get("max", math.inf)
                if valid and name == "n_samples":
                    valid = value == int(value)
            elif fact["type"] == "boolean":
                valid = type(value) is bool
            else:
                valid = isinstance(value, str) and value in fact["choices"]
            if not valid:
                raise ValueError(f"{patient_id}: invalid value for {name}: {value!r}.")


def load_patients(directory: str | Path, fact_definitions: list[dict]) -> list[dict]:
    """Read all JSON lists in filename order, checking duplicate IDs across files."""
    paths = sorted(Path(directory).glob("*.json"))
    if not paths:
        raise ValueError(f"No patient JSON files found in {directory}. Create the patients first.")
    patients = []
    for path in paths:
        try:
            entries = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as error:
            raise ValueError(f"Cannot read patients from {path}: {error}") from error
        if not isinstance(entries, list):
            raise ValueError(f"{path}: expected a JSON list.")
        patients.extend(entries)
    validate_patients(patients, fact_definitions)
    return patients


def evaluate(patients, rules, infer_fn, *, protocol=None, fact_definitions=None,
             chaining=True, use_cf=True) -> dict:
    """Evaluate one mode. Inject infer_fn so tests need no working real engine.

    Each expected diagnosis counts once per patient for Q1. For Q2, any number of
    counted diagnoses on one healthy patient contributes one false-alarm patient.
    """
    protocol = load_protocol() if protocol is None else protocol
    fact_definitions = load_facts() if fact_definitions is None else fact_definitions
    validate_protocol(protocol)
    validate_patients(patients, fact_definitions)
    try:
        inspect.signature(infer_fn).bind([], {}, chaining=chaining, use_cf=use_cf)
    except TypeError as error:
        raise ValueError("Engine must accept chaining and use_cf as defined in contract 3.") from error
    diagnosis_names = {fact["name"] for fact in fact_definitions if fact["kind"] == "diagnosis"}
    conclusion_names = {
        fact["name"] for fact in fact_definitions if fact["kind"] in ("intermediate", "diagnosis")
    }
    rows = []
    detected_expected = total_expected = false_alarm_patients = total_healthy = 0
    unexpected_sick = 0
    for patient in patients:
        inputs = {name: {"value": value, "cf": 1.0} for name, value in patient["facts"].items()}
        facts = compute_facts(inputs)
        # Isolate each call so an engine cannot change later patients or ablation runs.
        result = infer_fn(deepcopy(rules), facts, chaining=chaining, use_cf=use_cf)
        if not isinstance(result, dict) or not isinstance(result.get("conclusions"), dict):
            raise ValueError(f"{patient['id']}: engine must return a conclusions object.")
        conclusions = result["conclusions"]
        for name, conclusion in conclusions.items():
            if name not in conclusion_names or not isinstance(conclusion, dict):
                raise ValueError(f"{patient['id']}: invalid engine conclusion {name}.")
            cf = conclusion.get("cf")
            if type(cf) not in (int, float) or not math.isfinite(cf) or not 0 <= cf <= 1:
                raise ValueError(f"{patient['id']}: invalid conclusion CF for {name}.")
            if not use_cf and cf != 1.0:
                raise ValueError("Engine returned CF other than 1.0 with use_cf=False.")
        detected = detected_diagnoses(conclusions, diagnosis_names, protocol)
        expected = set(patient["expected_diagnoses"])
        matched = expected & detected
        unexpected = detected - expected
        total_expected += len(expected)
        detected_expected += len(matched)
        if expected:
            unexpected_sick += len(unexpected)
        else:
            total_healthy += 1
            false_alarm_patients += bool(detected)
        rows.append({
            "id": patient["id"], "healthy": not expected,
            "expected": sorted(expected), "detected": sorted(detected),
            "matched": sorted(matched), "missed": sorted(expected - detected),
            "unexpected": sorted(unexpected), "conclusions": deepcopy(conclusions),
        })
    summary = assess_targets(
        detected_expected=detected_expected, total_expected=total_expected,
        false_alarm_patients=false_alarm_patients, total_healthy=total_healthy, protocol=protocol,
    )
    summary.update({
        "chaining": chaining, "use_cf": use_cf,
        "unexpected_diagnoses_on_sick_patients": unexpected_sick, "patients": rows,
    })
    return summary


def fingerprint(value) -> str:
    """Identify the exact parsed input data, independent of JSON whitespace."""
    encoded = json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def git_state() -> dict:
    """Record provenance when Git is available; exported projects can still run."""
    try:
        revision = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=PROJECT_ROOT, check=True,
            capture_output=True, text=True,
        ).stdout.strip()
        status = subprocess.run(
            ["git", "status", "--porcelain"], cwd=PROJECT_ROOT, check=True,
            capture_output=True, text=True,
        ).stdout
        return {"revision": revision, "working_tree_dirty": bool(status.strip())}
    except (OSError, subprocess.CalledProcessError):
        return {"revision": None, "working_tree_dirty": None}


def run_modes(patients, rules, infer_fn, *, protocol=None, fact_definitions=None) -> dict:
    """Run all four configurations with the same inputs and retain a reproducible snapshot."""
    inputs = deepcopy({
        "patients": patients, "rules": rules,
        "protocol": load_protocol() if protocol is None else protocol,
        "fact_definitions": load_facts() if fact_definitions is None else fact_definitions,
    })
    runs = {}
    for name, chaining, use_cf in MODES:
        runs[name] = evaluate(
            inputs["patients"], inputs["rules"], infer_fn, protocol=inputs["protocol"],
            fact_definitions=inputs["fact_definitions"], chaining=chaining, use_cf=use_cf,
        )
    return {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "git": git_state(),
        "input_sha256": {name: fingerprint(value) for name, value in inputs.items()},
        "inputs": inputs, "runs": runs,
    }


def format_report(report: dict) -> str:
    """Render exact counts and display percentages; verdicts use unrounded rates."""
    protocol = report["inputs"]["protocol"]
    lines = [
        "# Doctor ML evaluation", "", f"Generated (UTC): {report['generated_at_utc']}",
        f"Protocol: {protocol['protocol_id']}",
        f"Code revision: {report['git']['revision'] or 'unavailable'}; "
        f"working tree dirty: {report['git']['working_tree_dirty']}", "",
        f"Detection CF >= {protocol['detection_cf_min']}; "
        f"Q1 target >= {protocol['q1_min_detection_rate']:.1%}; "
        f"Q2 target <= {protocol['q2_max_false_alarm_rate']:.1%}.", "",
        "Q1 counts expected diagnoses. Q2 counts healthy patients with any detected diagnosis.",
        "N/A means the denominator is zero. These are descriptive results on hand-written cases.", "",
        "| Mode | Q1 detected / expected | Q1 rate | Q1 target | Q2 alarm / healthy | Q2 rate | Q2 target | Unexpected diagnoses on sick patients |",
        "|---|---:|---:|---|---:|---:|---|---:|",
    ]
    for name, run in report["runs"].items():
        counts = run["counts"]
        q1 = "N/A" if run["q1_detection_rate"] is None else f"{run['q1_detection_rate']:.2%}"
        q2 = "N/A" if run["q2_false_alarm_rate"] is None else f"{run['q2_false_alarm_rate']:.2%}"
        verdicts = {None: "N/A", True: "met", False: "not met"}
        lines.append(
            f"| {name} | {counts['detected_expected']} / {counts['total_expected']} | {q1} | "
            f"{verdicts[run['q1_meets_target']]} | {counts['false_alarm_patients']} / "
            f"{counts['total_healthy']} | {q2} | {verdicts[run['q2_meets_target']]} | "
            f"{run['unexpected_diagnoses_on_sick_patients']} |"
        )
    lines += ["", "## Per-patient accounting", ""]
    for name, run in report["runs"].items():
        lines += [f"### {name}", ""]
        for patient in run["patients"]:
            lines.append(
                f"- {patient['id']}: matched={patient['matched']}; missed={patient['missed']}; "
                f"unexpected={patient['unexpected']}"
            )
        lines.append("")
    lines += [
        "The companion JSON preserves inputs, thresholds, hashes and per-patient conclusions,",
        "including warnings below the counting threshold. Missing input facts remain unknown.",
        "Check case coverage and labels before interpreting these metrics as a final benchmark.",
        "With use_cf=False, fired conclusions have CF 1.0 by contract, not measured certainty.", "",
    ]
    return "\n".join(lines)


def check_output_path(output: str | Path) -> Path:
    """Refuse occupied output paths before evaluating any patients."""
    output = Path(output)
    if output.suffix != ".md":
        raise ValueError("The output path must end in .md; a companion .json is also written.")
    snapshot = output.with_suffix(".json")
    if output.exists() or snapshot.exists():
        raise ValueError("Results already exist. Choose a new --output path to preserve the earlier run.")
    return output


def write_report(report: dict, output: str | Path) -> None:
    """Write new Markdown/JSON files only after all modes succeed; never overwrite a run."""
    output = check_output_path(output)
    snapshot = output.with_suffix(".json")
    markdown = format_report(report)
    serialized = json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8") as stream:
        stream.write(markdown)
    with snapshot.open("x", encoding="utf-8") as stream:
        stream.write(serialized)


def main(argv=None) -> int:
    """Run the real engine; a fake engine is available only through the testing API."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--patients", type=Path, default=DEFAULT_PATIENTS)
    parser.add_argument("--protocol", type=Path, default=DEFAULT_PROTOCOL_PATH)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args(argv)
    try:
        check_output_path(args.output)
        protocol = load_protocol(args.protocol)
        fact_definitions = load_facts()
        rules = load_rules()
        patients = load_patients(args.patients, fact_definitions)
        report = run_modes(patients, rules, infer, protocol=protocol, fact_definitions=fact_definitions)
        write_report(report, args.output)
    except (ValueError, KnowledgeBaseError, OSError, NotImplementedError) as error:
        print(f"Evaluation could not complete: {error}", file=sys.stderr)
        return 1
    print(format_report(report))
    print(f"Saved {args.output} and {args.output.with_suffix('.json')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
