import type { Severity } from "@/types/report";

export const SEVERITY_ORDER: Record<Severity, number> = {
  critical: 0,
  warning: 1,
  info: 2,
};

export const SEVERITY_LABEL: Record<Severity, string> = {
  critical: "Critical",
  warning: "Warning",
  info: "Info",
};

export const SEVERITY_COLOR: Record<Severity, string> = {
  critical: "text-critical",
  warning: "text-warning-DEFAULT",
  info: "text-info-DEFAULT",
};

export const SEVERITY_BG: Record<Severity, string> = {
  critical: "bg-critical-bg border-critical-border",
  warning: "bg-warning-bg border-warning-border",
  info: "bg-info-bg border-info-border",
};

export const SEVERITY_DOT: Record<Severity, string> = {
  critical: "bg-critical",
  warning: "bg-warning-DEFAULT",
  info: "bg-info-DEFAULT",
};

export function sortBySeverity<T extends { severity: Severity }>(items: T[]): T[] {
  return [...items].sort(
    (a, b) => SEVERITY_ORDER[a.severity] - SEVERITY_ORDER[b.severity]
  );
}

export function countBySeverity(
  issues: { severity: Severity }[]
): Record<Severity, number> {
  return {
    critical: issues.filter((i) => i.severity === "critical").length,
    warning: issues.filter((i) => i.severity === "warning").length,
    info: issues.filter((i) => i.severity === "info").length,
  };
}
