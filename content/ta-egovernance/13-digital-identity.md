---
title_gu: ડિજિટલ ઓળખ — Aadhaar, DigiLocker, Entity Locker, eSign
title_en: "Digital Identity: Aadhaar, DigiLocker, Entity Locker, eSign, Digital Signature"
section: ta-egovernance
order: 13
marks_weight: 6
---

## આ શું છે?
- **Digital Identity (ડિજિટલ ઓળખ)** = ઑનલાઇન "**હું એ જ છું**" સાબિત કરવાની રીત.
- **Aadhaar (આધાર)** = 12 અંકનો ઓળખ નંબર · **DigiLocker** = દસ્તાવેજોનું ડિજિટલ **લૉકર** · **Entity Locker** = **સંસ્થા/કંપનીનું** લૉકર · **eSign** = આધારથી ઑનલાઇન **સહી**.

## નિયમ
### 1. Aadhaar (ખૂબ અગત્યનું)

| મુદ્દો | વિગત |
|---|---|
| અંક | **12** (random; છેલ્લો check digit) |
| કોણ | **UIDAI** — સ્થાપના **28 જાન્યુ. 2009**; કાયદેસર સંસ્થા 12 જુલાઈ 2016; **MeitY** હેઠળ |
| કાયદો | **Aadhaar Act, 2016** |
| પહેલો આધાર | **29 સપ્ટે. 2010** — રંજના સોનવણે, ટેંભલી (નંદુરબાર, મહારાષ્ટ્ર) |
| કેટલા | **145 કરોડ+** બન્યા (ડિસે. 2026) |
| લેવાય | નામ, જન્મતારીખ, લિંગ, સરનામું; **10 આંગળી, 2 આંખ, ફોટો** |
| કોને | ભારતમાં 182 દિવસ રહેનાર **નિવાસી** |

- ⚠ આધાર = **ઓળખનો** પુરાવો; **નાગરિકતાનો નહીં**, જન્મતારીખનો પણ નહીં.
- **સુપ્રીમ કોર્ટ, 26 સપ્ટે. 2018:** આધાર **બંધારણીય**; સબસિડી, PAN માટે ફરજિયાત; ખાનગી કંપની માટે કલમ 57 રદ.
- **ચકાસણીની 4 રીત:** Demographic (નામ), **OTP**, **Biometric**, **Face**. જવાબ ફક્ત **"હા / ના"** — ડેટા નહીં (e-KYC માં સંમતિથી વિગત).
- **VID** = **16 અંકનો** કામચલાઉ નંબર (આધાર છુપાવવા) · **Masked Aadhaar** = છેલ્લા 4 અંક જ · **Biometric lock** · નવી **Aadhaar એપ** (2026) — QR થી, કાગળની નકલ વગર ઓળખ.

### 2. DigiLocker

| મુદ્દો | વિગત |
|---|---|
| શરૂ | **1 જુલાઈ 2015** (Digital India સાથે), NeGD / MeitY |
| જગ્યા | **1 GB** (પોતે upload) |
| વપરાશકર્તા | ~**73.5 કરોડ**; 900 કરોડ+ દસ્તાવેજ; 2,822 આપનાર સંસ્થા |
| કાયદો | IT Rules, 2016 — DigiLocker નો **issued દસ્તાવેજ = અસલ** |

- ⚠ **Issued** (સંસ્થાએ સીધો મૂકેલો → **માન્ય**) ≠ **Uploaded** (તમે સ્કેન કરીને મૂકેલો → eSign વગર માન્ય નહીં).
- ભૂમિકા: **Issuer** (આપે — RTO, GSEB), **Requester** (માગે — બેંક), **User**.

### 3. Entity Locker (નવું — સિલેબસમાં નામથી)

| | **DigiLocker** | **Entity Locker** |
|---|---|---|
| કોના માટે | **વ્યક્તિ** | **કંપની, MSME, ટ્રસ્ટ, શાળા, સરકારી સંસ્થા** |
| જગ્યા | 1 GB | **10 GB** |
| શરૂ | 2015 | **જાન્યુઆરી 2025**, NeGD |
| જોડાણ | આધાર | MCA, GSTN, DGFT; અધિકૃત વ્યક્તિની **ભૂમિકા** પ્રમાણે પ્રવેશ |

### 4. Digital Signature vs eSign

| | **Digital Signature (DSC)** | **eSign** |
|---|---|---|
| સાધન | USB **token** | **કંઈ નહીં** — આધાર OTP/આંગળી |
| મુદત | 1–3 વર્ષ | **એક જ સહી** માટે (30 મિનિટનું પ્રમાણપત્ર) |
| કોણ | CA (eMudhra, (n)Code) | **ESP** (C-DAC, eMudhra) |
| ક્યાં | e-Tender, MCA, GST | ભાડા કરાર, ફોર્મ |
| કાયદો | IT Act **કલમ 3** | **કલમ 3A** + બીજી અનુસૂચિ |

- **CCA (Controller of Certifying Authorities)** = CA ને **લાઇસન્સ** આપનાર સરકારી અધિકારી (IT Act).
- આ આખું તંત્ર = **PKI** (Public Key Infrastructure): [વિગતે](/ta-cyber-security/pki-certificates).
- **સ્કેન કરેલી સહીનો ફોટો** = digital signature **નથી**.

### 5. એક login — બધે

| મુદ્દો | વિગત |
|---|---|
| **MeriPehchaan** (NSSO, 4 જુલાઈ 2022) | સરકારી સેવામાં **SSO** — DigiLocker + e-Pramaan + Jan Parichay ભેગાં |
| **e-KYC / Offline e-KYC** | ઑનલાઇન / XML-QR થી ઓળખ |
| **APAAR, ABHA, Farmer ID** | ક્ષેત્ર પ્રમાણે ID |

- **ભવિષ્ય:** Federated identity, **SSI** (Self-Sovereign Identity — ઓળખ તમારા જ કાબૂમાં), Verifiable credentials.

## ટ્રિક
- અંક: **Aadhaar 12, VID 16, ABHA 14, PAN 10, GSTIN 15.**
- **DigiLocker = વ્યક્તિ, 1 GB; Entity Locker = સંસ્થા, 10 GB.**
- **Issued = અસલ; Uploaded = નકલ.**
- **DSC = token; eSign = આધાર.**

## ઉદાહરણ
**ઉદાહરણ 1:** VID કેટલા અંકનો? → **16**

**ઉદાહરણ 2:** DigiLocker માં ધો. 12 ની issued માર્કશીટ. અસલ ગણાય? → **હા** (IT Rules, 2016)

**ઉદાહરણ 3:** ટ્રસ્ટે નોંધણી પ્રમાણપત્ર ડિજિટલ રાખવું. ક્યાં? → **Entity Locker**

**ઉદાહરણ 4:** આધાર ભારતીય નાગરિક હોવાનો પુરાવો? → **ના**, ફક્ત ઓળખનો
