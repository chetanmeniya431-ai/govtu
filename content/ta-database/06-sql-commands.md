---
title_gu: SQL આદેશ — DDL, DML, DCL, TCL
title_en: "SQL Commands: DDL, DML, DCL, TCL"
section: ta-database
order: 6
marks_weight: 5
---

## આ શું છે?
- **SQL (Structured Query Language)** = ડેટાબેઝ સાથે વાત કરવાની **ભાષા**. "મને અમદાવાદના બધા કર્મચારી બતાવો" ને SQL માં લખીએ.
- IBM માં **SEQUEL** નામે (Chamberlin અને Boyce, 1974). ધોરણ: ANSI 1986, ISO 1987.
- SQL **Declarative** છે — "**શું** જોઈએ" કહો, "કેવી રીતે" નહીં. મોટા-નાના અક્ષરનો ફરક keyword માં **નથી**.

## નિયમ
### 1. પાંચ જૂથ (સૌથી વધુ પૂછાય)

| જૂથ | પૂરું નામ | આદેશ | શું બદલાય |
|---|---|---|---|
| **DDL** | Data **Definition** Language | **CREATE, ALTER, DROP, TRUNCATE, RENAME** | **માળખું** |
| **DML** | Data **Manipulation** Language | **INSERT, UPDATE, DELETE**, MERGE | **ડેટા** |
| **DQL** | Data **Query** Language | **SELECT** | કંઈ નહીં |
| **DCL** | Data **Control** Language | **GRANT, REVOKE** | **છૂટ** |
| **TCL** | **Transaction Control** Language | **COMMIT, ROLLBACK, SAVEPOINT** | વ્યવહાર પાકો/રદ |

- ઘણાં પુસ્તકો SELECT ને **DML** માં ગણે છે — વિકલ્પમાં DQL ન હોય તો DML પસંદ કરો.

### 2. DDL

```sql
CREATE TABLE student (roll INT PRIMARY KEY, name VARCHAR(50) NOT NULL, marks INT);
ALTER TABLE student ADD email VARCHAR(80);  -- કૉલમ ઉમેરો
ALTER TABLE student MODIFY name VARCHAR(100);  -- પ્રકાર બદલો (MySQL)
ALTER TABLE student DROP COLUMN email;  -- કૉલમ કાઢો
TRUNCATE TABLE student;  -- બધી હાર ખાલી, ટેબલ રહે
DROP TABLE student;  -- ટેબલ જ ગયું
```

### 3. DELETE vs TRUNCATE vs DROP (અગત્યનું)

| | **DELETE** | **TRUNCATE** | **DROP** |
|---|---|---|---|
| જૂથ | **DML** | **DDL** | **DDL** |
| શું જાય | પસંદ કરેલી હાર | **બધી હાર** | **હાર + માળખું** |
| `WHERE` | **હા** | ના | ના |
| Rollback | **હા** | ના (MySQL, Oracle) | ના |
| ઝડપ | ધીમું (હાર-હાર log) | **ઝડપી** | ઝડપી |
| AUTO_INCREMENT | ચાલુ રહે | **1 થી ફરી** | — |
| Trigger | ચાલે | ન ચાલે | ન ચાલે |

### 4. DML

```sql
INSERT INTO student (roll, name, marks) VALUES (1, 'Ramesh', 36), (2, 'Sita', 48);
UPDATE student SET marks = marks + 5 WHERE roll = 1;
DELETE FROM student WHERE marks < 40;
```
- ⚠ **WHERE ભૂલો તો બધી હાર બદલાય / કાઢાય!**

### 5. DCL

```sql
GRANT SELECT, INSERT ON student TO 'clerk'@'localhost';
GRANT SELECT ON student TO officer WITH GRANT OPTION;  -- આગળ આપી શકે
REVOKE INSERT ON student FROM 'clerk'@'localhost';
```

### 6. TCL

```sql
START TRANSACTION;
UPDATE account SET bal = bal - 500 WHERE id = 1;
SAVEPOINT s1;
UPDATE account SET bal = bal + 500 WHERE id = 99;  -- ખોટું ખાતું
ROLLBACK TO s1;  -- s1 પછીનું જ રદ
UPDATE account SET bal = bal + 500 WHERE id = 2;  -- સાચું ખાતું
COMMIT;  -- પાકું
```
- **COMMIT પછી ROLLBACK ન થાય.** DDL આદેશ MySQL/Oracle માં **આપમેળે commit** કરે.

### 7. Data types (MySQL)
`INT`, `BIGINT`, **`DECIMAL(10,2)`** (પૈસા માટે — FLOAT નહીં), `CHAR(10)` (**નક્કી** લંબાઈ), `VARCHAR(100)` (**બદલાતી** લંબાઈ), `TEXT`, `DATE`, `DATETIME`, `TIMESTAMP`, `BOOLEAN`, `BLOB`, `JSON`.

## ટ્રિક
- **DDL = "ઘર બનાવો-તોડો" (C-A-D-T-R)**, **DML = "સામાન મૂકો-બદલો-કાઢો" (I-U-D)**, **DCL = "ચાવી આપો-લો" (G-R)**, **TCL = "પાકું-રદ" (C-R-S)**.
- **ALTER = માળખું બદલે; UPDATE = ડેટા બદલે.** સૌથી વધુ ફસાવનારું.
- **TRUNCATE DDL છે**, DML નહીં.
- CHAR = ચોરસ ખાનું (ખાલી જગ્યા ભરાય), VARCHAR = રબર.

## ઉદાહરણ
**ઉદાહરણ 1:** `salary` કૉલમ ઉમેરવી. કયો આદેશ? → **ALTER TABLE … ADD** (UPDATE નહીં)

**ઉદાહરણ 2:** ટેબલનું માળખું રાખી બધી હાર ઝડપથી ખાલી કરવી. → **TRUNCATE**

**ઉદાહરણ 3:** ક્લાર્કની લખવાની છૂટ પાછી લેવી. → **REVOKE** (DCL)

**ઉદાહરણ 4:** INSERT (1), SAVEPOINT a, INSERT (2), ROLLBACK TO a, INSERT (3), COMMIT. ટેબલમાં? → **1 અને 3**
