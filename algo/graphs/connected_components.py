from algo.graphs.union_find import DisjointSet


def count_components(n: int, edges: list[tuple[int, int]]) -> int:
    ds = DisjointSet(n)
    components = n
    for u, v in edges:
        if ds.union(u, v):
            components -= 1
    return components
