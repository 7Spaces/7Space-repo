from algo.trees.tree_node import TreeNode, level_order
from algo.trees.validate_bst import is_valid_bst
from algo.trees.lca import lowest_common_ancestor
from algo.graphs.num_islands import num_islands
from algo.graphs.topological_sort import topo_sort
from algo.graphs.dijkstra import dijkstra
from algo.graphs.union_find import DisjointSet


def test_trees():
    root = TreeNode(2, TreeNode(1), TreeNode(3))
    assert level_order(root) == [[2], [1, 3]]
    assert is_valid_bst(root) is True
    assert lowest_common_ancestor(root, 1, 3) is root


def test_graphs():
    assert num_islands([["1", "1", "0"], ["0", "1", "0"], ["0", "0", "1"]]) == 2
    assert topo_sort(4, [(0, 1), (0, 2), (1, 3), (2, 3)]) == [0, 1, 2, 3]
    assert dijkstra(3, [(0, 1, 4), (0, 2, 1), (2, 1, 2)], 0) == [0.0, 3.0, 1.0]
    ds = DisjointSet(3)
    assert ds.union(0, 1) is True
    assert ds.find(0) == ds.find(1)
