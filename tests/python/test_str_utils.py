import pytest
from pykit.str_utils import slugify, truncate


def test_slugify():
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("  Multiple   Spaces  ") == "multiple-spaces"


def test_truncate():
    assert truncate("hello world", 5) == "he..."
    assert truncate("hi", 10) == "hi"
    with pytest.raises(ValueError):
        truncate("abc", -1)
