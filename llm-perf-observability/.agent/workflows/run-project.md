---
description: How to run the AI Performance Observability Platform
---

# Running the AI Performance Observability Platform

This guide will walk you through setting up and running the LLM Performance Observability project.

## Prerequisites

Before you begin, ensure you have:
- Python 3.8 or higher installed
- pip (Python package manager)
- A Google AI API key (for Gemini LLM integration)

## Step 1: Set Up Python Virtual Environment

Navigate to the project directory and create a virtual environment:

```bash
cd /Users/umamahesha/Documents/AI_performanceEngineering/LLM_test/llm-perf-observability
python3 -m venv .venv
```

## Step 2: Activate Virtual Environment

Activate the virtual environment:

```bash
source .venv/bin/activate
```

You should see `(.venv)` prefix in your terminal prompt.

## Step 3: Install Dependencies

Install all required Python packages:

```bash
pip install -r requirements.txt
```

This will install:
- `fastapi` - Web framework for the API
- `uvicorn` - ASGI server
- `requests` - HTTP library
- `pandas` - Data manipulation
- `psycopg2` - PostgreSQL adapter (if using PostgreSQL)

## Step 4: Set Up Environment Variables

Create a `.env` file or export the Google AI API key:

```bash
export GOOGLE_API_KEY="your-google-api-key-here"
```

**Important**: Replace `your-google-api-key-here` with your actual Google AI API key. You can get one from [Google AI Studio](https://makersuite.google.com/app/apikey).

## Step 5: Verify Database Connection

The project uses a SQLite database (`jmeter_results.db`) located at:
```
/Users/umamahesha/Documents/AI_performanceEngineering/LLM_test/jmeter_results.db
```

Ensure this database file exists and contains performance test data.

## Step 6: Start the Backend Server

Run the FastAPI server using uvicorn:

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Options explained:
- `--reload`: Auto-reload on code changes (useful for development)
- `--host 127.0.0.1`: Run on localhost
- `--port 8000`: Use port 8000

You should see output like:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

## Step 7: Open the Web Interface

Open the web interface in your browser:

1. Navigate to the `web` directory in a file browser
2. Open `index.html` directly in your browser, OR
3. Use a simple HTTP server:

```bash
cd web
python3 -m http.server 8080
```

Then open: `http://localhost:8080/index.html`

## Step 8: Using the Application

1. **Ask Questions**: Use the input field to ask natural language questions about your performance test data
   - Example: "Show top 10 slow APIs in last run"
   - Example: "Compare p90 for last 2 runs"
   - Example: "Which APIs are risky in last run"

2. **View Results**: The application will:
   - Display data in a table format
   - Generate charts automatically
   - Provide AI-powered analysis insights

3. **Question Library**: Hover near the left edge of the screen to open the question library with pre-built queries

## API Endpoints

The backend provides these endpoints:

- `POST /ask` - Submit a natural language query
  - Request body: `{"prompt": "your question here"}`
  - Returns: `{"data": [...], "sql": "...", "intent": "..."}`

- `POST /analyze` - Get AI analysis of results
  - Request body: `{"rows": [...], "columns": [...], "question": "..."}`
  - Returns: Streaming text analysis

## Troubleshooting

### Server won't start
- Check if port 8000 is already in use: `lsof -i :8000`
- Kill the process if needed: `kill -9 <PID>`

### Database errors
- Verify the database path in `app/db/db_connector.py`
- Ensure the database file exists and is readable

### API key errors
- Verify your `GOOGLE_API_KEY` is set correctly
- Check the key is valid in Google AI Studio

### CORS errors in browser
- Ensure the backend server is running on `http://127.0.0.1:8000`
- Check browser console for specific error messages

## Stopping the Application

To stop the backend server:
1. Press `CTRL+C` in the terminal where uvicorn is running
2. Deactivate the virtual environment: `deactivate`

## Development Mode

For development with auto-reload:

```bash
# Terminal 1: Backend with auto-reload
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

# Terminal 2: Frontend with live server
cd web
python3 -m http.server 8080
```

## Project Structure

```
llm-perf-observability/
├── app/                    # Backend Python code
│   ├── main.py            # FastAPI application entry point
│   ├── llm_client.py      # LLM integration
│   ├── sql_agent.py       # SQL generation logic
│   ├── analytics_engine.py # Query processing
│   └── ...
├── web/                   # Frontend
│   └── index.html        # Web UI
├── requirements.txt      # Python dependencies
└── run.py               # Alternative entry point
```

## Next Steps

- Explore the question library for sample queries
- Review the code in `app/` to understand the architecture
- Check the database schema to understand available metrics
- Customize the UI in `web/index.html` as needed
