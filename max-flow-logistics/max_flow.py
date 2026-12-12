"""Edmonds-Karp and min-cut for a fictional distribution network."""
from collections import defaultdict, deque


def max_flow(edges, source, sink):
    """Return flow value, the source side of a minimum cut, and path history."""
    if source == sink:
        raise ValueError("Source and sink must differ.")
    residual = defaultdict(dict)
    for u, v, capacity in edges:
        if u == v or type(capacity) is not int or capacity < 0:
            raise ValueError("Use nonnegative integer capacities and no self-loops.")
        residual[u][v] = residual[u].get(v, 0) + capacity
        residual[v].setdefault(u, 0)
    total, steps = 0, []
    while True:
        parent, queue = {source: None}, deque([source])
        while queue and sink not in parent:
            u = queue.popleft()
            for v, remaining in residual[u].items():
                if remaining > 0 and v not in parent:
                    parent[v] = u
                    queue.append(v)
        if sink not in parent:
            return total, set(parent), steps
        path = [sink]
        while path[-1] != source:
            path.append(parent[path[-1]])
        path.reverse()
        arcs = list(zip(path, path[1:]))
        delta = min(residual[u][v] for u, v in arcs)
        for u, v in arcs:
            residual[u][v] -= delta
            residual[v][u] += delta
        total += delta
        steps.append((path, delta))


def distribution_edges(south_limit):
    return [
        ("Source", "Warehouse A", 8), ("Source", "Warehouse B", 6),
        ("Warehouse A", "North", 6), ("Warehouse A", "South", 4),
        ("Warehouse B", "North", 3), ("Warehouse B", "South", 3),
        ("North", "Sink", 7), ("South", "Sink", south_limit),
    ]


if __name__ == "__main__":
    for label, limit in [("Baseline", 5), ("Expanded South capacity", 8)]:
        edges = distribution_edges(limit)
        value, reachable, steps = max_flow(edges, "Source", "Sink")
        cut = [(u, v, c) for u, v, c in edges if u in reachable and v not in reachable]
        print(f"{label}: {value} pallets/hour")
        for path, increment in steps:
            print(f"  {' -> '.join(path)}: +{increment}")
        print(f"  Min cut: {cut} (capacity {sum(c for _, _, c in cut)})")
