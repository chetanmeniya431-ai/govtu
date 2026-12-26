---
title_gu: ઓળખ અને પ્રવેશ — IAM, MFA, Access Control
title_en: IAM/IDAM, Authentication, Authorization, MFA and Access Control
section: ta-cyber-security
order: 4
marks_weight: 5
---

## આ શું છે?
- **IAM / IDAM (Identity and Access Management)** = **કોણ** છે અને તેને **શું** કરવા દેવું — ઑફિસનું ઓળખકાર્ડ અને ચાવીઓનું આખું તંત્ર.
- **Authentication (પ્રમાણીકરણ)** = **"તમે કોણ?"** — ઓળખકાર્ડ બતાવો.
- **Authorization (અધિકાર)** = **"તમને શું કરવાની છૂટ?"** — કયા રૂમમાં જઈ શકો.
- **MFA (Multi-Factor)** = **બે કે વધુ જુદી જાતના** પુરાવા; **2FA** = બરાબર **બે** (ATM: કાર્ડ + PIN).

## નિયમ
### 1. ક્રમ
**Identification** (નામ કહો) → **Authentication** (સાબિત કરો) → **Authorization** (હક) → **Accounting / Auditing** (નોંધ).

### 2. પુરાવાના પ્રકાર (Factors)

| Factor | શું | ઉદાહરણ |
|---|---|---|
| **Something you KNOW** | જાણો | Password, PIN, પ્રશ્ન |
| **Something you HAVE** | પાસે છે | **OTP ફોન, ATM card, Security key**, DSC token |
| **Something you ARE** | શરીર | **આંગળી, ચહેરો, આંખ (Iris)** |
| Somewhere you ARE | જગ્યા | GPS, IP |
| Something you DO | વર્તન | ટાઇપ કરવાની રીત |

- ⚠ **Password + PIN = MFA નથી** (બંને "Know").
- **MFA ની મજબૂતી:** SMS OTP (નબળી — **SIM swap**) < App OTP (**TOTP** — Google Authenticator, દર 30 સેકન્ડ) < **FIDO2 / Passkey / Security key** (**phishing-resistant**, સૌથી મજબૂત).
- **MFA Fatigue** = વારંવાર "Approve?" મોકલી થકવવું → **Number matching** થી બચો.

### 3. Biometric ની ભૂલ
- **FAR** (False Acceptance) = **ખોટો** માણસ અંદર — ખતરનાક · **FRR** (False Rejection) = **સાચો** બહાર — હેરાનગતિ · **CER / EER** = બંને સરખા થાય તે બિંદુ — **ઓછું = સારું સાધન**.

### 4. Access Control ના મોડેલ (ખાસ)

| | કોણ નક્કી કરે | ઉદાહરણ |
|---|---|---|
| **DAC** (Discretionary) | **માલિક** પોતે | Windows/Linux ફાઇલની છૂટ |
| **MAC** (Mandatory) | **સિસ્ટમ, સ્તર** (Secret, Top Secret) | **સેના**, SELinux |
| **RBAC** (Role-Based) | **હોદ્દો / ભૂમિકા** | HR ને પગાર દેખાય |
| **ABAC** (Attribute-Based) | **ગુણ**: હોદ્દો + સમય + જગ્યા | "ઑફિસ સમયમાં, ઑફિસ IP થી" |
| **Rule-Based** | નિયમ | Firewall ACL |

- Bell–LaPadula = **ગુપ્તતા** ("ઉપરનું ન વાંચો, નીચે ન લખો") · Biba = **અખંડતા** (ઊલટું).

### 5. એક login, ઘણી એપ

| | કામ |
|---|---|
| **SSO** (Single Sign-On) | એક વાર login → બધી એપ (**Parichay, MeriPehchaan**) |
| **SAML** | XML, ઑફિસ-એપ વચ્ચે SSO |
| **OAuth 2.0** | **Authorization** — "આ એપને ફક્ત ફોટો જોવા દો" (token) |
| **OpenID Connect** | OAuth ઉપર **Authentication** ("Google થી login") |
| **LDAP / Active Directory** | વપરાશકર્તાની યાદી |
| **Kerberos** | Ticket, port 88, KDC |
| **RADIUS / TACACS+** | નેટવર્કના login (RADIUS UDP; TACACS+ TCP, આખું એન્ક્રિપ્ટેડ) |

### 6. IAM નું જીવનચક્ર અને PAM
- **Joiner → Mover → Leaver:** જોડાય ત્યારે ખાતું, બદલી થાય ત્યારે હક બદલો, જાય તે **જ દિવસે** બંધ. **Privilege creep** = જૂના હક રહી જવા → દર 3–6 મહિને **Access review**.
- **PAM (Privileged Access Management)** = admin ખાતાંની ખાસ સુરક્ષા: **Just-in-Time** (જરૂર પૂરતો સમય), vault, session recording.

## ટ્રિક
- **AuthN = Name (કોણ?), AuthZ = authoriZed (શું?).** ક્રમ N પહેલાં Z.
- **D-AC = Dhani (માલિક), M-AC = Military, R-BAC = Role (હોદ્દો), A-BAC = All ગુણ.**
- **FAR = Far (બહારનો) અંદર આવ્યો** → વધુ ખતરનાક.
- "Google થી login" → OpenID Connect; "એપને ફોટાની છૂટ" → OAuth.

## ઉદાહરણ
**ઉદાહરણ 1:** ATM માં કાર્ડ + PIN. કેટલા factor? → **2** (Have + Know) → **2FA**

**ઉદાહરણ 2:** પાસવર્ડ + "માતાનું નામ?". MFA? → **ના** (બંને Know)

**ઉદાહરણ 3:** login થઈ ગયું, પણ "Access denied" (403). શું નિષ્ફળ? → **Authorization**

**ઉદાહરણ 4:** 500 માંથી 470 કર્મચારીએ MFA ચાલુ કર્યું. કવરેજ? → **94%**

**ઉદાહરણ 5:** બદલી થયેલા કર્મચારી પાસે જૂના વિભાગના પણ હક. → **Privilege creep** (Least privilege તૂટ્યો)
