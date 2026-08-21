from pykit.url_utils import add_query_params, strip_fragment


def test_add_query_params():
    out = add_query_params("https://example.com/search?q=py", {"page": 2})
    assert "q=py" in out
    assert "page=2" in out


def test_strip_fragment():
    assert strip_fragment("https://example.com/docs#intro") == "https://example.com/docs"
