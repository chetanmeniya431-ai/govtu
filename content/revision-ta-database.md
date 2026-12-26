---
title_gu: ડેટાબેઝ — છેલ્લી રિવિઝન
title_en: Databases — Last-minute Revision
---

દરેક પ્રકરણના મુખ્ય મુદ્દા અને ટ્રિક, એક જ પાના પર. કંઈ યાદ ન આવે તો પ્રકરણનું શીર્ષક દબાવી આખું પાનું વાંચો.

### 1. [DBMS અને RDBMS ના પાયા](/ta-database/dbms-basics)

| સ્તર | કોણ જુએ | શું |
|---|---|---|
| **External (View)** | વપરાશકર્તા | પોતાનો ભાગ — ક્લાર્ક, અધિકારી જુદું જુએ |
| **Conceptual (Logical)** | DBA, developer | આખું માળખું: ટેબલ, સંબંધ |
| **Internal (Physical)** | સિસ્ટમ | ડિસ્ક પર કેવી રીતે સચવાયું, index |

- **Degree = Down નહીં, Column; Cardinality = Count of rows.** "**D**egree → કૉલમ, **C**ardinality → હાર (**C**ount)".
- **Schema = ખાલી ફોર્મ; Instance = ભરેલું ફોર્મ.**
- સ્તર ઉપરથી: **"E-C-I"** (External, Conceptual, Internal).
- "Relational model ના પિતા" → **E. F. Codd**. "ER model" → **Peter Chen (1976)**.

### 2. [NoSQL ડેટાબેઝ અને SQL vs NoSQL](/ta-database/nosql)

|  | **SQL (Relational)** | **NoSQL** |
|---|---|---|
| ગોઠવણી | ટેબલ | Document, Key-Value, Column, Graph |
| **Schema** | **નક્કી (Fixed)** | **લવચીક (Dynamic)** |
| **Scaling** | **Vertical** (મોટું મશીન) મુખ્યત્વે | **Horizontal** (વધુ મશીન — Sharding) |
| ભરોસો | **ACID** | **BASE** (ઘણામાં) |
| Join | મજબૂત | ઓછા / નહીં — સાથે જ રાખો (**Embed**) |
| ભાષા | **SQL** (પ્રમાણિત) | દરેકની જુદી |
| ક્યારે | બેંક, પગાર, હિસાબ — **ચોકસાઈ** | Social media, IoT, catalog — **ઝડપ અને કદ** |
| ઉદાહરણ | MySQL, Oracle, PostgreSQL | MongoDB, Redis, Cassandra |

- **4 પ્રકાર: "K-D-C-G"** — Key-value (Redis), Document (MongoDB), Column (Cassandra), Graph (Neo4j).
- **"સંબંધ જ મહત્વનો" (મિત્રના મિત્ર) → Graph**. "**પૈસા**" → SQL (ACID).
- **SQL = ઉપર વધો (Up), NoSQL = બાજુમાં વધો (Out).**
- NoSQL નો અર્થ "SQL નહીં" **નહીં**, પણ "**Not Only SQL**".

### 3. [ડેટા મોડેલિંગ અને ER ડાયાગ્રામ](/ta-database/data-modelling)

|  | ઉદાહરણ | ટેબલમાં કેવી રીતે |
|---|---|---|
| **1 : 1** | માણસ – આધાર નંબર | એકની key બીજામાં (unique) |
| **1 : N** | વિભાગ – કર્મચારી | **"N" બાજુ** foreign key |
| **M : N** | વિદ્યાર્થી – વિષય | **ત્રીજું (Junction) ટેબલ** — બંનેની key |

- **લંબચોરસ** ▭ = **Entity** · **ડબલ લંબચોરસ** = **Weak entity** (પોતાની key નથી) · **લંબગોળ** ⬭ = **Attribute** · **નીચે લીટીવાળો** લંબગોળ = **Key attribute** · **ડબલ લંબગોળ** = **Multivalued** (ઘણા ફોન નંબર) · **તૂટક લંબગોળ** = **Derived** (જન્મતારીખ પરથી **ઉંમર**) · **હીરો** ◇ = **Relationship** · ડબલ લીટી = **Total participation** (બધાએ ભાગ લેવો જ)
- **"M:N હંમેશા નવું ટેબલ"**; **"1:N → N વાળામાં FK"** (બાળક પાસે પિતાનું નામ).
- ટેબલની ન્યૂનતમ સંખ્યા પૂછે: strong entity + M:N સંબંધ + multivalued + weak entity ગણો.
- **ડબલ = નબળું કે ઘણું** (ડબલ લંબચોરસ = weak, ડબલ લંબગોળ = multivalued). **તૂટક = Derived**.

