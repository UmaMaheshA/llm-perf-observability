import requests, json, re

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3:8b"

def detect_intent(question: str):
    q = question.lower().strip()

    # ---------- HARD ROUTING (deterministic, no LLM randomness) ----------

    # Full report
    if any(k in q for k in ["run details","test run details","full report","complete report","full results","complete results","all details","all metrics","full table","complete table"]):
        return {"intent":"aggregate_full_table","run_window":"last_1","metrics":[]}

    # Ranking / Highest / Slowest
    if any(k in q for k in ["highest","top","slowest","slow"]):
        if "p99" in q: return {"intent":"top_slow_txns","metrics":["p99"],"run_window":"last_1","limit":10}
        if "p95" in q: return {"intent":"top_slow_txns","metrics":["p95"],"run_window":"last_1","limit":10}
        if "p90" in q: return {"intent":"top_slow_txns","metrics":["p90"],"run_window":"last_1","limit":10}
        if "throughput" in q: return {"intent":"top_slow_txns","metrics":["throughput"],"run_window":"last_1","limit":10}
        if "error" in q: return {"intent":"top_slow_txns","metrics":["error_pct"],"run_window":"last_1","limit":10}
        # Default to p95 for generic "slow" or "top" queries
        if any(k in q for k in ["api","transaction","txn","slow"]):
            return {"intent":"top_slow_txns","metrics":["p95"],"run_window":"last_1","limit":10}

    # Transaction history (last N runs)
    m = re.search(r"(t\d+[\w_]*)", q)
    n = re.search(r"last (\d+)", q)
    if m and n:
        return {
            "intent":"txn_history",
            "transaction": m.group(1),
            "metrics":["avg_rt"],
            "limit": int(n.group(1))
        }

    # ---------- FALLBACK TO LLM ----------
    prompt = f"""
Return ONLY valid JSON. No explanation.

Schema:
{{
  "intent": string,
  "run_window": string,
  "metrics": ["metric1", "metric2"],
  "transaction": string,
  "limit": number
}}

Intent Rules:
- If user asks for "top", "highest", "slowest", "worst" → intent = "top_slow_txns"
- If user mentions "compare" or "vs" or "difference" → intent = "compare_runs"
- If user mentions "trend" or "over time" or "history" → intent = "multi_run_trend"
- Otherwise → intent = "run_summary"

Metric mapping (use these exact strings):
- "average", "avg", "response time" → "avg_rt"
- "p90" → "p90"
- "p95" → "p95"
- "p99" → "p99"
- "throughput", "tps" → "throughput"
- "error", "error rate" → "error_pct"

IMPORTANT: metrics must be an array of strings like ["avg_rt"] or ["p95", "throughput"]

Extract transaction name if mentioned (e.g., "T01_HomePage").
Extract N as limit if mentioned (e.g., "top 10" → limit: 10).
Default run_window is "last_1".

Question: {question}

Return only the JSON object, nothing else.
"""
    r = requests.post(OLLAMA_URL, json={"model": MODEL, "prompt": prompt, "stream": False})
    raw = r.json().get("response","")
    m = re.search(r"\{.*\}", raw, re.S)
    try:
        return json.loads(m.group())
    except:
        return {"intent":"run_summary","metrics":["avg_rt"],"run_window":"last_1"}
