---
title_gu: સાયબર સુરક્ષાની સારી ટેવો અને જાગૃતિ
title_en: "Best Practices: Passwords, Email, Remote Access, Mobile, Hygiene, KPI"
section: ta-cyber-security
order: 13
marks_weight: 6
---

## આ શું છે?
- **Cyber Hygiene (સાયબર હાઇજીન)** = રોજની **સફાઈની ટેવ** — જમતાં પહેલાં હાથ ધોવા જેવી: update, મજબૂત પાસવર્ડ, backup, શંકાસ્પદ લિંક નહીં.
- મોટા ભાગના હુમલા **માણસની ભૂલ**થી સફળ થાય — તેથી તાલીમ ફાયરવોલ જેટલી જ મહત્વની.
- **KPI (Key Performance Indicator)** = સુરક્ષા **કેવી ચાલે છે તેનો આંકડો**.

## નિયમ
### 1. Password Management

| કરો | ન કરો |
|---|---|
| **લાંબો** (12–16+; passphrase: `Kesar-Vad-Chakli-92`) | જન્મતારીખ, `123456`, `Password@1` |
| **દરેક સાઇટે જુદો** | એક જ બધે |
| **Password Manager** (Bitwarden, KeePass) | કાગળ પર મૉનિટર પાસે |
| **MFA** ચાલુ, શક્ય હોય ત્યાં **Passkey** | OTP કોઈને ન આપો |
| લીક થાય તો **તરત બદલો** | |

- **NIST SP 800-63B ની નવી સલાહ:** **લંબાઈ > જટિલતા**; દર 90 દિવસે ફરજિયાત બદલાવવું **જરૂરી નહીં**, ફક્ત લીકની શંકા હોય તો; લીક થયેલી યાદી સામે ચકાસો.
- **Password policy** = સંસ્થાનો લેખિત નિયમ: ઓછામાં ઓછી લંબાઈ, ખોટા પ્રયાસે lockout, MFA.

### 2. Email Security — SPF, DKIM, DMARC (ખાસ)

| | પૂછે | કેવી રીતે |
|---|---|---|
| **SPF** | "આ **સર્વર** ને મોકલવાની છૂટ છે?" | DNS માં માન્ય **IP ની યાદી** |
| **DKIM** | "રસ્તામાં **બદલાયો** તો નથી?" | **Digital signature** (public key DNS માં) |
| **DMARC** | "બંને નિષ્ફળ → **શું કરવું?**" | નીતિ: **none / quarantine / reject** + અહેવાલ |

- ત્રણે **DNS TXT record**. ઈમેલ એન્ક્રિપ્શન: **S/MIME** (પ્રમાણપત્ર), **PGP** (Web of Trust). રસ્તામાં: STARTTLS.
- **ફિશિંગ ઓળખો:** ઉતાવળ/ડર ("24 કલાકમાં બંધ") · ખોટું domain (`sbi-kyc.in`, `gujarat-gov.co`) · જોડાણ `.exe, .html, .iso` · લિંક પર mouse રાખી સાચું સરનામું જુઓ.
- સરકારી કામ માટે **ફક્ત સરકારી ઈમેલ (gov.in)**.

### 3. Internet Security
- **HTTPS** જુઓ (તાળું ફક્ત એન્ક્રિપ્શન કહે, સાઇટ **સાચી** છે એમ નહીં!) · બ્રાઉઝર update · ઓછાં extension · સરકારી સાઇટ **.gov.in / .nic.in** · અજાણ્યું download નહીં · Ad blocker / DNS filtering.

### 4. Secure Remote Access (દૂરથી કામ)
- **VPN / ZTNA + MFA** · **RDP (3389) / SSH (22)** ને ઇન્ટરનેટ પર **સીધા ખુલ્લા ન રાખો** → VPN કે **Jump server** પાછળ · **SSH key**, પાસવર્ડ નહીં · Telnet, FTP નહીં → **SSH, SFTP** · 10–15 મિનિટે session timeout · AnyDesk / TeamViewer **અજાણ્યાને કદી નહીં**.

