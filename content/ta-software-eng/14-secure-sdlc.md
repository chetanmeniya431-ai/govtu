---
title_gu: સુરક્ષિત SDLC (Secure SDLC — SSDLC)
title_en: Secure SDLC
section: ta-software-eng
order: 14
marks_weight: 4
---

## આ શું છે?
- સામાન્ય રીતે સુરક્ષાની તપાસ **છેલ્લે** થાય — ઘર બની ગયા પછી તાળું યાદ આવે. ત્યારે સુધારવું મોંઘું.
- **SSDLC (Secure Software Development Life Cycle)** = SDLC ના **દરેક તબક્કામાં સુરક્ષા** — પહેલા દિવસથી.
- **"Shift Left"** = સુરક્ષાનું કામ સમયરેખામાં **ડાબે (વહેલું)** ખસેડો. **"Security by Design"** = ડિઝાઇનમાં જ સુરક્ષા.
- **Threat (ખતરો)** = શું ખોટું થઈ શકે · **Vulnerability (નબળાઈ)** = ખુલ્લી બારી · **Risk (જોખમ)** = સંભાવના × નુકસાન.

## નિયમ
### 1. તબક્કા પ્રમાણે સુરક્ષા (કોષ્ટક ગોખો)

| SDLC તબક્કો | સુરક્ષાનું કામ |
|---|---|
| **Requirement** | સુરક્ષાની જરૂરિયાત, કાયદા (DPDP, IT Act), **Abuse case** (દુરુપયોગ કેવી રીતે?) |
| **Design** | **Threat Modelling (STRIDE)**, Least privilege, સુરક્ષિત architecture |
| **Coding** | **Secure coding** (OWASP), Code review, **SAST**, Secret scanning |
| **Build** | **SCA** (લાઇબ્રેરીની તપાસ), **SBOM** |
| **Testing** | **DAST, IAST**, Fuzzing, **VAPT** |
| **Deployment** | Hardening, Key management, WAF |
| **Maintenance** | Patch, Monitoring (SIEM), Incident response, **Bug bounty** |

### 2. તપાસનાં સાધન (સૌથી વધુ પૂછાય)

| | **SAST** | **DAST** | **IAST** | **SCA** |
|---|---|---|---|---|
| પૂરું નામ | Static Application Security Testing | Dynamic … | Interactive … | Software Composition Analysis |
| કેવી રીતે | **કોડ વાંચે**, ચલાવ્યા વગર | **ચાલતી એપ** પર બહારથી હુમલો | અંદર agent, ચાલતી વખતે | **બીજાની લાઇબ્રેરી**ની નબળાઈ |
| Box | **White box** | **Black box** | Grey | — |
| ક્યારે | **વહેલું** (coding) | મોડું (test) | test | build |
| સાધન | SonarQube, Checkmarx, Semgrep | **OWASP ZAP**, Burp Suite | Contrast | OWASP Dependency-Check, Snyk |
| ખામી | ખોટા ચેતવણી (False positive) વધુ | કોડની લાઇન ન બતાવે | ધીમું | ફક્ત જાણીતી ખામી |

- **RASP** = એપ પોતે ચાલતી વખતે હુમલો રોકે · **Fuzzing** = આડોઅવળો input આપી તોડવું.

### 3. STRIDE — Threat Modelling (Microsoft)

| અક્ષર | ખતરો | શું તૂટે | ઉપાય |
|---|---|---|---|
| **S**poofing | બીજાનું નામ ધારણ | Authentication | MFA |
| **T**ampering | ડેટા બદલવો | Integrity | Hash, Digital signature |
| **R**epudiation | "મેં નથી કર્યું" | Non-repudiation | Audit log |
| **I**nformation disclosure | માહિતી લીક | Confidentiality | Encryption |
| **D**enial of Service | સેવા બંધ | Availability | Rate limit |
| **E**levation of privilege | વધુ અધિકાર મેળવવા | Authorization | Least privilege |

- **DREAD** = ખતરાને ગુણ: Damage, Reproducibility, Exploitability, Affected users, Discoverability.

### 4. સુરક્ષિત ડિઝાઇનના સિદ્ધાંત
**Least Privilege** (જરૂર પૂરતો અધિકાર) · **Defense in Depth** (એક પછી એક દીવાલ) · **Fail Securely** (ભૂલ થાય તો બંધ) · **Secure Defaults** · **Separation of Duties** · **Don't trust input** · **Economy of Mechanism** (સાદું) · **Open Design** (સુરક્ષા ગુપ્તતા પર નહીં).

### 5. ધોરણ અને માળખાં (Frameworks)
- **NIST SSDF** (SP 800-218): **PO** (Prepare the Organization), **PS** (Protect the Software), **PW** (Produce Well-secured software), **RV** (Respond to Vulnerabilities).
- **Microsoft SDL** · **OWASP SAMM** (પરિપક્વતા માપે) · **BSIMM** · **OWASP ASVS** (ચકાસણીની યાદી) · **OWASP Top 10**.
- **SBOM (Software Bill of Materials)** = સોફ્ટવેરમાં વપરાયેલા **બધા ભાગની યાદી** — ખોરાકના પૅકેટની ingredients જેવી. ભારતમાં **CERT-In** એ SBOM માર્ગદર્શિકા આપી છે (ઑક્ટોબર 2024; v2.0 જુલાઈ 2025).

## ટ્રિક
- **S-AST = Source જુએ (Static); D-AST = Doing — ચાલતું (Dynamic).**
- **STRIDE** ક્રમમાં: "**નામ, છેડછાડ, ના પાડવી, લીક, બંધ, ઊંચો અધિકાર**".
- "Design તબક્કે સુરક્ષા" પૂછે → **Threat Modelling**.
- વહેલી પકડાય તો સસ્તી → **Shift Left**.

## ઉદાહરણ
**ઉદાહરણ 1:** એપ ચલાવ્યા વગર સોર્સ કોડમાં SQL Injection શોધ્યું. → **SAST**

**ઉદાહરણ 2:** વપરાશકર્તા કહે "મેં આ વ્યવહાર કર્યો જ નથી" અને પુરાવો નથી. STRIDE? → **Repudiation** → ઉપાય: Audit log, Digital signature

**ઉદાહરણ 3:** Log4j ની નબળાઈ તમારી એપમાં છે? ઝડપથી જાણવા? → **SBOM / SCA**

**ઉદાહરણ 4:** સર્વર ભૂલ થાય તો admin પેજ બધાને ખૂલી જાય. કયો સિદ્ધાંત તૂટ્યો? → **Fail Securely**
