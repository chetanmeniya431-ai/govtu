---
title_en: Hashing
---

## What is it?
- **Hashing** = finding the **slot (index) directly with a formula** from the value (Key) — search is about **O(1)**.
- Example: in a laundry, the **last digit** of the customer's mobile = slot number. 98250-1234**7** → slot 7 → look only there.
- **Hash function** = that formula: `h(key) = key % 10` · **Hash table** = the row of slots · **Collision** = two keys get the **same slot**.

## Rules
### 1. Hash function methods

| Method | How |
|---|---|
| **Division** | `key % m` — better if m is **Prime** |
| **Mid-square** | Middle digits of key² |
| **Folding** | Cut the digits into pieces and add: 123456 → 12 + 34 + 56 = 102 |
| **Multiplication** | m × (decimal part of key × A) |

- A good function: fast, spreads evenly (Uniform), few collisions, same key → **always the same** result.

### 2. Ways to solve a collision (Collision Resolution)

| Method | How | Drawback |
|---|---|---|
| **Separate Chaining** | A **linked list** in one slot | Extra memory |
| **Linear Probing** | Next empty slot: `(h + i) % m` | **Primary clustering** (a pile) |
| **Quadratic Probing** | `(h + i²) % m` | Secondary clustering |
| **Double Hashing** | `(h₁ + i × h₂) % m` | More calculation — **least clustering** |

- The last three = **Open Addressing** (everything inside the table).

### 3. Load Factor (α)
- **α = number of elements n ÷ slots m**. Larger α → more collisions. When it crosses the limit (**0.75** in Java `HashMap`) → **Rehashing**: double the table and place everything again.
- Time: search/insert/delete average **O(1)**, worst **O(n)** (all in one slot).

### 4. Where is it used?
- `HashMap`, `dict`, `HashSet` · database hash index · **Cache** · finding duplicates · a compiler's symbol table.
- **Security hashing (SHA-256, bcrypt) has a different purpose:** there it must be **impossible to reverse** (passwords) — see the "Encryption and Hashing" page.
- **Where not to use it:** when you need order, or a search "between 10 and 50" (Range) → **BST / B+ Tree**.

## Tricks
- In calculations: write `key % m` for each key; if the slot is full → go **ahead one by one** (from the end, back to 0).
- **Chaining = hang it outside, Probing = find space inside.**
- α > 1 is possible only in **chaining**.

## Examples
**Example 1 (Linear probing):** m = 7, keys: 50, 700, 76, 85, 92, 73, 101. `h = key % 7`

| key | h | Slot |
|---|---|---|
| 50 | 1 | 1 |
| 700 | 0 | 0 |
| 76 | 6 | 6 |
| 85 | 1 → full | **2** |
| 92 | 1 → 2 → | **3** |
| 73 | 3 → | **4** |
| 101 | 3 → 4 → | **5** |

- Table: 700, 50, 85, 92, 73, 101, 76 → where is 101? **Slot 5**

**Example 2 (Load factor):** 20 slots, 15 elements → α = 15/20 = **0.75**

**Example 3 (Folding):** 987654 in 2-2 digit pieces, m = 100: 98 + 76 + 54 = 228 → 228 % 100 = **28**

**Example 4:** The fastest way to know if a name is among 10,000 names? → **HashSet (O(1))**
