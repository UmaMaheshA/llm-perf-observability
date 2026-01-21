# AI Performance Observability Platform

## Quick Reference - Running the Project

### Terminal 1: Start Ollama (Local LLM)
```bash
ollama serve
```

### Terminal 2: Start Backend API Server
```bash
cd /Users/umamahesha/Documents/AI_performanceEngineering/LLM_test/llm-perf-observability
source .venv/bin/activate
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

### Terminal 3: Start Web Server
```bash
cd /Users/umamahesha/Documents/AI_performanceEngineering/LLM_test/llm-perf-observability/web
python3 -m http.server 8080
```

### Access in Browser
```
http://localhost:8080
```

---

**Note:** All three services must be running simultaneously for the application to work.
