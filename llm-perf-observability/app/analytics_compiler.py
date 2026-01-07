from app.metrics_registry import METRICS
from app.window_resolver import resolve_window

TXN_ORDER = "CAST(regexp_replace(transaction_name, '\\D', '', 'g') AS INT)"

def normalize_metrics_list(metrics):
    if not metrics:
        return []
    if isinstance(metrics, list):
        return [m for m in metrics if isinstance(m, str)]
    if isinstance(metrics, str):
        return [metrics]
    return []

def compile_sql(dsl: dict) -> str:
    intent = dsl.get("intent", "run_summary")
    where = resolve_window(dsl.get("run_window", "last_1"))

    metrics_list = normalize_metrics_list(dsl.get("metrics"))

    # FULL LAST RUN KPI TABLE
    if intent == "aggregate_full_table":
        return f"""
        SELECT *
        FROM jmeter_results.aggregate_metrics
        WHERE test_run_id = (SELECT MAX(test_run_id) FROM jmeter_results.aggregate_metrics)
        ORDER BY {TXN_ORDER};
        """

    # KPI DASHBOARD SUMMARY
    if intent == "run_summary":
        metrics = metrics_list or ["avg_rt","p95","p99","error_pct","throughput"]
        select_exprs = []

        for m in metrics:
            if m in METRICS:
                select_exprs.append(f"{METRICS[m]} AS {m}")

        if not select_exprs:
            select_exprs.append("avg_response_time AS avg_rt")

        return f"""
        SELECT transaction_name, {", ".join(select_exprs)}
        FROM jmeter_results.aggregate_metrics
        WHERE {where}
        ORDER BY {TXN_ORDER};
        """

    # TOP METRIC RANKING
    if intent == "top_slow_txns":
        m = (metrics_list[:1] or ["p95"])[0]
        if m not in METRICS:
            m = "p95"
        limit = dsl.get("limit", 10)

        return f"""
        SELECT transaction_name, {METRICS[m]} AS {m}
        FROM jmeter_results.aggregate_metrics
        WHERE {where}
        ORDER BY CAST({METRICS[m]} AS DOUBLE PRECISION) DESC,
                 {TXN_ORDER}
        LIMIT {limit};
        """

    # COMPARE RUNS
    if intent == "compare_runs":
        m = (metrics_list[:1] or ["p95"])[0]
        if m not in METRICS:
            m = "p95"

        return f"""
        SELECT transaction_name,
               MAX(CASE WHEN test_run_id=(SELECT MAX(test_run_id) FROM jmeter_results.aggregate_metrics) THEN {METRICS[m]} END) last_run,
               MAX(CASE WHEN test_run_id=(SELECT MAX(test_run_id)-1 FROM jmeter_results.aggregate_metrics) THEN {METRICS[m]} END) prev_run
        FROM jmeter_results.aggregate_metrics
        GROUP BY transaction_name
        ORDER BY {TXN_ORDER};
        """

    # TRANSACTION HISTORY
    if intent == "txn_history":
        txn = dsl.get("transaction")
        m = (metrics_list[:1] or ["avg_rt"])[0]
        if m not in METRICS:
            m = "avg_rt"
        limit = dsl.get("limit", 10)

        return f"""
        SELECT test_run_id, {METRICS[m]} AS {m}
        FROM jmeter_results.aggregate_metrics
        WHERE transaction_name = '{txn}'
        ORDER BY test_run_id DESC
        LIMIT {limit};
        """

    # TRENDING
    if intent == "multi_run_trend":
        m = (metrics_list[:1] or ["avg_rt"])[0]
        if m not in METRICS:
            m = "avg_rt"

        return f"""
        SELECT test_run_id, {METRICS[m]} AS {m}
        FROM jmeter_results.aggregate_metrics
        WHERE {where}
        ORDER BY test_run_id;
        """

    # SAFETY FALLBACK
    return f"""
    SELECT *
    FROM jmeter_results.aggregate_metrics
    WHERE test_run_id = (SELECT MAX(test_run_id) FROM jmeter_results.aggregate_metrics)
    ORDER BY {TXN_ORDER};
    """
