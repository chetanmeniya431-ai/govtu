---
title_gu: બિગ ડેટા અને 5 V
title_en: "Big Data: 5Vs, Data Lake and Hadoop"
section: ta-data-analytics
order: 8
marks_weight: 5
---

## આ શું છે?
- **Big Data (બિગ ડેટા)** = એટલો **મોટો, ઝડપી અને જાતજાતનો** ડેટા કે સામાન્ય ડેટાબેઝ (Excel, MySQL) સંભાળી ન શકે.
- ઉદાહરણ: દેશભરની UPI ચુકવણી (રોજ 80 કરોડથી વધુ), CCTV, સેટેલાઇટ, આધાર પ્રમાણીકરણ.
- **ઉકેલ:** એક મોટા સર્વરને બદલે **હજારો સામાન્ય કમ્પ્યુટર** પર કામ વહેંચો (**Distributed**).

## નિયમ
### 1. 5 V (100% ગોખો)

| V | અર્થ | ઉદાહરણ |
|---|---|---|
| **Volume** | **કદ** — TB, PB, EB | વર્ષોની CCTV |
| **Velocity** | **ઝડપ** — કેટલી ઝડપથી આવે | સેકન્ડે હજારો UPI |
| **Variety** | **જાત** — ટેબલ, ફોટો, અવાજ, log | |
| **Veracity** | **સાચાપણું** — ભરોસાપાત્ર? | ખોટા social media સમાચાર |
| **Value** | **કિંમત** — કામની વાત નીકળે? | છેતરપિંડી પકડાઈ |

- પહેલા **3 V** (Doug Laney, 2001): Volume, Velocity, Variety. બીજા V: Variability, Visualization.

**એકમ:** KB → MB → GB → **TB → PB → EB → ZB → YB** (દરેક ×1000; કમ્પ્યુટરમાં ×1024).

### 2. Hadoop (Apache, open-source)

| ભાગ | કામ |
|---|---|
| **HDFS** | **સંગ્રહ** — ફાઇલ ના ટુકડા (**block 128 MB**) ઘણા node પર, દરેકની **3 નકલ** |
| **MapReduce** | **પ્રક્રિયા** — Map (વહેંચી ગણો) → Shuffle → Reduce (ભેગું કરો) |
| **YARN** | **સાધન વ્યવસ્થા** (CPU, RAM) |

- **NameNode** = મુખ્ય (કયો ટુકડો ક્યાં — metadata) · **DataNode** = ખરેખર ડેટા.
- બનાવનાર: **Doug Cutting** (નામ: તેમના દીકરાના રમકડાના હાથી પરથી), 2006; પ્રેરણા Google ના GFS અને MapReduce લેખ.

**Hadoop પરિવાર (નામ-કામ):** **Hive** (SQL જેવું) · **Pig** (script) · **HBase** (NoSQL) · **Sqoop** (RDBMS ↔ HDFS) · **Flume** (log લાવે) · **ZooKeeper** (સંકલન) · **Oozie** (workflow).

| | **MapReduce** | **Apache Spark** |
|---|---|---|
| ક્યાં ગણે | **ડિસ્ક** | **RAM (In-memory)** |
| ઝડપ | ધીમું | **100 ગણું સુધી ઝડપી** |
| પ્રકાર | Batch | Batch + **Streaming + ML** |

- **Kafka** = સતત વહેતા સંદેશ (Streaming) · **Flink** = real-time.

### 3. Data Lake vs Data Warehouse (ખાસ)

| | **Data Warehouse** | **Data Lake** |
|---|---|---|
| ડેટા | **Structured**, સાફ | **બધો — કાચો (Raw)** |
| Schema | **Schema-on-write** (પહેલાં) | **Schema-on-read** (વાંચતી વખતે) |
| કોણ | Business analyst | **Data scientist** |
| ભાવ | વધુ | **ઓછો** |
| સરખામણી | **પાણીની બાટલી** (શુદ્ધ, પૅક) | **તળાવ** (બધું) |
| ઉદાહરણ | Redshift, Snowflake | S3, ADLS, HDFS |

- સંભાળ ન રાખો → Lake બને **Data Swamp** (કાદવ). **Data Lakehouse** = બંનેનું મિશ્રણ (Databricks, **Delta Lake**, Apache Iceberg).

### 4. ઉપયોગ
સરકાર: DBT, GST, આધાર, હવામાન, trafic · બેંક: છેતરપિંડી · દુકાન: ભલામણ · આરોગ્ય: રોગચાળો · Telecom: નંબર છોડનાર ગ્રાહક.

## ટ્રિક
- 5 V: **"કદ, ઝડપ, જાત, સાચું, કિંમત"** → Volume, Velocity, Variety, Veracity, Value.
- **Vera-city = "Vera = સાચું" (Truth)** — સૌથી વધુ ફસાવે: Veracity ≠ Variety.
- **HDFS = સંગ્રહ, MapReduce = ગણતરી, YARN = મેનેજર.**
- **Lake = કાચો, Warehouse = પાકો.**

## ઉદાહરણ
**ઉદાહરણ 1:** ડેટા ખોટો કે અધૂરો હોઈ શકે. કયો V? → **Veracity**

**ઉદાહરણ 2:** HDFS માં 512 MB ની ફાઇલ, block 128 MB, 3 નકલ. Block? જગ્યા? → 4 block × 3 = **12 block**, 512 × 3 = **1,536 MB**

**ઉદાહરણ 3:** ફોટો, PDF, sensor log બધું કાચું સાચવવું, ઉપયોગ પછી વિચારશું. → **Data Lake**

**ઉદાહરણ 4:** વારંવાર એ જ ડેટા પર ગણતરી (ML). MapReduce કે Spark? → **Spark** (In-memory)
