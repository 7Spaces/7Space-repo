from algo.graphs.union_find import DisjointSet


def find_redundant_connection(edges: list[list[int]]) -> list[int]:
    ds = DisjointSet(len(edges) + 1)
    for u, v in edges:
        if not ds.union(u, v):
            return [u, v]
    return []
