import streamlit as st
from core.guards import require_login
from core.agent import run_obesity_check
from core.theme import inject_theme, render_header, render_footer

st.set_page_config(page_title="Obesity Check | CareNext", page_icon="📈", layout="centered")
inject_theme()
render_header("Weight & BMI Screening")

user = require_login()

st.markdown('<div class="cn-hero-title">📈 Obesity Check</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="cn-hero-sub">Quick BMI-based screening to see whether your weight '
    'falls in the obese range.</div>',
    unsafe_allow_html=True,
)

col1, col2 = st.columns(2)
with col1:
    weight_kg = st.number_input("Weight (kg)", min_value=20.0, max_value=300.0, value=70.0, step=0.5)
with col2:
    height_cm = st.number_input("Height (cm)", min_value=100.0, max_value=250.0, value=170.0, step=0.5)

if st.button("Check My BMI", type="primary"):
    with st.spinner("Calculating..."):
        result = run_obesity_check(weight_kg, height_cm)

    if result["status"] == "retry":
        for issue in result["issues"]:
            st.warning(issue)
    else:
        st.markdown(f"### BMI: {result['bmi']} — {result['category']}")

        # Simple visual position on the BMI scale
        st.progress(min(result["bmi"] / 40, 1.0))
        st.caption("Scale: 0 ─ 18.5 (Underweight) ─ 25 (Normal) ─ 30 (Overweight) ─ 40+ (Obese)")

        st.markdown(f"**Guidance:** {result['urgency']}")
        st.markdown("**Explanation (RAG-grounded):**")
        st.write(result["explanation"])

        st.caption("⚠️ BMI is a screening measure, not a full diagnosis. Consult a doctor or dietitian for personalized advice.")

        from core import config
        if config.FIREBASE_ENABLED and user.get("uid") != "demo-user":
            from core.firebase_auth import log_screening_result
            log_screening_result(user["uid"], "obesity_check", result["category"], result["bmi"] / 40)
            st.caption("✅ Saved to your history.")

render_footer()
