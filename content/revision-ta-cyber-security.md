---
title_gu: સાયબર સિક્યોરિટી — છેલ્લી રિવિઝન
title_en: Cyber Security — Last-minute Revision
---

દરેક પ્રકરણના મુખ્ય મુદ્દા અને ટ્રિક, એક જ પાના પર. કંઈ યાદ ન આવે તો પ્રકરણનું શીર્ષક દબાવી આખું પાનું વાંચો.

### 1. [સાયબર સિક્યોરિટીના પાયા (CIA Triad)](/ta-cyber-security/security-fundamentals)

|  | અર્થ | તોડનાર હુમલો | બચાવ |
|---|---|---|---|
| **C** Confidentiality | ફક્ત હક્કદાર **જુએ** | Data leak, sniffing | **Encryption**, access control, MFA |
| **I** Integrity | ડેટા **બદલાયો નથી** | Tampering, MITM | **Hash**, digital signature |
| **A** Availability | સમયસર **મળે** | **DDoS**, ransomware, વીજળી જવી | **Backup**, RAID, HA, DR |

- **CIA = "છુપાવો – ન બદલો – ચાલુ રાખો".**
- "બદલાયું" → **I**; "દેખાઈ ગયું" → **C**; "સાઇટ બંધ" → **A**.
- **Threat = ચોર, Vulnerability = ખુલ્લી બારી, Risk = ચોરીની શક્યતા.**
- **વીમો = Transfer** — અગત્યનો પ્રશ્ન.

### 2. [સાયબર હુમલા (Malware, Phishing, DDoS, Password)](/ta-cyber-security/cyber-attacks)
- **Virus** = **બીજી ફાઇલને ચોંટે**; માણસ ખોલે ત્યારે ફેલાય · **Worm** = **જાતે** નેટવર્કમાં ફેલાય, ફાઇલની જરૂર નહીં (WannaCry નો ફેલાવો) · **Trojan** = **સારા પ્રોગ્રામના વેશમાં**; જાતે ફેલાતો નથી · **Ransomware** = ફાઇલ **એન્ક્રિપ્ટ** કરી **ખંડણી** માગે (WannaCry 2017, LockBit) · **Spyware** = છૂપી **જાસૂસી** · **Keylogger** = **ટાઇપ કરેલું** બધું નોંધે · **Adware** = જાહેરાતો · **Rootkit** = OS માં **ઊંડે છુપાય**, admin હક · **Backdoor** = પાછળનો ગુપ્ત દરવાજો · **Logic bomb** = **ચોક્કસ તારીખ/શરતે** ફૂટે · **Fileless** = ડિસ્ક પર ફાઇલ નહીં, RAM માં · **Cryptojacking** = તમારા CPU થી crypto કમાય
- **Virus = Host જોઈએ, Worm = જાતે, Trojan = વેશ.**
- **Smi = SMS, Vi = Voice, Qui = QR, Whale = મોટી માછલી.**
- **Spraying: 1 પાસવર્ડ × ઘણાં ખાતાં; Brute: 1 ખાતું × ઘણા પાસવર્ડ.**
- **Pharming = Phishing + DNS** — લિંક પર ક્લિક પણ ન કરી હોય.
- DoS → DDoS નો વધારાનો **D = Distributed (ઘણાં મશીન)**.

### 3. [એન્ક્રિપ્શન અને હેશિંગ](/ta-cyber-security/encryption-hashing)
- **DES** = 64-bit block, **56-bit** ચાવી — **તૂટેલું** · **3DES** = DES ત્રણ વાર — હવે બંધ · **AES** (Rijndael, 2001) = **128-bit block**; ચાવી **128 / 192 / 256**; round **10 / 12 / 14** — **આજનું ધોરણ** · **RSA** (1977 — Rivest, Shamir, Adleman) = **મોટી સંખ્યાના અવયવ** મુશ્કેલ; 2048+ bit · **ECC** = **નાની ચાવી**, સરખી સુરક્ષા (256-bit ≈ RSA 3072) — મોબાઇલ · **Diffie–Hellman** = **ચાવી નક્કી કરવા** (key exchange), એન્ક્રિપ્શન નહીં
- **S = Single (Symmetric એક ચાવી), A = A Pair (Asymmetric બે).**
- **"મેળવનારની Public = તાળું; મારી Private = સહી".**
- લંબાઈ: **MD5 128, SHA-1 160, SHA-256 → 256.**
- AES round: **128→10, 192→12, 256→14** (દર વખતે +2).
- "**ચાવી આપ-લે**" → Diffie–Hellman. "**પાસવર્ડ સાચવવા**" → Hash + Salt.

