---
title_en: ETL vs ELT, Data Visualization and Data Governance
---

## What is it?
- **ETL** = **take out data (Extract) → clean/shape (Transform) → fill (Load)**. Bring vegetables from the field → wash and cut → into the fridge.
- **ELT** = take out → **fill first** → then shape it there. Vegetables straight into the fridge, washed when cooking.
- **Data Visualization** = figures as a **picture (chart)** — one chart is understood faster than a thousand numbers.
- **Data Governance** = an organisation's **rules** for data: who owns it, who may see it, how correct, how long to keep.

## Rules
### 1. ETL vs ELT (important)

| | **ETL** | **ELT** |
|---|---|---|
| Order | Extract → **Transform → Load** | Extract → **Load → Transform** |
| Where is the Transform | On a **separate server** | **Inside the Warehouse / Lake** |
| Data | Structured | **All kinds**, large |
| Speed (of loading) | Slow | **Fast** |
| Does raw data stay? | No | **Yes** |
| Privacy | Can be masked **before** loading ✔ | Raw data goes in — be careful |
| Where | Older on-premise | **Cloud** (Snowflake, BigQuery) |
| Tools | Informatica, Talend, SSIS, NiFi | **dbt**, Fivetran, Airbyte |

- **What is in Transform?** Cleaning, removing duplicates, same format, joining, totals, Masking.
- **Staging area** = a **temporary** place in between where raw data is first kept and cleaned.
- **Full load** (all) vs **Incremental load** (only new) · **CDC** (Change Data Capture) = catch only what changed · **Data pipeline** = a path that flows by itself (Airflow).
- **Reverse ETL** = from the warehouse back to apps.

### 2. Data Visualization — which chart when?

| Purpose | Chart |
|---|---|
| **Change over time** | **Line chart** |
| Compare categories | **Bar chart** |
| Part of a whole (few parts) | **Pie / Donut** |
| **Relation of two numbers** | **Scatter plot** |
| Spread (Distribution) | **Histogram** |
| Median, quartile, **outlier** | **Box plot** |
| Density / two categories | **Heat map** |
| On a map | **Choropleth map** |
| Parts of parts | **Treemap** |
| With a third number | Bubble chart |

- **Histogram vs Bar:** Histogram = **continuous numbers**, bars **touch**; Bar = **categories**, with gaps.
- **Bad charts:** Y-axis not starting from 0 (difference looks big), 3-D pie, more than 10 colours, unit not written. Principle: **Data-ink ratio** (Edward Tufte) — less extra decoration.
- Tools: **Power BI, Tableau**, Excel, Grafana, Python (**Matplotlib, Seaborn**), D3.js.

### 3. Data Governance

| Pillar | Meaning |
|---|---|
| **Data Quality** | **Accuracy, Completeness, Consistency, Timeliness, Validity, Uniqueness** (6 measures) |
| **Data Security & Privacy** | Who may see it, DPDP law |
| **Data Ownership** | The person responsible for each data |
| **Metadata / Data Catalog** | "What does this column mean?" |
| **Data Lineage** | **Where the data came from, how it changed** |
| **Retention & Archival** | How many years to keep, then destroy |
| **Master Data Management (MDM)** | **One true list** of citizens, villages ("Golden record") |

| Role | Work |
|---|---|
| **Data Owner** | Decides — who may use it (head of department) |
| **Data Steward** | Looks after daily **quality** |
| **Data Custodian** | Technical storage, backup (IT) |
| **CDO** (Chief Data Officer) | Head of data for the whole organisation |

- **Data Governance = making rules; Data Management = working by the rules.** Framework: **DAMA-DMBOK**.
- India: **NDSAP 2012** (policy of sharing government data), **MDDS** (data standards), **DPDP Act 2023**.
- **Anonymisation** = removing identity **for ever** · **Pseudonymisation** = a code in place of the name (key kept apart) · **NDAP** = NITI Aayog's platform of government data.

## Tricks
- **E-T-L = "wash, then fridge"; E-L-T = "fridge, then wash".** Cloud → **ELT**.
- **Line = time, Bar = comparison, Pie = parts, Scatter = relation, Histogram = spread.**
- **Owner decides, Steward keeps quality, Custodian stores.**

## Examples
**Example 1:** To show the rise and fall of applications over 12 months. Chart? → **Line chart**

**Example 2:** Relation between rain and crop? → **Scatter plot**

**Example 3:** Raw data is first loaded in BigQuery, then cleaned there with SQL. → **ELT**

**Example 4:** "From which source did this figure come, and what changed on the way?" → **Data Lineage**
