---
title_gu: સાયબર હુમલા (Malware, Phishing, DDoS, Password)
title_en: "Cyber Attacks: Malware, Ransomware, Phishing, Social Engineering, DDoS"
section: ta-cyber-security
order: 2
marks_weight: 5
---

## આ શું છે?
- **Malware (માલવેર)** = **Mal**icious Soft**ware** — નુકસાન કરવા બનાવેલો પ્રોગ્રામ.
- **Phishing (ફિશિંગ)** = નકલી ઈમેલ/વેબસાઇટથી **છેતરીને** પાસવર્ડ લેવો — માછલી પકડવાનો ગલ.
- **Social Engineering (સોશિયલ એન્જિનિયરિંગ)** = મશીન નહીં, **માણસને** છેતરવો — "હું બેંકમાંથી બોલું છું, OTP આપો".
- **Botnet** = હેકરના કાબૂમાં આવેલાં હજારો કમ્પ્યુટરનું ટોળું (માલિકને ખબર ન હોય).

## નિયમ
### 1. Malware ના પ્રકાર (અગત્યનું)

| નામ | ઓળખ |
|---|---|
| **Virus** | **બીજી ફાઇલને ચોંટે**; માણસ ખોલે ત્યારે ફેલાય |
| **Worm** | **જાતે** નેટવર્કમાં ફેલાય, ફાઇલની જરૂર નહીં (WannaCry નો ફેલાવો) |
| **Trojan** | **સારા પ્રોગ્રામના વેશમાં**; જાતે ફેલાતો નથી |
| **Ransomware** | ફાઇલ **એન્ક્રિપ્ટ** કરી **ખંડણી** માગે (WannaCry 2017, LockBit) |
| **Spyware** | છૂપી **જાસૂસી** |
| **Keylogger** | **ટાઇપ કરેલું** બધું નોંધે |
| **Adware** | જાહેરાતો |
| **Rootkit** | OS માં **ઊંડે છુપાય**, admin હક |
| **Backdoor** | પાછળનો ગુપ્ત દરવાજો |
| **Logic bomb** | **ચોક્કસ તારીખ/શરતે** ફૂટે |
| **Fileless** | ડિસ્ક પર ફાઇલ નહીં, RAM માં |
| **Cryptojacking** | તમારા CPU થી crypto કમાય |

- **Ransomware — Double extortion:** એન્ક્રિપ્ટ + "ડેટા જાહેર કરીશ". **બચાવ: offline backup, patch, MFA; ખંડણી ન આપો; CERT-In ને જાણ.** **RaaS** = Ransomware as a Service.

### 2. Phishing અને Social Engineering

| નામ | રીત |
|---|---|
| **Phishing** | બધાને સરખો ઈમેલ |
| **Spear phishing** | **ચોક્કસ વ્યક્તિ**, તેની માહિતી સાથે |
| **Whaling** | **મોટા અધિકારી** (CEO, સચિવ) |
| **Vishing** | **V**oice — ફોન |
| **Smishing** | **S**MS |
| **Quishing** | **Q**R કોડ |
| **Pharming** | સાચું સરનામું લખો તો પણ **નકલી સાઇટ** (DNS બદલીને) |
| **BEC** | અધિકારીના નામે "તરત પૈસા મોકલો" |
| **Pretexting** | ખોટી વાર્તા |
| **Baiting** | લાલચ — પડેલી **USB** |
| **Tailgating / Piggybacking** | બીજાની પાછળ દરવાજામાં |
| **Shoulder surfing** | ખભા પરથી જોવું |
| **Dumpster diving** | કચરાપેટીમાંથી કાગળ |
| **Deepfake** | AI થી નકલી અવાજ/વીડિયો |

- ભારતમાં: **Digital Arrest** — વીડિયો કૉલ પર નકલી પોલીસ. **કાયદામાં "ડિજિટલ ધરપકડ" જેવું કંઈ નથી** → **1930** પર ફોન.

### 3. નેટવર્ક અને વેબ હુમલા

