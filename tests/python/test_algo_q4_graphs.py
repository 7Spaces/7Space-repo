from algo.graphs.connected_components import count_components
from algo.graphs.redundant_connection import find_redundant_connection
from algo.graphs.pacific_atlantic import pacific_atlantic


def test_q4_graphs():
    assert count_components(5, [(0, 1), (1, 2), (3, 4)]) == 2
    assert find_redundant_connection([[1, 2], [1, 3], [2, 3]]) == [2, 3]
    grid = [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]
    res = pacific_atlantic(grid)
    assert [0, 4] in res
    assert [4, 0] in res
