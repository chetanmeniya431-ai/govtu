---
title_gu: ડેટા મોડેલિંગ અને ER ડાયાગ્રામ
title_en: Data Modelling, ER Diagram and Relationships
section: ta-database
order: 3
marks_weight: 4
---

## આ શું છે?
- **Data Modelling (ડેટા મોડેલિંગ)** = ટેબલ બનાવતા પહેલાં **કાગળ પર નકશો**: કઈ ચીજો, તેના ગુણ, એકબીજા સાથે સંબંધ.
- **ER Diagram (Entity–Relationship)** = તે નકશાનું ચિત્ર. **પીટર ચેન (Peter Chen), 1976**.
- ઉદાહરણ: શાળા → **વિદ્યાર્થી** (Entity) નો રોલ નંબર, નામ (Attribute), **ભણે છે** (Relationship) → **વિષય** (Entity).

## નિયમ
### 1. ત્રણ સ્તર

| સ્તર | શું | કોના માટે |
|---|---|---|
| **Conceptual** | ફક્ત entity અને સંબંધ | અધિકારી |
| **Logical** | attribute, key, normalization — DBMS વગર | ડિઝાઇનર |
| **Physical** | ખરેખર ટેબલ, data type, index | DBA |

### 2. ER ચિહ્નો (Chen)

| ચિહ્ન | અર્થ |
|---|---|
| **લંબચોરસ** ▭ | **Entity** |
| **ડબલ લંબચોરસ** | **Weak entity** (પોતાની key નથી) |
| **લંબગોળ** ⬭ | **Attribute** |
| **નીચે લીટીવાળો** લંબગોળ | **Key attribute** |
| **ડબલ લંબગોળ** | **Multivalued** (ઘણા ફોન નંબર) |
| **તૂટક લંબગોળ** | **Derived** (જન્મતારીખ પરથી **ઉંમર**) |
| **હીરો** ◇ | **Relationship** |
| ડબલ લીટી | **Total participation** (બધાએ ભાગ લેવો જ) |

<svg viewBox="0 0 330 130" width="330" height="130" role="img" aria-label="ઇઆર ડાયાગ્રામ: વિદ્યાર્થી M નોંધાય N વિષય">
  <g fill="#d1fae5" stroke="#059669"><rect x="10" y="60" width="78" height="30"/><rect x="242" y="60" width="78" height="30"/><polygon points="165,48 212,75 165,102 118,75"/></g>
  <g fill="none" stroke="#059669"><ellipse cx="30" cy="20" rx="28" ry="13"/><ellipse cx="92" cy="20" rx="26" ry="13"/><ellipse cx="280" cy="20" rx="34" ry="13"/></g>
  <g stroke="currentColor"><line x1="88" y1="75" x2="118" y2="75"/><line x1="212" y1="75" x2="242" y2="75"/><line x1="34" y1="33" x2="42" y2="60"/><line x1="86" y1="32" x2="64" y2="60"/><line x1="280" y1="33" x2="280" y2="60"/></g>
  <g font-size="11" fill="currentColor" text-anchor="middle"><text x="49" y="79">વિદ્યાર્થી</text><text x="281" y="79">વિષય</text><text x="165" y="79">નોંધાય</text><text x="30" y="24" text-decoration="underline">roll_no</text><text x="92" y="24">name</text><text x="280" y="24" text-decoration="underline">sub_code</text><text x="102" y="68">M</text><text x="226" y="68">N</text></g>
</svg>

### 3. Attribute ના પ્રકાર
**Simple** (લિંગ) vs **Composite** (સરનામું → ગામ + તાલુકો + PIN) · **Single-valued** vs **Multivalued** (ફોન) · **Stored** (જન્મતારીખ) vs **Derived** (ઉંમર) · **Key**.

### 4. Cardinality (સંબંધની સંખ્યા)

| | ઉદાહરણ | ટેબલમાં કેવી રીતે |
|---|---|---|
| **1 : 1** | માણસ – આધાર નંબર | એકની key બીજામાં (unique) |
| **1 : N** | વિભાગ – કર્મચારી | **"N" બાજુ** foreign key |
| **M : N** | વિદ્યાર્થી – વિષય | **ત્રીજું (Junction) ટેબલ** — બંનેની key |

