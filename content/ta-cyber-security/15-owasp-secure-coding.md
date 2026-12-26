---
title_gu: OWASP Top 10 અને સિક્યોર કોડિંગ
title_en: OWASP Top 10 (2025) and Secure Coding Practices
section: ta-cyber-security
order: 15
marks_weight: 6
---

## આ શું છે?
- **OWASP** (Open Worldwide Application Security Project) = વેબ એપની સુરક્ષા માટેની **બિન-નફાકારક** સંસ્થા (2001). તેની **Top 10** = સૌથી ગંભીર 10 વેબ જોખમની યાદી — "સૌથી વધુ થતી 10 બીમારી" જેવી.
- નવી આવૃત્તિ **OWASP Top 10:2025** (પહેલાંની 2021).
- **Secure Coding (સિક્યોર કોડિંગ)** = શરૂઆતથી જ ખામી ન રહે એવો કોડ — મકાન બાંધતી વખતે જ આગ-સુરક્ષા.

## નિયમ
### 1. OWASP Top 10 : 2025 (ગોખો)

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

- **2021 થી ફેર:** Injection **3 → 5**; Misconfiguration **5 → 2**; SSRF અલગ મટી A01 માં; **2 નવાં** (A03 નું મોટું રૂપ, A10).
- બીજી યાદીઓ: OWASP **API Top 10** (2023), **Mobile Top 10** (2024), **LLM Top 10** (Prompt Injection #1).

### 2. ત્રણ મુખ્ય હુમલા અને કોડ

**(1) SQL Injection** — વપરાશકર્તાનું લખાણ **આદેશ** બની જાય.
```php
// ખોટું — લખાણ સીધું જોડ્યું
$sql = "SELECT * FROM users WHERE name = '$name'";

// સાચું — Prepared statement (parameterised)
$st = $pdo->prepare("SELECT * FROM users WHERE name = ?");
$st->execute([$name]);
```

**(2) XSS (Cross-Site Scripting)** — પાનામાં બીજાનો **JavaScript** ચાલે. **Stored** (ડેટાબેઝમાં), **Reflected** (લિંકમાં), **DOM-based**.
```php
echo $comment;  // ખોટું
echo htmlspecialchars($comment, ENT_QUOTES, 'UTF-8'); // સાચું: <  →  &lt;
```

**(3) CSRF** — તમે login છો ત્યારે બીજી સાઇટ **તમારા નામે** વિનંતી મોકલે. બચાવ: **CSRF token** (Laravel `@csrf`), `SameSite` cookie.

### 3. Secure Coding Practices

| પદ્ધતિ | કેવી રીતે |
|---|---|
| **Input Validation** | **સર્વર પર** ચકાસો (ફક્ત બ્રાઉઝર પર નહીં); **Allowlist** (શું ચાલે) > Blocklist |
| **Output Encoding** | બતાવતાં પહેલાં escape |
| **Parameterised Query / ORM** | SQL જોડો નહીં |
| **Authentication & Session** | random session ID, login પછી **નવો ID**, `HttpOnly`, `Secure` cookie |
| **Least Privilege** | ડેટાબેઝ user ને ફક્ત જરૂરી હક |
| **Error Handling** | વપરાશકર્તાને સાદો સંદેશ, વિગત **log માં** (stack trace નહીં) |
| **Secrets** | કોડમાં પાસવર્ડ **નહીં** → `.env` / Vault |
| **Cryptography** | પોતે ન બનાવો; જાણીતી library |
| **File Upload** | પ્રકાર, કદ તપાસો; નામ બદલો; web root ની બહાર |
| **Dependencies** | update, `composer audit`, `npm audit` |
| **Logging** | login, ભૂલ, હકભંગ; પાસવર્ડ **log ન કરો** |
| **Security Headers** | **CSP, HSTS, X-Content-Type-Options, X-Frame-Options** (Clickjacking) |

### 4. ચકાસણી અને Secure SDLC

| | ક્યારે | શું |
|---|---|---|
| **SAST** | કોડ લખતાં | **કોડ વાંચે** (White box) — SonarQube, Semgrep |
| **DAST** | એપ **ચાલુ** હોય ત્યારે | બહારથી હુમલો (Black box) — **OWASP ZAP**, Burp |
| **SCA** | build | library ની CVE |
| **IAST** | ચાલતી એપ **અંદરથી** | |

- **Shift Left** = સુરક્ષા **વહેલી** (જેટલી મોડી, તેટલી મોંઘી). **DevSecOps** = Dev + Sec + Ops.
- **Threat modelling — STRIDE:** **S**poofing, **T**ampering, **R**epudiation, **I**nformation disclosure, **D**enial of Service, **E**levation of privilege.

## ટ્રિક
- પહેલા 5: **"Access, Misconfig, Supply, Crypto, Injection" → "AMSCI"**.
- **SQLi = ડેટાબેઝ પર, XSS = બ્રાઉઝર પર, CSRF = તમારા login પર.**
- **S-AST = Static (કોડ), D-AST = Dynamic (ચાલતી એપ).**
- બચાવ ભેગા ગોખો: **SQLi → Prepared statement; XSS → Output encoding; CSRF → Token.**

## ઉદાહરણ
**ઉદાહરણ 1:** URL માં `id=101` ને 102 કરતાં બીજાનું marksheet ખૂલ્યું. → **A01 Broken Access Control (IDOR)**

**ઉદાહરણ 2:** ભૂલના પાના પર ડેટાબેઝનો આખો stack trace દેખાય. → **A02 Misconfiguration / ખરાબ error handling**

**ઉદાહરણ 3:** ટિપ્પણીમાં `<script>` લખ્યું ને બધાના બ્રાઉઝરમાં ચાલ્યું. → **Stored XSS** → Injection (A05)

**ઉદાહરણ 4:** npm package માં કોઈએ ઝેરી કોડ મૂક્યો. → **A03 Software Supply Chain Failures**
