import os
from dotenv import load_dotenv

load_dotenv()

# On Hugging Face Spaces / Streamlit Cloud, secrets come from st.secrets
# instead of a local .env file. This MUST run here (inside config.py,
# before the constants below are computed) rather than only at the top
# of Home.py — Streamlit executes each page as its own independent
# script, so if any page other than Home.py happens to be the first one
# loaded in a fresh server process, config.py would get imported (and
# its constants permanently cached) before Home.py's secrets-loading
# code ever ran, leaving Firebase/Groq stuck "not configured" for the
# rest of that process's lifetime.
try:
    import streamlit as st

    if "FIREBASE_CREDENTIALS_JSON" in st.secrets:
        cred_path = "firebase_credentials.json"
        if not os.path.exists(cred_path):
            with open(cred_path, "w") as f:
                f.write(st.secrets["FIREBASE_CREDENTIALS_JSON"])
        os.environ["FIREBASE_CREDENTIALS_PATH"] = cred_path

    if "GROQ_API_KEY" in st.secrets:
        os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
    if "FIREBASE_WEB_API_KEY" in st.secrets:
        os.environ["FIREBASE_WEB_API_KEY"] = st.secrets["FIREBASE_WEB_API_KEY"]
except Exception:
    # No secrets.toml / st.secrets available — normal for local runs,
    # which use .env instead.
    pass

# --- Firebase ---
FIREBASE_WEB_API_KEY = os.getenv("FIREBASE_WEB_API_KEY", "")
FIREBASE_CREDENTIALS_PATH = os.getenv("FIREBASE_CREDENTIALS_PATH", "firebase_credentials.json")
FIREBASE_ENABLED = bool(FIREBASE_WEB_API_KEY) and os.path.exists(FIREBASE_CREDENTIALS_PATH)

# --- Groq ---
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
# llama-3.3-70b-versatile was deprecated by Groq and shut down Aug 16, 2026.
# openai/gpt-oss-120b is Groq's recommended replacement (comparable quality,
# faster inference). Override via GROQ_MODEL in .env if needed.
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
RAG_ENABLED = bool(GROQ_API_KEY)

# --- Paths ---
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(BASE_DIR, "models")
DATA_DIR = os.path.join(BASE_DIR, "data")
KNOWLEDGE_DIR = os.path.join(DATA_DIR, "medical_knowledge")
VECTORSTORE_DIR = os.path.join(BASE_DIR, "vectorstore")

SKIN_MODEL_PATH = os.path.join(MODELS_DIR, "skin_model.pth")
SKIN_CLASSES_PATH = os.path.join(MODELS_DIR, "skin_classes.json")
SYMPTOM_MODEL_PATH = os.path.join(MODELS_DIR, "symptom_model.pkl")
SYMPTOM_COLUMNS_PATH = os.path.join(MODELS_DIR, "symptom_columns.pkl")

# Demo/fallback mode flags — the app degrades gracefully if trained
# model weights or API keys are not yet present, so it is always runnable.
SKIN_MODEL_TRAINED = os.path.exists(SKIN_MODEL_PATH) and os.path.exists(SKIN_CLASSES_PATH)
SYMPTOM_MODEL_TRAINED = os.path.exists(SYMPTOM_MODEL_PATH) and os.path.exists(SYMPTOM_COLUMNS_PATH)