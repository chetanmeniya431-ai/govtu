---
title_en: Business Intelligence, DSS and MIS
---

## What is it?
- **Business Intelligence (BI)** = making decisions easy by turning an organisation's data into **reports, charts, dashboards** — a car's **meter board**: speed, petrol, heat at a glance.
- **MIS (Management Information System)** = **regular reports in a fixed format** for managers — a monthly attendance sheet.
- **DSS (Decision Support System)** = a system that tests "**what if we do this?**" for **hard, unfixed** decisions.

## Rules
### 1. Levels of an organisation and systems (learn by heart)

| Level | Who | Decision | System |
|---|---|---|---|
| **Strategic (top)** | Secretary, MD | **Unstructured**, long-term | **EIS / ESS** (Executive) |
| **Tactical (middle)** | Head of department | **Semi-structured** | **DSS, MIS** |
| **Operational (bottom)** | Clerk | **Structured**, daily | **TPS** (Transaction) |

- **KWS / OAS** = knowledge workers, office (Word, CAD). **ES (Expert System)** = an expert's knowledge + rules (**Knowledge Base + Inference Engine**).

### 2. MIS vs DSS (important)

| | **MIS** | **DSS** |
|---|---|---|
| What it gives | **Fixed reports** | **Options and their effect** |
| Decision | Structured | **Semi / Unstructured** |
| Time | Regular (daily, monthly) | **When needed** |
| Data | Internal (from TPS) | Internal + **external** |
| Method | Summary | **Model, What-if, Goal-seek** |
| Example | Monthly salary sheet | "Where to open a new branch?" |

**3 parts of a DSS:** **Data Base** (data) · **Model Base** (mathematical models) · **User Interface (Dialogue)**. (4 if a Knowledge base is added.)
**Types of DSS:** Data-driven, Model-driven, Knowledge-driven, Document-driven, **GDSS** (group).

**MIS reports:** **Scheduled** (regular) · **Exception** (only the unusual — attendance below 90%) · **Demand** (when asked) · Summary.

### 3. Parts of BI
**Sources (ERP, CRM, Excel) → ETL → Data Warehouse → OLAP / Mining → Dashboard, Report**

| Term | Meaning |
|---|---|
| **KPI** | Measure of success — "95% disposed in time" |
| **Dashboard** | Main figures on one screen, **live** |
| **Scorecard** | Result against target (**Balanced Scorecard:** Financial, Customer, Internal process, Learning) |
| **Self-service BI** | The officer makes charts personally |
| **Drill-down** | Click for deeper detail |

- Tools: **Power BI** (Microsoft), **Tableau** (Salesforce), Qlik, Looker (Google), Apache **Superset**, **Metabase**.
- **BI vs Business Analytics:** BI = "what happened, what is now" (Descriptive); BA = "what will happen, what to do" (Predictive/Prescriptive).

### 4. Examples in government
**CM Dashboard (Gujarat)** — daily performance of schemes and districts · **PRAGATI** — PM's review of projects · **DARPAN** (NIC) — DBT schemes · **PM GatiShakti** — GIS-based decisions (DSS) · CPGRAMS dashboard.
- Others: **ERP** (the whole organisation on one software — SAP), **CRM** (customer relations), **SCM** (supply).

## Tricks
- From the bottom: **"T-M-D-E"** → TPS → MIS → DSS → EIS.
- "**What-if**" → **DSS**. "**Routine report**" → **MIS**. "**Rules + Inference engine**" → **Expert System**.
- MIS = "**Do things right**" (efficiency), DSS = "**Do the right things**" (right decision).
- KPI = "a meter", Dashboard = "the meter board".

## Examples
**Example 1:** "If the pension is made ₹1,250 instead of ₹1,000, what is the effect on the budget?" Which system? → **DSS (What-if)**

**Example 2:** A report only of talukas with disposal below 70%. Which type? → **Exception report**

**Example 3:** The system that enters daily certificates? → **TPS**

**Example 4:** Which is **not** in the Balanced Scorecard? (A) Financial (B) Customer (C) Political (D) Learning → **C**
