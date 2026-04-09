# AI Bug Detector — Frontend

React + TypeScript + Vite + Tailwind CSS frontend for the AI Bug Detector.

---

## Tech Stack

| Tool        | Purpose                        |
|-------------|--------------------------------|
| React 18    | UI framework                   |
| TypeScript  | Type safety                    |
| Vite 5      | Build tool & dev server        |
| Tailwind 3  | Utility-first CSS              |
| Axios       | HTTP client                    |
| Lucide React| Icon library                   |

---

## Setup

```bash
npm install
```

---

## Development

```bash
npm run dev
```

Runs at http://localhost:5173  
Proxies `/api/*` → `http://localhost:8000` (backend must be running)

---

## Build

```bash
npm run build     # TypeScript check + Vite production build
npm run preview   # Preview the production build locally
```

---

## Environment Variables

| Variable                     | Description                       | Default                  |
|------------------------------|-----------------------------------|--------------------------|
| `VITE_API_BASE_URL`          | Backend base URL                  | `http://localhost:8000`  |
| `VITE_AI_SUGGESTIONS_DEFAULT`| Default AI toggle state           | `false`                  |

---

## Project Structure

```
src/
├── api/
│   └── analyzeApi.ts          # POST /api/analyze call
├── components/
│   ├── Uploader/
│   │   └── Uploader.tsx       # Drag-and-drop ZIP upload + AI toggle
│   ├── Report/
│   │   ├── ReportView.tsx     # Summary stats + file list
│   │   ├── FileReport.tsx     # Per-file collapsible section
│   │   └── IssueCard.tsx      # Individual issue row
│   ├── Filters/
│   │   └── SeverityFilter.tsx # critical/warning/info chips
│   └── common/
│       ├── Badge.tsx          # Severity badge
│       ├── Loader.tsx         # Scanning animation
│       └── ErrorBanner.tsx    # Error display
├── hooks/
│   └── useAnalyze.ts          # Upload state machine
├── types/
│   └── report.ts              # TypeScript interfaces
├── utils/
│   └── severity.ts            # Color/label/sort helpers
└── styles/
    └── global.css             # Tailwind directives + base styles
```

---

## Features

- **Drag & drop** or click-to-browse ZIP upload
- **AI Suggestions toggle** — sends `?ai_suggestions=true` to the backend
- **Live severity filter** — filter by critical / warning / info
- **Expandable issues** — click any issue to see the AI suggestion
- **Summary stats** — files scanned, issue counts per severity, elapsed time
- **Responsive** — works on mobile and desktop

---

## License

MIT
