import streamlit as st
from core.guards import require_login
from core.agent import run_skin_analysis
from core import config

st.set_page_config(page_title="Skin Analysis", page_icon="🔬")

user = require_login()

st.title("🔬 Skin Condition Screening")
st.caption("Upload a clear, well-lit photo of the skin area you're concerned about.")

if not config.SKIN_MODEL_TRAINED:
    st.info("Running in **demo mode** — the skin classifier hasn't been trained yet. See README for training steps.")

uploaded_file = st.file_uploader("Upload photo", type=["jpg", "jpeg", "png"])

if uploaded_file:
    st.image(uploaded_file, caption="Uploaded image", width=320)

    if st.button("Analyze", type="primary"):
        with st.spinner("Agent analyzing image..."):
            result = run_skin_analysis(uploaded_file)

        if result["status"] == "retry":
            st.warning("Please fix the following and re-upload:")
            for issue in result["issues"]:
                st.write(f"- {issue}")
        else:
            pred = result["prediction"]
            full_name = pred.get("condition_full_name", pred["condition"])

            if pred.get("demo_mode"):
                st.caption("⚠️ Demo-mode prediction (untrained model) — for UI demonstration only.")

            st.subheader(f"Prediction: {full_name}")
            st.metric("Confidence", f"{pred['confidence']:.1%}")

            st.write("**All class probabilities:**")
            from core.labels import to_full_name
            readable_probs = {to_full_name(k): v for k, v in pred["all_probs"].items()}
            st.bar_chart(readable_probs)

            st.markdown(f"**Urgency:** {result['urgency']}")
            st.markdown("**Explanation (RAG-grounded):**")
            st.write(result["explanation"])

            st.caption("⚠️ Not a medical diagnosis. Consult a dermatologist for confirmation.")

            # Log to Firebase if configured
            if config.FIREBASE_ENABLED and user.get("uid") != "demo-user":
                from core.firebase_auth import log_screening_result
                log_screening_result(user["uid"], "skin_analysis", full_name, pred["confidence"])
                st.caption("✅ Saved to your history.")