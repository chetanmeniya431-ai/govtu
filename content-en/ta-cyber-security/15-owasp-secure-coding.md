---
title_en: OWASP Top 10 (2025) and Secure Coding Practices
---

## What is it?
- **OWASP** (Open Worldwide Application Security Project) = a **non-profit** body for web app security (2001). Its **Top 10** = a list of the 10 most serious web risks — like "the 10 most common diseases".
- The new edition is **OWASP Top 10:2025** (the earlier one 2021).
- **Secure Coding** = writing code so that no flaw is left from the start — fire safety while the house is being built.

## Rules
### 1. OWASP Top 10 : 2025 (learn by heart)

| # | Name | In simple words | Protection |
|---|---|---|---|
| **A01** | **Broken Access Control** | Seeing another's result by typing `?id=102` (**IDOR**); now **SSRF** is here too | Check rights on the server every time |
| **A02** | **Security Misconfiguration** | Default password, debug on | Hardening |
| **A03** | **Software Supply Chain Failures** (new) | A library with flaws/poison | SBOM, SCA, update |
| **A04** | **Cryptographic Failures** | HTTP, MD5, open password | TLS, AES, Argon2 |
| **A05** | **Injection** | SQL injection, **XSS**, command | **Parameterised query**, output encoding |
| **A06** | **Insecure Design** | The flaw is in the design itself | Threat modelling |
| **A07** | **Authentication Failures** | Weak login | MFA, lockout |
| **A08** | **Software or Data Integrity Failures** | An update without a signature | Digital signature |
| **A09** | **Security Logging & Alerting Failures** | An attack happened, nobody knew | Log + SIEM |
| **A10** | **Mishandling of Exceptional Conditions** (new) | On an error everything opens up | **Fail closed**, good error handling |

- **Changes since 2021:** Injection **3 → 5**; Misconfiguration **5 → 2**; SSRF is no longer separate, it is in A01; **2 new** (A03 in a bigger form, A10).
- Other lists: OWASP **API Top 10** (2023), **Mobile Top 10** (2024), **LLM Top 10** (Prompt Injection #1).

### 2. Three main attacks and code

**(1) SQL Injection** — the user's text becomes a **command**.
```php
// Wrong — text joined directly
$sql = "SELECT * FROM users WHERE name = '$name'";

// Right — Prepared statement (parameterised)
$st = $pdo->prepare("SELECT * FROM users WHERE name = ?");
$st->execute([$name]);
```

**(2) XSS (Cross-Site Scripting)** — someone else's **JavaScript** runs in the page. **Stored** (in the database), **Reflected** (in a link), **DOM-based**.
```php
echo $comment;  // wrong
echo htmlspecialchars($comment, ENT_QUOTES, 'UTF-8'); // right: <  →  &lt;
```

**(3) CSRF** — while you are logged in, another site sends a request **in your name**. Protection: **CSRF token** (Laravel `@csrf`), `SameSite` cookie.

### 3. Secure Coding Practices

| Practice | How |
|---|---|
| **Input Validation** | Check **on the server** (not only in the browser); **Allowlist** (what is allowed) > Blocklist |
| **Output Encoding** | Escape before showing |
| **Parameterised Query / ORM** | Do not join SQL |
| **Authentication & Session** | random session ID, a **new ID** after login, `HttpOnly`, `Secure` cookie |
| **Least Privilege** | Only the needed rights to the database user |
| **Error Handling** | A simple message to the user, details **in the log** (no stack trace) |
| **Secrets** | **No** passwords in code → `.env` / Vault |
| **Cryptography** | Do not make your own; use a known library |
| **File Upload** | Check type, size; change the name; outside the web root |
| **Dependencies** | update, `composer audit`, `npm audit` |
| **Logging** | logins, errors, violations; **do not log** passwords |
| **Security Headers** | **CSP, HSTS, X-Content-Type-Options, X-Frame-Options** (Clickjacking) |

### 4. Testing and Secure SDLC

| | When | What |
|---|---|---|
| **SAST** | While writing code | **Reads the code** (White box) — SonarQube, Semgrep |
| **DAST** | When the app is **running** | Attack from outside (Black box) — **OWASP ZAP**, Burp |
| **SCA** | build | CVEs of libraries |
| **IAST** | From **inside** a running app | |

- **Shift Left** = security **early** (the later, the costlier). **DevSecOps** = Dev + Sec + Ops.
- **Threat modelling — STRIDE:** **S**poofing, **T**ampering, **R**epudiation, **I**nformation disclosure, **D**enial of Service, **E**levation of privilege.

## Tricks
- First 5: **"Access, Misconfig, Supply, Crypto, Injection" → "AMSCI"**.
- **SQLi = on the database, XSS = on the browser, CSRF = on your login.**
- **S-AST = Static (code), D-AST = Dynamic (running app).**
- Learn the protections together: **SQLi → Prepared statement; XSS → Output encoding; CSRF → Token.**

## Examples
**Example 1:** Changing `id=101` to 102 in the URL opened another person's marksheet. → **A01 Broken Access Control (IDOR)**

**Example 2:** The error page shows the database's whole stack trace. → **A02 Misconfiguration / bad error handling**

**Example 3:** `<script>` was written in a comment and ran in everyone's browser. → **Stored XSS** → Injection (A05)

**Example 4:** Someone put poisonous code in an npm package. → **A03 Software Supply Chain Failures**
