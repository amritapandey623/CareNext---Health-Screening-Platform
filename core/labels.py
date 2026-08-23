"""
Maps short model output codes to full, human-readable condition names.

The HAM10000 dataset (a common skin-lesion training set) uses short codes
as folder/class names rather than full condition names. This module
translates those codes so the rest of the app (RAG lookups, urgency
decisions, UI display) can work with readable names regardless of which
naming convention the trained model happens to use.

If you train on a dataset with different class names, add them here too —
any code not found in this map is just displayed/searched as-is.
"""

SKIN_LABEL_NAMES = {
    "akiec": "Actinic Keratosis",
    "bcc": "Basal Cell Carcinoma",
    "bkl": "Benign Keratosis",
    "df": "Dermatofibroma",
    "mel": "Melanoma",
    "nv": "Melanocytic Nevus",
    "vasc": "Vascular Lesion",
    # Full-name classes (used if you train on a dataset with these labels
    # directly instead of HAM10000's short codes) map to themselves:
    "Melanoma": "Melanoma",
    "Eczema": "Eczema",
    "Psoriasis": "Psoriasis",
    "Acne": "Acne",
    "Fungal Infection": "Fungal Infection",
    "Normal": "Normal",
}

# Conditions that should always be flagged high-priority regardless of
# which naming convention produced the prediction.
HIGH_RISK_FULL_NAMES = {"Melanoma", "Basal Cell Carcinoma", "Actinic Keratosis", "COVID-19"}


def to_full_name(code: str) -> str:
    """Return the human-readable name for a model output code, or the
    code itself unchanged if no mapping exists."""
    return SKIN_LABEL_NAMES.get(code, code)


def is_high_risk(full_name: str) -> bool:
    return full_name in HIGH_RISK_FULL_NAMES