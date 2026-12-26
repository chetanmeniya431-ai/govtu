---
title_gu: ડેટા એનાલિટિક્સ — છેલ્લી રિવિઝન
title_en: Data Analytics — Last-minute Revision
---

દરેક પ્રકરણના મુખ્ય મુદ્દા અને ટ્રિક, એક જ પાના પર. કંઈ યાદ ન આવે તો પ્રકરણનું શીર્ષક દબાવી આખું પાનું વાંચો.

### 1. [ડેટાના પ્રકાર અને એનાલિટિક્સ લાઇફસાઇકલ](/ta-data-analytics/data-types-lifecycle)

|  | **Structured** | **Semi-structured** | **Unstructured** |
|---|---|---|---|
| ગોઠવણી | હાર-કૉલમ, નક્કી schema | **Tag / key** છે, પણ લવચીક | કોઈ નહીં |
| ઉદાહરણ | Excel, SQL ટેબલ, જમીન રેકોર્ડ | **JSON, XML**, ઈમેલ, log, HTML | **ફોટો, વીડિયો, ઑડિયો**, PDF, social post |
| ક્યાં | RDBMS, Data Warehouse | NoSQL (MongoDB) | **Data Lake**, Object storage |
| વિશ્લેષણ | સહેલું (SQL) | મધ્યમ | **અઘરું** (AI, NLP) |
| ભાગ | ~10–20% | ~5–10% | **~80%** (સૌથી વધુ) |

- **S = સીધી હાર, Semi = JSON, Un = ઉપાડી ન શકાય એવો (ફોટો).**
- **ઈમેલ = Semi-structured** (To, Date ગોઠવેલા; લખાણ નહીં). પ્રશ્ન ફસાવે.
- **N-O-I-R:** "નામ, ક્રમ, ફરક, શૂન્ય".
- Lifecycle ક્રમ: **"D-P-P-B-C-O"** (Discover, Prepare, Plan, Build, Communicate, Operate).

### 2. [એનાલિટિક્સના પ્રકાર (Descriptive થી Prescriptive)](/ta-data-analytics/analytics-types)

|  | પ્રશ્ન | સમય | રીત | e-Governance માં |
|---|---|---|---|---|
| **Descriptive** | શું **થયું**? | ભૂતકાળ | રિપોર્ટ, dashboard, સરેરાશ | ગયા મહિને 12,000 ફરિયાદ |
| **Diagnostic** | **કેમ**? | ભૂતકાળ | **Drill-down**, correlation, root cause | 40% ફરિયાદ પાણીની, 3 તાલુકામાંથી |
| **Predictive** | શું **થશે**? | ભવિષ્ય | **ML, regression**, forecasting | ઉનાળામાં બમણી થશે |
| **Prescriptive** | **શું કરવું**? | ભવિષ્ય | **Optimization, simulation**, AI | 25 ટેન્કર આ ગામોમાં મોકલો |

- ક્રમ: **"D-D-P-P"** → "**શું થયું, કેમ થયું, શું થશે, શું કરવું**".
- પ્રશ્નમાં "**forecast / આગાહી**" → **Predictive**; "**recommend / સૂચવે**" → **Prescriptive**; "**dashboard / summary**" → **Descriptive**; "**drill-down / root cause**" → **Diagnostic**.
- **Pre-dict = પહેલાં કહેવું; Pre-scribe = ડૉક્ટર દવા લખે.**

### 3. [આંકડાશાસ્ત્રના પાયા (Mean, Median, Mode, SD)](/ta-data-analytics/statistics-basics)

|  | સૂત્ર | ક્યારે સારું | Outlier ની અસર |
|---|---|---|---|
| **Mean** | Σx ÷ n | સામાન્ય ડેટા | **ઘણી** |
| **Median** | ગોઠવો; n એકી → (n+1)/2 મું; બેકી → વચ્ચેના બેની સરેરાશ | **આવક, ઘરનો ભાવ** | **નહીં** |
| **Mode** | સૌથી વધુ વાર | **નામ / પ્રકાર** (જૂતાનું માપ) | નહીં |

- **M-M-M:** Mean = **સરખું વહેંચો**, Median = **વચ્ચે**, Mode = **સૌથી ફેશનમાં**.
- કરોડપતિ ગામમાં આવે → Mean ઊછળે, **Median એ જ**. "સામાન્ય માણસની આવક" → **Median**.
- SD ઝડપથી: તફાવત → વર્ગ → સરેરાશ → વર્ગમૂળ (**"ત-વ-સ-મૂ"**).
- બધી સંખ્યા સરખી → SD = **0**.

