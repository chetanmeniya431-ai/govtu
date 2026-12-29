---
title_en: IAM/IDAM, Authentication, Authorization, MFA and Access Control
---

## What is it?
- **IAM / IDAM (Identity and Access Management)** = **who** a person is and **what** they may do — the whole system of an office's ID cards and keys.
- **Authentication** = **"Who are you?"** — show the ID card.
- **Authorization** = **"What are you allowed to do?"** — which rooms you may enter.
- **MFA (Multi-Factor)** = proofs of **two or more different kinds**; **2FA** = exactly **two** (ATM: card + PIN).

## Rules
### 1. Order
**Identification** (say the name) → **Authentication** (prove it) → **Authorization** (rights) → **Accounting / Auditing** (record).

### 2. Kinds of proof (Factors)

| Factor | What | Example |
|---|---|---|
| **Something you KNOW** | You know | Password, PIN, question |
| **Something you HAVE** | It is with you | **OTP phone, ATM card, Security key**, DSC token |
| **Something you ARE** | Body | **Finger, face, eye (Iris)** |
| Somewhere you ARE | Place | GPS, IP |
| Something you DO | Behaviour | Way of typing |

- ⚠ **Password + PIN is not MFA** (both are "Know").
- **Strength of MFA:** SMS OTP (weak — **SIM swap**) < App OTP (**TOTP** — Google Authenticator, every 30 seconds) < **FIDO2 / Passkey / Security key** (**phishing-resistant**, strongest).
- **MFA Fatigue** = tiring you by sending "Approve?" again and again → protect with **Number matching**.

### 3. Biometric errors
- **FAR** (False Acceptance) = the **wrong** person gets in — dangerous · **FRR** (False Rejection) = the **right** person is kept out — a nuisance · **CER / EER** = the point where both are equal — **lower = better device**.

### 4. Models of Access Control (important)

| | Who decides | Example |
|---|---|---|
| **DAC** (Discretionary) | The **owner** | Windows/Linux file permissions |
| **MAC** (Mandatory) | **System, levels** (Secret, Top Secret) | **Army**, SELinux |
| **RBAC** (Role-Based) | **Post / role** | HR can see salaries |
| **ABAC** (Attribute-Based) | **Attributes**: post + time + place | "In office time, from the office IP" |
| **Rule-Based** | Rules | Firewall ACL |

- Bell–LaPadula = **secrecy** ("don't read up, don't write down") · Biba = **integrity** (the reverse).

### 5. One login, many apps

| | What it does |
|---|---|
| **SSO** (Single Sign-On) | Login once → all apps (**Parichay, MeriPehchaan**) |
| **SAML** | XML, SSO between office apps |
| **OAuth 2.0** | **Authorization** — "let this app only see photos" (token) |
| **OpenID Connect** | **Authentication** on top of OAuth ("Login with Google") |
| **LDAP / Active Directory** | List of users |
| **Kerberos** | Ticket, port 88, KDC |
| **RADIUS / TACACS+** | Network logins (RADIUS UDP; TACACS+ TCP, fully encrypted) |

### 6. Life cycle of IAM, and PAM
- **Joiner → Mover → Leaver:** account on joining, change rights on transfer, close it on the **same day** they leave. **Privilege creep** = old rights remain → **Access review** every 3–6 months.
- **PAM (Privileged Access Management)** = special protection of admin accounts: **Just-in-Time** (only for the time needed), vault, session recording.

## Tricks
- **AuthN = Name (who?), AuthZ = authoriZed (what?).** In order, N before Z.
- **D-AC = Decided by the owner, M-AC = Military, R-BAC = Role, A-BAC = All attributes.**
- **FAR = someone from Far (an outsider) came in** → more dangerous.
- "Login with Google" → OpenID Connect; "permission of photos to an app" → OAuth.

## Examples
**Example 1:** Card + PIN at an ATM. How many factors? → **2** (Have + Know) → **2FA**

**Example 2:** Password + "mother's name?". MFA? → **No** (both Know)

**Example 3:** Login worked, but "Access denied" (403). What failed? → **Authorization**

**Example 4:** 470 of 500 employees turned on MFA. Coverage? → **94%**

**Example 5:** A transferred employee still has the rights of the old department. → **Privilege creep** (Least privilege is broken)
