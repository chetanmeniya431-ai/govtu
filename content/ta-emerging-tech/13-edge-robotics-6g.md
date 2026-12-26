---
title_gu: Edge Computing, Robotics, 5G/6G, Digital Identity
title_en: Edge Computing, Robotics, 5G/6G, Digital Identity and Future Trends
section: ta-emerging-tech
order: 13
marks_weight: 5
---

## આ શું છે?
આ પાનામાં 5 ઉભરતા વિષય:
- **Edge Computing (એજ કમ્પ્યુટિંગ)** = ડેટા જ્યાં બને **ત્યાં જ** ગણતરી — શહેરની હૉસ્પિટલ જવાને બદલે **ગામના દવાખાને** ઇલાજ.
- **Robotics (રોબોટિક્સ)** = ભૌતિક કામ કરતાં મશીન.
- **5G/6G** = મોબાઇલ નેટવર્કની પેઢી.
- **Digital Identity (ડિજિટલ ઓળખ)** = ઑનલાઇન "હું કોણ છું" સાબિત કરવું.
- **ભવિષ્યના પ્રવાહ.**

## નિયમ
### 1. Edge Computing

| | **Edge** | **Fog** | **Cloud** |
|---|---|---|---|
| ક્યાં | સાધન પર | નજીકનું gateway | દૂર data centre |
| મોડું | **1–10 ms** | 10–50 ms | 50–200 ms |
| તાકાત | ઓછી | મધ્યમ | **ખૂબ** |
| ઉદાહરણ | ગાડીની બ્રેક, CCTV માં ચહેરો | કારખાનાનું server | મહિનાનો રિપોર્ટ |

- **MEC** (Multi-access Edge Computing) = 5G ટાવર પાસે server. **Edge AI / TinyML** = ફોન/સેન્સર પર જ AI.

### 2. Robotics

| ભાગ | કામ |
|---|---|
| **Sensor** | જુએ |
| **Controller** | મગજ |
| **Actuator** | મોટર, સ્નાયુ |
| **End Effector** | છેડાનો **હાથ** (gripper, વેલ્ડર) |
| **DoF** (Degrees of Freedom) | કેટલી દિશામાં હલે — સામાન્ય હાથ **6** |

| પ્રકાર | ઉદાહરણ |
|---|---|
| **Industrial** | વેલ્ડિંગ હાથ |
| **Cobot** | માણસ **સાથે** કામ કરે |
| **Humanoid** | માણસ જેવો |
| **AGV / AMR** | ગોડાઉનમાં: AGV = **નક્કી** પાટે, AMR = **પોતે** રસ્તો શોધે |
| **Drone (UAV)** | આકાશમાં |
| **RPA** | **સોફ્ટવેર** રોબોટ (શરીર નહીં) |

- **"Robot"** શબ્દ: **Karel Čapek**, 1920 (R.U.R. નાટક). **Asimov ના 3 નિયમ** (1942): માણસને નુકસાન નહીં → આદેશ માનો → પોતાને બચાવો.
- **ભારત:** **Vyommitra** (ISRO, ગગનયાન), **Daksh** (DRDO, બૉમ્બ નિકાલ), **Bandicoot** (ગટર સફાઈ), Manav.
- **ડ્રોન (ભારત):** **Drone Rules 2021**; નિયંત્રક **DGCA**, પોર્ટલ **Digital Sky**. વજનથી 5 પ્રકાર: **Nano** ≤ 250 ગ્રામ · **Micro** ≤ 2 કિલો · **Small** ≤ 25 · **Medium** ≤ 150 · **Large** > 150. **Green zone** માં 400 ફૂટ સુધી ઉડાન મંજૂરી વગર.

### 3. 5G અને 6G

