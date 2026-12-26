---
title_gu: ડેટા સેન્ટરની સુરક્ષા, લોગિંગ અને ઓડિટ
title_en: "Data Centre Security: IAM, Encryption, Zero Trust, Logging, Audit"
section: ta-cyber-security
order: 16
marks_weight: 5
---

## આ શું છે?
- **Data Centre Security** = સરકારનો આખો ડેટા એક ઇમારતમાં હોય, તેથી **ડુંગળી જેવાં સ્તર**: બહારનો દરવાજો → ઇમારત → સર્વર રૂમ → rack → સર્વર → ડેટા.
- **Monitoring (મોનિટરિંગ)** = સતત જોવું · **Logging (લોગિંગ)** = **બધું નોંધવું** (રજિસ્ટર) · **Auditing (ઓડિટિંગ)** = નોંધ અને નિયમ **તપાસવા** (હિસાબ તપાસ).

## નિયમ
### 1. સુરક્ષાનાં સ્તર

| સ્તર | સાધન |
|---|---|
| **1. Perimeter** | વાડ, ગાર્ડ, CCTV, bollard |
| **2. ઇમારત** | ઓળખકાર્ડ, મુલાકાતી રજિસ્ટર |
| **3. સર્વર રૂમ** | **Biometric + કાર્ડ, Mantrap** (બે દરવાજા, એક સમયે એક ખૂલે → tailgating રોકે) |
| **4. Rack** | તાળું, કૅમેરા |
| **5. સિસ્ટમ** | Hardening, patch, EDR |
| **6. ડેટા** | Encryption, backup |

- **પર્યાવરણ:** તાપમાન 18–27°C, ભેજ, પાણી-leak sensor, ધુમાડો (**VESDA**), ગેસ fire suppression.

### 2. IAM ડેટા સેન્ટરમાં
- **RBAC + Least Privilege + MFA**; admin માટે **PAM** (vault, session recording, Just-in-Time) · વહેંચાયેલું `admin` ખાતું **નહીં** · **Service account** ની ચાવી નિયમિત બદલો · **Break-glass account** = કટોકટી માટે, સીલ કરેલું · જાય તે કર્મચારીનો હક તરત બંધ.

### 3. Encryption

| ક્યાં | શું |
|---|---|
| **At rest** (ડિસ્ક) | **AES-256**, **TDE** (ડેટાબેઝ), SED (પોતે એન્ક્રિપ્ટ કરતી ડિસ્ક) |
| **In transit** | **TLS 1.3**, IPsec, SSH, MACsec |
| **In use** | Confidential computing (TEE) |
| **ચાવી (Key management)** | **HSM / KMS** માં, ડેટાથી **અલગ**; નિયમિત બદલો (rotation) |
| **નાશ** | **Crypto-shredding** = ચાવી ભૂંસો → ડેટા નકામો; degauss, shred |

### 4. Network Security
- **Segmentation:** VLAN, **DMZ**, Management network **અલગ** · Firewall: બહાર **North–South** (આવતો-જતો), અંદર **East–West** (સર્વર-સર્વર) — **Micro-segmentation** · IDS/IPS, **WAF**, DDoS scrubbing · Jump server.

### 5. Zero Trust Architecture (ઝલક)
- નેટવર્કની અંદર હોવું ≠ વિશ્વાસ. દરેક વિનંતી: **ઓળખ + સાધન + સંદર્ભ** → **Policy Engine** → આપો/ના પાડો. દરેક સર્વર પોતાનો "કિલ્લો".

### 6. Monitoring — NOC vs SOC

| | **NOC** | **SOC** |
|---|---|---|
| પૂરું નામ | Network Operations Centre | Security Operations Centre |
| પ્રશ્ન | "**ચાલે** છે?" | "**સુરક્ષિત** છે?" |
| જુએ | Uptime, CPU, bandwidth | હુમલો, malware |
| સાધન | Zabbix, Nagios, Prometheus | **SIEM**, SOAR |

- **DCIM** = વીજળી, ઠંડક. **SNMP** (161/162) = સાધનની સ્થિતિ.

### 7. Logging
- **શું નોંધવું?** login (સફળ **અને** નિષ્ફળ), હક બદલવો, ફાઇલ બદલવી, admin નું કામ, firewall deny.
- દરેક log માં **5 W:** **Who** (કોણ), **What** (શું), **When** (ક્યારે), **Where** (ક્યાંથી — IP), **Outcome** (પરિણામ).
- **Syslog** (port **514**) ની ગંભીરતા **0–7**: 0 Emergency, 1 Alert, 2 Critical, 3 Error, 4 Warning, 5 Notice, 6 Informational, 7 Debug — **0 સૌથી ગંભીર**.
- **NTP** (123) થી બધાની **ઘડિયાળ સરખી** (CERT-In: NIC/NPL ના NTP) — નહીં તો ઘટનાક્રમ ન મળે.
- **કેન્દ્રીય** જગ્યાએ, બદલી ન શકાય એવું (**WORM / Immutable**), **180 દિવસ** ભારતમાં (**Log retention**, CERT-In). પાસવર્ડ, આધાર નંબર **log માં નહીં**.

### 8. Auditing

| પ્રકાર | કોણ |
|---|---|
| **Internal (1st party)** | પોતે |
| **2nd party** | ગ્રાહક |
| **External (3rd party)** | સ્વતંત્ર સંસ્થા |

- **પગલાં:** Planning → Fieldwork (પુરાવા) → Findings (**Non-conformity**) → Report → **Corrective action** → Follow-up.
- **ધોરણ:** **ISO 27001**, ISO 22301, TIA-942, Uptime Tier, PCI DSS, **SOC 2** — **Type I** (એક દિવસે ડિઝાઇન બરાબર?) vs **Type II** (**6–12 મહિના** ખરેખર ચાલ્યું?).
- ⚠ **SOC 2** (audit અહેવાલ, System and Organization Controls) ≠ **SOC** (કંટ્રોલ રૂમ).
- **Log = પુરાવો, Audit = તપાસ.** Audit trail = કોઈ કામની શરૂઆતથી અંત સુધીની સાંકળ.

## ટ્રિક
- **NOC = ચાલે છે?, SOC = સુરક્ષિત છે?**
- Syslog: **0 = આગ, 7 = ગપસપ (debug)**.
- **North–South = બહાર-અંદર, East–West = સર્વર-સર્વર.**
- **Type I = ફોટો, Type II = વીડિયો.**

## ઉદાહરણ
**ઉદાહરણ 1:** Syslog level 3 અને 5. વધુ ગંભીર? → **3 (Error)** — ઓછો આંકડો

**ઉદાહરણ 2:** firewall log માં 10:05 અને સર્વર log માં 10:12, ઘટના એક જ. કારણ? → ઘડિયાળ જુદી → **NTP**

**ઉદાહરણ 3:** admin એ પોતાનું ખોટું કામ છુપાવવા log ભૂંસ્યા. રોકવા? → **કેન્દ્રીય, Immutable (WORM) log** + Separation of Duties

**ઉદાહરણ 4:** એક જણના કાર્ડ પર બે જણ ઘૂસ્યા. કયું સાધન રોકે? → **Mantrap**
