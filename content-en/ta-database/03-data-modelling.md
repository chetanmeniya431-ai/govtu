---
title_en: Data Modelling, ER Diagram and Relationships
---

## What is it?
- **Data Modelling** = a **plan on paper** before making tables: which things, their attributes, and how they relate.
- **ER Diagram (Entity–Relationship)** = the picture of that plan. **Peter Chen, 1976**.
- Example: a school → **Student** (Entity) with roll number, name (Attribute), **studies** (Relationship) → **Subject** (Entity).

## Rules
### 1. Three levels

| Level | What | For whom |
|---|---|---|
| **Conceptual** | Only entities and relations | Officer |
| **Logical** | attributes, keys, normalization — without a DBMS | Designer |
| **Physical** | Real tables, data types, index | DBA |

### 2. ER symbols (Chen)

| Symbol | Meaning |
|---|---|
| **Rectangle** ▭ | **Entity** |
| **Double rectangle** | **Weak entity** (no key of its own) |
| **Oval** ⬭ | **Attribute** |
| **Underlined** oval | **Key attribute** |
| **Double oval** | **Multivalued** (many phone numbers) |
| **Dashed oval** | **Derived** (**age** from date of birth) |
| **Diamond** ◇ | **Relationship** |
| Double line | **Total participation** (all must take part) |

<svg viewBox="0 0 330 130" width="330" height="130" role="img" aria-label="ER diagram: Student M enrols N Subject">
  <g fill="#d1fae5" stroke="#059669"><rect x="10" y="60" width="78" height="30"/><rect x="242" y="60" width="78" height="30"/><polygon points="165,48 212,75 165,102 118,75"/></g>
  <g fill="none" stroke="#059669"><ellipse cx="30" cy="20" rx="28" ry="13"/><ellipse cx="92" cy="20" rx="26" ry="13"/><ellipse cx="280" cy="20" rx="34" ry="13"/></g>
  <g stroke="currentColor"><line x1="88" y1="75" x2="118" y2="75"/><line x1="212" y1="75" x2="242" y2="75"/><line x1="34" y1="33" x2="42" y2="60"/><line x1="86" y1="32" x2="64" y2="60"/><line x1="280" y1="33" x2="280" y2="60"/></g>
  <g font-size="11" fill="currentColor" text-anchor="middle"><text x="49" y="79">Student</text><text x="281" y="79">Subject</text><text x="165" y="79">Enrols</text><text x="30" y="24" text-decoration="underline">roll_no</text><text x="92" y="24">name</text><text x="280" y="24" text-decoration="underline">sub_code</text><text x="102" y="68">M</text><text x="226" y="68">N</text></g>
</svg>

### 3. Types of Attribute
**Simple** (gender) vs **Composite** (address → village + taluka + PIN) · **Single-valued** vs **Multivalued** (phone) · **Stored** (date of birth) vs **Derived** (age) · **Key**.

### 4. Cardinality (count in a relation)

| | Example | How in tables |
|---|---|---|
| **1 : 1** | Person – Aadhaar number | Key of one in the other (unique) |
| **1 : N** | Department – Employee | foreign key on the **"N" side** |
| **M : N** | Student – Subject | **A third (Junction) table** — keys of both |

- **Crow's foot** symbols: `|` = one, `<` (a crow's foot) = many, `o` = zero (optional).

### 5. ER → tables (rules)
1. Each **strong entity** → one table.
2. **Weak entity** → a table + the owner's key (**both together make the primary key**). Example: an employee's Dependent.
3. **1:N** → FK on the N side (no new table).
4. **M:N** → **a new table**.
5. **Multivalued** attribute → **a new table**.
6. **Composite** → only the small parts become columns. **Derived** → do not store, calculate.

### 6. Extended ER
- **Generalization** = from bottom to top: car + truck → **vehicle** · **Specialization** = from top to bottom: employee → engineer, clerk · **Aggregation** = treating a relation itself as an entity · **IS-A** = triangle.

### 7. Schema Design
- **Schema** = the **structure** of the database: which tables, which columns, types, keys, relations. (Not the data — that is the instance.)
- **Steps:** requirement → **ER diagram** → make tables → **PK, FK** → **Normalize** (up to 3NF) → data types and constraints → **index** → denormalize where needed.

| Good habit | Why |
|---|---|
| One table = **one subject** | No confusion |
| Money in `DECIMAL`, dates in `DATE` | Correct calculation, easy comparison |
| A suitable small type (`TINYINT`, `VARCHAR(50)`) | Space and speed |
| **index** on the FK | Fast JOIN |
| Same style of names (`student_id`) | Easy to understand |
| **`utf8mb4`** for Gujarati text | Letters are not spoiled |

- **Star / Snowflake schema** = design of a Data Warehouse (see the Data Analytics section).

## Tricks
- **"M:N always a new table"**; **"1:N → FK on the N side"** (the child carries the father's name).
- If asked for the minimum number of tables: count strong entities + M:N relations + multivalued + weak entities.
- **Double = weak or many** (double rectangle = weak, double oval = multivalued). **Dashed = Derived**.

## Examples
**Example 1:** Doctor and patient: one doctor has many patients, one patient many doctors. How many tables? → 2 + 1 = **3**

**Example 2:** An employee has 3 mobile numbers. → **Multivalued** → a separate table `(emp_id, phone)`

**Example 3:** "Total marks" — calculated from subject marks. Which attribute? → **Derived** (dashed oval)

**Example 4:** An order (order_id) and its items (line no 1, 2, 3 — no meaning without the order). What is a line item? → **Weak entity**; key = `(order_id, line_no)`
