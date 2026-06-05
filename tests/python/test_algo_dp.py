from algo.dp.coin_change import coin_change
from algo.dp.lis import length_of_lis
from algo.dp.edit_distance import min_distance
from algo.dp.house_robber import rob
from algo.dp.knapsack import knapsack_01


def test_dp():
    assert coin_change([1, 2, 5], 11) == 3
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert min_distance("horse", "ros") == 3
    assert rob([2, 7, 9, 3, 1]) == 12
    assert knapsack_01([1, 3, 4], [15, 20, 30], 4) == 35
