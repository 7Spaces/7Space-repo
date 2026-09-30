from collections import defaultdict


def subarray_sum(nums: list[int], k: int) -> int:
    prefix_counts: dict[int, int] = defaultdict(int)
    prefix_counts[0] = 1
    cur = 0
    ans = 0
    for n in nums:
        cur += n
        ans += prefix_counts[cur - k]
        prefix_counts[cur] += 1
    return ans
