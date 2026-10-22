import time


class Stopwatch:
    def __init__(self) -> None:
        self._start: float | None = None
        self._elapsed: float = 0.0

    def start(self) -> "Stopwatch":
        if self._start is None:
            self._start = time.perf_counter()
        return self

    def stop(self) -> float:
        if self._start is not None:
            self._elapsed += time.perf_counter() - self._start
            self._start = None
        return self._elapsed

    @property
    def elapsed_ms(self) -> float:
        total = self._elapsed
        if self._start is not None:
            total += time.perf_counter() - self._start
        return total * 1000.0
    def reset(self) -> None:
        self._start = None
        self._elapsed = 0.0
