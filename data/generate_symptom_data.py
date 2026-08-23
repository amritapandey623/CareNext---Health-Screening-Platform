"""
Generates a synthetic symptom -> disease dataset so the symptom-checker
model can be trained immediately without needing an external download.
Swap this out for a real dataset (e.g. Kaggle "Disease Symptom Prediction")
later by producing a CSV with the same column structure.
"""
import os
import numpy as np
import pandas as pd

np.random.seed(42)

SYMPTOMS = [
    "fever", "cough", "fatigue", "headache", "sore_throat",
    "shortness_of_breath", "body_ache", "nausea", "rash", "chills",
]

# Base symptom pattern (1 = typically present) per disease
DISEASE_PATTERNS = {
    "Flu": [1, 1, 1, 1, 1, 0, 1, 0, 0, 1],
    "Common Cold": [0, 1, 1, 1, 1, 0, 0, 0, 0, 0],
    "COVID-19": [1, 1, 1, 0, 0, 1, 1, 0, 0, 1],
    "Migraine": [0, 0, 1, 1, 0, 0, 0, 1, 0, 0],
    "Food Poisoning": [1, 0, 1, 0, 0, 0, 1, 1, 0, 0],
    "Allergic Reaction": [0, 0, 0, 0, 0, 1, 0, 0, 1, 0],
}


def generate(samples_per_class: int = 200) -> pd.DataFrame:
    rows = []
    for disease, base in DISEASE_PATTERNS.items():
        for _ in range(samples_per_class):
            # flip a small fraction of symptoms to add realistic noise
            row = [
                max(0, min(1, val + np.random.choice([0, 0, 0, 1], p=[0.7, 0.15, 0.1, 0.05])))
                for val in base
            ]
            row.append(disease)
            rows.append(row)

    df = pd.DataFrame(rows, columns=SYMPTOMS + ["disease"])
    return df.sample(frac=1, random_state=42).reset_index(drop=True)


if __name__ == "__main__":
    out_dir = os.path.join(os.path.dirname(__file__), "symptom_dataset")
    os.makedirs(out_dir, exist_ok=True)
    df = generate()
    out_path = os.path.join(out_dir, "symptoms.csv")
    df.to_csv(out_path, index=False)
    print(df.head())
    print(f"\nSaved {len(df)} rows to {out_path}")
