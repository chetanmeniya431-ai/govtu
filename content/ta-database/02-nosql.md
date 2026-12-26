---
title_gu: NoSQL ડેટાબેઝ અને SQL vs NoSQL
title_en: NoSQL Databases and SQL vs NoSQL
section: ta-database
order: 2
marks_weight: 4
---

## આ શું છે?
- **SQL ડેટાબેઝ** = નક્કી ખાનાંવાળું **ફોર્મ**: દરેકે એ જ ખાનાં ભરવાનાં. **NoSQL** = **ખાલી ડાયરી**: દરેક પાનું જુદું ચાલે.
- **NoSQL = "Not Only SQL"** — ટેબલ સિવાયની રીતે સંગ્રહ; **Big Data**, ઝડપથી બદલાતો અને ઘણા સર્વરમાં ફેલાયેલો ડેટા.
- ક્યારે જરૂર પડી? Facebook, Amazon, Google ને કરોડો લોકોનો જુદા-જુદા પ્રકારનો ડેટા **ઘણાં સામાન્ય સર્વર** પર રાખવો હતો.

## નિયમ
### 1. NoSQL ના 4 પ્રકાર (અગત્યનું)

| પ્રકાર | કેવું | ઉદાહરણ | ક્યાં |
|---|---|---|---|
| **Key-Value** | ચાવી → કિંમત (શબ્દકોશ) | **Redis**, DynamoDB, Memcached | Cache, session, cart |
| **Document** | JSON/BSON દસ્તાવેજ | **MongoDB**, CouchDB, Firestore | Catalogue, CMS |
| **Column-family (Wide-column)** | કૉલમ-જૂથ પ્રમાણે | **Cassandra, HBase**, Bigtable | Log, IoT, ઘણું લખાણ |
| **Graph** | **Node + Edge** (સંબંધ) | **Neo4j**, Amazon Neptune | Social network, છેતરપિંડી શોધ |

- નવું: **Vector DB** (AI/RAG માટે — Pinecone, Milvus, pgvector), **Time-series** (InfluxDB).

### 2. SQL vs NoSQL (ગોખો)

| | **SQL (Relational)** | **NoSQL** |
|---|---|---|
| ગોઠવણી | ટેબલ | Document, Key-Value, Column, Graph |
| **Schema** | **નક્કી (Fixed)** | **લવચીક (Dynamic)** |
| **Scaling** | **Vertical** (મોટું મશીન) મુખ્યત્વે | **Horizontal** (વધુ મશીન — Sharding) |
| ભરોસો | **ACID** | **BASE** (ઘણામાં) |
| Join | મજબૂત | ઓછા / નહીં — સાથે જ રાખો (**Embed**) |
| ભાષા | **SQL** (પ્રમાણિત) | દરેકની જુદી |
| ક્યારે | બેંક, પગાર, હિસાબ — **ચોકસાઈ** | Social media, IoT, catalog — **ઝડપ અને કદ** |
| ઉદાહરણ | MySQL, Oracle, PostgreSQL | MongoDB, Redis, Cassandra |

### 3. BASE (ACID નો ઢીલો ભાઈ)
- **B**asically **A**vailable (મોટેભાગે જવાબ આપે) · **S**oft state (સ્થિતિ બદલાતી રહે) · **E**ventual consistency (**થોડી વારે બધે સરખું** થાય — જેમ Instagram ના like).

### 4. MongoDB ઝડપથી

| SQL | MongoDB |
|---|---|
| Database | Database |
| Table | **Collection** |
| Row | **Document** |
| Column | Field |
| Join | Embed / `$lookup` |
| Primary key | `_id` (આપમેળે) |

```js
db.farmers.insertOne({ name: "કાનજી", village: "ધોળકા", crops: ["ડાંગર", "ઘઉં"] })
db.farmers.find({ village: "ધોળકા" }, { name: 1, _id: 0 })
```
- **BSON** = Binary JSON · એક document મહત્તમ **16 MB**.

### 5. ફેલાવવું અને નકલ
- **Sharding** = ડેટાના **ભાગ પાડી** જુદા સર્વર પર (લખવાની ઝડપ) · **Replication** = **નકલ** ઘણા સર્વર પર (ભરોસો, વાંચવાની ઝડપ).
- **Redis** = **In-memory** (RAM) → માઇક્રોસેકન્ડમાં; એટલે cache માટે.
- **NewSQL** = SQL + ACID + Horizontal scaling: Google Spanner, CockroachDB, TiDB.
- **Polyglot persistence** = એક એપમાં જુદા કામ માટે જુદા ડેટાબેઝ.

## ટ્રિક
- **4 પ્રકાર: "K-D-C-G"** — Key-value (Redis), Document (MongoDB), Column (Cassandra), Graph (Neo4j).
- **"સંબંધ જ મહત્વનો" (મિત્રના મિત્ર) → Graph**. "**પૈસા**" → SQL (ACID).
- **SQL = ઉપર વધો (Up), NoSQL = બાજુમાં વધો (Out).**
- NoSQL નો અર્થ "SQL નહીં" **નહીં**, પણ "**Not Only SQL**".

## ઉદાહરણ
**ઉદાહરણ 1:** ઉપયોગકર્તાના login session ઝડપથી રાખવા. કયો પ્રકાર? → **Key-Value (Redis)**

**ઉદાહરણ 2:** બેંક એકથી બીજા ખાતામાં પૈસા. SQL કે NoSQL? → **SQL (ACID)**

**ઉદાહરણ 3:** ઈ-કોમર્સમાં મોબાઇલ, સાડી, પુસ્તક — દરેકના ગુણ જુદા. → **Document (MongoDB)** — લવચીક schema

**ઉદાહરણ 4:** ફોટો પર like કર્યો, બીજા શહેરમાં 2 સેકન્ડ પછી દેખાયો. → **Eventual consistency**
