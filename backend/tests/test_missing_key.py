import pytest
from app.services.parser import _parse_source
from app.detectors.missing_key import detect


def _make_file(source: str) -> dict:
    return _parse_source("src/Test.jsx", source)


def test_detects_missing_key():
    source = """
    function List({ items }) {
      return (
        <ul>
          {items.map(item => (
            <li>{item.name}</li>
          ))}
        </ul>
      );
    }
    """
    parsed = _make_file(source)
    issues = detect(parsed)
    assert any(i["type"] == "missing-key-in-list" for i in issues)


def test_no_issue_when_key_present():
    source = """
    function List({ items }) {
      return (
        <ul>
          {items.map(item => (
            <li key={item.id}>{item.name}</li>
          ))}
        </ul>
      );
    }
    """
    parsed = _make_file(source)
    issues = detect(parsed)
    assert not any(i["type"] == "missing-key-in-list" for i in issues)


def test_no_issue_for_non_jsx_map():
    source = """
    const doubled = numbers.map(n => n * 2);
    """
    parsed = _make_file(source)
    issues = detect(parsed)
    assert not any(i["type"] == "missing-key-in-list" for i in issues)


def test_issue_severity_is_warning():
    source = """
    {items.map(item => <div>{item}</div>)}
    """
    parsed = _make_file(source)
    issues = detect(parsed)
    key_issues = [i for i in issues if i["type"] == "missing-key-in-list"]
    assert all(i["severity"] == "warning" for i in key_issues)
