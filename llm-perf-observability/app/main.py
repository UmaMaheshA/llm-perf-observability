from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from app.llm_client import ask_llm
from app.analytics_engine import execute_intent
from app.stream_analyzer import stream_analysis

app = FastAPI()

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.post("/ask")
def ask(payload: dict):
    return execute_intent(ask_llm(payload["prompt"]))

@app.post("/analyze")
def analyze(payload: dict):
    rows = payload["rows"]
    columns = list(rows[0].keys()) if rows else []
    return StreamingResponse(
        stream_analysis(rows, columns, payload["question"]),
        media_type="text/plain"
    )
