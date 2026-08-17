from dataclasses import dataclass
import math
from typing import Generic, Sequence, TypeVar

T = TypeVar("T")


@dataclass(frozen=True)
class Page(Generic[T]):
    items: list[T]
    page: int
    per_page: int
    total: int

    @property
    def total_pages(self) -> int:
        return max(1, math.ceil(self.total / self.per_page))

    @property
    def has_next(self) -> bool:
        return self.page < self.total_pages

    @property
    def has_prev(self) -> bool:
        return self.page > 1


def paginate(seq: Sequence[T], page: int = 1, per_page: int = 20) -> Page[T]:
    if page < 1 or per_page < 1:
        raise ValueError("page and per_page must be >= 1")
    start = (page - 1) * per_page
    end = start + per_page
    return Page(items=list(seq[start:end]), page=page, per_page=per_page, total=len(seq))
def slice_by_offset(seq: Sequence[T], offset: int = 0, limit: int = 20) -> list[T]:
    if offset < 0 or limit < 0:
        raise ValueError("offset and limit must be non-negative")
    return list(seq[offset : offset + limit])
