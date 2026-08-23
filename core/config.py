import os
from dotenv import load_dotenv

load_dotenv()

# --- Firebase ---
FIREBASE_WEB_API_KEY = os.getenv("FIREBASE_WEB_API_KEY", "")
FIREBASE_CREDENTIALS_PATH = os.getenv("FIREBASE_CREDENTIALS_PATH", "firebase_credentials.json")
FIREBASE_ENABLED = bool(FIREBASE_WEB_API_KEY) and os.path.exists(FIREBASE_CREDENTIALS_PATH)

# --- Groq ---
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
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