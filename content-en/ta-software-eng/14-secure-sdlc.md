---
title_en: Secure SDLC
---

## What is it?
- Usually security is checked **at the end** — like remembering the lock after the house is built. Fixing it then is costly.
- **SSDLC (Secure Software Development Life Cycle)** = **security in every phase** of the SDLC — from day one.
- **"Shift Left"** = move security work to the **left (earlier)** on the timeline. **"Security by Design"** = security in the design itself.
- **Threat** = what can go wrong · **Vulnerability** = an open window · **Risk** = probability × loss.

## Rules
### 1. Security by phase (learn the table)

| SDLC phase | Security work |
|---|---|
| **Requirement** | Security needs, laws (DPDP, IT Act), **Abuse case** (how can it be misused?) |
| **Design** | **Threat Modelling (STRIDE)**, Least privilege, secure architecture |
| **Coding** | **Secure coding** (OWASP), Code review, **SAST**, Secret scanning |
| **Build** | **SCA** (checking libraries), **SBOM** |
| **Testing** | **DAST, IAST**, Fuzzing, **VAPT** |
| **Deployment** | Hardening, Key management, WAF |
| **Maintenance** | Patch, Monitoring (SIEM), Incident response, **Bug bounty** |

### 2. Testing tools (asked most often)

| | **SAST** | **DAST** | **IAST** | **SCA** |
|---|---|---|---|---|
| Full name | Static Application Security Testing | Dynamic … | Interactive … | Software Composition Analysis |
| How | **Reads the code**, without running | Attacks the **running app** from outside | An agent inside, while running | Weaknesses in **other people's libraries** |
| Box | **White box** | **Black box** | Grey | — |
| When | **Early** (coding) | Late (test) | test | build |
| Tools | SonarQube, Checkmarx, Semgrep | **OWASP ZAP**, Burp Suite | Contrast | OWASP Dependency-Check, Snyk |
| Drawback | More false warnings (False positive) | Does not show the line of code | Slow | Only known weaknesses |

- **RASP** = the app itself stops attacks while running · **Fuzzing** = trying to break it with random input.

### 3. STRIDE — Threat Modelling (Microsoft)

| Letter | Threat | What breaks | Remedy |
|---|---|---|---|
| **S**poofing | Pretending to be someone else | Authentication | MFA |
| **T**ampering | Changing data | Integrity | Hash, Digital signature |
| **R**epudiation | "I did not do it" | Non-repudiation | Audit log |
| **I**nformation disclosure | Information leak | Confidentiality | Encryption |
| **D**enial of Service | Service stops | Availability | Rate limit |
| **E**levation of privilege | Gaining more rights | Authorization | Least privilege |

- **DREAD** = scoring a threat: Damage, Reproducibility, Exploitability, Affected users, Discoverability.

### 4. Principles of secure design
**Least Privilege** (only the rights needed) · **Defense in Depth** (one wall after another) · **Fail Securely** (on error, stay closed) · **Secure Defaults** · **Separation of Duties** · **Don't trust input** · **Economy of Mechanism** (simple) · **Open Design** (security does not rest on secrecy).

### 5. Standards and Frameworks
- **NIST SSDF** (SP 800-218): **PO** (Prepare the Organization), **PS** (Protect the Software), **PW** (Produce Well-secured software), **RV** (Respond to Vulnerabilities).
- **Microsoft SDL** · **OWASP SAMM** (measures maturity) · **BSIMM** · **OWASP ASVS** (a checklist for verification) · **OWASP Top 10**.
- **SBOM (Software Bill of Materials)** = a **list of all parts** used in the software — like the ingredients on a food packet. In India **CERT-In** has given SBOM guidelines (October 2024; v2.0 July 2025).

## Tricks
- **S-AST = looks at the Source (Static); D-AST = Doing — running (Dynamic).**
- **STRIDE** in order: "**false name, tampering, denial, leak, shutdown, higher rights**".
- "Security at the Design phase" → **Threat Modelling**.
- Caught early is cheap → **Shift Left**.

## Examples
**Example 1:** SQL Injection was found in the source code without running the app. → **SAST**

**Example 2:** A user says "I never made this transaction" and there is no proof. STRIDE? → **Repudiation** → remedy: Audit log, Digital signature

**Example 3:** Does your app have the Log4j weakness? How to know quickly? → **SBOM / SCA**

**Example 4:** On a server error, the admin page opens for everyone. Which principle is broken? → **Fail Securely**