| | શું |
|---|---|
| **DoS** | **એક** મશીનથી ભારે વિનંતી → સેવા બંધ |
| **DDoS** | **ઘણાં** મશીનથી (**Botnet**) — Volumetric (UDP flood), Protocol (**SYN flood**), Application (HTTP flood) |
| **MITM** (Man in the Middle) | બે વચ્ચે બેસી સાંભળે/બદલે |
| **Spoofing** | ઓળખ નકલી (IP, ઈમેલ, ARP, DNS) |
| **Replay** | પકડેલો સાચો સંદેશ **ફરી મોકલવો** → ઉપાય: OTP, timestamp, nonce |
| **DNS cache poisoning** | DNS ની યાદીમાં ખોટો IP ઘુસાડવો → ઉપાય: **DNSSEC** |
| **Amplification** | નાની વિનંતી, **મોટો જવાબ** ભોગ બનનાર પર (DNS, NTP) |
| **Buffer overflow** | જગ્યા કરતાં **વધુ ડેટા** → બાજુની મેમરી બગડે, હુમલાખોરનો કોડ ચાલે |
| **Watering hole** | લક્ષ્ય જ્યાં **વારંવાર જાય** તે સાઇટ જ બગાડવી |
| **Insider threat** | **અંદરનો** માણસ (બેદરકાર કે જાણી જોઈને) → ઉપાય: Least privilege, log |
| **Sniffing** | પૅકેટ વાંચવાં |
| **Session hijacking** | ચાલુ login ની cookie ચોરવી |
| **SQL Injection / XSS** | ડેટાબેઝ આદેશ / બ્રાઉઝરમાં script ઘૂસાડવી |
| **Supply chain attack** | વિશ્વાસુ સોફ્ટવેરના update માં (SolarWinds 2020) |
| **Zero-day**, **APT** | patch વગરની ખામી; લાંબો, છૂપો, ઘણીવાર દેશ-પ્રેરિત |

- DDoS નો બચાવ: CDN, rate limiting, scrubbing centre, WAF.

### 4. Password attacks (સિલેબસમાં નામથી)

| નામ | રીત | બચાવ |
|---|---|---|
| **Brute Force** | **દરેક શક્ય** સંયોજન | લાંબો પાસવર્ડ, **account lockout** |
| **Dictionary** | **જાણીતા શબ્દો**ની યાદી | સામાન્ય શબ્દ નહીં |
| **Credential stuffing** | બીજી સાઇટનો **લીક** પાસવર્ડ | દરેક જગ્યાએ જુદો, **MFA** |
| **Password spraying** | **એક** પાસવર્ડ, **ઘણાં** ખાતાં (lockout ટાળવા) | MFA |
| **Rainbow table** | તૈયાર hash નું કોષ્ટક | **Salt** |
| **Keylogging** | ટાઇપ કરતાં ચોરે | Antivirus |

## ટ્રિક
- **Virus = Host જોઈએ, Worm = જાતે, Trojan = વેશ.**
- **Smi = SMS, Vi = Voice, Qui = QR, Whale = મોટી માછલી.**
- **Spraying: 1 પાસવર્ડ × ઘણાં ખાતાં; Brute: 1 ખાતું × ઘણા પાસવર્ડ.**
- **Pharming = Phishing + DNS** — લિંક પર ક્લિક પણ ન કરી હોય.
- DoS → DDoS નો વધારાનો **D = Distributed (ઘણાં મશીન)**.

## ઉદાહરણ
**ઉદાહરણ 1:** ફાઇલો ખૂલતી નથી, "Bitcoin મોકલો" એવો સંદેશ. → **Ransomware**

**ઉદાહરણ 2:** મુખ્ય સચિવને તેમના નામ-હોદ્દા સાથે નકલી ઈમેલ. → **Whaling**

**ઉદાહરણ 3:** 4 અંકનો PIN brute force થી વધુમાં વધુ કેટલા પ્રયત્ન? → 10⁴ = **10,000**; 6 અંક → 10,00,000. બચાવ: 3 ભૂલે lock

**ઉદાહરણ 4:** 50,000 કમ્પ્યુટરથી એકસાથે વિનંતી, સાઇટ બંધ. → **DDoS (Botnet)**; તૂટ્યું: **Availability**
