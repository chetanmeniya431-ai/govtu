---
title_gu: ક્વેરી ઑપ્ટિમાઇઝેશન (Query Optimization)
title_en: Query Optimization and Performance Tuning
section: ta-database
order: 12
marks_weight: 3
---

## આ શું છે?
- **Query Optimization** = એક જ જવાબ **ઓછા સમયમાં** મેળવવો. ગાંધીનગરથી સુરત જવાના ઘણા રસ્તા — GPS સૌથી ઝડપી શોધે. ડેટાબેઝનો **Optimizer** એ જ કરે.
- **EXPLAIN** = "તું કયા રસ્તે જવાનો છે?" એ પૂછવાનો આદેશ — query **ચલાવ્યા વગર** તેની યોજના (**Execution Plan**) બતાવે.

## નિયમ
### 1. Query ની સફર
**SQL → Parser (વ્યાકરણ) → Optimizer (સૌથી સસ્તો રસ્તો) → Execution Plan → Execution Engine → પરિણામ**
- **Cost-Based Optimizer (CBO)** = **Statistics** (કેટલી હાર, કેટલી જુદી કિંમત) જોઈ ખર્ચ ગણે. Statistics જૂની → ખોટો રસ્તો → `ANALYZE TABLE`.
- **Heuristic:** **Selection (WHERE) અને Projection (કૉલમ) બને તેટલાં વહેલાં**, પછી JOIN — ઓછો ડેટા ખસે.

### 2. EXPLAIN વાંચવું (MySQL)

```sql
EXPLAIN SELECT name FROM emp WHERE city = 'Surat';
```

| કૉલમ | અર્થ |
|---|---|
| **type** | કેવી રીતે શોધ્યું — **સારાથી ખરાબ:** `const` → `eq_ref` → `ref` → `range` → `index` → **`ALL`** |
| **key** | ખરેખર વપરાયેલો index (NULL = કોઈ નહીં) |
| **rows** | આશરે કેટલી હાર જોશે — **ઓછી સારી** |
| **Extra** | `Using index` ✔ (Covering) · `Using filesort`, `Using temporary` ✗ |

- `type = ALL` = **Full Table Scan** → index વિચારો.
- `EXPLAIN ANALYZE` = **ખરેખર ચલાવી** સાચો સમય બતાવે.

### 3. ઝડપી query ના નિયમ (કોષ્ટક ગોખો)

| ✗ ધીમું | ✔ ઝડપી | કેમ |
|---|---|---|
| `SELECT *` | જોઈતી કૉલમ જ | ઓછો ડેટા, covering index |
| `WHERE YEAR(d) = 2026` | `d >= '2026-01-01' AND d < '2027-01-01'` | function થી index ન વપરાય (**Non-SARGable**) |
| `LIKE '%શાહ'` | `LIKE 'શાહ%'` કે Full-text | આગળનો `%` index તોડે |
| `HAVING city = 'Surat'` | `WHERE city = 'Surat'` | જૂથ પહેલાં ગાળો |
| `UNION` | `UNION ALL` (પુનરાવર્તન ન હોય તો) | sort બચે |
| લૂપમાં 100 query (**N+1**) | એક JOIN | નેટવર્કના ફેરા |
| `OFFSET 100000` | `WHERE id > છેલ્લો_id LIMIT 20` (Keyset) | છોડેલી હારો વાંચવી ન પડે |
| Correlated subquery | JOIN | હાર-હાર ન ચાલે |

- **SARGable** = Search ARGument able = index વાપરી શકે એવી શરત.

### 4. Join કરવાની રીતો (અંદરની)

| રીત | ક્યારે |
|---|---|
| **Nested Loop** | નાનું ટેબલ + index |
| **Hash Join** | મોટાં ટેબલ, `=` |
| **Merge (Sort-Merge) Join** | બંને ગોઠવેલાં |

### 5. Query સિવાયની ઝડપ (Performance Tuning)
- **Slow Query Log** ચાલુ → સૌથી ધીમી શોધો · **Index** · **Caching** (Redis) · **Connection Pooling** · **Partitioning** (વર્ષ પ્રમાણે ટુકડા: Range, List, Hash) · **Read Replica** · **Buffer pool / RAM** · **Denormalization**, **Materialized view** · **Archiving** (જૂનો ડેટા અલગ).
- **Partitioning** = એક સર્વરમાં ટુકડા · **Sharding** = **જુદા સર્વર** પર ટુકડા.

## ટ્રિક
- પહેલું પગલું હંમેશા: **EXPLAIN**. "ALL" દેખાય → **index**.
- **"કૉલમ પર function ન લગાવો"** — index નકામો થાય.
- **WHERE વહેલું, SELECT સાંકડું, JOIN પર index.**
- ઉપાયનો ક્રમ: **Query સુધારો → Index → Cache → હાર્ડવેર** (છેલ્લે).

## ઉદાહરણ
**ઉદાહરણ 1:** EXPLAIN માં type = ALL, rows = 20 લાખ. અર્થ? → **Full table scan** → WHERE ની કૉલમ પર index

**ઉદાહરણ 2:** `WHERE UPPER(name) = 'RAVI'` index છતાં ધીમું. કેમ? → કૉલમ પર **function** → index ન વપરાય

**ઉદાહરણ 3:** 50 અરજી બતાવવા 51 query થાય (1 યાદી + 50 નામ). સમસ્યા? → **N+1** → JOIN

**ઉદાહરણ 4:** `SELECT id, name` માં index `(name, id)` — ટેબલ જોયું જ નહીં. → **Covering index** (`Using index`)
