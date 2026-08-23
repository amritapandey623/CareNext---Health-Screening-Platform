"""
OpenCV preprocessing layer.
Handles: loading uploaded images, quality checks (blur/brightness),
resizing/normalizing for model input, and video frame extraction.
"""
import cv2
import numpy as np


def load_image_from_upload(uploaded_file) -> np.ndarray:
    """Convert a Streamlit UploadedFile into an OpenCV BGR image array."""
    uploaded_file.seek(0)
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError("Could not decode image. Please upload a valid JPG/PNG file.")
    return img


def check_image_quality(img: np.ndarray) -> list[str]:
    """Reject blurry / too dark / overexposed images before running a model."""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur_score = cv2.Laplacian(gray, cv2.CV_64F).var()
    brightness = float(np.mean(gray))

    issues = []
    if blur_score < 80:
        issues.append(f"Image looks blurry (sharpness score: {blur_score:.1f}). Please retake with a steady hand.")
    if brightness < 40:
        issues.append("Image is too dark. Try again in better lighting.")
    if brightness > 225:
        issues.append("Image is overexposed. Reduce flash/direct light.")
    return issues


def preprocess_for_model(img: np.ndarray, size=(224, 224)) -> np.ndarray:
    """Resize + convert BGR->RGB. Normalization for the specific model
    happens in inference.py so this stays reusable across models."""
    resized = cv2.resize(img, size)
    rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
    return rgb


def save_uploaded_video(uploaded_file, dest_path: str) -> str:
    uploaded_file.seek(0)
    with open(dest_path, "wb") as f:
        f.write(uploaded_file.read())
    return dest_path


def extract_video_frames(video_path: str, every_n: int = 15, max_frames: int = 24) -> list[np.ndarray]:
    """Sample frames evenly from a video for pose/posture analysis."""
    cap = cv2.VideoCapture(video_path)
    frames = []
    count = 0
    while cap.isOpened() and len(frames) < max_frames:
        ret, frame = cap.read()
        if not ret:
            break
        if count % every_n == 0:
            frames.append(frame)
        count += 1
    cap.release()
    return frames
