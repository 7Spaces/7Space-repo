def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    res: list[list[int]] = []
    path: list[int] = []
    candidates.sort()

    def dfs(start: int, rem: int) -> None:
        if rem == 0:
            res.append(path[:])
            return
        for i in range(start, len(candidates)):
            c = candidates[i]
            if c > rem:
                break
            path.append(c)
            dfs(i, rem - c)
            path.pop()

    dfs(0, target)
    return res
