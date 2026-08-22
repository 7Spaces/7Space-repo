from pykit.url_utils import add_query_params, strip_fragment


def test_add_query_params():
    out = add_query_params("https://example.com/search?q=py", {"page": 2})
    assert "q=py" in out
    assert "page=2" in out


def test_strip_fragment():
    assert strip_fragment("https://example.com/docs#intro") == "https://example.com/docs"
from pykit.url_utils import is_http_url


def test_is_http_url():
    assert is_http_url("https://github.com/7Spaces") is True
    assert is_http_url("ftp://files.example.com") is False
    assert is_http_url("not-a-url") is False
