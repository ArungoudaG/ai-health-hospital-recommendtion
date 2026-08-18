"""
prediction_engine.py

Matches extracted symptoms against the knowledge base and ranks candidate
conditions by overlap.

HONESTY NOTE: This is a rule-based / keyword-overlap scorer, not a trained
classifier. The report's Figure 5 accuracy numbers (91% Random Forest, 82%
Decision Tree, 78% Naive Bayes) come from external published studies on
different datasets — they are not produced by this code and should not be
quoted as this system's own performance. If you plug in a real trained
model later (see train_model_stub.py), replace `predict()` below with a
call to that model's `.predict_proba()` and keep this file's output shape
the same so app.py doesn't need to change.
"""

from dataclasses import dataclass
from knowledge_base import CONDITIONS


@dataclass
class Prediction:
    condition: str
    matched_symptoms: set
    total_symptoms: int
    confidence: float  # 0.0 - 1.0, based on symptom overlap fraction
    severity: str
    precautions: list
    seek_care_if: str


def predict(user_symptoms: set) -> list[Prediction]:
    """
    Score each condition by what fraction of ITS defining symptoms the
    user reported, then rank descending by that fraction.

    Only conditions with at least one matching symptom are returned.
    """
    results = []
    for name, data in CONDITIONS.items():
        overlap = user_symptoms & data["symptoms"]
        if not overlap:
            continue
        confidence = len(overlap) / len(data["symptoms"])
        results.append(
            Prediction(
                condition=name,
                matched_symptoms=overlap,
                total_symptoms=len(data["symptoms"]),
                confidence=round(confidence, 2),
                severity=data["severity"],
                precautions=data["precautions"],
                seek_care_if=data["seek_care_if"],
            )
        )

    results.sort(key=lambda p: p.confidence, reverse=True)
    return results
