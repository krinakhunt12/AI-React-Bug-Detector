import { useState, useCallback } from "react";
import { useMutation } from "@tanstack/react-query";
import { analyzeProject, fixAndDownload } from "@/api/analyzeApi";
import type { FileReport, AnalyzeOptions } from "@/types/report";

type Status = "idle" | "uploading" | "analyzing" | "fixing" | "done" | "error";

interface UseAnalyzeState {
  status: Status;
  report: FileReport[] | null;
  error: string | null;
  fileName: string | null;
  elapsedMs: number | null;
}

interface UseAnalyzeReturn extends UseAnalyzeState {
  analyze: (file: File, options: AnalyzeOptions) => void;
  fixReport: () => void;
  reset: () => void;
}

export function useAnalyze(): UseAnalyzeReturn {
  const [report, setReport] = useState<FileReport[] | null>(null);
  const [fileName, setFileName] = useState<string | null>(null);
  const [originalFile, setOriginalFile] = useState<File | null>(null);
  const [elapsedMs, setElapsedMs] = useState<number | null>(null);
  const [startTime, setStartTime] = useState<number>(0);

  // --- Mutation: Analyze ---
  const analyzeMutation = useMutation({
    mutationFn: async ({ file, options }: { file: File; options: AnalyzeOptions }) => {
      setStartTime(performance.now());
      setFileName(file.name);
      setOriginalFile(file);
      return analyzeProject(file, options);
    },
    onSuccess: (data) => {
      setReport(data.report);
      setElapsedMs(Math.round(performance.now() - startTime));
    },
  });

  // --- Mutation: Fix ---
  const fixMutation = useMutation({
    mutationFn: async () => {
      if (!report || !originalFile) return;
      return fixAndDownload(originalFile, report);
    },
  });

  const analyze = useCallback((file: File, options: AnalyzeOptions) => {
    analyzeMutation.mutate({ file, options });
  }, [analyzeMutation]);

  const fixReport = useCallback(() => {
    fixMutation.mutate();
  }, [fixMutation]);

  const reset = useCallback(() => {
    analyzeMutation.reset();
    fixMutation.reset();
    setReport(null);
    setFileName(null);
    setOriginalFile(null);
    setElapsedMs(null);
  }, [analyzeMutation, fixMutation]);

  // Derive status
  let status: Status = "idle";
  if (analyzeMutation.isPending) {
    status = "analyzing"; // In query, it's just 'pending'
  } else if (fixMutation.isPending) {
    status = "fixing";
  } else if (analyzeMutation.isSuccess) {
    status = "done";
  } else if (analyzeMutation.isError || fixMutation.isError) {
    status = "error";
  }

  // Derive error message
  const error = (analyzeMutation.error as any)?.response?.data?.detail 
              || analyzeMutation.error?.message 
              || fixMutation.error?.message 
              || null;

  return { 
    status, 
    report, 
    error, 
    fileName, 
    elapsedMs, 
    analyze, 
    fixReport, 
    reset 
  };
}
