import { useState, useMemo } from "react";
import {
  ShieldAlert, AlertTriangle, Info, Clock, Files, RotateCcw, Zap, Download
} from "lucide-react";
import type { FileReport as FileReportType, Severity } from "@/types/report";
import FileReportCard from "./FileReport";
import SeverityFilter from "@/components/Filters/SeverityFilter";
import { countBySeverity } from "@/utils/severity";
import { jsPDF } from "jspdf";
import autoTable from "jspdf-autotable";

interface ReportViewProps {
  report: FileReportType[];
  fileName: string | null;
  elapsedMs: number | null;
  onReset: () => void;
  onFix: () => void;
  isFixing: boolean;
}

const STAT_CONFIG = [
  {
    key: "critical" as Severity,
    label: "Critical",
    Icon: ShieldAlert,
    color: "text-critical",
    bg: "bg-critical-bg border-critical-border",
  },
  {
    key: "warning" as Severity,
    label: "Warnings",
    Icon: AlertTriangle,
    color: "text-warning-DEFAULT",
    bg: "bg-warning-bg border-warning-border",
  },
  {
    key: "info" as Severity,
    label: "Info",
    Icon: Info,
    color: "text-info-DEFAULT",
    bg: "bg-info-bg border-info-border",
  },
];

export default function ReportView({
  report,
  fileName,
  elapsedMs,
  onReset,
  onFix,
  isFixing,
}: ReportViewProps) {
  const [active, setActive] = useState<Set<Severity>>(
    new Set(["critical", "warning", "info"])
  );

  const allIssues = useMemo(() => report.flatMap((f) => f.issues), [report]);
  const totalCounts = useMemo(() => countBySeverity(allIssues), [allIssues]);

  const visibleFiles = useMemo(
    () => report.filter((f) => f.issues.some((i) => active.has(i.severity as Severity))),
    [report, active]
  );

  const totalIssues = allIssues.length;
  const filesScanned = report.length;

  const handleDownloadPDF = () => {
    const doc = new jsPDF();
    const now = new Date().toLocaleString();

    // Title
    doc.setFontSize(22);
    doc.setTextColor(40, 44, 52);
    doc.text("AI React Bug Detector Report", 14, 22);

    // Metadata
    doc.setFontSize(10);
    doc.setTextColor(100);
    doc.text(`Project: ${fileName || "N/A"}`, 14, 32);
    doc.text(`Generated: ${now}`, 14, 38);
    doc.text(`Files Scanned: ${filesScanned} | Total Issues: ${totalIssues}`, 14, 44);

    // Summary Table
    autoTable(doc, {
      startY: 52,
      head: [["Severity", "Count", "Status"]],
      body: [
        ["Critical", totalCounts.critical, totalCounts.critical > 0 ? "ACTION REQUIRED" : "CLEAN"],
        ["Warning", totalCounts.warning, totalCounts.warning > 5 ? "NEEDS REVIEW" : "STABLE"],
        ["Info", totalCounts.info, "OPTIMIZATION"],
      ],
      theme: "striped",
      headStyles: { fillColor: [79, 70, 229] },
    });

    // Detailed Issues
    let yPos = (doc as any).lastAutoTable.finalY + 15;
    
    doc.setFontSize(16);
    doc.setTextColor(40, 44, 52);
    doc.text("Detailed Findings", 14, yPos);
    yPos += 10;

    report.forEach((file) => {
      if (yPos > 250) {
         doc.addPage();
         yPos = 20;
      }
      
      doc.setFontSize(11);
      doc.setTextColor(0, 0, 0);
      doc.setFont("helvetica", "bold");
      doc.text(`FILE: ${file.file}`, 14, yPos);
      yPos += 7;

      const issuesBody = file.issues.map(i => [
        `Line ${i.line}`,
        i.type,
        i.message,
        i.fix || "Check examples in UI"
      ]);

      autoTable(doc, {
        startY: yPos,
        head: [["Location", "Type", "Message", "Fix Recommendation"]],
        body: issuesBody,
        margin: { left: 14 },
        styles: { fontSize: 8 },
        headStyles: { fillColor: [100, 116, 139] },
      });

      yPos = (doc as any).lastAutoTable.finalY + 12;
    });

    doc.save(`report_${fileName || "analysis"}.pdf`);
  };


  return (
    <div className="space-y-6 flex flex-col animate-fade-in">
      {/* ── Summary Bar ── */}
      <div className="panel px-4 py-3 flex items-center justify-between gap-4 flex-wrap">
        <div className="min-w-0">
          <h2 className="font-display text-base text-white font-semibold mb-0.5 truncate">
            {fileName || "Project Analysis"}
          </h2>
          <p className="font-mono text-xs text-muted">
            {totalIssues} {totalIssues === 1 ? "issue" : "issues"} detected · {elapsedMs}ms
          </p>
        </div>

        <div className="flex items-center gap-2">
          {totalIssues > 0 && (
            <>
              <button
                onClick={handleDownloadPDF}
                className="btn-secondary h-9 px-3 text-xs gap-1.5 border-accent/30 text-accent hover:bg-accent/5"
                title="Download PDF Report"
              >
                <Download className="w-3.5 h-3.5" />
                PDF
              </button>
              <button
                onClick={onFix}
                disabled={isFixing}
                className="btn-primary h-9 px-3 text-xs gap-1.5 bg-accent/90 hover:bg-accent disabled:opacity-50"
              >
                {isFixing ? (
                  <>
                    <span className="w-3 h-3 rounded-full border-2 border-white/20 border-t-white animate-spin" />
                    Fixing...
                  </>
                ) : (
                  <>
                    <Zap className="w-3.5 h-3.5" />
                    Fix & Zip
                  </>
                )}
              </button>
            </>
          )}
          <div className="w-[1px] h-6 bg-surface-border mx-1" />
          <button onClick={onReset} className="btn-ghost h-9 px-3 text-xs gap-1.5">
            <RotateCcw className="w-3.5 h-3.5" />
            New
          </button>
        </div>
      </div>

      {/* ── Summary stat cards ── */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
        <div className="panel p-4 flex items-center gap-3">
          <div className="p-2 rounded-lg bg-surface-overlay border border-surface-border">
            <Files className="w-4 h-4 text-accent" />
          </div>
          <div>
            <p className="font-mono text-xl text-white font-medium leading-none">
              {filesScanned}
            </p>
            <p className="font-body text-xs text-muted mt-0.5">Files scanned</p>
          </div>
        </div>

        {STAT_CONFIG.map(({ key, label, Icon, color, bg }) => (
          <div key={key} className={`panel p-4 flex items-center gap-3 border ${bg}`}>
            <div className={`p-2 rounded-lg bg-surface-overlay border ${bg}`}>
              <Icon className={`w-4 h-4 ${color}`} />
            </div>
            <div>
              <p className={`font-mono text-xl font-medium leading-none ${color}`}>
                {totalCounts[key]}
              </p>
              <p className="font-body text-xs text-muted mt-0.5">{label}</p>
            </div>
          </div>
        ))}
      </div>

      {/* ── Meta row ── */}
      <div className="flex items-center justify-between flex-wrap gap-2">
        <SeverityFilter
          active={active}
          counts={totalCounts}
          onChange={setActive}
        />
        <div className="flex items-center gap-1.5 text-xs text-muted font-mono">
          <Clock className="w-3 h-3" />
          {elapsedMs != null ? `${(elapsedMs / 1000).toFixed(2)}s` : "—"}
          <span className="ml-1">
            · {totalIssues} issue{totalIssues !== 1 ? "s" : ""}
          </span>
        </div>
      </div>

      {/* ── Content ── */}
      {totalIssues === 0 ? (
        <div className="panel p-10 text-center">
          <div className="w-12 h-12 rounded-full bg-accent/10 border border-accent/20
                          flex items-center justify-center mx-auto mb-4">
            <ShieldAlert className="w-6 h-6 text-accent" />
          </div>
          <p className="font-display text-white text-base mb-1">No issues detected</p>
          <p className="font-body text-muted text-sm">
            Your React project looks clean!
          </p>
        </div>
      ) : (
        <div className="flex flex-col gap-3">
          {visibleFiles.map((fileReport: FileReportType, i: number) => (
            <FileReportCard
              key={fileReport.file}
              report={fileReport}
              activeSeverities={active}
              index={i}
            />
          ))}
        </div>
      )}
    </div>
  );
}
