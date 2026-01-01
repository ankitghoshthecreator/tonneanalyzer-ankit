import os
import joblib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "artifacts", "formal_model.joblib")


def main():
    model = joblib.load(MODEL_PATH)

    tests = [
        "Please review the attached document.",
        "Hey, can you check this out?",
        "I kindly request your feedback.",
        "yeah this looks cool"
    ]

    for t in tests:
        pred = model.predict(t)
        label = "Formal" if pred == 1 else "Informal"
        print(f"{label} → {t}")


if __name__ == "__main__":
    main()
