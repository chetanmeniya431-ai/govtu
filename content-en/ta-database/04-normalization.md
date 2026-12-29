---
title_en: Normalization
---

## What is it?
- Writing the same thing **again and again** causes trouble: a teacher's phone is written in 50 rows; when it changes, some of the 49 others are forgotten.
- **Normalization** = removing repetition (Redundancy) and trouble (Anomaly) by **dividing a table into smaller tables**.
- **Functional Dependency (FD)** `A → B` = "if A is known, B is **fixed**". Example: roll number → name. (name → roll number: **no**, there can be two Rameshes.)

## Rules
### 1. Three problems (Anomalies)

| | What happens |
|---|---|
| **Insertion** | A new subject cannot be added without a student |
| **Update** | The teacher's phone must be changed in 50 places |
| **Deletion** | Remove the last student → the subject's details go too |

### 2. Normal Forms (in order — learn by heart)

| | Condition | What is removed |
|---|---|---|
| **1NF** | **Only one value (Atomic)** in each cell | Multivalued / repeating group |
| **2NF** | 1NF + **no Partial dependency** | a non-key column depending on a **part** of the key |
| **3NF** | 2NF + **no Transitive dependency** | non-key → non-key |
| **BCNF** | In every `X → Y`, **X is a superkey** | the loophole of 3NF |
| **4NF** | No **Multivalued dependency** | |
| **5NF** | No **Join dependency** | |

- **The question of 2NF arises only when there is a Composite key.** Key of one column → automatically 2NF.
- **3NF:** in `X → A`, X is a superkey **or** A is a prime attribute (part of some candidate key). BCNF does **not** give the second exemption → **BCNF is stricter**.
- A line to remember: every column depends on **the key** (1NF), **the whole key** (2NF), and **nothing but the key** (3NF).

### 3. The whole thing by one example

`(roll, sub_code, stu_name, sub_name, teacher, teacher_phone, marks)` — key = **(roll, sub_code)**

| FD | Type |
|---|---|
| roll → stu_name | **Partial** (part of the key) → breaks 2NF |
| sub_code → sub_name, teacher | **Partial** |
| teacher → teacher_phone | **Transitive** → breaks 3NF |
| (roll, sub_code) → marks | full ✔ |

**4 tables after 3NF:**
- `student(roll, stu_name)`
- `subject(sub_code, sub_name, teacher)`
- `teacher(teacher, teacher_phone)`
- `result(roll, sub_code, marks)`

### 4. Finding a Candidate Key — Closure (X⁺)
- **X⁺** = **all** attributes got from X. X⁺ = the whole table → X is a superkey; the smallest → **Candidate key**.
- R(A, B, C, D), FD: A → B, B → C, C → D → A⁺ = {A, B, C, D} → **A key**.
- Shortcut: an attribute that **never comes on the right side of any FD** **must be in every key**.

### 5. Two qualities of Decomposition (splitting)
- **Lossless join** — joining again gives **exactly the original** (compulsory): the common attribute must be a **key in one of them**.
- **Dependency preserving** — FDs are kept. **3NF can always give both; in BCNF dependencies are sometimes lost.**

### 6. Denormalization
- **For speed**, repetition on purpose (fewer joins) — reports, **Data Warehouse**. Reading is fast, writing is costly.

### 7. Armstrong's rules (Axioms)
**Reflexivity** (Y ⊆ X → X → Y) · **Augmentation** (X → Y → XZ → YZ) · **Transitivity** (X → Y, Y → Z → X → Z).

## Tricks
- **1 = one value, 2 = the whole key, 3 = no dependence on others, BCNF = always a superkey on the left.**
- **"Partial → 2NF, Transitive → 3NF"** — a direct answer.
- In a higher NF → all the lower ones **automatically**: BCNF ⇒ 3NF ⇒ 2NF ⇒ 1NF.
- **A table with only two attributes is always in BCNF.**

## Examples
**Example 1:** The `phone` cell of a table has two numbers "98250…, 97123…". Which NF is broken? → **1NF**

**Example 2:** Key (emp_id, project_id); emp_id → emp_name. Up to which NF? → there is a Partial → in **1NF** (not 2NF)

**Example 3:** `(emp_id, dept_id, dept_name)`, emp_id → dept_id, dept_id → dept_name. → Transitive → **in 2NF, not in 3NF**

**Example 4:** R(A, B, C, D, E), AB → C, C → D, D → E. Candidate key?
- A and B are nowhere on the right → must be in the key. (AB)⁺ = ABCDE → **AB**

**Example 5:** R(A, B, C), AB → C, C → B. Which NF? → keys: AB, AC → B is prime → **in 3NF, not in BCNF** (C is not a superkey)
