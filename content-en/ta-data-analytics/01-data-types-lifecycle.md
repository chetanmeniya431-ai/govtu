---
title_en: Types of Data and Data Analytics Lifecycle
---

## What is it?
- **Data Analytics** = **finding useful things** in raw data so that the **right decision** is taken. A shopkeeper sees: "more umbrellas sell in the monsoon" → more stock in June.
- The ladder: **Data (36, 48) → Information (Ramesh's 36 marks) → Knowledge (Ramesh is weak in maths) → Wisdom (give extra tuition in maths)** = **DIKW Pyramid**.
- **Structured** = arranged in a table · **Semi-structured** = some arrangement (JSON) · **Unstructured** = no arrangement (photo, video).

## Rules
### 1. The 3 types of data (important)

| | **Structured** | **Semi-structured** | **Unstructured** |
|---|---|---|---|
| Arrangement | Rows-columns, fixed schema | Has **tags / keys**, but flexible | None |
| Examples | Excel, SQL table, land records | **JSON, XML**, email, log, HTML | **Photo, video, audio**, PDF, social post |
| Where | RDBMS, Data Warehouse | NoSQL (MongoDB) | **Data Lake**, Object storage |
| Analysis | Easy (SQL) | Medium | **Hard** (AI, NLP) |
| Share | ~10–20% | ~5–10% | **~80%** (most) |

**Another way:** **Qualitative** (quality — colour, district) vs **Quantitative** (number: **Discrete** — 3 children; **Continuous** — height 165.4 cm).

**4 levels of measurement (N-O-I-R):**

| Level | Meaning | Example | Can we average? |
|---|---|---|---|
| **Nominal** | Only names | Gender, district | No (Mode) |
| **Ordinal** | Has order, difference not fixed | First/second class, satisfaction 1–5 | Median |
| **Interval** | Equal differences, **no true zero** | Temperature °C, year | Yes |
| **Ratio** | **True zero** | Age, income, weight | Yes, everything |

- **Primary data** (collected by yourself — survey) vs **Secondary** (by others — Census).

### 2. Data Analytics Lifecycle — 6 phases (EMC model)

| # | Phase | What to do |
|---|---|---|
| 1 | **Discovery** | What is the problem? Where is the data? |
| 2 | **Data Preparation** | Collect, **Cleaning** — **most time** (~60–80%) |
| 3 | **Model Planning** | Which method to use |
| 4 | **Model Building** | Build and test the model |
| 5 | **Communicate Results** | Charts, report |
| 6 | **Operationalize** | Put into daily work |

- Another well-known one: **CRISP-DM** — Business Understanding → Data Understanding → Data Preparation → Modeling → Evaluation → Deployment.
- **The lifecycle of data itself:** Create → Store → Use → Share → Archive → Destroy.

### 3. Data Cleaning
Missing values (NULL → average/remove) · **Duplicates** · **Outlier** (age 250) · different formats (12/01/26 vs 2026-01-12) · spelling of names (Ahmedabad / Amdavad).

- **Normalization / Scaling** = bringing numbers of different sizes between **0 and 1**: (x − min) ÷ (max − min). 50 in 0–200 → 50 ÷ 200 = **0.25**.

### 4. Use in e-Governance

| Field | What happens |
|---|---|
| **Assistance (DBT)** | Finding **duplicate / fake beneficiaries** |
| **Tax (GST, IT)** | Catching evasion (GSTN Analytics, Project Insight) |
| **Farming** | Crop estimates, market prices |
| **Health** | Where an epidemic will spread |
| **Police** | Crime areas (Hotspot), traffic |
| **Education** | Students who drop out (Gujarat: **Vidya Samiksha Kendra**) |
| **Complaints** | Root cause in CPGRAMS |
| **Dashboard** | **CM Dashboard, DARPAN, PRAGATI** |

## Tricks
- **S = Straight rows, Semi = JSON, Un = cannot be put in rows (photo).**
- **Email = Semi-structured** (To, Date are arranged; the text is not). A trap question.
- **N-O-I-R:** "name, order, difference, zero".
- Lifecycle order: **"D-P-P-B-C-O"** (Discover, Prepare, Plan, Build, Communicate, Operate).

## Examples
**Example 1:** A CCTV video. Type? → **Unstructured** · An XML file? → **Semi-structured**

**Example 2:** "40°C is twice as hot as 20°C" — true? → **No** (Interval — no true zero)

**Example 3:** Which phase of analytics takes the most time? → **Data Preparation**

**Example 4:** Assistance in two villages on the same Aadhaar. Which use? → **finding duplicate beneficiaries (DBT)**
