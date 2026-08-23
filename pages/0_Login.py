import streamlit as st
from core.firebase_auth import register_user, login_user
from core import config

st.set_page_config(page_title="Login", page_icon="🩺", layout="centered")

if "user" not in st.session_state:
    st.session_state.user = None
if "auth_view" not in st.session_state:
    st.session_state.auth_view = "login"  # "login" or "register"

# ---------------- Styling ----------------
st.markdown("""
<style>
    #MainMenu, header, footer {visibility: hidden;}

    .block-container {
        padding-top: 3rem;
        max-width: 460px;
    }

    .auth-badge {
        width: 56px;
        height: 56px;
        border-radius: 16px;
        background: linear-gradient(135deg, #14b8a6 0%, #0ea5a5 50%, #0891b2 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 26px;
        margin: 0 auto 18px auto;
        box-shadow: 0 8px 24px rgba(14, 165, 165, 0.28);
    }

    .auth-title {
        text-align: center;
        font-size: 1.6rem;
        font-weight: 700;
        color: #0f172a;
        margin-bottom: 4px;
        letter-spacing: -0.02em;
    }

    .auth-subtitle {
        text-align: center;
        font-size: 0.92rem;
        color: #64748b;
        margin-bottom: 28px;
    }

    div[data-testid="stTextInput"] input {
        border-radius: 10px !important;
        border: 1.5px solid #e2e8f0 !important;
        padding: 10px 14px !important;
        font-size: 0.95rem !important;
    }
    div[data-testid="stTextInput"] input:focus {
        border-color: #14b8a6 !important;
        box-shadow: 0 0 0 3px rgba(20, 184, 166, 0.15) !important;
    }
    div[data-testid="stTextInput"] label {
        font-size: 0.85rem !important;
        font-weight: 600 !important;
        color: #334155 !important;
    }

    div.stButton > button {
        width: 100%;
        border-radius: 10px;
        border: none;
        padding: 0.6rem 0;
        font-weight: 600;
        font-size: 0.95rem;
        background: linear-gradient(135deg, #14b8a6 0%, #0891b2 100%);
        color: white;
        transition: all 0.15s ease;
        box-shadow: 0 2px 10px rgba(14, 165, 165, 0.25);
    }
    div.stButton > button:hover {
        box-shadow: 0 4px 16px rgba(14, 165, 165, 0.4);
        transform: translateY(-1px);
    }
    div.stButton > button:disabled {
        background: #cbd5e1;
        box-shadow: none;
    }

    .switch-row {
        text-align: center;
        margin-top: 18px;
        font-size: 0.88rem;
        color: #64748b;
    }

    .disclaimer-footer {
        text-align: center;
        font-size: 0.75rem;
        color: #94a3b8;
        margin-top: 22px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- Header ----------------
st.markdown('<div class="auth-badge">🩺</div>', unsafe_allow_html=True)

if not config.FIREBASE_ENABLED:
    st.warning(
        "Firebase is not configured yet. Screening pages will work in guest/demo "
        "mode without saved history. See README.md → 'Firebase Setup' to enable "
        "real accounts and per-user history."
    )

# ---------------- Already logged in ----------------
if st.session_state.user:
    st.markdown('<div class="auth-title">You\'re all set</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="auth-subtitle">Logged in as <b>{st.session_state.user["email"]}</b></div>',
        unsafe_allow_html=True,
    )
    if st.button("Logout"):
        st.session_state.user = None
        st.rerun()

# ---------------- Login view ----------------
elif st.session_state.auth_view == "login":
    st.markdown('<div class="auth-title">Welcome back</div>', unsafe_allow_html=True)
    st.markdown('<div class="auth-subtitle">Log in to continue your health screening</div>', unsafe_allow_html=True)

    email = st.text_input("Email", key="login_email", placeholder="you@example.com")
    password = st.text_input("Password", type="password", key="login_password", placeholder="••••••••")

    if st.button("Log In", disabled=not config.FIREBASE_ENABLED):
        with st.spinner("Logging in..."):
            result = login_user(email, password)
        if result["success"]:
            st.session_state.user = result
            st.success("Logged in successfully!")
            st.rerun()
        else:
            st.error(result["error"])

    st.markdown('<div class="switch-row">Not registered yet?</div>', unsafe_allow_html=True)
    _, mid, _ = st.columns([1, 2, 1])
    with mid:
        if st.button("Register here", key="go_register"):
            st.session_state.auth_view = "register"
            st.rerun()

# ---------------- Register view ----------------
else:
    st.markdown('<div class="auth-title">Create your account</div>', unsafe_allow_html=True)
    st.markdown('<div class="auth-subtitle">Start tracking your health screenings</div>', unsafe_allow_html=True)

    reg_email = st.text_input("Email", key="reg_email", placeholder="you@example.com")
    reg_password = st.text_input("Password", type="password", key="reg_password", placeholder="At least 6 characters")
    reg_confirm = st.text_input("Confirm Password", type="password", key="reg_confirm", placeholder="Re-enter password")

    if st.button("Create Account", disabled=not config.FIREBASE_ENABLED):
        if reg_password != reg_confirm:
            st.error("Passwords do not match.")
        elif len(reg_password) < 6:
            st.error("Password must be at least 6 characters.")
        else:
            with st.spinner("Creating your account..."):
                result = register_user(reg_email, reg_password)
            if result["success"]:
                st.session_state.user = result
                st.success("Account created!")
                st.rerun()
            else:
                st.error(result["error"])

    st.markdown('<div class="switch-row">Already have an account?</div>', unsafe_allow_html=True)
    _, mid, _ = st.columns([1, 2, 1])
    with mid:
        if st.button("Login here", key="go_login"):
            st.session_state.auth_view = "login"
            st.rerun()

st.markdown(
    '<div class="disclaimer-footer">⚠️ Screening insights only — not a medical diagnosis.</div>',
    unsafe_allow_html=True,
)