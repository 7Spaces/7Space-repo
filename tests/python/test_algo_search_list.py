from algo.binary_search.search_rotated import search_rotated
from algo.binary_search.koko_bananas import min_eating_speed
from algo.linked_list.reverse_list import ListNode, reverse_list
from algo.linked_list.detect_cycle import has_cycle


def test_binary_search():
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert min_eating_speed([3, 6, 7, 11], 8) == 4


def test_linked_list():
    n1 = ListNode(1, ListNode(2, ListNode(3)))
    rev = reverse_list(n1)
    assert rev is not None and rev.val == 3
    assert has_cycle(rev) is False
