import type { Severity } from "@/types/report";
import { SEVERITY_LABEL, SEVERITY_DOT } from "@/utils/severity";

const ALL_SEVERITIES: Severity[] = ["critical", "warning", "info"];

interface SeverityFilterProps {
  active: Set<Severity>;
  counts: Record<Severity, number>;
  onChange: (next: Set<Severity>) => void;
}

const CHIP_ACTIVE: Record<Severity, string> = {
  critical: "border-critical text-critical bg-critical-bg",
  warning: "border-warning-DEFAULT text-warning-DEFAULT bg-warning-bg",
  info: "border-info-DEFAULT text-info-DEFAULT bg-info-bg",
};

const CHIP_INACTIVE =
  "border-surface-border text-muted bg-surface-raised hover:border-subtle hover:text-white";

export default function SeverityFilter({ active, counts, onChange }: SeverityFilterProps) {
  function toggle(s: Severity) {
    const next = new Set(active);
    next.has(s) ? next.delete(s) : next.add(s);
    // Keep at least one active
    if (next.size > 0) onChange(next);
  }

  return (
    <div className="flex items-center gap-2 flex-wrap">
      <span className="text-xs text-muted font-body mr-1">Filter:</span>
      {ALL_SEVERITIES.map((sev) => (
        <button
          key={sev}
          onClick={() => toggle(sev)}
          disabled={counts[sev] === 0}
          className={`inline-flex items-center gap-1.5 px-3 py-1 rounded-full border text-xs font-mono
                      transition-all duration-150 active:scale-95
                      disabled:opacity-30 disabled:cursor-not-allowed
                      ${active.has(sev) ? CHIP_ACTIVE[sev] : CHIP_INACTIVE}`}
        >
          <span className={`w-1.5 h-1.5 rounded-full ${SEVERITY_DOT[sev]}`} />
          {SEVERITY_LABEL[sev]}
          {counts[sev] > 0 && (
            <span className="ml-0.5 opacity-70">{counts[sev]}</span>
          )}
        </button>
      ))}
    </div>
  );
}
