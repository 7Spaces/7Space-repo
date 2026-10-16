from algo.stack.eval_rpn import eval_rpn
from algo.stack.car_fleet import car_fleet
from algo.stack.asteroid_collision import asteroid_collision
from algo.dp.house_robber_ii import rob_circular
from algo.dp.palindromic_substrings import count_substrings
from algo.dp.longest_palindrome import longest_palindrome


def test_q4_stack():
    assert eval_rpn(["2", "1", "+", "3", "*"]) == 9
    assert car_fleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]) == 3
    assert asteroid_collision([5, 10, -5]) == [5, 10]


def test_q4_dp():
    assert rob_circular([2, 3, 2]) == 3
    assert count_substrings("aaa") == 6
    assert longest_palindrome("babad") in {"bab", "aba"}
