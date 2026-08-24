
import base64
import os
import streamlit as st
from core import config

LOGO_PATH = os.path.join(config.BASE_DIR, "assets", "logo.jpeg")


def _logo_base64() -> str:
    if not os.path.exists(LOGO_PATH):
        return ""
    with open(LOGO_PATH, "rb") as f:
        return base64.b64encode(f.read()).decode()


def inject_theme():
    st.markdown("""
    <style>
        #MainMenu, footer {visibility: hidden;}
       header {visibility: hidden; height: 0; position: fixed;}

        html, body, [class*="css"] {
            font-family: 'Segoe UI', 'Inter', system-ui, sans-serif;
        }

        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 3rem;
            max-width: 960px;
        }
:root {
    --sky-50:  #f0f9ff;
    --sky-100: #e0f2fe;
    --sky-300: #7dd3fc;
    --sky-500: #0ea5e9;
    --sky-600: #0284c7;
    --sky-700: #0369a1;
    --deep-sky:#0c4a6e;
    --navy-900:#0c1e3d;
    --mint-400:#5eead4;
    --ink:     #0f172a;
    --muted:   #64748b;
}

        /* ---------- Header ---------- */
        .cn-header {
            display: flex;
            align-items: center;
            gap: 14px;
            padding: 10px 0 18px 0;
            border-bottom: 1px solid var(--sky-100);
            margin-bottom: 24px;
            flex-wrap: wrap;
        }
        .cn-logo {
            height: 76px; 
            width: 76px;
            border-radius: 12px;
            object-fit: cover;
            box-shadow: 0 4px 14px rgba(14, 165, 233, 0.25);
        }
        .cn-brand {
    display: inline-block;
    font-size: 1.35rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    line-height: 1.3;
    padding: 4px 16px;
    border-radius: 999px;
    background: linear-gradient(135deg, var(--sky-600) 0%, var(--sky-700) 100%);
    color: #ffffff;
}
.cn-brand span { color: var(--sky-300); }
        .cn-tagline {
            font-size: 0.78rem;
            color: var(--deep-sky);
            font-weight: 500;
        }

        /* ---------- Typewriter ---------- */
        .cn-typewriter {
            display: inline-block;
            overflow: hidden;
            white-space: nowrap;
            border-right: 3px solid var(--sky-500);
            animation: cn-typing 2.6s steps(32, end) 1, cn-blink 0.75s step-end infinite;
        }
        @keyframes cn-typing {
            from { width: 0; }
            to { width: 100%; }
        }
        @keyframes cn-blink {
            50% { border-color: transparent; }
        }

        /* ---------- Hero ---------- */
        .cn-hero-title {
            font-size: 2.1rem;
            font-weight: 800;
            color: var(--deep-sky);
            letter-spacing: -0.03em;
            margin-bottom: 6px;
        }
        .cn-hero-sub {
            font-size: 1rem;
            color: var(--muted);
            margin-bottom: 26px;
        }

        /* ---------- Feature bullets ---------- */
        .cn-feature-list { list-style: none; padding-left: 0; margin: 0; }
        .cn-feature-list li {
            display: flex;
            align-items: flex-start;
            gap: 10px;
            padding: 9px 0;
            font-size: 0.94rem;
            color: #1e293b;
            border-bottom: 1px dashed var(--sky-100);
        }
        .cn-feature-list li:last-child { border-bottom: none; }
        .cn-dot {
            flex-shrink: 0;
            margin-top: 4px;
            width: 8px; height: 8px;
            border-radius: 50%;
            background: linear-gradient(135deg, var(--sky-500), var(--mint-400));
        }

        /* ---------- Feature/dashboard cards ---------- */
        .cn-card {
            background: linear-gradient(180deg, #ffffff 0%, var(--sky-50) 100%);
            border: 1px solid var(--sky-100);
            border-radius: 18px;
            padding: 20px 22px;
            margin-bottom: 16px;
            box-shadow: 0 2px 14px rgba(14, 165, 233, 0.06);
        }
        .cn-card h4 {
            margin: 0 0 6px 0;
            color: var(--deep-sky);
            font-size: 1.05rem;
        }
        .cn-card p {
            margin: 0 0 12px 0;
            color: var(--muted);
            font-size: 0.88rem;
        }
        .cn-badge {
            display: inline-block;
            font-size: 0.7rem;
            font-weight: 700;
            color: var(--sky-700);
            background: var(--sky-100);
            padding: 3px 10px;
            border-radius: 999px;
            margin-bottom: 8px;
            letter-spacing: 0.03em;
        }

        /* ---------- Long pill buttons ---------- */
        div.stButton > button, .stLinkButton > a {
            width: 100%;
            min-height: 3.1rem;
            border-radius: 999px !important;
            border: none;
            font-weight: 700;
            font-size: 0.98rem;
            background: linear-gradient(135deg, var(--sky-500) 0%, var(--sky-700) 100%);
            color: white !important;
            box-shadow: 0 4px 14px rgba(14, 165, 233, 0.25);   /* logo icon shadow */
            box-shadow: 0 2px 14px rgba(14, 165, 233, 0.06);   /* card shadow */
            box-shadow: 0 4px 16px rgba(14, 165, 233, 0.28);   /* button shadow */
            box-shadow: 0 6px 22px rgba(14, 165, 233, 0.42);   /* button hover shadow */
            transition: all 0.18s ease;
        }
        div.stButton > button:hover, .stLinkButton > a:hover {
            box-shadow: 0 4px 14px rgba(14, 165, 233, 0.25);   /* logo icon shadow */
            box-shadow: 0 2px 14px rgba(14, 165, 233, 0.06);   /* card shadow */
            box-shadow: 0 4px 16px rgba(14, 165, 233, 0.28);   /* button shadow */
            box-shadow: 0 6px 22px rgba(14, 165, 233, 0.42);   /* button hover shadow */
            transform: translateY(-1px);
        }
        div.stButton > button:disabled {
            background: #cbd5e1;
            box-shadow: none;
        }

        div[data-testid="stTextInput"] input,
        div[data-testid="stNumberInput"] input,
        div[data-testid="stSelectbox"] {
            border-radius: 10px !important;
        }

        /* ---------- System design box ---------- */
        .cn-flow {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            align-items: center;
            font-size: 0.82rem;
            color: var(--deep-sky);
            margin: 6px 0 18px 0;
        }
        .cn-flow-step {
            background: var(--sky-100);
            border: 1px solid var(--sky-300);
            border-radius: 10px;
            padding: 6px 12px;
            font-weight: 600;
        }
        .cn-flow-arrow { color: var(--sky-500); font-weight: 700; }

        /* ---------- Footer ---------- */
        .cn-footer {
            text-align: center;
            margin-top: 40px;
            padding-top: 18px;
            border-top: 1px solid var(--sky-100);
            font-size: 0.78rem;
            color: var(--muted);
        }

        /* ---------- Responsive ---------- */
        @media (max-width: 640px) {
            .cn-hero-title { font-size: 1.55rem; }
            .cn-typewriter { white-space: normal; border-right: none; animation: none; }
            .block-container { padding-left: 1rem; padding-right: 1rem; }
            .cn-flow { font-size: 0.74rem; }
        }
    </style>
    """, unsafe_allow_html=True)