### 4. [નૉર્મલાઇઝેશન (1NF, 2NF, 3NF, BCNF)](/ta-database/normalization)

|  | શરત | શું દૂર થાય |
|---|---|---|
| **1NF** | દરેક ખાને **એક જ કિંમત (Atomic)** | Multivalued / repeating group |
| **2NF** | 1NF + **Partial dependency નહીં** | non-key કૉલમ key ના **ભાગ** પર આધાર |
| **3NF** | 2NF + **Transitive dependency નહીં** | non-key → non-key |
| **BCNF** | દરેક `X → Y` માં **X superkey** હોય | 3NF ની છટકબારી |
| **4NF** | **Multivalued dependency** નહીં |  |
| **5NF** | **Join dependency** નહીં |  |

- **1 = એક કિંમત, 2 = આખી key, 3 = બીજા પર આધાર નહીં, BCNF = ડાબે હંમેશા superkey.**
- **"Partial → 2NF, Transitive → 3NF"** — સીધો જવાબ.
- ઊંચી NF માં → નીચેની બધી **આપમેળે**: BCNF ⇒ 3NF ⇒ 2NF ⇒ 1NF.
- **બે જ attribute વાળું ટેબલ હંમેશા BCNF માં.**

### 5. [કી અને નિયમો (Keys, Constraints & Integrity)](/ta-database/keys-constraints)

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

- **Super ⊇ Candidate ⊇ Primary.** "Super = મોટું ટોળું, Candidate = ઉમેદવાર, Primary = ચૂંટાયેલો, Alternate = હારેલો ઉમેદવાર".
- **PK: એક જ, NULL નહીં. Unique: ઘણી, NULL ચાલે.**
- FK હંમેશા **child** (N બાજુ) માં.
- "PK NULL ન હોય" → **Entity integrity**; "FK મેળ ખાય" → **Referential integrity**.

### 6. [SQL આદેશ — DDL, DML, DCL, TCL](/ta-database/sql-commands)

| જૂથ | પૂરું નામ | આદેશ | શું બદલાય |
|---|---|---|---|
| **DDL** | Data **Definition** Language | **CREATE, ALTER, DROP, TRUNCATE, RENAME** | **માળખું** |
| **DML** | Data **Manipulation** Language | **INSERT, UPDATE, DELETE**, MERGE | **ડેટા** |
| **DQL** | Data **Query** Language | **SELECT** | કંઈ નહીં |
| **DCL** | Data **Control** Language | **GRANT, REVOKE** | **છૂટ** |
| **TCL** | **Transaction Control** Language | **COMMIT, ROLLBACK, SAVEPOINT** | વ્યવહાર પાકો/રદ |

- **DDL = "ઘર બનાવો-તોડો" (C-A-D-T-R)**, **DML = "સામાન મૂકો-બદલો-કાઢો" (I-U-D)**, **DCL = "ચાવી આપો-લો" (G-R)**, **TCL = "પાકું-રદ" (C-R-S)**.
- **ALTER = માળખું બદલે; UPDATE = ડેટા બદલે.** સૌથી વધુ ફસાવનારું.
- **TRUNCATE DDL છે**, DML નહીં.
- CHAR = ચોરસ ખાનું (ખાલી જગ્યા ભરાય), VARCHAR = રબર.

### 7. [SQL ક્વેરી અને ફંક્શન (SELECT, GROUP BY, HAVING)](/ta-database/sql-queries-functions)

|  | WHERE | HAVING |
|---|---|---|
| કોને ગાળે | **હાર** | **જૂથ (Group)** |
| ક્યારે | GROUP BY **પહેલાં** | GROUP BY **પછી** |
| Aggregate (SUM, COUNT) | **ન ચાલે** | **ચાલે** |

- Execution: **"ફ્રોમ–વ્હેર–ગ્રુપ–હેવિંગ–સિલેક્ટ–ઓર્ડર"**. તેથી SELECT નું alias **WHERE માં ન ચાલે**, ORDER BY માં ચાલે.
- "**જૂથ પર શરત**" → HAVING. "**હાર પર શરત**" → WHERE.
- NULL સાથે **કોઈ પણ ગણતરી = NULL** (`5 + NULL = NULL`).
- ORDER BY default = **ASC** (ચડતો).

