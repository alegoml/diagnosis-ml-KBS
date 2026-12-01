"""Load and apply the evaluation thresholds documented in the decision record.

Owner: Bernie. These thresholds do not change rule CFs or inference.
The evaluation runner will use these helpers when it is implemented.
"""

import json
import math
from pathlib import Path

DEFAULT_PROTOCOL_PATH = Path(__file__).with_name("protocol.json")
THRESHOLD_KEYS = {
    "detection_cf_min", "q1_min_detection_rate", "q2_max_false_alarm_rate"
}


def validate_protocol(protocol: dict) -> None:
    """Reject missing, misspelled or invalid settings instead of using defaults."""
    if not isinstance(protocol, dict):
        raise ValueError("Evaluation protocol must be a JSON object.")
    expected_keys = THRESHOLD_KEYS | {"protocol_id"}
    if set(protocol) != expected_keys:
        raise ValueError(f"Evaluation protocol must contain exactly {sorted(expected_keys)}.")
    if not isinstance(protocol["protocol_id"], str) or not protocol["protocol_id"].strip():
        raise ValueError("protocol_id must be a non-empty string.")
    for key in THRESHOLD_KEYS:
        value = protocol[key]
        if (
            type(value) not in (int, float)
            or not math.isfinite(value)
            or not 0 <= value <= 1
        ):
            raise ValueError(f"{key} must be a finite number between 0 and 1.")
    if protocol["detection_cf_min"] == 0:
        raise ValueError("detection_cf_min must be greater than zero.")


def load_protocol(path: str | Path = DEFAULT_PROTOCOL_PATH) -> dict:
    """Read a complete protocol from JSON; alternate files support separate runs."""
    path = Path(path)
    try:
        protocol = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise ValueError(f"Cannot read evaluation protocol {path}: {error}") from error
    validate_protocol(protocol)
    return protocol


def detected_diagnoses(conclusions: dict, diagnosis_names: set[str], protocol: dict) -> set[str]:
    """Count only diagnoses at or above the configured CF; ignore intermediate facts.

    The caller obtains diagnosis_names from facts whose kind is 'diagnosis'.
    Conclusions below the threshold remain available in the original engine output.
    """
    validate_protocol(protocol)
    detected = set()
    for name in diagnosis_names:
        if name not in conclusions:
            continue
        cf = conclusions[name]["cf"]
        if type(cf) not in (int, float) or not math.isfinite(cf) or not 0 <= cf <= 1:
            raise ValueError(f"Invalid conclusion CF for {name}.")
        if cf >= protocol["detection_cf_min"]:
            detected.add(name)
    return detected


def assess_targets(
    *,
    detected_expected: int,
    total_expected: int,
    false_alarm_patients: int,
    total_healthy: int,
    protocol: dict,
) -> dict:
    """Assess Q1 and Q2 from counts, retaining counts and the active configuration.

    Q1 counts expected diagnoses, not patients. Q2 counts healthy patients with at
    least one detected diagnosis, not individual alarms. A missing denominator gives
    an undefined rate and verdict (None), never an automatic pass. No rounding is
    applied before comparisons; display formatting belongs to the runner.
    """
    validate_protocol(protocol)
    counts = {
        "detected_expected": detected_expected,
        "total_expected": total_expected,
        "false_alarm_patients": false_alarm_patients,
        "total_healthy": total_healthy,
    }
    for name, value in counts.items():
        if type(value) is not int or value < 0:
            raise ValueError(f"{name} must be a non-negative integer.")
    if detected_expected > total_expected or false_alarm_patients > total_healthy:
        raise ValueError("A numerator cannot exceed its denominator.")

    q1 = detected_expected / total_expected if total_expected else None
    q2 = false_alarm_patients / total_healthy if total_healthy else None
    return {
        "protocol": protocol.copy(),
        "counts": counts,
        "q1_detection_rate": q1,
        "q1_meets_target": None if q1 is None else q1 >= protocol["q1_min_detection_rate"],
        "q2_false_alarm_rate": q2,
        "q2_meets_target": None if q2 is None else q2 <= protocol["q2_max_false_alarm_rate"],
    }
