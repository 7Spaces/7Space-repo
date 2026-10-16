from algo.arrays.best_time_stock import max_profit
from algo.arrays.longest_consecutive import longest_consecutive
from algo.arrays.subarray_sum_k import subarray_sum
from algo.arrays.valid_palindrome import is_palindrome
from algo.arrays.reverse_words import reverse_words
from algo.binary_search.search_2d_matrix import search_matrix
from algo.binary_search.find_min_rotated import find_min


def test_q4_arrays():
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert subarray_sum([1, 1, 1], 2) == 2
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert reverse_words("  hello   world  ") == "world hello"


def test_q4_binary_search():
    assert search_matrix([[1, 3, 5], [10, 11, 16]], 11) is True
    assert find_min([3, 4, 5, 1, 2]) == 1
