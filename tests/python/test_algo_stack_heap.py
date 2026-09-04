from algo.stack.valid_parentheses import is_valid_parens
from algo.stack.min_stack import MinStack
from algo.stack.daily_temperatures import daily_temperatures
from algo.heap.kth_largest import find_kth_largest
from algo.heap.median_finder import MedianFinder


def test_stack_problems():
    assert is_valid_parens("()[]{}") is True
    assert is_valid_parens("([)]") is False
    ms = MinStack()
    ms.push(-2)
    ms.push(0)
    ms.push(-3)
    assert ms.get_min() == -3
    ms.pop()
    assert ms.top() == 0
    assert ms.get_min() == -2
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]


def test_heap_problems():
    assert find_kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    mf = MedianFinder()
    mf.add_num(1)
    mf.add_num(2)
    assert mf.find_median() == 1.5
    mf.add_num(3)
    assert mf.find_median() == 2.0
