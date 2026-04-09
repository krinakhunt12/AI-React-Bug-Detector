def detect_uncontrolled_input(code: str):
    issues = []
    lines = code.splitlines()

    for i, line in enumerate(lines, start=1):
        if "<input" in line and "value=" not in line and "type=\"file\"" not in line:
            issues.append({
                "type": "UNCONTROLLED_INPUT",
                "severity": "warning",
                "line": i,
                "message": "Uncontrolled input detected.",
                "fix": "Use a 'value' prop tied to a React state and an 'onChange' handler to make this a controlled component.",
                "example": "<input value={name} onChange={(e) => setName(e.target.value)} />"
            })

    return issues