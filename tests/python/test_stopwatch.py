import time
from pykit.stopwatch import Stopwatch


def test_stopwatch():
    sw = Stopwatch().start()
    time.sleep(0.01)
    elapsed = sw.stop()
    assert elapsed > 0.0
    assert sw.elapsed_ms > 0.0
