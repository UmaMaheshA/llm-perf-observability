# app/intelligence/intent_router.py

def classify_intent(question: str) -> str:
    q = question.lower()

    if any(k in q for k in ["health", "slow", "degrade", "issue", "problem", "anomaly"]):
        return "health_analysis"

    if any(k in q for k in ["trend", "increase", "growth", "forecast", "capacity"]):
        return "capacity_forecast"

    if any(k in q for k in ["recommend", "fix", "solution", "improve"]):
        return "recommendation"

    return "raw_sql"
