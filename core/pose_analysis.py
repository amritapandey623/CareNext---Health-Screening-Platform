"""
Computer-vision posture analysis using MediaPipe Pose.
Extracts joint keypoints per frame and computes simple postural metrics.
"""
import numpy as np

try:
    import mediapipe as mp
    MEDIAPIPE_AVAILABLE = True
except ImportError:
    MEDIAPIPE_AVAILABLE = False

LEFT_SHOULDER, RIGHT_SHOULDER = 11, 12
LEFT_HIP, RIGHT_HIP = 23, 24


def analyze_posture_frames(frames: list[np.ndarray]) -> list[list[tuple]]:
    if not MEDIAPIPE_AVAILABLE:
        return []

    mp_pose = mp.solutions.pose
    pose = mp_pose.Pose(static_image_mode=True)
    keypoints_over_time = []

    for frame in frames:
        rgb = frame[:, :, ::-1]
        results = pose.process(rgb)
        if results.pose_landmarks:
            kp = [(lm.x, lm.y, lm.z) for lm in results.pose_landmarks.landmark]
            keypoints_over_time.append(kp)

    pose.close()
    return keypoints_over_time


def compute_posture_metrics(keypoints_over_time: list[list[tuple]]) -> dict:
    if not MEDIAPIPE_AVAILABLE:
        return {"error": "MediaPipe is not installed in this environment."}

    if not keypoints_over_time:
        return {"error": "No pose detected in the video. Try a clearer, well-lit, full-body video."}

    shoulder_tilts, hip_tilts = [], []
    for kp in keypoints_over_time:
        ls, rs = kp[LEFT_SHOULDER], kp[RIGHT_SHOULDER]
        lh, rh = kp[LEFT_HIP], kp[RIGHT_HIP]
        shoulder_tilts.append(np.degrees(np.arctan2(rs[1] - ls[1], rs[0] - ls[0])))
        hip_tilts.append(np.degrees(np.arctan2(rh[1] - lh[1], rh[0] - lh[0])))

    avg_shoulder_tilt = float(np.mean(shoulder_tilts))
    avg_hip_tilt = float(np.mean(hip_tilts))

    flags = []
    if abs(avg_shoulder_tilt) > 5:
        flags.append("Possible shoulder asymmetry")
    if abs(avg_hip_tilt) > 5:
        flags.append("Possible hip asymmetry")

    return {
        "frames_analyzed": len(keypoints_over_time),
        "avg_shoulder_tilt_deg": round(avg_shoulder_tilt, 2),
        "avg_hip_tilt_deg": round(avg_hip_tilt, 2),
        "flags": flags if flags else ["No major asymmetry detected"],
    }
