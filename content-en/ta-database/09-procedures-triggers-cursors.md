---
title_en: Stored Procedures, Functions, Triggers and Cursors
---

## What is it?
- **Stored Procedure** = an **SQL program saved** in the database; call it by name — like speed dial on a mobile.
- **Trigger** = code that runs **by itself** when an event (INSERT/UPDATE/DELETE) happens — the door opens and the light goes on.
- **Cursor** = a finger moving over the rows of a result **one by one**.

## Rules
### 1. Procedure vs Function (important)

| | **Stored Procedure** | **Function (UDF)** |
|---|---|---|
| Calling | **`CALL proc()`** (SQL Server: EXEC) | **Inside a SELECT**: `SELECT tax(500)` |
| Answer | **0 or more** (OUT parameter) | **One value, compulsory** (`RETURN`) |
| Can change data | **Yes** (INSERT, UPDATE) | Usually **no** |
| Transaction | Can be used | No |
| Parameter | **IN, OUT, INOUT** | Only IN |

```sql
DELIMITER //
CREATE PROCEDURE raise_salary(IN p_dept INT, IN p_pct INT)
BEGIN
    UPDATE emp SET salary = salary + salary * p_pct / 100 WHERE dept_id = p_dept;
END //
CREATE FUNCTION grade(m INT) RETURNS CHAR(1) DETERMINISTIC
BEGIN
    IF m >= 60 THEN RETURN 'A'; ELSE RETURN 'B'; END IF;
END //
DELIMITER ;
CALL raise_salary(10, 5);
SELECT name, grade(marks) FROM student;
```

**Benefits:** speed (ready plan), **less network traffic**, reusable, **security** (no direct permission on tables; parameters reduce SQL Injection). **Drawbacks:** load on the database, versions/debugging are hard, does not run in another DBMS.

### 2. Trigger

```sql
CREATE TRIGGER log_salary
AFTER UPDATE ON emp
FOR EACH ROW
INSERT INTO salary_log(emp_id, old_sal, new_sal, changed_at)
VALUES (OLD.id, OLD.salary, NEW.salary, NOW());
```

| When | Which event | |
|---|---|---|
| **BEFORE** | INSERT, UPDATE, DELETE | Checking, correcting (validation) |
| **AFTER** | INSERT, UPDATE, DELETE | log, changing another table |
| **INSTEAD OF** | On a View | (Oracle, SQL Server; not in MySQL) |

- **OLD and NEW:** INSERT → only **NEW** · DELETE → only **OLD** · UPDATE → **both**.
- In MySQL 3 × 2 = **6 types**. **Row-level** (for each row) vs **Statement-level** (only once; not in MySQL).
- A Trigger is **not called by hand** and takes no parameters. Uses: **Audit log**, automatic calculation, rules.

### 3. Cursor

**Order (learn by heart): DECLARE → OPEN → FETCH (again and again) → CLOSE** (→ DEALLOCATE, in SQL Server)

```sql
DECLARE cur CURSOR FOR SELECT id, salary FROM emp;
OPEN cur;
read_loop: LOOP
    FETCH cur INTO v_id, v_sal;
    IF done THEN LEAVE read_loop; END IF;
    -- work on one row
END LOOP;
CLOSE cur;
```

| | **Implicit** | **Explicit** |
|---|---|---|
| Who makes it | The DBMS itself | Programmer |
| When | Normal INSERT/UPDATE/one-row SELECT | Many rows, one by one |

- **PL/SQL attributes:** `%FOUND, %NOTFOUND, %ROWCOUNT, %ISOPEN`.
- **Drawback:** slow and uses more memory → where possible do it with **a single UPDATE** (Set-based).

### 4. Other terms
- **PL/SQL** = Oracle's language · **T-SQL** = SQL Server · **PL/pgSQL** = PostgreSQL.
- **Catching errors (Exception handling):** MySQL — `DECLARE EXIT HANDLER FOR SQLEXCEPTION` · Oracle — `EXCEPTION WHEN NO_DATA_FOUND THEN` · SQL Server — `BEGIN TRY … BEGIN CATCH`.
- **Event / Job** = code that runs by time (every night) — `CREATE EVENT` (MySQL).
- **Package** (Oracle) = a group of related procedures and functions.

## Tricks
- **Procedure = "do the work" (CALL); Function = "give the answer" (RETURN); Trigger = "by itself".**
- "**automatically on INSERT**" → Trigger. "**Row by row**" → Cursor.
- Cursor order: **"D-O-F-C"** (Declare, Open, Fetch, Close).
- **INSERT has no OLD, DELETE has no NEW.**

## Examples
**Example 1:** When a salary changes, the old and new salary go to another table automatically. → **AFTER UPDATE Trigger** (OLD and NEW)

**Example 2:** `SELECT name, calc_tax(salary) FROM emp;` — what is calc_tax? → **Function** (it runs in SELECT)

**Example 3:** To stop someone entering negative marks. BEFORE or AFTER? → **BEFORE INSERT** (or a CHECK constraint)

**Example 4:** In a Cursor, what comes after OPEN? → **FETCH**
