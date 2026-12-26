---
title_gu: SQL ક્વેરી અને ફંક્શન (SELECT, GROUP BY, HAVING)
title_en: SQL Queries and Functions
section: ta-database
order: 7
marks_weight: 5
---

## આ શું છે?
- **Query (ક્વેરી)** = ડેટાબેઝને પૂછેલો **પ્રશ્ન**. `SELECT` = "બતાવો".
- આખા પાનામાં આ ટેબલ વાપરીશું — **emp**:

| id | name | dept | salary | city |
|---|---|---|---|---|
| 1 | Asha | IT | 50000 | Surat |
| 2 | Bharat | HR | 30000 | Rajkot |
| 3 | Chetna | IT | 70000 | Surat |
| 4 | Dev | HR | 40000 | NULL |
| 5 | Esha | FIN | 60000 | Bhuj |

- **NULL** = "**ખબર નથી**" — 0 કે ખાલી લખાણ નહીં.

## નિયમ
### 1. SELECT નો લખવાનો ક્રમ

```sql
SELECT dept, COUNT(*) AS n, AVG(salary) AS avg_sal
FROM emp
WHERE salary > 25000  -- હાર ગાળો (group પહેલાં)
GROUP BY dept  -- જૂથ બનાવો
HAVING AVG(salary) >= 50000  -- જૂથ ગાળો (group પછી)
ORDER BY avg_sal DESC  -- ગોઠવો
LIMIT 5;  -- ફક્ત 5
```
→ IT: 2, 60000 · FIN: 1, 60000 (HR ની સરેરાશ 35000 → બહાર)

**ખરેખર ચાલવાનો ક્રમ (Execution order) — ખાસ પૂછાય:**
**FROM (+JOIN) → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT**

### 2. WHERE vs HAVING

| | WHERE | HAVING |
|---|---|---|
| કોને ગાળે | **હાર** | **જૂથ (Group)** |
| ક્યારે | GROUP BY **પહેલાં** | GROUP BY **પછી** |
| Aggregate (SUM, COUNT) | **ન ચાલે** | **ચાલે** |

### 3. Aggregate Functions

| Function | emp પર | ધ્યાન |
|---|---|---|
| `COUNT(*)` | 5 | **NULL પણ ગણે** |
| `COUNT(city)` | **4** | **NULL ન ગણે** |
| `COUNT(DISTINCT city)` | 3 | |
| `SUM(salary)` | 250000 | |
| `AVG(salary)` | 50000 | NULL છોડીને |
| `MAX / MIN` | 70000 / 30000 | |

### 4. શરત (Operators)

| | ઉદાહરણ |
|---|---|
| **BETWEEN** | `salary BETWEEN 30000 AND 50000` → **બંને છેડા સાથે** (1, 2, 4) |
| **IN** | `dept IN ('IT','FIN')` |
| **ANY / ALL** | `> ANY (…)` = **કોઈ એકથી** વધુ (સૌથી નાનાથી) · `> ALL (…)` = **બધાંથી** વધુ (સૌથી મોટાથી) |
| **LIKE** | `%` = કોઈ પણ સંખ્યાના અક્ષર, `_` = **એક** અક્ષર. `'%a'` → a થી પૂરું |
| **IS NULL** | `city IS NULL` ✔ — `city = NULL` ✗ (**ક્યારેય સાચું નહીં**) |
| AND, OR, NOT | AND પહેલાં ચાલે, પછી OR |

### 5. Scalar Functions

| પ્રકાર | Function |
|---|---|
| લખાણ | `UPPER, LOWER, LENGTH, SUBSTRING('GUJARAT',1,3)` = GUJ, `CONCAT, TRIM, REPLACE` |
| સંખ્યા | `ROUND(12.567, 1)` = 12.6, `CEIL(4.1)` = 5, `FLOOR(4.9)` = 4, `MOD(17,5)` = 2, `ABS` |
| તારીખ | `NOW(), CURDATE(), YEAR(d), DATEDIFF(a, b)` |
| NULL | `COALESCE(city, 'N/A')` (પહેલી NULL ન હોય એવી), `IFNULL` |
| શરત | `CASE WHEN salary > 55000 THEN 'High' ELSE 'Low' END` |

