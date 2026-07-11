# Search and Game Theory Algorithms Guide

This document explains the internal mechanisms and graphical representations of Depth-First Search (DFS), Breadth-First Search (BFS), Minimax, and Alpha-Beta Pruning.

---

## 1. Depth-First Search (DFS)
DFS prioritizes exploring deep down a branch before backtracking to explore alternative branches.

### Internal Mechanics (LIFO Stack)
* **Data Structure:** Uses a **Stack** (implicitly via recursion or explicitly via `list.pop()`).
* **Complexity:**
  * **Time Complexity:** $O(V + E)$ where $V$ is the number of vertices and $E$ is the number of edges.
  * **Space Complexity:** $O(V)$ in the worst case (for the recursion stack or explicit stack).
* **Stack Operation:**
  1. Push the start node to the stack.
  2. While the stack is not empty:
     * Pop a node.
     * If the node has not been visited, mark it as visited.
     * Push all its unvisited neighbors onto the stack.

### Graphical Representation
For a tree-like graph structure:

```mermaid
graph TD
    1((1: Start)) -- Step 1 --> 2((2: Visited))
    1 -- Step 4 --> 3((3: Visited))
    2 -- Step 2 --> 4((4: Visited))
    2 -- Step 3 --> 5((5: Visited))
    3 -- Step 5 --> 6((6: Visited))

    style 1 fill:#85e3ff,stroke:#007acc,stroke-width:3px
    style 2 fill:#c1fba4,stroke:#4caf50,stroke-width:2px
    style 4 fill:#ffc4d6,stroke:#ff5480,stroke-width:2px
    style 5 fill:#ffc4d6,stroke:#ff5480,stroke-width:2px
    style 3 fill:#c1fba4,stroke:#4caf50,stroke-width:2px
    style 6 fill:#ffc4d6,stroke:#ff5480,stroke-width:2px
```

* **Traversal Order:** `1 ➔ 2 ➔ 4 ➔ 5 ➔ 3 ➔ 6`
* **Path Reconstruction:** Using a parent mapping of visited nodes, paths can be backtracked (e.g., to reach `5`, the parent of `5` is `2`, and the parent of `2` is `1`, yielding path `[1, 2, 5]`).

---

## 2. Breadth-First Search (BFS)
BFS explores level-by-level, finding the shortest path (fewest edges) in an unweighted graph.

### Internal Mechanics (FIFO Queue)
* **Data Structure:** Uses a **Queue** (`collections.deque` in Python for optimal $O(1)$ popleft operations).
* **Complexity:**
  * **Time Complexity:** $O(V + E)$
  * **Space Complexity:** $O(V)$ (to store visited set and queue nodes).
* **Queue Operation:**
  1. Enqueue the start node and mark it as visited.
  2. While the queue is not empty:
     * Dequeue a node.
     * For each unvisited neighbor, mark it as visited and enqueue it.

### Graphical Representation
Visualizing level-order traversal:

```mermaid
graph TD
    0((0)) --- 1((1))
    0 --- 2((2))
    1 --- 3((3))
    1 --- 4((4))
    2 --- 5((5))
    5 --- 6((6))

    subgraph Level 0
    0
    end
    subgraph Level 1
    1; 2
    end
    subgraph Level 2
    3; 4; 5
    end
    subgraph Level 3
    6
    end

    style 0 fill:#85e3ff,stroke:#007acc,stroke-width:3px
    style 1 fill:#ffd6a5,stroke:#ff9233,stroke-width:2px
    style 2 fill:#ffd6a5,stroke:#ff9233,stroke-width:2px
    style 3 fill:#c1fba4,stroke:#4caf50,stroke-width:2px
    style 4 fill:#c1fba4,stroke:#4caf50,stroke-width:2px
    style 5 fill:#c1fba4,stroke:#4caf50,stroke-width:2px
    style 6 fill:#ffc6ff,stroke:#c77dff,stroke-width:2px
```

* **Traversal Order:** Level 0 (`0`) ➔ Level 1 (`1, 2`) ➔ Level 2 (`3, 4, 5`) ➔ Level 3 (`6`).
* **Shortest Path:** BFS guarantees that the first time a goal node is encountered, the path back to the start is the shortest.

---

## 3. Minimax Decision Rule
Minimax is a decision-making algorithm for turn-based, two-player zero-sum games (like Tic-Tac-Toe).

### Internal Mechanics
* **Maximizer:** Tries to get the highest possible score.
* **Minimizer:** Tries to force the lowest possible score.
* **Evaluation Score:** Terminal states are evaluated. In Tic-Tac-Toe, a depth discount is applied:
  * Win for Maximizer: `10 - depth` (rewards faster wins).
  * Loss for Maximizer: `depth - 10` (delays defeat).
  * Draw: `0`.
* **Complexity:**
  * **Time Complexity:** $O(b^d)$ where $b$ is the branching factor and $d$ is the max search depth.
  * **Space Complexity:** $O(d)$ (call stack depth).

---

## 4. Minimax with Alpha-Beta Pruning
An optimization of Minimax that avoids evaluating branches that cannot possibly influence the final decision.

### Internal Mechanics
* **Alpha ($\alpha$):** The best (highest) value that the Maximizer can guarantee so far.
* **Beta ($\beta$):** The best (lowest) value that the Minimizer can guarantee so far.
* **Pruning Condition:** If at any point during search $\beta \le \alpha$, the remaining child nodes of the current branch are pruned (ignored).

### Graphical Example of Pruning
```mermaid
graph TD
    A["MAX Node (Choose Max)"] --> B1["MIN Node B1"]
    A --> B2["MIN Node B2"]
    
    B1 --> C1["State 1: Val = 5"]
    B1 --> C2["State 2: Val = 3"]
    
    B2 --> C3["State 3: Val = 1"]
    B2 --> C4["State 4 (PRUNED)"]

    style A fill:#c1fba4,stroke:#4caf50,stroke-width:3px
    style B1 fill:#ffd6a5,stroke:#ff9233,stroke-width:2px
    style B2 fill:#ffd6a5,stroke:#ff9233,stroke-width:2px
    style C4 fill:#ffc4d6,stroke:#ff5480,stroke-width:2px,stroke-dasharray: 5 5
```

1. **Evaluate B1:**
   * C1 returns `5`. B1 (minimizer) sets $\beta = 5$.
   * C2 returns `3`. B1 sets $\beta = 3$.
   * B1 returns `3` to A.
2. **At A (MAX Node):**
   * A sets $\alpha = 3$ (MAX is guaranteed at least `3`).
3. **Evaluate B2:**
   * C3 returns `1`. B2 (minimizer) sets $\beta = 1$.
   * Since $\beta \le \alpha$ ($1 \le 3$), we prune C4 because B2 can never result in a score better than `1` (which is worse than the `3` MAX is already guaranteed).
