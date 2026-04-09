def detect_console_log(code: str):
    issues = []
    lines = code.splitlines()

    for i, line in enumerate(lines, start=1):
        if "console.log(" in line:
            issues.append({
                "type": "CONSOLE_LOG",
                "severity": "info",
                "line": i,
                "message": "Found console.log statement in production code.",
                "fix": "Remove the console.log statement or use a dedicated logging library like 'pino' or 'winston'.",
                "example": "// Before\nconsole.log(data);\n\n// After\n// (Remove it or use production logger)"
            })

    return issues