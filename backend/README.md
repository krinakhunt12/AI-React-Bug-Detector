# AI Bug Detector — Backend

FastAPI backend for static analysis of React/TypeScript codebases.

---

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

---

## Run (development)

```powershell
uvicorn app.main:app --reload --port 8000
```

API docs available at: http://localhost:8000/docs

---

## Environment Variables

Copy `.env` and fill in your values:

| Variable                 | Description                                  | Default       |
|--------------------------|----------------------------------------------|---------------|
| `ANTHROPIC_API_KEY`      | Anthropic API key for AI suggestions         | —             |
| `AI_SUGGESTIONS_ENABLED` | Master switch for AI suggestions             | `true`        |
| `PORT`                   | Server port                                  | `8000`        |
| `ENVIRONMENT`            | `development` or `production`                | `development` |
| `UPLOAD_DIR`             | Temp directory for uploaded ZIPs             | `uploads`     |
| `REPORTS_DIR`            | Output directory for JSON reports            | `reports`     |
| `ALLOWED_ORIGINS`        | Comma-separated CORS origins                 | `localhost`   |

---

## API

### `POST /api/analyze`

**Query params:**
- `ai_suggestions` (bool, default `false`) — enable LLM fix suggestions

**Body:** `multipart/form-data` with a `file` field containing a `.zip` of the React project.

**Example:**
```bash
curl -X POST "http://localhost:8000/api/analyze?ai_suggestions=false" \
  -F "file=@my-react-app.zip"
```

**Response:**
```json
{
  "status": "success",
  "report": [
    {
      "file": "src/App.jsx",
      "issues": [
        {
          "type": "useEffect-missing-dependency",
          "severity": "warning",
          "line": 34,
          "message": "Possible missing dependency 'fetchData' in useEffect",
          "suggestion": "Add 'fetchData' to the useEffect dependency array..."
        }
      ]
    }
  ]
}
```

---

## Detection Rules

| Rule                        | Type                          | Severity   |
|-----------------------------|-------------------------------|------------|
| useEffect missing dep       | `useEffect-missing-dependency`| warning    |
| Infinite re-render          | `infinite-rerender`           | critical   |
| Unsafe null/undefined access| `unsafe-null-access`          | warning    |
| Missing key in list         | `missing-key-in-list`         | warning    |

---

## Project Structure

```
app/
├── main.py               # FastAPI entrypoint
├── routes/analyze.py     # POST /api/analyze
├── services/
│   ├── file_service.py   # ZIP handling
│   ├── parser.py         # Source → ParsedFile
│   ├── detector.py       # Orchestrator
│   ├── ai_engine.py      # LLM suggestions
│   └── report.py         # Final report builder
├── detectors/            # One file per rule
├── models/schema.py      # Pydantic models
└── utils/helpers.py      # Shared utilities
```

---

## Testing

```powershell
pip install -r requirements-dev.txt
pytest -q
```

---

## Adding a New Detector

1. Create `app/detectors/my_rule.py` with a `detect(parsed_file: dict) -> list[dict]` function.
2. Use `make_issue(...)` from `app.utils.helpers`.
3. Import and register it in `app/services/detector.py`.
4. Add tests in `tests/test_my_rule.py`.

---

## License

MIT
