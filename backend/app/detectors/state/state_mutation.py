import re

def detect_state_mutation(code: str):
    issues = []
    lines = code.splitlines()
    
    # Common mutation patterns in React
    patterns = [
        (r"\.push\(", ".push() mutates the original array."),
        (r"\.splice\(", ".splice() mutates the original array."),
        (r"\.pop\(", ".pop() mutates the original array."),
        (r"\.shift\(", ".shift() mutates the original array."),
        (r"\.unshift\(", ".unshift() mutates the original array.")
    ]

    for i, line in enumerate(lines, start=1):
        for pattern, msg in patterns:
            if re.search(pattern, line):
                issues.append({
                    "type": "STATE_MUTATION",
                    "severity": "critical",
                    "line": i,
                    "message": f"Potential state mutation: {msg}",
                    "fix": "Use immutable methods like .filter(), .map(), or the spread operator [...items] to create a new array copy.",
                    "example": "// Instead of: state.push(item);\n// Use:\nsetState(prev => [...prev, item]);"
                })

    return issues