- **Crow's foot** ચિહ્ન: `|` = એક, `<` (કાગડાનો પગ) = ઘણા, `o` = શૂન્ય (વૈકલ્પિક).

### 5. ER → ટેબલ (નિયમ)
1. દરેક **strong entity** → એક ટેબલ.
2. **Weak entity** → ટેબલ + માલિકની key (**બંને મળી primary key**). ઉદાહરણ: કર્મચારીના આશ્રિત (Dependent).
3. **1:N** → N બાજુ FK (નવું ટેબલ નહીં).
4. **M:N** → **નવું ટેબલ**.
5. **Multivalued** attribute → **નવું ટેબલ**.
6. **Composite** → ફક્ત નાના ભાગ કૉલમ બને. **Derived** → ન રાખો, ગણો.

### 6. Extended ER
- **Generalization** = નીચેથી ઉપર: કાર + ટ્રક → **વાહન** · **Specialization** = ઉપરથી નીચે: કર્મચારી → ઇજનેર, ક્લાર્ક · **Aggregation** = સંબંધને જ entity ગણવું · **IS-A** = ત્રિકોણ.

### 7. Schema Design (સ્કીમા ડિઝાઇન)
- **Schema (સ્કીમા)** = ડેટાબેઝનું **માળખું**: કયાં ટેબલ, કઈ કૉલમ, પ્રકાર, key, સંબંધ. (ડેટા નહીં — તે instance.)
- **પગલાં:** જરૂરિયાત → **ER diagram** → ટેબલ બનાવો → **PK, FK** → **Normalize** (3NF સુધી) → data type અને constraint → **index** → જરૂર હોય ત્યાં denormalize.

| સારી આદત | કેમ |
|---|---|
| એક ટેબલ = **એક વિષય** | ગોટાળો ન થાય |
| પૈસા `DECIMAL`, તારીખ `DATE` | ગણતરી સાચી, સરખામણી સહેલી |
| નાનો યોગ્ય પ્રકાર (`TINYINT`, `VARCHAR(50)`) | જગ્યા અને ઝડપ |
| FK પર **index** | JOIN ઝડપી |
| એકસરખાં નામ (`student_id`) | સમજાય |
| ગુજરાતી લખાણ માટે **`utf8mb4`** | અક્ષર ન બગડે |

- **Star / Snowflake schema** = Data Warehouse ની ડિઝાઇન (જુઓ Data Analytics વિભાગ).

## ટ્રિક
- **"M:N હંમેશા નવું ટેબલ"**; **"1:N → N વાળામાં FK"** (બાળક પાસે પિતાનું નામ).
- ટેબલની ન્યૂનતમ સંખ્યા પૂછે: strong entity + M:N સંબંધ + multivalued + weak entity ગણો.
- **ડબલ = નબળું કે ઘણું** (ડબલ લંબચોરસ = weak, ડબલ લંબગોળ = multivalued). **તૂટક = Derived**.

## ઉદાહરણ
**ઉદાહરણ 1:** ડૉક્ટર અને દર્દી: એક ડૉક્ટર ઘણા દર્દી, એક દર્દી ઘણા ડૉક્ટર. કેટલાં ટેબલ? → 2 + 1 = **3**

**ઉદાહરણ 2:** કર્મચારીના 3 મોબાઇલ નંબર. → **Multivalued** → અલગ ટેબલ `(emp_id, phone)`

**ઉદાહરણ 3:** "કુલ ગુણ" — વિષયના ગુણ પરથી ગણાય. કયો attribute? → **Derived** (તૂટક લંબગોળ)

**ઉદાહરણ 4:** ઓર્ડર (order_id) અને ઓર્ડરની વસ્તુ (line no 1, 2, 3 — ઓર્ડર વગર અર્થ નહીં). line item? → **Weak entity**; key = `(order_id, line_no)`
