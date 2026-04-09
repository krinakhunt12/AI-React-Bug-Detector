import os
from dotenv import load_dotenv
from typing import Literal, Optional

load_dotenv()

Severity = Literal["critical", "warning", "info"]


def get_env(key: str, default: Optional[str] = None) -> Optional[str]:
    """Retrieve an environment variable."""
    return os.getenv(key, default)


def make_issue(
    type: str,
    severity: Severity,
    line: int,
    message: str,
    suggestion: Optional[str] = None,
) -> dict:
    """
    Factory for a RawIssue dict.
    Keeps detector code clean — just call make_issue(...).
    The `file` key is injected by the detector orchestrator.
    """
    issue = {
        "type": type,
        "severity": severity,
        "line": line,
        "message": message,
    }
    if suggestion is not None:
        issue["suggestion"] = suggestion
    return issue


def strip_comments(source: str) -> str:
    """
    Remove single-line (//) and multi-line (/* */) JS/TS comments.
    Useful for detectors that should not trigger on commented-out code.
    """
    import re
    # Remove multi-line comments
    source = re.sub(r"/\*.*?\*/", "", source, flags=re.DOTALL)
    # Remove single-line comments
    source = re.sub(r"//[^\n]*", "", source)
    return source


def is_test_file(path: str) -> bool:
    """Return True if the file path looks like a test file."""
    lower = path.lower()
    return any(
        seg in lower
        for seg in [".test.", ".spec.", "__tests__", "/tests/", "/test/"]
    )


def normalize_path(path: str) -> str:
    """Normalize path separators to forward slashes."""
    return path.replace("\\", "/")
