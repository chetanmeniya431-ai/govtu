---
title_gu: DBMS અને RDBMS ના પાયા
title_en: "Database Fundamentals: DBMS and RDBMS"
section: ta-database
order: 1
marks_weight: 4
---

## આ શું છે?
- **Data (ડેટા)** = કાચી વિગત: "36, રમેશ". **Information (માહિતી)** = અર્થવાળો ડેટા: "રમેશને 36 ગુણ મળ્યા".
- **Database (ડેટાબેઝ)** = સંબંધિત ડેટાનો **વ્યવસ્થિત સંગ્રહ** — લાઇબ્રેરી. **DBMS (Database Management System)** = તે સંભાળતું **સોફ્ટવેર** — લાઇબ્રેરિયન.
- **RDBMS (Relational DBMS)** = ડેટા **કોષ્ટકો (Tables)** માં, અને કોષ્ટકો વચ્ચે **સંબંધ (Relation)**. સિદ્ધાંત: **E. F. Codd (IBM), 1970**.
- ઉદાહરણ: MySQL, PostgreSQL, Oracle, SQL Server, SQLite.

## નિયમ
### 1. File System vs DBMS

| File system (Excel ફાઇલો) | **DBMS** |
|---|---|
| એક જ ડેટા ઘણી જગ્યાએ (**Redundancy**) | ઓછું પુનરાવર્તન |
| જુદી ફાઇલમાં જુદું (**Inconsistency**) | એકસરખું |
| બધાને આખી ફાઇલ | **સુરક્ષા** — કોલમ-પ્રમાણે છૂટ |
| સાથે બે જણ લખે તો ગોટાળો | **Concurrency control** |
| બગડે તો ગયું | **Backup અને Recovery** |
| એપ ડેટાની ગોઠવણી પર આધારિત | **Data independence** |

### 2. DBMS vs RDBMS

| | DBMS | **RDBMS** |
|---|---|---|
| ગોઠવણી | ફાઇલ, વૃક્ષ, જાળી | **ટેબલ (હાર–કૉલમ)** |
| સંબંધ | નહીં / ઓછો | **Foreign key** થી |
| Normalization | નહીં | **હા** |
| ACID | ક્યારેક | **હા** |
| ઉદાહરણ | XML store, જૂનું File-based | MySQL, Oracle, PostgreSQL |

### 3. ત્રણ સ્તર — ANSI/SPARC Architecture (ખાસ)

| સ્તર | કોણ જુએ | શું |
|---|---|---|
| **External (View)** | વપરાશકર્તા | પોતાનો ભાગ — ક્લાર્ક, અધિકારી જુદું જુએ |
| **Conceptual (Logical)** | DBA, developer | આખું માળખું: ટેબલ, સંબંધ |
| **Internal (Physical)** | સિસ્ટમ | ડિસ્ક પર કેવી રીતે સચવાયું, index |

- **Logical data independence** = conceptual બદલો, view/એપ ન બદલાય (**અઘરું**) · **Physical data independence** = સંગ્રહ બદલો (નવી ડિસ્ક, index), conceptual ન બદલાય (**સહેલું**).
- **Schema** = માળખું (નકશો, ભાગ્યે બદલાય) · **Instance** = **આ ક્ષણનો** ડેટા (રોજ બદલાય).

### 4. ડેટા મોડેલ (ઇતિહાસના ક્રમમાં)

| મોડેલ | ગોઠવણી | ઉદાહરણ |
|---|---|---|
| **Hierarchical** | **વૃક્ષ** (એક parent) | IBM IMS |
| **Network** | **Graph** (ઘણા parent) | IDMS, CODASYL |
| **Relational** | **ટેબલ** | MySQL, Oracle |
| **Object-oriented / Object-relational** | Object | PostgreSQL (OR) |
| **NoSQL** | Document, Key-Value, Column, Graph | MongoDB, Redis |

### 5. ટેબલના શબ્દો

| સામાન્ય | ઔપચારિક | યાદ |
|---|---|---|
| Table | **Relation** | |
| Row / Record | **Tuple** | |
| Column / Field | **Attribute** | |
| હારની સંખ્યા | **Cardinality** | |
| કૉલમની સંખ્યા | **Degree** | |
| કૉલમમાં ચાલતી કિંમતો | **Domain** | |

### 6. કોણ શું કરે?
- **DBA (Database Administrator)** = સુરક્ષા, backup, છૂટ, ઝડપ · **Database designer** = માળખું · **Application programmer** · **End user**.
- **OLTP** = રોજના નાના વ્યવહાર (બેંક, ટિકિટ) · **OLAP** = ઢગલો ડેટાનું વિશ્લેષણ ([Data Warehouse પાનું](/ta-data-analytics/data-warehouse-olap)).
- DBMS ના ભાગ: **Query processor, Storage manager, Transaction manager, Data dictionary (Metadata)**. **Metadata = ડેટા વિશેનો ડેટા**.
- **Codd ના 12 નિયમ** (ખરેખર **13**: Rule 0 થી 12) = સાચું RDBMS કોને કહેવાય.

## ટ્રિક
- **Degree = Down નહીં, Column; Cardinality = Count of rows.** "**D**egree → કૉલમ, **C**ardinality → હાર (**C**ount)".
- **Schema = ખાલી ફોર્મ; Instance = ભરેલું ફોર્મ.**
- સ્તર ઉપરથી: **"E-C-I"** (External, Conceptual, Internal).
- "Relational model ના પિતા" → **E. F. Codd**. "ER model" → **Peter Chen (1976)**.

## ઉદાહરણ
**ઉદાહરણ 1:** ટેબલમાં 500 વિદ્યાર્થી, 6 કૉલમ. Degree, Cardinality? → **6, 500**

**ઉદાહરણ 2:** ડિસ્ક SSD થી બદલી, એપને ખબર ન પડી. → **Physical data independence**

**ઉદાહરણ 3:** ક્લાર્કને પગાર કૉલમ ન દેખાય, પણ નામ દેખાય. કયું સ્તર? → **External (View)**

**ઉદાહરણ 4:** "કૉલમ `salary` નો પ્રકાર decimal(10,2) છે" — આ માહિતી શું? → **Metadata**
