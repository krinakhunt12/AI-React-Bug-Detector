def detect_prop_drilling(code: str):
    issues = []
    lines = code.splitlines()

    for i, line in enumerate(lines, start=1):
        if line.count("props.") > 4:
            issues.append({
                "type": "PROP_DRILLING",
                "severity": "info",
                "line": i,
                "message": "Concentrated prop usage detected on this line.",
                "fix": "Consider using the Context API or a state management library (like Zustand or Redux) if you are passing these props through multiple levels.",
                "example": "const value = useContext(MyContext);"
            })

    return issues