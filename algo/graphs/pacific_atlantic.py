def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:
    if not heights:
        return []
    rows, cols = len(heights), len(heights[0])
    pac: set[tuple[int, int]] = set()
    atl: set[tuple[int, int]] = set()

    def dfs(r: int, c: int, visited: set[tuple[int, int]], prev_h: int) -> None:
        if (
            r < 0
            or r >= rows
            or c < 0
            or c >= cols
            or (r, c) in visited
            or heights[r][c] < prev_h
        ):
            return
        visited.add((r, c))
        h = heights[r][c]
        dfs(r + 1, c, visited, h)
        dfs(r - 1, c, visited, h)
        dfs(r, c + 1, visited, h)
        dfs(r, c - 1, visited, h)

    for c in range(cols):
        dfs(0, c, pac, heights[0][c])
        dfs(rows - 1, c, atl, heights[rows - 1][c])
    for r in range(rows):
        dfs(r, 0, pac, heights[r][0])
        dfs(r, cols - 1, atl, heights[r][cols - 1])

    return sorted([r, c] for r, c in (pac & atl))
