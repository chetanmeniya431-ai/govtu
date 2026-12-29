---
title_en: Query Optimization and Performance Tuning
---

## What is it?
- **Query Optimization** = getting the same answer **in less time**. There are many roads from Gandhinagar to Surat — GPS finds the fastest. The database's **Optimizer** does the same.
- **EXPLAIN** = the command to ask "which road will you take?" — it shows the plan (**Execution Plan**) **without running** the query.

## Rules
### 1. Journey of a query
**SQL → Parser (grammar) → Optimizer (cheapest way) → Execution Plan → Execution Engine → result**
- **Cost-Based Optimizer (CBO)** = counts the cost from **Statistics** (how many rows, how many distinct values). Old statistics → wrong path → `ANALYZE TABLE`.
- **Heuristic:** do **Selection (WHERE) and Projection (columns) as early as possible**, then JOIN — less data moves.

### 2. Reading EXPLAIN (MySQL)

```sql
EXPLAIN SELECT name FROM emp WHERE city = 'Surat';
```

| Column | Meaning |
|---|---|
| **type** | How it searched — **from good to bad:** `const` → `eq_ref` → `ref` → `range` → `index` → **`ALL`** |
| **key** | The index really used (NULL = none) |
| **rows** | About how many rows it will look at — **fewer is better** |
| **Extra** | `Using index` ✔ (Covering) · `Using filesort`, `Using temporary` ✗ |

- `type = ALL` = **Full Table Scan** → think of an index.
- `EXPLAIN ANALYZE` = **really runs it** and shows the true time.

### 3. Rules for a fast query (learn the table)

| ✗ Slow | ✔ Fast | Why |
|---|---|---|
| `SELECT *` | Only the needed columns | Less data, covering index |
| `WHERE YEAR(d) = 2026` | `d >= '2026-01-01' AND d < '2027-01-01'` | A function stops the index (**Non-SARGable**) |
| `LIKE '%Shah'` | `LIKE 'Shah%'` or Full-text | A leading `%` breaks the index |
| `HAVING city = 'Surat'` | `WHERE city = 'Surat'` | Filter before grouping |
| `UNION` | `UNION ALL` (if there are no repeats) | Saves a sort |
| 100 queries in a loop (**N+1**) | One JOIN | Network trips |
| `OFFSET 100000` | `WHERE id > last_id LIMIT 20` (Keyset) | Skipped rows need not be read |
| Correlated subquery | JOIN | Does not run row by row |

- **SARGable** = Search ARGument able = a condition that can use an index.

### 4. Ways of joining (inside)

| Method | When |
|---|---|
| **Nested Loop** | Small table + index |
| **Hash Join** | Large tables, `=` |
| **Merge (Sort-Merge) Join** | Both are sorted |

### 5. Speed beyond the query (Performance Tuning)
- Turn on the **Slow Query Log** → find the slowest · **Index** · **Caching** (Redis) · **Connection Pooling** · **Partitioning** (pieces by year: Range, List, Hash) · **Read Replica** · **Buffer pool / RAM** · **Denormalization**, **Materialized view** · **Archiving** (old data kept apart).
- **Partitioning** = pieces in one server · **Sharding** = pieces on **different servers**.

## Tricks
- The first step is always **EXPLAIN**. If "ALL" is seen → **index**.
- **"Do not put a function on a column"** — the index becomes useless.
- **WHERE early, SELECT narrow, index on the JOIN.**
- Order of remedies: **improve the query → Index → Cache → hardware** (last).

## Examples
**Example 1:** EXPLAIN shows type = ALL, rows = 20 lakh. Meaning? → **Full table scan** → index on the WHERE column

**Example 2:** `WHERE UPPER(name) = 'RAVI'` is slow despite an index. Why? → a **function** on the column → index not used

**Example 3:** To show 50 applications, 51 queries run (1 list + 50 names). The problem? → **N+1** → JOIN

**Example 4:** For `SELECT id, name` with index `(name, id)` the table was not looked at. → **Covering index** (`Using index`)
