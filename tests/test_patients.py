"""Validate the authored case set and its planned coverage without running inference.

These checks do not prove that the expected labels are scientifically correct.
"""

import json
from pathlib import Path

import pytest

from doctor_ml.loader import load_facts
from evaluation.run_evaluation import load_patients, validate_patients

PATIENT_DIRECTORY = Path(__file__).resolve().parents[1] / "evaluation" / "patients"
PATIENT_FILES = ["overfitting.json", "data_leakage.json", "misleading_metrics.json"]
OVERFITTING_DIAGNOSES = {
    "overfitting", "in_sample_evaluation", "optimistic_model_selection",
    "test_set_overfitting", "optimistic_small_sample_result",
}


def read_patients(filename="overfitting.json"):
    return json.loads((PATIENT_DIRECTORY / filename).read_text(encoding="utf-8"))


@pytest.mark.parametrize("filename", PATIENT_FILES)
def test_cases_have_valid_inputs_and_review_metadata(filename):
    patients = read_patients(filename)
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


@pytest.mark.parametrize("filename", PATIENT_FILES)
def test_healthy_controls_do_not_hide_missing_inputs(filename):
    input_names = {fact["name"] for fact in load_facts() if fact["kind"] == "input"}
    for patient in read_patients(filename):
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


@pytest.mark.parametrize("filename, planned_owner, diagnoses", [
    ("data_leakage.json", "Alex", {
        "feature_selection_leakage", "subject_leakage", "preprocessing_leakage",
        "oversampling_leakage", "possible_hidden_leakage",
    }),
    ("misleading_metrics.json", "Joel", {
        "misleading_accuracy", "misleading_f1", "roc_auc_hides_false_positives",
        "no_better_than_baseline", "misleading_cross_dataset_comparison",
    }),
])
def test_delegated_sets_cover_family_and_record_actual_provenance(filename, planned_owner, diagnoses):
    patients = read_patients(filename)
    assert len(patients) >= 10
    assert sum(not patient["expected_diagnoses"] for patient in patients) >= 3
    assert diagnoses <= {name for patient in patients for name in patient["expected_diagnoses"]}
    assert any(len(patient["expected_diagnoses"]) > 1 for patient in patients)
    for patient in patients:
        assert patient["planned_owner"] == planned_owner
        assert patient["generation_tool"] == "Codex"


@pytest.mark.parametrize("filename, positive_id, negative_id, changed_fact, positive_value, negative_value", [
    ("data_leakage.json", "LEAK-P09", "LEAK-P10", "test_score", 0.95, 0.949),
    ("misleading_metrics.json", "MET-P09", "MET-P10", "majority_class_ratio", 0.80, 0.79),
    ("misleading_metrics.json", "MET-P12", "MET-P11", "test_score", 0.649, 0.65),
])
def test_new_boundary_pairs_isolate_one_input(
    filename, positive_id, negative_id, changed_fact, positive_value, negative_value
):
    cases = {patient["id"]: patient for patient in read_patients(filename)}
    positive, negative = cases[positive_id], cases[negative_id]
    assert positive["facts"][changed_fact] == positive_value
    assert negative["facts"] == {**positive["facts"], changed_fact: negative_value}
    assert positive["expected_diagnoses"]
    assert negative["expected_diagnoses"] == []


@pytest.mark.parametrize("problem_id, control_id, changed_fact", [
    ("LEAK-P01", "LEAK-P12", "feature_selection_before_split"),
    ("LEAK-P02", "LEAK-P07", "repeated_entities_split_randomly"),
    ("LEAK-P03", "LEAK-P08", "preprocessing_before_split"),
    ("LEAK-P04", "LEAK-P13", "resampling_before_split"),
])
def test_leakage_practice_controls_isolate_the_practice(problem_id, control_id, changed_fact):
    cases = {patient["id"]: patient for patient in read_patients("data_leakage.json")}
    problem, control = cases[problem_id], cases[control_id]
    assert problem["facts"][changed_fact] is True
    assert control["facts"] == {**problem["facts"], changed_fact: False}
    assert control["expected_diagnoses"] == []


def test_all_family_files_load_together_without_duplicate_ids():
    patients = load_patients(PATIENT_DIRECTORY, load_facts())
    assert len(patients) == sum(len(read_patients(filename)) for filename in PATIENT_FILES)
