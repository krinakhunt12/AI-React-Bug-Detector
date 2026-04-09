"""
Report service.

Takes the flat list of RawIssue dicts produced by the detector
orchestrator and groups them by file into the final report structure.
"""

from collections import defaultdict
from app.models.schema import Issue, FileReport


def build_report(raw_issues: list[dict]) -> list[FileReport]:
    """
    Group raw issues by file path and return a list of FileReport objects
    sorted by file path for deterministic output.
    """
    grouped: dict[str, list[dict]] = defaultdict(list)

    for issue in raw_issues:
        file_path = issue.get("file", "unknown")
        grouped[file_path].append(issue)

    report: list[FileReport] = []

    for file_path in sorted(grouped.keys()):
        issues = [
            Issue(
                type=i.get("type", "unknown"),
                severity=i.get("severity", "info"),
                line=i.get("line", 0),
                message=i.get("message", ""),
                suggestion=i.get("suggestion"),
            )
            for i in sorted(grouped[file_path], key=lambda x: x.get("line", 0))
        ]
        report.append(FileReport(file=file_path, issues=issues))

    return report
