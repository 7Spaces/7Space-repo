def subsets(nums: list[int]) -> list[list[int]]:
    res: list[list[int]] = []
    path: list[int] = []

    def dfs(idx: int) -> None:
        if idx == len(nums):
            res.append(path[:])
            return
        dfs(idx + 1)
        path.append(nums[idx])
        dfs(idx + 1)
        path.pop()

    dfs(0)
    return res
