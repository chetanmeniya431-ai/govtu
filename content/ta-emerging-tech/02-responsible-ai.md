---
title_gu: જવાબદાર AI, AI Governance અને XAI
title_en: Responsible AI, AI Governance, Bias and Explainable AI (XAI)
section: ta-emerging-tech
order: 2
marks_weight: 5
---

## આ શું છે?
- ધારો કે બેંકનું AI તમારી લોન **નકારે** અને કારણ ન આપે. અથવા ફક્ત એક જ્ઞાતિ/લિંગના લોકોને નકારે. **ખોટું થયું તો જવાબદાર કોણ?** આ સવાલોનો જવાબ:
  - **Responsible AI (જવાબદાર AI)** = AI **ન્યાયી, પારદર્શક, સુરક્ષિત** રીતે બનાવવું અને વાપરવું.
  - **XAI (Explainable AI, સમજાવી શકાય એવું AI)** = AI એ આ નિર્ણય **કેમ** લીધો તે માણસને સમજાય.
  - **AI Governance (AI નું નિયમન)** = તે માટેના **નિયમ, સંસ્થા, તપાસ**.

## નિયમ
### 1. Responsible AI ના સિદ્ધાંત (ગોખો)

| સિદ્ધાંત | અર્થ |
|---|---|
| **Fairness** (ન્યાયીપણું) | કોઈની સાથે ભેદભાવ નહીં |
| **Transparency** (પારદર્શિતા) | AI વપરાય છે એ જણાવો |
| **Explainability** | નિર્ણયનું **કારણ** |
| **Accountability** (જવાબદારી) | **માણસ** જવાબદાર, મશીન નહીં |
| **Privacy & Security** | ડેટા સુરક્ષિત |
| **Safety / Reliability** | ભૂલ વગર, ભરોસાપાત્ર |
| **Inclusiveness** | દિવ્યાંગ, ગરીબ, બધી ભાષા |
| **Human Oversight** | **Human-in-the-loop** — છેલ્લો નિર્ણય માણસનો |

### 2. Bias (પક્ષપાત)

| પ્રકાર | શું | ઉદાહરણ |
|---|---|---|
| **Data / Sampling Bias** | ડેટામાં અમુક લોકો **ઓછા** | ફક્ત શહેરના ફોટા પર તાલીમ |
| **Historical Bias** | જૂનો ભેદભાવ ડેટામાં | પહેલાં પુરુષોને જ નોકરી આપેલી |
| **Algorithmic Bias** | મોડેલની રચનામાં | એક જ પરિબળને વધુ વજન |
| **Automation Bias** | **માણસ** મશીનનું આંખ મીંચીને માને | "કમ્પ્યુટરે કહ્યું એટલે સાચું" |

- **ઉપાય:** વિવિધ ડેટા, ચકાસણી (audit), જૂથ પ્રમાણે ભૂલ માપવી, માણસની નજર.

### 3. XAI

| **Black Box** | **White / Glass Box** |
|---|---|
| અંદર શું થયું ન સમજાય | સ્પષ્ટ દેખાય |
| **Deep Neural Network** | **Decision Tree**, Linear Regression |
| ચોકસાઈ ઘણી વાર વધુ | સમજ વધુ |

- જાણીતાં સાધન: **LIME** (એક નિર્ણય સમજાવે), **SHAP** (દરેક પરિબળનો **ફાળો**).
- સારી સમજૂતી: "લોન નકારાઈ: આવક ઓછી (60%), જૂની લોન બાકી (40%)."

### 4. દુનિયાના નિયમો

| | વર્ષ | શું |
|---|---|---|
| **OECD AI Principles** | 2019 | પહેલા આંતરસરકારી સિદ્ધાંત |
| **UNESCO** Ethics of AI | નવે. 2021 | પહેલું વૈશ્વિક નૈતિક ધોરણ |
| **NIST AI RMF** (US) | 2023 | **Govern, Map, Measure, Manage** |
| **ISO/IEC 42001** | 2023 | AI Management System |
| **EU AI Act** | અમલમાં **1 ઑગસ્ટ 2024** | પહેલો વ્યાપક AI **કાયદો**; જોખમ-આધારિત (High-risk ના નિયમ હવે 2 ડિસેમ્બર 2027 થી) |

**EU AI Act ના 4 સ્તર:**

| જોખમ | ઉદાહરણ | શું કરવું |
|---|---|---|
| **Unacceptable** | social scoring | **પ્રતિબંધ** |
| **High** | ભરતી, લોન, પોલીસ | કડક નિયમ |
| **Limited** | chatbot, deepfake | **જણાવો** કે AI છે |
| **Minimal** | સ્પામ ફિલ્ટર, રમત | છૂટ |

### 5. ભારત (ખાસ)

| મુદ્દો | વિગત |
|---|---|
| **National Strategy for AI** | NITI Aayog, **જૂન 2018**, સૂત્ર **#AIforAll** |
| **AI Governance Guidelines** | MeitY, **5 નવેમ્બર 2025** — **7 સૂત્ર**; અલગ AI કાયદો **નહીં** |
| **AI Safety Institute** | IndiaAI મિશન હેઠળ |
| **IT Rules સુધારો** | **20 ફેબ્રુઆરી 2026** થી: AI થી બનેલી સામગ્રી પર **લેબલ**; આદેશ પછી **3 કલાકમાં** હટાવવી |

**7 સૂત્ર:** Trust · People First · Innovation over Restraint · Fairness & Equity · Accountability · Understandable by Design · Safety, Resilience & Sustainability.

- **Deepfake** = AI થી બનાવેલો નકલી ચહેરો/અવાજ. ઓળખ: આંખ-હોઠ મેળ ન ખાય, પડછાયો ખોટો; જાણ: 1930 / cybercrime.gov.in.

## ટ્રિક
- **Explainable = "કેમ?"; Transparent = "AI છે એ કહો"; Accountable = "કોણ જવાબ આપે?"**
- **EU ના 4 સ્તર: "પ્રતિબંધ – કડક – જણાવો – છૂટ".**
- **LIME = એક (Local); SHAP = ફાળો (Share).**
- ભારત: **કાયદો નહીં, માર્ગદર્શિકા** (EU થી ઊલટું).

## ઉદાહરણ
**ઉદાહરણ 1:** AI એ અરજી નકારી પણ કારણ કોઈને ખબર નથી. કયો સિદ્ધાંત તૂટ્યો? → **Explainability** (Black box)

**ઉદાહરણ 2:** 1,000 તાલીમ-ફોટામાંથી 900 પુરુષના. સ્ત્રીઓમાં ભૂલ વધુ. કયો bias? → **Data / Sampling bias** (90% : 10%)

**ઉદાહરણ 3:** નાગરિકને "ગુણ" આપતી social scoring. EU માં? → **Unacceptable** — પ્રતિબંધ

**ઉદાહરણ 4:** કયું મોડેલ સૌથી સહેલાઈથી સમજાવાય: Deep Neural Network કે **Decision Tree**? → **Decision Tree**
