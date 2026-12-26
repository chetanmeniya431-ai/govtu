---
title_gu: એનાલિટિક્સના પ્રકાર (Descriptive થી Prescriptive)
title_en: Descriptive, Diagnostic, Predictive, Prescriptive Analytics
section: ta-data-analytics
order: 2
marks_weight: 4
---

## આ શું છે?
- ડૉક્ટરની જેમ ચાર પ્રશ્ન:
  - **Descriptive** — "**શું થયું?**" → તાવ 102° છે.
  - **Diagnostic** — "**કેમ થયું?**" → ડેન્ગ્યુના કારણે.
  - **Predictive** — "**આગળ શું થશે?**" → આવતા અઠવાડિયે પ્લેટલેટ ઘટશે.
  - **Prescriptive** — "**શું કરવું જોઈએ?**" → આ દવા, આટલો આરામ.

## નિયમ
### 1. ચારેય સાથે (અગત્યનું)

| | પ્રશ્ન | સમય | રીત | e-Governance માં |
|---|---|---|---|---|
| **Descriptive** | શું **થયું**? | ભૂતકાળ | રિપોર્ટ, dashboard, સરેરાશ | ગયા મહિને 12,000 ફરિયાદ |
| **Diagnostic** | **કેમ**? | ભૂતકાળ | **Drill-down**, correlation, root cause | 40% ફરિયાદ પાણીની, 3 તાલુકામાંથી |
| **Predictive** | શું **થશે**? | ભવિષ્ય | **ML, regression**, forecasting | ઉનાળામાં બમણી થશે |
| **Prescriptive** | **શું કરવું**? | ભવિષ્ય | **Optimization, simulation**, AI | 25 ટેન્કર આ ગામોમાં મોકલો |

<svg viewBox="0 0 320 130" width="320" height="130" role="img" aria-label="એનાલિટિક્સની સીડી: મૂલ્ય અને અઘરાઈ વધતી જાય">
  <g fill="#d1fae5" stroke="#059669"><rect x="10" y="85" width="70" height="35"/><rect x="85" y="62" width="70" height="58"/><rect x="160" y="39" width="70" height="81"/><rect x="235" y="16" width="75" height="104"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="45" y="100">Descriptive</text><text x="45" y="114">શું થયું?</text><text x="120" y="77">Diagnostic</text><text x="120" y="91">કેમ?</text><text x="195" y="54">Predictive</text><text x="195" y="68">શું થશે?</text><text x="272" y="31">Prescriptive</text><text x="272" y="45">શું કરવું?</text></g>
  <text x="14" y="30" font-size="11" fill="currentColor">↗ મૂલ્ય અને અઘરાઈ વધે</text>
</svg>

### 2. વિગતે
- **Descriptive** = સૌથી **સહેલું અને સૌથી વપરાતું** (~મોટાભાગની સંસ્થા અહીં જ). સાધન: Excel, Power BI, SQL.
- **Diagnostic** — ⚠ **Correlation ≠ Causation:** આઇસક્રીમનું વેચાણ અને ડૂબવાના બનાવ સાથે વધે — કારણ આઇસક્રીમ નહીં, **ઉનાળો** (Confounding variable).
- **Predictive** — સંભાવના આપે, **ખાતરી નહીં**. રીત: Regression (સંખ્યા), Classification (હા/ના), Time series (ARIMA).
- **Prescriptive** — નિર્ણય સૂચવે; સૌથી **અઘરું અને સૌથી કિંમતી**. ઉદાહરણ: Google Maps નો રસ્તો.
- **Cognitive analytics** = AI થી માણસ જેવું સમજવું (ક્યારેક 5 મો પ્રકાર).

### 3. બીજી રીતે ભાગ

| | અર્થ |
|---|---|
| **EDA** (Exploratory Data Analysis) | પહેલાં ડેટાને **જોઈ-સમજવો** (John Tukey) |
| **Batch analytics** | ભેગો કરીને રાત્રે |
| **Real-time / Stream analytics** | આવતાંની સાથે (છેતરપિંડી, trafic) |
| **Text analytics / Sentiment analysis** | લોકોનો મત: હકારાત્મક/નકારાત્મક |
| **Web analytics** | વેબસાઇટના મુલાકાતી (Google Analytics) |

### 4. ભાષા અને સાધન
**Python** (Pandas, NumPy, Scikit-learn), **R** (આંકડાશાસ્ત્ર), **SQL**, Excel · **Power BI, Tableau**, Looker · **SAS, SPSS** · Apache Spark.

## ટ્રિક
- ક્રમ: **"D-D-P-P"** → "**શું થયું, કેમ થયું, શું થશે, શું કરવું**".
- પ્રશ્નમાં "**forecast / આગાહી**" → **Predictive**; "**recommend / સૂચવે**" → **Prescriptive**; "**dashboard / summary**" → **Descriptive**; "**drill-down / root cause**" → **Diagnostic**.
- **Pre-dict = પહેલાં કહેવું; Pre-scribe = ડૉક્ટર દવા લખે.**

## ઉદાહરણ
**ઉદાહરણ 1:** "2025 માં કુલ 4.2 લાખ દાખલા આપ્યા." → **Descriptive**

**ઉદાહરણ 2:** "હવામાન અને ગયા 5 વર્ષ પરથી કપાસનું ઉત્પાદન 12% ઘટશે." → **Predictive**

**ઉદાહરણ 3:** "ઓછા ખર્ચે બધાં ગામ પહોંચાય તે માટે 8 એમ્બ્યુલન્સ આ જગ્યાએ મૂકો." → **Prescriptive**

**ઉદાહરણ 4:** "રાજકોટમાં અરજી અટકવાનું કારણ — 60% માં ફોટો ખોટો." → **Diagnostic**
