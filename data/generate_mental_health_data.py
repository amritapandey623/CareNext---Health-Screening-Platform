"""
Generates a synthetic dataset matching the EXACT schema of the real
https://github.com/tanishq-latent/Mental-Health-Score dataset. Use this
as a fallback only — the real CSV (place at
data/mental_health_dataset/mental_health.csv) gives much better results
since this synthetic version is just a rough approximation for testing
the pipeline end-to-end without the real data.
"""
import os
import numpy as np
import pandas as pd

np.random.seed(42)

COUNTRIES = ["Other", "India", "USA", "Canada", "Australia", "UK", "Germany", "Mexico", "Turkey", "France", "Japan", "Brazil"]
PLATFORMS = ["Facebook", "Instagram", "TikTok", "YouTube", "Twitter", "LinkedIn", "Snapchat", "LINE", "KakaoTalk", "VKontakte"]
GENDERS = ["Male", "Female"]
ACADEMIC_LEVELS = ["High School", "Undergraduate", "Graduate"]
STRESS_LEVELS = ["Low", "Medium", "High", "Very High"]
PURPOSES = ["Networking", "Education", "Entertainment", "News"]

STRESS_PENALTY = {"Low": 0, "Medium": -0.7, "High": -1.6, "Very High": -2.4}


def generate(n_samples: int = 5000) -> pd.DataFrame:
    age = np.random.randint(16, 30, n_samples)
    gender = np.random.choice(GENDERS, n_samples)
    country = np.random.choice(COUNTRIES, n_samples)
    academic_level = np.random.choice(ACADEMIC_LEVELS, n_samples, p=[0.2, 0.55, 0.25])
    platform = np.random.choice(PLATFORMS, n_samples)
    purpose = np.random.choice(PURPOSES, n_samples)
    stress_level = np.random.choice(STRESS_LEVELS, n_samples, p=[0.25, 0.35, 0.25, 0.15])

    avg_daily_usage_hours = np.clip(np.random.normal(4.2, 1.8, n_samples), 0.5, 12).round(1)
    daily_unlocks = np.clip(np.random.normal(70, 25, n_samples), 5, 200).astype(int)
    study_hours = np.clip(np.random.normal(4.5, 2.0, n_samples), 0, 12).round(1)
    sleep_hours = np.clip(np.random.normal(6.8, 1.4, n_samples), 3, 11).round(1)
    physical_activity_hours = np.clip(np.random.exponential(1.2, n_samples), 0, 10).round(1)

    stress_effect = np.array([STRESS_PENALTY[s] for s in stress_level])
    score = (
        7.0
        + stress_effect
        - 0.2 * (avg_daily_usage_hours - 4)
        + 0.15 * (sleep_hours - 6.8)
        + 0.2 * physical_activity_hours
        + np.random.normal(0, 0.5, n_samples)
    )
    score = np.clip(score, 1, 10).round(2)

    df = pd.DataFrame({
        "Age": age,
        "Gender": gender,
        "Country": country,
        "Academic_Level": academic_level,
        "Most_Used_Platform": platform,
        "Purpose_Of_Use": purpose,
        "Avg_Daily_Usage_Hours": avg_daily_usage_hours,
        "Daily_Unlocks": daily_unlocks,
        "Study_Hours": study_hours,
        "Physical_Activity_Hours": physical_activity_hours,
        "Sleep_Hours_Per_Night": sleep_hours,
        "Stress_Level": stress_level,
        "Mental_Health_Score": score,
    })
    return df


if __name__ == "__main__":
    out_dir = os.path.join(os.path.dirname(__file__), "mental_health_dataset")
    os.makedirs(out_dir, exist_ok=True)
    df = generate()
    out_path = os.path.join(out_dir, "mental_health.csv")
    df.to_csv(out_path, index=False)
    print(df.head())
    print(f"\nSaved {len(df)} rows to {out_path}")
    print(df["Mental_Health_Score"].describe())
