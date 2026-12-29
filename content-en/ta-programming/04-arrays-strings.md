---
title_en: Arrays and Strings
---

## What is it?
- **Array** = an **ordered row** of values of the same type, placed **next to each other (Contiguous)** in memory. Like a row of lockers — each one's number = **index**.
- In most languages the index starts **from 0**: `a[0]` is the first, `a[n-1]` the last.
- **String** = a row of characters: `"GUJ"`. In C it ends with **`'\0'` (null character)**.

## Rules
### 1. Address calculation
- **1-D:** `addr(a[i]) = Base + i × size`
- **2-D (m rows × n columns), index from 0:**
  - **Row-major** (C, Java, Python): `Base + (i × n + j) × size`
  - **Column-major** (Fortran, MATLAB): `Base + (j × m + i) × size`

### 2. Speed of operations

| Operation | Array | Why |
|---|---|---|
| **Read the i-th element (Access)** | **O(1)** | The address is calculated directly |
| Search (unsorted) | O(n) | Look at each one |
| Search (sorted) | O(log n) | Binary Search |
| **Insert / delete in the middle** | **O(n)** | The rest must be shifted |
| Add at the end (Dynamic array) | O(1) amortized | Doubles its size when full |

- **Static array:** fixed size · **Dynamic array:** size grows (Java `ArrayList`, Python `list`, C++ `vector`).
- **Jagged array:** each row has a different length.

### 3. String functions in C (`string.h`)

| Function | What it does |
|---|---|
| `strlen(s)` | Length — **`\0` is not counted** |
| `strcpy(d, s)` | Copy |
| `strcat(d, s)` | Join |
| `strcmp(a, b)` | Equal → **0**; a < b → negative; a > b → positive |
| `strstr(a, b)` | Find b in a |

- `char s[] = "GUJ";` → `sizeof(s) = 4` (with `\0`), `strlen(s) = 3`.
- `gets()` is **unsafe** (Buffer overflow) → use `fgets()`.

### 4. Immutable vs Mutable String
- **String in Java, Python, C# = Immutable** (it does not change, a new one is made). For repeated joining → **StringBuilder / StringBuffer** (Java), `join()` (Python).
- **StringBuffer = thread-safe (slow)**, **StringBuilder = not thread-safe (fast)**.
- Java: `==` compares the **address**, `.equals()` compares the **text**.

### 5. ASCII
- `'0' = 48`, `'A' = 65`, `'a' = 97` → the gap between capital and small letters is **32**. **Unicode (UTF-8)** covers all languages including Gujarati; a UTF-8 character is 1–4 byte; a Gujarati character is **3 byte**.

### 6. Pointer and Array (C)
**Pointer** = a variable that holds the **address** of another variable. Like a slip of paper with a house number on it.

| Written as | Meaning |
|---|---|
| `&x` | The **address** of x |
| `*p` | The **value** at the address held in p |
| `int *p = a;` | p = `&a[0]` (array name = address of the first element) |
| `*(p + i)` | `a[i]` |
| `*p + 1` | `a[0] + 1` (no brackets, so 1 is added to the value) |

- `p + 1` = the address moves ahead by **one element, not 1** (4 byte for int).
- **NULL pointer** = points nowhere · **Dangling pointer** = points to memory that has been freed (free).

### 7. Python's 4 collections, lambda; struct and union in C
| Python | Written as | Ordered | Changeable? | Special |
|---|---|---|---|---|
| **list** | `[1, 2]` | ✔ | ✔ | Repeats (duplicate) allowed |
| **tuple** | `(1, 2)` | ✔ | **✗** | Fixed data (date, location) |
| **set** | `{1, 2}` | ✗ | ✔ | **No duplicate** |
| **dict** | `{"a": 1}` | ✔ (3.7+) | ✔ | key → value |

- **lambda** = a one-line function without a name: `f = lambda x: x * x` → `f(4)` = 16.
- **C: struct** = each member has its **own** space (size ≥ sum of all) · **union** = all share the **same** space (size ≈ the largest member; only one value is valid at a time).

## Tricks
- n-th element → index **n − 1**. `a[n]` = **Out of bounds** (C gives no warning!).
- **Reverse:** swap from both ends, **n/2** times.
- **Palindrome** (same forwards and backwards): `s == s[::-1]` (Python).
- In a 2-D address: **"completed rows × number of columns"** (Row-major).

## Examples
**Example 1:** `int a[100]`, Base 2000, int = 4 byte. Address of `a[25]`?
- 2000 + 25 × 4 = **2100**

**Example 2 (Row-major):** `A[5][8]`, Base 1000, 4 byte each. `A[2][3]`?
- 1000 + (2 × 8 + 3) × 4 = 1000 + 76 = **1076** · Column-major: 1000 + (3 × 5 + 2) × 4 = **1068**

**Example 3 (Python):** `s = "GUJARAT"; print(s[1:4], s[-3:])` → **UJA RAT** (the end index is not included)

**Example 4:** Smallest `char` array needed in C to store a 5-letter word? → 5 + `\0` = **6**

**Example 5 (C):** `int a[] = {10, 20, 30}; int *p = a;`
- `*(p + 1)` = a[1] = **20** · `*p + 1` = 10 + 1 = **11** · `*(a + 2)` = **30**
