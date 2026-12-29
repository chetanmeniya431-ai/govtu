---
title_en: Recursion
---

## What is it?
- **Recursion** = a function calls **itself** again, each time with a **smaller** problem.
- Example: you are standing in a line, "What is my number?" → ask the person ahead → they ask the one ahead of them … → the first says "I am 1" → the answer comes back, each one adding +1.
- **Base case (stopping condition)** = the first person's "I am 1". **Recursive case** = asking the person ahead.

## Rules
### 1. Two parts are compulsory

```c
int fact(int n) {
    if (n <= 1) return 1;  // Base case
    return n * fact(n - 1);  // Recursive case — n gets smaller each time
}
```
- **No Base case**, or n not getting smaller → endless calls → **Stack Overflow**.
- Each call takes a new slot in the **Call stack** (**Stack frame / Activation record**: parameters, local variables, return address) → space **O(depth)**.

**Journey of fact(3):** fact(3) → 3 × fact(2) → 2 × fact(1) → 1 → back: 2 → **6**

### 2. Famous recursions

| Problem | Formula | Calls / Time |
|---|---|---|
| Factorial | n × f(n−1) | O(n) |
| **Fibonacci** | f(n−1) + f(n−2) | **O(2ⁿ)** (if written directly) |
| **Tower of Hanoi** | 2 T(n−1) + 1 | **2ⁿ − 1** moves |
| GCD (Euclid) | gcd(b, a % b) | O(log n) |
| Binary Search | In one half | O(log n) |
| Power xⁿ (fast) | (x^(n/2))² | O(log n) |

### 3. Types
- **Direct** (calls itself) · **Indirect** (A → B → A) · **Linear** (one call) · **Tree / Binary** (two calls, Fibonacci) · **Tail recursion** (the call is the **last** job; the compiler can turn it into a loop).

### 4. Recursion vs Iteration

| | Recursion | Iteration (loop) |
|---|---|---|
| Code | Short, clear | Long |
| Memory | **More** (stack) | Less |
| Speed | A little slow | Fast |
| Good for | Tree, Graph, Divide & Conquer | Simple calculation |

- Every recursion can be turned into a loop by using a **stack**.

## Tricks
- Output questions: **is print before or after the call?** Before → printed while going in (3 2 1). After → printed while coming back (1 2 3).
- **Hanoi:** 3 discs → 7, 4 → 15, 5 → 31, 10 → 1023 (2ⁿ − 1).
- Which one is the Base case? → "The smallest problem whose answer is known directly".

## Examples
**Example 1:**
```c
void p(int n) { if (n == 0) return; printf("%d ", n); p(n - 1); printf("%d ", n); }
p(3);
```
- Going in 3 2 1, coming back 1 2 3 → **3 2 1 1 2 3**

**Example 2:** `int f(int n) { if (n < 10) return n; return n % 10 + f(n / 10); }` → f(2468)?
- Sum of digits: 8 + 6 + 4 + 2 = **20**

**Example 3:** `f(n) = f(n−1) + f(n−2)`, f(0) = 0, f(1) = 1 → f(7)?
- 0, 1, 1, 2, 3, 5, 8, 13 → **13**

**Example 4:** Minimum moves for a Tower of Hanoi with 6 discs? → 2⁶ − 1 = **63**
