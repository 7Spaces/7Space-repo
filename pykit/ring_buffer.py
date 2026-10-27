from collections import deque
from typing import Generic, Iterator, TypeVar

T = TypeVar("T")


class RingBuffer(Generic[T]):
    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self._buf: deque[T] = deque(maxlen=capacity)

    def push(self, item: T) -> None:
        self._buf.append(item)

    def items(self) -> list[T]:
        return list(self._buf)

    def __len__(self) -> int:
        return len(self._buf)

    def __iter__(self) -> Iterator[T]:
        return iter(self._buf)
    @property
    def is_full(self) -> bool:
        return len(self._buf) == self.capacity

    def clear(self) -> None:
        self._buf.clear()