### 4. [ડેટા વેરહાઉસ અને OLAP](/ta-data-analytics/data-warehouse-olap)

| ક્રિયા | શું | ઉદાહરણ |
|---|---|---|
| **Roll-up (Drill-up)** | વિગત **ઓછી**, સરવાળો વધુ | તાલુકો → જિલ્લો; મહિનો → વર્ષ |
| **Drill-down** | વિગત **વધુ** | વર્ષ → મહિનો → દિવસ |
| **Slice** | **એક** dimension નક્કી કરો | ફક્ત "2026" |
| **Dice** | **બે કે વધુ** dimension પર શરત | 2025–26 **અને** સુરત, રાજકોટ |
| **Pivot (Rotate)** | ખૂણો ફેરવો | હાર ↔ કૉલમ અદલાબદલી |

- **OLT-P = "Paisa નો વ્યવહાર" (રોજ), OLA-P = "Analysis".**
- Warehouse ગુણ: **"S-I-T-N"** — "**સીટ-એન**" (Subject, Integrated, Time-variant, Non-volatile).
- **Slice = બ્રેડની એક સ્લાઇસ (એક શરત); Dice = નાનો ઘન (ઘણી શરત).**
- **Roll-up = ઉપર ચડો (ઓછી વિગત); Drill-down = ઊંડે ખોદો.**

### 5. [સ્ટાર, સ્નોફ્લેક અને ફેક્ટ કોન્સ્ટેલેશન સ્કીમા](/ta-data-analytics/star-snowflake-schema)

|  | **Fact Table** | **Dimension Table** |
|---|---|---|
| શું | **Measure** (રકમ, સંખ્યા) + foreign keys | વર્ણન (નામ, શહેર, મહિનો) |
| હાર | **બહુ વધુ** (કરોડો) | ઓછી |
| કૉલમ | ઓછી | વધુ |
| ક્યાં | **વચ્ચે** | આજુબાજુ |
| ઉદાહરણ | `sales(date_id, shop_id, item_id, qty, amount)` | `shop(shop_id, name, city, district)` |

- **Fact = આંકડા (કેટલું), Dimension = પ્રશ્ન (કોણ-ક્યાં-ક્યારે).**
- **Star = સાદો તારો, ઝડપી; Snowflake = ડાળી-ડાળી, normalized; Constellation = ઘણા તારા (ઘણા fact).**
- "**Normalized dimension**" → **Snowflake**. "**Shared dimensions, multiple facts**" → **Fact Constellation / Galaxy**.
- Star = S = Speed.

### 6. [ડેટા માઇનિંગ (Data Mining)](/ta-data-analytics/data-mining)

| ટેકનિક | શું કરે | શીખવું | Algorithm | ઉદાહરણ |
|---|---|---|---|---|
| **Classification** | **નક્કી વર્ગ**માં મૂકે | Supervised | Decision Tree, Naive Bayes, SVM, k-NN | Spam / Not spam; લોન પાછી આપશે? |
| **Regression** | **સંખ્યા**નો અંદાજ | Supervised | Linear regression | ઘરનો ભાવ |
| **Clustering** | **સરખા** ને આપમેળે જૂથમાં | **Unsupervised** | **K-Means**, DBSCAN, Hierarchical | ગ્રાહકના જૂથ |
| **Association** | "સાથે આવે" નો નિયમ | Unsupervised | **Apriori, FP-Growth** | Market Basket |
| **Anomaly / Outlier Detection** | **અજુગતું** |  | Isolation Forest | Card છેતરપિંડી |
| **Sequential pattern** | ક્રમમાં |  | GSP | ફોન → કવર → ચાર્જર |
| Summarization | ટૂંકમાં |  |  | રિપોર્ટ |

| માપ | સૂત્ર | અર્થ |
|---|---|---|
| **Support** | (A અને B સાથે) ÷ કુલ | કેટલું સામાન્ય |
| **Confidence** | (A અને B સાથે) ÷ (A) | A હોય તો B ની શક્યતા |
| **Lift** | Confidence ÷ Support(B) | **>1** સાચો સંબંધ, **=1** સ્વતંત્ર, **<1** ઊલટો |

