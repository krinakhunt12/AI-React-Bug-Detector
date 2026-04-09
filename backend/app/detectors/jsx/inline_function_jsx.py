import re

def detect_inline_function_jsx(code: str):
    issues = []
    lines = code.splitlines()
    pattern = r'on[A-Z][a-zA-Z]*=\{\(\)\s*=>'

    for i, line in enumerate(lines, start=1):
        if re.search(pattern, line):
            issues.append({
                "type": "INLINE_FUNCTION_JSX",
                "severity": "warning",
                "line": i,
                "message": "Inline anonymous function in JSX prop.",
                "fix": "Define the function outside of the component's return statement using 'useCallback' to maintain stable references.",
                "example": "// Good\nconst handleClick = useCallback(() => ..., []);\nreturn <button onClick={handleClick} />;"
            })

    return issues