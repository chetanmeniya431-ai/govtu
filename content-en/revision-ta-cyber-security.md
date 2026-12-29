---
title_en: Cyber Security — Last-minute Revision
---

The main points and tricks of every chapter on one page. If you cannot recall something, press the chapter title and read the full page.

### 1. [Cyber Security Fundamentals (CIA Triad)](/ta-cyber-security/security-fundamentals)

|  | Meaning | Attack that breaks it | Protection |
|---|---|---|---|
| **C** Confidentiality | Only the entitled **see** | Data leak, sniffing | **Encryption**, access control, MFA |
| **I** Integrity | Data is **not changed** | Tampering, MITM | **Hash**, digital signature |
| **A** Availability | **Available** in time | **DDoS**, ransomware, power cut | **Backup**, RAID, HA, DR |

- **CIA = "hide – do not change – keep running".**
- "Changed" → **I**; "was seen" → **C**; "site is down" → **A**.
- **Threat = thief, Vulnerability = open window, Risk = chance of theft.**
- **Insurance = Transfer** — an important question.

### 2. [Cyber Attacks (Malware, Phishing, DDoS, Password)](/ta-cyber-security/cyber-attacks)
- **Virus** = **sticks to another file**; spreads when a person opens it · **Worm** = spreads in the network **by itself**, needs no file (the spread of WannaCry) · **Trojan** = **dressed as a good program**; does not spread by itself · **Ransomware** = **encrypts** files and asks for **ransom** (WannaCry 2017, LockBit) · **Spyware** = secret **spying** · **Keylogger** = records everything **typed** · **Adware** = advertisements · **Rootkit** = **hides deep** in the OS, admin rights · **Backdoor** = a secret back door · **Logic bomb** = goes off on a **certain date/condition** · **Fileless** = no file on disk, in RAM · **Cryptojacking** = earns crypto with your CPU
- **Virus = needs a Host, Worm = by itself, Trojan = disguise.**
- **Smi = SMS, Vi = Voice, Qui = QR, Whale = a big fish.**
- **Spraying: 1 password × many accounts; Brute: 1 account × many passwords.**
- **Pharming = Phishing + DNS** — even without clicking a link.
- The extra **D of DDoS = Distributed (many machines)**.

### 3. [Encryption and Hashing](/ta-cyber-security/encryption-hashing)
- **DES** = 64-bit block, **56-bit** key — **broken** · **3DES** = DES three times — now withdrawn · **AES** (Rijndael, 2001) = **128-bit block**; keys **128 / 192 / 256**; rounds **10 / 12 / 14** — **today's standard** · **RSA** (1977 — Rivest, Shamir, Adleman) = hard to find **factors of a large number**; 2048+ bits · **ECC** = **small key**, equal security (256-bit ≈ RSA 3072) — mobiles · **Diffie–Hellman** = **to agree on a key** (key exchange), not encryption
- **S = Single (Symmetric, one key), A = A Pair (Asymmetric, two).**
- **"Receiver's Public = lock; my Private = signature".**
- Lengths: **MD5 128, SHA-1 160, SHA-256 → 256.**
- AES rounds: **128→10, 192→12, 256→14** (+2 each time).
- "**Exchanging keys**" → Diffie–Hellman. "**Storing passwords**" → Hash + Salt.

### 4. [Identity and Access — IAM, MFA, Access Control](/ta-cyber-security/iam-mfa-access)

|  | Who decides | Example |
|---|---|---|
| **DAC** (Discretionary) | The **owner** | Permission of a Windows/Linux file |
| **MAC** (Mandatory) | **System, levels** (Secret, Top Secret) | **Army**, SELinux |
| **RBAC** (Role-Based) | **Post / role** | HR sees salaries |
| **ABAC** (Attribute-Based) | **Attributes**: post + time + place | "In office hours, from the office IP" |
| **Rule-Based** | Rules | Firewall ACL |

- **AuthN = Name (who?), AuthZ = authoriZed (what?).** In order N comes before Z.
- **D-AC = Decided by the owner, M-AC = Military, R-BAC = Role, A-BAC = All attributes.**
- **FAR = one from Far (an outsider) came in** → more dangerous.
- "Login with Google" → OpenID Connect; "permission for photos to an app" → OAuth.

### 5. [Firewall, IDS/IPS, VPN and Endpoint Security](/ta-cyber-security/firewall-ids-endpoint)

