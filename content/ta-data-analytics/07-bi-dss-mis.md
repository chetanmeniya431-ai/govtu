---
title_gu: બિઝનેસ ઇન્ટેલિજન્સ, DSS અને MIS
title_en: Business Intelligence, DSS and MIS
section: ta-data-analytics
order: 7
marks_weight: 4
---

## આ શું છે?
- **Business Intelligence (BI)** = સંસ્થાના ડેટાને **રિપોર્ટ, ચાર્ટ, ડેશબોર્ડ**માં ફેરવી નિર્ણય સહેલો કરવો — ગાડીનું **મીટર બોર્ડ**: ઝડપ, પેટ્રોલ, ગરમી એક નજરે.
- **MIS (Management Information System)** = મેનેજરને **નિયમિત, નક્કી ઘાટના રિપોર્ટ** — માસિક હાજરી પત્રક.
- **DSS (Decision Support System)** = **અઘરા, નક્કી ન હોય એવા** નિર્ણય માટે "**જો આમ કરીએ તો?**" (What-if) ચકાસી આપતી સિસ્ટમ.

## નિયમ
### 1. સંસ્થાનાં સ્તર અને સિસ્ટમ (ગોખો)

| સ્તર | કોણ | નિર્ણય | સિસ્ટમ |
|---|---|---|---|
| **Strategic (ઉપર)** | સચિવ, MD | **Unstructured**, લાંબા ગાળાનો | **EIS / ESS** (Executive) |
| **Tactical (વચ્ચે)** | વિભાગ વડા | **Semi-structured** | **DSS, MIS** |
| **Operational (નીચે)** | ક્લાર્ક | **Structured**, રોજનો | **TPS** (Transaction) |

- **KWS / OAS** = જ્ઞાન કામદાર, ઓફિસ (Word, CAD). **ES (Expert System)** = નિષ્ણાતનું જ્ઞાન + નિયમ (**Knowledge Base + Inference Engine**).

### 2. MIS vs DSS (અગત્યનું)

| | **MIS** | **DSS** |
|---|---|---|
| શું આપે | **નક્કી રિપોર્ટ** | **વિકલ્પ અને અસર** |
| નિર્ણય | Structured | **Semi / Unstructured** |
| સમય | નિયમિત (રોજ, માસ) | **જરૂર પડે ત્યારે** |
| ડેટા | અંદરનો (TPS માંથી) | અંદર + **બહારનો** |
| રીત | સારાંશ | **Model, What-if, Goal-seek** |
| ઉદાહરણ | માસિક પગાર પત્રક | "નવી શાખા ક્યાં ખોલવી?" |

**DSS ના 3 ભાગ:** **Data Base** (ડેટા) · **Model Base** (ગાણિતિક મોડેલ) · **User Interface (Dialogue)**. (Knowledge base ઉમેરાય તો 4.)
**DSS ના પ્રકાર:** Data-driven, Model-driven, Knowledge-driven, Document-driven, **GDSS** (જૂથ).

**MIS ના રિપોર્ટ:** **Scheduled** (નિયમિત) · **Exception** (ફક્ત અસામાન્ય — 90% થી ઓછી હાજરી) · **Demand** (માગો ત્યારે) · Summary.

### 3. BI ના ભાગ
**સ્રોત (ERP, CRM, Excel) → ETL → Data Warehouse → OLAP / Mining → Dashboard, Report**

| શબ્દ | અર્થ |
|---|---|
| **KPI** | સફળતાનું માપ — "સમયસર નિકાલ 95%" |
| **Dashboard** | એક સ્ક્રીન પર મુખ્ય આંકડા, **લાઇવ** |
| **Scorecard** | લક્ષ્ય સામે પરિણામ (**Balanced Scorecard:** Financial, Customer, Internal process, Learning) |
| **Self-service BI** | અધિકારી પોતે ચાર્ટ બનાવે |
| **Drill-down** | ક્લિક કરી ઊંડી વિગત |

- સાધન: **Power BI** (Microsoft), **Tableau** (Salesforce), Qlik, Looker (Google), Apache **Superset**, **Metabase**.
- **BI vs Business Analytics:** BI = "શું થયું, હાલ શું છે" (Descriptive); BA = "શું થશે, શું કરવું" (Predictive/Prescriptive).

### 4. સરકારમાં ઉદાહરણ
**CM Dashboard (ગુજરાત)** — યોજના અને જિલ્લાનું રોજનું પ્રદર્શન · **PRAGATI** — PM ની પ્રોજેક્ટ સમીક્ષા · **DARPAN** (NIC) — DBT યોજના · **PM GatiShakti** — GIS આધારિત નિર્ણય (DSS) · CPGRAMS dashboard.
- બીજા: **ERP** (આખી સંસ્થા એક સોફ્ટવેર — SAP), **CRM** (ગ્રાહક સંબંધ), **SCM** (પુરવઠો).

## ટ્રિક
- નીચેથી ઉપર: **"T-M-D-E"** → TPS → MIS → DSS → EIS.
- "**What-if**" → **DSS**. "**Routine report**" → **MIS**. "**Rules + Inference engine**" → **Expert System**.
- MIS = "**Do things right**" (કાર્યક્ષમતા), DSS = "**Do the right things**" (સાચો નિર્ણય).
- KPI = "મીટર", Dashboard = "મીટર બોર્ડ".

## ઉદાહરણ
**ઉદાહરણ 1:** "પેન્શન ₹1,000 ને બદલે ₹1,250 કરીએ તો બજેટ પર શું અસર?" કઈ સિસ્ટમ? → **DSS (What-if)**

**ઉદાહરણ 2:** જે તાલુકામાં નિકાલ 70% થી ઓછો ફક્ત તેનો રિપોર્ટ. કયો પ્રકાર? → **Exception report**

**ઉદાહરણ 3:** રોજના દાખલાની એન્ટ્રી કરતી સિસ્ટમ? → **TPS**

**ઉદાહરણ 4:** Balanced Scorecard માં **નથી**? (A) Financial (B) Customer (C) Political (D) Learning → **C**
