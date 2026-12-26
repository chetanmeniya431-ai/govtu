---
title_gu: Federated Learning અને Privacy Enhancing Technologies
title_en: Federated Learning and Privacy Enhancing Technologies (PETs)
section: ta-emerging-tech
order: 14
marks_weight: 5
---

## આ શું છે?
- AI ને શીખવવા ડેટા જોઈએ, પણ હૉસ્પિટલ દર્દીની ફાઇલ **બહાર ન આપી શકે**. ઉપાય:
- **Federated Learning (સંઘીય શિક્ષણ)** = **ડેટા ન મોકલો, મોડેલ મોકલો.** મોડેલ દરેક હૉસ્પિટલમાં જઈ **ત્યાં જ** શીખે; ફક્ત **શીખેલા આંકડા (weights)** પાછા આવે.
- જેમ શિક્ષક દરેક ગામે જઈ શીખી આવે, ગામનો ચોપડો ઉઠાવી ન લાવે.
- **PETs (Privacy Enhancing Technologies, ગોપનીયતા વધારતી ટેકનોલોજી)** = ડેટાનો **ઉપયોગ થાય, પણ વ્યક્તિ ન ઓળખાય** — એવી બધી રીતો.

## નિયમ
### 1. Federated Learning નાં પગલાં

<svg viewBox="0 0 330 118" width="330" height="118" role="img" aria-label="સેન્ટ્રલ સર્વર અને ત્રણ હૉસ્પિટલ: મોડેલ નીચે જાય, શીખેલા આંકડા ઉપર આવે">
  <g stroke="#059669" stroke-width="2"><line x1="140" y1="34" x2="60" y2="80"/><line x1="165" y1="34" x2="165" y2="80"/><line x1="190" y1="34" x2="270" y2="80"/></g>
  <g fill="#d1fae5" stroke="#059669"><rect x="100" y="6" width="130" height="28" rx="5"/><rect x="10" y="80" width="96" height="30" rx="5"/><rect x="118" y="80" width="96" height="30" rx="5"/><rect x="226" y="80" width="96" height="30" rx="5"/></g>
  <g font-size="12" fill="#065f46" text-anchor="middle"><text x="165" y="24">Server: મોડેલ</text><text x="58" y="99">હૉસ્પિટલ A</text><text x="166" y="99">હૉસ્પિટલ B</text><text x="274" y="99">હૉસ્પિટલ C</text><text x="52" y="56" font-size="11">મોડેલ ↓</text><text x="280" y="56" font-size="11">weights ↑</text></g>
</svg>

1. Server શરૂનું **મોડેલ** મોકલે.
2. દરેક સ્થળ **પોતાના ડેટા** પર શીખવે (ડેટા **બહાર ન જાય**).
3. ફક્ત **weights / gradients** પાછા.
4. Server **સરેરાશ** કાઢે — **FedAvg** (જેનો ડેટા વધુ, તેનું વજન વધુ).
5. ફરી 1 થી.

| | **સામાન્ય (Centralised) ML** | **Federated Learning** |
|---|---|---|
| શું ખસે | **ડેટા** | **મોડેલ** |
| ગોપનીયતા | ઓછી | **વધુ** |
| મુશ્કેલી | એક જગ્યાએ જોખમ | ધીમું, સંચાર વધુ, ડેટા જુદો-જુદો (**Non-IID**) |

- **પ્રકાર:** **Horizontal** (લક્ષણ સરખાં, **લોકો જુદા** — બે શહેરની હૉસ્પિટલ) · **Vertical** (**લોકો સરખા**, લક્ષણ જુદાં — બેંક + દુકાન) · **Cross-device** (લાખો ફોન) / **Cross-silo** (થોડી સંસ્થા).
- **ઉદાહરણ:** Google **Gboard** નું આગલા શબ્દનું સૂચન (Google, 2016–17 થી).
- **જોખમ:** **Model Poisoning** (કોઈ ખોટું શીખવે); weights પરથી અંદાજ → એટલે સાથે **Differential Privacy** વાપરો.

### 2. PETs નું કોષ્ટક (ખૂબ અગત્યનું)

