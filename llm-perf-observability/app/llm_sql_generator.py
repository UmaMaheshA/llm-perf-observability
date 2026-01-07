from app.llm_client import generate_text

def question_to_sql(question: str) -> str:
    prompt = f"""
You are an expert Postgres SQL generator.

You are allowed to use ONLY the exact columns listed below.
NEVER invent any other column.

Tables:

jmeter_results.test_run(
    test_run_id,
    test_name,
    test_type,
    environment,
    start_time,
    end_time
)

jmeter_results.aggregate_metrics(
    test_run_id,
    transaction_name,
    sample_count,
    avg_response_time,
    p90,
    p95,
    p99,
    min_response_time,
    max_response_time,
    error_pct,
    throughput
)

STRICT RULES:
- Use ONLY above columns
- Never invent columns
- "different response times" means GROUP BY tr.test_type and show AVG(am.avg_response_time)
- "last N" means ORDER BY tr.start_time DESC LIMIT N
- Use table aliases: jmeter_results.aggregate_metrics AS am, jmeter_results.test_run AS tr
- Columns from test_run (test_name, test_type, environment, start_time, end_time) MUST use alias tr
- Columns from aggregate_metrics MUST use alias am
- environment exists ONLY in test_run
- performance metrics exist ONLY in aggregate_metrics
- When environment is requested, ALWAYS JOIN on am.test_run_id = tr.test_run_id
- NEVER use placeholder values
- Only SELECT queries
- Always use full schema names
- If query is selecting TOP / WORST / BEST / MIN / MAX row with ORDER BY + LIMIT, DO NOT use GROUP BY or aggregate functions.
- "highest throughput" means ORDER BY am.throughput DESC
- "lowest throughput" means ORDER BY am.throughput ASC
- If using aggregate functions, ALWAYS GROUP BY non-aggregated columns
- Always add LIMIT 50
- No explanation
- No markdown



Question:
{question}
"""
    return generate_text(prompt).strip()