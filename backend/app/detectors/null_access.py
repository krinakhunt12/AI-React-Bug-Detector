"""
Detector: Unsafe null/undefined access

Detects property accesses like `user.name` where the base variable
(`user`) is known to potentially be null or undefined — i.e. it was
declared with a nullable type annotation or assigned a value that
could be undefined.

Heuristics:
  1. Collect variables whose declaration contains `| null`, `| undefined`,
     `?: `, or are assigned from function calls that commonly return
     optional values (e.g. `find`, `getElementById`).
  2. Flag any `variable.property` access where `variable` is in that set
     and the access is NOT guarded by `?.`, `&&`, `if`, or a ternary
     on the same or previous line.
"""

import re
from app.utils.helpers import make_issue

# Variable declared as possibly null/undefined
_NULLABLE_DECL = re.compile(
    r"\b(?:const|let|var)\s+(?P<name>[a-z_][A-Za-z0-9_]*)\s*[=:][^;]*"
    r"(?:\|\s*null|\|\s*undefined|\?:|\.find\(|\.getElementById\(|useRef\(null)"
)

# Property access: identifier.property (not chained safely with ?.)
_PROP_ACCESS = re.compile(r"(?<!\?)\b(?P<obj>[a-z_][A-Za-z0-9_]*)\.(?P<prop>[a-zA-Z_][A-Za-z0-9_]*)")

# Guards that make an access on the SAME line safe
_GUARD = re.compile(r"if\s*\(|&&|\?\.|optional|!==?\s*null|!==?\s*undefined|\?\s")

# Common built-in objects that are never null
_SAFE_OBJECTS = {
    "console", "Math", "JSON", "window", "document", "Object",
    "Array", "String", "Number", "Promise", "Error", "process",
    "React", "props", "state", "event", "e", "err", "error",
}


def detect(parsed_file: dict) -> list[dict]:
    issues = []
    lines = parsed_file["lines"]

    nullable_vars = _collect_nullable_vars(lines)

    if not nullable_vars:
        return issues

    for lineno, line in enumerate(lines, start=1):
        # If the line itself contains a guard, skip it
        if _GUARD.search(line):
            continue

        for m in _PROP_ACCESS.finditer(line):
            obj = m.group("obj")
            prop = m.group("prop")

            if obj in nullable_vars and obj not in _SAFE_OBJECTS:
                issues.append(
                    make_issue(
                        type="unsafe-null-access",
                        severity="warning",
                        line=lineno,
                        message=(
                            f"Unsafe access '{obj}.{prop}': "
                            f"'{obj}' may be null or undefined."
                        ),
                        suggestion=(
                            f"⭐ Manual Analysis: Use optional chaining: '{obj}?.{prop}', "
                            "or add an explicit null check. Accessing properties on "
                            "null/undefined variables is the #1 cause of runtime crashes in "
                            "JavaScript. Consider using the 'Nullish Coalescing' operator "
                            "(??) to provide a safe fallback value."
                        ),
                    )
                )

    return issues


def _collect_nullable_vars(lines: list[str]) -> set[str]:
    nullable = set()
    for line in lines:
        m = _NULLABLE_DECL.search(line)
        if m:
            nullable.add(m.group("name"))
    return nullable
