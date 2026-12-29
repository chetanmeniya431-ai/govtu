---
title_en: NoSQL Databases and SQL vs NoSQL
---

## What is it?
- **SQL database** = a **form** with fixed boxes: everyone fills the same boxes. **NoSQL** = an **empty diary**: each page may differ.
- **NoSQL = "Not Only SQL"** — storage in ways other than tables; for **Big Data**, data that changes fast and is spread over many servers.
- When was it needed? Facebook, Amazon and Google had to keep many kinds of data of crores of people on **many ordinary servers**.

## Rules
### 1. The 4 types of NoSQL (important)

| Type | What it is like | Examples | Where |
|---|---|---|---|
| **Key-Value** | Key → value (a dictionary) | **Redis**, DynamoDB, Memcached | Cache, session, cart |
| **Document** | JSON/BSON document | **MongoDB**, CouchDB, Firestore | Catalogue, CMS |
| **Column-family (Wide-column)** | By groups of columns | **Cassandra, HBase**, Bigtable | Log, IoT, heavy writing |
| **Graph** | **Node + Edge** (relations) | **Neo4j**, Amazon Neptune | Social network, finding fraud |

- New: **Vector DB** (for AI/RAG — Pinecone, Milvus, pgvector), **Time-series** (InfluxDB).

### 2. SQL vs NoSQL (learn by heart)

| | **SQL (Relational)** | **NoSQL** |
|---|---|---|
| Arrangement | Tables | Document, Key-Value, Column, Graph |
| **Schema** | **Fixed** | **Flexible (Dynamic)** |
| **Scaling** | Mainly **Vertical** (bigger machine) | **Horizontal** (more machines — Sharding) |
| Reliability | **ACID** | **BASE** (in many) |
| Join | Strong | Few / none — keep together (**Embed**) |
| Language | **SQL** (standard) | Each has its own |
| When | Bank, salary, accounts — **accuracy** | Social media, IoT, catalog — **speed and size** |
| Examples | MySQL, Oracle, PostgreSQL | MongoDB, Redis, Cassandra |

### 3. BASE (the relaxed brother of ACID)
- **B**asically **A**vailable (answers most of the time) · **S**oft state (the state keeps changing) · **E**ventual consistency (**the same everywhere after a while** — like Instagram likes).

### 4. MongoDB quickly

| SQL | MongoDB |
|---|---|
| Database | Database |
| Table | **Collection** |
| Row | **Document** |
| Column | Field |
| Join | Embed / `$lookup` |
| Primary key | `_id` (automatic) |

```js
db.farmers.insertOne({ name: "Kanji", village: "Dholka", crops: ["Paddy", "Wheat"] })
db.farmers.find({ village: "Dholka" }, { name: 1, _id: 0 })
```
- **BSON** = Binary JSON · one document is at most **16 MB**.

### 5. Spreading and copying
- **Sharding** = **dividing** data into parts on different servers (writing speed) · **Replication** = **copies** on many servers (reliability, reading speed).
- **Redis** = **In-memory** (RAM) → in microseconds; so it is used for cache.
- **NewSQL** = SQL + ACID + Horizontal scaling: Google Spanner, CockroachDB, TiDB.
- **Polyglot persistence** = different databases for different jobs in one app.

## Tricks
- **4 types: "K-D-C-G"** — Key-value (Redis), Document (MongoDB), Column (Cassandra), Graph (Neo4j).
- **"The relation itself matters" (friend of a friend) → Graph**. "**Money**" → SQL (ACID).
- **SQL = grow Up, NoSQL = grow Out.**
- NoSQL does **not** mean "no SQL", but "**Not Only SQL**".

## Examples
**Example 1:** To keep users' login sessions for quick use. Which type? → **Key-Value (Redis)**

**Example 2:** A bank moves money between accounts. SQL or NoSQL? → **SQL (ACID)**

**Example 3:** In e-commerce: mobile, sari, book — each has different attributes. → **Document (MongoDB)** — flexible schema

**Example 4:** You liked a photo and it was seen in another city 2 seconds later. → **Eventual consistency**