| | **5G** (IMT-2020) | **6G** (IMT-2030) |
|---|---|---|
| ટોચની ઝડપ | **20 Gbps** | ITU લક્ષ્ય **50–200 Gbps** (લૅબમાં 1 Tbps ની વાત) |
| મોડું | **1 ms** | **0.1–1 ms** |
| ઉપયોગ | **eMBB, URLLC, mMTC** (3) | **6** (નીચે) |
| ક્યારે | ભારત: **1 ઑક્ટોબર 2022** | ~**2030** |
| ખાસ | mmWave, Network Slicing | **THz**, AI અંદર જ, ઉપગ્રહ, **સેન્સિંગ** |

**6G ના 6 ઉપયોગ (ITU):** Immersive · Massive · **HRLLC** (અતિ ભરોસાપાત્ર) · **Ubiquitous Connectivity** (બધે) · **AI + Communication** · **Integrated Sensing** (નેટવર્ક જ રડાર).

- **Bharat 6G Vision:** 22/23 માર્ચ **2023**; **2030** સુધીમાં આગેવાન; **Bharat 6G Alliance**; દુનિયાના 6G પેટન્ટમાં **10%** નું લક્ષ્ય.

### 4. Digital Identity

| મોડેલ | કોણ સંભાળે | ઉદાહરણ |
|---|---|---|
| **Centralised** | એક સંસ્થા | **Aadhaar** |
| **Federated** | એક login, ઘણી જગ્યા (**SSO**) | **MeriPehchaan**, Google login |
| **Decentralised / SSI** | **વ્યક્તિ પોતે**, wallet માં | **DID + Verifiable Credential** (W3C) |

- **SSI** (Self-Sovereign Identity): ફક્ત **જરૂરી** વિગત બતાવો ("18 થી ઉપર: હા", જન્મતારીખ નહીં). EU: **Digital Identity Wallet**.

### 5. ભવિષ્યના પ્રવાહ (એક લીટી)

| મુદ્દો | વિગત |
|---|---|
| **Physical AI** | AI + રોબોટ શરીર |
| **Autonomous Vehicle** | **SAE Level 0–5**; 5 = પૂરી સ્વયંસંચાલિત |
| **Brain–Computer Interface** | મગજથી કમ્પ્યુટર (Neuralink) |
| **Neuromorphic Chip** | મગજ જેવી ચિપ |
| **3D / 4D Printing** | થરથી વસ્તુ / સમય સાથે આકાર બદલે |
| **Wearable** | શરીરે પહેરાય: smart watch, ECG પટ્ટી |
| **Web3** | blockchain આધારિત વેબ |
| **Industry 4.0 → 5.0** | automation → **માણસ + મશીન** સાથે |
| **Green IT** | ઓછી વીજળી |
| **DNA Storage** | DNA માં ડેટા |

## ટ્રિક
- **ઝડપી નિર્ણય → Edge; ભારે ગણતરી → Cloud.**
- **Actuator = સ્નાયુ; End Effector = આંગળી.**
- **5G ત્રણ: e-U-m; 6G = છ.** (6G માં **6** ઉપયોગ!)
- **C-F-D: Central → Federated → Decentralised** = કાબૂ સરકારથી વ્યક્તિ તરફ.
- **RPA = શરીર વગરનો રોબોટ.**

## ઉદાહરણ
**ઉદાહરણ 1:** 100 km/h ની ગાડી 100 ms માં કેટલું ચાલે? → 27.8 m/s × 0.1 = **≈ 2.8 મીટર** → એટલે બ્રેક **Edge** પર

**ઉદાહરણ 2:** 5G ની 20 Gbps, 6G ની 200 Gbps. કેટલા ગણી? → **10**

**ઉદાહરણ 3:** રોબોટ પાટા વગર પોતે રસ્તો શોધીને સામાન પહોંચાડે. → **AMR**

**ઉદાહરણ 4:** દુકાનદારને જન્મતારીખ બતાવ્યા વગર "18+" સાબિત. કયું મોડેલ? → **SSI / Verifiable Credential**

**ઉદાહરણ 5:** ગટર સાફ કરતો ભારતીય રોબોટ? → **Bandicoot**
