#!/usr/bin/env python3
"""
shortest_path.py

Implements a simple adjacency representation for weighted graphs and
Dijkstra's shortest-path algorithm. Provides two example graphs:
 - `graph_video`: a graph chosen to reproduce the example output in the
   README (shortest path S -> B -> H -> G -> E, distance 7)
 - `graph_small`: the provided small graph for Challenge 5

Run as script to compute and print results for both graphs.
"""
from heapq import heappush, heappop
from typing import Dict, Tuple, List, Any

Graph = Dict[Any, Dict[Any, float]]


def dijkstra(graph: Graph, start, end) -> Tuple[List[Any], float, Dict[Any, float], Dict[Any, Any]]:
    """
    Compute shortest path in `graph` from `start` to `end` using Dijkstra's algorithm.
    `graph` is adjacency dict: node -> {neighbor: weight, ...}

    Returns: (path_list, distance, distances, predecessors)
    - `path_list` is list of nodes from start to end (empty if no path)
    - `distance` is total weight (float('inf') if no path)
    - `distances` dict maps node -> shortest distance from start
    - `predecessors` dict maps node -> previous node on shortest path
    """
    # min-heap of (dist, node)
    heap = []
    heappush(heap, (0, start))

    distances = {n: float('inf') for n in graph}
    distances[start] = 0
    predecessors = {}
    visited = set()

    while heap:
        dist_u, u = heappop(heap)
        if u in visited:
            continue
        visited.add(u)
        if u == end:
            break
        for v, w in graph.get(u, {}).items():
            if v in visited:
                continue
            alt = dist_u + w
            if alt < distances.get(v, float('inf')):
                distances[v] = alt
                predecessors[v] = u
                heappush(heap, (alt, v))

    if distances.get(end, float('inf')) == float('inf'):
        return ([], float('inf'), distances, predecessors)

    # reconstruct path
    path = []
    node = end
    while True:
        path.append(node)
        if node == start:
            break
        node = predecessors.get(node)
        if node is None:
            # something went wrong
            return ([], float('inf'), distances, predecessors)
    path.reverse()
    return (path, distances[end], distances, predecessors)


def format_analysis(path: List[Any], graph: Graph) -> List[str]:
    """
    Given a path [n0, n1, n2, ...], produce analysis lines like 'n0->n1(2)'.
    """
    lines = []
    for i in range(len(path) - 1):
        a, b = path[i], path[i + 1]
        w = graph[a][b]
        lines.append(f"{a}->{b}({int(w) if float(w).is_integer() else w})")
    return lines


# Construct an example graph that yields the sample shortest path in README.
# The README example: shortest path: S -> B -> H -> G -> E with distances
# S->B(2), B->H(1), H->G(2), G->E(2) total 7
# We add a few extra nodes/edges so the graph is realistic but ensure this
# path is indeed the shortest.
graph_video: Graph = {
    'S': {'A': 7, 'B': 2, 'C': 9},
    'A': {'D': 6, 'S': 7, 'B': 3},
    'B': {'S': 2, 'H': 1, 'C': 5, 'A': 3},
    'C': {'S': 9, 'B': 5, 'E': 10},
    'D': {'A': 6, 'G': 5, 'F': 4},
    'E': {'C': 10, 'G': 2, 'K': 3},
    'F': {'D': 4, 'H': 6},
    'G': {'D': 5, 'H': 2, 'E': 2},
    'H': {'B': 1, 'G': 2, 'F': 6, 'I': 4},
    'I': {'H': 4, 'J': 3},
    'J': {'I': 3, 'K': 5},
    'K': {'J': 5, 'E': 3}
}

# Small graph for Challenge 5
# Nodes: A, B, C, D, E, F
# Weights provided in README
graph_small: Graph = {
    'A': {'B': 2, 'D': 8},
    'B': {'A': 2, 'E': 6, 'D': 5},
    'C': {},
    'D': {'A': 8, 'B': 5, 'E': 3, 'F': 2},
    'E': {'B': 6, 'D': 3, 'C': 9, 'F': 1},
    'F': {'D': 2, 'E': 1, 'C': 3}
}


def run_example_graph():
    print("Running example (video) graph: start=S, end=E")
    start, end = 'S', 'E'
    path, dist, _, _ = dijkstra(graph_video, start, end)
    if not path:
        print("No path found")
        return
    print(f"shortest path: {' -> '.join(path)}")
    print("analysis:")
    for line in format_analysis(path, graph_video):
        print(line)
    print(f"shortest distance is: {int(dist) if float(dist).is_integer() else dist}")


def run_small_graph():
    print("\nRunning small graph: start=A, end=C")
    start, end = 'A', 'C'
    path, dist, _, _ = dijkstra(graph_small, start, end)
    if not path:
        print("No path found")
        return
    print(f"shortest path: {' -> '.join(path)}")
    print("analysis:")
    for line in format_analysis(path, graph_small):
        print(line)
    print(f"shortest distance is: {int(dist) if float(dist).is_integer() else dist}")


if __name__ == '__main__':
    run_example_graph()
    run_small_graph()
