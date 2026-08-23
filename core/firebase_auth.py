"""
Firebase integration:
  - Auth (register/login) via Firebase's REST Identity Toolkit API
  - Firestore for per-user screening history

Runs in "disabled" mode with clear errors if FIREBASE_WEB_API_KEY or the
service account JSON are not configured, so the rest of the app can still
be explored (login page will just show a setup notice).
"""
import time
import requests
import firebase_admin
from firebase_admin import credentials, firestore

from core import config

AUTH_BASE_URL = "https://identitytoolkit.googleapis.com/v1/accounts"

_db = None


def _post_with_retry(url: str, payload: dict, timeout: int = 30, retries: int = 3):
    """POST with retries + backoff. Handles flaky/high-latency connections
    (slow WiFi, packet loss) instead of failing on the first timeout."""
    last_error = None
    for attempt in range(1, retries + 1):
        try:
            return requests.post(url, json=payload, timeout=timeout)
        except (requests.exceptions.ReadTimeout, requests.exceptions.ConnectionError) as e:
            last_error = e
            if attempt < retries:
                time.sleep(2 * attempt)  # 2s, then 4s backoff before retrying
    raise last_error


def _get_db():
    global _db
    if _db is not None:
        return _db

    if not config.FIREBASE_ENABLED:
        raise RuntimeError(
            "Firebase is not configured. Set FIREBASE_WEB_API_KEY in .env and place "
            "your service account JSON at the path given by FIREBASE_CREDENTIALS_PATH."
        )

    if not firebase_admin._apps:
        cred = credentials.Certificate(config.FIREBASE_CREDENTIALS_PATH)
        firebase_admin.initialize_app(cred)

    _db = firestore.client()
    return _db


FRIENDLY_ERRORS = {
    "EMAIL_EXISTS": "An account with this email already exists.",
    "EMAIL_NOT_FOUND": "No account found with this email.",
    "INVALID_PASSWORD": "Incorrect password.",
    "INVALID_LOGIN_CREDENTIALS": "Incorrect email or password.",
    "WEAK_PASSWORD : Password should be at least 6 characters": "Password must be at least 6 characters.",
    "TOO_MANY_ATTEMPTS_TRY_LATER": "Too many attempts. Please wait and try again.",
}


def _friendly(msg: str) -> str:
    for key, val in FRIENDLY_ERRORS.items():
        if key in msg:
            return val
    return msg


def register_user(email: str, password: str) -> dict:
    if not config.FIREBASE_ENABLED:
        return {"success": False, "error": "Firebase is not configured. See README for setup."}

    url = f"{AUTH_BASE_URL}:signUp?key={config.FIREBASE_WEB_API_KEY}"
    payload = {"email": email, "password": password, "returnSecureToken": True}
    try:
        resp = _post_with_retry(url, payload)
    except (requests.exceptions.ReadTimeout, requests.exceptions.ConnectionError):
        return {"success": False, "error": "Network timeout reaching Firebase. Check your internet connection and try again."}

    data = resp.json()

    if resp.status_code != 200:
        return {"success": False, "error": _friendly(data.get("error", {}).get("message", "Registration failed"))}

    db = _get_db()
    db.collection("users").document(data["localId"]).set({
        "email": email,
        "created_at": firestore.SERVER_TIMESTAMP,
    })
    return {"success": True, "uid": data["localId"], "idToken": data["idToken"], "email": email}


def login_user(email: str, password: str) -> dict:
    if not config.FIREBASE_ENABLED:
        return {"success": False, "error": "Firebase is not configured. See README for setup."}

    url = f"{AUTH_BASE_URL}:signInWithPassword?key={config.FIREBASE_WEB_API_KEY}"
    payload = {"email": email, "password": password, "returnSecureToken": True}
    try:
        resp = _post_with_retry(url, payload)
    except (requests.exceptions.ReadTimeout, requests.exceptions.ConnectionError):
        return {"success": False, "error": "Network timeout reaching Firebase. Check your internet connection and try again."}

    data = resp.json()

    if resp.status_code != 200:
        return {"success": False, "error": _friendly(data.get("error", {}).get("message", "Login failed"))}

    return {"success": True, "uid": data["localId"], "idToken": data["idToken"], "email": email}


def log_screening_result(uid: str, module: str, result_summary: str, confidence: float):
    db = _get_db()
    db.collection("users").document(uid).collection("screenings").add({
        "module": module,
        "result": result_summary,
        "confidence": confidence,
        "timestamp": firestore.SERVER_TIMESTAMP,
    })


def get_user_history(uid: str) -> list[dict]:
    db = _get_db()
    docs = (
        db.collection("users").document(uid).collection("screenings")
        .order_by("timestamp", direction=firestore.Query.DESCENDING)
        .stream()
    )
    results = []
    for doc in docs:
        record = doc.to_dict()
        record["_id"] = doc.id  # needed so a specific record can be deleted later
        results.append(record)
    return results


def delete_screening(uid: str, screening_id: str):
    """Delete a single screening record by its Firestore document ID."""
    db = _get_db()
    db.collection("users").document(uid).collection("screenings").document(screening_id).delete()


def clear_user_history(uid: str):
    """Delete ALL screening records for a user. Cannot be undone."""
    db = _get_db()
    docs = db.collection("users").document(uid).collection("screenings").stream()
    deleted = 0
    for doc in docs:
        doc.reference.delete()
        deleted += 1
    return deleted