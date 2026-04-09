import { useState } from "react";
import { ChevronDown, Lightbulb } from "lucide-react";
import type { Issue } from "@/types/report";
import Badge from "@/components/common/Badge";

interface IssueCardProps {
  issue: Issue;
  index: number;
}

export default function IssueCard({ issue, index }: IssueCardProps) {
  const [expanded, setExpanded] = useState(false);

  return (
    <div
      className="border border-surface-border rounded-lg overflow-hidden
                 hover:border-subtle transition-colors duration-150 animate-slide-up"
      style={{ animationDelay: `${index * 0.04}s`, animationFillMode: "forwards", opacity: 0 }}
    >
      {/* Header row */}
      <button
        onClick={() => setExpanded((v) => !v)}
        className="w-full flex items-start gap-3 p-3 text-left hover:bg-surface-overlay transition-colors"
      >
        {/* Line number */}
        <span className="shrink-0 font-mono text-xs text-muted bg-surface-overlay
                         px-1.5 py-0.5 rounded mt-0.5 min-w-[3rem] text-center">
          L{issue.line}
        </span>

        <div className="flex-1 min-w-0">
          <div className="flex items-center gap-2 flex-wrap mb-1">
            <Badge severity={issue.severity} />
            <span className="font-mono text-xs text-muted">{issue.type}</span>
          </div>
          <p className="font-body text-sm text-white/90 leading-snug">{issue.message}</p>
        </div>

        {(issue.fix || issue.example || issue.suggestion) && (
          <ChevronDown
            className={`shrink-0 w-4 h-4 text-muted mt-0.5 transition-transform duration-200
                        ${expanded ? "rotate-180" : ""}`}
          />
        )}
      </button>

      {/* Detail drawer */}
      {expanded && (issue.fix || issue.example || issue.suggestion) && (
        <div className="border-t border-surface-border px-4 py-4 bg-surface-overlay/50 animate-fade-in space-y-4">
          {/* Fix / Suggestion */}
          <div className="flex items-start gap-3">
            <div className="p-1.5 rounded-lg bg-accent/10 border border-accent/20 shrink-0">
               <Lightbulb className="w-3.5 h-3.5 text-accent" />
            </div>
            <div>
              <p className="font-display text-xs text-white/40 mb-1 uppercase tracking-widest font-bold">
                Recommended Fix
              </p>
              <p className="font-body text-[13px] text-white/80 leading-relaxed">
                {issue.fix || issue.suggestion}
              </p>
            </div>
          </div>

          {/* Code Example */}
          {issue.example && (
             <div className="space-y-2">
                <p className="font-display text-xs text-white/40 uppercase tracking-widest font-bold ml-11">
                  Example
                </p>
                <div className="ml-11 p-3 rounded-lg bg-surface border border-surface-border overflow-x-auto">
                  <pre className="font-mono text-xs text-accent/90 whitespace-pre">
                    {issue.example}
                  </pre>
                </div>
             </div>
          )}
        </div>
      )}
    </div>
  );
}
