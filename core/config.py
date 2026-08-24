import os
from dotenv import load_dotenv

load_dotenv()

# --- Paths (static, safe to compute at import time) ---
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

# --- Secrets (Firebase / Groq) are handled LAZILY below, via __getattr__ ---
# On Hugging Face Spaces / Streamlit Cloud, secrets come from st.secrets
# instead of a local .env file. Accessing st.secrets counts as a Streamlit
# "command" — if it happened here at plain import time, it could run
# BEFORE a page's st.set_page_config() call (since imports always run
# first), which breaks Streamlit's "set_page_config must be the very
# first command" rule and crashes the page. Deferring this to first
# ATTRIBUTE ACCESS (via module __getattr__, PEP 562) means it only runs
# when a page actually reads e.g. config.FIREBASE_ENABLED, which always
# happens later in a page's body — safely after set_page_config().
_secrets_bootstrapped = False


def _bootstrap_secrets_once():
    global _secrets_bootstrapped
    if _secrets_bootstrapped:
        return
    _secrets_bootstrapped = True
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


def __getattr__(name):
    """PEP 562 module-level lazy attribute resolution. Lets every
    existing call site (config.FIREBASE_ENABLED, config.GROQ_API_KEY,
    etc.) keep working unchanged, while deferring the actual secrets
    read until the attribute is first genuinely accessed."""
    if name in (
        "FIREBASE_WEB_API_KEY", "FIREBASE_CREDENTIALS_PATH", "FIREBASE_ENABLED",
        "GROQ_API_KEY", "GROQ_MODEL", "RAG_ENABLED",
    ):
        _bootstrap_secrets_once()

        if name == "FIREBASE_WEB_API_KEY":
            return os.getenv("FIREBASE_WEB_API_KEY", "")
        if name == "FIREBASE_CREDENTIALS_PATH":
            return os.getenv("FIREBASE_CREDENTIALS_PATH", "firebase_credentials.json")
        if name == "FIREBASE_ENABLED":
            web_key = os.getenv("FIREBASE_WEB_API_KEY", "")
            cred_path = os.getenv("FIREBASE_CREDENTIALS_PATH", "firebase_credentials.json")
            return bool(web_key) and os.path.exists(cred_path)
        if name == "GROQ_API_KEY":
            return os.getenv("GROQ_API_KEY", "")
        if name == "GROQ_MODEL":
            # llama-3.3-70b-versatile was deprecated by Groq and shut down
            # Aug 16, 2026. openai/gpt-oss-120b is Groq's recommended
            # replacement. Override via GROQ_MODEL in .env/secrets if needed.
            return os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
        if name == "RAG_ENABLED":
            return bool(os.getenv("GROQ_API_KEY", ""))

    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")