### 5. Mobile Security

| | અર્થ |
|---|---|
| **MDM** (Mobile Device Management) | ઑફિસ ફોનને **દૂરથી** સંભાળે: નીતિ, એપ, **Remote wipe** |
| **MAM** | ફક્ત ઑફિસ **એપ** સંભાળે |
| **BYOD** | પોતાનો ફોન ઑફિસમાં → **Containerisation** (ઑફિસ-અંગત અલગ) |
| **COPE** | ઑફિસનો ફોન, અંગત વપરાશની છૂટ |

- ફક્ત **Play Store / App Store**; APK લિંક ન ખોલો ("લગ્નની કંકોતરી.apk" છેતરપિંડી!) · **Root/Jailbreak નહીં** · એપની **permission** તપાસો · Screen lock, Find My Device · ખોવાય તો **CEIR (Sanchar Saathi)** માં IMEI બ્લૉક · જાહેર USB ચાર્જરથી બચો (**Juice jacking**) · સિમ અચાનક બંધ → **SIM swap**ની શંકા.

### 6. Security Awareness Lifecycle (સિલેબસમાં નામથી)
**1. Assess (આકલન — ક્યાં નબળા?) → 2. Plan / Design (યોજના) → 3. Develop (સામગ્રી) → 4. Implement / Deliver (તાલીમ, નકલી phishing પરીક્ષા = **Phishing simulation**) → 5. Measure (માપો) → 6. Improve (સુધારો) → ફરી 1**
- આધાર: NIST SP 800-50. **Awareness** (ધ્યાન દોરવું — બધાને) → **Training** (આવડત — ભૂમિકા પ્રમાણે) → **Education** (ઊંડું જ્ઞાન — નિષ્ણાત). ઑક્ટોબર = **Cyber Security Awareness Month**; દર મહિનાનો પહેલો બુધવાર = **Cyber Jaagrookta Diwas**.

### 7. Security KPI

| KPI | ગણતરી | સારું |
|---|---|---|
| **MTTD** | શોધવાનો કુલ સમય ÷ બનાવ | ઓછું |
| **MTTR** | સુધારવાનો કુલ સમય ÷ બનાવ | ઓછું |
| **Patch compliance** | સુધારેલાં ÷ કુલ | ≥ 95% |
| **Phishing click rate** | ક્લિક ÷ મોકલેલા | < 5% |
| **MFA coverage** | MFA વાળાં ÷ કુલ ખાતાં | 100% |
| **Training completion** | | 100% |

- **KPI** = કામ કેવું થયું; **KRI (Key Risk Indicator)** = જોખમ **વધી રહ્યું** છે તેની ચેતવણી.

## ટ્રિક
- **SPF = Server કોણ, DKIM = Digital signature, DMARC = Decision (શું કરવું).**
- **લાંબો = મજબૂત:** ફક્ત નાના અક્ષરના 12 → 26¹² ≈ 9.5 × 10¹⁶; બધાં ચિહ્ન સાથેના 8 → 94⁸ ≈ 6.1 × 10¹⁵. **લાંબો 15 ગણો મજબૂત!**
- તાળું 🔒 = **રસ્તો સુરક્ષિત**, **સામેવાળો સાચો** એમ નહીં.

## ઉદાહરણ
**ઉદાહરણ 1:** નકલી phishing 300 ને, 45 એ ક્લિક. તાલીમ પછી 12. દર? → 15% → **4%**

**ઉદાહરણ 2:** 200 સર્વરમાંથી 184 માં patch. Compliance? → **92%** (લક્ષ્ય 95% થી ઓછું)

**ઉદાહરણ 3:** કોઈ તમારા domain ના નામે નકલી ઈમેલ મોકલે; તેવા સીધા નકારવા. → **DMARC `p=reject`**

**ઉદાહરણ 4:** અધિકારીનો ઑફિસ-ફોન ચોરાયો. ડેટા બચાવવા? → **MDM — Remote wipe**
