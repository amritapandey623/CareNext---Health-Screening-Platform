"""
Trains the mental health score regressor on the real
https://github.com/tanishq-latent/Mental-Health-Score dataset schema:

    Age, Gender, Country, Academic_Level, Most_Used_Platform,
    Purpose_Of_Use, Avg_Daily_Usage_Hours, Daily_Unlocks, Study_Hours,
    Physical_Activity_Hours, Sleep_Hours_Per_Night, Stress_Level
    -> Mental_Health_Score

Preprocessing mirrors the repo's documented steps:
  - drop duplicate rows
  - fix invalid negative values (Physical_Activity_Hours had some)
  - group the high-cardinality Country column into top categories + "Other"
  - ordinal-encode the two ordered categoricals (Academic_Level, Stress_Level)
  - one-hot encode the unordered categoricals (Gender, Country, Platform, Purpose)
  - train/test split BEFORE preprocessing, to avoid leakage

Works with either the real CSV (recommended) or the synthetic one from
data/generate_mental_health_data.py, since both now share this schema.
"""
import os
import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

DATA_PATH = "data/mental_health_dataset/mental_health.csv"
MODEL_DIR = "models"
TOP_N_COUNTRIES = 10

NUMERIC_FEATURES = [
    "Age", "Avg_Daily_Usage_Hours", "Daily_Unlocks", "Study_Hours",
    "Physical_Activity_Hours", "Sleep_Hours_Per_Night",
]
ORDINAL_FEATURES = ["Academic_Level", "Stress_Level"]
ORDINAL_CATEGORIES = [
    ["High School", "Undergraduate", "Graduate"],
    ["Low", "Medium", "High", "Very High"],
]
NOMINAL_FEATURES = ["Gender", "Country_Grouped", "Most_Used_Platform", "Purpose_Of_Use"]
TARGET = "Mental_Health_Score"


def group_rare_countries(country_series: pd.Series, top_countries: list) -> pd.Series:
    """Map any country not in the top-N list to 'Other' — handles the
    111-value cardinality problem and makes inference robust to countries
    never seen during training."""
    return country_series.where(country_series.isin(top_countries), "Other")


def main():
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(
            f"{DATA_PATH} not found. Run: python data/generate_mental_health_data.py "
            "(or place the real dataset CSV at this path)."
        )

    os.makedirs(MODEL_DIR, exist_ok=True)

    df = pd.read_csv(DATA_PATH)
    before = len(df)
    df = df.drop_duplicates()
    print(f"Dropped {before - len(df)} duplicate rows")

    # Fix invalid negative values in numeric columns (e.g. negative
    # Physical_Activity_Hours doesn't make physical sense).
    for col in NUMERIC_FEATURES:
        neg_count = (df[col] < 0).sum()
        if neg_count > 0:
            print(f"Fixing {neg_count} negative values in {col} (clipped to 0)")
            df[col] = df[col].clip(lower=0)

    # Determine top-N countries from the FULL cleaned data before splitting
    # (grouping rule itself isn't a leakage risk the way a fitted statistic
    # would be — it's just a fixed vocabulary decision).
    top_countries = df["Country"].value_counts().head(TOP_N_COUNTRIES).index.tolist()
    print(f"Top {TOP_N_COUNTRIES} countries kept as-is, rest grouped into 'Other': {top_countries}")
    df["Country_Grouped"] = group_rare_countries(df["Country"], top_countries)

    feature_cols = NUMERIC_FEATURES + ORDINAL_FEATURES + NOMINAL_FEATURES
    X = df[feature_cols]
    y = df[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    preprocessor = ColumnTransformer(transformers=[
        ("num", "passthrough", NUMERIC_FEATURES),
        ("ord", OrdinalEncoder(categories=ORDINAL_CATEGORIES,
                                handle_unknown="use_encoded_value", unknown_value=-1), ORDINAL_FEATURES),
        ("nom", OneHotEncoder(handle_unknown="ignore"), NOMINAL_FEATURES),
    ])

    pipeline = Pipeline(steps=[
        ("preprocess", preprocessor),
        ("model", RandomForestRegressor(n_estimators=300, max_depth=10, random_state=42)),
    ])

    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    print(f"\nMAE: {mae:.3f}")
    print(f"R^2: {r2:.3f}")

    joblib.dump(pipeline, os.path.join(MODEL_DIR, "mental_health_model.pkl"))
    joblib.dump(top_countries, os.path.join(MODEL_DIR, "mental_health_top_countries.pkl"))
    print(f"\nSaved model to {MODEL_DIR}/mental_health_model.pkl")
    print(f"Saved country vocabulary to {MODEL_DIR}/mental_health_top_countries.pkl")


if __name__ == "__main__":
    main()
