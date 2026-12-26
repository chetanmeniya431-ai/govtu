---
title_gu: ડેટાના પ્રકાર અને એનાલિટિક્સ લાઇફસાઇકલ
title_en: Types of Data and Data Analytics Lifecycle
section: ta-data-analytics
order: 1
marks_weight: 4
---

## આ શું છે?
- **Data Analytics (ડેટા એનાલિટિક્સ)** = કાચા ડેટામાંથી **કામની વાત શોધવી**, જેથી **સાચો નિર્ણય** લેવાય. દુકાનદાર જુએ: "ચોમાસામાં છત્રી વધુ વેચાય" → જૂનમાં સ્ટોક વધારે.
- સીડી: **Data (36, 48) → Information (રમેશના 36 ગુણ) → Knowledge (રમેશ ગણિતમાં નબળો) → Wisdom (તેને ગણિતનું વધારાનું ટ્યુશન આપો)** = **DIKW Pyramid**.
- **Structured** = કોષ્ટકમાં ગોઠવેલો · **Semi-structured** = થોડી ગોઠવણી (JSON) · **Unstructured** = ગોઠવણ વગરનો (ફોટો, વીડિયો).

## નિયમ
### 1. ડેટાના 3 પ્રકાર (અગત્યનું)

| | **Structured** | **Semi-structured** | **Unstructured** |
|---|---|---|---|
| ગોઠવણી | હાર-કૉલમ, નક્કી schema | **Tag / key** છે, પણ લવચીક | કોઈ નહીં |
| ઉદાહરણ | Excel, SQL ટેબલ, જમીન રેકોર્ડ | **JSON, XML**, ઈમેલ, log, HTML | **ફોટો, વીડિયો, ઑડિયો**, PDF, social post |
| ક્યાં | RDBMS, Data Warehouse | NoSQL (MongoDB) | **Data Lake**, Object storage |
| વિશ્લેષણ | સહેલું (SQL) | મધ્યમ | **અઘરું** (AI, NLP) |
| ભાગ | ~10–20% | ~5–10% | **~80%** (સૌથી વધુ) |

**બીજી રીતે:** **Qualitative** (ગુણ — રંગ, જિલ્લો) vs **Quantitative** (સંખ્યા: **Discrete** — બાળકો 3; **Continuous** — ઊંચાઈ 165.4 cm).

**માપના 4 સ્તર (N-O-I-R):**

| સ્તર | અર્થ | ઉદાહરણ | સરેરાશ થાય? |
|---|---|---|---|
| **Nominal** | ફક્ત નામ | લિંગ, જિલ્લો | ના (Mode) |
| **Ordinal** | ક્રમ છે, ફરક નક્કી નહીં | પ્રથમ/દ્વિતીય વર્ગ, સંતોષ 1–5 | Median |
| **Interval** | ફરક સરખો, **સાચું શૂન્ય નહીં** | તાપમાન °C, વર્ષ | હા |
| **Ratio** | **સાચું શૂન્ય** | ઉંમર, આવક, વજન | હા, બધું |

- **Primary data** (જાતે ભેગો — સર્વે) vs **Secondary** (બીજાનો — Census).

### 2. Data Analytics Lifecycle — 6 તબક્કા (EMC મોડેલ)

| # | તબક્કો | શું કરવું |
|---|---|---|
| 1 | **Discovery** | સમસ્યા શું? ડેટા ક્યાં? |
| 2 | **Data Preparation** | ભેગો, **સાફ (Cleaning)** — **સૌથી વધુ સમય** (~60–80%) |
| 3 | **Model Planning** | કઈ રીત વાપરવી |
| 4 | **Model Building** | મોડેલ બનાવવું, ચકાસવું |
| 5 | **Communicate Results** | ચાર્ટ, અહેવાલ |
| 6 | **Operationalize** | રોજના કામમાં મૂકવું |

- બીજું જાણીતું: **CRISP-DM** — Business Understanding → Data Understanding → Data Preparation → Modeling → Evaluation → Deployment.
- **Data ની પોતાની lifecycle:** Create → Store → Use → Share → Archive → Destroy.

### 3. Data Cleaning
ખૂટતી કિંમત (NULL → સરેરાશ/કાઢો) · **ડુપ્લિકેટ** · **Outlier** (ઉંમર 250) · જુદા format (12/01/26 vs 2026-01-12) · નામની જોડણી (Ahmedabad / Amdavad).

- **Normalization / Scaling** = જુદા માપની સંખ્યા **0 થી 1** વચ્ચે લાવવી: (x − min) ÷ (max − min). 0–200 માં 50 → 50 ÷ 200 = **0.25**.

### 4. e-Governance માં ઉપયોગ

| ક્ષેત્ર | શું થાય |
|---|---|
| **સહાય (DBT)** | **ડુપ્લિકેટ / નકલી લાભાર્થી** શોધવા |
| **કર (GST, IT)** | ચોરી પકડવી (GSTN Analytics, Project Insight) |
| **ખેતી** | પાકનો અંદાજ, બજારભાવ |
| **આરોગ્ય** | રોગચાળો ક્યાં ફેલાશે |
| **પોલીસ** | ગુનાનો વિસ્તાર (Hotspot), trafic |
| **શિક્ષણ** | વચ્ચે ભણવાનું છોડનાર (ગુજરાત: **Vidya Samiksha Kendra**) |
| **ફરિયાદ** | CPGRAMS માં મૂળ કારણ (Root cause) |
| **ડેશબોર્ડ** | **CM Dashboard, DARPAN, PRAGATI** |

## ટ્રિક
- **S = સીધી હાર, Semi = JSON, Un = ઉપાડી ન શકાય એવો (ફોટો).**
- **ઈમેલ = Semi-structured** (To, Date ગોઠવેલા; લખાણ નહીં). પ્રશ્ન ફસાવે.
- **N-O-I-R:** "નામ, ક્રમ, ફરક, શૂન્ય".
- Lifecycle ક્રમ: **"D-P-P-B-C-O"** (Discover, Prepare, Plan, Build, Communicate, Operate).

## ઉદાહરણ
**ઉદાહરણ 1:** CCTV ની વીડિયો. પ્રકાર? → **Unstructured** · XML ફાઇલ? → **Semi-structured**

**ઉદાહરણ 2:** "તાપમાન 40°C એ 20°C કરતાં બમણું ગરમ" — સાચું? → **ના** (Interval — સાચું શૂન્ય નથી)

**ઉદાહરણ 3:** એનાલિટિક્સમાં સૌથી વધુ સમય કયા તબક્કે? → **Data Preparation**

**ઉદાહરણ 4:** એક જ આધાર પર બે ગામમાં સહાય. કયો ઉપયોગ? → **ડુપ્લિકેટ લાભાર્થી શોધ (DBT)**
