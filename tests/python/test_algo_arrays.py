from algo.arrays.two_sum import two_sum
from algo.arrays.max_subarray import max_subarray
from algo.arrays.merge_intervals import merge_intervals
from algo.arrays.product_except_self import product_except_self
from algo.sliding_window.longest_substring import length_of_longest_substring
from algo.sliding_window.min_window_subarray import min_subarray_len


def test_array_problems():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert merge_intervals([[1, 3], [2, 6], [8, 10]]) == [[1, 6], [8, 10]]
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]


def test_sliding_window():
    assert length_of_longest_substring("abcabcbb") == 3
    assert min_subarray_len(7, [2, 3, 1, 2, 4, 3]) == 2
