from pykit.diff_utils import diff_dicts


def test_diff_dicts():
    res = diff_dicts({"a": 1, "b": 2}, {"b": 3, "c": 4})
    assert res["added"] == {"c": 4}
    assert res["removed"] == {"a": 1}
    assert res["changed"] == {"b": {"old": 2, "new": 3}}
from pykit.diff_utils import text_diff


def test_text_diff():
    out = text_diff("line1\nline2\n", "line1\nline3\n")
    assert "-line2" in out
    assert "+line3" in out
