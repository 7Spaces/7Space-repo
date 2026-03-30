from pykit.validator import is_valid_email, is_valid_port


def test_email_validation():
    assert is_valid_email("user@example.com") is True
    assert is_valid_email("bad-email") is False


def test_port_validation():
    assert is_valid_port(8080) is True
    assert is_valid_port(0) is False
    assert is_valid_port(True) is False
import pytest
from pykit.validator import is_valid_ipv4, require_non_empty


def test_ipv4():
    assert is_valid_ipv4("192.168.1.1") is True
    assert is_valid_ipv4("999.1.1.1") is False


def test_require_non_empty():
    assert require_non_empty("  ok ") == "ok"
    with pytest.raises(ValueError):
        require_non_empty("   ", "name")
