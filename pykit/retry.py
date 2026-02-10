import functools
import random
import time
from typing import Callable, Tuple, Type, TypeVar

T = TypeVar("T")


def retry(
    max_attempts: int = 3,
    delay: float = 0.1,
    backoff: float = 2.0,
    exceptions: Tuple[Type[BaseException], ...] = (Exception,),
    jitter: float = 0.0,
) -> Callable[[Callable[..., T]], Callable[..., T]]:
    if max_attempts < 1:
        raise ValueError("max_attempts must be >= 1")

    def decorator(fn: Callable[..., T]) -> Callable[..., T]:
        @functools.wraps(fn)
        def wrapper(*args, **kwargs) -> T:
            wait = delay
            last_err: BaseException | None = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return fn(*args, **kwargs)
                except exceptions as exc:
                    last_err = exc
                    if attempt == max_attempts:
                        raise
                    extra = random.uniform(0, jitter * wait) if jitter > 0 else 0.0
                    time.sleep(wait + extra)
                    wait *= backoff
            assert last_err is not None
            raise last_err

        return wrapper

    return decorator