- **Class-ification = વર્ગ (Class) પહેલેથી છે; Clust-ering = ટોળું પોતે બને.**
- **Confidence = "A લીધું હોય તેમાંથી કેટલાએ B".** ભાગાકાર નીચે **A** (ડાબો).
- KDD ક્રમ: **"C-I-S-T-M-E-P"**.
- "Market Basket" → **Association / Apriori**.

### 7. [બિઝનેસ ઇન્ટેલિજન્સ, DSS અને MIS](/ta-data-analytics/bi-dss-mis)

| સ્તર | કોણ | નિર્ણય | સિસ્ટમ |
|---|---|---|---|
| **Strategic (ઉપર)** | સચિવ, MD | **Unstructured**, લાંબા ગાળાનો | **EIS / ESS** (Executive) |
| **Tactical (વચ્ચે)** | વિભાગ વડા | **Semi-structured** | **DSS, MIS** |
| **Operational (નીચે)** | ક્લાર્ક | **Structured**, રોજનો | **TPS** (Transaction) |

- નીચેથી ઉપર: **"T-M-D-E"** → TPS → MIS → DSS → EIS.
- "**What-if**" → **DSS**. "**Routine report**" → **MIS**. "**Rules + Inference engine**" → **Expert System**.
- MIS = "**Do things right**" (કાર્યક્ષમતા), DSS = "**Do the right things**" (સાચો નિર્ણય).
- KPI = "મીટર", Dashboard = "મીટર બોર્ડ".

### 8. [બિગ ડેટા અને 5 V](/ta-data-analytics/big-data)

| V | અર્થ | ઉદાહરણ |
|---|---|---|
| **Volume** | **કદ** — TB, PB, EB | વર્ષોની CCTV |
| **Velocity** | **ઝડપ** — કેટલી ઝડપથી આવે | સેકન્ડે હજારો UPI |
| **Variety** | **જાત** — ટેબલ, ફોટો, અવાજ, log |  |
| **Veracity** | **સાચાપણું** — ભરોસાપાત્ર? | ખોટા social media સમાચાર |
| **Value** | **કિંમત** — કામની વાત નીકળે? | છેતરપિંડી પકડાઈ |

|  | **Data Warehouse** | **Data Lake** |
|---|---|---|
| ડેટા | **Structured**, સાફ | **બધો — કાચો (Raw)** |
| Schema | **Schema-on-write** (પહેલાં) | **Schema-on-read** (વાંચતી વખતે) |
| કોણ | Business analyst | **Data scientist** |
| ભાવ | વધુ | **ઓછો** |
| સરખામણી | **પાણીની બાટલી** (શુદ્ધ, પૅક) | **તળાવ** (બધું) |
| ઉદાહરણ | Redshift, Snowflake | S3, ADLS, HDFS |

- 5 V: **"કદ, ઝડપ, જાત, સાચું, કિંમત"** → Volume, Velocity, Variety, Veracity, Value.
- **Vera-city = "Vera = સાચું" (Truth)** — સૌથી વધુ ફસાવે: Veracity ≠ Variety.
- **HDFS = સંગ્રહ, MapReduce = ગણતરી, YARN = મેનેજર.**
- **Lake = કાચો, Warehouse = પાકો.**

### 9. [ETL/ELT, વિઝ્યુઅલાઇઝેશન અને ડેટા ગવર્નન્સ](/ta-data-analytics/etl-visualization-governance)

|  | **ETL** | **ELT** |
|---|---|---|
| ક્રમ | Extract → **Transform → Load** | Extract → **Load → Transform** |
| Transform ક્યાં | **અલગ સર્વર** પર | **Warehouse / Lake ની અંદર** |
| ડેટા | Structured | **બધો**, મોટો |
| ઝડપ (ભરવાની) | ધીમી | **ઝડપી** |
| કાચો ડેટા રહે? | ના | **હા** |
| ગોપનીયતા | ભરતા **પહેલાં** ઢાંકી શકાય ✔ | કાચો અંદર જાય — ધ્યાન રાખો |
| ક્યાં | જૂનું on-premise | **Cloud** (Snowflake, BigQuery) |
| સાધન | Informatica, Talend, SSIS, NiFi | **dbt**, Fivetran, Airbyte |

- **E-T-L = "ધોઈને ફ્રિજ"; E-L-T = "ફ્રિજ પછી ધોવું".** Cloud → **ELT**.
- **Line = સમય, Bar = સરખામણી, Pie = ભાગ, Scatter = સંબંધ, Histogram = ફેલાવો.**
- **Owner નક્કી કરે, Steward સાચવે (ગુણવત્તા), Custodian સંગ્રહે.**
