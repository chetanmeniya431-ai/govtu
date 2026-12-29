---
title_en: Databases — Last-minute Revision
---

The main points and tricks of every chapter on one page. If you cannot recall something, press the chapter title and read the full page.

### 1. [DBMS and RDBMS Basics](/ta-database/dbms-basics)

| Level | Who sees it | What |
|---|---|---|
| **External (View)** | User | Their own part — clerk and officer see different things |
| **Conceptual (Logical)** | DBA, developer | The whole structure: tables, relations |
| **Internal (Physical)** | System | How it is stored on disk, index |

- **Degree = number of columns; Cardinality = Count of rows.** "**D**egree → columns, **C**ardinality → rows (**C**ount)".
- **Schema = empty form; Instance = filled form.**
- Levels from the top: **"E-C-I"** (External, Conceptual, Internal).
- "Father of the Relational model" → **E. F. Codd**. "ER model" → **Peter Chen (1976)**.

### 2. [NoSQL Databases and SQL vs NoSQL](/ta-database/nosql)

|  | **SQL (Relational)** | **NoSQL** |
|---|---|---|
| Arrangement | Tables | Document, Key-Value, Column, Graph |
| **Schema** | **Fixed** | **Flexible (Dynamic)** |
| **Scaling** | Mainly **Vertical** (bigger machine) | **Horizontal** (more machines — Sharding) |
| Guarantee | **ACID** | **BASE** (in many) |
| Join | Strong | Few / none — keep together (**Embed**) |
| Language | **SQL** (standard) | Each its own |
| When | Bank, salary, accounts — **accuracy** | Social media, IoT, catalog — **speed and size** |
| Examples | MySQL, Oracle, PostgreSQL | MongoDB, Redis, Cassandra |

- **4 types: "K-D-C-G"** — Key-value (Redis), Document (MongoDB), Column (Cassandra), Graph (Neo4j).
- **"The relation itself matters" (friend of a friend) → Graph**. "**Money**" → SQL (ACID).
- **SQL = grow Up, NoSQL = grow sideways (Out).**
- NoSQL does **not** mean "no SQL", but "**Not Only SQL**".

### 3. [Data Modelling and ER Diagrams](/ta-database/data-modelling)

|  | Example | How in tables |
|---|---|---|
| **1 : 1** | Person – Aadhaar number | Key of one in the other (unique) |
| **1 : N** | Department – Employee | foreign key on the **"N" side** |
| **M : N** | Student – Subject | A **third (Junction) table** — keys of both |

