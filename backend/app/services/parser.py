"""
Parser service.

Strategy:
  - For lightweight analysis we use a line-by-line token scan
    (avoids heavy JS/TS AST tooling from Python).
  - Each parsed file produces a ParsedFile dict that detectors consume.
  - Tree-sitter integration can be plugged in here later by replacing
    `_parse_source` with a Tree-sitter query.
"""

import re
from typing import Any


def parse_files(files: list[dict]) -> list[dict]:
    """
    Parse a list of { path, source } dicts into ParsedFile structures.
    Returns a list of ParsedFile dicts.
    """
    return [_parse_source(f["path"], f["source"]) for f in files]


def _parse_source(path: str, source: str) -> dict:
    """
    Produce a ParsedFile dict from raw source text.

    ParsedFile schema:
      path       : str
      source     : str           (original source)
      lines      : list[str]     (source split into lines)
      tokens     : list[Token]   (flat list of interesting tokens)
      hooks      : list[Hook]    (useEffect / useState / useCallback … calls)
      map_calls  : list[MapCall] (.map( invocations inside JSX)
      state_vars : list[str]     (setter names from useState destructuring)
    """
    lines = source.splitlines()

    return {
        "path": path,
        "source": source,
        "lines": lines,
        "tokens": _extract_tokens(lines),
        "hooks": _extract_hooks(lines),
        "map_calls": _extract_map_calls(lines),
        "state_vars": _extract_state_setters(lines),
    }


# ---------------------------------------------------------------------------
# Token extraction
# ---------------------------------------------------------------------------

_INTERESTING = re.compile(
    r"""
    (?P<jsx_open>   <[A-Z][A-Za-z0-9]*  )   |  # JSX component open tag
    (?P<prop_access>\b\w+\.\w+           )   |  # property access (a.b)
    (?P<call>       \b\w+\s*\(           )      # function call
    """,
    re.VERBOSE,
)


def _extract_tokens(lines: list[str]) -> list[dict]:
    tokens = []
    for lineno, line in enumerate(lines, start=1):
        for m in _INTERESTING.finditer(line):
            tokens.append(
                {
                    "type": m.lastgroup,
                    "value": m.group().strip(),
                    "line": lineno,
                    "col": m.start(),
                }
            )
    return tokens


# ---------------------------------------------------------------------------
# Hook extraction
# ---------------------------------------------------------------------------

# Matches:  useEffect(() => { ... }, [dep1, dep2])
# Captures the deps array (single line only; multi-line handled separately)
_USE_EFFECT_SINGLE = re.compile(
    r"useEffect\s*\(\s*(?:async\s*)?\(.*?\)\s*=>\s*\{.*?\}\s*,\s*\[(?P<deps>[^\]]*)\]"
)

# Matches the opening of a useEffect to track line numbers
_HOOK_OPEN = re.compile(r"\b(?P<name>use[A-Z][A-Za-z0-9]*)\s*\(")


def _extract_hooks(lines: list[str]) -> list[dict]:
    hooks = []
    source = "\n".join(lines)

    for lineno, line in enumerate(lines, start=1):
        for m in _HOOK_OPEN.finditer(line):
            hooks.append(
                {
                    "name": m.group("name"),
                    "line": lineno,
                    "raw_line": line.strip(),
                }
            )

    # Attach deps array where detectable on a single line
    for hook in hooks:
        if hook["name"] == "useEffect":
            m = _USE_EFFECT_SINGLE.search(hook["raw_line"])
            if m:
                raw_deps = m.group("deps")
                hook["deps"] = [d.strip() for d in raw_deps.split(",") if d.strip()]
            else:
                hook["deps"] = None  # multi-line or undetectable

    return hooks


# ---------------------------------------------------------------------------
# .map() call extraction (for missing-key detector)
# ---------------------------------------------------------------------------

_MAP_CALL = re.compile(r"\.\s*map\s*\(")


def _extract_map_calls(lines: list[str]) -> list[dict]:
    calls = []
    for lineno, line in enumerate(lines, start=1):
        if _MAP_CALL.search(line):
            calls.append({"line": lineno, "raw_line": line.strip()})
    return calls


# ---------------------------------------------------------------------------
# useState setter extraction
# ---------------------------------------------------------------------------

# Matches:  const [value, setValue] = useState(...)
_USE_STATE = re.compile(r"const\s*\[\s*\w+\s*,\s*(?P<setter>set\w+)\s*\]\s*=\s*useState")


def _extract_state_setters(lines: list[str]) -> list[str]:
    setters = []
    for line in lines:
        m = _USE_STATE.search(line)
        if m:
            setters.append(m.group("setter"))
    return setters
