---
title_en: Data Analytics — Last-minute Revision
---

The main points and tricks of every chapter on one page. If you cannot recall something, press the chapter title and read the full page.

### 1. [Data Types and the Analytics Lifecycle](/ta-data-analytics/data-types-lifecycle)

|  | **Structured** | **Semi-structured** | **Unstructured** |
|---|---|---|---|
| Arrangement | Rows and columns, fixed schema | Has **tags / keys**, but flexible | None |
| Examples | Excel, SQL tables, land records | **JSON, XML**, email, log, HTML | **Photos, video, audio**, PDF, social post |
| Where | RDBMS, Data Warehouse | NoSQL (MongoDB) | **Data Lake**, Object storage |
| Analysis | Easy (SQL) | Medium | **Hard** (AI, NLP) |
| Share | ~10–20% | ~5–10% | **~80%** (the most) |

- **S = Straight rows, Semi = JSON, Un = no arrangement (photo).**
- **Email = Semi-structured** (To, Date are arranged; the text is not). A trap.
- **N-O-I-R:** "name, order, difference, zero".
- Lifecycle order: **"D-P-P-B-C-O"** (Discover, Prepare, Plan, Build, Communicate, Operate).

### 2. [Types of Analytics (Descriptive to Prescriptive)](/ta-data-analytics/analytics-types)

|  | Question | Time | Method | In e-Governance |
|---|---|---|---|---|
| **Descriptive** | What **happened**? | Past | Reports, dashboard, average | 12,000 complaints last month |
| **Diagnostic** | **Why**? | Past | **Drill-down**, correlation, root cause | 40% of complaints are about water, from 3 talukas |
| **Predictive** | What **will happen**? | Future | **ML, regression**, forecasting | Will double in summer |
| **Prescriptive** | **What to do**? | Future | **Optimization, simulation**, AI | Send 25 tankers to these villages |

- Order: **"D-D-P-P"** → "**what happened, why, what will happen, what to do**".
- In the question "**forecast**" → **Predictive**; "**recommend**" → **Prescriptive**; "**dashboard / summary**" → **Descriptive**; "**drill-down / root cause**" → **Diagnostic**.
- **Pre-dict = tell in advance; Pre-scribe = a doctor writes the medicine.**

### 3. [Statistics Basics (Mean, Median, Mode, SD)](/ta-data-analytics/statistics-basics)

|  | Formula | When good | Effect of an Outlier |
|---|---|---|---|
| **Mean** | Σx ÷ n | Ordinary data | **Large** |
| **Median** | Arrange; n odd → (n+1)/2-th; even → average of the middle two | **Income, house price** | **None** |
| **Mode** | The most frequent | **Names / types** (shoe size) | None |

- **M-M-M:** Mean = **share equally**, Median = **middle**, Mode = **most in fashion**.
- A crorepati comes to the village → Mean jumps, **Median stays the same**. "Income of a common person" → **Median**.
- SD quickly: difference → square → average → square root (**"D-S-A-R"**).
- All numbers the same → SD = **0**.

### 4. [Data Warehouse and OLAP](/ta-data-analytics/data-warehouse-olap)

| Operation | What | Example |
|---|---|---|
| **Roll-up (Drill-up)** | **Less** detail, more total | Taluka → district; month → year |
| **Drill-down** | **More** detail | Year → month → day |
| **Slice** | Fix **one** dimension | Only "2026" |
| **Dice** | Conditions on **two or more** dimensions | 2025–26 **and** Surat, Rajkot |
| **Pivot (Rotate)** | Turn the view | Rows ↔ columns exchanged |

- **OLT-P = "Payment transactions" (daily), OLA-P = "Analysis".**
- Qualities of a Warehouse: **"S-I-T-N"** — "**SIT-N**" (Subject, Integrated, Time-variant, Non-volatile).
- **Slice = one slice of bread (one condition); Dice = a small cube (many conditions).**
- **Roll-up = climb up (less detail); Drill-down = dig deep.**

### 5. [Star, Snowflake and Fact Constellation Schemas](/ta-data-analytics/star-snowflake-schema)

|  | **Fact Table** | **Dimension Table** |
|---|---|---|
| What | **Measures** (amount, count) + foreign keys | Description (name, city, month) |
| Rows | **Very many** (crores) | Few |
| Columns | Few | More |
| Where | **In the middle** | Around it |
| Example | `sales(date_id, shop_id, item_id, qty, amount)` | `shop(shop_id, name, city, district)` |

- **Fact = numbers (how much), Dimension = questions (who-where-when).**
- **Star = a plain star, fast; Snowflake = branch on branch, normalized; Constellation = many stars (many facts).**
- "**Normalized dimension**" → **Snowflake**. "**Shared dimensions, multiple facts**" → **Fact Constellation / Galaxy**.
- Star = S = Speed.

