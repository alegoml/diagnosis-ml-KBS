"""Validate the authored case set and its planned coverage without running inference.

These checks do not prove that the expected labels are scientifically correct.
"""

import json
from pathlib import Path

import pytest

from doctor_ml.loader import load_facts
from evaluation.run_evaluation import validate_patients

PATIENT_PATH = Path(__file__).resolve().parents[1] / "evaluation" / "patients" / "overfitting.json"
OVERFITTING_DIAGNOSES = {
    "overfitting", "in_sample_evaluation", "optimistic_model_selection",
    "test_set_overfitting", "optimistic_small_sample_result",
}


def read_patients():
    return json.loads(PATIENT_PATH.read_text(encoding="utf-8"))


def test_overfitting_cases_have_valid_inputs_and_review_metadata():
    patients = read_patients()
    validate_patients(patients, load_facts())
    for patient in patients:
        assert patient["designed_by"] == "Bernie"
        assert patient["review_status"] in {"pending", "reviewed"}
        assert patient["label_rationale"].strip()
        assert patient["case_group"].strip()


def test_overfitting_set_covers_the_planned_diagnoses_and_controls():
    patients = read_patients()
    assert len(patients) >= 10
    healthy = [patient for patient in patients if not patient["expected_diagnoses"]]
    assert len(healthy) >= 3
    expected = {name for patient in patients for name in patient["expected_diagnoses"]}
    assert OVERFITTING_DIAGNOSES <= expected
    assert any(len(patient["expected_diagnoses"]) > 1 for patient in patients)
    assert any(patient["case_group"] == "healthy_high_score" for patient in healthy)


def test_healthy_controls_do_not_hide_missing_inputs():
    input_names = {fact["name"] for fact in load_facts() if fact["kind"] == "input"}
    for patient in read_patients():
        if not patient["expected_diagnoses"]:
            assert set(patient["facts"]) == input_names


@pytest.mark.parametrize("positive_id, negative_id, changed_fact, positive_value, negative_value, diagnosis", [
    ("OVF-P09", "OVF-P10", "test_score", 0.80, 0.81, "overfitting"),
    ("OVF-P11", "OVF-P12", "n_samples", 299, 300, "optimistic_small_sample_result"),
    ("OVF-P11", "OVF-P13", "test_score", 0.95, 0.949, "optimistic_small_sample_result"),
])
def test_boundary_controls_differ_only_in_the_planned_input(
    positive_id, negative_id, changed_fact, positive_value, negative_value, diagnosis
):
    cases = {patient["id"]: patient for patient in read_patients()}
    positive, negative = cases[positive_id], cases[negative_id]
    assert positive["facts"][changed_fact] == positive_value
    assert negative["facts"] == {**positive["facts"], changed_fact: negative_value}
    assert diagnosis in positive["expected_diagnoses"]
    assert negative["expected_diagnoses"] == []