### 4. [ઓળખ અને પ્રવેશ — IAM, MFA, Access Control](/ta-cyber-security/iam-mfa-access)

|  | કોણ નક્કી કરે | ઉદાહરણ |
|---|---|---|
| **DAC** (Discretionary) | **માલિક** પોતે | Windows/Linux ફાઇલની છૂટ |
| **MAC** (Mandatory) | **સિસ્ટમ, સ્તર** (Secret, Top Secret) | **સેના**, SELinux |
| **RBAC** (Role-Based) | **હોદ્દો / ભૂમિકા** | HR ને પગાર દેખાય |
| **ABAC** (Attribute-Based) | **ગુણ**: હોદ્દો + સમય + જગ્યા | "ઑફિસ સમયમાં, ઑફિસ IP થી" |
| **Rule-Based** | નિયમ | Firewall ACL |

- **AuthN = Name (કોણ?), AuthZ = authoriZed (શું?).** ક્રમ N પહેલાં Z.
- **D-AC = Dhani (માલિક), M-AC = Military, R-BAC = Role (હોદ્દો), A-BAC = All ગુણ.**
- **FAR = Far (બહારનો) અંદર આવ્યો** → વધુ ખતરનાક.
- "Google થી login" → OpenID Connect; "એપને ફોટાની છૂટ" → OAuth.

### 5. [ફાયરવોલ, IDS/IPS, VPN અને Endpoint Security](/ta-cyber-security/firewall-ids-endpoint)

| પ્રકાર | શું જુએ | OSI |
|---|---|---|
| **Packet filtering** (Stateless) | IP, port — દરેક પૅકેટ અલગ | 3–4 |
| **Stateful inspection** | **ચાલુ connection યાદ** રાખે | 3–4 |
| **Proxy / Application gateway** | વચ્ચે બેસી content જુએ | 7 |
| **NGFW** (Next-Gen) | Stateful + **એપ ઓળખ + IPS + TLS તપાસ** | 3–7 |
| **WAF** | **ફક્ત વેબ** — SQL injection, XSS | 7 |
| **Host-based** | એક મશીન પર (Windows Defender Firewall) |  |
| **Cloud / FWaaS** | cloud માં (Security Group) |  |

- **IDS = D for Detect; IPS = P for Prevent.**
- **WAF = Web ની જ; NGFW = બધું.**
- **False Negative = ચોર આવ્યો, એલાર્મ ન વાગ્યો** → સૌથી ખરાબ.
- **EDR = "એક સાધન", XDR = "eXtended — બધું".**
- Firewall ની છેલ્લી લીટી હંમેશા **Deny all**.

### 6. [Wi-Fi સિક્યોરિટી અને ઝીરો ટ્રસ્ટ](/ta-cyber-security/wifi-zero-trust)

|  | વર્ષ | એન્ક્રિપ્શન | સ્થિતિ |
|---|---|---|---|
| **WEP** | 1999 | **RC4**, 24-bit IV | **મિનિટમાં તૂટે** |
| **WPA** | 2003 | RC4 + **TKIP** | કામચલાઉ, જૂનું |
| **WPA2** | 2004 | **AES-CCMP** (802.11i) | ચાલે; **KRACK** (2017) ખામી |
| **WPA3** | **2018** | **SAE** (Dragonfly), Enterprise 192-bit | **સૌથી સુરક્ષિત** |

- **W-E-P = "Weak Encryption Protocol" યાદ રાખો** (સાચું નામ Wired Equivalent Privacy).
- **WPA2 = AES, WPA3 = SAE** (અક્ષરો જ આડાઅવળા!).
- Zero Trust = **"દરેક રૂમે ઓળખકાર્ડ"**; 3 સિદ્ધાંત **V-L-A** (Verify, Least, Assume).
- PEP = **P**raveshdwar (દરવાજો); PE = મગજ.

