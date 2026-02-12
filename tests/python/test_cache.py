import time
from pykit.cache import TTLCache


def test_ttl_cache_set_get():
    c: TTLCache[str, int] = TTLCache(max_size=2, ttl_seconds=1.0)
    c.set("a", 1)
    assert c.get("a") == 1
    assert c.get("missing") is None


def test_ttl_cache_eviction():
    c: TTLCache[str, int] = TTLCache(max_size=2, ttl_seconds=5.0)
    c.set("a", 1)
    c.set("b", 2)
    c.set("c", 3)
    assert c.get("a") is None
    assert c.get("c") == 3


def test_ttl_expiration():
    c: TTLCache[str, int] = TTLCache(max_size=4, ttl_seconds=0.02)
    c.set("k", 42)
    time.sleep(0.03)
    assert c.get("k") is None
