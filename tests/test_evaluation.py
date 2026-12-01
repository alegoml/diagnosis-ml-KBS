"""Test the protocol and runner with synthetic cases, never benchmark outcomes."""

from copy import deepcopy
import json

import pytest

from evaluation.protocol import assess_targets, detected_diagnoses, load_protocol
from evaluation import run_evaluation as runner
from doctor_ml.loader import load_facts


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


def patient(patient_id="S1", expected=None, **facts):
    """Small artificial fixtures; these are not the team's independent patients."""
    return {
        "id": patient_id, "description": "Synthetic runner test.", "designed_by": "Test",
        "facts": facts, "expected_diagnoses": [] if expected is None else expected,
    }


def sample_patients():
    return [
        patient("S1", ["overfitting", "in_sample_evaluation"], n_samples=1000,
                train_score=0.90, test_score=0.80, majority_class_ratio=0.60),
        patient("S2", ["overfitting"], n_samples=1001),
        patient("H1", n_samples=1002), patient("H2", n_samples=1003),
    ]


def fake_infer(rules, facts, *, chaining=True, use_cf=True):
    outputs = {
        1000: {"overfitting": 0.6, "in_sample_evaluation": 0.4,
               "misleading_accuracy": 0.7, "large_generalization_gap": 1.0},
        1001: {},
        1002: {"overfitting": 0.5, "misleading_accuracy": 0.8},
        1003: {"possible_hidden_leakage": 0.3},
    }
    values = outputs[facts["n_samples"]["value"]].copy()
    if not chaining:
        values.pop("overfitting", None)
    return {"conclusions": {
        name: {"cf": cf if use_cf else 1.0, "rules": []} for name, cf in values.items()
    }, "trace": []}


def test_evaluate_counts_diagnoses_and_healthy_patients_separately():
    patients = sample_patients()
    original = deepcopy(patients)
    result = runner.evaluate(patients, [], fake_infer)
    assert result["counts"] == {
        "detected_expected": 1, "total_expected": 3,
        "false_alarm_patients": 1, "total_healthy": 2,
    }
    assert result["q1_detection_rate"] == 1 / 3
    assert result["q2_false_alarm_rate"] == 0.5
    assert result["unexpected_diagnoses_on_sick_patients"] == 1
    assert result["patients"][0]["missed"] == ["in_sample_evaluation"]
    assert result["patients"][0]["unexpected"] == ["misleading_accuracy"]
    assert result["patients"][3]["detected"] == []
    assert result["patients"][3]["conclusions"]["possible_hidden_leakage"]["cf"] == 0.3
    assert patients == original


def test_all_modes_receive_computed_facts_and_isolated_inputs(monkeypatch):
    monkeypatch.setattr(runner, "git_state", lambda: {"revision": "test", "working_tree_dirty": False})
    calls = []
    rules = [{"test_marker": "original"}]

    def inspecting_infer(received_rules, facts, *, chaining, use_cf):
        assert received_rules == rules
        calls.append((chaining, use_cf))
        if facts["n_samples"]["value"] == 1000:
            assert facts["train_test_gap"] == {"value": 0.1, "cf": 1.0}
            assert facts["accuracy_over_baseline"] == {"value": 0.2, "cf": 1.0}
        else:
            assert "train_test_gap" not in facts
        result = fake_infer(received_rules, facts, chaining=chaining, use_cf=use_cf)
        received_rules.clear()
        facts.clear()
        return result

    report = runner.run_modes(sample_patients(), rules, inspecting_infer)
    assert calls == [(True, True)] * 4 + [(True, False)] * 4 + [(False, True)] * 4 + [(False, False)] * 4
    assert report["runs"]["full"]["counts"]["detected_expected"] == 1
    assert report["runs"]["without_cf"]["counts"]["detected_expected"] == 2
    assert report["runs"]["without_chaining"]["counts"]["detected_expected"] == 0
    assert report["runs"]["checklist"]["counts"]["detected_expected"] == 1
    assert report["runs"]["without_cf"]["counts"]["false_alarm_patients"] == 2
    assert report["inputs"]["rules"] == rules
    assert report["input_sha256"]["patients"] == runner.fingerprint(sample_patients())
    assert report["generated_at_utc"].endswith("+00:00")


def test_custom_protocol_is_used_by_every_mode():
    protocol = {**load_protocol(), "protocol_id": "test-high-cf", "detection_cf_min": 0.8}
    report = runner.run_modes(sample_patients(), [], fake_infer, protocol=protocol)
    assert all(run["protocol"] == protocol for run in report["runs"].values())
    assert report["runs"]["full"]["counts"]["detected_expected"] == 0


def test_loading_reads_all_json_files_in_order_and_checks_duplicate_ids(tmp_path):
    cases = sample_patients()
    (tmp_path / "b.json").write_text(json.dumps(cases[2:]), encoding="utf-8")
    (tmp_path / "a.json").write_text(json.dumps(cases[:2]), encoding="utf-8")
    assert runner.load_patients(tmp_path, load_facts()) == cases
    (tmp_path / "c.json").write_text(json.dumps(cases[:1]), encoding="utf-8")
    with pytest.raises(ValueError, match="Duplicate patient"):
        runner.load_patients(tmp_path, load_facts())


