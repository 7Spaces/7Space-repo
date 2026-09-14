from algo.dp.jump_game import can_jump
from algo.dp.word_break import word_break
from algo.dp.decode_ways import num_decodings
from algo.dp.max_product_subarray import max_product
from algo.dp.climb_stairs import climb_stairs
from algo.dp.unique_paths import unique_paths
from algo.trees.tree_node import TreeNode
from algo.trees.max_depth import max_depth
from algo.trees.invert_tree import invert_tree
from algo.trees.diameter_binary_tree import diameter_of_binary_tree
from algo.trees.right_side_view import right_side_view
from algo.graphs.rotting_oranges import oranges_rotting
from algo.graphs.course_schedule import can_finish


def test_extra_dp():
    assert can_jump([2, 3, 1, 1, 4]) is True
    assert word_break("leetcode", ["leet", "code"]) is True
    assert num_decodings("226") == 3
    assert max_product([2, 3, -2, 4]) == 6
    assert climb_stairs(5) == 8
    assert unique_paths(3, 7) == 28


def test_extra_trees_and_graphs():
    root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
    assert max_depth(root) == 3
    assert diameter_of_binary_tree(root) == 3
    assert right_side_view(root) == [1, 3, 5]
    inv = invert_tree(TreeNode(2, TreeNode(1), TreeNode(3)))
    assert inv is not None and inv.left.val == 3
    assert oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4
    assert can_finish(2, [(1, 0)]) is True
    assert can_finish(2, [(1, 0), (0, 1)]) is False
