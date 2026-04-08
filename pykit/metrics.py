from collections import defaultdict
import time
from contextlib import contextmanager
from typing import Iterator


class MetricsRegistry:
    def __init__(self) -> None:
        self.counters: dict[str, int] = defaultdict(int)
        self.timings: dict[str, list[float]] = defaultdict(list)

    def inc(self, name: str, value: int = 1) -> None:
        self.counters[name] += value

    @contextmanager
    def timer(self, name: str) -> Iterator[None]:
        t0 = time.perf_counter()
        try:
            yield
        finally:
            self.timings[name].append(time.perf_counter() - t0)
    def timing_avg_ms(self, name: str) -> float:
        samples = self.timings.get(name, [])
        if not samples:
            return 0.0
        return (sum(samples) / len(samples)) * 1000.0
    def reset(self) -> None:
        self.counters.clear()
        self.timings.clear()
