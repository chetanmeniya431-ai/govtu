---
title_en: "SQL Commands: DDL, DML, DCL, TCL"
---

## What is it?
- **SQL (Structured Query Language)** = the **language** to talk to a database. We write "show me all employees of Ahmedabad" in SQL.
- Named **SEQUEL** at IBM (Chamberlin and Boyce, 1974). Standard: ANSI 1986, ISO 1987.
- SQL is **Declarative** — say "**what** is wanted", not "how". Keywords are **not** case-sensitive.

## Rules
### 1. Five groups (asked the most)

| Group | Full name | Commands | What changes |
|---|---|---|---|
| **DDL** | Data **Definition** Language | **CREATE, ALTER, DROP, TRUNCATE, RENAME** | **Structure** |
| **DML** | Data **Manipulation** Language | **INSERT, UPDATE, DELETE**, MERGE | **Data** |
| **DQL** | Data **Query** Language | **SELECT** | Nothing |
| **DCL** | Data **Control** Language | **GRANT, REVOKE** | **Permission** |
| **TCL** | **Transaction Control** Language | **COMMIT, ROLLBACK, SAVEPOINT** | Transaction made final/cancelled |

- Many books count SELECT in **DML** — if DQL is not among the options, choose DML.

### 2. DDL

```sql
CREATE TABLE student (roll INT PRIMARY KEY, name VARCHAR(50) NOT NULL, marks INT);
ALTER TABLE student ADD email VARCHAR(80);  -- add a column
ALTER TABLE student MODIFY name VARCHAR(100);  -- change the type (MySQL)
ALTER TABLE student DROP COLUMN email;  -- remove a column
TRUNCATE TABLE student;  -- all rows emptied, table stays
DROP TABLE student;  -- the table itself is gone
```

### 3. DELETE vs TRUNCATE vs DROP (important)

| | **DELETE** | **TRUNCATE** | **DROP** |
|---|---|---|---|
| Group | **DML** | **DDL** | **DDL** |
| What goes | Chosen rows | **All rows** | **Rows + structure** |
| `WHERE` | **Yes** | No | No |
| Rollback | **Yes** | No (MySQL, Oracle) | No |
| Speed | Slow (log row by row) | **Fast** | Fast |
| AUTO_INCREMENT | Continues | **Again from 1** | — |
| Trigger | Runs | Does not run | Does not run |

### 4. DML

```sql
INSERT INTO student (roll, name, marks) VALUES (1, 'Ramesh', 36), (2, 'Sita', 48);
UPDATE student SET marks = marks + 5 WHERE roll = 1;
DELETE FROM student WHERE marks < 40;
```
- ⚠ **Forget WHERE and all rows are changed / removed!**

### 5. DCL

```sql
GRANT SELECT, INSERT ON student TO 'clerk'@'localhost';
GRANT SELECT ON student TO officer WITH GRANT OPTION;  -- can give it to others
REVOKE INSERT ON student FROM 'clerk'@'localhost';
```

### 6. TCL

```sql
START TRANSACTION;
UPDATE account SET bal = bal - 500 WHERE id = 1;
SAVEPOINT s1;
UPDATE account SET bal = bal + 500 WHERE id = 99;  -- wrong account
ROLLBACK TO s1;  -- cancels only what came after s1
UPDATE account SET bal = bal + 500 WHERE id = 2;  -- right account
COMMIT;  -- final
```
- **No ROLLBACK after COMMIT.** DDL commands **commit automatically** in MySQL/Oracle.

### 7. Data types (MySQL)
`INT`, `BIGINT`, **`DECIMAL(10,2)`** (for money — not FLOAT), `CHAR(10)` (**fixed** length), `VARCHAR(100)` (**variable** length), `TEXT`, `DATE`, `DATETIME`, `TIMESTAMP`, `BOOLEAN`, `BLOB`, `JSON`.

## Tricks
- **DDL = "build and break the house" (C-A-D-T-R)**, **DML = "put, change, remove furniture" (I-U-D)**, **DCL = "give and take the key" (G-R)**, **TCL = "final or cancel" (C-R-S)**.
- **ALTER = changes structure; UPDATE = changes data.** The most common trap.
- **TRUNCATE is DDL**, not DML.
- CHAR = a fixed box (blanks are filled), VARCHAR = rubber.

## Examples
**Example 1:** To add a `salary` column. Which command? → **ALTER TABLE … ADD** (not UPDATE)

**Example 2:** To empty all rows quickly but keep the table's structure. → **TRUNCATE**

**Example 3:** To take back a clerk's permission to write. → **REVOKE** (DCL)

**Example 4:** INSERT (1), SAVEPOINT a, INSERT (2), ROLLBACK TO a, INSERT (3), COMMIT. What is in the table? → **1 and 3**
