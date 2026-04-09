import { AlertTriangle, RotateCcw } from "lucide-react";

interface ErrorBannerProps {
  message: string;
  onRetry?: () => void;
}

export default function ErrorBanner({ message, onRetry }: ErrorBannerProps) {
  return (
    <div className="panel border-critical-border bg-critical-bg p-5 flex items-start gap-4 animate-slide-up">
      <div className="mt-0.5 shrink-0">
        <AlertTriangle className="w-5 h-5 text-critical" />
      </div>
      <div className="flex-1 min-w-0">
        <p className="font-display text-sm text-critical font-semibold mb-0.5">
          Analysis Failed
        </p>
        <p className="font-mono text-xs text-critical/80 break-all">{message}</p>
      </div>
      {onRetry && (
        <button
          onClick={onRetry}
          className="shrink-0 inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg
                     border border-critical-border text-critical text-xs font-body
                     hover:bg-critical/10 transition-colors"
        >
          <RotateCcw className="w-3 h-3" />
          Retry
        </button>
      )}
    </div>
  );
}
