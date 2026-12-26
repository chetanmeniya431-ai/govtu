---
title_gu: સ્ટોર્ડ પ્રોસિજર, ફંક્શન, ટ્રિગર, કર્સર
title_en: Stored Procedures, Functions, Triggers and Cursors
section: ta-database
order: 9
marks_weight: 4
---

## આ શું છે?
- **Stored Procedure** = ડેટાબેઝમાં **સાચવેલો SQL નો કાર્યક્રમ**; નામ લઈને બોલાવો — મોબાઇલનો speed dial.
- **Trigger (ટ્રિગર)** = કોઈ ઘટના (INSERT/UPDATE/DELETE) થતાં **આપમેળે** ચાલતો કોડ — બારણું ખૂલે ને લાઇટ થાય.
- **Cursor (કર્સર)** = પરિણામની હારો પર **એક-એક કરીને** ફરતી આંગળી.

## નિયમ
### 1. Procedure vs Function (ખાસ)

| | **Stored Procedure** | **Function (UDF)** |
|---|---|---|
| બોલાવવું | **`CALL proc()`** (SQL Server: EXEC) | **SELECT ની અંદર**: `SELECT tax(500)` |
| જવાબ | **0 કે વધુ** (OUT parameter) | **એક કિંમત ફરજિયાત** (`RETURN`) |
| ડેટા બદલાય | **હા** (INSERT, UPDATE) | સામાન્ય રીતે **ના** |
| Transaction | વાપરી શકાય | ના |
| Parameter | **IN, OUT, INOUT** | ફક્ત IN |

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

**ફાયદા:** ઝડપ (પહેલેથી તૈયાર plan), **નેટવર્ક ઓછું**, ફરી વપરાય, **સુરક્ષા** (ટેબલની સીધી છૂટ ન આપવી; parameter થી SQL Injection ઘટે). **ખામી:** ડેટાબેઝ પર ભાર, version/debug અઘરું, બીજા DBMS માં ન ચાલે.

### 2. Trigger

```sql
CREATE TRIGGER log_salary
AFTER UPDATE ON emp
FOR EACH ROW
INSERT INTO salary_log(emp_id, old_sal, new_sal, changed_at)
VALUES (OLD.id, OLD.salary, NEW.salary, NOW());
```

| ક્યારે | કઈ ઘટના | |
|---|---|---|
| **BEFORE** | INSERT, UPDATE, DELETE | તપાસ, સુધારો (validation) |
| **AFTER** | INSERT, UPDATE, DELETE | log, બીજું ટેબલ બદલવું |
| **INSTEAD OF** | View પર | (Oracle, SQL Server; MySQL માં નથી) |

- **OLD અને NEW:** INSERT → ફક્ત **NEW** · DELETE → ફક્ત **OLD** · UPDATE → **બંને**.
- MySQL માં 3 × 2 = **6 પ્રકાર**. **Row-level** (દરેક હારે) vs **Statement-level** (એક જ વાર; MySQL માં નથી).
- Trigger ને **હાથે બોલાવાય નહીં**, parameter અપાય નહીં. ઉપયોગ: **Audit log**, આપમેળે ગણતરી, નિયમ.

### 3. Cursor

**ક્રમ (ગોખો): DECLARE → OPEN → FETCH (વારંવાર) → CLOSE** (→ DEALLOCATE, SQL Server માં)

```sql
DECLARE cur CURSOR FOR SELECT id, salary FROM emp;
OPEN cur;
read_loop: LOOP
    FETCH cur INTO v_id, v_sal;
    IF done THEN LEAVE read_loop; END IF;
    -- એક હાર પર કામ
END LOOP;
CLOSE cur;
```

| | **Implicit** | **Explicit** |
|---|---|---|
| કોણ બનાવે | DBMS પોતે | Programmer |
| ક્યારે | સામાન્ય INSERT/UPDATE/એક હાર SELECT | ઘણી હાર પર એક-એક |

- **PL/SQL attributes:** `%FOUND, %NOTFOUND, %ROWCOUNT, %ISOPEN`.
- **ખામી:** ધીમું અને મેમરી વધુ → શક્ય હોય ત્યાં **એક જ UPDATE** થી (Set-based) કરો.

### 4. બીજા શબ્દો
- **PL/SQL** = Oracle ની ભાષા · **T-SQL** = SQL Server · **PL/pgSQL** = PostgreSQL.
- **ભૂલ પકડવી (Exception handling):** MySQL — `DECLARE EXIT HANDLER FOR SQLEXCEPTION` · Oracle — `EXCEPTION WHEN NO_DATA_FOUND THEN` · SQL Server — `BEGIN TRY … BEGIN CATCH`.
- **Event / Job** = સમય પ્રમાણે ચાલતો કોડ (રોજ રાત્રે) — `CREATE EVENT` (MySQL).
- **Package** (Oracle) = સંબંધિત procedure-function નો સમૂહ.

## ટ્રિક
- **Procedure = "કામ કરો" (CALL); Function = "જવાબ આપો" (RETURN); Trigger = "આપમેળે".**
- "**આપમેળે / automatically on INSERT**" → Trigger. "**હાર-હાર**" → Cursor.
- Cursor ક્રમ: **"D-O-F-C"** (Declare, Open, Fetch, Close).
- **INSERT ને OLD ન હોય, DELETE ને NEW ન હોય.**

## ઉદાહરણ
**ઉદાહરણ 1:** પગાર બદલાય ત્યારે જૂનો-નવો પગાર આપમેળે બીજા ટેબલમાં. → **AFTER UPDATE Trigger** (OLD અને NEW)

**ઉદાહરણ 2:** `SELECT name, calc_tax(salary) FROM emp;` — calc_tax શું છે? → **Function** (SELECT માં ચાલે)

**ઉદાહરણ 3:** ઋણ ગુણ નાખવા જાય તો અટકાવવું. BEFORE કે AFTER? → **BEFORE INSERT** (કે CHECK constraint)

**ઉદાહરણ 4:** Cursor માં OPEN પછી કયું? → **FETCH**
