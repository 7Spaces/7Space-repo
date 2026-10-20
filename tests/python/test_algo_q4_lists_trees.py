from algo.linked_list.reverse_list import ListNode
from algo.linked_list.merge_two_sorted import merge_two_lists
from algo.heap.merge_k_lists import merge_k_lists
from algo.trees.tree_node import TreeNode
from algo.trees.same_tree import is_same_tree
from algo.trees.is_balanced import is_balanced


def test_q4_lists_and_trees():
    a = ListNode(1, ListNode(4))
    b = ListNode(2, ListNode(3))
    merged = merge_two_lists(a, b)
    vals = []
    while merged:
        vals.append(merged.val)
        merged = merged.next
    assert vals == [1, 2, 3, 4]

    k_merged = merge_k_lists([ListNode(1, ListNode(5)), ListNode(2)])
    assert k_merged is not None and k_merged.val == 1

    t1 = TreeNode(1, TreeNode(2), TreeNode(3))
    t2 = TreeNode(1, TreeNode(2), TreeNode(3))
    assert is_same_tree(t1, t2) is True
    assert is_balanced(t1) is True
