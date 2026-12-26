---
title_gu: હીપ અને ગ્રાફ (Heap & Graph)
title_en: Binary Heaps and Graphs
section: ta-programming
order: 11
marks_weight: 4
---

## આ શું છે?
- **Heap (હીપ)** = એવું **Complete binary tree** જેમાં **સૌથી મોટું (કે સૌથી નાનું) હંમેશા ઉપર**. હોસ્પિટલનો ઇમરજન્સી વોર્ડ — સૌથી ગંભીર પહેલો.
- **Graph (ગ્રાફ)** = **બિંદુ (Vertex)** અને **જોડાણ (Edge)** — શહેર અને રસ્તા, ફેસબુક મિત્રો, નેટવર્ક.
- Tree = એવો graph જેમાં **ચક્ર (Cycle) નથી**.

## નિયમ
### 1. Binary Heap
- **Max-heap:** parent ≥ બાળક (ઉપર **સૌથી મોટું**) · **Min-heap:** parent ≤ બાળક.
- **Array માં** (0 થી index): parent `(i − 1) / 2` · ડાબું `2i + 1` · જમણું `2i + 2`. (1 થી: `i/2`, `2i`, `2i + 1`.)

| ક્રિયા | સમય |
|---|---|
| સૌથી મોટું / નાનું **જોવું** | **O(1)** |
| ઉમેરવું (અંતે મૂકી **ઉપર ચડાવો — Heapify up**) | O(log n) |
| ઉપરનું **કાઢવું** (છેલ્લું ઉપર મૂકી **નીચે ઉતારો**) | O(log n) |
| આખું heap **બનાવવું (Build heap)** | **O(n)** |
| **Heap sort** | O(n log n), જગ્યા O(1) |

- ઉપયોગ: **Priority Queue**, CPU scheduling, Dijkstra, Top-K.
- **Max-heap માં સૌથી નાનું** હંમેશા **leaf** માં.

### 2. Graph ના શબ્દો

| શબ્દ | અર્થ |
|---|---|
| **Directed / Undirected** | દિશાવાળું (Twitter follow) / વગરનું (Facebook friend) |
| **Weighted** | edge પર કિંમત (km, ખર્ચ) |
| **Degree** | એક vertex ની edge; directed માં **In-degree / Out-degree** |
| **Cycle** | ફરી એ જ જગ્યાએ પહોંચાય · **DAG** = Directed Acyclic Graph |
| **Connected** | દરેકથી દરેકમાં રસ્તો |
| **Complete graph** | દરેક જોડી જોડાયેલી → **n(n − 1)/2** edge |

- **Handshaking નિયમ:** બધાની degree નો સરવાળો = **2 × Edge**.
- **Spanning tree:** n vertex, **n − 1 edge**, ચક્ર નહીં.

### 3. Graph સાચવવાની રીત

| | **Adjacency Matrix** | **Adjacency List** |
|---|---|---|
| જગ્યા | O(V²) | **O(V + E)** |
| edge છે? તપાસ | **O(1)** | O(degree) |
| ક્યારે | **Dense** (ઘણી edge) | **Sparse** (ઓછી edge) |

### 4. BFS vs DFS (ખાસ)

| | **BFS** (Breadth First) | **DFS** (Depth First) |
|---|---|---|
| રીત | સ્તર-સ્તર, પડોશી પહેલાં | એક રસ્તે ઊંડે, પછી પાછા |
| રચના | **Queue** | **Stack / Recursion** |
| ઉપયોગ | **ટૂંકો રસ્તો (weight વગર)**, મિત્રોના મિત્રો | ચક્ર શોધવું, Topological sort, ભુલભુલામણી |
| સમય | O(V + E) | O(V + E) |

### 5. મુખ્ય Algorithm

| Algorithm | કામ |
|---|---|
| **Dijkstra** | એક જગ્યાથી ટૂંકો રસ્તો (**Shortest path**) — **ઋણ weight નહીં** |
| **Bellman-Ford** | ઋણ weight પણ ચાલે; ઋણ ચક્ર શોધે; O(VE) |
| **Floyd-Warshall** | **બધી જોડી** વચ્ચે; O(V³) |
| **Kruskal** | **MST** — નાની edge પહેલાં, ચક્ર ન બને તે લો (Union-Find) |
| **Prim** | MST — એક vertex થી વધતા જાઓ |
| **Topological sort** | DAG માં ક્રમ — કોર્સ, build order |

- **MST (Minimum Spanning Tree)** = બધાને ઓછામાં ઓછા ખર્ચે જોડવા — નેટવર્ક કેબલ.

## ટ્રિક
- **B-Q-શોર્ટ, D-S-ઊંડું** (BFS-Queue, DFS-Stack).
- **"Dijkstra ને નેગેટિવ ન ગમે"** → Bellman-Ford.
- **MST:** Kruskal = **K**aapi (edge પસંદ), Prim = **P**oint થી.
- Heap ≠ BST: Heap માં ડાબે-જમણે ક્રમ નથી, ફક્ત ઉપર-નીચે.

## ઉદાહરણ
**ઉદાહરણ 1:** heap array 50, 30, 40, 10, 20 (0 થી). index 1 (30) નાં બાળક? → 2×1+1 = 3, 4 → **10, 20**

**ઉદાહરણ 2:** Max-heap માં 60 ઉમેર્યું (ઉપરના 50, 30, 40, 10, 20 માં). ઉપર શું? → છેડે મૂકી ઉપર ચડે → **60**

**ઉદાહરણ 3:** 10 શહેર, દરેક જોડી વચ્ચે સીધી ફ્લાઇટ. કેટલા રૂટ? → 10 × 9 / 2 = **45**

**ઉદાહરણ 4 (Kruskal):** edge: AB = 4, BC = 8, AC = 5, CD = 3 → 3, 4, 5 લો (8 ચક્ર બનાવે) → ખર્ચ **12**

**ઉદાહરણ 5:** સોશિયલ મીડિયામાં "મિત્રના મિત્ર (2 સ્તર)" શોધવા? → **BFS**
