import streamlit as st
from core.guards import require_login
from core.agent import run_mental_health_check
from core.theme import inject_theme, render_header, render_footer
from core.mental_health import (
    MENTAL_HEALTH_MODEL_TRAINED, ACADEMIC_LEVELS, STRESS_LEVELS, PLATFORMS, PURPOSES,
)

st.set_page_config(page_title="Mental Health Score | CareNext", page_icon="🧠", layout="centered")
inject_theme()
render_header("Mental Wellness Screening")

user = require_login()

st.markdown('<div class="cn-hero-title">🧠 Mental Health Score</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="cn-hero-sub">A lifestyle-based wellness indicator from sleep, activity, '
    'study, stress, and social media habits — not a clinical diagnosis.</div>',
    unsafe_allow_html=True,
)

if not MENTAL_HEALTH_MODEL_TRAINED:
    st.info("Running in **demo mode** — train the model with `python train_mental_health_model.py` for real predictions.")

col1, col2 = st.columns(2)
with col1:
    age = st.number_input("Age", min_value=13, max_value=100, value=21)
    gender = st.selectbox("Gender", ["Male", "Female"])
    country = st.text_input("Country", value="India", placeholder="e.g. USA, India, UK...")
    academic_level = st.selectbox("Academic level", ACADEMIC_LEVELS, index=1)
    study_hours = st.slider("Study hours per day", 0.0, 12.0, 4.0, 0.5)
    sleep_hours = st.slider("Sleep hours per night", 3.0, 11.0, 7.0, 0.5)

with col2:
    physical_activity_hours = st.slider("Physical activity hours per day", 0.0, 6.0, 1.0, 0.25)
    stress_level = st.selectbox("Stress level", STRESS_LEVELS, index=1)
    avg_daily_usage_hours = st.slider("Avg. daily social media usage (hours)", 0.0, 12.0, 4.0, 0.5)
    daily_unlocks = st.number_input("Daily phone unlocks", min_value=0, max_value=300, value=60)
    platform = st.selectbox("Most used platform", PLATFORMS)
    purpose = st.selectbox("Main purpose of use", PURPOSES)

if st.button("Get My Score", type="primary"):
    features = {
        "Age": age,
        "Gender": gender,
        "Country": country.strip() if country.strip() else "Other",
        "Academic_Level": academic_level,
        "Most_Used_Platform": platform,
        "Purpose_Of_Use": purpose,
        "Avg_Daily_Usage_Hours": avg_daily_usage_hours,
        "Daily_Unlocks": daily_unlocks,
        "Study_Hours": study_hours,
        "Physical_Activity_Hours": physical_activity_hours,
        "Sleep_Hours_Per_Night": sleep_hours,
        "Stress_Level": stress_level,
    }
    with st.spinner("Analyzing your lifestyle patterns..."):
        result = run_mental_health_check(features)

    if result.get("demo_mode"):
        st.caption("⚠️ Demo-mode prediction (untrained model) — for UI demonstration only.")

    st.markdown(f"### Score: {result['score']} / 10 — {result['band']}")
    st.progress(min(result["score"] / 10, 1.0))
    st.markdown(f"**Guidance:** {result['urgency']}")
    st.markdown("**Explanation (RAG-grounded):**")
    st.write(result["explanation"])

    st.caption("⚠️ This is a lifestyle wellness indicator, not a clinical diagnosis. If you're struggling, please reach out to a counselor, doctor, or a crisis line — support is available.")

    from core import config
    if config.FIREBASE_ENABLED and user.get("uid") != "demo-user":
        from core.firebase_auth import log_screening_result
        log_screening_result(user["uid"], "mental_health", result["band"], result["score"] / 10)
        st.caption("✅ Saved to your history.")

render_footer()