### 8. [JOIN અને VIEW](/ta-database/joins-views)

| JOIN | શું આવે | અહીં કેટલી હાર |
|---|---|---|
| **INNER JOIN** | ફક્ત **મેળ ખાતી** | **3** (1, 2, 3) |
| **LEFT JOIN** | **ડાબાની બધી** + જમણાની મેળવાળી (નહીં તો NULL) | **4** (Dev, NULL) |
| **RIGHT JOIN** | **જમણાની બધી** + ડાબાની મેળવાળી | **4** (NULL, FIN) |
| **FULL OUTER JOIN** | **બંનેની બધી** | **5** |
| **CROSS JOIN** | દરેક × દરેક (**Cartesian product**) | 4 × 3 = **12** |
| **SELF JOIN** | ટેબલ પોતાની સાથે | કર્મચારી – મેનેજર |
| **NATURAL JOIN** | સરખા **નામ**ની કૉલમ પર આપમેળે | 3 |

- **INNER = બંનેમાં હોય; LEFT = ડાબો આખો; RIGHT = જમણો આખો; FULL = બધું.**
- હારની ગણતરી: LEFT = INNER + ડાબાની **મેળ વગરની**. FULL = INNER + ડાબાની + જમણાની મેળ વગરની.
- **NULL ક્યારેય NULL સાથે મેળ ખાતું નથી** (`NULL = NULL` સાચું નથી).
- CROSS = **ગુણાકાર**. `FROM a, b` (WHERE વગર) = CROSS JOIN.

### 9. [સ્ટોર્ડ પ્રોસિજર, ફંક્શન, ટ્રિગર, કર્સર](/ta-database/procedures-triggers-cursors)

|  | **Stored Procedure** | **Function (UDF)** |
|---|---|---|
| બોલાવવું | **`CALL proc()`** (SQL Server: EXEC) | **SELECT ની અંદર**: `SELECT tax(500)` |
| જવાબ | **0 કે વધુ** (OUT parameter) | **એક કિંમત ફરજિયાત** (`RETURN`) |
| ડેટા બદલાય | **હા** (INSERT, UPDATE) | સામાન્ય રીતે **ના** |
| Transaction | વાપરી શકાય | ના |
| Parameter | **IN, OUT, INOUT** | ફક્ત IN |

- **Procedure = "કામ કરો" (CALL); Function = "જવાબ આપો" (RETURN); Trigger = "આપમેળે".**
- "**આપમેળે / automatically on INSERT**" → Trigger. "**હાર-હાર**" → Cursor.
- Cursor ક્રમ: **"D-O-F-C"** (Declare, Open, Fetch, Close).
- **INSERT ને OLD ન હોય, DELETE ને NEW ન હોય.**

### 10. [ટ્રાન્ઝેક્શન અને ACID](/ta-database/transactions-acid)

|  | અર્થ | ઉદાહરણ | કોણ સંભાળે |
|---|---|---|---|
| **A — Atomicity** | **બધું કે કંઈ નહીં** | કપાય **અને** જમા, બંને | Transaction manager (Undo log) |
| **C — Consistency** | પહેલાં અને પછી **નિયમ સચવાય** | કુલ રકમ સરખી રહે | Constraints + એપ |
| **I — Isolation** | સાથે ચાલતા વ્યવહાર **એકબીજાને ન નડે** | બે જણ છેલ્લી ટિકિટ ન લે | Concurrency control |
| **D — Durability** | COMMIT પછી **કાયમ**, વીજળી જાય તો પણ | "સફળ" દેખાયું → રહેશે જ | **Redo log / WAL** |

| સ્તર | Dirty | Non-repeatable | Phantom |
|---|---|---|---|
| **Read Uncommitted** | શક્ય | શક્ય | શક્ય |
| **Read Committed** | ✗ | શક્ય | શક્ય |
| **Repeatable Read** | ✗ | ✗ | શક્ય |
| **Serializable** | ✗ | ✗ | ✗ |

