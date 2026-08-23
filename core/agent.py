"""
Agent orchestration layer.
This is the "agentic" piece: instead of one raw model call, each analysis
runs a small decision pipeline —
    quality gate -> model inference -> RAG-grounded explanation -> urgency call
and can short-circuit (e.g. ask the user to retake a photo) at any step.
"""
from core.preprocessing import load_image_from_upload, check_image_quality, preprocess_for_model
from core.inference import load_skin_model, predict_skin, predict_symptoms
from core.rag import retrieve_context, generate_explanation
from core.labels import to_full_name, is_high_risk
from core.mental_health import predict_mental_health_score, interpret_score, urgency_for_score
from core.health_metrics import calculate_bmi, bmi_category


def decide_urgency(full_condition_name: str, confidence: float) -> str:
    if is_high_risk(full_condition_name) and confidence > 0.5:
        return "🔴 High priority — consult a doctor promptly"
    elif confidence < 0.4:
        return "🟡 Low confidence — consider retaking the photo or consulting a doctor"
    else:
        return "🟢 Monitor symptoms; consult a doctor if it worsens or persists"


def run_skin_analysis(uploaded_file) -> dict:
    img = load_image_from_upload(uploaded_file)

    # Step 1: quality gate — agent decides whether to even bother calling the model
    issues = check_image_quality(img)
    if issues:
        return {"status": "retry", "issues": issues}

    # Step 2: CV/ML prediction
    processed = preprocess_for_model(img)
    model, classes = load_skin_model()
    prediction = predict_skin(model, classes, processed)

    # Translate the raw model code (e.g. "nv") to a full readable name
    # (e.g. "Melanocytic Nevus") for display, RAG lookup, and urgency logic.
    full_name = to_full_name(prediction["condition"])
    prediction["condition_full_name"] = full_name

    # Step 3: RAG-grounded explanation — searched by full name so it matches
    # the knowledge base files (e.g. melanocytic_nevus.txt) regardless of
    # which short code the model itself outputs.
    context = retrieve_context(full_name)
    explanation = generate_explanation(full_name, prediction["confidence"], context)

    # Step 4: urgency decision
    urgency = decide_urgency(full_name, prediction["confidence"])

    return {
        "status": "ok",
        "prediction": prediction,
        "explanation": explanation,
        "urgency": urgency,
    }


def run_symptom_check(symptom_dict: dict) -> dict:
    results = predict_symptoms(symptom_dict)
    if not results:
        return {"status": "retry", "issues": ["Please select at least one symptom."]}

    top = results[0]
    context = retrieve_context(top["disease"])
    explanation = generate_explanation(top["disease"], top["probability"], context)

    return {
        "status": "ok",
        "results": results,
        "top_prediction": top,
        "explanation": explanation,
    }


def run_mental_health_check(features: dict) -> dict:
    """features: Age, Gender, Country, Academic_Level, Most_Used_Platform,
    Purpose_Of_Use, Avg_Daily_Usage_Hours, Daily_Unlocks, Study_Hours,
    Physical_Activity_Hours, Sleep_Hours_Per_Night, Stress_Level"""
    prediction = predict_mental_health_score(features)
    interpretation = interpret_score(prediction["score"])
    urgency = urgency_for_score(prediction["score"])

    query = f"mental wellness {interpretation['band'].lower()}"
    context = retrieve_context(query)
    explanation = generate_explanation(query, prediction["score"] / 10, context)

    return {
        "status": "ok",
        "score": prediction["score"],
        "band": interpretation["band"],
        "demo_mode": prediction["demo_mode"],
        "urgency": urgency,
        "explanation": explanation,
    }


def run_obesity_check(weight_kg: float, height_cm: float) -> dict:
    if weight_kg <= 0 or height_cm <= 0:
        return {"status": "retry", "issues": ["Please enter valid weight and height values."]}

    bmi = calculate_bmi(weight_kg, height_cm)
    category = bmi_category(bmi)

    context = retrieve_context(category if category == "Obese" else "obesity BMI")
    explanation = generate_explanation(category, 1.0, context)

    if category == "Obese":
        urgency = "🔴 Consider discussing weight management with a doctor or dietitian."
    elif category == "Overweight":
        urgency = "🟡 Some lifestyle adjustments may help move toward a healthier range."
    elif category == "Underweight":
        urgency = "🟡 Being underweight also carries health considerations — a doctor can advise."
    else:
        urgency = "🟢 BMI is within the normal range."

    return {
        "status": "ok",
        "bmi": bmi,
        "category": category,
        "urgency": urgency,
        "explanation": explanation,
    }