def render_header(tagline: str = "Your Health. Our Priority."):
    logo_b64 = _logo_base64()
    logo_html = f'<img src="data:image/jpeg;base64,{logo_b64}" class="cn-logo">' if logo_b64 else "🩺"
    st.markdown(f"""
    <div class="cn-header">
        {logo_html}
        <div>
            <div class="cn-brand">Care<span>Next</span></div>
            <div class="cn-tagline">{tagline}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_footer():
    st.markdown("""
    <div class="cn-footer">
        ⚠️ CareNext provides AI-generated screening insights only — not a medical diagnosis.
        Always consult a licensed healthcare provider.<br>
        © 2026 CareNext. All rights reserved by Amrita Pandey.
    </div>
    """, unsafe_allow_html=True)

def render_chat_widget():
    """Floating 'Ask CareNext' assistant, pinned to the bottom-right via
    CSS in inject_theme(). Uses a plain form (not st.chat_input) since
    st.chat_input has known bugs escaping its parent container and
    pinning to the whole page instead of staying inside the popover."""
    from core.chatbot import get_chatbot_reply

    if "cn_chat_messages" not in st.session_state:
        st.session_state.cn_chat_messages = [
            {"role": "assistant", "content": "Hi! Tell me what's bothering you and I'll point you to the right CareNext tool."}
        ]

    with st.popover("💬 Ask CareNext"):
        st.markdown('<div class="cn-chat-title">CareNext Assistant</div>', unsafe_allow_html=True)

        for msg in st.session_state.cn_chat_messages:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

        with st.form("cn_chat_form", clear_on_submit=True):
            user_input = st.text_input(
                "Your question", label_visibility="collapsed",
                placeholder="Describe your concern...",
            )
            submitted = st.form_submit_button("Send")

        if submitted and user_input.strip():
            st.session_state.cn_chat_messages.append({"role": "user", "content": user_input.strip()})
            with st.spinner("Thinking..."):
                reply = get_chatbot_reply(st.session_state.cn_chat_messages)
            st.session_state.cn_chat_messages.append({"role": "assistant", "content": reply})
            st.rerun()