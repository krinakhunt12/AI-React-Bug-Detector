export type Severity = "critical" | "warning" | "info";

export interface Issue {
  type: string;
  severity: Severity;
  line: number;
  message: string;
  fix?: string;
  example?: string;
  suggestion?: string; // fallback
}

export interface FileReport {
  file: string;
  issues: Issue[];
}

export interface ReportResponse {
  status: "success" | "error";
  report: FileReport[];
}

export interface AnalyzeOptions {
  // AI options removed
}
