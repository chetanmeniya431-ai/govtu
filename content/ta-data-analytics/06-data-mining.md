---
title_gu: ડેટા માઇનિંગ (Data Mining)
title_en: "Data Mining: Basics and Techniques"
section: ta-data-analytics
order: 6
marks_weight: 4
---

## આ શું છે?
- **Data Mining (ડેટા માઇનિંગ)** = મોટા ડેટામાંથી **છુપાયેલી ભાત (Pattern)** શોધવી — ખાણમાંથી સોનું કાઢવા જેવું: ટનબંધ માટી, થોડું સોનું.
- જાણીતી વાર્તા: સુપરમાર્કેટે જોયું કે "જે **બ્રેડ** લે તે **માખણ** પણ લે" → બંનેને નજીક મૂક્યાં = **Association Rule**.
- **KDD (Knowledge Discovery in Databases)** = આખી પ્રક્રિયા; Data Mining તેનું **એક પગલું** છે.

## નિયમ
### 1. KDD ના પગલાં (ક્રમ પૂછાય)
**Data Cleaning → Integration → Selection → Transformation → Data Mining → Pattern Evaluation → Knowledge Presentation**

- ભાષામાં: સાફ કરો → ભેગો કરો → પસંદ કરો → ઘાટ આપો → **શોધો** → તપાસો → બતાવો.

### 2. મુખ્ય ટેકનિક (ખાસ)

| ટેકનિક | શું કરે | શીખવું | Algorithm | ઉદાહરણ |
|---|---|---|---|---|
| **Classification** | **નક્કી વર્ગ**માં મૂકે | Supervised | Decision Tree, Naive Bayes, SVM, k-NN | Spam / Not spam; લોન પાછી આપશે? |
| **Regression** | **સંખ્યા**નો અંદાજ | Supervised | Linear regression | ઘરનો ભાવ |
| **Clustering** | **સરખા** ને આપમેળે જૂથમાં | **Unsupervised** | **K-Means**, DBSCAN, Hierarchical | ગ્રાહકના જૂથ |
| **Association** | "સાથે આવે" નો નિયમ | Unsupervised | **Apriori, FP-Growth** | Market Basket |
| **Anomaly / Outlier Detection** | **અજુગતું** | | Isolation Forest | Card છેતરપિંડી |
| **Sequential pattern** | ક્રમમાં | | GSP | ફોન → કવર → ચાર્જર |
| Summarization | ટૂંકમાં | | | રિપોર્ટ |

- **Predictive** (આગાહી): Classification, Regression · **Descriptive** (વર્ણન): Clustering, Association.
- **Classification vs Clustering:** Classification માં **વર્ગ પહેલેથી ખબર** (label); Clustering માં **ખબર નથી**.

### 3. Association Rule નું ગણિત (પૂછાય)
નિયમ **A → B**:

| માપ | સૂત્ર | અર્થ |
|---|---|---|
| **Support** | (A અને B સાથે) ÷ કુલ | કેટલું સામાન્ય |
| **Confidence** | (A અને B સાથે) ÷ (A) | A હોય તો B ની શક્યતા |
| **Lift** | Confidence ÷ Support(B) | **>1** સાચો સંબંધ, **=1** સ્વતંત્ર, **<1** ઊલટો |

- **Apriori નો નિયમ:** વારંવાર આવતા જૂથના **બધા પેટા-જૂથ** પણ વારંવાર આવે (ઊલટું: પેટા-જૂથ ઓછું → મોટું જૂથ છોડી દો).

### 4. K-Means (4 પગલાં)
1. k કેન્દ્ર પસંદ → 2. દરેક બિંદુ **નજીકના** કેન્દ્રમાં → 3. નવું કેન્દ્ર = જૂથની **સરેરાશ** → 4. ન બદલાય ત્યાં સુધી.
- k કેટલો? → **Elbow method**.
- **k-NN જુદું છે:** Supervised, નજીકના k પાડોશીના **મત** થી વર્ગ. મોડેલ કેટલું સારું → [Confusion Matrix, Precision, Recall](/ta-emerging-tech/ml-algorithms).

### 5. Data Mining ક્યાં અને મુશ્કેલી
- **ક્યાં:** છેતરપિંડી (બેંક), કર ચોરી, આરોગ્ય, CRM, શિક્ષણ. · **મુશ્કેલી:** ખરાબ ડેટા ("**Garbage In, Garbage Out**"), **ગોપનીયતા**, **Overfitting**.
- સાધન: **WEKA, RapidMiner, Orange, KNIME**, Python Scikit-learn, R.
- **Text mining** (લખાણ), **Web mining** (Content, Structure, Usage), **Process mining** (log માંથી પ્રક્રિયા).

## ટ્રિક
- **Class-ification = વર્ગ (Class) પહેલેથી છે; Clust-ering = ટોળું પોતે બને.**
- **Confidence = "A લીધું હોય તેમાંથી કેટલાએ B".** ભાગાકાર નીચે **A** (ડાબો).
- KDD ક્રમ: **"C-I-S-T-M-E-P"**.
- "Market Basket" → **Association / Apriori**.

## ઉદાહરણ
**ઉદાહરણ 1:** 5 બિલ: {દૂધ, બ્રેડ, માખણ}, {બ્રેડ, માખણ}, {દૂધ, બ્રેડ}, {દૂધ, માખણ}, {બ્રેડ, માખણ, જામ}. નિયમ **બ્રેડ → માખણ**?
- સાથે = 3 બિલ → **Support = 3/5 = 60%** · બ્રેડ = 4 બિલ → **Confidence = 3/4 = 75%**
- માખણ = 4/5 = 80% → **Lift = 75/80 = 0.94** (< 1 → ખરેખર મદદ નથી કરતું!)

**ઉદાહરણ 2 (K-Means, k = 2):** 2, 3, 4, 10, 11, 12; શરૂઆતનાં કેન્દ્ર 2 અને 10.
- જૂથ {2, 3, 4}, {10, 11, 12} → નવાં કેન્દ્ર **3 અને 11** (પછી ન બદલાય)

**ઉદાહરણ 3:** અરજદારને "મંજૂર / નામંજૂર" માં મૂકવા જૂના 10,000 નિર્ણય પરથી. → **Classification**

**ઉદાહરણ 4:** ખેડૂતોને label વગર સરખાપણાથી 4 જૂથમાં. → **Clustering**
