from pykit.iter_utils import batch_iter


def test_batch_iter():
    assert list(batch_iter(range(5), 2)) == [[0, 1], [2, 3], [4]]
from pykit.iter_utils import flatten


def test_flatten():
    assert list(flatten([[1, 2], [3], []])) == [1, 2, 3]
