---
title_gu: ટ્રાન્ઝેક્શન અને ACID
title_en: Transactions, ACID Properties and Concurrency
section: ta-database
order: 10
marks_weight: 4
---

## આ શું છે?
- **Transaction (વ્યવહાર)** = એકસાથે ગણાતાં કામોનો **અતૂટ સમૂહ** — **કાં બધું, કાં કંઈ નહીં**.
- ઉદાહરણ: મારા ખાતામાંથી ₹500 કપાય **અને** તમારામાં જમા થાય. વચ્ચે વીજળી જાય તો? બંને **રદ** — પૈસા હવામાં ન રહે.

## નિયમ
### 1. ACID (અગત્યનું)

| | અર્થ | ઉદાહરણ | કોણ સંભાળે |
|---|---|---|---|
| **A — Atomicity** | **બધું કે કંઈ નહીં** | કપાય **અને** જમા, બંને | Transaction manager (Undo log) |
| **C — Consistency** | પહેલાં અને પછી **નિયમ સચવાય** | કુલ રકમ સરખી રહે | Constraints + એપ |
| **I — Isolation** | સાથે ચાલતા વ્યવહાર **એકબીજાને ન નડે** | બે જણ છેલ્લી ટિકિટ ન લે | Concurrency control |
| **D — Durability** | COMMIT પછી **કાયમ**, વીજળી જાય તો પણ | "સફળ" દેખાયું → રહેશે જ | **Redo log / WAL** |

### 2. Transaction ની સ્થિતિ (States)
**Active → Partially Committed → Committed → Terminated** · ભૂલ થાય તો **Active/Partially Committed → Failed → Aborted (Rollback)** → ફરી શરૂ કે બંધ.

### 3. સાથે ચાલે ત્યારે ગોટાળા (Problems)

| ગોટાળો | શું થાય |
|---|---|
| **Dirty Read** | બીજાનો **commit ન થયેલો** ડેટા વાંચ્યો, પછી તે રદ થયો |
| **Non-repeatable Read** | એક જ હાર બે વાર વાંચી, **કિંમત બદલાઈ** (UPDATE) |
| **Phantom Read** | એક જ query બે વાર, **નવી હાર** આવી (INSERT) |
| **Lost Update** | બંનેએ લખ્યું, એકનું **ખોવાયું** |

### 4. Isolation Levels (કોષ્ટક ગોખો)

| સ્તર | Dirty | Non-repeatable | Phantom |
|---|---|---|---|
| **Read Uncommitted** | શક્ય | શક્ય | શક્ય |
| **Read Committed** | ✗ | શક્ય | શક્ય |
| **Repeatable Read** | ✗ | ✗ | શક્ય |
| **Serializable** | ✗ | ✗ | ✗ |

- ઉપરથી નીચે: **સુરક્ષા વધે, ઝડપ ઘટે**. Default: **MySQL (InnoDB) = Repeatable Read**; Oracle, PostgreSQL, SQL Server = **Read Committed**.

### 5. Lock (તાળું)

| | **Shared (S)** — વાંચવા | **Exclusive (X)** — લખવા |
|---|---|---|
| સાથે S? | **હા** | ના |
| સાથે X? | ના | ના |

- **2PL (Two-Phase Locking):** પહેલાં ફક્ત **તાળાં લો (Growing)**, પછી ફક્ત **છોડો (Shrinking)** → **Serializability** ની ખાતરી (deadlock થઈ શકે). **Strict 2PL** = X તાળાં commit સુધી.
- **Deadlock** = A પાસે 1, જોઈએ 2; B પાસે 2, જોઈએ 1 → બંને કાયમ રાહ. ઉકેલ: **Wait-for graph** માં ચક્ર શોધો, એકને **victim** બનાવી rollback; **Wait-Die / Wound-Wait**; તાળાં **એક જ ક્રમમાં** લો.
- **MVCC** = દરેકને પોતાના સમયનું version → "વાંચનાર લખનારને **રોકે નહીં**" (PostgreSQL, InnoDB, Oracle).
- **Optimistic** (ઝઘડો ઓછો; અંતે version તપાસો) vs **Pessimistic** (પહેલેથી તાળું: `SELECT … FOR UPDATE`).

### 6. Schedule અને Serializability
- **Serial** = એક પછી એક · **Conflict serializable** = conflict ક્રમ બદલ્યા વગર serial બની શકે → **Precedence graph માં ચક્ર નહીં**.
- **Conflict** = **જુદા** transaction, **એક જ** ડેટા, ઓછામાં ઓછું **એક write** (R-W, W-R, W-W).
- **2-Phase Commit (2PC)** = ઘણા ડેટાબેઝમાં: **Prepare (મત)** → **Commit** (જુદું — 2PL સાથે ભેળવતા નહીં).

## ટ્રિક
- **A-C-I-D = "બધું-કે-કંઈ-નહીં, નિયમ, અલગ, કાયમ".**
- "વીજળી ગઈ પણ ડેટા રહ્યો" → **D**. "અડધું કામ રદ" → **A**. "બે જણ સાથે" → **I**.
- Isolation ક્રમમાં દરેક સ્તર **એક ગોટાળો વધુ** રોકે: Dirty → Non-repeatable → Phantom.
- **S+S ચાલે, બાકી કંઈ નહીં.**

## ઉદાહરણ
**ઉદાહરણ 1:** ATM માંથી પૈસા નીકળતાં વીજળી ગઈ; ખાતામાંથી કપાયેલી રકમ પાછી આવી. કયો ગુણ? → **Atomicity**

**ઉદાહરણ 2:** T1 એ balance 500 → 300 કર્યું (commit નથી). T2 એ 300 વાંચ્યું. T1 rollback. → **Dirty Read**

**ઉદાહરણ 3:** સવારે "બાકી સીટ" query → 10; એ જ transaction માં ફરી → 11 (નવી હાર). → **Phantom Read** → Serializable

**ઉદાહરણ 4:** r1(A) w2(A) w1(A) — conflict serializable? → T1 → T2 (r1–w2) અને T2 → T1 (w2–w1) → **ચક્ર → ના**
