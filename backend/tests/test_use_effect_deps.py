import pytest
from app.services.parser import _parse_source
from app.detectors.use_effect_deps import detect


def _make_file(source: str) -> dict:
    return _parse_source("src/Test.jsx", source)


def test_detects_missing_dependency():
    source = """
    import React, { useEffect, useState } from 'react';

    function App() {
      const [data, setData] = useState(null);

      useEffect(() => {
        fetchData();
      }, []);

      return <div />;
    }
    """
    parsed = _make_file(source)
    issues = detect(parsed)
    types = [i["type"] for i in issues]
    assert "useEffect-missing-dependency" in types


def test_no_issue_when_dep_present():
    source = """
    useEffect(() => {
      fetchData();
    }, [fetchData]);
    """
    parsed = _make_file(source)
    issues = detect(parsed)
    # fetchData is present in deps — should not flag it
    missing = [i for i in issues if "fetchData" in i["message"]]
    assert len(missing) == 0


def test_no_issue_for_ignored_globals():
    source = """
    useEffect(() => {
      console.log('hello');
      window.scrollTo(0, 0);
    }, []);
    """
    parsed = _make_file(source)
    issues = detect(parsed)
    assert len(issues) == 0


def test_issue_has_suggestion():
    source = """
    useEffect(() => {
      loadUser();
    }, []);
    """
    parsed = _make_file(source)
    issues = detect(parsed)
    for issue in issues:
        assert issue.get("suggestion") is not None
