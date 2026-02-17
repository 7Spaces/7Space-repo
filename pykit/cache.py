from collections import OrderedDict
import time
from typing import Generic, Optional, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class TTLCache(Generic[K, V]):
    def __init__(self, max_size: int = 128, ttl_seconds: float = 60.0) -> None:
        if max_size <= 0:
            raise ValueError("max_size must be positive")
        self.max_size = max_size
        self.ttl_seconds = ttl_seconds
        self._store: dict[K, tuple[V, float]] = {}

    def get(self, key: K) -> Optional[V]:
        item = self._store.get(key)
        if item is None:
            return None
        val, expires_at = item
        if time.monotonic() >= expires_at:
            del self._store[key]
            return None
        return val

    def set(self, key: K, value: V) -> None:
        if len(self._store) >= self.max_size and key not in self._store:
            oldest_key = next(iter(self._store))
            del self._store[oldest_key]
        self._store[key] = (value, time.monotonic() + self.ttl_seconds)

    def delete(self, key: K) -> bool:
        return self._store.pop(key, None) is not None

    def clear(self) -> None:
        self._store.clear()
    def __len__(self) -> int:
        now = time.monotonic()
        expired = [k for k, (_, exp) in self._store.items() if now >= exp]
        for k in expired:
            del self._store[k]
        return len(self._store)

    def __contains__(self, key: K) -> bool:
        return self.get(key) is not None
