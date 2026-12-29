---
title_en: "Digital Identity: Aadhaar, DigiLocker, Entity Locker, eSign, Digital Signature"
---

## What is it?
- **Digital Identity** = a way to prove online that "**I am that person**".
- **Aadhaar** = a 12-digit identity number · **DigiLocker** = a digital **locker** of documents · **Entity Locker** = a locker of an **organisation/company** · **eSign** = online **signature** by Aadhaar.

## Rules
### 1. Aadhaar (very important)

| Point | Details |
|---|---|
| Digits | **12** (random; the last is a check digit) |
| Who | **UIDAI** — set up **28 Jan 2009**; statutory body 12 July 2016; under **MeitY** |
| Law | **Aadhaar Act, 2016** |
| First Aadhaar | **29 Sept 2010** — Ranjana Sonawane, Tembhli (Nandurbar, Maharashtra) |
| How many | **145 crore+** made (Dec 2026) |
| What is taken | Name, date of birth, gender, address; **10 fingers, 2 eyes, photo** |
| To whom | A **resident** who has lived in India for 182 days |

- ⚠ Aadhaar = proof of **identity**; **not of citizenship**, nor of date of birth.
- **Supreme Court, 26 Sept 2018:** Aadhaar is **constitutional**; compulsory for subsidy and PAN; section 57 for private companies struck down.
- **4 ways of checking:** Demographic (name), **OTP**, **Biometric**, **Face**. The answer is only **"Yes / No"** — not data (details with consent in e-KYC).
- **VID** = a **16-digit** temporary number (to hide Aadhaar) · **Masked Aadhaar** = only the last 4 digits · **Biometric lock** · new **Aadhaar app** (2026) — identity by QR, without a paper copy.

### 2. DigiLocker

| Point | Details |
|---|---|
| Began | **1 July 2015** (with Digital India), NeGD / MeitY |
| Space | **1 GB** (your own uploads) |
| Users | ~**73.5 crore**; 900 crore+ documents; 2,822 issuers |
| Law | IT Rules, 2016 — an **issued document** in DigiLocker **= original** |

- ⚠ **Issued** (put directly by the organisation → **valid**) ≠ **Uploaded** (scanned and put by you → not valid without eSign).
- Roles: **Issuer** (gives — RTO, GSEB), **Requester** (asks — bank), **User**.

### 3. Entity Locker (new — named in the syllabus)

| | **DigiLocker** | **Entity Locker** |
|---|---|---|
| For whom | **Person** | **Company, MSME, trust, school, government body** |
| Space | 1 GB | **10 GB** |
| Began | 2015 | **January 2025**, NeGD |
| Linked with | Aadhaar | MCA, GSTN, DGFT; access by the **role** of the authorised person |

### 4. Digital Signature vs eSign

| | **Digital Signature (DSC)** | **eSign** |
|---|---|---|
| Device | USB **token** | **Nothing** — Aadhaar OTP/finger |
| Validity | 1–3 years | For **one signature only** (certificate of 30 minutes) |
| Who | CA (eMudhra, (n)Code) | **ESP** (C-DAC, eMudhra) |
| Where | e-Tender, MCA, GST | Rent agreement, forms |
| Law | IT Act **section 3** | **Section 3A** + Second Schedule |

- **CCA (Controller of Certifying Authorities)** = the government officer who gives **licences** to CAs (IT Act).
- This whole system = **PKI** (Public Key Infrastructure): [in detail](/ta-cyber-security/pki-certificates).
- **A photo of a scanned signature** is **not** a digital signature.

### 5. One login — everywhere

| Point | Details |
|---|---|
| **MeriPehchaan** (NSSO, 4 July 2022) | **SSO** for government services — DigiLocker + e-Pramaan + Jan Parichay together |
| **e-KYC / Offline e-KYC** | Identity online / by XML-QR |
| **APAAR, ABHA, Farmer ID** | IDs by sector |

- **Future:** Federated identity, **SSI** (Self-Sovereign Identity — identity under your own control), Verifiable credentials.

## Tricks
- Digits: **Aadhaar 12, VID 16, ABHA 14, PAN 10, GSTIN 15.**
- **DigiLocker = person, 1 GB; Entity Locker = organisation, 10 GB.**
- **Issued = original; Uploaded = copy.**
- **DSC = token; eSign = Aadhaar.**

## Examples
**Example 1:** How many digits in a VID? → **16**

**Example 2:** An issued class 12 marksheet in DigiLocker. Does it count as original? → **Yes** (IT Rules, 2016)

**Example 3:** A trust wants to keep its registration certificate digitally. Where? → **Entity Locker**

**Example 4:** Is Aadhaar proof of being an Indian citizen? → **No**, only of identity
