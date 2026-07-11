"""Breadth-First Search (BFS) Algorithm.

Implements BFS on a graph represented using an adjacency list model (Graph).
Two functions are provided:
  - bfs: level-order traversal of the graph
  - bfs_shortest_path: finds the shortest path (fewest edges) between start and goal
"""

from collections import defaultdict, deque
from typing import Any, Dict, List, Optional, Set


class Graph:
    """Adjacency-list graph. add_edge is O(1); works directed or undirected."""

    def __init__(self) -> None:
        self.adj: Dict[Any, List[Any]] = defaultdict(list)

    def add_edge(self, u: Any, v: Any, bidirectional: bool = True) -> None:
        self.adj[u].append(v)
        if bidirectional:
            self.adj[v].append(u)


def bfs(graph: Graph, start: Any) -> List[Any]:
    """Level-order BFS using deque for O(1) popleft (list.pop(0) would be O(n))."""
    visited: Set[Any] = {start}
    order: List[Any] = []
    queue: deque = deque([start])

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.adj.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


def bfs_shortest_path(graph: Graph, start: Any, goal: Any) -> Optional[List[Any]]:
    """BFS that reconstructs the shortest path start -> goal via parent pointers.

    Guarantees the shortest path in terms of the number of edges.
    """
    if start == goal:
        return [start]

    visited: Set[Any] = {start}
    parent: Dict[Any, Optional[Any]] = {start: None}
    queue: deque = deque([start])

    while queue:
        node = queue.popleft()
        for neighbor in graph.adj.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = node
                if neighbor == goal:
                    path = [goal]
                    while parent[path[-1]] is not None:
                        path.append(parent[path[-1]])
                    return path[::-1]
                    
                queue.append(neighbor)

    return None  # goal unreachable from start


if __name__ == "__main__":
    # Create the sample graph:
    #       0
    #      / \
    #     1   2
    #    / \   \
    #   3   4   5
    #            \
    #             6
    graph = Graph()
    for u, v in [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (5, 6)]:
        graph.add_edge(u, v)

    print("BFS order starting from 0:", bfs(graph, 0))
    print("BFS shortest path 0 -> 6:", bfs_shortest_path(graph, 0, 6))
    print("BFS shortest path 3 -> 6:", bfs_shortest_path(graph, 3, 6))
    print("BFS shortest path 0 -> 9 (unreachable):", bfs_shortest_path(graph, 0, 9))
