---
title_gu: નૉર્મલાઇઝેશન (1NF, 2NF, 3NF, BCNF)
title_en: Normalization
section: ta-database
order: 4
marks_weight: 5
---

## આ શું છે?
- એક જ વાત **વારંવાર** લખવાથી ગોટાળો થાય: શિક્ષકનો ફોન 50 હારમાં લખ્યો, બદલાયો તો 49 માં સુધારવાનું ભૂલાય.
- **Normalization (નૉર્મલાઇઝેશન)** = ટેબલને **નાના ટેબલમાં વહેંચી** પુનરાવર્તન (Redundancy) અને ગોટાળા (Anomaly) દૂર કરવા.
- **Functional Dependency (FD)** `A → B` = "A ખબર હોય તો B **નક્કી**". ઉદાહરણ: રોલ નંબર → નામ. (નામ → રોલ નંબર **નહીં**: બે રમેશ હોઈ શકે.)

## નિયમ
### 1. ત્રણ ગોટાળા (Anomalies)

| | શું થાય |
|---|---|
| **Insertion** | વિદ્યાર્થી વગર નવો વિષય ઉમેરી ન શકાય |
| **Update** | શિક્ષકનો ફોન 50 જગ્યાએ બદલવો પડે |
| **Deletion** | છેલ્લો વિદ્યાર્થી કાઢો → વિષયની વિગત પણ જાય |

### 2. Normal Forms (ક્રમવાર — ગોખો)

| | શરત | શું દૂર થાય |
|---|---|---|
| **1NF** | દરેક ખાને **એક જ કિંમત (Atomic)** | Multivalued / repeating group |
| **2NF** | 1NF + **Partial dependency નહીં** | non-key કૉલમ key ના **ભાગ** પર આધાર |
| **3NF** | 2NF + **Transitive dependency નહીં** | non-key → non-key |
| **BCNF** | દરેક `X → Y` માં **X superkey** હોય | 3NF ની છટકબારી |
| **4NF** | **Multivalued dependency** નહીં | |
| **5NF** | **Join dependency** નહીં | |

- **2NF નો પ્રશ્ન ફક્ત Composite key હોય ત્યારે જ.** Key એક જ કૉલમની → આપમેળે 2NF.
- **3NF:** `X → A` માં X superkey **અથવા** A prime attribute (કોઈ candidate key નો ભાગ). BCNF માં બીજી છૂટ **નથી** → **BCNF વધુ કડક**.
- યાદ રાખવાનું સૂત્ર: દરેક કૉલમ **key પર** (1NF), **આખી key પર** (2NF), **ફક્ત key પર** (3NF) આધાર રાખે.

### 3. એક ઉદાહરણથી આખું

`(roll, sub_code, stu_name, sub_name, teacher, teacher_phone, marks)` — key = **(roll, sub_code)**

| FD | પ્રકાર |
|---|---|
| roll → stu_name | **Partial** (key નો ભાગ) → 2NF તૂટે |
| sub_code → sub_name, teacher | **Partial** |
| teacher → teacher_phone | **Transitive** → 3NF તૂટે |
| (roll, sub_code) → marks | પૂરી ✔ |

**3NF પછી 4 ટેબલ:**
- `student(roll, stu_name)`
- `subject(sub_code, sub_name, teacher)`
- `teacher(teacher, teacher_phone)`
- `result(roll, sub_code, marks)`

### 4. Candidate Key શોધવી — Closure (X⁺)
- **X⁺** = X પરથી મળતા **બધા** attribute. X⁺ = આખું ટેબલ → X superkey; સૌથી નાનું → **Candidate key**.
- R(A, B, C, D), FD: A → B, B → C, C → D → A⁺ = {A, B, C, D} → **A key**.
- શોર્ટકટ: જે attribute **કોઈ FD ની જમણી બાજુ આવતો નથી**, તે **દરેક key માં હોય જ**.

### 5. Decomposition (તોડવાના) બે ગુણ
- **Lossless join** — ફરી જોડો તો **મૂળ જ** મળે (ફરજિયાત): બંનેનો સામાન્ય attribute **એકમાં key** હોય.
- **Dependency preserving** — FD સચવાય. **3NF હંમેશા બંને આપે; BCNF માં dependency ક્યારેક ન સચવાય.**

### 6. Denormalization
- **ઝડપ માટે** જાણી જોઈને પુનરાવર્તન (ઓછા join) — રિપોર્ટ, **Data Warehouse**. વાંચવું ઝડપી, લખવું મોંઘું.

### 7. Armstrong ના નિયમ (Axioms)
**Reflexivity** (Y ⊆ X → X → Y) · **Augmentation** (X → Y → XZ → YZ) · **Transitivity** (X → Y, Y → Z → X → Z).

## ટ્રિક
- **1 = એક કિંમત, 2 = આખી key, 3 = બીજા પર આધાર નહીં, BCNF = ડાબે હંમેશા superkey.**
- **"Partial → 2NF, Transitive → 3NF"** — સીધો જવાબ.
- ઊંચી NF માં → નીચેની બધી **આપમેળે**: BCNF ⇒ 3NF ⇒ 2NF ⇒ 1NF.
- **બે જ attribute વાળું ટેબલ હંમેશા BCNF માં.**

## ઉદાહરણ
**ઉદાહરણ 1:** ટેબલમાં `phone` ખાને "98250…, 97123…" બે નંબર. કઈ NF તૂટી? → **1NF**

**ઉદાહરણ 2:** Key (emp_id, project_id); emp_id → emp_name. કઈ NF સુધી? → Partial છે → **1NF** માં (2NF માં નહીં)

**ઉદાહરણ 3:** `(emp_id, dept_id, dept_name)`, emp_id → dept_id, dept_id → dept_name. → Transitive → **2NF માં, 3NF માં નહીં**

**ઉદાહરણ 4:** R(A, B, C, D, E), AB → C, C → D, D → E. Candidate key?
- A, B જમણે ક્યાંય નથી → key માં હોય જ. (AB)⁺ = ABCDE → **AB**

**ઉદાહરણ 5:** R(A, B, C), AB → C, C → B. કઈ NF? → keys: AB, AC → B prime છે → **3NF માં છે, BCNF માં નહીં** (C superkey નથી)
