---
title_gu: PKI આર્કિટેક્ચર અને ડિજિટલ સર્ટિફિકેટ
title_en: PKI Architecture, Digital Certificates and Digital Signatures
section: ta-cyber-security
order: 14
marks_weight: 6
---

## આ શું છે?
- **પ્રશ્ન:** કોઈ કહે "આ મારી Public key છે" — પણ ખરેખર **તેની જ** છે એની ખાતરી? 
- **Digital Certificate (ડિજિટલ સર્ટિફિકેટ)** = **પાસપોર્ટ**: "આ Public key **આ વ્યક્તિ/સાઇટની** છે" — વિશ્વાસુ સંસ્થાની સહી સાથે.
- **CA (Certificate Authority)** = **પાસપોર્ટ ઑફિસ**.
- **PKI (Public Key Infrastructure)** = આખું તંત્ર: CA, નિયમો, લોકો, સોફ્ટવેર — પ્રમાણપત્ર **બનાવવા, આપવા, રદ કરવા** માટે.

## નિયમ
### 1. PKI ના ભાગ (ખાસ)

| ભાગ | કામ | પાસપોર્ટમાં |
|---|---|---|
| **CA** (Certificate Authority) | પ્રમાણપત્ર **આપે, સહી કરે** | પાસપોર્ટ ઑફિસ |
| **RA** (Registration Authority) | અરજદારની **ઓળખ ચકાસે** | પોલીસ ચકાસણી |
| **VA** (Validation Authority) | હાલ **માન્ય છે?** કહે | |
| **Repository** | પ્રમાણપત્રોનો ભંડાર | |
| **CRL** (Certificate Revocation List) | **રદ થયેલાંની યાદી** (સમયાંતરે) | ચોરાયેલા પાસપોર્ટની યાદી |
| **OCSP** | એક પ્રમાણપત્ર વિશે **તરત** પૂછપરછ | |
| **CSR** | પ્રમાણપત્ર માટેની **અરજી** (public key સાથે) | |
| **HSM** | ખાનગી ચાવીનું **લોખંડી** સાધન | |

### 2. વિશ્વાસની સાંકળ (Chain of Trust)
**Root CA** (જાતે સહી કરેલું, offline, ખૂબ સુરક્ષિત) → **Intermediate CA** → **End-entity (Leaf)** — વેબસાઇટ/વ્યક્તિ. બ્રાઉઝર/OS માં Root ની યાદી **પહેલેથી** હોય (**Trust store**).

<svg viewBox="0 0 330 80" width="330" height="80" role="img" aria-label="Root CA થી Intermediate CA થી વેબસાઇટ પ્રમાણપત્ર">
  <g fill="#d1fae5" stroke="#059669"><rect x="6" y="18" width="88" height="40"/><rect x="122" y="18" width="88" height="40"/><rect x="238" y="18" width="88" height="40"/></g>
  <g stroke="#059669" fill="none"><path d="M94 38 H116 M110 33 L117 38 L110 43"/><path d="M210 38 H232 M226 33 L233 38 L226 43"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="50" y="35">Root CA</text><text x="50" y="50">(offline)</text><text x="166" y="35">Intermediate</text><text x="166" y="50">CA</text><text x="282" y="35">વેબસાઇટ</text><text x="282" y="50">પ્રમાણપત્ર</text></g>
</svg>

### 3. X.509 પ્રમાણપત્રમાં શું? (આવૃત્તિ 3)
**Version · Serial number · Signature algorithm · Issuer (કોણે આપ્યું) · Validity (ક્યારથી-ક્યાં સુધી) · Subject (કોનું) · Subject ની Public key · SAN (બીજાં domain) · CA ની સહી**.
- ⚠ પ્રમાણપત્રમાં **Private key કદી નહીં**.

### 4. SSL/TLS પ્રમાણપત્ર

