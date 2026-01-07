from typing import Dict, Any
from app.analytics_compiler import compile_sql
from app.metrics_engine import run_sql
from app.metric_normalizer import normalize_metrics
from app.intelligence.anomaly_detector import AnomalyDetector

detector = AnomalyDetector()

def execute_intent(dsl: Dict[str, Any]):
    if not isinstance(dsl, dict):
        return {"error": "Invalid DSL from LLM"}

    dsl = normalize_metrics(dsl)

    # MAIN QUERY
    sql = compile_sql(dsl)
    data = run_sql(sql)

    # If user requested FULL TABLE, do NOT run anomaly logic
    if dsl["intent"] == "aggregate_full_table":
        return {
            "sql": sql,
            "data": data,
            "anomalies": {}
        }

    # Otherwise run anomaly engine
    anomaly_metrics = ["avg_rt","p95","p99","error_pct","throughput"]

    baseline = run_sql(compile_sql({
        "intent":"run_summary",
        "run_window":"last_2",
        "metrics": anomaly_metrics
    }))

    current_for_anomaly = run_sql(compile_sql({
        "intent":"run_summary",
        "run_window":"last_1",
        "metrics": anomaly_metrics
    }))

    anomalies = detector.detect(baseline[0], current_for_anomaly[0]) if baseline and current_for_anomaly else {}

    return {
        "sql": sql,
        "data": data,
        "anomalies": anomalies,
        "chart_metric": (dsl.get("metrics") or ["avg_rt"])[0]
    }
