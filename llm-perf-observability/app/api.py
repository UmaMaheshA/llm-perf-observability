from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.sql_runner import ask_db

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/ask")
def ask(payload: dict):
    df = ask_db(payload["question"])
    return {
        "columns": list(df.columns),
        "rows": df.fillna("").values.tolist()
    }
