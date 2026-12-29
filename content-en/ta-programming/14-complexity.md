---
title_en: Time and Space Complexity (Big-O)
---

## What is it?
- **Time Complexity** = **how much the work grows** when data grows (number of steps, not seconds). **Space Complexity** = how much **extra memory** is needed.
- 10 minutes for 10 rotis → 100 minutes for 100 rotis = **O(n)**. Halving a phone book each time = **O(log n)**. Every guest shakes hands with every other = **O(n²)**.
- **Big-O** = the Upper bound of the **worst** case.

## Rules
### 1. Three symbols

| Symbol | Meaning |
|---|---|
| **O (Big-O)** | Upper bound — "not slower than this" |
| **Ω (Omega)** | Lower bound — "not faster than this" |
| **Θ (Theta)** | Both the same — **exact** growth |

- **Best / Average / Worst case** = the best / average / worst **situation**. Linear search: 1 / about n÷2 / **n** comparisons. If the case is not stated → take the **Worst case**.

### 2. Order of speed (learn by heart)
**O(1) < O(log n) < O(√n) < O(n) < O(n log n) < O(n²) < O(n³) < O(2ⁿ) < O(n!)**

| n = 1,000 | Steps |
|---|---|
| O(1) | 1 |
| O(log n) | 10 |
| O(n) | 1,000 |
| O(n log n) | 10,000 |
| O(n²) | 10,00,000 |

### 3. Rules for counting
1. **Drop constants:** 5n + 100 → O(n)
2. **Keep only the largest term:** n² + 3n + 5 → O(n²)
3. Code **one after another** → **add** → the larger one · **one inside another (Nested)** → **multiply**
4. If the variable is **doubled or halved** → **O(log n)**
5. Two different inputs → O(n + m), O(n × m)

```c
for (i = 0; i < n; i++)  // n times
    for (j = 1; j < n; j = j * 2)  // log n times
        x++;  // → O(n log n)
```

### 4. Recursion — Master Theorem
T(n) = **a** T(n/**b**) + O(nᵈ):

| Compare | Result |
|---|---|
| a < bᵈ | O(nᵈ) |
| a = bᵈ | O(nᵈ log n) |
| a > bᵈ | O(n^(log_b a)) |

- Merge sort: 2T(n/2) + O(n) → a = 2, bᵈ = 2 → **O(n log n)** · Binary Search: T(n/2) + O(1) → **O(log n)**

### 5. Summary of Data structures

| Structure | Read | Search | Insert | Delete |
|---|---|---|---|---|
| Array | **O(1)** | O(n) | O(n) | O(n) |
| Linked List | O(n) | O(n) | **O(1)** | **O(1)** |
| Stack / Queue | O(n) | O(n) | O(1) | O(1) |
| **Hash table** | — | **O(1)** | O(1) | O(1) |
| BST (balanced) | O(log n) | O(log n) | O(log n) | O(log n) |

- **Amortized** = O(1) most of the time, sometimes costly; O(1) on average (Dynamic array).
- **Space:** the depth of recursion also counts. **Time-Space trade-off:** using memory to save time (Hashing, DP).

## Tricks
- Loops: `i++` → n · `i *= 2` or `i /= 2` → log n · two nested → n² · nested but `j <= i` → n²/2 → O(n²).
- `for (i = 1; i*i <= n; i++)` → **O(√n)**.
- **2¹⁰ ≈ 1000, 2²⁰ ≈ 10 lakh, 2³⁰ ≈ 100 crore** → log₂ at once.
- If the question asks for the "Best case" → look at the case, not at O (Insertion → O(n)).

## Examples
**Example 1:** `for (i = n; i > 0; i = i / 3) x++;` → becomes one third each time → **O(log n)**

**Example 2:**
```c
for (i = 0; i < n; i++) a++;
for (i = 0; i < n; i++)
    for (j = 0; j < n; j++) b++;
```
- n + n² → **O(n²)**

**Example 3:** T(n) = 4T(n/2) + n → a = 4, bᵈ = 2¹ = 2 → 4 > 2 → log₂ 4 = 2 → **O(n²)**

**Example 4:** Algorithm A = 100n, B = n². Which is faster at n = 50? → A 5000, B 2500 → **B** (Big-O is for large n; after n > 100, A)
