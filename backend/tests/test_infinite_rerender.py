import pytest
from app.services.parser import _parse_source
from app.detectors.infinite_rerender import detect


def _make_file(source: str) -> dict:
    return _parse_source("src/Test.jsx", source)


def test_detects_setter_in_render_body():
    source = """
    function App() {
      const [count, setCount] = useState(0);
      setCount(count + 1);   // called directly in render
      return <div>{count}</div>;
    }
    """
    parsed = _make_file(source)
    issues = detect(parsed)
    assert any(i["type"] == "infinite-rerender" for i in issues)


def test_no_issue_setter_inside_useEffect():
    source = """
    function App() {
      const [count, setCount] = useState(0);
      useEffect(() => {
        setCount(1);
      }, []);
      return <div>{count}</div>;
    }
    """
    parsed = _make_file(source)
    issues = detect(parsed)
    assert not any(i["type"] == "infinite-rerender" for i in issues)


def test_no_issue_setter_inside_handler():
    source = """
    function App() {
      const [val, setVal] = useState('');
      const handleChange = (e) => {
        setVal(e.target.value);
      };
      return <input onChange={handleChange} />;
    }
    """
    parsed = _make_file(source)
    issues = detect(parsed)
    assert not any(i["type"] == "infinite-rerender" for i in issues)


def test_severity_is_critical():
    source = """
    function App() {
      const [x, setX] = useState(0);
      setX(1);
      return null;
    }
    """
    parsed = _make_file(source)
    issues = detect(parsed)
    rerender_issues = [i for i in issues if i["type"] == "infinite-rerender"]
    assert all(i["severity"] == "critical" for i in rerender_issues)
