---
title_en: SQL Queries and Functions
---

## What is it?
- **Query** = a **question** asked to the database. `SELECT` = "show".
- This table is used on the whole page — **emp**:

| id | name | dept | salary | city |
|---|---|---|---|---|
| 1 | Asha | IT | 50000 | Surat |
| 2 | Bharat | HR | 30000 | Rajkot |
| 3 | Chetna | IT | 70000 | Surat |
| 4 | Dev | HR | 40000 | NULL |
| 5 | Esha | FIN | 60000 | Bhuj |

- **NULL** = "**not known**" — not 0 and not empty text.

## Rules
### 1. Order of writing SELECT

```sql
SELECT dept, COUNT(*) AS n, AVG(salary) AS avg_sal
FROM emp
WHERE salary > 25000  -- filter rows (before group)
GROUP BY dept  -- make groups
HAVING AVG(salary) >= 50000  -- filter groups (after group)
ORDER BY avg_sal DESC  -- arrange
LIMIT 5;  -- only 5
```
→ IT: 2, 60000 · FIN: 1, 60000 (HR average is 35000 → out)

**The real order of running (Execution order) — often asked:**
**FROM (+JOIN) → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT**

### 2. WHERE vs HAVING

| | WHERE | HAVING |
|---|---|---|
| Filters what | **Rows** | **Groups** |
| When | **Before** GROUP BY | **After** GROUP BY |
| Aggregate (SUM, COUNT) | **Not allowed** | **Allowed** |

### 3. Aggregate Functions

| Function | On emp | Note |
|---|---|---|
| `COUNT(*)` | 5 | **Counts NULL too** |
| `COUNT(city)` | **4** | **Does not count NULL** |
| `COUNT(DISTINCT city)` | 3 | |
| `SUM(salary)` | 250000 | |
| `AVG(salary)` | 50000 | Leaving out NULL |
| `MAX / MIN` | 70000 / 30000 | |

### 4. Conditions (Operators)

| | Example |
|---|---|
| **BETWEEN** | `salary BETWEEN 30000 AND 50000` → **includes both ends** (1, 2, 4) |
| **IN** | `dept IN ('IT','FIN')` |
| **ANY / ALL** | `> ANY (…)` = more than **any one** (than the smallest) · `> ALL (…)` = more than **all** (than the largest) |
| **LIKE** | `%` = any number of letters, `_` = **one** letter. `'%a'` → ends in a |
| **IS NULL** | `city IS NULL` ✔ — `city = NULL` ✗ (**never true**) |
| AND, OR, NOT | AND runs first, then OR |

### 5. Scalar Functions

| Type | Function |
|---|---|
| Text | `UPPER, LOWER, LENGTH, SUBSTRING('GUJARAT',1,3)` = GUJ, `CONCAT, TRIM, REPLACE` |
| Number | `ROUND(12.567, 1)` = 12.6, `CEIL(4.1)` = 5, `FLOOR(4.9)` = 4, `MOD(17,5)` = 2, `ABS` |
| Date | `NOW(), CURDATE(), YEAR(d), DATEDIFF(a, b)` |
| NULL | `COALESCE(city, 'N/A')` (the first that is not NULL), `IFNULL` |
| Condition | `CASE WHEN salary > 55000 THEN 'High' ELSE 'Low' END` |

### 6. Subquery and Set

```sql
-- those with salary above the average
SELECT name FROM emp WHERE salary > (SELECT AVG(salary) FROM emp);  -- Chetna, Esha
-- the second highest salary
SELECT MAX(salary) FROM emp WHERE salary < (SELECT MAX(salary) FROM emp); -- 60000
```
- **Correlated subquery** = runs again for **each row** outside · **EXISTS** = whether a row exists.
- **UNION** = combine, **remove repeats** · **UNION ALL** = keep everything (**faster**) · **INTERSECT** = common · **EXCEPT / MINUS** = in the first, not in the second. Condition: **number and types** of columns must match.

### 7. Window Functions (modern)

| | On 90, 80, 80, 70 |
|---|---|
| **ROW_NUMBER()** | 1, 2, 3, 4 |
| **RANK()** | 1, 2, 2, **4** (leaves a gap) |
| **DENSE_RANK()** | 1, 2, 2, **3** (no gap) |

`RANK() OVER (PARTITION BY dept ORDER BY salary DESC)` — unlike GROUP BY, the rows are **not reduced**.

### 8. Relational Algebra — the maths behind SQL
| Symbol | Name | In SQL |
|---|---|---|
| **σ** (Sigma) | **Selection** — chooses **rows** | `WHERE` (**not** SELECT!) |
| **π** (Pi) | **Projection** — chooses **columns** | `SELECT DISTINCT column` |
| **⋈** | Join | `JOIN` |
| **×** | Cartesian product | `CROSS JOIN` |
| **∪ · ∩ · −** | Union · Intersection · Difference | `UNION` · `INTERSECT` · `EXCEPT` |
| **ρ** (Rho) | Rename | `AS` |

- π<sub>name</sub>(σ<sub>dept='IT'</sub>(emp)) = `SELECT DISTINCT name FROM emp WHERE dept = 'IT'`
- **Relational algebra = "how"** (Procedural) · **Relational calculus = "what is wanted"** (Non-procedural).

## Tricks
- Execution: **"From–Where–Group–Having–Select–Order"**. So a SELECT alias does **not work in WHERE**, but works in ORDER BY.
- "**Condition on a group**" → HAVING. "**Condition on a row**" → WHERE.
- **Any calculation** with NULL **= NULL** (`5 + NULL = NULL`).
- ORDER BY default = **ASC** (ascending).

## Examples
**Example 1:** Highest salary in each department? → `SELECT dept, MAX(salary) FROM emp GROUP BY dept;` → IT 70000, HR 40000, FIN 60000

**Example 2:** Departments with more than 1 employee? → `… GROUP BY dept HAVING COUNT(*) > 1` → **IT, HR**

**Example 3:** `SELECT name FROM emp WHERE name LIKE '_h%';` → second letter h → **Bharat, Chetna** (in Asha the second is s; in Esha s)

**Example 4:** `SELECT COUNT(city) FROM emp WHERE dept = 'HR';` → Rajkot, NULL → **1**

**Example 5:** What if the `NOT IN` list has a NULL? → **no rows are returned** → use `NOT EXISTS`
