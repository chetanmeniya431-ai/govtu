---
title_gu: સાયબર સિક્યોરિટીના પાયા (CIA Triad)
title_en: "Security Fundamentals: CIA Triad, Threat, Vulnerability, Risk"
section: ta-cyber-security
order: 1
marks_weight: 5
---

## આ શું છે?
- **Cyber Security (સાયબર સુરક્ષા)** = કમ્પ્યુટર, નેટવર્ક અને ડેટાને **ચોરી, ફેરફાર અને બંધ થવાથી** બચાવવું.
- **Information Security** = માહિતીની સુરક્ષા, **કાગળ પર હોય તો પણ**. Cyber security તેનો ડિજિટલ ભાગ.
- **CIA Triad** — ત્રણ પાયા (બેંકના લૉકરથી સમજો):
  - **Confidentiality (ગુપ્તતા)** — લૉકર **ફક્ત માલિક** ખોલે.
  - **Integrity (અખંડતા)** — અંદરની વસ્તુ **કોઈએ બદલી નથી**.
  - **Availability (ઉપલબ્ધતા)** — જરૂર પડે ત્યારે લૉકર **ખુલ્લું મળે**.

## નિયમ
### 1. CIA — શું તોડે, શું બચાવે (સૌથી વધુ પૂછાય)

| | અર્થ | તોડનાર હુમલો | બચાવ |
|---|---|---|---|
| **C** Confidentiality | ફક્ત હક્કદાર **જુએ** | Data leak, sniffing | **Encryption**, access control, MFA |
| **I** Integrity | ડેટા **બદલાયો નથી** | Tampering, MITM | **Hash**, digital signature |
| **A** Availability | સમયસર **મળે** | **DDoS**, ransomware, વીજળી જવી | **Backup**, RAID, HA, DR |

- ઊલટું = **DAD**: **D**isclosure (ખુલાસો), **A**lteration (ફેરફાર), **D**estruction / Denial (નાશ / ઇનકાર).
- **CIA ઉપરાંત:** **Authenticity** (ખરેખર એ જ વ્યક્તિ), **Non-repudiation** (પછી "મેં નથી કર્યું" ન કહી શકે → **digital signature**), **Accountability** (કોણે કર્યું → log).

### 2. ચાર શબ્દો (ફસામણી)

| શબ્દ | અર્થ | ઘરનું ઉદાહરણ |
|---|---|---|
| **Asset** (સંપત્તિ) | જે બચાવવું છે | ઘરેણાં |
| **Threat** (જોખમ/ભય) | નુકસાન **કરી શકે** તે | ચોર |
| **Vulnerability** (નબળાઈ) | આપણી **ખામી** | ખુલ્લી બારી |
| **Exploit** | નબળાઈનો **ઉપયોગ** કરવાની રીત | બારીમાંથી ચઢવું |
| **Risk** (જોખમની માત્રા) | નુકસાનની **શક્યતા × અસર** | ચોરી થવાની શક્યતા |
| **Control / Countermeasure** | બચાવ | જાળી |

- **Risk = Threat × Vulnerability × Impact** (અથવા Likelihood × Impact). નબળાઈ ન હોય → જોખમ ≈ 0.
- **Attack surface** = હુમલો થઈ શકે એવી **બધી** જગ્યા (ઓછી રાખો) · **Attack vector** = હુમલાનો રસ્તો (ઈમેલ, USB) · **Zero-day** = ખામી, જેનો **patch હજુ નથી**.

### 3. Risk સાથે 4 રસ્તા

| રીત | અર્થ | ઉદાહરણ |
|---|---|---|
| **Mitigate** (ઘટાડો) | બચાવ લગાવો | Firewall |
| **Transfer** (સોંપો) | બીજા પર | **વીમો**, outsourcing |
| **Avoid** (ટાળો) | કામ જ ન કરો | જોખમી એપ બંધ |
| **Accept** (સ્વીકારો) | નાનું જોખમ | લેખિત મંજૂરી |

- બચાવ પછી વધે તે **Residual risk**.
- **ALE = SLE × ARO**: SLE (એક વારનું નુકસાન) = Asset ની કિંમત × Exposure %, ARO = વર્ષે કેટલી વાર.

### 4. Control ના પ્રકાર

| પ્રમાણે | પ્રકાર |
|---|---|
| **સ્વરૂપ** | **Administrative** (નીતિ, તાલીમ) · **Technical** (firewall) · **Physical** (તાળું, CCTV) |
| **કામ** | **Preventive** (રોકે) · **Detective** (શોધે — IDS, log) · **Corrective** (સુધારે — backup) · **Deterrent** (ડરાવે — ચેતવણી બોર્ડ) · **Compensating** (વિકલ્પ) |

### 5. મહત્વના સિદ્ધાંતો

| સિદ્ધાંત | અર્થ |
|---|---|
| **Defence in Depth** (Layered) | ઘણાં સ્તર — કિલ્લાની ખાઈ, દીવાલ, દરવાજો |
| **Least Privilege** | કામ પૂરતો **ઓછામાં ઓછો** હક |
| **Need to Know** | જરૂરી માહિતી જ |
| **Separation of Duties** | એક જણ આખું કામ ન કરે (બિલ બનાવનાર ≠ મંજૂર કરનાર) |
| **Fail-safe / Fail-closed** | ખરાબ થાય તો **બંધ** રહે |
| **Security by Design** | શરૂઆતથી જ સુરક્ષા |
| **Security through obscurity** | છુપાવવા પર જ આધાર — **ખરાબ** |

- **AAA** = **Authentication** (કોણ છો?) → **Authorization** (શું કરી શકો?) → **Accounting** (શું કર્યું?).

## ટ્રિક
- **CIA = "છુપાવો – ન બદલો – ચાલુ રાખો".**
- "બદલાયું" → **I**; "દેખાઈ ગયું" → **C**; "સાઇટ બંધ" → **A**.
- **Threat = ચોર, Vulnerability = ખુલ્લી બારી, Risk = ચોરીની શક્યતા.**
- **વીમો = Transfer** — અગત્યનો પ્રશ્ન.

## ઉદાહરણ
**ઉદાહરણ 1:** પરિણામની વેબસાઇટમાં ઘૂસી ગુણ બદલ્યા. શું તૂટ્યું? → **Integrity**

**ઉદાહરણ 2:** સર્વરની કિંમત ₹1 કરોડ, હુમલામાં 40% નુકસાન, 4 વર્ષે એક વાર. વાર્ષિક નુકસાન? → SLE = ₹40 લાખ, ARO = 0.25 → **ALE = ₹10 લાખ**. ₹3 લાખનો બચાવ પરવડે ✔

**ઉદાહરણ 3:** જૂનું, patch વગરનું Windows = ? → **Vulnerability** (Threat નહીં)

**ઉદાહરણ 4:** કર્મચારી કહે "આ ઑર્ડર મેં નથી મોકલ્યો". કયો ગુણ જોઈએ? → **Non-repudiation**
