from typing import Iterator


def backoff_delays(
    initial: float = 0.1,
    factor: float = 2.0,
    max_delay: float = 10.0,
    max_steps: int | None = None,
) -> Iterator[float]:
    if initial <= 0:
        raise ValueError("initial must be positive")
    delay = initial
    step = 0
    while max_steps is None or step < max_steps:
        yield min(delay, max_delay)
        delay *= factor
        step += 1
