---
title_en: Searching and Sorting Algorithms
---

## What is it?
- **Searching** = finding **where** a value is in a list. **Sorting** = **putting a list in order** (small to large).
- To find "Ramesh" in a phone book, reading each name from the first page = **Linear Search**. Opening it in the middle, asking "is R before or after?" and dropping half each time = **Binary Search**.

## Rules
### 1. Linear vs Binary Search

| | **Linear Search** | **Binary Search** |
|---|---|---|
| Condition | Any list | **Sorted**, and with an index |
| Worst | **O(n)** | **O(log n)** |
| Best | O(1) | O(1) (found right in the middle) |
| Maximum checks in 10 lakh | 10 lakh | **20** |

```python
def binary_search(a, x):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == x: return mid
        if a[mid] < x: lo = mid + 1  # right side
        else:          hi = mid - 1  # left side
    return -1
```
- Maximum checks = **⌊log₂ n⌋ + 1** (7 for 100, 10 for 1000).

### 2. Sorting — learn the whole table by heart

| Sort | Best | Average | Worst | Space | Stable? |
|---|---|---|---|---|---|
| **Bubble** | O(n)* | O(n²) | O(n²) | O(1) | ✔ |
| **Selection** | **O(n²)** | O(n²) | O(n²) | O(1) | ✗ |
| **Insertion** | **O(n)** | O(n²) | O(n²) | O(1) | ✔ |
| **Merge** | O(n log n) | O(n log n) | **O(n log n)** | **O(n)** | ✔ |
| **Quick** | O(n log n) | O(n log n) | **O(n²)** | O(log n) | ✗ |
| **Heap** | O(n log n) | O(n log n) | O(n log n) | O(1) | ✗ |
| Counting | O(n + k) | O(n + k) | O(n + k) | O(k) | ✔ |
| Radix | O(nk) | O(nk) | O(nk) | O(n + k) | ✔ |

\* with the "no swap happened → stop" check.

- **Stable** = equal values keep their original order · **In-place** = extra space O(1) (roughly).
- A **Comparison sort** cannot be faster than O(n log n); Counting/Radix do not compare.

### 3. Each method in one line

| Sort | Method |
|---|---|
| **Bubble** | Compare neighbours and swap; in each pass **the largest goes to the end** |
| **Selection** | Find the **smallest** of the rest and put it in front; fewest swaps (n − 1) |
| **Insertion** | **Insert** each at its right place, like arranging playing cards; best for a nearly sorted list |
| **Merge** | Halve, sort separately, **merge** (Divide & Conquer); Linked List, big files |
| **Quick** | Choose a **Pivot**, small on the left and large on the right (**Partition**); fastest in practice |
| **Heap** | Build a Max-heap and keep removing the top |
| **Shell** | Start with elements far apart, keep reducing the **gap**; at last gap 1 = Insertion |
| **Bucket** | Share into **buckets** by value, sort each bucket, then join |

- **When is Quick sort bad?** An already **sorted** list + pivot first/last → O(n²). Remedy: random pivot.

## Tricks
- **"M-H is always n log n"** (Merge, Heap) · **"Quick is fast, but n² on a bad day"**.
- **Selection is always n²** — even if already sorted.
- After Bubble pass **k** → the last **k** largest are in place.
- To remember Stable: **"MIB + CR"** (Merge, Insertion, Bubble, Counting, Radix).

## Examples
**Example 1 (Binary):** a = [3, 8, 15, 20, 32, 45, 60], find 45. How many checked?
- mid = 3 (20) → right → mid = 5 (45) ✔ → **2 checks**

**Example 2 (Bubble, first pass):** 5, 1, 4, 2, 8
- (5,1)→1,5 · (5,4)→4,5 · (5,2)→2,5 · (5,8) fine → **1, 4, 2, 5, 8**

**Example 3 (Selection, 2 passes):** 64, 25, 12, 22, 11 → pass 1: 11 to the front → 11, 25, 12, 22, 64 → pass 2: 12 → **11, 12, 25, 22, 64**

**Example 4:** Maximum Binary Search checks in 1024 sorted numbers? → log₂ 1024 = 10 → 10 + 1 = **11**

**Example 5:** Which one for a nearly sorted list? → **Insertion Sort** (close to O(n))
