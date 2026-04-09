"""
Detector: Infinite re-render

Detects state setter calls (e.g. setCount(...)) made directly in the
component render body — outside of any useEffect, event handler, or
conditional — which causes an infinite render loop.

Heuristic:
  - Collect all setState setter names from useState destructuring.
  - Scan lines that are NOT inside a useEffect / useCallback / event handler
    for direct setter invocations.
  - Flag any setter call that appears at the top-level render scope.
"""

import re
from app.utils.helpers import make_issue

_SETTER_CALL = re.compile(r"\b(set[A-Z][A-Za-z0-9]*)\s*\(")

# Lines that suggest we are inside a safe scope
_SAFE_SCOPE_HINTS = re.compile(
    r"useEffect|useCallback|useMemo|addEventListener|"
    r"on[A-Z][a-z]+\s*[=:({]|"   # onClick=, onChange=, onSubmit(
    r"function\s+handle|const\s+handle"
)


def detect(parsed_file: dict) -> list[dict]:
    issues = []
    lines = parsed_file["lines"]
    state_setters = set(parsed_file.get("state_vars", []))

    if not state_setters:
        return issues

    in_safe_block = False
    brace_depth = 0
    safe_brace_entry = -1

    for lineno, line in enumerate(lines, start=1):
        stripped = line.strip()

        # Track when we enter a "safe" scope
        if _SAFE_SCOPE_HINTS.search(line):
            in_safe_block = True
            safe_brace_entry = brace_depth

        brace_depth += stripped.count("{") - stripped.count("}")

        # When braces return to the level at which we entered a safe scope, exit it
        if in_safe_block and brace_depth <= safe_brace_entry:
            in_safe_block = False
            safe_brace_entry = -1

        if in_safe_block:
            continue

        # Detect setter calls outside safe scopes
        for m in _SETTER_CALL.finditer(line):
            setter = m.group(1)
            if setter in state_setters:
                issues.append(
                    make_issue(
                        type="infinite-rerender",
                        severity="critical",
                        line=lineno,
                        message=(
                            f"State setter '{setter}' is called directly in the render body, "
                            "which will cause an infinite re-render loop."
                        ),
                        suggestion=(
                            f"⭐ Manual Analysis: Move the '{setter}' call inside a useEffect, "
                            "an event handler, or a strict conditional guard. Calling state "
                            "setters directly in the render body causes React to re-trigger "
                            "rendering immediately after finishing the current render, "
                            "creating an infinite loop that can freeze the UI."
                        ),
                    )
                )

    return issues
