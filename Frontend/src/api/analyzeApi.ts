import type { ReportResponse, AnalyzeOptions, FileReport } from "@/types/report";

const BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";

export async function analyzeProject(
  file: File,
  options: AnalyzeOptions
): Promise<ReportResponse> {
  const form = new FormData();
  form.append("file", file);

  const url = new URL(`${BASE_URL}/api/analyze`);
  url.searchParams.append("ai_suggestions", String(options.aiSuggestions));

  const response = await fetch(url.toString(), {
    method: "POST",
    body: form,
  });

  if (!response.ok) {
    const errorData = await response.json();
    throw new Error(errorData.detail || "Analysis failed");
  }

  return response.json();
}

export async function fixAndDownload(
  file: File,
  report: FileReport[]
): Promise<void> {
  const form = new FormData();
  form.append("file", file);
  form.append("report_json", JSON.stringify(report));

  const response = await fetch(`${BASE_URL}/api/fix`, {
    method: "POST",
    body: form,
  });

  if (!response.ok) {
    throw new Error("Failed to download fixed ZIP");
  }

  const blob = await response.blob();
  const url = window.URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.setAttribute("download", `fixed_${file.name}`);
  document.body.appendChild(link);
  link.click();
  link.remove();
  window.URL.revokeObjectURL(url);
}
