def detect_missing_key_advanced(code: str):
    issues = []
    lines = code.splitlines()

    for i, line in enumerate(lines, start=1):
        if ".map(" in line and "key=" not in line:
            # Check if it looks like a JSX return
            if "<" in line or (i < len(lines) and "<" in lines[i]):
                issues.append({
                    "type": "MISSING_KEY",
                    "severity": "warning",
                    "line": i,
                    "message": "Missing 'key' prop in list rendering. Keys help React identify which items have changed.",
                    "fix": "Add a unique and stable 'key' prop to the child element (e.g., key={item.id}).",
                    "example": "{items.map(item => (\n  <li key={item.id}>{item.name}</li>\n))}"
                })

    return issues