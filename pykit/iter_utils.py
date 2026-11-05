from typing import Iterable, Iterator, TypeVar

T = TypeVar("T")


def batch_iter(iterable: Iterable[T], size: int) -> Iterator[list[T]]:
    if size <= 0:
        raise ValueError("size must be positive")
    batch: list[T] = []
    for item in iterable:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch
def flatten(nested: Iterable[Iterable[T]]) -> Iterator[T]:
    for sub in nested:
        yield from sub
