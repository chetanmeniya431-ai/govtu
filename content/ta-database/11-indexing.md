---
title_gu: ઇન્ડેક્સિંગ (Indexing Strategies)
title_en: Database Indexing Strategies
section: ta-database
order: 11
marks_weight: 4
---

## આ શું છે?
- **Index (ઇન્ડેક્સ)** = પુસ્તકના છેડે આપેલી **અનુક્રમણિકા**: "સંધિ — પાનું 87" → આખું પુસ્તક ઉથલાવ્યા વગર સીધા 87 પર.
- Index વગર → **Full Table Scan** (બધી હાર જોવી). Index સાથે → **થોડાં પગલાં**.
- **કિંમત:** વધારાની જગ્યા, અને દરેક INSERT/UPDATE/DELETE **ધીમું** (index પણ બદલવો પડે).

## નિયમ
### 1. Clustered vs Non-clustered (ખાસ)

| | **Clustered Index** | **Non-clustered (Secondary)** |
|---|---|---|
| ડેટાની ગોઠવણી | **ડેટા જ આ ક્રમમાં** ડિસ્ક પર | અલગ યાદી → ડેટા તરફ ઇશારો |
| ટેબલમાં કેટલા | **એક જ** | ઘણા |
| સરખામણી | **શબ્દકોશ** (ડેટા પોતે ક્રમમાં) | પુસ્તકની **અનુક્રમણિકા** |
| ઝડપ | Range શોધ માટે ઉત્તમ | વધારાનું એક પગલું (Lookup) |
| MySQL InnoDB | **Primary Key આપમેળે** | બીજા બધા |

### 2. Index ની રચના

| રચના | માટે | ન ચાલે |
|---|---|---|
| **B+ Tree** (**સૌથી સામાન્ય, default**) | `=`, `<`, `>`, BETWEEN, ORDER BY, `LIKE 'રા%'` | `LIKE '%રા'` |
| **Hash** | ફક્ત **`=`** — O(1) | Range, ORDER BY |
| **Bitmap** | ઓછી જુદી કિંમત (લિંગ, હા/ના) — Data warehouse | વારંવાર UPDATE |
| **Full-text (Inverted)** | લખાણમાં શબ્દ | |
| **R-Tree / GiST (Spatial)** | નકશો, સ્થાન (GIS) | |

**B+ Tree કેમ?** ડેટા ફક્ત **leaf માં**, leaf **એકબીજા સાથે જોડાયેલા** → range ઝડપી; ઊંચાઈ ઓછી → **3–4 ડિસ્ક વાંચનમાં** કરોડો હાર.

| | B-Tree | **B+ Tree** |
|---|---|---|
| ડેટા ક્યાં | બધા node માં | **ફક્ત leaf** માં |
| Leaf જોડાયેલા | ના | **હા** (linked list) |
| Range query | ધીમી | **ઝડપી** |

### 3. બીજા પ્રકાર
- **Primary / Unique / Composite** (ઘણી કૉલમ) / **Covering** (query ની બધી કૉલમ index માં → ટેબલ જોવું જ ન પડે) / **Partial** (`WHERE active = 1`).
- **Dense** = દરેક હારની નોંધ · **Sparse** = દર block ની એક (ડેટા ગોઠવેલો હોવો જોઈએ).

```sql
CREATE INDEX idx_city ON emp(city);
CREATE UNIQUE INDEX idx_email ON emp(email);
CREATE INDEX idx_dept_sal ON emp(dept, salary);  -- Composite
DROP INDEX idx_city ON emp;
```

### 4. Composite Index નો "ડાબેથી" નિયમ (Leftmost Prefix)
`(dept, salary, city)` પર:

| query | વપરાય? |
|---|---|
| `dept = 'IT'` | ✔ |
| `dept = 'IT' AND salary > 50000` | ✔ (બંને) |
| `salary > 50000` | **✗** (dept વગર) |
| `dept = 'IT' AND city = 'Surat'` | **અડધો** — ફક્ત dept |

- ટેલિફોન ડિરેક્ટરી: **અટક → નામ**. ફક્ત નામથી શોધી ન શકાય.

### 5. ક્યાં index મૂકવો?

| ✔ મૂકો | ✗ ન મૂકો |
|---|---|
| WHERE, JOIN, ORDER BY ની કૉલમ | બહુ નાનું ટેબલ |
| **Foreign key** | વારંવાર UPDATE થતી કૉલમ |
| **ઊંચી Selectivity** (ઘણી જુદી કિંમત — email) | ઓછી જુદી કિંમત (લિંગ) — B+ Tree નકામો |

**Selectivity = જુદી કિંમત ÷ કુલ હાર** (1 ની નજીક = સારું).

## ટ્રિક
- **Clustered = "ડેટા પોતે ગોઠવાયો" → એક જ શક્ય.**
- **B+ = "+ એટલે leaf જોડાયેલા" → Range.** Hash = ફક્ત બરાબર.
- "**વાંચવું ઝડપી, લખવું ધીમું**" = index ની કિંમત.
- `WHERE YEAR(dob) = 2000` → index **ન વપરાય** (function લાગ્યું) → `dob BETWEEN '2000-01-01' AND '2000-12-31'`.

## ઉદાહરણ
**ઉદાહરણ 1:** 10 લાખ હાર, email થી શોધ 5 સેકન્ડ લે. ઉપાય? → `email` પર **(Unique) index**

**ઉદાહરણ 2:** `salary BETWEEN 30000 AND 50000` માટે Hash કે B+ Tree? → **B+ Tree** (Range)

**ઉદાહરણ 3:** એક ટેબલમાં કેટલા clustered index? → **1**

**ઉદાહરણ 4:** 8000 હારમાં `email` ની 8000 જુદી, `gender` ની 2 કિંમત. Selectivity? → 1.0 અને 0.00025 → index **email** પર
