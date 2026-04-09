import type { Severity } from "@/types/report";
import { SEVERITY_LABEL, SEVERITY_DOT } from "@/utils/severity";

const BADGE_STYLE: Record<Severity, string> = {
  critical:
    "bg-critical-bg border border-critical-border text-critical",
  warning:
    "bg-warning-bg border border-warning-border text-warning-DEFAULT",
  info:
    "bg-info-bg border border-info-border text-info-DEFAULT",
};

interface BadgeProps {
  severity: Severity;
  className?: string;
}

export default function Badge({ severity, className = "" }: BadgeProps) {
  return (
    <span
      className={`inline-flex items-center gap-1.5 px-2 py-0.5 rounded font-mono text-xs font-medium ${BADGE_STYLE[severity]} ${className}`}
    >
      <span className={`w-1.5 h-1.5 rounded-full ${SEVERITY_DOT[severity]}`} />
      {SEVERITY_LABEL[severity]}
    </span>
  );
}
