---
title_gu: ETL/ELT, વિઝ્યુઅલાઇઝેશન અને ડેટા ગવર્નન્સ
title_en: ETL vs ELT, Data Visualization and Data Governance
section: ta-data-analytics
order: 9
marks_weight: 4
---

## આ શું છે?
- **ETL** = ડેટા એક જગ્યાએથી **કાઢો (Extract) → સાફ/ઘડો (Transform) → ભરો (Load)**. ખેતરથી શાક લાવો → ધોઈ-સમારો → ફ્રિજમાં.
- **ELT** = કાઢો → **પહેલાં ભરો** → પછી ત્યાં જ ઘડો. શાક સીધું ફ્રિજમાં, રાંધતી વખતે ધોઈશું.
- **Data Visualization** = આંકડાને **ચિત્ર (ચાર્ટ)** માં — હજાર સંખ્યા કરતાં એક ચાર્ટ ઝડપી સમજાય.
- **Data Governance** = સંસ્થામાં ડેટાના **નિયમ**: કોણ માલિક, કોણ જોઈ શકે, કેટલો સાચો, ક્યાં સુધી રાખવો.

## નિયમ
### 1. ETL vs ELT (અગત્યનું)

| | **ETL** | **ELT** |
|---|---|---|
| ક્રમ | Extract → **Transform → Load** | Extract → **Load → Transform** |
| Transform ક્યાં | **અલગ સર્વર** પર | **Warehouse / Lake ની અંદર** |
| ડેટા | Structured | **બધો**, મોટો |
| ઝડપ (ભરવાની) | ધીમી | **ઝડપી** |
| કાચો ડેટા રહે? | ના | **હા** |
| ગોપનીયતા | ભરતા **પહેલાં** ઢાંકી શકાય ✔ | કાચો અંદર જાય — ધ્યાન રાખો |
| ક્યાં | જૂનું on-premise | **Cloud** (Snowflake, BigQuery) |
| સાધન | Informatica, Talend, SSIS, NiFi | **dbt**, Fivetran, Airbyte |

- **Transform માં શું?** સાફ કરવું, ડુપ્લિકેટ કાઢવા, format સરખો, જોડવું, સરવાળો, Masking.
- **Staging area** = વચ્ચેની **હંગામી** જગ્યા, જ્યાં લાવેલો કાચો ડેટા પહેલાં રખાય અને સાફ થાય.
- **Full load** (આખું) vs **Incremental load** (ફક્ત નવું) · **CDC** (Change Data Capture) = બદલાયેલું જ પકડો · **Data pipeline** = આપોઆપ વહેતો રસ્તો (Airflow).
- **Reverse ETL** = warehouse માંથી પાછું એપમાં.

### 2. Data Visualization — કયો ચાર્ટ ક્યારે?

| હેતુ | ચાર્ટ |
|---|---|
| **સમય સાથે ફેરફાર** | **Line chart** |
| વર્ગ સરખાવવા | **Bar chart** |
| આખાનો ભાગ (ઓછા ભાગ) | **Pie / Donut** |
| **બે સંખ્યાનો સંબંધ** | **Scatter plot** |
| ફેલાવો (Distribution) | **Histogram** |
| Median, quartile, **outlier** | **Box plot** |
| ઘનતા / બે વર્ગ | **Heat map** |
| નકશા પર | **Choropleth map** |
| ભાગના ભાગ | **Treemap** |
| ત્રીજી સંખ્યા સાથે | Bubble chart |

- **Histogram vs Bar:** Histogram = **સતત સંખ્યા**, ડબ્બા **અડીને**; Bar = **વર્ગ**, વચ્ચે જગ્યા.
- **ખરાબ ચાર્ટ:** Y-axis 0 થી શરૂ ન થાય (ફરક મોટો લાગે), 3-D pie, 10 થી વધુ રંગ, એકમ ન લખેલો. સિદ્ધાંત: **Data-ink ratio** (Edward Tufte) — વધારાની સજાવટ ઓછી.
- સાધન: **Power BI, Tableau**, Excel, Grafana, Python (**Matplotlib, Seaborn**), D3.js.

### 3. Data Governance

| સ્તંભ | અર્થ |
|---|---|
| **Data Quality** | **Accuracy, Completeness, Consistency, Timeliness, Validity, Uniqueness** (6 માપ) |
| **Data Security & Privacy** | કોણ જોઈ શકે, DPDP કાયદો |
| **Data Ownership** | દરેક ડેટાનો જવાબદાર |
| **Metadata / Data Catalog** | "આ કૉલમનો અર્થ શું?" |
| **Data Lineage** | ડેટા **ક્યાંથી આવ્યો, કેવી રીતે બદલાયો** |
| **Retention & Archival** | કેટલાં વર્ષ રાખવો, પછી નાશ |
| **Master Data Management (MDM)** | નાગરિક, ગામની **એક જ સાચી યાદી** ("Golden record") |

| ભૂમિકા | કામ |
|---|---|
| **Data Owner** | નિર્ણય — કોણ વાપરે (વિભાગ વડા) |
| **Data Steward** | રોજની **ગુણવત્તા** સંભાળે |
| **Data Custodian** | ટેકનિકલ સંગ્રહ, backup (IT) |
| **CDO** (Chief Data Officer) | આખી સંસ્થાનો ડેટા વડા |

- **Data Governance = નિયમ બનાવવા; Data Management = નિયમ પ્રમાણે કામ.** માળખું: **DAMA-DMBOK**.
- ભારત: **NDSAP 2012** (સરકારી ડેટા વહેંચવાની નીતિ), **MDDS** (ડેટાના ધોરણ), **DPDP Act 2023**.
- **Anonymisation** = ઓળખ **કાયમ** કાઢવી · **Pseudonymisation** = નામની જગ્યાએ કોડ (ચાવી અલગ) · **NDAP** = NITI Aayog નું સરકારી ડેટા પ્લેટફોર્મ.

## ટ્રિક
- **E-T-L = "ધોઈને ફ્રિજ"; E-L-T = "ફ્રિજ પછી ધોવું".** Cloud → **ELT**.
- **Line = સમય, Bar = સરખામણી, Pie = ભાગ, Scatter = સંબંધ, Histogram = ફેલાવો.**
- **Owner નક્કી કરે, Steward સાચવે (ગુણવત્તા), Custodian સંગ્રહે.**

## ઉદાહરણ
**ઉદાહરણ 1:** 12 મહિનામાં અરજીની વધ-ઘટ બતાવવી. ચાર્ટ? → **Line chart**

**ઉદાહરણ 2:** વરસાદ અને પાક વચ્ચે સંબંધ? → **Scatter plot**

**ઉદાહરણ 3:** કાચો ડેટા પહેલાં BigQuery માં ભરી, પછી ત્યાં જ SQL થી સાફ. → **ELT**

**ઉદાહરણ 4:** "આ આંકડો કયા સ્રોતમાંથી આવ્યો, રસ્તામાં શું બદલાયું?" → **Data Lineage**