@pytest.mark.parametrize("content", ["{broken", "{}", "[]"])
def test_bad_patient_files_fail_clearly(tmp_path, content):
    (tmp_path / "cases.json").write_text(content, encoding="utf-8")
    with pytest.raises(ValueError):
        runner.load_patients(tmp_path, load_facts())


@pytest.mark.parametrize("change", [
    {"id": " "}, {"designed_by": ""}, {"description": None}, {"facts": []},
    {"facts": {"typo": 1}}, {"facts": {"train_test_gap": 0.1}},
    {"facts": {"test_score": True}}, {"facts": {"test_score": 1.1}},
    {"facts": {"test_score": float("nan")}}, {"facts": {"test_score": "0.8"}},
    {"facts": {"test_set_reused": "false"}}, {"facts": {"main_metric": "bad"}},
    {"facts": {"n_samples": 1.5}}, {"facts": {"test_score": {"value": 0.8, "cf": 1}}},
    {"expected_diagnoses": ["large_generalization_gap"]},
    {"expected_diagnoses": ["overfitting", "overfitting"]},
])
def test_bad_patients_are_rejected_before_inference(change):
    case = {**patient(), **change}

    def must_not_run(*args, **kwargs):
        pytest.fail("Invalid inputs reached the engine")

    with pytest.raises(ValueError):
        runner.evaluate([case], [], must_not_run)


@pytest.mark.parametrize("conclusions", [
    {"typo": {"cf": 1}}, {"test_score": {"cf": 1}},
    {"overfitting": {"cf": float("nan")}}, {"overfitting": {}},
])
def test_invalid_engine_conclusions_are_not_silently_counted(conclusions):
    with pytest.raises(ValueError):
        runner.evaluate([patient()], [], lambda *args, **kwargs: {"conclusions": conclusions})


def test_engine_must_implement_the_ablation_contract():
    with pytest.raises(ValueError, match="chaining and use_cf"):
        runner.evaluate([patient()], [], lambda rules, facts: {"conclusions": {}})
    with pytest.raises(ValueError, match="use_cf=False"):
        runner.evaluate([patient()], [], lambda *args, **kwargs: {
            "conclusions": {"overfitting": {"cf": 0.6}}
        }, use_cf=False)


def test_report_preserves_snapshot_and_refuses_overwrite(tmp_path):
    report = runner.run_modes(sample_patients(), [], fake_infer)
    output = tmp_path / "results.md"
    runner.write_report(report, output)
    assert "1 / 3" in output.read_text(encoding="utf-8")
    assert "without_chaining" in output.read_text(encoding="utf-8")
    assert json.loads(output.with_suffix(".json").read_text(encoding="utf-8")) == report
    before = output.read_bytes()
    with pytest.raises(ValueError, match="already exist"):
        runner.write_report(report, output)
    assert output.read_bytes() == before


def test_report_shows_undefined_metrics_instead_of_success():
    report = runner.run_modes([patient("H", n_samples=1003)], [], fake_infer)
    assert report["runs"]["full"]["q1_detection_rate"] is None
    assert "N/A" in runner.format_report(report)
    assert report["runs"]["full"]["q2_meets_target"] is True


def test_cli_success_with_fake_engine_and_custom_paths(tmp_path, monkeypatch, capsys):
    patients_dir = tmp_path / "patients"
    patients_dir.mkdir()
    (patients_dir / "cases.json").write_text(json.dumps(sample_patients()), encoding="utf-8")
    protocol_path = write_protocol(tmp_path, protocol_id="test-cli", detection_cf_min=0.8)
    output = tmp_path / "reports" / "test.md"
    monkeypatch.setattr(runner, "infer", fake_infer)
    assert runner.main(["--patients", str(patients_dir), "--protocol", str(protocol_path),
                        "--output", str(output)]) == 0
    assert "test-cli" in capsys.readouterr().out
    snapshot = json.loads(output.with_suffix(".json").read_text(encoding="utf-8"))
    assert snapshot["inputs"]["protocol"]["detection_cf_min"] == 0.8


def test_cli_missing_patients_writes_no_results(tmp_path, capsys):
    output = tmp_path / "results.md"
    assert runner.main(["--patients", str(tmp_path / "missing"), "--output", str(output)]) == 1
    assert "No patient JSON files" in capsys.readouterr().err
    assert not output.exists()
    assert not output.with_suffix(".json").exists()


def test_cli_unfinished_engine_writes_no_partial_results(tmp_path, monkeypatch, capsys):
    (tmp_path / "cases.json").write_text(json.dumps(sample_patients()), encoding="utf-8")
    output = tmp_path / "results.md"

    def unfinished(rules, facts, *, chaining, use_cf):
        raise NotImplementedError("engine pending")

    monkeypatch.setattr(runner, "infer", unfinished)
    assert runner.main(["--patients", str(tmp_path), "--output", str(output)]) == 1
    assert "engine pending" in capsys.readouterr().err
    assert not output.exists()


def test_existing_json_result_is_protected_before_engine_runs(tmp_path, monkeypatch, capsys):
    output = tmp_path / "results.md"
    snapshot = output.with_suffix(".json")
    snapshot.write_text("preserve me", encoding="utf-8")
    monkeypatch.setattr(runner, "run_modes", lambda *a, **k: pytest.fail("Should not run"))
    assert runner.main(["--output", str(output)]) == 1
    assert "already exist" in capsys.readouterr().err
    assert snapshot.read_text(encoding="utf-8") == "preserve me"
