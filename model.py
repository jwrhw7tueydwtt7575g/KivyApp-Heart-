# model.py
import os
import joblib
from typing import Dict
import numpy as np

MODEL = None
MODEL_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../Heart_attack-Predictor/heart_attack_model.pkl")
)

# Load model
try:
    MODEL = joblib.load(MODEL_PATH)
except Exception as e:
    print("Could not load model.pkl:", e)
    MODEL = None


def predict_risk(features: Dict[str, float]) -> Dict:
    """
    features: dict of feature_name -> numeric value
    returns: { 'risk': float (0..1), 'label': 'Low'|'Medium'|'High' }
    """

    # Define expected keys in the right order
    keys = [
        "age", "sex", "chest_pain", "resting_bp", "cholesterol",
        "fasting_blood_sugar", "resting_ecg", "max_heart_rate",
        "exercise_angina", "oldpeak", "st_slope"
    ]

    vals = np.array([[features.get(k, 0) for k in keys]])

    if MODEL is not None:
        try:
            if hasattr(MODEL, "predict_proba"):
                prob = MODEL.predict_proba(vals)[0][1]
            else:
                prob = float(MODEL.predict(vals)[0])
            risk = float(prob)
        except Exception as e:
            print("Model predict error:", e)
            risk = heuristic(features)
    else:
        risk = heuristic(features)

    # Convert risk to label
    if risk > 0.7:
        label = "High"
    elif risk > 0.35:
        label = "Medium"
    else:
        label = "Low"

    return {"risk": round(risk, 4), "label": label}


def heuristic(features: Dict[str, float]) -> float:
    """Fallback simple heuristic"""
    age = float(features.get("age", 50))
    chol = float(features.get("cholesterol", 200))
    exang = float(features.get("exercise_angina", 0))
    thalach = float(features.get("max_heart_rate", 120))

    score = (
        0.01 * max(0, age - 40)
        + 0.001 * max(0, chol - 150)
        + 0.15 * exang
        + 0.001 * max(0, 180 - thalach)
    )

    return min(0.99, max(0.01, score))
