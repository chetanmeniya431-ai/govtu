---
title_en: Basic Dynamic Programming (Concept)
---

## What is it?
- **Dynamic Programming (DP)** = break a big problem into **small problems**, solve each small one **once** and **remember** it — no need to solve it again.
- 1 + 1 + 1 + 1 = 4. Now "+1"? → 5. You did not count from the start — **you remembered the old answer**. This is DP.
- Named by: **Richard Bellman, in the 1950s**.

## Rules
### 1. When does DP apply? — two conditions
1. **Overlapping subproblems:** the same small problem comes **again and again** (f(3) many times in Fibonacci).
2. **Optimal substructure:** the best answer of the big one is made from the best answers of the small ones.

### 2. Two ways

| | **Memoization (Top-down)** | **Tabulation (Bottom-up)** |
|---|---|---|
| Starts from | The big problem, recursion | The small one, loop |
| Where it stores | When needed (map / array) | Fills the whole **table** |
| Stack | Used (overflow possible) | No |
| Good when | Not all small problems are needed | All are needed |

```python
# Memoization
from functools import lru_cache
@lru_cache(None)
def fib(n): return n if n < 2 else fib(n-1) + fib(n-2)

# Tabulation
def fib2(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a
```
- Plain recursion: **O(2ⁿ)** → DP: **O(n)**. The fib2 above: space O(1).

### 3. Famous DP problems (know the names)

| Problem | What | Time |
|---|---|---|
| **0/1 Knapsack** | Maximum value in a bag, whole items only | O(nW) |
| **LCS** (Longest Common Subsequence) | Longest common order in two words (`diff`, DNA) | O(mn) |
| **LIS** | Longest increasing order | O(n log n) / O(n²) |
| **Coin change** | Fewest coins | O(n × amount) |
| **Edit distance** | Fewest changes to turn one word into another (spell check) | O(mn) |
| Matrix chain | Best order of multiplication | O(n³) |
| Floyd-Warshall | All shortest paths | O(V³) |

### 4. Difference between the three methods

| | **Divide & Conquer** | **Greedy** | **DP** |
|---|---|---|---|
| Small problems | **Independent** | Only one path | **Come again and again (Overlapping)** |
| Decision | — | What looks **best now** | Checks all options, takes the best |
| Answer | Correct | **Not** always the best | **Best (Optimal)** |
| Examples | Merge / Quick sort, Binary Search | Kruskal, Prim, Dijkstra, **Fractional** knapsack, Huffman | **0/1** knapsack, LCS |

- **Backtracking** = try one path; if it fails, **go back** and try another: **N-Queens**, Sudoku, Maze.
- **Branch and Bound** = backtracking + a limit that cuts useless branches · **Brute force** = check everything.

## Tricks
- "**minimum / maximum / how many ways**" in the question + repeating small problems → **DP**.
- **Fractional knapsack → Greedy; 0/1 knapsack → DP.** (If a fraction can be taken, greedy works.)
- **"Memo = a memory note (from the top), Table = a table (from the bottom)."**

## Examples
**Example 1 (Stairs):** You can climb 1 or 2 steps. In how many ways can you climb 5 stairs?
- f(1) = 1, f(2) = 2, f(3) = 3, f(4) = 5, f(5) = **8** (like Fibonacci)

**Example 2 (Coin):** Coins of Rs 1, 3, 4. Fewest coins for ₹6?
- Greedy: 4 + 1 + 1 = 3 ✗ · DP: 3 + 3 = **2** ✔ (Greedy is not always the best)

**Example 3 (LCS):** Length of the LCS of "ABCBDAB" and "BDCABA"? → **4** (e.g. BCBA)

**Example 4:** Is Merge sort DP? → **No** — its small problems are independent → Divide & Conquer.
