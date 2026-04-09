import pytest
from app.services.parser import _parse_source
from app.detectors.null_access import detect


def _make_file(source: str) -> dict:
    return _parse_source("src/Test.tsx", source)


def test_detects_unsafe_property_access():
    source = """
    const user: User | null = getUser();
    console.log(user.name);
    """
    parsed = _make_file(source)
    issues = detect(parsed)
    assert any(i["type"] == "unsafe-null-access" for i in issues)


def test_no_issue_with_optional_chaining():
    source = """
    const user: User | null = getUser();
    console.log(user?.name);
    """
    parsed = _make_file(source)
    issues = detect(parsed)
    assert not any(i["type"] == "unsafe-null-access" for i in issues)


def test_no_issue_with_null_guard():
    source = """
    const user: User | null = getUser();
    if (user !== null) {
      console.log(user.name);
    }
    """
    parsed = _make_file(source)
    issues = detect(parsed)
    assert not any(i["type"] == "unsafe-null-access" for i in issues)


def test_suggestion_contains_optional_chaining():
    source = """
    const item: Item | undefined = items.find(x => x.id === id);
    const label = item.label;
    """
    parsed = _make_file(source)
    issues = detect(parsed)
    null_issues = [i for i in issues if i["type"] == "unsafe-null-access"]
    for issue in null_issues:
        assert "?." in issue.get("suggestion", "")
