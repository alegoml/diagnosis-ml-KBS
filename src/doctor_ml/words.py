"""Plain-English words for facts, answers and rules, shared by the web page and the graph.

Owner: Joel (written by the AI tool at Alex's request, 2026-12-02).
Only presentation: the names and values come from facts.json and the rules files.
"""

# Readable names of the choices in facts.json. Only the text shown changes; the value
# sent to the engine is still the choice itself.
CHOICE_LABELS = {
    "held_out_test": "A held-out test set",
    "training_data": "The training data itself",
    "best_cv_score_of_search": "The best score of a hyperparameter search "
                               "(for example GridSearchCV.best_score_)",
    "nested_cv": "Nested cross-validation",
    "plain_cv": "Cross-validation, not nested",
    "accuracy": "Accuracy",
    "balanced_accuracy": "Balanced accuracy",
    "f1": "F1 score",
    "roc_auc": "ROC-AUC",
    "pr_auc": "PR-AUC",
    "mcc": "Matthews correlation coefficient (MCC)",
    "other": "Another metric",
}

OPERATOR_WORDS = {"==": "is", "!=": "is not", "<": "is below", "<=": "is at most",
                  ">": "is above", ">=": "is at least"}

EVIDENCE_WORDS = {"A": "A, shown with data", "B": "B, consensus or official documentation",
                  "C": "C, one author's reasoning"}
SPECIFICITY_WORDS = {"specific": "a specific symptom",
                     "other_causes": "a symptom with other possible causes",
                     "weak_hint": "a weak hint"}


def fact_label(fact: dict) -> str:
    """A readable name for a fact: its title if it has one, else its name in words."""
    return fact.get("title") or fact["name"].replace("_", " ").capitalize()


def value_label(value) -> str:
    """Show a fact value in words: yes or no, the label of a choice, or the number."""
    if isinstance(value, bool):
        return "yes" if value else "no"
    return CHOICE_LABELS.get(value, str(value))


def condition_in_words(condition: dict, facts_by_name: dict) -> str:
    """For example: "Train test gap is at least 0.1"."""
    fact = facts_by_name[condition["fact"]]
    return (f"{fact_label(fact)} {OPERATOR_WORDS[condition['op']]} "
            f"{value_label(condition['value'])}")


def certainty_in_words(rule: dict) -> str:
    """For example: "0.90: evidence A, shown with data, a specific symptom"."""
    basis = rule["cf_basis"]
    if basis["evidence"] == "definition":
        return f"{rule['cf']:.2f}: true by definition of the threshold"
    return (f"{rule['cf']:.2f}: evidence {EVIDENCE_WORDS[basis['evidence']]}, "
            f"{SPECIFICITY_WORDS[basis['specificity']]}")
