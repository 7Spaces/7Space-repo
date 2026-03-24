from pykit.validator import is_valid_email, is_valid_port


def test_email_validation():
    assert is_valid_email("user@example.com") is True
    assert is_valid_email("bad-email") is False


def test_port_validation():
    assert is_valid_port(8080) is True
    assert is_valid_port(0) is False
    assert is_valid_port(True) is False
