from app.sql_agent import detect_intent

FULL_TRIGGERS = [
    "run details",
    "test run details",
    "full report",
    "complete report",
    "complete results",
    "full results",
    "entire run",
    "all results",
    "all details",
    "all metrics",
    "full table",
    "complete table"
]

def ask_llm(question: str):
    q = question.lower().strip()

    # Only fire full-table intent on explicit full-report style queries
    for t in FULL_TRIGGERS:
        if t in q:
            return {
                "intent": "aggregate_full_table",
                "run_window": "last_1",
                "metrics": []
            }

    return detect_intent(question)
