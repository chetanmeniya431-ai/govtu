---
title_en: Joins and Views
---

## What is it?
- **JOIN** = getting one answer by **joining two tables on a common column**. The employee list has the department number, and the name is in another table → join.
- **VIEW** = a saved query — a **Virtual table**. Like a window: the data is in the table inside, and the window shows only the needed part.

On this whole page:

**emp**

| id | name | dept_id |
|---|---|---|
| 1 | Asha | 10 |
| 2 | Bharat | 20 |
| 3 | Chetna | 10 |
| 4 | Dev | NULL |

**dept**

| dept_id | dname |
|---|---|
| 10 | IT |
| 20 | HR |
| 30 | FIN |

## Rules
### 1. Types of JOIN (important)

| JOIN | What comes | How many rows here |
|---|---|---|
| **INNER JOIN** | Only the **matching** ones | **3** (1, 2, 3) |
| **LEFT JOIN** | **All of the left** + matching from the right (else NULL) | **4** (Dev, NULL) |
| **RIGHT JOIN** | **All of the right** + matching from the left | **4** (NULL, FIN) |
| **FULL OUTER JOIN** | **All of both** | **5** |
| **CROSS JOIN** | Each × each (**Cartesian product**) | 4 × 3 = **12** |
| **SELF JOIN** | A table with itself | Employee – manager |
| **NATURAL JOIN** | Automatic, on columns with the same **name** | 3 |

- **MySQL has no FULL OUTER JOIN** → LEFT `UNION` RIGHT.

<svg viewBox="0 0 330 92" width="330" height="92" role="img" aria-label="Joins: inner the middle part, left the whole left, right the whole right, full both">
  <defs><clipPath id="ja"><circle cx="32" cy="35" r="22"/></clipPath></defs>
  <g fill="none" stroke="#059669"><circle cx="32" cy="35" r="22"/><circle cx="56" cy="35" r="22"/></g><circle cx="56" cy="35" r="22" fill="#6ee7b7" clip-path="url(#ja)"/>
  <circle cx="114" cy="35" r="22" fill="#6ee7b7" stroke="#059669"/><circle cx="138" cy="35" r="22" fill="none" stroke="#059669"/>
  <circle cx="220" cy="35" r="22" fill="#6ee7b7" stroke="#059669"/><circle cx="196" cy="35" r="22" fill="none" stroke="#059669"/>
  <circle cx="276" cy="35" r="22" fill="#6ee7b7" stroke="#059669"/><circle cx="300" cy="35" r="22" fill="#6ee7b7" stroke="#059669"/>
  <g font-size="11" fill="currentColor" text-anchor="middle"><text x="44" y="78">INNER</text><text x="126" y="78">LEFT</text><text x="208" y="78">RIGHT</text><text x="288" y="78">FULL</text></g>
</svg>

### 2. How to write it

```sql
SELECT e.name, d.dname
FROM emp e
LEFT JOIN dept d ON e.dept_id = d.dept_id;
-- Asha IT · Bharat HR · Chetna IT · Dev NULL

-- departments with nobody in them (Anti-join)
SELECT d.dname FROM dept d
LEFT JOIN emp e ON e.dept_id = d.dept_id
WHERE e.id IS NULL;  -- FIN

-- Self join: an employee and their manager
SELECT a.name, b.name AS manager FROM staff a JOIN staff b ON a.manager_id = b.id;
```
- **Equi-join** = with `=` · **Theta / Non-equi join** = with `<`, `>`, BETWEEN.
- In a LEFT JOIN put conditions on the right table **in ON**; if put **in WHERE**, the LEFT JOIN becomes **like an INNER**.

### 3. VIEW

```sql
CREATE VIEW it_staff AS
SELECT id, name FROM emp WHERE dept_id = 10;

SELECT * FROM it_staff;  -- Asha, Chetna
DROP VIEW it_staff;
```

| Benefit | How |
|---|---|
| **Security** | Hide the salary column |
| **Simplicity** | A long query under one name |
| **Independence** | The inner table changes, the view stays the same |

| | **View** | **Materialized View** |
|---|---|---|
| Is data stored? | **No** — the query runs each time | **Yes** — on disk |
| Fresh | Always | Needs a **REFRESH** |
| Speed | Same as the original | **Fast** |
| Where | Daily use | Data warehouse, reports |

- **Updatable view:** one table, **without GROUP BY / DISTINCT / Aggregate / UNION** → INSERT/UPDATE is possible. `WITH CHECK OPTION` = nothing can be added that breaks the view's condition.

## Tricks
- **INNER = in both; LEFT = the whole left; RIGHT = the whole right; FULL = everything.**
- Counting rows: LEFT = INNER + **unmatched** of the left. FULL = INNER + unmatched of the left + unmatched of the right.
- **NULL never matches NULL** (`NULL = NULL` is not true).
- CROSS = **multiply**. `FROM a, b` (without WHERE) = CROSS JOIN.

## Examples
**Example 1:** A has 5 rows, B has 4. CROSS JOIN? → **20**

**Example 2:** A.x = 1, 2, 2, 3 and B.x = 2, 2, 4. Rows in the INNER JOIN? → pairs of 2-2: 2 × 2 = **4**. LEFT? 4 + (1, 3) = **6**. FULL? 6 + (4) = **7**

**Example 3:** To show all students even if they have not paid the fee. → **LEFT JOIN** (student on the left)

**Example 4:** To give a clerk all columns except salary. → make a **VIEW** and GRANT on it
