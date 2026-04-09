interface LoaderProps {
  message?: string;
}

const STEPS = ["Extracting files…", "Parsing AST…", "Running detectors…", "Building report…"];

export default function Loader({ message }: LoaderProps) {
  return (
    <div className="flex flex-col items-center gap-6 py-16 animate-fade-in">
      {/* Animated scanner ring */}
      <div className="relative w-20 h-20">
        <div className="absolute inset-0 rounded-full border-2 border-surface-border" />
        <div
          className="absolute inset-0 rounded-full border-2 border-transparent border-t-accent animate-spin"
          style={{ animationDuration: "0.9s" }}
        />
        <div className="absolute inset-3 rounded-full border border-surface-border" />
        <div
          className="absolute inset-3 rounded-full border border-transparent border-t-accent/50 animate-spin"
          style={{ animationDuration: "1.4s", animationDirection: "reverse" }}
        />
        {/* Center dot */}
        <div className="absolute inset-0 flex items-center justify-center">
          <div className="w-2 h-2 rounded-full bg-accent animate-pulse" />
        </div>
      </div>

      <div className="text-center space-y-1">
        <p className="font-display text-white text-base">
          {message ?? "Analyzing your project"}
        </p>
        <p className="font-mono text-muted text-xs">
          Running static analysis…
        </p>
      </div>

      {/* Step indicators */}
      <div className="flex flex-col gap-1.5 w-52">
        {STEPS.map((step, i) => (
          <div
            key={step}
            className="flex items-center gap-2 opacity-0 animate-slide-up"
            style={{ animationDelay: `${i * 0.25}s`, animationFillMode: "forwards" }}
          >
            <div className="w-1 h-1 rounded-full bg-accent/60" />
            <span className="font-mono text-xs text-muted">{step}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