### 7. [SOC, SIEM અને ઇન્સિડન્ટ રિસ્પોન્સ](/ta-cyber-security/soc-siem-incident)
- **Event** = કંઈ પણ બન્યું (login) · **Alert** = શંકાસ્પદ → ચેતવણી · **Incident** = CIA ને **ખરેખર** નુકસાન/જોખમ · **Breach** = ડેટા **બહાર ગયો**
- **PICERL: "પહેલા તૈયારી, ઓળખો, રોકો, કાઢો, ચાલુ કરો, શીખો".**
- **Containment = આગ ફેલાતી રોકો; Eradication = આગનું મૂળ કાઢો** (સૌથી વધુ ફસાવે).
- **SIEM = આંખ, SOAR = હાથ.**
- "**જોડીને અર્થ કાઢે (Correlation)**" → SIEM.

### 8. [VAPT, ડિજિટલ ફોરેન્સિક્સ અને એથિકલ હેકિંગ](/ta-cyber-security/vapt-forensics-hacking)

|  | **VA** | **Penetration Testing** |
|---|---|---|
| પ્રશ્ન | "**શું** નબળું છે?" | "**કેટલું ઊંડે** ઘૂસાય?" |
| રીત | **આપમેળે** સ્કેન | **હાથે**, exploit |
| પહોળું/ઊંડું | **પહોળું** | **ઊંડું** |
| વારંવાર | દર મહિને / ત્રિમાસિક | વર્ષે 1–2 વાર |
| False positive | વધુ | ઓછા |
| સાધન | **Nessus, OpenVAS, Qualys** | **Metasploit, Burp Suite, Nmap**, Kali Linux |

- **Black box** = **કંઈ નહીં** (બહારના હુમલાખોર જેવું) · **White box** = **બધું** (કોડ, નકશો) · **Grey box** = થોડું (સામાન્ય login)
- **VA = "યાદી", PT = "ઘૂસો".** Black box = **આંખે પાટા**.
- **White hat = મંજૂરી** — ફરક ઇરાદાનો નહીં, **મંજૂરીનો**.
- **RAM પહેલાં, ડિસ્ક પછી** (Volatility).
- **Chain of Custody = રજિસ્ટરમાં સહી** — કોણે લીધું, કોણે આપ્યું.
- CVSS: **4-7-9** થી Medium, High, Critical શરૂ.

### 9. [ભારતની સાયબર સુરક્ષા સંસ્થાઓ](/ta-cyber-security/cyber-agencies)

| સંસ્થા | પૂરું નામ | કોની હેઠળ | ક્યારે | કામ |
|---|---|---|---|---|
| **CERT-In** | Indian **Computer Emergency Response Team** | **MeitY** | 2004; IT Act **કલમ 70B** | દેશની **નોડલ** સંસ્થા — બનાવ, ચેતવણી, audit |
| **NIC-CERT** | NIC ની પોતાની CERT | **NIC** (MeitY) | 2017 | **NICNET / સરકારી** સિસ્ટમની સુરક્ષા |
| **NCCC** | National Cyber **Coordination** Centre | **CERT-In** ચલાવે | Phase-I 2017 | ટ્રાફિકના **metadata** પરથી દેશનું સાયબર ચિત્ર (Situational awareness) |
| **NCIIPC** | National **Critical Information Infrastructure Protection** Centre | **NTRO** (PMO) | **16 જાન્યુ. 2014**; IT Act **કલમ 70A** | **અતિ મહત્વની** માળખાકીય સિસ્ટમ |
| **CSK** | **Cyber Swachhta Kendra** (Botnet Cleaning and Malware Analysis Centre) | **CERT-In** | **21 ફેબ્રુ. 2017** | **Botnet/malware સાફ**, મફત સાધનો |
| **I4C** | Indian **Cyber Crime Coordination** Centre | **ગૃહ મંત્રાલય (MHA)** | યોજના 2018, ઉદ્ઘાટન 10 જાન્યુ. 2020 | **સાયબર ગુના**, પોલીસ વચ્ચે સંકલન |
| **Cyber Surakshit Bharat** | કાર્યક્રમ | **MeitY + NeGD** + ઉદ્યોગ | **19 જાન્યુ. 2018** | સરકારી **CISO અને IT અધિકારીની તાલીમ** (PPP) |

