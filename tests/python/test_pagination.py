import pytest
from pykit.pagination import paginate


def test_paginate_basic():
    p = paginate(list(range(25)), page=2, per_page=10)
    assert p.items == list(range(10, 20))
    assert p.total_pages == 3
    assert p.has_prev is True
    assert p.has_next is True


def test_paginate_invalid():
    with pytest.raises(ValueError):
        paginate([1, 2], page=0)
from pykit.pagination import slice_by_offset


def test_slice_by_offset():
    assert slice_by_offset([10, 20, 30, 40], offset=1, limit=2) == [20, 30]
