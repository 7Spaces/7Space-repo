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
from pykit.str_utils import to_snake_case, to_camel_case


def test_case_conversions():
    assert to_snake_case("HTTPServerError") == "http_server_error"
    assert to_snake_case("userId") == "user_id"
    assert to_camel_case("user_profile_id") == "userProfileId"
    assert to_camel_case("") == ""
from pykit.str_utils import mask_secret


def test_mask_secret():
    assert mask_secret("secret1234", 4) == "******1234"
    assert mask_secret("abc", 4) == "***"