- **70A = NCIIPC, 70B = CERT-In** → "A for **A**ti-mahatvanu (CII), B for **B**anav (બનાવ)".
- **CERT-In = બનાવ (MeitY); I4C = ગુનો (MHA); NCIIPC = જીવનરેખા (NTRO/PMO).**
- **1930** = પૈસા ગયા તો પહેલો ફોન. (112 = પોલીસ, 181 = મહિલા.)
- **CSK = કચરો સાફ** (Swachhta) → botnet, malware.

### 10. [IT એક્ટ, 2000](/ta-cyber-security/it-act)

| કલમ | ગુનો | સજા (વધુમાં વધુ) |
|---|---|---|
| **65** | Source code સાથે ચેડાં | 3 વર્ષ / ₹2 લાખ / બંને |
| **66** | કમ્પ્યુટર સંબંધિત ગુના (43 નાં કામ **બેઈમાનીથી**) | **3 વર્ષ / ₹5 લાખ** / બંને |
| **66A** | "વાંધાજનક સંદેશ" | **રદ** — Shreya Singhal કેસ, **24 માર્ચ 2015**; 2023 માં કાયદામાંથી **કાઢી નાખી** |
| **66B** | ચોરેલું સાધન રાખવું | 3 વર્ષ / ₹1 લાખ / બંને |
| **66C** | **ઓળખની ચોરી** (Identity theft) — પાસવર્ડ, સહી | 3 વર્ષ + ₹1 લાખ |
| **66D** | **બીજાનું નામ ધરી છેતરપિંડી** (Personation) | 3 વર્ષ + ₹1 લાખ |
| **66E** | **ગોપનીયતા ભંગ** (ખાનગી ફોટો) | 3 વર્ષ / ₹2 લાખ / બંને |
| **66F** | **સાયબર આતંકવાદ** | **આજીવન કેદ** |
| **67** | અશ્લીલ સામગ્રી | પહેલી વાર 3 વર્ષ + ₹5 લાખ; ફરી 5 વર્ષ + ₹10 લાખ |
| **67A** | જાતીય રીતે સ્પષ્ટ સામગ્રી | 5 વર્ષ + ₹10 લાખ; ફરી 7 વર્ષ |
| **67B** | **બાળકો** સંબંધિત આવી સામગ્રી | 5 વર્ષ + ₹10 લાખ; ફરી 7 વર્ષ |
| **69** | સરકારનો interception / decryption આદેશ ન માનવો | **7 વર્ષ** + દંડ |
| **69A** | વેબસાઇટ/એપ **બ્લૉક** કરવાનો આદેશ | 7 વર્ષ + દંડ |
| **70** | **Protected System** માં ઘૂસવું | **10 વર્ષ** + દંડ |

- **43** = મંજૂરી વગર પ્રવેશ, ડેટા નકલ, વાયરસ, નુકસાન → **વળતર** · **43A** = કંપનીએ સંવેદનશીલ ડેટા **ન સાચવ્યો** → **વળતર** (**મે 2027** થી રદ — DPDP Act તેની જગ્યા લેશે) · **46** = **Adjudicating Officer** (રાજ્યના IT સચિવ) — ₹5 કરોડ સુધીના દાવા · **48** = અપીલ → **TDSAT** (2017 થી)
- **66 નો પરિવાર:** B = **B**ijanu (બીજાનું ચોરેલું સાધન), C = **C**hori ઓળખની, D = **D**hong (વેશ), E = **E**ye (ખાનગી ફોટો), **F = Fear (આતંક)**.
- **43 = ભૂલ/નુકસાન → વળતર; 66 = બેઈમાની → જેલ.** કામ સરખું, **ઇરાદો** જુદો.
- સજા: **66F આજીવન > 70 → 10 વર્ષ > 69, 69A → 7 વર્ષ > 66 → 3 વર્ષ.**
- **66A = રદ** — લગભગ દર પરીક્ષામાં.

