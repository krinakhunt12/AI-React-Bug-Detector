# AI Bug Detector for React Apps

An automated tool for statically analyzing React codebases to find bugs, anti-patterns, and performance problems — with optional AI-powered suggestions and structured reports.

---

## Overview

AI Bug Detector scans JavaScript and TypeScript React projects and reports issues such as incorrect hook usage, missing dependencies, potential null/undefined access, inefficient renders, and more. It combines AST-based rules with optional LLM suggestions to provide actionable fixes.

---

## Features

- Language support: `.js`, `.jsx`, `.ts`, `.tsx`
- Static analysis via AST (and optional Tree-sitter parsing)
- Rule engine detecting common React problems (hooks, keys, state updates)
- Performance checks for expensive computations and unnecessary re-renders
- AI suggestions for remediation (LLM integration optional)
- Project upload (ZIP) and whole-repo scanning
- Report generation in JSON with severity levels

---

## Architecture

Frontend (optional React UI)
→ FastAPI backend
→ File Processor (unzip, filter)
→ Parser (AST / Tree-sitter)
→ Rule Engine (detectors)
→ AI Engine (suggestions)
→ Report Generator (JSON)

---

## Quickstart (Local)

1. Create & activate a Python virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies

```powershell
pip install -r requirements.txt
```

3. Run the API server (development)

```powershell
uvicorn app.main:app --reload --port 8000
```

4. Open the frontend (if present) or use `curl` / Postman to call the API.

---

## API

POST /analyze

- Accepts: form-data with a `file` field containing a `.zip` of the React project
- Returns: JSON report with issues, severity, file, line, message, and optional suggestion

Example request (curl):

```bash
curl -X POST "http://localhost:8000/analyze" -F "file=@my-react.zip"
```

Example response (abbreviated):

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
          "message": "Missing dependency 'fetchData' in useEffect",
          "suggestion": "Add 'fetchData' to the dependency array"
        }
      ]
    }
  ]
}
```

---

## Detection Rules (examples)

- useEffect missing dependency
  - Detect when functions or props referenced inside `useEffect` are missing from its dependency array.
- Infinite re-render
  - Detect calls to state setters directly in render or without guards.
- Unsafe null access
  - Detect property access (e.g., `user.name`) without null checks when `user` can be undefined.
- Missing `key` in lists
  - Detect `.map()` results rendered into lists without `key` props.

Each rule includes: `type`, `severity` (`critical|warning|info`), `line`, `message`, and `suggestion`.

---

## Report Schema

Top-level report is an array of file reports. Each file report object:

- `file`: path (string)
- `issues`: array of issue objects

Issue object:
- `type`: string
- `severity`: string
- `line`: integer
- `message`: string
- `suggestion`: string (optional)

---

## Project Layout (recommended)

```
ai-bug-detector/
├── app/
│   ├── main.py           # FastAPI app entrypoint
│   ├── routes/
│   │   └── analyze.py    # /analyze endpoint
│   ├── services/
│   │   ├── file_service.py
│   │   ├── parser.py
│   │   ├── detector.py
│   │   ├── ai_engine.py
│   │   └── report.py
│   ├── models/
│   │   └── schema.py
│   └── utils/
│       └── helpers.py
├── uploads/               # temporary uploaded zips
├── reports/               # output JSON reports
├── requirements.txt
└── README.md
```

---

## Development notes

- Use AST-based checks for lightweight static analysis; integrate Tree-sitter for more robust JS/TS parsing.
- Keep rule detectors small and testable — one detector per rule.
- Provide an option to enable/disable AI suggestions to control cost and privacy.

---

## Testing

- Add unit tests for each detector in `tests/` and run with `pytest`.

```powershell
pip install -r requirements-dev.txt
pytest -q
```

---

## Contribution

Contributions welcome — please open issues or PRs. Follow the repo's coding standards and add tests for new detectors.

---

## License

MIT License

---

