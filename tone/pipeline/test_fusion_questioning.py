import os
import joblib
from fusion.fused_classifier import FusedClassifier
from rules.questioning_rules import questioning_rule

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "artifacts", "questioning_model.joblib")


def main():
    model = joblib.load(MODEL_PATH)

    fused = FusedClassifier(
        model=model,
        rule_fn=questioning_rule,
        alpha=0.8,
        threshold=0.5
    )

    tests = [
        "How does this system work?",
        "Can you explain the process?",
        "This document explains the system architecture.",
        "The paper describes the methodology."
    ]

    for t in tests:
        pred = fused.predict(t)
        label = "Questioning" if pred == 1 else "Declarative"
        print(f"{label} → {t}")


if __name__ == "__main__":
    main()
