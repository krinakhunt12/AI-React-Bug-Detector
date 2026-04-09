def detect_missing_usememo(code: str):
    issues = []
    lines = code.splitlines()

    for i, line in enumerate(lines, start=1):
        if (".map(" in line or ".filter(" in line) and "useMemo(" not in line:
            if "const" in line and "=" in line:
                issues.append({
                    "type": "MISSING_USEMEMO",
                    "severity": "warning",
                    "line": i,
                    "message": "Potential expensive computation detected without useMemo.",
                    "fix": "Wrap this computation in 'useMemo' to avoid recalculating it on every single render.",
                    "example": "const filteredItems = useMemo(() => {\n  return items.filter(i => i.active);\n}, [items]);"
                })

    return issues