| Type | What it looks at | OSI |
|---|---|---|
| **Packet filtering** (Stateless) | IP, port — each packet separately | 3–4 |
| **Stateful inspection** | **Remembers running connections** | 3–4 |
| **Proxy / Application gateway** | Sits in between and looks at the content | 7 |
| **NGFW** (Next-Gen) | Stateful + **knows apps + IPS + TLS check** | 3–7 |
| **WAF** | **Web only** — SQL injection, XSS | 7 |
| **Host-based** | On one machine (Windows Defender Firewall) |  |
| **Cloud / FWaaS** | In the cloud (Security Group) |  |

- **IDS = D for Detect; IPS = P for Prevent.**
- **WAF = only Web; NGFW = everything.**
- **False Negative = the thief came, the alarm did not ring** → the worst.
- **EDR = "one device", XDR = "eXtended — all".**
- The last line of a firewall is always **Deny all**.

### 6. [Wi-Fi Security and Zero Trust](/ta-cyber-security/wifi-zero-trust)

|  | Year | Encryption | Status |
|---|---|---|---|
| **WEP** | 1999 | **RC4**, 24-bit IV | **Breaks in minutes** |
| **WPA** | 2003 | RC4 + **TKIP** | Temporary, old |
| **WPA2** | 2004 | **AES-CCMP** (802.11i) | Works; **KRACK** (2017) weakness |
| **WPA3** | **2018** | **SAE** (Dragonfly), Enterprise 192-bit | **Safest** |

- **Remember W-E-P = "Weak Encryption Protocol"** (real name Wired Equivalent Privacy).
- **WPA2 = AES, WPA3 = SAE** (the same letters, mixed!).
- Zero Trust = **"identity card at every room"**; 3 principles **V-L-A** (Verify, Least, Assume).
- PEP = the **P**oint of entry (door); PE = brain.

### 7. [SOC, SIEM and Incident Response](/ta-cyber-security/soc-siem-incident)
- **Event** = anything that happened (login) · **Alert** = suspicious → warning · **Incident** = **real** harm/danger to CIA · **Breach** = data **went out**
- **PICERL: "prepare, identify, contain, eradicate, recover, learn".**
- **Containment = stop the fire from spreading; Eradication = remove the root of the fire** (the biggest trap).
- **SIEM = eyes, SOAR = hands.**
- "**Joins events and finds the meaning (Correlation)**" → SIEM.

### 8. [VAPT, Digital Forensics and Ethical Hacking](/ta-cyber-security/vapt-forensics-hacking)

|  | **VA** | **Penetration Testing** |
|---|---|---|
| Question | "**What** is weak?" | "**How deep** can one enter?" |
| Method | **Automatic** scan | **By hand**, exploit |
| Wide/deep | **Wide** | **Deep** |
| How often | Monthly / quarterly | 1–2 times a year |
| False positive | More | Fewer |
| Tools | **Nessus, OpenVAS, Qualys** | **Metasploit, Burp Suite, Nmap**, Kali Linux |

- **Black box** = knows **nothing** (like an outside attacker) · **White box** = knows **everything** (code, map) · **Grey box** = a little (ordinary login)
- **VA = "list", PT = "enter".** Black box = **blindfolded**.
- **White hat = permission** — the difference is not intention, it is **permission**.
- **RAM first, disk later** (Volatility).
- **Chain of Custody = signing a register** — who took it, who gave it.
- CVSS: Medium, High, Critical start from **4-7-9**.

### 9. [India's Cyber Security Agencies](/ta-cyber-security/cyber-agencies)

| Body | Full name | Under whom | When | Work |
|---|---|---|---|---|
| **CERT-In** | Indian **Computer Emergency Response Team** | **MeitY** | 2004; IT Act **section 70B** | The country's **nodal** body — incidents, warnings, audit |
| **NIC-CERT** | NIC's own CERT | **NIC** (MeitY) | 2017 | Security of **NICNET / government** systems |
| **NCCC** | National Cyber **Coordination** Centre | Run by **CERT-In** | Phase-I 2017 | The country's cyber picture from traffic **metadata** (Situational awareness) |
| **NCIIPC** | National **Critical Information Infrastructure Protection** Centre | **NTRO** (PMO) | **16 Jan 2014**; IT Act **section 70A** | **Critical** infrastructure systems |
| **CSK** | **Cyber Swachhta Kendra** (Botnet Cleaning and Malware Analysis Centre) | **CERT-In** | **21 Feb 2017** | **Cleans botnets/malware**, free tools |
| **I4C** | Indian **Cyber Crime Coordination** Centre | **Ministry of Home Affairs (MHA)** | Scheme 2018, opened 10 Jan 2020 | **Cyber crime**, coordination between police |
| **Cyber Surakshit Bharat** | Programme | **MeitY + NeGD** + industry | **19 Jan 2018** | **Training of CISOs and IT officers** of government (PPP) |

