from algo.arrays.three_sum import three_sum
from algo.arrays.container_water import max_area
from algo.arrays.trapping_rain_water import trap
from algo.arrays.rotate_image import rotate_matrix
from algo.arrays.spiral_matrix import spiral_order


def test_two_pointers():
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6


def test_matrix():
    m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert spiral_order(m) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
    rotate_matrix(m)
    assert m == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
