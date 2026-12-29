---
title_en: "Big Data: 5Vs, Data Lake and Hadoop"
---

## What is it?
- **Big Data** = data so **large, fast and varied** that an ordinary database (Excel, MySQL) cannot handle it.
- Examples: UPI payments of the whole country (more than 80 crore a day), CCTV, satellites, Aadhaar authentication.
- **Solution:** instead of one big server, divide the work among **thousands of ordinary computers** (**Distributed**).

## Rules
### 1. The 5 Vs (learn 100%)

| V | Meaning | Example |
|---|---|---|
| **Volume** | **Size** — TB, PB, EB | CCTV of years |
| **Velocity** | **Speed** — how fast it comes | Thousands of UPI per second |
| **Variety** | **Kinds** — table, photo, sound, log | |
| **Veracity** | **Truth** — is it reliable? | False social media news |
| **Value** | **Worth** — does something useful come out? | Fraud was caught |

- First there were **3 Vs** (Doug Laney, 2001): Volume, Velocity, Variety. Other Vs: Variability, Visualization.

**Units:** KB → MB → GB → **TB → PB → EB → ZB → YB** (each ×1000; ×1024 in computers).

### 2. Hadoop (Apache, open-source)

| Part | What it does |
|---|---|
| **HDFS** | **Storage** — pieces of a file (**block 128 MB**) on many nodes, **3 copies** of each |
| **MapReduce** | **Processing** — Map (divide and count) → Shuffle → Reduce (combine) |
| **YARN** | **Managing resources** (CPU, RAM) |

- **NameNode** = the head (which piece is where — metadata) · **DataNode** = the real data.
- Made by: **Doug Cutting** (named after their son's toy elephant), 2006; inspired by Google's GFS and MapReduce papers.

**The Hadoop family (name–job):** **Hive** (like SQL) · **Pig** (script) · **HBase** (NoSQL) · **Sqoop** (RDBMS ↔ HDFS) · **Flume** (brings logs) · **ZooKeeper** (coordination) · **Oozie** (workflow).

| | **MapReduce** | **Apache Spark** |
|---|---|---|
| Where it calculates | **Disk** | **RAM (In-memory)** |
| Speed | Slow | **Up to 100 times faster** |
| Type | Batch | Batch + **Streaming + ML** |

- **Kafka** = continuously flowing messages (Streaming) · **Flink** = real-time.

### 3. Data Lake vs Data Warehouse (important)

| | **Data Warehouse** | **Data Lake** |
|---|---|---|
| Data | **Structured**, clean | **Everything — Raw** |
| Schema | **Schema-on-write** (before) | **Schema-on-read** (while reading) |
| Who | Business analyst | **Data scientist** |
| Price | More | **Less** |
| Like | A **water bottle** (pure, packed) | A **lake** (everything) |
| Examples | Redshift, Snowflake | S3, ADLS, HDFS |

- Not looked after → a Lake becomes a **Data Swamp** (mud). **Data Lakehouse** = a mix of both (Databricks, **Delta Lake**, Apache Iceberg).

### 4. Uses
Government: DBT, GST, Aadhaar, weather, traffic · Bank: fraud · Shop: recommendations · Health: epidemics · Telecom: customers who leave.

## Tricks
- 5 Vs: **"size, speed, kinds, truth, worth"** → Volume, Velocity, Variety, Veracity, Value.
- **Vera-city = "Vera = true" (Truth)** — the biggest trap: Veracity ≠ Variety.
- **HDFS = storage, MapReduce = calculation, YARN = manager.**
- **Lake = raw, Warehouse = processed.**

## Examples
**Example 1:** The data may be wrong or incomplete. Which V? → **Veracity**

**Example 2:** A 512 MB file in HDFS, block 128 MB, 3 copies. Blocks? Space? → 4 blocks × 3 = **12 blocks**, 512 × 3 = **1,536 MB**

**Example 3:** Keep photos, PDFs, sensor logs all raw and think of the use later. → **Data Lake**

**Example 4:** Repeated calculation on the same data (ML). MapReduce or Spark? → **Spark** (In-memory)
