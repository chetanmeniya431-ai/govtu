---
title_en: Binary Heaps and Graphs
---

## What is it?
- **Heap** = a **Complete binary tree** in which **the largest (or smallest) is always on top**. Like a hospital emergency ward — the most serious patient first.
- **Graph** = **points (Vertex)** and **connections (Edge)** — cities and roads, Facebook friends, a network.
- Tree = a graph with **no Cycle**.

## Rules
### 1. Binary Heap
- **Max-heap:** parent ≥ children (**largest** on top) · **Min-heap:** parent ≤ children.
- **In an Array** (index from 0): parent `(i − 1) / 2` · left `2i + 1` · right `2i + 2`. (From 1: `i/2`, `2i`, `2i + 1`.)

| Operation | Time |
|---|---|
| **See** the largest / smallest | **O(1)** |
| Insert (put at the end and **move up — Heapify up**) | O(log n) |
| **Remove** the top (put the last on top and **move it down**) | O(log n) |
| **Build a whole heap (Build heap)** | **O(n)** |
| **Heap sort** | O(n log n), space O(1) |

- Uses: **Priority Queue**, CPU scheduling, Dijkstra, Top-K.
- **The smallest in a Max-heap** is always in a **leaf**.

### 2. Graph terms

| Term | Meaning |
|---|---|
| **Directed / Undirected** | With direction (Twitter follow) / without (Facebook friend) |
| **Weighted** | A value on the edge (km, cost) |
| **Degree** | Edges of one vertex; in directed, **In-degree / Out-degree** |
| **Cycle** | You can return to the same place · **DAG** = Directed Acyclic Graph |
| **Connected** | There is a path from each to every other |
| **Complete graph** | Every pair is joined → **n(n − 1)/2** edges |

- **Handshaking rule:** sum of all degrees = **2 × Edges**.
- **Spanning tree:** n vertices, **n − 1 edges**, no cycle.

### 3. Ways to store a Graph

| | **Adjacency Matrix** | **Adjacency List** |
|---|---|---|
| Space | O(V²) | **O(V + E)** |
| Check: is there an edge? | **O(1)** | O(degree) |
| When | **Dense** (many edges) | **Sparse** (few edges) |

### 4. BFS vs DFS (important)

| | **BFS** (Breadth First) | **DFS** (Depth First) |
|---|---|---|
| Method | Level by level, neighbours first | Deep along one path, then back |
| Structure | **Queue** | **Stack / Recursion** |
| Uses | **Shortest path (without weights)**, friends of friends | Finding a cycle, Topological sort, mazes |
| Time | O(V + E) | O(V + E) |

### 5. Main Algorithms

| Algorithm | What it does |
|---|---|
| **Dijkstra** | **Shortest path** from one place — **no negative weights** |
| **Bellman-Ford** | Negative weights allowed; finds a negative cycle; O(VE) |
| **Floyd-Warshall** | Between **all pairs**; O(V³) |
| **Kruskal** | **MST** — smallest edges first, take those that do not form a cycle (Union-Find) |
| **Prim** | MST — grow from one vertex |
| **Topological sort** | Order in a DAG — courses, build order |

- **MST (Minimum Spanning Tree)** = joining all at the lowest cost — network cables.

## Tricks
- **B-Q-short, D-S-deep** (BFS-Queue, DFS-Stack).
- **"Dijkstra does not like negatives"** → Bellman-Ford.
- **MST:** Kruskal = picks edges one by one, Prim = grows from a **P**oint.
- Heap ≠ BST: a Heap has no left-right order, only top-bottom.

## Examples
**Example 1:** heap array 50, 30, 40, 10, 20 (from 0). Children of index 1 (30)? → 2×1+1 = 3, 4 → **10, 20**

**Example 2:** 60 is added to a Max-heap (to the 50, 30, 40, 10, 20 above). What is on top? → placed at the end, it climbs up → **60**

**Example 3:** 10 cities, a direct flight between every pair. How many routes? → 10 × 9 / 2 = **45**

**Example 4 (Kruskal):** edges: AB = 4, BC = 8, AC = 5, CD = 3 → take 3, 4, 5 (8 forms a cycle) → cost **12**

**Example 5:** To find "friends of friends (2 levels)" on social media? → **BFS**
