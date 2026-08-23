"""
Deterministic health metric calculations. These use established medical
formulas (not ML) since BMI, calorie needs, and sleep targets have known,
standardized calculations — no model training needed for this part.
"""

# ---------------- BMI ----------------

def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    height_m = height_cm / 100
    return round(weight_kg / (height_m ** 2), 1)


def bmi_category(bmi: float) -> str:
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


# ---------------- Calorie needs (Mifflin-St Jeor) ----------------

ACTIVITY_MULTIPLIERS = {
    "Sedentary (little/no exercise)": 1.2,
    "Light (1-3 days/week)": 1.375,
    "Moderate (3-5 days/week)": 1.55,
    "Active (6-7 days/week)": 1.725,
    "Very Active (physical job + training)": 1.9,
}


def calculate_bmr(weight_kg: float, height_cm: float, age: int, gender: str) -> float:
    """Mifflin-St Jeor equation — the current standard, more accurate
    than the older Harris-Benedict formula. Requires gender because male
    and female bodies have different average lean-mass ratios at the
    same weight/height, which changes resting metabolic rate."""
    base = 10 * weight_kg + 6.25 * height_cm - 5 * age
    return base + 5 if gender == "Male" else base - 161


def calculate_tdee(bmr: float, activity_level: str) -> float:
    """Total Daily Energy Expenditure — the calories needed to maintain
    current weight at the given activity level."""
    multiplier = ACTIVITY_MULTIPLIERS.get(activity_level, 1.2)
    return round(bmr * multiplier)


# ---------------- Sleep recommendations ----------------
# Based on CDC / National Sleep Foundation age-based guidelines.

def sleep_recommendation_hours(age: int) -> tuple[float, float]:
    if age < 18:
        return (8.0, 10.0)
    elif age <= 64:
        return (7.0, 9.0)
    else:
        return (7.0, 8.0)


def sleep_feedback(actual_hours: float, age: int) -> str:
    low, high = sleep_recommendation_hours(age)
    if actual_hours < low:
        return f"Below the recommended {low}-{high}h range — you may be under-sleeping."
    elif actual_hours > high:
        return f"Above the typical {low}-{high}h range — occasionally fine, but consistently oversleeping can also affect health."
    else:
        return f"Within the recommended {low}-{high}h range — good sleep duration."
