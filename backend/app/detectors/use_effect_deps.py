"""
Detector: useEffect missing dependency

Detects when identifiers referenced inside a useEffect callback body
are not present in its dependency array.

Heuristic approach (regex/line-scan):
  1. Find useEffect( calls and note their line.
  2. Scan the body lines for identifier usage.
  3. Cross-reference with the deps array (if detectable on same/nearby lines).
  4. Flag identifiers that look like props, state variables, or external
     functions but are absent from deps.
"""

import re
from app.utils.helpers import make_issue

# Matches the deps array at the closing of a useEffect
_DEPS_ARRAY = re.compile(r"\[\s*(?P<deps>[^\]]*)\]")

# Identifiers that are never considered dependencies
_IGNORE = {
    "console", "window", "document", "Math", "JSON", "Promise",
    "setTimeout", "clearTimeout", "setInterval", "clearInterval",
    "undefined", "null", "true", "false", "Error",
}

# Matches plain identifiers (not string literals, JSX tags, etc.)
_IDENT = re.compile(r"\b([a-z][A-Za-z0-9_]*)\b")


def detect(parsed_file: dict) -> list[dict]:
    issues = []
    lines = parsed_file["lines"]
    hooks = parsed_file.get("hooks", [])

    use_effects = [h for h in hooks if h.get("name") == "useEffect"]

    for hook in use_effects:
        start_line = hook["line"] - 1  # 0-indexed
        deps = hook.get("deps")

        if deps is None:
            # Try to find the deps array within the next 20 lines
            deps = _scan_for_deps(lines, start_line)

        if deps is None:
            # Cannot determine deps — skip rather than false-positive
            continue

        # Collect identifiers in the useEffect body (rough heuristic)
        body_identifiers = _collect_body_identifiers(lines, start_line)
        deps_set = set(deps)

        for ident in body_identifiers:
            if ident not in deps_set and ident not in _IGNORE:
                issues.append(
                    make_issue(
                        type="useEffect-missing-dependency",
                        severity="warning",
                        line=hook["line"],
                        message=f"Possible missing dependency '{ident}' in useEffect",
                        suggestion=(
                            f"⭐ Manual Analysis: Add '{ident}' to the useEffect dependency array, "
                            "or wrap it in useCallback/useMemo if it's a non-primitive. "
                            "Missing dependencies cause 'stale closures', where the effect "
                            "references old data from previous renders, leading to subtle and "
                            "hard-to-debug logic bugs."
                        ),
                    )
                )

    return issues


def _scan_for_deps(lines: list[str], start: int, window: int = 20) -> list[str] | None:
    """Look ahead from `start` for the closing deps array."""
    snippet = "\n".join(lines[start : start + window])
    # Find ALL bracketed groups and take the last one (most likely the deps)
    matches = list(_DEPS_ARRAY.finditer(snippet))
    if not matches:
        return None
    raw = matches[-1].group("deps")
    return [d.strip() for d in raw.split(",") if d.strip()]


def _collect_body_identifiers(lines: list[str], start: int, window: int = 20) -> set[str]:
    """Collect lowercase identifiers used inside the useEffect body."""
    snippet = "\n".join(lines[start : start + window])
    # Remove string literals to avoid false positives
    snippet = re.sub(r"(['\"`]).*?\1", "", snippet)
    return {m.group(1) for m in _IDENT.finditer(snippet) if len(m.group(1)) > 1}
