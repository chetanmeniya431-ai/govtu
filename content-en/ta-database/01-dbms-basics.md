---
title_en: "Database Fundamentals: DBMS and RDBMS"
---

## What is it?
- **Data** = raw facts: "36, Ramesh". **Information** = data with meaning: "Ramesh got 36 marks".
- **Database** = an **organised collection** of related data — a library. **DBMS (Database Management System)** = the **software** that manages it — the librarian.
- **RDBMS (Relational DBMS)** = data in **Tables**, with **Relations** between tables. Theory: **E. F. Codd (IBM), 1970**.
- Examples: MySQL, PostgreSQL, Oracle, SQL Server, SQLite.

## Rules
### 1. File System vs DBMS

| File system (Excel files) | **DBMS** |
|---|---|
| The same data in many places (**Redundancy**) | Little repetition |
| Different in different files (**Inconsistency**) | The same everywhere |
| The whole file to everyone | **Security** — permission by column |
| A mess if two people write together | **Concurrency control** |
| Lost if damaged | **Backup and Recovery** |
| The app depends on how data is arranged | **Data independence** |

### 2. DBMS vs RDBMS

| | DBMS | **RDBMS** |
|---|---|---|
| Arrangement | Files, tree, network | **Table (rows–columns)** |
| Relations | None / few | By **Foreign key** |
| Normalization | No | **Yes** |
| ACID | Sometimes | **Yes** |
| Examples | XML store, old File-based | MySQL, Oracle, PostgreSQL |

### 3. Three levels — ANSI/SPARC Architecture (important)

| Level | Who sees it | What |
|---|---|---|
| **External (View)** | User | Own part — clerk and officer see different things |
| **Conceptual (Logical)** | DBA, developer | The whole structure: tables, relations |
| **Internal (Physical)** | System | How it is stored on disk, index |

- **Logical data independence** = change the conceptual level, view/app does not change (**harder**) · **Physical data independence** = change the storage (new disk, index), conceptual does not change (**easier**).
- **Schema** = structure (the plan, rarely changes) · **Instance** = the data **at this moment** (changes daily).

### 4. Data models (in order of history)

| Model | Arrangement | Example |
|---|---|---|
| **Hierarchical** | **Tree** (one parent) | IBM IMS |
| **Network** | **Graph** (many parents) | IDMS, CODASYL |
| **Relational** | **Table** | MySQL, Oracle |
| **Object-oriented / Object-relational** | Object | PostgreSQL (OR) |
| **NoSQL** | Document, Key-Value, Column, Graph | MongoDB, Redis |

### 5. Table terms

| Common | Formal | Memory aid |
|---|---|---|
| Table | **Relation** | |
| Row / Record | **Tuple** | |
| Column / Field | **Attribute** | |
| Number of rows | **Cardinality** | |
| Number of columns | **Degree** | |
| Values allowed in a column | **Domain** | |

### 6. Who does what?
- **DBA (Database Administrator)** = security, backup, permissions, speed · **Database designer** = structure · **Application programmer** · **End user**.
- **OLTP** = small daily transactions (bank, ticket) · **OLAP** = analysis of large data ([Data Warehouse page](/ta-data-analytics/data-warehouse-olap)).
- Parts of a DBMS: **Query processor, Storage manager, Transaction manager, Data dictionary (Metadata)**. **Metadata = data about data**.
- **Codd's 12 rules** (really **13**: Rule 0 to 12) = what may be called a true RDBMS.

## Tricks
- **Degree = columns, not down; Cardinality = Count of rows.** "**D**egree → columns, **C**ardinality → rows (**C**ount)".
- **Schema = an empty form; Instance = a filled form.**
- Levels from the top: **"E-C-I"** (External, Conceptual, Internal).
- "Father of the Relational model" → **E. F. Codd**. "ER model" → **Peter Chen (1976)**.

## Examples
**Example 1:** A table has 500 students and 6 columns. Degree, Cardinality? → **6, 500**

**Example 2:** The disk was changed to SSD and the app did not notice. → **Physical data independence**

**Example 3:** A clerk cannot see the salary column but can see the name. Which level? → **External (View)**

**Example 4:** "The type of column `salary` is decimal(10,2)" — what is this information? → **Metadata**