### 11. [DPDP એક્ટ, 2023 (વ્યક્તિગત ડેટા સુરક્ષા)](/ta-cyber-security/dpdp-act)
- **13 નવેમ્બર 2025** = Board ની રચનાના નિયમ · **13 નવેમ્બર 2026** = **Consent Manager** ની નોંધણી · **13 મે 2027** = **બાકી બધું** — notice, અધિકાર, breach, દંડ
- **Principal = માલિક (તમે), Fiduciary = ટ્રસ્ટી (સાચવનાર), Processor = મજૂર.**
- દંડ: **"250 – 200 – 200 – 150 – 50 – 10 હજાર"**.
- અમલ: **"13" ત્રણ વાર** — 13 નવે. 2025, 13 નવે. 2026, 13 મે 2027.
- **DPB → TDSAT → હાઈકોર્ટ/સુપ્રીમ**.

### 12. [નેશનલ સાયબર સિક્યોરિટી પોલિસી અને ફ્રેમવર્ક](/ta-cyber-security/policies-frameworks)

| કાર્ય | અર્થ | ઉદાહરણ |
|---|---|---|
| **GOVERN** (નવું) | નીતિ, જવાબદારી | CISO |
| **IDENTIFY** | શું બચાવવું છે | સાધનોની યાદી |
| **PROTECT** | બચાવ | MFA, તાલીમ |
| **DETECT** | શોધ | SIEM |
| **RESPOND** | જવાબ | IR |
| **RECOVER** | પાછું ઊભું | Backup |

- **ISO/IEC 27001:2022** = **ISMS** — **પ્રમાણપત્ર** મળે; Annex A: **93 controls**, 4 જૂથ (સંગઠન 37, લોકો 8, ભૌતિક 14, ટેકનિકલ 34) · **27002** = controls કેવી રીતે — માર્ગદર્શન · **27005** = Risk management · **27017 / 27018** = Cloud / cloud માં વ્યક્તિગત ડેટા · **27701** = **Privacy** · **22301** = Business Continuity · **20000** = IT Service Management
- NIST CSF: **"G-I-P-D-R-R" → "ગણેશ ઈશ્વર પહેલાં દર્શન, રક્ષા, રાહત"**. નવું = **Govern**.
- **27001 = પ્રમાણપત્ર, 27002 = રીત.**
- ISO 27001:2022 = **93** controls (2013 માં **114** હતા).
- **કાર્ડ → PCI; ISMS → 27001; OT → 62443.**

### 13. [સાયબર સુરક્ષાની સારી ટેવો અને જાગૃતિ](/ta-cyber-security/best-practices)

|  | પૂછે | કેવી રીતે |
|---|---|---|
| **SPF** | "આ **સર્વર** ને મોકલવાની છૂટ છે?" | DNS માં માન્ય **IP ની યાદી** |
| **DKIM** | "રસ્તામાં **બદલાયો** તો નથી?" | **Digital signature** (public key DNS માં) |
| **DMARC** | "બંને નિષ્ફળ → **શું કરવું?**" | નીતિ: **none / quarantine / reject** + અહેવાલ |

- **SPF = Server કોણ, DKIM = Digital signature, DMARC = Decision (શું કરવું).**
- **લાંબો = મજબૂત:** ફક્ત નાના અક્ષરના 12 → 26¹² ≈ 9.5 × 10¹⁶; બધાં ચિહ્ન સાથેના 8 → 94⁸ ≈ 6.1 × 10¹⁵. **લાંબો 15 ગણો મજબૂત!**
- તાળું 🔒 = **રસ્તો સુરક્ષિત**, **સામેવાળો સાચો** એમ નહીં.

### 14. [PKI આર્કિટેક્ચર અને ડિજિટલ સર્ટિફિકેટ](/ta-cyber-security/pki-certificates)

