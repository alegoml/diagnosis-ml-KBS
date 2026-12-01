"""Test evaluation policy using artificial conclusions and counts, not patients."""

import json

import pytest

from evaluation.protocol import assess_targets, detected_diagnoses, load_protocol


def write_protocol(tmp_path, **changes):
    protocol = load_protocol()
    protocol.update(changes)
    path = tmp_path / "protocol.json"
    path.write_text(json.dumps(protocol), encoding="utf-8")
    return path


def test_default_protocol_is_independent_of_working_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert load_protocol() == {
        "protocol_id": "2026-12-01-primary-v1",
        "detection_cf_min": 0.5,
        "q1_min_detection_rate": 0.8,
        "q2_max_false_alarm_rate": 0.1,
    }


def test_alternate_file_changes_detection_and_targets(tmp_path):
    original = load_protocol()
    alternate = load_protocol(write_protocol(
        tmp_path, protocol_id="test-strict", detection_cf_min=0.8,
        q1_min_detection_rate=0.9, q2_max_false_alarm_rate=0.05,
    ))
    conclusions = {"example_diagnosis": {"cf": 0.6}}
    assert detected_diagnoses(conclusions, {"example_diagnosis"}, original) == {"example_diagnosis"}
    assert detected_diagnoses(conclusions, {"example_diagnosis"}, alternate) == set()
    counts = dict(detected_expected=8, total_expected=10, false_alarm_patients=1, total_healthy=10)
    standard = assess_targets(**counts, protocol=original)
    strict = assess_targets(**counts, protocol=alternate)
    assert standard["q1_meets_target"] is True
    assert standard["q2_meets_target"] is True
    assert strict["q1_meets_target"] is False
    assert strict["q2_meets_target"] is False
    assert strict["protocol"] == alternate
    assert load_protocol() == original


def test_detection_boundary_excludes_intermediate_facts_and_preserves_warnings():
    conclusions = {
        "at_boundary": {"cf": 0.5},
        "below_boundary": {"cf": 0.499999},
        "intermediate_fact": {"cf": 1.0},
    }
    names = {"at_boundary", "below_boundary", "absent_diagnosis"}
    assert detected_diagnoses(conclusions, names, load_protocol()) == {"at_boundary"}
    assert conclusions["below_boundary"] == {"cf": 0.499999}


@pytest.mark.parametrize("value", [True, "0.5", None, -0.1, 1.1, float("nan"), float("inf")])
@pytest.mark.parametrize("key", ["detection_cf_min", "q1_min_detection_rate", "q2_max_false_alarm_rate"])
def test_invalid_thresholds_are_rejected(tmp_path, key, value):
    with pytest.raises(ValueError, match=key):
        load_protocol(write_protocol(tmp_path, **{key: value}))


@pytest.mark.parametrize("changes", [
    {"detection_cf_min": 0}, {"protocol_id": " "}, {"detection_cf_typo": 0.4},
])
def test_invalid_protocol_fields_are_rejected(tmp_path, changes):
    with pytest.raises(ValueError):
        load_protocol(write_protocol(tmp_path, **changes))


@pytest.mark.parametrize("content", ["[]", "{}", "{broken json"])
def test_incomplete_or_broken_files_do_not_fall_back_to_defaults(tmp_path, content):
    path = tmp_path / "broken.json"
    path.write_text(content, encoding="utf-8")
    with pytest.raises(ValueError):
        load_protocol(path)


def test_missing_file_gives_a_clear_error(tmp_path):
    with pytest.raises(ValueError, match="Cannot read evaluation protocol"):
        load_protocol(tmp_path / "missing.json")


def test_empty_denominators_are_undefined_not_successful():
    result = assess_targets(
        detected_expected=0, total_expected=0, false_alarm_patients=0,
        total_healthy=0, protocol=load_protocol(),
    )
    for key in ("q1_detection_rate", "q1_meets_target", "q2_false_alarm_rate", "q2_meets_target"):
        assert result[key] is None


def test_rates_are_not_rounded_before_applying_targets():
    result = assess_targets(
        detected_expected=7999, total_expected=10000, false_alarm_patients=1001,
        total_healthy=10000, protocol=load_protocol(),
    )
    assert result["q1_detection_rate"] == 0.7999
    assert result["q2_false_alarm_rate"] == 0.1001
    assert result["q1_meets_target"] is False
    assert result["q2_meets_target"] is False


def test_small_healthy_sample_does_not_hide_a_false_alarm():
    result = assess_targets(
        detected_expected=4, total_expected=5, false_alarm_patients=1,
        total_healthy=3, protocol=load_protocol(),
    )
    assert result["q1_meets_target"] is True
    assert result["q2_false_alarm_rate"] == 1 / 3
    assert result["q2_meets_target"] is False


@pytest.mark.parametrize("changes", [
    {"total_expected": -1}, {"total_healthy": True}, {"detected_expected": 1.5},
    {"detected_expected": 11}, {"false_alarm_patients": 11},
])
def test_invalid_counts_are_rejected(changes):
    counts = dict(detected_expected=8, total_expected=10, false_alarm_patients=1, total_healthy=10)
    counts.update(changes)
    with pytest.raises(ValueError):
        assess_targets(**counts, protocol=load_protocol())
