import pytest
from pykit.retry import retry


def test_retry_succeeds_after_failures():
    calls = 0

    @retry(max_attempts=3, delay=0.001)
    def flaky():
        nonlocal calls
        calls += 1
        if calls < 3:
            raise RuntimeError("transient")
        return "ok"

    assert flaky() == "ok"
    assert calls == 3


def test_retry_exhausted():
    @retry(max_attempts=2, delay=0.001, exceptions=(ValueError,))
    def always_fail():
        raise ValueError("bad")

    with pytest.raises(ValueError):
        always_fail()
