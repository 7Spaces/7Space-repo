import time
from pykit.rate_limiter import TokenBucket


def test_token_bucket_burst_and_refill():
    bucket = TokenBucket(rate=20.0, capacity=2.0)
    assert bucket.allow() is True
    assert bucket.allow() is True
    assert bucket.allow() is False
    time.sleep(0.06)
    assert bucket.allow() is True
