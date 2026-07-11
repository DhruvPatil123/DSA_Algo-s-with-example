"""Depth-First Search (DFS) Algorithm.

Implements DFS on a graph represented using an adjacency list model (Graph).
Two variants are provided:
  - dfs_recursive: classic recursive traversal
  - dfs_iterative: stack-based traversal (avoids recursion-limit issues)

Both return the order in which nodes are first visited and a parent map
useful for path reconstruction.
"""

from collections import defaultdict
from typing import Any, Dict, List, Optional, Set, Tuple


class Graph:
    """Adjacency-list graph. add_edge is O(1); works directed or undirected."""

    def __init__(self) -> None:
        self.adj: Dict[Any, List[Any]] = defaultdict(list)

    def add_edge(self, u: Any, v: Any, bidirectional: bool = True) -> None:
        self.adj[u].append(v)
        if bidirectional:
            self.adj[v].append(u)


def dfs_recursive(graph: Graph, start: Any) -> Tuple[List[Any], Dict[Any, Any]]:
    """Traverse `graph` from `start` using recursive DFS.

    Args:
        graph: Graph instance representing the adjacency list.
        start: the node to begin traversal from.

    Returns:
        (visited_order, parent) where:
            visited_order is the list of nodes in the order they were first visited.
            parent maps each visited node (except `start`) to the node from which
            it was first reached — useful for rebuilding a path.
    """
    visited: Set[Any] = set()
    parent: Dict[Any, Any] = {}
    order: List[Any] = []

    def visit(node: Any) -> None:
        visited.add(node)
        order.append(node)
        for neighbor in graph.adj.get(node, []):
            if neighbor not in visited:
                parent[neighbor] = node
                visit(neighbor)

    visit(start)
    return order, parent


def dfs_iterative(graph: Graph, start: Any) -> Tuple[List[Any], Dict[Any, Any]]:
    """Traverse `graph` from `start` using an explicit stack.

    Behaves like the recursive version for `visited_order`, but avoids
    Python's recursion limit and the risk of a stack overflow on deep graphs.

    Returns:
        (visited_order, parent) — see `dfs_recursive`.
    """
    visited: Set[Any] = set()
    parent: Dict[Any, Any] = {}
    order: List[Any] = []
    stack: List[Any] = [start]

    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        # Push neighbors in reverse so the leftmost is processed first,
        # matching the recursive version's visit order.
        for neighbor in reversed(graph.adj.get(node, [])):
            if neighbor not in visited:
                parent.setdefault(neighbor, node)
                stack.append(neighbor)

    return order, parent


def reconstruct_path(parent: Dict[Any, Any], start: Any, target: Any) -> Optional[List[Any]]:
    """Rebuild the path from `start` to `target` using a `parent` map.

    Returns the list of nodes along the path, or None if `target` is
    unreachable from `start`.
    """
    if start == target:
        return [start]
    if target not in parent:
        return None

    path = [target]
    while path[-1] != start:
        path.append(parent[path[-1]])
    path.reverse()
    return path


if __name__ == "__main__":
    # Example graph:
    #       1
    #      / \
    #     2   3
    #    / \   \
    #   4   5   6
    graph = Graph()
    graph.add_edge(1, 2, bidirectional=False)
    graph.add_edge(1, 3, bidirectional=False)
    graph.add_edge(2, 4, bidirectional=False)
    graph.add_edge(2, 5, bidirectional=False)
    graph.add_edge(3, 6, bidirectional=False)

    for label, dfs in (("recursive", dfs_recursive), ("iterative", dfs_iterative)):
        order, parent = dfs(graph, 1)
        print(f"{label} DFS order from 1: {order}")
        print(f"{label} parent map: {parent}")
        print(f"{label} path 1 -> 5: {reconstruct_path(parent, 1, 5)}")
        print(f"{label} path 1 -> 6: {reconstruct_path(parent, 1, 6)}")
        print()
