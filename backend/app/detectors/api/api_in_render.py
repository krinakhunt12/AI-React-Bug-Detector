def detect_api_in_render(code: str):
    issues = []
    lines = code.splitlines()

    # Simplistic heuristic: if fetch/axios exists on a line, 
    # but the file doesn't seem to use useEffect correctly for it.
    in_effect = False
    for i, line in enumerate(lines, start=1):
        if "useEffect(" in line:
            in_effect = True
        if "})" in line: # rough approximation of end of effect
            in_effect = False
            
        if ("fetch(" in line or "axios.get(" in line or "axios.post(" in line):
            if not in_effect:
                issues.append({
                    "type": "API_IN_RENDER",
                    "severity": "critical",
                    "line": i,
                    "message": "API call detected outside of useEffect. This will trigger on every render.",
                    "fix": "Move the network request inside a useEffect hook with an appropriate dependency array.",
                    "example": "useEffect(() => {\n  const fetchData = async () => {\n    const res = await fetch('/api/data');\n  };\n  fetchData();\n}, []);"
                })

    return issues