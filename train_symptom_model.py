"""
Trains the tabular symptom-checker model (RandomForest) and saves it to
models/symptom_model.pkl. Run data/generate_symptom_data.py first if
data/symptom_dataset/symptoms.csv does not exist yet.
"""
import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

DATA_PATH = "data/symptom_dataset/symptoms.csv"
MODEL_DIR = "models"


def main():
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(
            f"{DATA_PATH} not found. Run: python data/generate_symptom_data.py first."
        )

    os.makedirs(MODEL_DIR, exist_ok=True)

    df = pd.read_csv(DATA_PATH)
    X = df.drop("disease", axis=1)
    y = df["disease"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    print(classification_report(y_test, y_pred))

    joblib.dump(model, os.path.join(MODEL_DIR, "symptom_model.pkl"))
    joblib.dump(list(X.columns), os.path.join(MODEL_DIR, "symptom_columns.pkl"))
    print(f"Saved model to {MODEL_DIR}/symptom_model.pkl")


if __name__ == "__main__":
    main()