| ભાગ | કામ | પાસપોર્ટમાં |
|---|---|---|
| **CA** (Certificate Authority) | પ્રમાણપત્ર **આપે, સહી કરે** | પાસપોર્ટ ઑફિસ |
| **RA** (Registration Authority) | અરજદારની **ઓળખ ચકાસે** | પોલીસ ચકાસણી |
| **VA** (Validation Authority) | હાલ **માન્ય છે?** કહે |  |
| **Repository** | પ્રમાણપત્રોનો ભંડાર |  |
| **CRL** (Certificate Revocation List) | **રદ થયેલાંની યાદી** (સમયાંતરે) | ચોરાયેલા પાસપોર્ટની યાદી |
| **OCSP** | એક પ્રમાણપત્ર વિશે **તરત** પૂછપરછ |  |
| **CSR** | પ્રમાણપત્ર માટેની **અરજી** (public key સાથે) |  |
| **HSM** | ખાનગી ચાવીનું **લોખંડી** સાધન |  |

- **CA = આપે, RA = ઓળખ ચકાસે, VA = માન્ય છે? કહે.**
- **CRL = યાદી (જૂની હોઈ શકે), OCSP = ઑનલાઇન પૂછો (તાજું).**
- સહી = **પોતાની Private**; તાળું = **સામાની Public**.
- **Digital signature ગુપ્તતા ન આપે** — સામાન્ય ફસામણી.
- CA + (n)Code + ગુજરાત = **GNFC**.

### 15. [OWASP Top 10 અને સિક્યોર કોડિંગ](/ta-cyber-security/owasp-secure-coding)

| # | નામ | સાદા શબ્દોમાં | બચાવ |
|---|---|---|---|
| **A01** | **Broken Access Control** | બીજાનું પરિણામ `?id=102` લખીને જોવું (**IDOR**); હવે **SSRF** પણ આમાં | સર્વર પર દરેક વખતે હક તપાસો |
| **A02** | **Security Misconfiguration** | default પાસવર્ડ, debug ચાલુ | Hardening |
| **A03** | **Software Supply Chain Failures** (નવું) | ખામીવાળી/ઝેરી library | SBOM, SCA, update |
| **A04** | **Cryptographic Failures** | HTTP, MD5, ખુલ્લો પાસવર્ડ | TLS, AES, Argon2 |
| **A05** | **Injection** | SQL injection, **XSS**, command | **Parameterised query**, output encoding |
| **A06** | **Insecure Design** | ડિઝાઇનમાં જ ખામી | Threat modelling |
| **A07** | **Authentication Failures** | નબળો login | MFA, lockout |
| **A08** | **Software or Data Integrity Failures** | સહી વગરનું update | Digital signature |
| **A09** | **Security Logging & Alerting Failures** | હુમલો થયો, કોઈને ખબર નહીં | Log + SIEM |
| **A10** | **Mishandling of Exceptional Conditions** (નવું) | ભૂલ આવે તો બધું ખૂલી જાય | **Fail closed**, સારું error handling |

- પહેલા 5: **"Access, Misconfig, Supply, Crypto, Injection" → "AMSCI"**.
- **SQLi = ડેટાબેઝ પર, XSS = બ્રાઉઝર પર, CSRF = તમારા login પર.**
- **S-AST = Static (કોડ), D-AST = Dynamic (ચાલતી એપ).**
- બચાવ ભેગા ગોખો: **SQLi → Prepared statement; XSS → Output encoding; CSRF → Token.**

### 16. [ડેટા સેન્ટરની સુરક્ષા, લોગિંગ અને ઓડિટ](/ta-cyber-security/data-centre-security)
- **1. Perimeter** = વાડ, ગાર્ડ, CCTV, bollard · **2. ઇમારત** = ઓળખકાર્ડ, મુલાકાતી રજિસ્ટર · **3. સર્વર રૂમ** = **Biometric + કાર્ડ, Mantrap** (બે દરવાજા, એક સમયે એક ખૂલે → tailgating રોકે) · **4. Rack** = તાળું, કૅમેરા · **5. સિસ્ટમ** = Hardening, patch, EDR · **6. ડેટા** = Encryption, backup
- **NOC = ચાલે છે?, SOC = સુરક્ષિત છે?**
- Syslog: **0 = આગ, 7 = ગપસપ (debug)**.
- **North–South = બહાર-અંદર, East–West = સર્વર-સર્વર.**
- **Type I = ફોટો, Type II = વીડિયો.**