| પ્રમાણે | પ્રકાર |
|---|---|
| **ચકાસણી** | **DV** (ફક્ત domain — Let's Encrypt, મફત) < **OV** (સંસ્થા) < **EV** (કડક) |
| **કેટલાં domain** | Single · **Wildcard** (`*.gujarat.gov.in` — એક સ્તર) · **SAN / Multi-domain** |
| **Self-signed** | પોતે જ સહી — બ્રાઉઝર ચેતવે |

- **મુદત ઘટી રહી છે:** 398 દિવસ → **15 માર્ચ 2026 થી 200 દિવસ** → 2027 થી 100 → 2029 થી **47 દિવસ** → હાથે નહીં, **આપમેળે (ACME)** renew.
- **Certificate Transparency (CT)** = દરેક પ્રમાણપત્રની **જાહેર નોંધપોથી** → ખોટું બને તો પકડાય · **Pinning** = એપ ફક્ત **નક્કી કરેલું** પ્રમાણપત્ર જ સ્વીકારે.
- ફાઇલ: `.crt/.cer/.pem` (પ્રમાણપત્ર), `.key` (ખાનગી), `.csr` (અરજી), `.pfx/.p12` (બંને, પાસવર્ડ સાથે).

### 5. Digital Signature કેવી રીતે?
**મોકલનાર:** દસ્તાવેજ → **Hash** → પોતાની **Private key** થી સહી → દસ્તાવેજ + સહી + પ્રમાણપત્ર.
**મેળવનાર:** મોકલનારની **Public key** થી સહી ખોલી hash કાઢે; દસ્તાવેજનો પોતે hash કાઢે; **સરખા? → માન્ય ✔**.
- આપે: **Authentication + Integrity + Non-repudiation**. **ગુપ્તતા નથી આપતી** (દસ્તાવેજ વાંચી શકાય)!

### 6. ભારતમાં PKI

| નામ | વિગત |
|---|---|
| **CCA** | Controller of Certifying Authorities — IT Act **કલમ 17**; **RCAI** (Root CA of India) ચલાવે |
| **લાઇસન્સવાળા CA** | **eMudhra**, **(n)Code Solutions (GNFC, ગુજરાત)**, Capricorn, IDRBT (બેંક), C-DAC, Safescrypt, CSC, Protean, VSign |
| **DSC (Digital Signature Certificate)** | USB **token** માં (FIPS 140-2); **Class 3** — સૌથી ઊંચું; Class 2 જાન્યુઆરી **2021** થી બંધ; મુદત 1–3 વર્ષ |
| **eSign** | આધાર OTP/biometric થી **ઑનલાઇન સહી**, token વગર; ESP: C-DAC, eMudhra… |

- **DSC ક્યાં?** e-Tender, ITR (કંપની), GST, MCA, e-Office.

## ટ્રિક
- **CA = આપે, RA = ઓળખ ચકાસે, VA = માન્ય છે? કહે.**
- **CRL = યાદી (જૂની હોઈ શકે), OCSP = ઑનલાઇન પૂછો (તાજું).**
- સહી = **પોતાની Private**; તાળું = **સામાની Public**.
- **Digital signature ગુપ્તતા ન આપે** — સામાન્ય ફસામણી.
- CA + (n)Code + ગુજરાત = **GNFC**.

## ઉદાહરણ
**ઉદાહરણ 1:** બ્રાઉઝર કહે "Certificate not trusted — self-signed". કેમ? → કોઈ માન્ય **CA ની સાંકળ** નથી

**ઉદાહરણ 2:** ખાનગી ચાવી ચોરાઈ. શું કરવું? → CA ને કહી **Revoke** → CRL/OCSP માં આવે

**ઉદાહરણ 3:** `*.gujarat.gov.in` પ્રમાણપત્ર `dst.gujarat.gov.in` પર ચાલે? `a.dst.gujarat.gov.in` પર? → **હા; ના** (એક જ સ્તર)

**ઉદાહરણ 4:** સહી કર્યા પછી દસ્તાવેજમાં એક અંક બદલ્યો. → Hash જુદો → **સહી અમાન્ય** (Integrity)
