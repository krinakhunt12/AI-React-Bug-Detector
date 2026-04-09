def detect_missing_usecallback(code: str):
    issues = []
    lines = code.splitlines()

    for i, line in enumerate(lines, start=1):
        if "=>" in line and "useCallback(" not in line:
            # Simple check for constants or variable assignments that look like handlers
            if "const handle" in line or "const on" in line:
                issues.append({
                    "type": "MISSING_USECALLBACK",
                    "severity": "warning",
                    "line": i,
                    "message": "Handler function re-created on every render.",
                    "fix": "Wrap the function in a 'useCallback' hook to prevent child components from re-rendering unless dependencies change.",
                    "example": "const handleClick = useCallback(() => {\n  console.log('Clicked');\n}, []);"
                })

    return issues