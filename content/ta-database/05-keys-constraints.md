---
title_gu: કી અને નિયમો (Keys, Constraints & Integrity)
title_en: Tables, Keys, Constraints and Integrity
section: ta-database
order: 5
marks_weight: 5
---

## આ શું છે?
- **Key (કી)** = એવી કૉલમ (કે કૉલમો) જે હારને **અજોડ રીતે ઓળખે** — ગામમાં ઘણા રમેશ, પણ **રેશનકાર્ડ નંબર** એક જ.
- **Constraint (કન્સ્ટ્રેઇન્ટ)** = ડેટા પર **નિયમ** — "ઉંમર 18 થી ઓછી ન હોય".
- **Integrity (અખંડિતતા)** = ડેટા **સાચો અને સુસંગત** રહે.

## નિયમ
### 1. Key ના પ્રકાર (અગત્યનું)
ટેબલ: `employee(emp_id, aadhaar_ref, email, name, dept_id)`

| Key | અર્થ | ઉદાહરણ |
|---|---|---|
| **Super Key** | અજોડ ઓળખે એવું **કોઈ પણ** જૂથ (વધારાની કૉલમ સાથે પણ) | {emp_id}, {emp_id, name} |
| **Candidate Key** | **ન્યૂનતમ** super key | emp_id, aadhaar_ref, email |
| **Primary Key (PK)** | candidate માંથી **પસંદ કરેલી એક** | emp_id |
| **Alternate Key** | candidate પણ PK ન બની | aadhaar_ref, email |
| **Foreign Key (FK)** | **બીજા ટેબલની** PK તરફ ઇશારો | dept_id |
| **Composite Key** | **બે કે વધુ** કૉલમ મળીને | (roll, sub_code) |
| **Unique Key** | અજોડ, પણ **NULL ચાલે** | email |
| **Surrogate Key** | અર્થ વગરનો બનાવેલો નંબર | AUTO_INCREMENT, UUID |

### 2. Primary vs Unique vs Foreign

| | **Primary** | **Unique** | **Foreign** |
|---|---|---|---|
| NULL | **ના** | **હા** (MySQL, PostgreSQL માં ઘણા; SQL Server માં એક) | હા |
| ટેબલમાં કેટલી | **1** | ઘણી | ઘણી |
| પુનરાવર્તન | ના | ના | **હા** |
| Index | **Clustered** (default) | Non-clustered | સામાન્ય રીતે હાથે |

### 3. Constraints

```sql
CREATE TABLE employee (
    emp_id   INT          PRIMARY KEY,
    email    VARCHAR(100) UNIQUE,
    name     VARCHAR(60)  NOT NULL,
    age      INT          CHECK (age >= 18),
    city     VARCHAR(40)  DEFAULT 'Gandhinagar',
    dept_id  INT,
    FOREIGN KEY (dept_id) REFERENCES department(dept_id)
        ON DELETE SET NULL ON UPDATE CASCADE
);
```

| Constraint | કામ |
|---|---|
| **NOT NULL** | ખાલી ન રહે |
| **UNIQUE** | બે વાર ન આવે |
| **PRIMARY KEY** | NOT NULL + UNIQUE |
| **FOREIGN KEY** | બીજા ટેબલમાં હોવું જ જોઈએ |
| **CHECK** | શરત |
| **DEFAULT** | ન આપો તો આ |

### 4. Integrity ના પ્રકાર

| પ્રકાર | નિયમ | કેવી રીતે |
|---|---|---|
| **Entity Integrity** | **PK કદી NULL નહીં** | PRIMARY KEY |
| **Referential Integrity** | FK = બીજા ટેબલની **હયાત** PK, અથવા **NULL** | FOREIGN KEY |
| **Domain Integrity** | કિંમત સાચા પ્રકાર/મર્યાદામાં | data type, CHECK |
| **User-defined** | સંસ્થાનો નિયમ | CHECK, Trigger |

### 5. Parent કાઢો તો child નું શું? (ON DELETE)

| વિકલ્પ | અસર |
|---|---|
| **CASCADE** | child હારો **પણ કાઢો** |
| **SET NULL** | FK **NULL** કરો |
| **SET DEFAULT** | મૂળ કિંમત |
| **RESTRICT / NO ACTION** | **કાઢવા ન દો** (default) |

### 6. Super key ની ગણતરી
- n attribute, એક candidate key (1 કૉલમ) → super key = **2ⁿ⁻¹**. બે candidate (A, B — જુદી) → 2ⁿ⁻¹ + 2ⁿ⁻¹ − 2ⁿ⁻².

## ટ્રિક
- **Super ⊇ Candidate ⊇ Primary.** "Super = મોટું ટોળું, Candidate = ઉમેદવાર, Primary = ચૂંટાયેલો, Alternate = હારેલો ઉમેદવાર".
- **PK: એક જ, NULL નહીં. Unique: ઘણી, NULL ચાલે.**
- FK હંમેશા **child** (N બાજુ) માં.
- "PK NULL ન હોય" → **Entity integrity**; "FK મેળ ખાય" → **Referential integrity**.

## ઉદાહરણ
**ઉદાહરણ 1:** R(A, B, C, D), candidate key ફક્ત A. Super key કેટલી? → 2³ = **8**

**ઉદાહરણ 2:** R(A, B, C, D), candidate keys A અને B. Super key? → 8 + 8 − 4 = **12**

**ઉદાહરણ 3:** કર્મચારીમાં dept_id = 99 નાખ્યું, પણ department માં 99 નથી. → **Referential integrity** ભંગ → ભૂલ

**ઉદાહરણ 4:** વિભાગ કાઢો તો તેના કર્મચારી ન જાય, ફક્ત વિભાગ ખાલી થાય. → **ON DELETE SET NULL**
