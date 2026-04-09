"""
Detector: Missing `key` prop in list renders

Detects `.map()` calls whose callback returns a JSX element that does
NOT include a `key` prop.

Heuristic:
  - Find every .map( line.
  - Inspect the return value (next few lines) for JSX open tags.
  - If no `key=` attribute is found close to the return tag, flag it.
"""

import re
from app.utils.helpers import make_issue

_MAP_CALL = re.compile(r"\.\s*map\s*\(")
_JSX_OPEN_TAG = re.compile(r"<([A-Z][A-Za-z0-9]*|[a-z][a-z0-9\-]*)[\s>]")
_KEY_PROP = re.compile(r"\bkey\s*=")
_RETURN_LINE = re.compile(r"\breturn\b")

LOOKAHEAD = 8  # lines to inspect after the .map( call


def detect(parsed_file: dict) -> list[dict]:
    issues = []
    lines = parsed_file["lines"]
    map_calls = parsed_file.get("map_calls", [])

    for call in map_calls:
        lineno = call["line"]  # 1-indexed
        idx = lineno - 1       # 0-indexed

        # Collect a window of lines starting from the .map( line
        window = lines[idx : idx + LOOKAHEAD]
        window_text = "\n".join(window)

        # If there's no JSX in this window, skip (not a render .map)
        if not _JSX_OPEN_TAG.search(window_text):
            continue

        # If key= is already present anywhere in this window, it's fine
        if _KEY_PROP.search(window_text):
            continue

        issues.append(
            make_issue(
                type="missing-key-in-list",
                severity="warning",
                line=lineno,
                message=(
                    "A .map() call renders JSX without a `key` prop. "
                    "React requires unique keys for list items."
                ),
                suggestion=(
                    "⭐ Manual Analysis: Add a stable, unique `key` prop to the outermost element "
                    "returned from .map(), e.g. key={item.id}. Avoid using array indexes as keys "
                    "if the list can reorder, as it leads to inconsistent state and performance issues. "
                    "React uses these keys to track which items have changed, been added, or removed."
                ),
            )
        )

    return issues
