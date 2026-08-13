from algo.graphs.topological_sort import topo_sort


def can_finish(num_courses: int, prerequisites: list[tuple[int, int]]) -> bool:
    edges = [(pre, course) for course, pre in prerequisites]
    return len(topo_sort(num_courses, edges)) == num_courses
