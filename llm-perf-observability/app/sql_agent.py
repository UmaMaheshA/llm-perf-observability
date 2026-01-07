import requests, json, re

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3:8b"

def detect_intent(question: str):
    q = question.lower().strip()

    # ---------- HARD ROUTING (deterministic, no LLM randomness) ----------

    # Full report
    if any(k in q for k in ["last run details","full report","complete report","full results","complete results"]):
        return {"intent":"aggregate_full_table","run_window":"last_1","metrics":[]}

    # Ranking / Highest / Slowest
    if any(k in q for k in ["highest","top","slowest"]):
        if "p99" in q: return {"intent":"top_slow_txns","metrics":["p99"],"run_window":"last_1","limit":10}
        if "p95" in q: return {"intent":"top_slow_txns","metrics":["p95"],"run_window":"last_1","limit":10}
        if "p90" in q: return {"intent":"top_slow_txns","metrics":["p90"],"run_window":"last_1","limit":10}
        if "throughput" in q: return {"intent":"top_slow_txns","metrics":["throughput"],"run_window":"last_1","limit":10}
        if "error" in q: return {"intent":"top_slow_txns","metrics":["error_pct"],"run_window":"last_1","limit":10}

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
Return ONLY valid JSON.

Schema:
{{
  "intent": string,
  "run_window": string,
  "metrics": [],
  "transaction": string,
  "limit": number
}}

Rules:
If user mentions compare → intent = compare_runs
If user mentions trend → intent = multi_run_trend
Else → intent = run_summary

Metric mapping:
average/response → avg_rt
p90/p95/p99 → same
throughput → throughput
error → error_pct

Extract transaction name if mentioned.
Extract N as limit if mentioned.

Question: {question}
"""
    r = requests.post(OLLAMA_URL, json={"model": MODEL, "prompt": prompt, "stream": False})
    raw = r.json().get("response","")
    m = re.search(r"\{.*\}", raw, re.S)
    try:
        return json.loads(m.group())
    except:
        return {"intent":"run_summary","metrics":["avg_rt"],"run_window":"last_1"}
