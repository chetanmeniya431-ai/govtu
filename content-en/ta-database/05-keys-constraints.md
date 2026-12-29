---
title_en: Tables, Keys, Constraints and Integrity
---

## What is it?
- **Key** = a column (or columns) that **identifies a row uniquely** — a village has many Rameshes, but only one **ration card number**.
- **Constraint** = a **rule** on data — "age must not be below 18".
- **Integrity** = data stays **correct and consistent**.

## Rules
### 1. Types of Key (important)
Table: `employee(emp_id, aadhaar_ref, email, name, dept_id)`

| Key | Meaning | Example |
|---|---|---|
| **Super Key** | **Any** group that identifies uniquely (even with extra columns) | {emp_id}, {emp_id, name} |
| **Candidate Key** | A **minimal** super key | emp_id, aadhaar_ref, email |
| **Primary Key (PK)** | The **one chosen** from the candidates | emp_id |
| **Alternate Key** | A candidate that did not become the PK | aadhaar_ref, email |
| **Foreign Key (FK)** | Points to the PK of **another table** | dept_id |
| **Composite Key** | **Two or more** columns together | (roll, sub_code) |
| **Unique Key** | Unique, but **NULL is allowed** | email |
| **Surrogate Key** | A made-up number without meaning | AUTO_INCREMENT, UUID |

### 2. Primary vs Unique vs Foreign

| | **Primary** | **Unique** | **Foreign** |
|---|---|---|---|
| NULL | **No** | **Yes** (many in MySQL, PostgreSQL; one in SQL Server) | Yes |
| How many in a table | **1** | Many | Many |
| Repetition | No | No | **Yes** |
| Index | **Clustered** (default) | Non-clustered | Usually made by hand |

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

| Constraint | What it does |
|---|---|
| **NOT NULL** | Must not be empty |
| **UNIQUE** | Must not come twice |
| **PRIMARY KEY** | NOT NULL + UNIQUE |
| **FOREIGN KEY** | Must exist in the other table |
| **CHECK** | A condition |
| **DEFAULT** | Used if nothing is given |

### 4. Types of Integrity

| Type | Rule | How |
|---|---|---|
| **Entity Integrity** | **PK is never NULL** | PRIMARY KEY |
| **Referential Integrity** | FK = an **existing** PK of the other table, or **NULL** | FOREIGN KEY |
| **Domain Integrity** | The value is of the right type/range | data type, CHECK |
| **User-defined** | The organisation's rule | CHECK, Trigger |

### 5. What happens to the child if the parent is removed? (ON DELETE)

| Option | Effect |
|---|---|
| **CASCADE** | **Remove** the child rows **too** |
| **SET NULL** | Make the FK **NULL** |
| **SET DEFAULT** | The default value |
| **RESTRICT / NO ACTION** | **Do not allow removal** (default) |

### 6. Counting Super keys
- n attributes, one candidate key (1 column) → super keys = **2ⁿ⁻¹**. Two candidates (A, B — separate) → 2ⁿ⁻¹ + 2ⁿ⁻¹ − 2ⁿ⁻².

## Tricks
- **Super ⊇ Candidate ⊇ Primary.** "Super = the big crowd, Candidate = those standing for election, Primary = the elected one, Alternate = the candidate who lost".
- **PK: only one, no NULL. Unique: many, NULL allowed.**
- The FK is always in the **child** (N side).
- "PK must not be NULL" → **Entity integrity**; "FK must match" → **Referential integrity**.

## Examples
**Example 1:** R(A, B, C, D), only candidate key A. How many Super keys? → 2³ = **8**

**Example 2:** R(A, B, C, D), candidate keys A and B. Super keys? → 8 + 8 − 4 = **12**

**Example 3:** dept_id = 99 was put in employee, but department has no 99. → **Referential integrity** broken → error

**Example 4:** If a department is removed its employees should stay, only their department becomes empty. → **ON DELETE SET NULL**
