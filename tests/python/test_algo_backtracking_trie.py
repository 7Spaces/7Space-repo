from algo.backtracking.subsets import subsets
from algo.backtracking.permutations import permute
from algo.backtracking.combination_sum import combination_sum
from algo.backtracking.word_search import exist
from algo.trees.trie import Trie


def test_backtracking():
    assert len(subsets([1, 2, 3])) == 8
    assert len(permute([1, 2, 3])) == 6
    assert combination_sum([2, 3, 6, 7], 7) == [[2, 2, 3], [7]]
    board = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
    assert exist(board, "ABCCED") is True


def test_trie():
    t = Trie()
    t.insert("apple")
    assert t.search("apple") is True
    assert t.search("app") is False
    assert t.starts_with("app") is True
