import { Bug, Github, Zap } from "lucide-react";
import Uploader from "@/components/Uploader/Uploader";
import ReportView from "@/components/Report/ReportView";
import Loader from "@/components/common/Loader";
import ErrorBanner from "@/components/common/ErrorBanner";
import { useAnalyze } from "@/hooks/useAnalyze";

const FEATURES = [
  { icon: "⚡", label: "useEffect deps" },
  { icon: "∞", label: "Infinite re-renders" },
  { icon: "?.", label: "Null access" },
  { icon: "#", label: "Missing keys" },
];

export default function App() {
  const { status, report, error, fileName, elapsedMs, analyze, fixReport, reset } = useAnalyze();

  const isLoading = status === "uploading" || status === "analyzing";
  const isDone = status === "done";
  const isError = status === "error";

  return (
    <div className="min-h-dvh flex flex-col">
      {/* ── Navbar ── */}
      <header className="sticky top-0 z-50 border-b border-surface-border bg-surface/80 backdrop-blur-md">
        <div className="max-w-4xl mx-auto px-4 h-14 flex items-center justify-between">
          <div className="flex items-center gap-2.5">
            <div className="p-1.5 rounded-lg bg-accent/10 border border-accent/20">
              <Bug className="w-4 h-4 text-accent" />
            </div>
            <span className="font-display text-white text-base font-semibold tracking-tight">
              AI Bug Detector
            </span>
           
          </div>
          <a
            href="https://github.com"
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-1.5 text-xs text-muted hover:text-white transition-colors font-body"
          >
            <Github className="w-4 h-4" />
            <span className="hidden sm:inline">GitHub</span>
          </a>
        </div>
      </header>

      {/* ── Main ── */}
      <main className="flex-1 max-w-4xl mx-auto w-full px-4 py-12">
        {/* Hero — only show when idle */}
        {status === "idle" && (
          <div className="text-center mb-10 animate-fade-in">
            {/* Glow orb */}
            <div className="relative w-16 h-16 mx-auto mb-6">
              <div className="absolute inset-0 rounded-full bg-accent/10 blur-xl" />
              <div className="relative w-full h-full rounded-full bg-surface-raised border border-accent/30
                              flex items-center justify-center shadow-glow">
                <Zap className="w-7 h-7 text-accent" />
              </div>
            </div>

            <h1 className="font-display text-3xl sm:text-4xl text-white mb-3 tracking-tight">
              AI React Bug Detector
            </h1>
            <p className="font-body text-muted text-base max-w-md mx-auto leading-relaxed mb-8">
              Upload your React project as a ZIP and get instant bug detection,
              anti-pattern alerts, and automated AI-powered fixes.
            </p>

            {/* Feature pills */}
            <div className="flex flex-wrap justify-center gap-2 mb-10">
              {FEATURES.map((f) => (
                <span
                  key={f.label}
                  className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full
                             bg-surface-raised border border-surface-border
                             font-body text-sm text-white/80"
                >
                  <span className="font-mono text-accent text-xs">{f.icon}</span>
                  {f.label}
                </span>
              ))}
            </div>
          </div>
        )}

        {/* ── Content states ── */}
        {(status === "idle" || isError) && (
          <div className="flex flex-col gap-5">
            <Uploader onSubmit={analyze} isLoading={isLoading} />
            {isError && error && (
              <ErrorBanner message={error} onRetry={reset} />
            )}
          </div>
        )}

        {isLoading && (
          <div className="panel p-8">
            <Loader message={status === "uploading" ? "Uploading project…" : "Analyzing your project"} />
          </div>
        )}

        {report && (status === "done" || status === "fixing") && (
          <ReportView
            report={report}
            fileName={fileName}
            elapsedMs={elapsedMs}
            onReset={reset}
            onFix={fixReport}
            isFixing={status === "fixing"}
          />
        )}
      </main>

      {/* ── Footer ── */}
      <footer className="border-t border-surface-border py-5 mt-auto">
        <div className="max-w-4xl mx-auto px-4 flex items-center justify-between flex-wrap gap-2">
          <p className="font-mono text-xs text-muted">
            AI React Bug Detector · MIT License
          </p>
          <p className="font-mono text-xs text-muted">
            FastAPI · React · Vite · Tailwind
          </p>
        </div>
      </footer>
    </div>
  );
}
