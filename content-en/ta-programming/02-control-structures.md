---
title_en: Control Structures
---

## What is it?
- Normally code runs **from top to bottom, one line at a time**. A **Control Structure** **changes** this order.
- Daily example: "**If** it is raining, **then** take an umbrella" = `if`. "Study **until** the bell rings" = `while`.
- Three basic types (any program can be built from these 3 — **Structured Programming**): **Sequence**, **Selection**, **Iteration**.

## Rules
### 1. Selection

```c
if (marks >= 48)        printf("Pass");
else if (marks >= 40)   printf("Close");
else                    printf("Fail");
```

- **switch:** many options based on one value. **If you forget `break`, the cases below also run = Fall-through.**
  - In C / Java, `switch` takes **int, char, enum** (String from Java 7+); **not float**. All cases must be unique and **constant**.
- **Ternary:** `max = (a > b) ? a : b;`

### 2. Loops (Iteration)

| | **for** | **while** | **do-while** |
|---|---|---|---|
| When is the condition checked | At the start | At the start | **At the end** |
| Control | **Entry-controlled** | **Entry-controlled** | **Exit-controlled** |
| Runs at least | 0 times | 0 times | **1 time** |
| When to use | Count is known | Count is not known | Menu — must be shown at least once |

```c
for (int i = 0; i < 5; i++)  printf("%d ", i);  // 0 1 2 3 4
int j = 10;
do { printf("%d ", j); } while (j < 5);  // 10 (once)
```

### 3. Jump

| Word | What it does |
|---|---|
| **break** | Leaves the loop / switch **completely** |
| **continue** | Skips this round, goes to the **next round** |
| **return** | Leaves the function |
| goto | Direct jump — avoid it (spaghetti code) |

- In a nested loop, `break` leaves only the **inner** loop.

### 4. Counting a nested loop

```c
for (int i = 1; i <= n; i++)
    for (int j = 1; j <= i; j++)
        printf("*");
```
- Number of `*` = 1 + 2 + … + n = **n(n + 1) / 2** → O(n²).

### 5. Short-circuit (important)
- `A && B` → if A is **false**, **B never runs**. `A || B` → if A is **true**, B never runs.
- So `if (p != NULL && p->x > 0)` is safe.

## Tricks
- **"do-while = do first, ask later"** → at least 1 time.
- Loop count: `for (i = a; i < b; i += c)` → **⌈(b − a) / c⌉** times. With `<=` it is ⌊(b − a) / c⌋ + 1.
- `for (;;)` and `while (1)` = **Infinite loop**.
- The `if (x = 5)` mistake: this is an **assignment** → always true (in C). Comparison is `==`.
- A stray `;` after `for` → the loop body is **empty**, and the line below runs only once.

## Examples
**Example 1:** How many times will `for (i = 0; i < 10; i += 3)` run?
- i = 0, 3, 6, 9 → **4 times** (⌈10/3⌉ = 4)

**Example 2 (Fall-through):**
```c
int d = 2;
switch (d) {
  case 1: printf("A");
  case 2: printf("B");
  case 3: printf("C"); break;
  default: printf("D");
}
```
- Starts at case 2 and goes on until break → **BC**

**Example 3 (continue):** `for (i = 1; i <= 5; i++) { if (i == 3) continue; printf("%d", i); }` → **1245**

**Example 4:** `int i = 5; while (i-- > 0) printf("%d", i);` → decreases after comparing → **43210**

**Example 5:** `x = 5; while (x < 5) { x++; }` and `do { x++; } while (x < 5);` — final x? → while: **5**, do-while: **6**