- **A-C-I-D = "બધું-કે-કંઈ-નહીં, નિયમ, અલગ, કાયમ".**
- "વીજળી ગઈ પણ ડેટા રહ્યો" → **D**. "અડધું કામ રદ" → **A**. "બે જણ સાથે" → **I**.
- Isolation ક્રમમાં દરેક સ્તર **એક ગોટાળો વધુ** રોકે: Dirty → Non-repeatable → Phantom.
- **S+S ચાલે, બાકી કંઈ નહીં.**

### 11. [ઇન્ડેક્સિંગ (Indexing Strategies)](/ta-database/indexing)

|  | **Clustered Index** | **Non-clustered (Secondary)** |
|---|---|---|
| ડેટાની ગોઠવણી | **ડેટા જ આ ક્રમમાં** ડિસ્ક પર | અલગ યાદી → ડેટા તરફ ઇશારો |
| ટેબલમાં કેટલા | **એક જ** | ઘણા |
| સરખામણી | **શબ્દકોશ** (ડેટા પોતે ક્રમમાં) | પુસ્તકની **અનુક્રમણિકા** |
| ઝડપ | Range શોધ માટે ઉત્તમ | વધારાનું એક પગલું (Lookup) |
| MySQL InnoDB | **Primary Key આપમેળે** | બીજા બધા |

- **Clustered = "ડેટા પોતે ગોઠવાયો" → એક જ શક્ય.**
- **B+ = "+ એટલે leaf જોડાયેલા" → Range.** Hash = ફક્ત બરાબર.
- "**વાંચવું ઝડપી, લખવું ધીમું**" = index ની કિંમત.
- `WHERE YEAR(dob) = 2000` → index **ન વપરાય** (function લાગ્યું) → `dob BETWEEN '2000-01-01' AND '2000-12-31'`.

### 12. [ક્વેરી ઑપ્ટિમાઇઝેશન (Query Optimization)](/ta-database/query-optimization)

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

- પહેલું પગલું હંમેશા: **EXPLAIN**. "ALL" દેખાય → **index**.
- **"કૉલમ પર function ન લગાવો"** — index નકામો થાય.
- **WHERE વહેલું, SELECT સાંકડું, JOIN પર index.**
- ઉપાયનો ક્રમ: **Query સુધારો → Index → Cache → હાર્ડવેર** (છેલ્લે).

### 13. [ડેટાબેઝ એડમિનિસ્ટ્રેશન — સુરક્ષા, Backup, Recovery](/ta-database/administration-security-backup)
- **SQL Injection** (`' OR '1'='1`) = **Prepared statement / Parameterized query**, input validation · વધારે અધિકાર = **Least Privilege**, **RBAC** (Role), અલગ user · ચોરી (ડિસ્ક) = **TDE** (Transparent Data Encryption — **at rest**) · વચ્ચે સાંભળવું = **TLS** (**in transit**) · અંદરના માણસ = **Audit log**, **Data Masking** (આધાર XXXX-1234), Separation of duties · નબળો પાસવર્ડ = મજબૂત નીતિ, default ખાતાં બંધ · સીધો ઇન્ટરનેટ = Private network, Firewall; 3306 / 5432 બહાર ન ખોલો
- **I = છેલ્લા ગમે તે પછી, D = છેલ્લા Full પછી.** "**D** = **D**eep ભેગું થતું જાય".
- **Backup ઝડપી → Incremental; Restore ઝડપી → Full** (પછી Differential).
- **RP-O = Point = ડેટા; RT-O = Time = સમય.**
- "Restore કરી જોયું ન હોય તેવું backup = backup નથી".

### 14. [CAP થિયરમ (Distributed Database)](/ta-database/cap-theorem)

|  | અર્થ | સાદું |
|---|---|---|
| **C — Consistency** | દરેક વાંચનને **સૌથી તાજો** ડેટા | બધે સરખું |
| **A — Availability** | દરેક વિનંતીને **જવાબ મળે** (તાજો હોય કે ન હોય) | હંમેશા ચાલુ |
| **P — Partition Tolerance** | node વચ્ચે **નેટવર્ક તૂટે** તો પણ સિસ્ટમ ચાલે | તૂટવું સહન કરે |

- **C-A-P = "Correct, Always-on, Partition"** — ત્રણમાંથી બે.
- **"ખોટો જવાબ કરતાં 'પછી આવો' સારું" → CP (બેંક)**. **"જૂનો જવાબ ચાલે, પણ જવાબ તો આપો" → AP (like, cart)**.
- "Distributed + CA" વિકલ્પ → વ્યવહારમાં **શક્ય નથી**.
