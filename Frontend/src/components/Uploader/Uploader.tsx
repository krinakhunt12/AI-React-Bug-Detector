import { useState, useRef, useCallback } from "react";
import { UploadCloud, FileArchive, X } from "lucide-react";
import type { AnalyzeOptions } from "@/types/report";

interface UploaderProps {
  onSubmit: (file: File, options: AnalyzeOptions) => void;
  isLoading: boolean;
}

const ACCEPTED = ".zip";
const MAX_SIZE_MB = 500;

export default function Uploader({ onSubmit, isLoading }: UploaderProps) {
  const [file, setFile] = useState<File | null>(null);
  const [dragging, setDragging] = useState(false);
  const [aiEnabled, setAiEnabled] = useState(false);
  const [fileError, setFileError] = useState<string | null>(null);
  const inputRef = useRef<HTMLInputElement>(null);

  const validateAndSet = (f: File) => {
    setFileError(null);
    if (!f.name.endsWith(".zip")) {
      setFileError("Only .zip files are supported.");
      return;
    }
    if (f.size > MAX_SIZE_MB * 1024 * 1024) {
      setFileError(`File exceeds ${MAX_SIZE_MB} MB limit.`);
      return;
    }
    setFile(f);
  };

  const onDrop = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setDragging(false);
    const dropped = e.dataTransfer.files[0];
    if (dropped) validateAndSet(dropped);
  }, []);

  const onDragOver = (e: React.DragEvent) => {
    e.preventDefault();
    setDragging(true);
  };

  const onDragLeave = () => setDragging(false);

  const onFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const selected = e.target.files?.[0];
    if (selected) validateAndSet(selected);
  };

  const handleSubmit = () => {
    if (!file || isLoading) return;
    onSubmit(file, { aiSuggestions: aiEnabled });
  };

  const clearFile = (e: React.MouseEvent) => {
    e.stopPropagation();
    setFile(null);
    setFileError(null);
    if (inputRef.current) inputRef.current.value = "";
  };

  const formatSize = (bytes: number) => {
    if (bytes < 1024) return `${bytes} B`;
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
    return `${(bytes / 1024 / 1024).toFixed(1)} MB`;
  };

  return (
    <div className="w-full max-w-xl mx-auto flex flex-col gap-5">
      {/* Drop zone */}
      <div
        onDrop={onDrop}
        onDragOver={onDragOver}
        onDragLeave={onDragLeave}
        onClick={() => !file && inputRef.current?.click()}
        className={`
          relative panel px-6 py-10 flex flex-col items-center gap-4 text-center
          transition-all duration-200 select-none
          ${!file ? "cursor-pointer hover:border-subtle hover:bg-surface-overlay" : ""}
          ${dragging ? "border-accent bg-accent/5 drop-active" : ""}
          ${fileError ? "border-critical-border" : ""}
        `}
      >
        <input
          ref={inputRef}
          type="file"
          accept={ACCEPTED}
          onChange={onFileChange}
          className="hidden"
        />

        {/* Icon */}
        <div
          className={`w-14 h-14 rounded-2xl flex items-center justify-center border transition-colors duration-200
            ${dragging ? "bg-accent/10 border-accent" : "bg-surface-overlay border-surface-border"}`}
        >
          {file ? (
            <FileArchive className="w-7 h-7 text-accent" />
          ) : (
            <UploadCloud className={`w-7 h-7 ${dragging ? "text-accent" : "text-muted"}`} />
          )}
        </div>

        {/* Content */}
        {file ? (
          <div className="flex flex-col items-center gap-1">
            <div className="flex items-center gap-2">
              <span className="font-mono text-sm text-white">{file.name}</span>
              <button
                onClick={clearFile}
                className="p-0.5 rounded hover:bg-surface-border transition-colors"
              >
                <X className="w-3.5 h-3.5 text-muted hover:text-white" />
              </button>
            </div>
            <span className="font-mono text-xs text-muted">{formatSize(file.size)}</span>
          </div>
        ) : (
          <div>
            <p className="font-body text-white text-sm mb-1">
              Drop your React project ZIP here
            </p>
            <p className="font-mono text-xs text-muted">
              or{" "}
              <span className="text-accent underline underline-offset-2 cursor-pointer">
                browse files
              </span>{" "}
              · max {MAX_SIZE_MB} MB
            </p>
          </div>
        )}

        {/* Drag overlay */}
        {dragging && (
          <div className="absolute inset-0 rounded-xl bg-accent/5 border-2 border-accent
                          flex items-center justify-center pointer-events-none">
            <p className="font-display text-accent text-sm">Release to upload</p>
          </div>
        )}
      </div>

      {/* File error */}
      {fileError && (
        <p className="font-mono text-xs text-critical text-center -mt-2">{fileError}</p>
      )}

      {/* Submit button */}
      <button
        onClick={handleSubmit}
        disabled={!file || isLoading || !!fileError}
        className="btn-primary justify-center py-3 text-base font-medium animate-pulse-glow"
      >
        {isLoading ? (
          <>
            <span className="w-4 h-4 rounded-full border-2 border-surface/40 border-t-surface animate-spin" />
            Analyzing…
          </>
        ) : (
          <>
            <UploadCloud className="w-4 h-4" />
            Analyze Project
          </>
        )}
      </button>
    </div>
  );
}
