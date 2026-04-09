def detect_large_component(code: str):
    issues = []
    lines = code.splitlines()

    if len(lines) > 300:
        issues.append({
            "type": "LARGE_COMPONENT",
            "severity": "info",
            "line": 1,
            "message": f"Component is quite large ({len(lines)} lines).",
            "fix": "Break this component into smaller, reusable sub-components to improve readability and maintainability.",
            "example": "// Instead of 1 file, create:\n// components/Header.jsx\n// components/MainContent.jsx"
        })

    return issues