### 6. Subquery અને Set

```sql
-- સરેરાશથી વધુ પગારવાળા
SELECT name FROM emp WHERE salary > (SELECT AVG(salary) FROM emp);  -- Chetna, Esha
-- બીજો સૌથી મોટો પગાર
SELECT MAX(salary) FROM emp WHERE salary < (SELECT MAX(salary) FROM emp); -- 60000
```
- **Correlated subquery** = બહારની **દરેક હાર** માટે ફરી ચાલે · **EXISTS** = હાર છે કે નહીં.
- **UNION** = ભેગું કરો, **પુનરાવર્તન દૂર** · **UNION ALL** = બધું રાખો (**ઝડપી**) · **INTERSECT** = સામાન્ય · **EXCEPT / MINUS** = પહેલામાં છે, બીજામાં નથી. શરત: કૉલમની **સંખ્યા અને પ્રકાર સરખા**.

### 7. Window Functions (આધુનિક)

| | 90, 80, 80, 70 પર |
|---|---|
| **ROW_NUMBER()** | 1, 2, 3, 4 |
| **RANK()** | 1, 2, 2, **4** (જગ્યા છોડે) |
| **DENSE_RANK()** | 1, 2, 2, **3** (ન છોડે) |

`RANK() OVER (PARTITION BY dept ORDER BY salary DESC)` — GROUP BY થી જુદું: હાર **ઓછી થતી નથી**.

### 8. Relational Algebra — SQL ની પાછળનું ગણિત
| ચિહ્ન | નામ | SQL માં |
|---|---|---|
| **σ** (Sigma) | **Selection** — **હાર** પસંદ | `WHERE` (SELECT **નહીં**!) |
| **π** (Pi) | **Projection** — **કૉલમ** પસંદ | `SELECT DISTINCT કૉલમ` |
| **⋈** | Join | `JOIN` |
| **×** | Cartesian product | `CROSS JOIN` |
| **∪ · ∩ · −** | Union · Intersection · Difference | `UNION` · `INTERSECT` · `EXCEPT` |
| **ρ** (Rho) | Rename | `AS` |

- π<sub>name</sub>(σ<sub>dept='IT'</sub>(emp)) = `SELECT DISTINCT name FROM emp WHERE dept = 'IT'`
- **Relational algebra = "કેવી રીતે"** (Procedural) · **Relational calculus = "શું જોઈએ"** (Non-procedural).

## ટ્રિક
- Execution: **"ફ્રોમ–વ્હેર–ગ્રુપ–હેવિંગ–સિલેક્ટ–ઓર્ડર"**. તેથી SELECT નું alias **WHERE માં ન ચાલે**, ORDER BY માં ચાલે.
- "**જૂથ પર શરત**" → HAVING. "**હાર પર શરત**" → WHERE.
- NULL સાથે **કોઈ પણ ગણતરી = NULL** (`5 + NULL = NULL`).
- ORDER BY default = **ASC** (ચડતો).

## ઉદાહરણ
**ઉદાહરણ 1:** દરેક વિભાગનો સૌથી મોટો પગાર? → `SELECT dept, MAX(salary) FROM emp GROUP BY dept;` → IT 70000, HR 40000, FIN 60000

**ઉદાહરણ 2:** 1 થી વધુ કર્મચારીવાળા વિભાગ? → `… GROUP BY dept HAVING COUNT(*) > 1` → **IT, HR**

**ઉદાહરણ 3:** `SELECT name FROM emp WHERE name LIKE '_h%';` → બીજો અક્ષર h → **Bharat, Chetna** (Asha માં બીજો s; Esha માં s)

**ઉદાહરણ 4:** `SELECT COUNT(city) FROM emp WHERE dept = 'HR';` → Rajkot, NULL → **1**

**ઉદાહરણ 5:** `NOT IN` ની યાદીમાં NULL હોય તો? → **કોઈ હાર ન મળે** → `NOT EXISTS` વાપરો
