import streamlit as st
from core.guards import require_login
from core.agent import run_symptom_check
from core import config

st.set_page_config(page_title="Symptom Checker", page_icon="🤒")

user = require_login()

st.title("🤒 Symptom-Based Disease Prediction")

if not config.SYMPTOM_MODEL_TRAINED:
    st.info("Running in **demo mode** — the symptom-checker model hasn't been trained yet. See README for training steps.")

st.write("Select the symptoms you're currently experiencing:")

SYMPTOM_LIST = [
    "fever", "cough", "fatigue", "headache", "sore_throat",
    "shortness_of_breath", "body_ache", "nausea", "rash", "chills",
]

selected = {}
cols = st.columns(2)
for i, symptom in enumerate(SYMPTOM_LIST):
    with cols[i % 2]:
        selected[symptom] = 1 if st.checkbox(symptom.replace("_", " ").title()) else 0

if st.button("Predict", type="primary"):
    with st.spinner("Running ML prediction..."):
        result = run_symptom_check(selected)

    if result["status"] == "retry":
        for issue in result["issues"]:
            st.warning(issue)
    else:
        top = result["top_prediction"]
        if top.get("demo_mode"):
            st.caption("⚠️ Demo-mode prediction (untrained model) — for UI demonstration only.")

        st.subheader(f"Most likely: {top['disease']}")
        st.metric("Probability", f"{top['probability']:.1%}")

        st.write("**Full ranking:**")
        for r in result["results"]:
            st.write(f"- {r['disease']}: {r['probability']:.1%}")

        st.markdown("**Explanation (RAG-grounded):**")
        st.write(result["explanation"])

        st.caption("⚠️ Not a medical diagnosis. Consult a doctor for confirmation.")

        if config.FIREBASE_ENABLED and user.get("uid") != "demo-user":
            from core.firebase_auth import log_screening_result
            log_screening_result(user["uid"], "symptom_checker", top["disease"], top["probability"])
            st.caption("✅ Saved to your history.")
