import os
import joblib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "artifacts", "authoritative_model.joblib")


def main():
    model = joblib.load(MODEL_PATH)

    tests = [
        "You must follow this directive immediately.",
        "Let's discuss this together and decide.",
        "This is a mandatory requirement.",
        "We should align as a team on this."
    ]

    for t in tests:
        pred = model.predict(t)
        label = "Authoritative" if pred == 1 else "Collaborative"
        print(f"{label} → {t}")


if __name__ == "__main__":
    main()