| PET | એક લીટીમાં | ઉપમા |
|---|---|---|
| **Differential Privacy** | પરિણામમાં થોડો **ઘોંઘાટ (noise)**; કોઈ **એક** વ્યક્તિ છે કે નહીં તે ન કળાય | "લગભગ 40" |
| **Homomorphic Encryption (HE)** | **તાળું ખોલ્યા વગર** ગણતરી | મોજાં પહેરી બંધ કાચના ડબ્બામાં કામ |
| **SMPC** (Secure Multi-Party Computation) | ઘણા મળીને ગણે, **કોઈ પોતાનો આંકડો ન કહે** | પગારની સરેરાશ |
| **Zero-Knowledge Proof (ZKP)** | **કહ્યા વગર સાબિત** કરો | "18+ છું", જન્મતારીખ નહીં |
| **TEE** (Trusted Execution Environment) | ચિપમાં **સુરક્ષિત ઓરડો** (**Confidential Computing**) | તિજોરીમાં બેસીને ગણવું |
| **Synthetic Data** | **બનાવટી**, પણ આંકડાકીય રીતે સાચા જેવો | નકલી દર્દી |
| **Federated Learning** | ડેટા ઘરે, મોડેલ ફરે | |

### 3. Anonymisation અને Pseudonymisation

| | **Anonymisation** | **Pseudonymisation** |
|---|---|---|
| શું | ઓળખ **કાયમ** ભૂંસી | નામને બદલે **કોડ** (ID-101) |
| પાછું મળે? | **ના** | **હા**, ચાવીથી |
| અંગત ડેટા ગણાય? | ના | **હા** (હજી) |

- બીજી રીત: **Masking** (XXXX-XXXX-1234), **Tokenisation** (કાર્ડ નંબરને બદલે token), **Generalisation** (ઉંમર 27 → 20–30).
- **k-Anonymity:** દરેક વ્યક્તિ ઓછામાં ઓછા **k** જણ જેવી દેખાય. k = 3 → એક જેવી ઉંમર-ગામ-લિંગવાળા ≥ 3.

### 4. સમજીએ આંકડાથી
- **HE (શીખવા માટેનું રમકડું):** તાળું = "× 3". 5 → 15, 7 → 21. **તાળામાં જ** સરવાળો: 36. ખોલો: 36 ÷ 3 = **12 = 5 + 7** ✔
- **HE ના પ્રકાર:** **Partial** (એક ક્રિયા) → **Somewhat** (થોડી) → **Fully (FHE)** (બધી, પણ ધીમું; Craig Gentry, 2009).
- **SMPC:** A, B, C ના પગાર (હજાર) 20, 30, 40. A ગુપ્ત 1,000 ઉમેરી 1,020 આપે → B 1,050 → C 1,090 → A 1,000 બાદ કરે = 90 → સરેરાશ **30**. કોઈએ પોતાનો પગાર ન કહ્યો!
- **Differential Privacy** નો આંક **ε (epsilon)**: **નાનો ε = વધુ ગોપનીયતા, ઓછી ચોકસાઈ**.

### 5. ભારત
**DPDP Act 2023** (ઓછામાં ઓછો ડેટા, સંમતિ) · **DEPA** (સંમતિથી ડેટા વહેંચણી; Account Aggregator) · IndiaAI ના **Safe & Trusted AI** માં privacy સાધનો · **Aadhaar VID / Masked Aadhaar**.

## ટ્રિક
- **Federated = મોડેલ ફરે; HE = તાળામાં ગણો; SMPC = સાથે ગણો; ZKP = કહ્યા વગર સાબિત; DP = ઘોંઘાટ; TEE = સુરક્ષિત ઓરડો.**
- **"noise" દેખાય → Differential Privacy. "encrypted ડેટા પર ગણતરી" → Homomorphic.**
- **P**seudo = **P**aછું મળે; **A**nonymous = **A**vashya ગયું.
- Encryption ના 3 વખત: **at rest, in transit, in use** — **in use** માટે HE અને TEE.

## ઉદાહરણ
**ઉદાહરણ 1:** FedAvg: A માં 100 રેકોર્ડ, weight 0.8; B માં 300, weight 0.6. નવું? → (100×0.8 + 300×0.6) ÷ 400 = 260 ÷ 400 = **0.65**

**ઉદાહરણ 2:** cloud ડેટા ખોલ્યા વગર તેનો સરવાળો કરે. → **Homomorphic Encryption**

**ઉદાહરણ 3:** સર્વેમાં સાચા 40, જાહેર કર્યા 42. → **Differential Privacy**

**ઉદાહરણ 4:** દર્દીનું નામ → "P-1023", યાદી અલગ તાળામાં. → **Pseudonymisation** (હજી અંગત ડેટા)

**ઉદાહરણ 5:** બેંક અને મૉલ પાસે **સરખા ગ્રાહક**, જુદી માહિતી. કયું Federated? → **Vertical**
