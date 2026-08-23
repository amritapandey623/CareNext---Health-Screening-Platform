"""
Mental health score prediction (regression), matching the real dataset
schema from https://github.com/tanishq-latent/Mental-Health-Score — a
continuous score (~3.6 to 9.4 in the source data) predicted from
demographics, social media habits, academics, and stress level.

This is a LIFESTYLE WELLNESS INDICATOR, not a clinical diagnostic tool
(unlike PHQ-9/GAD-7, it is not a validated clinical instrument). Framed
and labeled accordingly throughout the app.
"""
import os
from core import config

MODEL_PATH = os.path.join(config.MODELS_DIR, "mental_health_model.pkl")
TOP_COUNTRIES_PATH = os.path.join(config.MODELS_DIR, "mental_health_top_countries.pkl")
MENTAL_HEALTH_MODEL_TRAINED = os.path.exists(MODEL_PATH) and os.path.exists(TOP_COUNTRIES_PATH)

ACADEMIC_LEVELS = ["High School", "Undergraduate", "Graduate"]
STRESS_LEVELS = ["Low", "Medium", "High", "Very High"]
PLATFORMS = ["Facebook", "Instagram", "TikTok", "YouTube", "Twitter", "LinkedIn",
             "Snapchat", "WhatsApp", "WeChat", "LINE", "KakaoTalk", "VKontakte", "Other"]
PURPOSES = ["Networking", "Education", "Entertainment", "News"]

_model_cache = None
_top_countries_cache = None


def load_mental_health_model():
    global _model_cache, _top_countries_cache
    if _model_cache is not None:
        return _model_cache, _top_countries_cache

    if not MENTAL_HEALTH_MODEL_TRAINED:
        _model_cache = "DEMO"
        _top_countries_cache = []
        return _model_cache, _top_countries_cache

    import joblib
    _model_cache = joblib.load(MODEL_PATH)
    _top_countries_cache = joblib.load(TOP_COUNTRIES_PATH)
    return _model_cache, _top_countries_cache


def predict_mental_health_score(features: dict) -> dict:
    """features keys: Age, Gender, Country, Academic_Level,
    Most_Used_Platform, Purpose_Of_Use, Avg_Daily_Usage_Hours,
    Daily_Unlocks, Study_Hours, Physical_Activity_Hours,
    Sleep_Hours_Per_Night, Stress_Level"""
    model, top_countries = load_mental_health_model()

    if model == "DEMO":
        stress_penalty = {"Low": 0, "Medium": -0.6, "High": -1.4, "Very High": -2.2}
        base = 7.0 + stress_penalty.get(features["Stress_Level"], -0.6)
        base -= max(0, features["Avg_Daily_Usage_Hours"] - 4) * 0.2
        base += max(0, features["Sleep_Hours_Per_Night"] - 6) * 0.15
        score = float(max(1.0, min(10.0, base)))
        return {"score": round(score, 2), "demo_mode": True}

    import pandas as pd
    row = dict(features)
    # Apply the same rare-country grouping used at training time so any
    # country the model never saw still maps to a sensible "Other" bucket.
    row["Country_Grouped"] = row["Country"] if row["Country"] in top_countries else "Other"
    row.pop("Country", None)

    X = pd.DataFrame([row])
    score = float(model.predict(X)[0])
    score = round(max(1.0, min(10.0, score)), 2)
    return {"score": score, "demo_mode": False}


def interpret_score(score: float) -> dict:
    if score < 4.5:
        band = "Low"
    elif score < 6.5:
        band = "Fair"
    elif score < 8.0:
        band = "Good"
    else:
        band = "Excellent"
    return {"band": band}


def urgency_for_score(score: float) -> str:
    if score < 4.5:
        return "🔴 Your patterns suggest notable strain — consider talking to a counselor, doctor, or someone you trust."
    elif score < 6.5:
        return "🟡 Some areas could use attention — small changes to sleep, activity, or screen time may help."
    else:
        return "🟢 Your lifestyle patterns look supportive of good mental wellbeing — keep it up."
