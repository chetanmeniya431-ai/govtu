---
title_gu: SOC, SIEM અને ઇન્સિડન્ટ રિસ્પોન્સ
title_en: "Security Operations: SOC, SIEM and Incident Response"
section: ta-cyber-security
order: 7
marks_weight: 5
---

## આ શું છે?
- **SOC (Security Operations Centre)** = સાયબર સુરક્ષાનો **24×7 કંટ્રોલ રૂમ** — પોલીસ કંટ્રોલ રૂમ જેવો.
- **SIEM (Security Information and Event Management, "સીમ")** = બધાં સાધનના **log ભેગા** કરી **જોડીને** ચેતવણી આપતું સોફ્ટવેર — સેંકડો CCTV નું એક મોટું પડદું, જે જાતે કહે "અહીં કંઈક ગરબડ છે".
- **Incident Response (IR)** = હુમલો થાય ત્યારે **નક્કી પગલાં** — ફાયર બ્રિગેડની ડ્રિલ.

## નિયમ
### 1. Event → Alert → Incident

| શબ્દ | અર્થ |
|---|---|
| **Event** | કંઈ પણ બન્યું (login) |
| **Alert** | શંકાસ્પદ → ચેતવણી |
| **Incident** | CIA ને **ખરેખર** નુકસાન/જોખમ |
| **Breach** | ડેટા **બહાર ગયો** |

### 2. SOC ના લોકો

| સ્તર | કામ |
|---|---|
| **Tier 1 — Triage Analyst** | ચેતવણી જુએ, સાચી-ખોટી અલગ કરે |
| **Tier 2 — Incident Responder** | ઊંડી તપાસ, અટકાવે |
| **Tier 3 — Threat Hunter** | **છુપાયેલા** હુમલા જાતે શોધે |
| **SOC Manager / CISO** | વ્યવસ્થા |

- SOC = **People + Process + Technology**. ગુજરાત: **GSOC** (Gujarat Security Operations Centre, મે 2022).

### 3. SIEM

**SIEM = SIM (log સંગ્રહ, અહેવાલ) + SEM (તરત ચેતવણી).**
**પગલાં:** ભેગા કરો (Collect) → સરખા રૂપમાં (**Normalize**) → **જોડો (Correlate)** → ચેતવણી → અહેવાલ.
- સાધન: **Splunk, IBM QRadar, Microsoft Sentinel, Elastic, Wazuh** (open source).

| | કામ |
|---|---|
| **SIEM** | **જુએ, ચેતવે** |
| **SOAR** | **આપમેળે પગલું** (Playbook: IP બ્લૉક) |
| **XDR** | endpoint + નેટવર્ક + ઈમેલ એક જગ્યાએ |
| **UEBA** | માણસના **વર્તન**માં ફેરફાર |
| **Threat Intelligence** | દુનિયાના હુમલાની માહિતી |

- **IoC (Indicator of Compromise)** = હુમલો **થયો** તેનો પુરાવો (ખોટો IP, hash) · **IoA (Indicator of Attack)** = હુમલો **ચાલી રહ્યો** છે.
- **MITRE ATT&CK** = હુમલાખોરની રીતોનો (TTP) કોષ.
- **Cyber Kill Chain** (Lockheed Martin) — 7: Reconnaissance → Weaponization → Delivery → Exploitation → Installation → **Command & Control (C2)** → Actions on Objectives. **વહેલું તોડો = ઓછું નુકસાન.**

### 4. Incident Response નાં પગલાં (ખૂબ અગત્યનું)

| **NIST SP 800-61 (4)** | **SANS (6) — PICERL** |
|---|---|
| 1. **Preparation** | 1. **P**reparation (તૈયારી) |
| 2. **Detection & Analysis** | 2. **I**dentification (ઓળખ) |
| 3. **Containment, Eradication & Recovery** | 3. **C**ontainment (**ફેલાવો રોકો**) |
| | 4. **E**radication (**મૂળ કાઢો**) |
| | 5. **R**ecovery (પાછું ચાલુ) |
| 4. **Post-Incident Activity** | 6. **L**essons Learned (શીખ) |

- નવી NIST SP 800-61 **Rev. 3 (એપ્રિલ 2025)** આ પગલાંને **CSF 2.0** ના 6 કાર્ય સાથે જોડે છે.
- **CERT-In ને 6 કલાકમાં જાણ** (28 એપ્રિલ 2022 નો આદેશ); log **180 દિવસ** ભારતમાં. વ્યક્તિગત ડેટા ગયો → DPDP: Data Protection Board અને લોકોને જાણ (મે 2027 થી).
- **Containment:** મશીનને **નેટવર્કથી અલગ** કરો — **બંધ (power off) ન કરો**, RAM ના પુરાવા જાય.

### 5. માપ (KPI)

| માપ | અર્થ |
|---|---|
| **MTTD** | **શોધવામાં** સરેરાશ સમય |
| **MTTR** | **જવાબ/સુધારામાં** સરેરાશ સમય |
| **MTTC** | **ફેલાવો રોકવામાં** |
| **Dwell time** | હુમલાખોર છુપાઈને કેટલો રહ્યો |
| False positive rate | ખોટી ચેતવણી % |

## ટ્રિક
- **PICERL: "પહેલા તૈયારી, ઓળખો, રોકો, કાઢો, ચાલુ કરો, શીખો".**
- **Containment = આગ ફેલાતી રોકો; Eradication = આગનું મૂળ કાઢો** (સૌથી વધુ ફસાવે).
- **SIEM = આંખ, SOAR = હાથ.**
- "**જોડીને અર્થ કાઢે (Correlation)**" → SIEM.

## ઉદાહરણ
**ઉદાહરણ 1:** ransomware દેખાયું. **પહેલું** કામ? → મશીનને **નેટવર્કથી અલગ** (Containment)

**ઉદાહરણ 2:** એક જ ID થી 9:00 એ અમદાવાદ અને 9:10 એ રશિયાથી login. કોણ પકડે? → **SIEM / UEBA ("Impossible travel")**

**ઉદાહરણ 3:** 4 બનાવ 2, 4, 6, 12 કલાકે શોધાયા. MTTD? → 24 ÷ 4 = **6 કલાક**

**ઉદાહરણ 4:** માલવેર કાઢ્યું, પાસવર્ડ બદલ્યા, ખામી patch કરી. કયું પગલું? → **Eradication**

**ઉદાહરણ 5:** ખોટો IP દેખાય તો firewall માં જાતે બ્લૉક થાય. → **SOAR**
