import os
import joblib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "artifacts", "narrative_model.joblib")


def main():
    model = joblib.load(MODEL_PATH)

    tests = [
        "First we discussed the plan, then we executed it.",
        "This document explains the system architecture.",
        "After the meeting ended, we went home.",
        "The report describes the methodology used."
    ]

    for t in tests:
        pred = model.predict(t)
        label = "Narrative" if pred == 1 else "Explanatory"
        print(f"{label} → {t}")


if __name__ == "__main__":
    main()
