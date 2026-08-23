import streamlit as st
import pandas as pd
from core.guards import require_login
from core.theme import inject_theme, render_header, render_footer
from core import config

st.set_page_config(page_title="History | CareNext", page_icon="📊", layout="centered")
inject_theme()
render_header("Your Screening History")

user = require_login()

st.markdown('<div class="cn-hero-title">📊 Your Screening History</div>', unsafe_allow_html=True)

if not config.FIREBASE_ENABLED or user.get("uid") == "demo-user":
    st.info("History is stored in Firestore and requires Firebase to be configured. "
            "See README → 'Firebase Setup'.")
else:
    from core.firebase_auth import get_user_history, delete_screening, clear_user_history

    history = get_user_history(user["uid"])

    if not history:
        st.info("No screenings yet. Try a module from the sidebar.")
    else:
        df = pd.DataFrame(history)

        st.markdown('<div class="cn-badge">SUMMARY</div>', unsafe_allow_html=True)
        if "module" in df.columns:
            st.bar_chart(df["module"].value_counts())

        if "confidence" in df.columns:
            numeric_conf = pd.to_numeric(df["confidence"], errors="coerce")
            if numeric_conf.notna().any():
                st.line_chart(numeric_conf)

        st.markdown('<div class="cn-badge">RECORDS</div>', unsafe_allow_html=True)

        for record in history:
            module = record.get("module", "unknown")
            result = record.get("result", "")
            confidence = record.get("confidence", "")
            timestamp = record.get("timestamp", "")
            record_id = record.get("_id")

            col1, col2 = st.columns([5, 1])
            with col1:
                st.markdown(f"""
                <div class="cn-card" style="margin-bottom:8px;">
                    <b>{module.replace('_', ' ').title()}</b> — {result}<br>
                    <span style="color:#64748b; font-size:0.82rem;">{timestamp}</span>
                </div>
                """, unsafe_allow_html=True)
            with col2:
                if st.button("🗑️ Delete", key=f"del_{record_id}"):
                    delete_screening(user["uid"], record_id)
                    st.success("Deleted.")
                    st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="cn-badge">DANGER ZONE</div>', unsafe_allow_html=True)

        if "confirm_clear_all" not in st.session_state:
            st.session_state.confirm_clear_all = False

        if not st.session_state.confirm_clear_all:
            if st.button("🗑️ Clear All History"):
                st.session_state.confirm_clear_all = True
                st.rerun()
        else:
            st.warning("This will permanently delete ALL your screening history. This cannot be undone.")
            c1, c2 = st.columns(2)
            with c1:
                if st.button("Yes, delete everything"):
                    count = clear_user_history(user["uid"])
                    st.session_state.confirm_clear_all = False
                    st.success(f"Deleted {count} records.")
                    st.rerun()
            with c2:
                if st.button("Cancel"):
                    st.session_state.confirm_clear_all = False
                    st.rerun()

render_footer()