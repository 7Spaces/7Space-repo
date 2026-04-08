from pykit.diff_utils import diff_dicts


def test_diff_dicts():
    res = diff_dicts({"a": 1, "b": 2}, {"b": 3, "c": 4})
    assert res["added"] == {"c": 4}
    assert res["removed"] == {"a": 1}
    assert res["changed"] == {"b": {"old": 2, "new": 3}}
