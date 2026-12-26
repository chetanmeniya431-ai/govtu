---
title_gu: ક્લાઉડ કમ્પ્યુટિંગ (સેવા અને મોડેલ)
title_en: "Cloud Computing: Service and Deployment Models"
section: ta-data-centre
order: 7
marks_weight: 5
---

## આ શું છે?
- **Cloud Computing (ક્લાઉડ)** = સર્વર, સ્ટોરેજ, સોફ્ટવેર **ઇન્ટરનેટથી ભાડે** — **વીજળી** જેવું: ઘરે પાવર પ્લાન્ટ નહીં, સ્વિચ દબાવો, મીટર પ્રમાણે બિલ.
- **NIST ની વ્યાખ્યા (SP 800-145):** **5 ગુણ + 3 સેવા મોડેલ + 4 ગોઠવણી મોડેલ**.

## નિયમ
### 1. 5 ગુણ (NIST)

| ગુણ | અર્થ |
|---|---|
| **On-demand self-service** | જાતે, તરત, કોઈને પૂછ્યા વગર |
| **Broad network access** | ઇન્ટરનેટથી, કોઈ પણ સાધનથી |
| **Resource pooling** | સહિયારાં સાધન (**Multi-tenancy**) |
| **Rapid elasticity** | જરૂર પ્રમાણે **તરત વધ-ઘટ** |
| **Measured service** | વાપરો તેટલું **માપ અને બિલ** |

- **Scalability** = વધારી શકાય (લાંબા ગાળે) · **Elasticity** = **આપમેળે, તરત વધે અને ઘટે**.
- **Scale up (Vertical)** = એક સર્વર **મોટું** કરો · **Scale out (Horizontal)** = **વધુ સર્વર** ઉમેરો.

### 2. સેવાનાં 3 મોડેલ (ખૂબ અગત્યનું)

| | **IaaS** | **PaaS** | **SaaS** |
|---|---|---|---|
| પૂરું નામ | Infrastructure as a Service | Platform as a Service | Software as a Service |
| શું મળે | સર્વર, ડિસ્ક, નેટવર્ક | કોડ મૂકવાનું **તૈયાર મંચ** | **તૈયાર સોફ્ટવેર** |
| તમે સંભાળો | OS, runtime, એપ, ડેટા | **ફક્ત એપ અને ડેટા** | ફક્ત વપરાશ |
| કોણ વાપરે | System admin | **Developer** | **સામાન્ય માણસ** |
| ઉદાહરણ | **EC2, Azure VM**, GCE | **App Engine, Heroku, Azure App Service** | **Gmail, Microsoft 365, Zoom** |
| ઘર | ખાલી પ્લૉટ + ઈંટ | ફર્નિચર વગરનું ફ્લૅટ | હોટેલનો રૂમ |

- બીજાં: **FaaS** (Lambda), **DBaaS** (RDS), **DaaS** (Desktop), **BaaS, DRaaS** · બધાં = **XaaS**.

### 3. ગોઠવણી (Deployment) મોડેલ

| | કોના માટે | ફાયદો | ઉદાહરણ |
|---|---|---|---|
| **Public** | બધા | સસ્તું, અમર્યાદ | AWS, Azure, GCP |
| **Private** | **એક જ** સંસ્થા | કાબૂ, સુરક્ષા | GSDC, OpenStack |
| **Community** | સરખી જરૂરિયાતવાળી સંસ્થાઓ | વહેંચાયેલો ખર્ચ | **Government Community Cloud (MeghRaj)** |
| **Hybrid** | **Public + Private** જોડાયેલાં | ગુપ્ત ડેટા અંદર, ભાર વધે તો બહાર (**Cloud bursting**) | |

- **Multi-cloud** = **બે કે વધુ public** cloud (AWS + Azure) — **vendor lock-in** ટાળવા. NIST ના 4 માં નથી, પણ સિલેબસમાં છે.
- **Hybrid ≠ Multi-cloud:** Hybrid = **જુદા પ્રકાર** (Private + Public); Multi = **જુદી કંપની**.

### 4. ફાયદા અને પડકાર

| ફાયદા | પડકાર |
|---|---|
| **CapEx નહીં → OpEx** (પહેલાં મોટો ખર્ચ નહીં) | ઇન્ટરનેટ પર આધાર |
| ઝડપથી શરૂ | **ડેટા સુરક્ષા, ગોપનીયતા** |
| Elasticity | **Vendor lock-in** |
| Backup, DR સહેલું | **બિલ વધી જાય** → **FinOps** |
| દુનિયામાં ગમે ત્યાં | **Data sovereignty** (ડેટા કયા દેશમાં?) |
| આપમેળે update | Downtime |

- **Shared Responsibility:** કંપની = cloud **ની** સુરક્ષા (ઇમારત, હાર્ડવેર); તમે = cloud **માં** સુરક્ષા (ડેટા, login, સેટિંગ).
- **CSA (Cloud Security Alliance), CASB** (વચ્ચે બેસી નીતિ પળાવે), **CSPM** (ખોટાં સેટિંગ શોધે). ISO **27017** (cloud security), **27018** (cloud માં વ્યક્તિગત ડેટા).

## ટ્રિક
- **I-P-S = "ઈંટ, ફ્લૅટ, હોટેલ".** જેમ ઉપર → તેમ ઓછું કામ, ઓછો કાબૂ.
- **5-3-4** = ગુણ-સેવા-ગોઠવણી.
- "**બધું તૈયાર, બ્રાઉઝરમાં**" → SaaS; "**ફક્ત કોડ**" → PaaS; "**OS તમે પસંદ કરો**" → IaaS.
- **CapEx = Capital (એક વાર મોટો), OpEx = Operating (મહિને).**

## ઉદાહરણ
**ઉદાહરણ 1:** Google Docs કયું મોડેલ? → **SaaS**

**ઉદાહરણ 2:** ડેવલપર ફક્ત PHP કોડ મૂકે, સર્વર-OS કંપની સંભાળે. → **PaaS**

**ઉદાહરણ 3:** આધારનો ડેટા પોતાના cloud માં, જાહેર વેબસાઇટ AWS પર, બંને જોડાયેલાં. → **Hybrid**

**ઉદાહરણ 4:** VM ₹6/કલાક, 8 કલાક × 22 દિવસ. બિલ? 24×7 (30 દિવસ) કરતાં બચત? → 6 × 176 = **₹1,056** સામે 6 × 720 = ₹4,320 → **₹3,264 બચે**
