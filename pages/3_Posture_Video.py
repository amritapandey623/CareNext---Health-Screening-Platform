import tempfile
import streamlit as st
from core.guards import require_login
from core.preprocessing import save_uploaded_video, extract_video_frames
from core.pose_analysis import analyze_posture_frames, compute_posture_metrics, MEDIAPIPE_AVAILABLE
from core import config

st.set_page_config(page_title="Posture Video", page_icon="🧍‍♂️")

user = require_login()

st.title("🧍‍♂️ Posture Analysis (Video)")
st.caption("Upload a short video of yourself standing or walking (front-facing, full body visible).")

if not MEDIAPIPE_AVAILABLE:
    st.error("MediaPipe is not installed in this environment. Run: pip install mediapipe")

uploaded_video = st.file_uploader("Upload video", type=["mp4", "mov", "avi"])

if uploaded_video and st.button("Analyze Posture", type="primary", disabled=not MEDIAPIPE_AVAILABLE):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as tmp:
        video_path = save_uploaded_video(uploaded_video, tmp.name)

    with st.spinner("Extracting frames and running pose estimation..."):
        frames = extract_video_frames(video_path)
        keypoints = analyze_posture_frames(frames)
        metrics = compute_posture_metrics(keypoints)

    if "error" in metrics:
        st.warning(metrics["error"])
    else:
        st.success(f"Analyzed {metrics['frames_analyzed']} frames")
        col1, col2 = st.columns(2)
        col1.metric("Avg. shoulder tilt", f"{metrics['avg_shoulder_tilt_deg']}°")
        col2.metric("Avg. hip tilt", f"{metrics['avg_hip_tilt_deg']}°")

        st.write("**Findings:**")
        for flag in metrics["flags"]:
            st.write(f"- {flag}")

        st.caption("⚠️ Not a medical diagnosis. A physiotherapist can give a full postural assessment.")

        if config.FIREBASE_ENABLED and user.get("uid") != "demo-user":
            from core.firebase_auth import log_screening_result
            summary = ", ".join(metrics["flags"])
            log_screening_result(user["uid"], "posture_video", summary, 0.0)
            st.caption("✅ Saved to your history.")
