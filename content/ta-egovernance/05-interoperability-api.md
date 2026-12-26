---
title_gu: API, EDI અને ઇન્ટરઓપરેબિલિટી
title_en: APIs, API Gateway, EDI, Interoperability and Data Exchange
section: ta-egovernance
order: 5
marks_weight: 5
---

## આ શું છે?
- **Interoperability (ઇન્ટરઓપરેબિલિટી)** = જુદી કંપનીની, જુદી ભાષામાં લખેલી સિસ્ટમ **એકબીજા સાથે કામ કરી શકે** — જેમ કોઈ પણ બેંકનું કાર્ડ કોઈ પણ ATM માં ચાલે.
- **API** = બે સોફ્ટવેર વચ્ચેનો **વેઇટર**: માગો → લઈ આવે. **API Gateway** = બધા વેઇટરનો **એક દરવાજો + ચોકીદાર**.
- **EDI (Electronic Data Interchange)** = વેપારના કાગળ (બિલ, ઑર્ડર) **કમ્પ્યુટરથી કમ્પ્યુટર**, નક્કી ઢબમાં — માણસે ફરી ટાઇપ કરવાનું નહીં.

## નિયમ
### 1. API Gateway શું કરે? (ખાસ)

| કામ | અર્થ |
|---|---|
| **Single entry point** | બધી વિનંતી એક દરવાજેથી |
| **Authentication** | API key / token તપાસ |
| **Rate limiting** | મિનિટે 100 થી વધુ નહીં |
| **Routing** | યોગ્ય સેવા પાસે મોકલે |
| **Load balancing, Caching** | ઝડપ |
| **Transformation** | XML ↔ JSON |
| **Logging / Monitoring** | કોણે કેટલું વાપર્યું |

- ભારતમાં: **API Setu** (NeGD, **માર્ચ 2020**; 6,400+ API) = સરકારી API નું **બજાર**. સાધન: Kong, WSO2, Apigee.
- API: **REST + JSON** (આજે), SOAP + XML (જૂનું). પ્રકાર: **Open/Public**, Partner, **Internal**.

### 2. EDI

| મુદ્દો | વિગત |
|---|---|
| ધોરણ | **UN/EDIFACT** (દુનિયા), **ANSI X12** (અમેરિકા) |
| રસ્તો | **VAN** (Value Added Network), AS2, હવે API |
| દસ્તાવેજ | Purchase Order, Invoice, Bill of Lading |
| ભારત | **ICEGATE** — કસ્ટમ્સ (આયાત-નિકાસ); બંદરો — PCS; GST e-invoice |

- ફાયદા: ઝડપ, ભૂલ ઓછી, કાગળ નહીં. **EDI ≠ ઈમેલ** — EDI **મશીન** વાંચે, ઈમેલ **માણસ**.
- **પગલાં:** દસ્તાવેજ → **EDI format માં ફેરવો (Translator)** → મોકલો (VAN) → સામે પાછું ફેરવો → સિસ્ટમમાં આપમેળે.

### 3. Interoperability નાં સ્તર (અગત્યનું)

| સ્તર | પ્રશ્ન | ઉદાહરણ |
|---|---|---|
| **Technical** | **જોડાય** છે? | HTTP, TCP/IP |
| **Syntactic** | **ઢબ** સરખી? | XML, JSON |
| **Semantic** | **અર્થ** સરખો? | "DOB" = જન્મતારીખ, dd-mm-yyyy (→ **MDDS**) |
| **Organisational** | **પ્રક્રિયા** મળે? | કોણ મંજૂરી આપે |
| **Legal** | કાયદો **છૂટ** આપે? | ડેટા વહેંચવાની સંમતિ |

- ભારતનું માળખું: **IFEG (Interoperability Framework for e-Governance), ઑક્ટોબર 2015** — MeitY.

### 4. Data Exchange અને Integration

| રીત | અર્થ |
|---|---|
| **Point-to-point** | દરેક જોડી સીધી — n સિસ્ટમ → **n(n − 1) ÷ 2** જોડાણ (ગૂંચવાડો) |
| **Hub / ESB** | વચ્ચે એક બસ → **n** જોડાણ |
| **API-led** | ગેટવે દ્વારા |
| **Event streaming** | Kafka — ઘટના બને કે તરત |
| **ETL** | સમયાંતરે ડેટા વેરહાઉસ |

- ઉદાહરણ: **NSDG/SSDG** (સરકારી ગેટવે), એસ્ટોનિયાનું **X-Road**, **Account Aggregator** (નાણાકીય ડેટા, સંમતિ સાથે), **DEPA**, **UIDAI e-KYC**, **NAPIX** (NIC નું API મંચ).

### 5. Collaborative Digital Platforms (સહયોગી મંચ)

| મંચ | શેના માટે |
|---|---|
| **MyGov** (26 જુલાઈ 2014) | નાગરિકોનાં સૂચન, સ્પર્ધા |
| **e-Office** (NIC) | કાગળ વગરની **ફાઇલ**; ગુજરાત: **eSarkar** |
| **Sandes** (NIC) | સરકારી **ચેટ** (WhatsApp જેવું) |
| **GovDrive, Collab Files** | દસ્તાવેજ વહેંચવા |
| **PM GatiShakti** | મંત્રાલયો ભેગા **આયોજન** કરે |
| **OpenForge** (openforge.gov.in) | સરકારી **source code** વહેંચવા |
| **PRAGATI** | PM ની **પ્રોજેક્ટ સમીક્ષા** (2015) |

## ટ્રિક
- સ્તર: **"T-S-S-O-L" — જોડાય? ઢબ? અર્થ? પ્રક્રિયા? કાયદો?**
- **Syntactic = વ્યાકરણ (ઢબ), Semantic = અર્થ** — સૌથી વધુ ફસાવે.
- **API Gateway = દરવાજો; API Setu = બજાર.**
- EDI = **મશીન-થી-મશીન, નક્કી ઢબ.**

## ઉદાહરણ
**ઉદાહરણ 1:** 8 વિભાગ એકબીજા સાથે સીધા જોડાય. જોડાણ? ESB થી? → 8 × 7 ÷ 2 = **28**; **8**

**ઉદાહરણ 2:** એક સિસ્ટમ "M/F", બીજી "1/2" લખે. કયું સ્તર નિષ્ફળ? → **Semantic**

**ઉદાહરણ 3:** કસ્ટમ્સમાં નિકાસના કાગળ ઑનલાઇન. કયું પોર્ટલ? → **ICEGATE** (EDI)

**ઉદાહરણ 4:** એક એપ મિનિટે 10,000 વિનંતી કરી સર્વર પાડે. કોણ રોકે? → **API Gateway — Rate limiting**
