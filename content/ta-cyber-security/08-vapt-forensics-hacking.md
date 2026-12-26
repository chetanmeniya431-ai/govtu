---
title_gu: VAPT, ડિજિટલ ફોરેન્સિક્સ અને એથિકલ હેકિંગ
title_en: VAPT, Digital Forensics and Ethical Hacking
section: ta-cyber-security
order: 8
marks_weight: 5
---

## આ શું છે?
- **VA (Vulnerability Assessment)** = નબળાઈની **યાદી** — ડૉક્ટરની આખા શરીરની તપાસ.
- **PT (Penetration Testing)** = ખરેખર **ઘૂસી જોવું** કે નબળાઈ વપરાય છે? — મંજૂરી સાથે ચોરી કરી જોવી.
- **Ethical Hacking (એથિકલ હેકિંગ)** = **લેખિત મંજૂરી** સાથે હુમલાખોરની જેમ વિચારી ખામી શોધવી.
- **Digital Forensics (ડિજિટલ ફોરેન્સિક્સ)** = કમ્પ્યુટરમાંથી **અદાલતમાં ચાલે એવા** પુરાવા કાઢવા.

## નિયમ
### 1. VA vs PT (ખાસ)

| | **VA** | **Penetration Testing** |
|---|---|---|
| પ્રશ્ન | "**શું** નબળું છે?" | "**કેટલું ઊંડે** ઘૂસાય?" |
| રીત | **આપમેળે** સ્કેન | **હાથે**, exploit |
| પહોળું/ઊંડું | **પહોળું** | **ઊંડું** |
| વારંવાર | દર મહિને / ત્રિમાસિક | વર્ષે 1–2 વાર |
| False positive | વધુ | ઓછા |
| સાધન | **Nessus, OpenVAS, Qualys** | **Metasploit, Burp Suite, Nmap**, Kali Linux |

| પરીક્ષણ | પરીક્ષકને શું ખબર |
|---|---|
| **Black box** | **કંઈ નહીં** (બહારના હુમલાખોર જેવું) |
| **White box** | **બધું** (કોડ, નકશો) |
| **Grey box** | થોડું (સામાન્ય login) |

- **પગલાં:** Planning + **લેખિત મંજૂરી (Rules of Engagement)** → Reconnaissance → Scanning → Exploitation → અહેવાલ → સુધારા પછી **ફરી તપાસ**.
- **CVSS** (ગંભીરતા 0–10): Low 0.1–3.9 · **Medium 4.0–6.9** · **High 7.0–8.9** · **Critical 9.0–10**. **CVE** = જાહેર ખામીનો નંબર (CVE-2021-44228 = Log4Shell) · **CWE** = ખામીનો પ્રકાર · **NVD** = NIST નો ડેટાબેઝ.
- સરકારી વેબસાઇટ hosting પહેલાં **CERT-In empanelled auditor** પાસે "Safe to host" audit; CERT-In ની 2025 ની માર્ગદર્શિકા — **વર્ષે ઓછામાં ઓછું એક** audit.

### 2. હેકર અને ટીમ

| | કોણ |
|---|---|
| **White hat** | **મંજૂરી સાથે**, સારા માટે |
| **Black hat** | ગુનેગાર |
| **Grey hat** | મંજૂરી **વગર**, પણ નુકસાનનો ઇરાદો નહીં (તો પણ ગેરકાયદે) |
| **Script kiddie** | બીજાનાં સાધન વાપરતો શિખાઉ |
| **Hacktivist** | વિચારધારા માટે |
| **State-sponsored (APT)** | દેશ-પ્રેરિત |

- **Red Team** = હુમલો · **Blue Team** = બચાવ · **Purple** = બંને સાથે શીખે · **Bug Bounty** = ખામી શોધનારને ઇનામ.
- **Responsible disclosure** = ખામી મળે તો પહેલાં **કંપની / CERT-In** ને જણાવો; સુધરે **પછી** જાહેર કરો.
- **5 તબક્કા:** **Reconnaissance** (માહિતી) → **Scanning** → **Gaining Access** → **Maintaining Access** → **Clearing Tracks**. Passive recon = સીધો સંપર્ક નહીં (Google, WHOIS); Active = સીધો (port scan).

### 3. ડિજિટલ ફોરેન્સિક્સનાં પગલાં
**Identification (ઓળખ) → Preservation (સાચવણી) → Collection (ભેગું) → Examination → Analysis → Presentation / Reporting (અહેવાલ)**

| નિયમ | અર્થ |
|---|---|
| **Chain of Custody** | પુરાવો **કોની પાસે, ક્યારે, કેમ** — દરેક હાથબદલીની લેખિત સાંકળ; તૂટે → અદાલત ન માને |
| **Write blocker** | મૂળ ડિસ્ક પર **લખાય નહીં** |
| **Bit-stream image** | આખી ડિસ્કની **અસલ જેવી નકલ**; **તપાસ નકલ પર**, મૂળ પર નહીં |
| **Hash (SHA-256)** | નકલ = મૂળ, તેની **સાબિતી** |

- **Order of Volatility** (જે જલદી ભૂંસાય તે પહેલાં): **CPU register/cache → RAM → નેટવર્ક સ્થિતિ → ડિસ્ક → log/backup**.
- **પ્રકાર:** Disk, Memory (Volatility), Network (Wireshark), Mobile (Cellebrite), Cloud, Email. સાધન: **Autopsy, EnCase, FTK**.
- **કાયદો:** ઇલેક્ટ્રોનિક પુરાવો — **ભારતીય સાક્ષ્ય અધિનિયમ 2023, કલમ 63** (જૂની Evidence Act **65B**), પ્રમાણપત્ર સાથે; IT Act **79A** = ઇલેક્ટ્રોનિક પુરાવાના પરીક્ષક. ગુજરાતમાં **NFSU (National Forensic Sciences University), ગાંધીનગર**.
- **Anti-forensics:** ડેટા ભૂંસવો, steganography, log બદલવા.

## ટ્રિક
- **VA = "યાદી", PT = "ઘૂસો".** Black box = **આંખે પાટા**.
- **White hat = મંજૂરી** — ફરક ઇરાદાનો નહીં, **મંજૂરીનો**.
- **RAM પહેલાં, ડિસ્ક પછી** (Volatility).
- **Chain of Custody = રજિસ્ટરમાં સહી** — કોણે લીધું, કોણે આપ્યું.
- CVSS: **4-7-9** થી Medium, High, Critical શરૂ.

## ઉદાહરણ
**ઉદાહરણ 1:** ખામી CVSS 9.8. સ્તર? → **Critical** → તરત patch

**ઉદાહરણ 2:** જપ્ત laptop ચાલુ છે. પહેલાં શું લેશો? → **RAM** (બંધ કરતાં ભૂંસાય)

**ઉદાહરણ 3:** નકલ અને મૂળ ડિસ્કનો SHA-256 સરખો. શું સાબિત? → **Integrity** — નકલ બરાબર

**ઉદાહરણ 4:** મિત્રની સાઇટમાં મંજૂરી વગર ખામી શોધી તેને કહ્યું. કયો હેકર? → **Grey hat**

**ઉદાહરણ 5:** પરીક્ષકને source code અને નકશો આપ્યો. → **White box**
