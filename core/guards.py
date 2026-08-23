import streamlit as st
from core import config


def require_login():
    """Stop page execution and prompt login if the user is not authenticated.
    Returns the session user dict when logged in."""
    if not config.FIREBASE_ENABLED:
        st.info(
            "Firebase auth is not configured yet, so this page is running in "
            "guest/demo mode. See README for Firebase setup to enable real accounts."
        )
        return {"uid": "demo-user", "email": "guest@demo.local"}

    if "user" not in st.session_state or st.session_state.user is None:
        st.warning("Please log in first (use the Login page in the sidebar).")
        st.stop()

    return st.session_state.user
