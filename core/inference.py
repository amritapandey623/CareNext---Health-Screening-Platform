"""
Model loading + prediction layer.
Two models:
  1. Skin condition classifier (CNN, PyTorch/EfficientNet, image input)
  2. Symptom checker (RandomForest, scikit-learn, tabular input)

Both fall back to a clearly-labeled demo mode if trained weights are not
found, so the app is always runnable end-to-end (see README "Step 0: demo mode").
"""
import json
import random
import numpy as np

from core import config

# ---------------- Skin model ----------------

_skin_model_cache = None
_skin_classes_cache = None

DEMO_SKIN_CLASSES = ["Melanoma", "Eczema", "Psoriasis", "Acne", "Fungal Infection", "Normal"]


def load_skin_model():
    global _skin_model_cache, _skin_classes_cache
    if _skin_model_cache is not None:
        return _skin_model_cache, _skin_classes_cache

    if not config.SKIN_MODEL_TRAINED:
        # Demo mode: no trained weights yet.
        _skin_model_cache = "DEMO"
        _skin_classes_cache = DEMO_SKIN_CLASSES
        return _skin_model_cache, _skin_classes_cache

    import torch
    from torchvision import models

    with open(config.SKIN_CLASSES_PATH) as f:
        classes = json.load(f)

    model = models.efficientnet_b0(weights=None)
    model.classifier[1] = torch.nn.Linear(model.classifier[1].in_features, len(classes))
    model.load_state_dict(torch.load(config.SKIN_MODEL_PATH, map_location="cpu"))
    model.eval()

    _skin_model_cache = model
    _skin_classes_cache = classes
    return model, classes


def predict_skin(model, classes, img_array: np.ndarray) -> dict:
    if model == "DEMO":
        # Deterministic-ish pseudo prediction so the UI/UX can be demoed
        # without a trained model. Clearly flagged as demo output.
        probs = np.random.dirichlet(np.ones(len(classes)) * 2)
        top_idx = int(np.argmax(probs))
        return {
            "condition": classes[top_idx],
            "confidence": float(probs[top_idx]),
            "all_probs": {classes[i]: float(probs[i]) for i in range(len(classes))},
            "demo_mode": True,
        }

    import torch
    import torch.nn.functional as F
    from torchvision import transforms
    from PIL import Image

    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])
    pil_img = Image.fromarray(img_array)
    tensor = transform(pil_img).unsqueeze(0)

    with torch.no_grad():
        output = model(tensor)
        probs = F.softmax(output, dim=1)[0]

    top_idx = int(torch.argmax(probs))
    return {
        "condition": classes[top_idx],
        "confidence": float(probs[top_idx]),
        "all_probs": {classes[i]: float(probs[i]) for i in range(len(classes))},
        "demo_mode": False,
    }


# ---------------- Symptom checker model ----------------

DEMO_DISEASES = ["Flu", "Common Cold", "COVID-19", "Migraine", "Food Poisoning", "Allergic Reaction"]


def predict_symptoms(symptom_dict: dict) -> list[dict]:
    if not config.SYMPTOM_MODEL_TRAINED:
        # Demo mode: rank diseases by naive overlap with a few keyword symptoms.
        weights = {d: random.random() for d in DEMO_DISEASES}
        active = sum(symptom_dict.values())
        for d in weights:
            weights[d] += active * random.random() * 0.1
        total = sum(weights.values())
        results = [{"disease": d, "probability": w / total, "demo_mode": True} for d, w in weights.items()]
        return sorted(results, key=lambda x: -x["probability"])

    import joblib

    model = joblib.load(config.SYMPTOM_MODEL_PATH)
    columns = joblib.load(config.SYMPTOM_COLUMNS_PATH)
    vector = [symptom_dict.get(col, 0) for col in columns]
    probs = model.predict_proba([vector])[0]
    classes = model.classes_
    results = sorted(zip(classes, probs), key=lambda x: -x[1])
    return [{"disease": d, "probability": float(p), "demo_mode": False} for d, p in results]
