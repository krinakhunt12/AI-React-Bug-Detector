import { useState } from "react";
import { ChevronDown, FileCode2, AlertTriangle, AlertCircle, Info } from "lucide-react";
import type { FileReport as FileReportType, Severity } from "@/types/report";
import IssueCard from "./IssueCard";
import { countBySeverity, sortBySeverity } from "@/utils/severity";

interface FileReportProps {
  report: FileReportType;
  activeSeverities: Set<Severity>;
  index: number;
}

const SEV_ICON = {
  critical: <AlertTriangle className="w-3 h-3 text-critical" />,
  warning: <AlertCircle className="w-3 h-3 text-warning-DEFAULT" />,
  info: <Info className="w-3 h-3 text-info-DEFAULT" />,
};

export default function FileReport({ report, activeSeverities, index }: FileReportProps) {
  const [open, setOpen] = useState(true);

  const visible = sortBySeverity(
    report.issues.filter((i) => activeSeverities.has(i.severity))
  );
  const counts = countBySeverity(report.issues);

  if (visible.length === 0) return null;

  // Shorten display path
  const parts = report.file.replace(/\\/g, "/").split("/");
  const fileName = parts.pop() ?? report.file;
  const dirPath = parts.join("/");

  return (
    <div
      className="panel overflow-hidden animate-slide-up"
      style={{ animationDelay: `${index * 0.06}s`, animationFillMode: "forwards", opacity: 0 }}
    >
      {/* File header */}
      <button
        onClick={() => setOpen((v) => !v)}
        className="w-full flex items-center gap-3 px-4 py-3 hover:bg-surface-overlay transition-colors text-left"
      >
        <FileCode2 className="w-4 h-4 text-accent shrink-0" />

        <div className="flex-1 min-w-0 flex items-center gap-1.5">
          {dirPath && (
            <span className="font-mono text-xs text-muted truncate">{dirPath}/</span>
          )}
          <span className="font-mono text-sm text-white font-medium shrink-0">{fileName}</span>
        </div>

        {/* Severity pill counts */}
        <div className="flex items-center gap-1.5 shrink-0">
          {(["critical", "warning", "info"] as Severity[]).map(
            (sev) =>
              counts[sev] > 0 && (
                <span
                  key={sev}
                  className="inline-flex items-center gap-1 px-1.5 py-0.5 rounded font-mono text-xs"
                >
                  {SEV_ICON[sev]}
                  <span className="text-muted">{counts[sev]}</span>
                </span>
              )
          )}
        </div>

        <ChevronDown
          className={`w-4 h-4 text-muted transition-transform duration-200 shrink-0 ${
            open ? "rotate-180" : ""
          }`}
        />
      </button>

      {/* Issues list */}
      {open && (
        <div className="border-t border-surface-border px-3 py-3 flex flex-col gap-2">
          {visible.map((issue, i) => (
            <IssueCard key={`${issue.type}-${issue.line}-${i}`} issue={issue} index={i} />
          ))}
        </div>
      )}
    </div>
  );
}