- **70A = NCIIPC, 70B = CERT-In** → "A for **A**ll-important systems (CII), B for **B**reach (incident)".
- **CERT-In = incident (MeitY); I4C = crime (MHA); NCIIPC = lifeline (NTRO/PMO).**
- **1930** = the first call if money is lost. (112 = police, 181 = women.)
- **CSK = cleaning** (Swachhta) → botnet, malware.

### 10. [IT Act, 2000](/ta-cyber-security/it-act)

| Section | Offence | Punishment (at most) |
|---|---|---|
| **65** | Tampering with source code | 3 years / ₹2 lakh / both |
| **66** | Computer related offences (acts of 43 done **dishonestly**) | **3 years / ₹5 lakh** / both |
| **66A** | "Offensive message" | **Struck down** — Shreya Singhal case, **24 March 2015**; **removed** from the Act in 2023 |
| **66B** | Keeping a stolen device | 3 years / ₹1 lakh / both |
| **66C** | **Identity theft** — password, signature | 3 years + ₹1 lakh |
| **66D** | **Cheating in another's name** (Personation) | 3 years + ₹1 lakh |
| **66E** | **Breach of privacy** (private photo) | 3 years / ₹2 lakh / both |
| **66F** | **Cyber terrorism** | **Life imprisonment** |
| **67** | Obscene material | First time 3 years + ₹5 lakh; again 5 years + ₹10 lakh |
| **67A** | Sexually explicit material | 5 years + ₹10 lakh; again 7 years |
| **67B** | Such material about **children** | 5 years + ₹10 lakh; again 7 years |
| **69** | Not obeying a government interception / decryption order | **7 years** + fine |
| **69A** | Order to **block** a website/app | 7 years + fine |
| **70** | Entering a **Protected System** | **10 years** + fine |

