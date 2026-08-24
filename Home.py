import streamlit as st
from core import config
from core.theme import inject_theme, render_header, render_footer
import streamlit as st
from core import config
from core.theme import inject_theme, render_header, render_footer

st.set_page_config(page_title="CareNext | AI Health Screening", page_icon="🩺", layout="centered")
inject_theme()
render_header("Your Health. Our Priority.")

st.set_page_config(page_title="CareNext | AI Health Screening", page_icon="🩺", layout="centered")
inject_theme()
render_header("Your Health. Our Priority.")

st.markdown("""
<div class="cn-hero-title">AI-Powered Health Screening,<br>
<span class="cn-typewriter">All In One Place.</span></div>
<div class="cn-hero-sub">
    Upload a photo, answer a few questions, or log your lifestyle habits —
    CareNext routes it to the right AI model and explains the result in
    plain language.
</div>
""", unsafe_allow_html=True)

# ---------------- System design ----------------
st.markdown('<div class="cn-badge">HOW IT WORKS</div>', unsafe_allow_html=True)
st.markdown("""
<div class="cn-flow">
    <div class="cn-flow-step">📤 Upload / Enter Data</div>
    <div class="cn-flow-arrow">→</div>
    <div class="cn-flow-step">🧪 Quality Check</div>
    <div class="cn-flow-arrow">→</div>
    <div class="cn-flow-step">🤖 ML / CV Model</div>
    <div class="cn-flow-arrow">→</div>
    <div class="cn-flow-step">📚 RAG Explanation</div>
    <div class="cn-flow-arrow">→</div>
    <div class="cn-flow-step">🚦 Urgency &amp; Save</div>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---------------- Feature dashboards ----------------
st.markdown('<div class="cn-badge">DASHBOARDS</div>', unsafe_allow_html=True)

FEATURES = [
    ("🖼️", "Skin Analysis", "Upload a photo of a skin concern for CV-based condition screening.",
     "1_Skin_Analysis", ["Image quality auto-check", "7-condition classifier", "Grounded explanation"]),
    ("🤒", "Symptom Checker", "Select your symptoms for an ML-based likely-condition prediction.",
     "2_Symptom_Checker", ["RandomForest model", "Ranked probability list", "Care guidance"]),
    ("🎥", "Posture Video", "Upload a short video for pose-based posture analysis.",
     "3_Posture_Video", ["MediaPipe pose tracking", "Shoulder & hip tilt metrics", "Asymmetry flags"]),
    ("🧠", "Mental Health Score", "A lifestyle-based wellness score from sleep, stress, and habits.",
     "5_Mental_Health", ["Regression model", "Sleep & stress factors", "Wellness band + tips"]),
    ("⚖️", "Obesity Check", "Quick BMI-based screening with personalized guidance.",
     "6_Obesity_Check", ["Instant BMI calculation", "Category classification", "Health guidance"]),
    ("📊", "History", "Track all your past screenings over time in one place.",
     "4_History", ["Per-user Firestore log", "Trend charts", "Full screening record"]),
]

for icon, title, desc, page, points in FEATURES:
    bullets = "".join(f'<li><span class="cn-dot"></span>{p}</li>' for p in points)
    st.markdown(f"""
    <div class="cn-card">
        <h4>{icon} {title}</h4>
        <p>{desc}</p>
        <ul class="cn-feature-list">{bullets}</ul>
    </div>
    """, unsafe_allow_html=True)
    if st.button(f"Open {title} →", key=f"open_{page}"):
        st.switch_page(f"pages/{page}.py")

# ---------------- System status ----------------
st.markdown('<div class="cn-badge">SYSTEM STATUS</div>', unsafe_allow_html=True)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Skin Model", "Live" if config.SKIN_MODEL_TRAINED else "Demo")
c2.metric("Symptom Model", "Live" if config.SYMPTOM_MODEL_TRAINED else "Demo")
c3.metric("Mental Health Score ", "Live" if config.FIREBASE_ENABLED else "Not set")
c4.metric("Posture Analysis", "Live" if config.RAG_ENABLED else "Demo")

render_footer()