### 6. [Data Mining](/ta-data-analytics/data-mining)

| Technique | What it does | Learning | Algorithm | Example |
|---|---|---|---|---|
| **Classification** | Puts in a **fixed class** | Supervised | Decision Tree, Naive Bayes, SVM, k-NN | Spam / Not spam; will the loan be repaid? |
| **Regression** | Estimates a **number** | Supervised | Linear regression | House price |
| **Clustering** | Groups **similar** things automatically | **Unsupervised** | **K-Means**, DBSCAN, Hierarchical | Customer groups |
| **Association** | Rule of "come together" | Unsupervised | **Apriori, FP-Growth** | Market Basket |
| **Anomaly / Outlier Detection** | The **unusual** |  | Isolation Forest | Card fraud |
| **Sequential pattern** | In order |  | GSP | Phone → cover → charger |
| Summarization | In short |  |  | Report |

| Measure | Formula | Meaning |
|---|---|---|
| **Support** | (A and B together) ÷ total | How common |
| **Confidence** | (A and B together) ÷ (A) | Chance of B if there is A |
| **Lift** | Confidence ÷ Support(B) | **>1** real relation, **=1** independent, **<1** opposite |

- **Class-ification = the Class exists in advance; Clust-ering = the group forms itself.**
- **Confidence = "of those who bought A, how many bought B".** Divide by **A** (the left).
- KDD order: **"C-I-S-T-M-E-P"**.
- "Market Basket" → **Association / Apriori**.

### 7. [Business Intelligence, DSS and MIS](/ta-data-analytics/bi-dss-mis)

| Level | Who | Decision | System |
|---|---|---|---|
| **Strategic (top)** | Secretary, MD | **Unstructured**, long-term | **EIS / ESS** (Executive) |
| **Tactical (middle)** | Head of department | **Semi-structured** | **DSS, MIS** |
| **Operational (bottom)** | Clerk | **Structured**, daily | **TPS** (Transaction) |

- From the bottom: **"T-M-D-E"** → TPS → MIS → DSS → EIS.
- "**What-if**" → **DSS**. "**Routine report**" → **MIS**. "**Rules + Inference engine**" → **Expert System**.
- MIS = "**Do things right**" (efficiency), DSS = "**Do the right things**" (right decision).
- KPI = "a meter", Dashboard = "the meter board".

### 8. [Big Data and the 5 Vs](/ta-data-analytics/big-data)

| V | Meaning | Example |
|---|---|---|
| **Volume** | **Size** — TB, PB, EB | Years of CCTV |
| **Velocity** | **Speed** — how fast it comes | Thousands of UPI payments a second |
| **Variety** | **Kinds** — tables, photos, sound, log |  |
| **Veracity** | **Truth** — can it be trusted? | False social media news |
| **Value** | **Worth** — does something useful come out? | Fraud was caught |

|  | **Data Warehouse** | **Data Lake** |
|---|---|---|
| Data | **Structured**, clean | **All — raw** |
| Schema | **Schema-on-write** (before) | **Schema-on-read** (while reading) |
| Who | Business analyst | **Data scientist** |
| Price | More | **Less** |
| Like | A **bottle of water** (pure, packed) | A **lake** (everything) |
| Examples | Redshift, Snowflake | S3, ADLS, HDFS |

- 5 Vs: **"size, speed, kinds, truth, worth"** → Volume, Velocity, Variety, Veracity, Value.
- **Vera-city = "Vera = true" (Truth)** — the biggest trap: Veracity ≠ Variety.
- **HDFS = storage, MapReduce = calculation, YARN = manager.**
- **Lake = raw, Warehouse = ready.**

### 9. [ETL/ELT, Visualization and Data Governance](/ta-data-analytics/etl-visualization-governance)

|  | **ETL** | **ELT** |
|---|---|---|
| Order | Extract → **Transform → Load** | Extract → **Load → Transform** |
| Where is Transform | On a **separate server** | **Inside the Warehouse / Lake** |
| Data | Structured | **All kinds**, large |
| Speed (of loading) | Slow | **Fast** |
| Is raw data kept? | No | **Yes** |
| Privacy | Can be masked **before** loading ✔ | Raw data goes in — take care |
| Where | Old on-premise | **Cloud** (Snowflake, BigQuery) |
| Tools | Informatica, Talend, SSIS, NiFi | **dbt**, Fivetran, Airbyte |

- **E-T-L = "wash, then the fridge"; E-L-T = "fridge first, wash later".** Cloud → **ELT**.
- **Line = time, Bar = comparison, Pie = share, Scatter = relation, Histogram = spread.**
- **The Owner decides, the Steward takes care (quality), the Custodian stores.**
