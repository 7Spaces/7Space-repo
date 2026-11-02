from pykit.backoff import backoff_delays


def test_backoff_delays():
    delays = list(backoff_delays(initial=1.0, factor=2.0, max_delay=5.0, max_steps=4))
    assert delays == [1.0, 2.0, 4.0, 5.0]
import pytest


def test_backoff_invalid():
    with pytest.raises(ValueError):
        list(backoff_delays(initial=0.0, max_steps=1))
