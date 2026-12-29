---
title_en: "Code Tracing: Find the Output"
---

## What is it?
- **Code tracing** = finding the output **by hand**, without running the code. "What is the output of this code?" is a regular exam question.
- Method: make a **table of variables** on paper (i, x, …) and update the values after each line.

## Rules
### 1. Traps by language

| Code | C / C++ | Java | Python | JavaScript |
|---|---|---|---|---|
| `7 / 2` | 3 | 3 | **3.5** | 3.5 |
| `-7 / 2` | −3 | −3 | −3.5 (`//` → **−4**) | −3.5 |
| `-7 % 3` | −1 | −1 | **2** | −1 |
| `"5" + 3` | pointer | "53" | **Error (TypeError)** | "53" |
| `"5" - 3` | — | Error | Error | **2** |
| `0.1 + 0.2 == 0.3` | false | false | **False** | false |

- Python: `x = [1, 2]; y = x; y.append(3)` → x is also `[1, 2, 3]` (the same list).
- C: `a[i]` and `i[a]` are the **same** · C: `sizeof(char) = 1` always.
- JS: `==` compares after changing the type (`"5" == 5` → true), `===` compares the type too (`false`).

### 2. Bitwise, quickly

| Operation | Method |
|---|---|
| `n << k` | n × 2ᵏ |
| `n >> k` | n ÷ 2ᵏ (rounded down) |
| `n & 1` | 1 → odd |
| `~n` | −(n + 1) → ~5 = −6 |
| `a ^= b; b ^= a; a ^= b;` | Swap without a third variable |

### 3. Pointer (C)
```c
int a[] = {10, 20, 30};
int *p = a;
printf("%d %d %d", *p, *(p + 1), *p + 1);  // 10 20 11
```
- `*(p + 1)` = the next element · `*p + 1` = value + 1.

### 4. Python: range and slicing
| Code | Result |
|---|---|
| `range(5)` | 0, 1, 2, 3, 4 (end **not** included) |
| `range(2, 9, 3)` | 2, 5, 8 (start, end, step) |
| `range(5, 0, -2)` | 5, 3, 1 |
| `"GUJARAT"[1:4]` | `UJA` (1, 2, 3; not 4) |
| `"GUJARAT"[-1]` · `[::-1]` | `T` · `TARAJUG` (reversed) |

## Tricks
- **Write `i++` on a separate line:** post → use first, then increase.
- They ask for the **value of i after the loop ends**: `for (i = 0; i < 5; i++);` → i = **5** (not 4).
- In `switch`, look for `break`; if missing, slide down.
- A `static` variable is initialised only the **first time**.
- Recursion: is print **before the call** or **after**?

## Examples
**Example 1 (C):**
```c
int i, s = 0;
for (i = 1; i <= 10; i++) { if (i % 2 == 0) continue; if (i > 7) break; s += i; }
printf("%d %d", s, i);
```
- Odd: 1 + 3 + 5 + 7 = 16; break at i = 9 → **16 9**

**Example 2 (C):** `int x = 5; printf("%d ", x++); printf("%d ", x); printf("%d", ++x);` → **5 6 7**

**Example 3 (Python):**
```python
a = [1, 2, 3, 4, 5]
print(a[::2], a[-2], sum(a[1:4]))
```
- Every other one [1, 3, 5] · second from the end 4 · 2+3+4 = 9 → **[1, 3, 5] 4 9**

**Example 4 (Nested):**
```c
int c = 0;
for (int i = 0; i < 3; i++)
    for (int j = i; j < 3; j++) c++;
```
- 3 + 2 + 1 = **6**

**Example 5 (Java):** `String a = "hi"; String b = new String("hi");` → `a == b`? **false** · `a.equals(b)`? **true**

**Example 6 (Bitwise):** `x = 12; y = 10; printf("%d %d", x & y, x | y);` → 1100 & 1010 = 1000 → **8**, 1110 → **14**
