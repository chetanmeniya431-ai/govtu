---
title_en: Data Warehouse, OLTP vs OLAP and Data Cubes
---

## What is it?
- A shop's **billing machine** makes daily bills (= **OLTP**). But to ask "in five years, in which month and city did which item sell more?" you need a **separate big godown** with old data of all shops together (= **Data Warehouse**).
- **Data Warehouse** = data **collected** from many sources, **cleaned and with history**, for analysis.
- **OLAP** = the way to ask questions of that godown **from different angles**. **Data Cube** = the cube with those angles (Dimensions).

## Rules
### 1. The 4 qualities of a Data Warehouse — Bill Inmon ("father")

| Quality | Meaning |
|---|---|
| **Subject-oriented** | By subject — sales, citizens (not by app) |
| **Integrated** | Different sources, **made the same** (M/F, Male/Female → one) |
| **Time-variant** | **History** — 5–10 years |
| **Non-volatile** | **Not erased/changed**, only added and read |

- **Inmon** = top-down (whole warehouse first) · **Ralph Kimball** = bottom-up (data marts first).
- **Data Mart** = a small warehouse of **one department** · **ODS** = fresh, current data · **Metadata** = information about data.

**3-tier:** bottom: Warehouse server (filled by ETL) → middle: **OLAP server** → top: reports, BI tools.

### 2. OLTP vs OLAP (important)

| | **OLTP** | **OLAP** |
|---|---|---|
| Full name | Online **Transaction** Processing | Online **Analytical** Processing |
| Work | Daily transactions | Analysis, decisions |
| Who | Clerk, customer | Officer, analyst |
| Data | **Current** | **History**, totals |
| Action | INSERT, UPDATE | **SELECT** (reading) |
| Query | Small, fast | Large, complex |
| Design | **Normalized (3NF)** | **Denormalized (Star)** |
| Size | GB | **TB – PB** |
| Example | ATM, railway ticket | "Sales trend of 5 years" |

### 3. Data Cube and the 5 OLAP operations (important)
Three angles: **time × district × scheme** → in each cell, the **amount (Measure)**.

| Operation | What | Example |
|---|---|---|
| **Roll-up (Drill-up)** | **Less** detail, more totals | taluka → district; month → year |
| **Drill-down** | **More** detail | year → month → day |
| **Slice** | Fix **one** dimension | Only "2026" |
| **Dice** | Conditions on **two or more** dimensions | 2025–26 **and** Surat, Rajkot |
| **Pivot (Rotate)** | Turn the angle | Swap rows ↔ columns |

<svg viewBox="0 0 200 150" width="200" height="150" role="img" aria-label="Data cube: time, district, scheme">
  <g fill="#d1fae5" stroke="#059669"><path d="M50 50 H130 V130 H50 Z"/><path d="M50 50 L80 25 H160 L130 50 Z"/><path d="M130 50 L160 25 V105 L130 130 Z"/></g>
  <g stroke="#059669"><path d="M77 50 V130 M103 50 V130 M50 77 H130 M50 103 H130 M130 77 L160 52 M130 103 L160 78 M77 50 L107 25 M103 50 L133 25 M60 42 H140 M70 33 H150"/></g>
  <g font-size="11" fill="currentColor"><text x="70" y="145">Time</text><text x="4" y="92">District</text><text x="152" y="122">Scheme</text></g>
</svg>

- **n dimensions → 2ⁿ cuboids** (without hierarchy). With hierarchy: the **product** of (levels + 1) of each.

### 4. Types of OLAP server

| | Where is the data | Feature |
|---|---|---|
| **MOLAP** | **Cube** (multi-dimensional) | **Fastest**, limited space |
| **ROLAP** | **Relational tables** | Large data, slow |
| **HOLAP** | Both | Balance |

- Well-known warehouses: **Snowflake, Amazon Redshift, Google BigQuery**, Azure Synapse, Teradata.

## Tricks
- **OLT-P = "T for Transaction" (daily), OLA-P = "A for Analysis".**
- Warehouse qualities: **"S-I-T-N"** — "**sit in**" (Subject, Integrated, Time-variant, Non-volatile).
- **Slice = one slice of bread (one condition); Dice = a small cube (many conditions).**
- **Roll-up = climb up (less detail); Drill-down = dig deep.**

## Examples
**Example 1:** Seeing district figures, then taluka, then village. → **Drill-down**

**Example 2:** How many cuboids in a cube of 4 dimensions? → 2⁴ = **16**

**Example 3:** A bank's ATM. OLTP or OLAP? → **OLTP**

**Example 4:** Time (day, month, year), place (city, state), item (4 levels) → total cuboids? → (3+1) × (2+1) × (4+1) = **60**
