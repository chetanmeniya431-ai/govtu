---
title_en: Database Indexing Strategies
---

## What is it?
- **Index** = like the **index** at the end of a book: "Normalization — page 87" → go straight to 87 without turning the whole book.
- Without an index → **Full Table Scan** (look at every row). With one → **a few steps**.
- **The price:** extra space, and every INSERT/UPDATE/DELETE is **slower** (the index must change too).

## Rules
### 1. Clustered vs Non-clustered (important)

| | **Clustered Index** | **Non-clustered (Secondary)** |
|---|---|---|
| Arrangement of data | **The data itself is in this order** on disk | A separate list → points to the data |
| How many in a table | **Only one** | Many |
| Like | A **dictionary** (the data itself is in order) | The **index** of a book |
| Speed | Excellent for Range searches | One extra step (Lookup) |
| MySQL InnoDB | **Primary Key, automatically** | All the others |

### 2. Structure of an Index

| Structure | Good for | Not for |
|---|---|---|
| **B+ Tree** (**most common, default**) | `=`, `<`, `>`, BETWEEN, ORDER BY, `LIKE 'Ra%'` | `LIKE '%Ra'` |
| **Hash** | Only **`=`** — O(1) | Range, ORDER BY |
| **Bitmap** | Few distinct values (gender, yes/no) — Data warehouse | Frequent UPDATE |
| **Full-text (Inverted)** | Words in text | |
| **R-Tree / GiST (Spatial)** | Maps, places (GIS) | |

**Why B+ Tree?** Data is only **in the leaves**, and the leaves are **joined to each other** → range is fast; small height → crores of rows in **3–4 disk reads**.

| | B-Tree | **B+ Tree** |
|---|---|---|
| Where is the data | In all nodes | **Only in the leaf** |
| Leaves joined | No | **Yes** (linked list) |
| Range query | Slow | **Fast** |

### 3. Other types
- **Primary / Unique / Composite** (many columns) / **Covering** (all columns of the query are in the index → no need to look at the table) / **Partial** (`WHERE active = 1`).
- **Dense** = an entry for every row · **Sparse** = one for each block (data must be in order).

```sql
CREATE INDEX idx_city ON emp(city);
CREATE UNIQUE INDEX idx_email ON emp(email);
CREATE INDEX idx_dept_sal ON emp(dept, salary);  -- Composite
DROP INDEX idx_city ON emp;
```

### 4. The "from the left" rule of a Composite Index (Leftmost Prefix)
On `(dept, salary, city)`:

| query | Used? |
|---|---|
| `dept = 'IT'` | ✔ |
| `dept = 'IT' AND salary > 50000` | ✔ (both) |
| `salary > 50000` | **✗** (without dept) |
| `dept = 'IT' AND city = 'Surat'` | **Half** — only dept |

- A telephone directory: **surname → name**. You cannot search by first name only.

### 5. Where to put an index?

| ✔ Put | ✗ Do not put |
|---|---|
| Columns in WHERE, JOIN, ORDER BY | Very small table |
| **Foreign key** | A column that is updated often |
| **High Selectivity** (many distinct values — email) | Few distinct values (gender) — B+ Tree is useless |

**Selectivity = distinct values ÷ total rows** (near 1 = good).

## Tricks
- **Clustered = "the data itself is arranged" → only one possible.**
- **B+ = "+ means the leaves are joined" → Range.** Hash = equality only.
- "**Reading faster, writing slower**" = the price of an index.
- `WHERE YEAR(dob) = 2000` → index **not used** (a function is applied) → `dob BETWEEN '2000-01-01' AND '2000-12-31'`.

## Examples
**Example 1:** 10 lakh rows, a search by email takes 5 seconds. Remedy? → **(Unique) index** on `email`

**Example 2:** Hash or B+ Tree for `salary BETWEEN 30000 AND 50000`? → **B+ Tree** (Range)

**Example 3:** How many clustered indexes in one table? → **1**

**Example 4:** In 8000 rows `email` has 8000 distinct values, `gender` 2. Selectivity? → 1.0 and 0.00025 → index on **email**