- **Rectangle** ▭ = **Entity** · **Double rectangle** = **Weak entity** (no key of its own) · **Oval** ⬭ = **Attribute** · oval with an **underline** = **Key attribute** · **Double oval** = **Multivalued** (many phone numbers) · **Dashed oval** = **Derived** (**age** from the date of birth) · **Diamond** ◇ = **Relationship** · Double line = **Total participation** (all must take part)
- **"M:N always a new table"**; **"1:N → FK on the N side"** (the child carries the father's name).
- If the minimum number of tables is asked: count strong entities + M:N relations + multivalued + weak entities.
- **Double = weak or many** (double rectangle = weak, double oval = multivalued). **Dashed = Derived**.

### 4. [Normalization (1NF, 2NF, 3NF, BCNF)](/ta-database/normalization)

|  | Condition | What it removes |
|---|---|---|
| **1NF** | **Only one value (Atomic)** in each cell | Multivalued / repeating group |
| **2NF** | 1NF + **no Partial dependency** | non-key column depending on **part** of the key |
| **3NF** | 2NF + **no Transitive dependency** | non-key → non-key |
| **BCNF** | In every `X → Y`, **X is a superkey** | The loophole of 3NF |
| **4NF** | No **Multivalued dependency** |  |
| **5NF** | No **Join dependency** |  |

- **1 = one value, 2 = the whole key, 3 = no dependence on another, BCNF = always a superkey on the left.**
- **"Partial → 2NF, Transitive → 3NF"** — a direct answer.
- In a higher NF → all the lower ones **automatically**: BCNF ⇒ 3NF ⇒ 2NF ⇒ 1NF.
- **A table with only two attributes is always in BCNF.**

### 5. [Keys, Constraints & Integrity](/ta-database/keys-constraints)

| Key | Meaning | Example |
|---|---|---|
| **Super Key** | **Any** set that identifies uniquely (even with extra columns) | {emp_id}, {emp_id, name} |
| **Candidate Key** | A **minimal** super key | emp_id, aadhaar_ref, email |
| **Primary Key (PK)** | **The one chosen** from the candidates | emp_id |
| **Alternate Key** | A candidate that did not become the PK | aadhaar_ref, email |
| **Foreign Key (FK)** | Points to the PK of **another table** | dept_id |
| **Composite Key** | **Two or more** columns together | (roll, sub_code) |
| **Unique Key** | Unique, but **NULL is allowed** | email |
| **Surrogate Key** | A made-up number without meaning | AUTO_INCREMENT, UUID |

- **Super ⊇ Candidate ⊇ Primary.** "Super = the big crowd, Candidate = candidate, Primary = the elected one, Alternate = the candidate who lost".
- **PK: only one, no NULL. Unique: many, NULL allowed.**
- The FK is always in the **child** (N side).
- "PK is not NULL" → **Entity integrity**; "FK matches" → **Referential integrity**.

### 6. [SQL Commands — DDL, DML, DCL, TCL](/ta-database/sql-commands)

| Group | Full name | Commands | What changes |
|---|---|---|---|
| **DDL** | Data **Definition** Language | **CREATE, ALTER, DROP, TRUNCATE, RENAME** | **Structure** |
| **DML** | Data **Manipulation** Language | **INSERT, UPDATE, DELETE**, MERGE | **Data** |
| **DQL** | Data **Query** Language | **SELECT** | Nothing |
| **DCL** | Data **Control** Language | **GRANT, REVOKE** | **Permission** |
| **TCL** | **Transaction Control** Language | **COMMIT, ROLLBACK, SAVEPOINT** | Transaction confirmed/cancelled |

- **DDL = "build and break the house" (C-A-D-T-R)**, **DML = "put, change, remove the goods" (I-U-D)**, **DCL = "give and take the key" (G-R)**, **TCL = "confirm or cancel" (C-R-S)**.
- **ALTER = changes the structure; UPDATE = changes the data.** The biggest trap.
- **TRUNCATE is DDL**, not DML.
- CHAR = a fixed box (spaces are filled), VARCHAR = rubber.

### 7. [SQL Queries and Functions (SELECT, GROUP BY, HAVING)](/ta-database/sql-queries-functions)

|  | WHERE | HAVING |
|---|---|---|
| Filters what | **Rows** | **Groups** |
| When | **Before** GROUP BY | **After** GROUP BY |
| Aggregate (SUM, COUNT) | **Not allowed** | **Allowed** |

- Execution: **"From–Where–Group–Having–Select–Order"**. So an alias of SELECT **does not work in WHERE**, but works in ORDER BY.
- "**Condition on a group**" → HAVING. "**Condition on a row**" → WHERE.
- **Any calculation with NULL = NULL** (`5 + NULL = NULL`).
- ORDER BY default = **ASC** (ascending).

### 8. [JOIN and VIEW](/ta-database/joins-views)

| JOIN | What comes | How many rows here |
|---|---|---|
| **INNER JOIN** | Only the **matching** ones | **3** (1, 2, 3) |
| **LEFT JOIN** | **All of the left** + matching of the right (else NULL) | **4** (Dev, NULL) |
| **RIGHT JOIN** | **All of the right** + matching of the left | **4** (NULL, FIN) |
| **FULL OUTER JOIN** | **All of both** | **5** |
| **CROSS JOIN** | Each × each (**Cartesian product**) | 4 × 3 = **12** |
| **SELF JOIN** | A table with itself | Employee – Manager |
| **NATURAL JOIN** | Automatically on columns with the same **name** | 3 |

- **INNER = in both; LEFT = the whole left; RIGHT = the whole right; FULL = everything.**
- Counting rows: LEFT = INNER + **unmatched** of the left. FULL = INNER + unmatched of the left + unmatched of the right.
- **NULL never matches NULL** (`NULL = NULL` is not true).
- CROSS = **multiplication**. `FROM a, b` (without WHERE) = CROSS JOIN.

### 9. [Stored Procedures, Functions, Triggers, Cursors](/ta-database/procedures-triggers-cursors)

|  | **Stored Procedure** | **Function (UDF)** |
|---|---|---|
| To call | **`CALL proc()`** (SQL Server: EXEC) | **Inside SELECT**: `SELECT tax(500)` |
| Answer | **0 or more** (OUT parameter) | **One value is a must** (`RETURN`) |
| Changes data | **Yes** (INSERT, UPDATE) | Usually **no** |
| Transaction | Can be used | No |
| Parameter | **IN, OUT, INOUT** | Only IN |

- **Procedure = "do the work" (CALL); Function = "give the answer" (RETURN); Trigger = "by itself".**
- "**By itself / automatically on INSERT**" → Trigger. "**Row by row**" → Cursor.
- Cursor order: **"D-O-F-C"** (Declare, Open, Fetch, Close).
- **INSERT has no OLD, DELETE has no NEW.**

### 10. [Transactions and ACID](/ta-database/transactions-acid)

|  | Meaning | Example | Looked after by |
|---|---|---|---|
| **A — Atomicity** | **All or nothing** | Debit **and** credit, both | Transaction manager (Undo log) |
| **C — Consistency** | **Rules are kept** before and after | The total stays the same | Constraints + app |
| **I — Isolation** | Transactions at the same time **do not disturb each other** | Two people do not take the last ticket | Concurrency control |
| **D — Durability** | **Permanent** after COMMIT, even if power fails | "Success" was shown → it will stay | **Redo log / WAL** |

| Level | Dirty | Non-repeatable | Phantom |
|---|---|---|---|
| **Read Uncommitted** | Possible | Possible | Possible |
| **Read Committed** | ✗ | Possible | Possible |
| **Repeatable Read** | ✗ | ✗ | Possible |
| **Serializable** | ✗ | ✗ | ✗ |

- **A-C-I-D = "all-or-nothing, rules, separate, permanent".**
- "Power went but the data stayed" → **D**. "Half the work was cancelled" → **A**. "Two people together" → **I**.
- In order, each Isolation level stops **one more problem**: Dirty → Non-repeatable → Phantom.
- **S+S works, nothing else.**

### 11. [Indexing Strategies](/ta-database/indexing)

|  | **Clustered Index** | **Non-clustered (Secondary)** |
|---|---|---|
| Arrangement of data | **The data itself in this order** on disk | A separate list → points to the data |
| How many in a table | **Only one** | Many |
| Like | A **dictionary** (the data itself is in order) | The **index** of a book |
| Speed | Excellent for Range search | One extra step (Lookup) |
| MySQL InnoDB | **Primary Key automatically** | All others |

- **Clustered = "the data itself is arranged" → only one is possible.**
- **B+ = "+ means the leaves are joined" → Range.** Hash = only equal.
- "**Reading fast, writing slow**" = the price of an index.
- `WHERE YEAR(dob) = 2000` → index is **not used** (a function was applied) → `dob BETWEEN '2000-01-01' AND '2000-12-31'`.

### 12. [Query Optimization](/ta-database/query-optimization)

| ✗ Slow | ✔ Fast | Why |
|---|---|---|
| `SELECT *` | Only the needed columns | Less data, covering index |
| `WHERE YEAR(d) = 2026` | `d >= '2026-01-01' AND d < '2027-01-01'` | A function stops the index (**Non-SARGable**) |
| `LIKE '%shah'` | `LIKE 'shah%'` or Full-text | A `%` in front breaks the index |
| `HAVING city = 'Surat'` | `WHERE city = 'Surat'` | Filter before grouping |
| `UNION` | `UNION ALL` (if there are no duplicates) | Saves a sort |
| 100 queries in a loop (**N+1**) | One JOIN | Network trips |
| `OFFSET 100000` | `WHERE id > last_id LIMIT 20` (Keyset) | Skipped rows need not be read |
| Correlated subquery | JOIN | Does not run row by row |

- First step always: **EXPLAIN**. If "ALL" is seen → **index**.
- **"Do not apply a function on a column"** — the index becomes useless.
- **WHERE early, SELECT narrow, index on the JOIN.**
- Order of remedies: **Improve the query → Index → Cache → Hardware** (last).

### 13. [Database Administration — Security, Backup, Recovery](/ta-database/administration-security-backup)
- **SQL Injection** (`' OR '1'='1`) = **Prepared statement / Parameterized query**, input validation · Too many rights = **Least Privilege**, **RBAC** (Role), separate users · Theft (disk) = **TDE** (Transparent Data Encryption — **at rest**) · Listening in between = **TLS** (**in transit**) · Insider = **Audit log**, **Data Masking** (Aadhaar XXXX-1234), Separation of duties · Weak password = strong policy, close default accounts · Open to the internet = Private network, Firewall; do not open 3306 / 5432 outside
- **I = since the last of any kind, D = since the last Full.** "**D** = keeps getting **D**eeper".
- **Fast backup → Incremental; fast restore → Full** (then Differential).
- **RP-O = Point = data; RT-O = Time = time.**
- "A backup that was never tested by restoring = not a backup".

### 14. [CAP Theorem (Distributed Database)](/ta-database/cap-theorem)

|  | Meaning | Simply |
|---|---|---|
| **C — Consistency** | Every read gets the **latest** data | The same everywhere |
| **A — Availability** | Every request **gets an answer** (latest or not) | Always on |
| **P — Partition Tolerance** | The system works even if the **network breaks** between nodes | Bears a break |

- **C-A-P = "Correct, Always-on, Partition"** — two of the three.
- **"'Come later' is better than a wrong answer" → CP (bank)**. **"An old answer will do, but give an answer" → AP (like, cart)**.
- The option "Distributed + CA" → **not possible** in practice.