- **43** = entry without permission, copying data, virus, damage → **compensation** · **43A** = a company **did not protect** sensitive data → **compensation** (ends from **May 2027** — the DPDP Act takes its place) · **46** = **Adjudicating Officer** (the state's IT Secretary) — claims up to ₹5 crore · **48** = appeal → **TDSAT** (since 2017)
- Family of 66: B = **B**elongs to another (stolen device), C = **C**opying an identity, D = **D**isguise, E = **E**ye (private photo), **F = Fear (terror)**.
- **43 = mistake/damage → compensation; 66 = dishonesty → jail.** The act is the same, the **intention** differs.
- Punishment: **66F life > 70 → 10 years > 69, 69A → 7 years > 66 → 3 years.**
- **66A = struck down** — in almost every exam.

### 11. [DPDP Act, 2023 (Personal Data Protection)](/ta-cyber-security/dpdp-act)
- **13 November 2025** = rules on forming the Board · **13 November 2026** = registration of **Consent Managers** · **13 May 2027** = **everything else** — notice, rights, breach, penalties
- **Principal = owner (you), Fiduciary = trustee (keeper), Processor = worker.**
- Penalties: **"250 – 200 – 200 – 150 – 50 crore – 10 thousand"**.
- In force: **"13" three times** — 13 Nov 2025, 13 Nov 2026, 13 May 2027.
- **DPB → TDSAT → High Court/Supreme Court**.

### 12. [National Cyber Security Policy and Frameworks](/ta-cyber-security/policies-frameworks)

| Function | Meaning | Example |
|---|---|---|
| **GOVERN** (new) | Policy, responsibility | CISO |
| **IDENTIFY** | What is to be protected | List of equipment |
| **PROTECT** | Protection | MFA, training |
| **DETECT** | Finding | SIEM |
| **RESPOND** | Response | IR |
| **RECOVER** | Standing again | Backup |

- **ISO/IEC 27001:2022** = **ISMS** — gives a **certificate**; Annex A: **93 controls**, 4 groups (organisation 37, people 8, physical 14, technical 34) · **27002** = how to do the controls — guidance · **27005** = Risk management · **27017 / 27018** = Cloud / personal data in the cloud · **27701** = **Privacy** · **22301** = Business Continuity · **20000** = IT Service Management
- NIST CSF: **"G-I-P-D-R-R" → "Good Indian Police Detect, Respond, Recover"**. New = **Govern**.
- **27001 = certificate, 27002 = method.**
- ISO 27001:2022 = **93** controls (in 2013 there were **114**).
- **Cards → PCI; ISMS → 27001; OT → 62443.**

### 13. [Good Habits and Awareness in Cyber Security](/ta-cyber-security/best-practices)

|  | Asks | How |
|---|---|---|
| **SPF** | "Is this **server** allowed to send?" | **List of valid IPs** in DNS |
| **DKIM** | "Was it **changed** on the way?" | **Digital signature** (public key in DNS) |
| **DMARC** | "Both fail → **what to do?**" | Policy: **none / quarantine / reject** + report |

- **SPF = which Server, DKIM = Digital signature, DMARC = Decision (what to do).**
- **Long = strong:** 12 of only small letters → 26¹² ≈ 9.5 × 10¹⁶; 8 with all signs → 94⁸ ≈ 6.1 × 10¹⁵. **The long one is 15 times stronger!**
- The lock 🔒 = **the way is safe**, not that **the other side is genuine**.

### 14. [PKI Architecture and Digital Certificates](/ta-cyber-security/pki-certificates)

| Part | What it does | In a passport |
|---|---|---|
| **CA** (Certificate Authority) | **Gives and signs** certificates | Passport office |
| **RA** (Registration Authority) | **Checks the identity** of the applicant | Police verification |
| **VA** (Validation Authority) | Tells **is it valid** now? |  |
| **Repository** | Store of certificates |  |
| **CRL** (Certificate Revocation List) | **List of cancelled ones** (from time to time) | List of stolen passports |
| **OCSP** | Asks **at once** about one certificate |  |
| **CSR** | **Application** for a certificate (with the public key) |  |
| **HSM** | A **strong** device for private keys |  |

- **CA = gives, RA = checks identity, VA = tells if it is valid.**
- **CRL = list (may be old), OCSP = ask online (fresh).**
- Signature = **your own Private**; lock = **the other's Public**.
- **A digital signature does not give secrecy** — a common trap.
- CA + (n)Code + Gujarat = **GNFC**.

### 15. [OWASP Top 10 and Secure Coding](/ta-cyber-security/owasp-secure-coding)

| # | Name | In simple words | Protection |
|---|---|---|---|
| **A01** | **Broken Access Control** | Seeing another's result by writing `?id=102` (**IDOR**); now includes **SSRF** | Check rights on the server every time |
| **A02** | **Security Misconfiguration** | default password, debug on | Hardening |
| **A03** | **Software Supply Chain Failures** (new) | Faulty/poisoned library | SBOM, SCA, update |
| **A04** | **Cryptographic Failures** | HTTP, MD5, open password | TLS, AES, Argon2 |
| **A05** | **Injection** | SQL injection, **XSS**, command | **Parameterised query**, output encoding |
| **A06** | **Insecure Design** | The fault is in the design | Threat modelling |
| **A07** | **Authentication Failures** | Weak login | MFA, lockout |
| **A08** | **Software or Data Integrity Failures** | Unsigned update | Digital signature |
| **A09** | **Security Logging & Alerting Failures** | Attacked, and nobody knew | Log + SIEM |
| **A10** | **Mishandling of Exceptional Conditions** (new) | On an error everything opens | **Fail closed**, good error handling |

- First 5: **"Access, Misconfig, Supply, Crypto, Injection" → "AMSCI"**.
- **SQLi = on the database, XSS = on the browser, CSRF = on your login.**
- **S-AST = Static (code), D-AST = Dynamic (running app).**
- Learn the remedies together: **SQLi → Prepared statement; XSS → Output encoding; CSRF → Token.**

### 16. [Data Centre Security, Logging and Audit](/ta-cyber-security/data-centre-security)
- **1. Perimeter** = fence, guard, CCTV, bollard · **2. Building** = identity card, visitors' register · **3. Server room** = **Biometric + card, Mantrap** (two doors, one opens at a time → stops tailgating) · **4. Rack** = lock, camera · **5. System** = Hardening, patch, EDR · **6. Data** = Encryption, backup
- **NOC = is it running?, SOC = is it safe?**
- Syslog: **0 = fire, 7 = chatter (debug)**.
- **North–South = outside-inside, East–West = server-server.**
- **Type I = photo, Type II = video.**
