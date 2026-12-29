---
title_en: PKI Architecture, Digital Certificates and Digital Signatures
---

## What is it?
- **Question:** someone says "this is my Public key" — but how to be sure it is **really theirs**?
- **Digital Certificate** = a **passport**: "this Public key belongs to **this person/site**" — signed by a trusted body.
- **CA (Certificate Authority)** = the **passport office**.
- **PKI (Public Key Infrastructure)** = the whole system: CA, rules, people, software — to **make, give and cancel** certificates.

## Rules
### 1. Parts of PKI (important)

| Part | What it does | In a passport |
|---|---|---|
| **CA** (Certificate Authority) | **Gives and signs** certificates | Passport office |
| **RA** (Registration Authority) | **Checks the identity** of the applicant | Police verification |
| **VA** (Validation Authority) | Tells if it **is valid** now | |
| **Repository** | Store of certificates | |
| **CRL** (Certificate Revocation List) | **List of cancelled ones** (from time to time) | List of stolen passports |
| **OCSP** | Asks **at once** about one certificate | |
| **CSR** | **Application** for a certificate (with the public key) | |
| **HSM** | **Iron-strong** device for the private key | |

### 2. Chain of Trust
**Root CA** (signed by itself, offline, very safe) → **Intermediate CA** → **End-entity (Leaf)** — website/person. A list of Roots is **already** in the browser/OS (**Trust store**).

<svg viewBox="0 0 330 80" width="330" height="80" role="img" aria-label="From Root CA to Intermediate CA to website certificate">
  <g fill="#d1fae5" stroke="#059669"><rect x="6" y="18" width="88" height="40"/><rect x="122" y="18" width="88" height="40"/><rect x="238" y="18" width="88" height="40"/></g>
  <g stroke="#059669" fill="none"><path d="M94 38 H116 M110 33 L117 38 L110 43"/><path d="M210 38 H232 M226 33 L233 38 L226 43"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="50" y="35">Root CA</text><text x="50" y="50">(offline)</text><text x="166" y="35">Intermediate</text><text x="166" y="50">CA</text><text x="282" y="35">Website</text><text x="282" y="50">certificate</text></g>
</svg>

### 3. What is in an X.509 certificate? (version 3)
**Version · Serial number · Signature algorithm · Issuer (who gave it) · Validity (from–to) · Subject (whose) · Subject's Public key · SAN (other domains) · CA's signature**.
- ⚠ **Never the Private key** in a certificate.

### 4. SSL/TLS certificates

| By | Types |
|---|---|
| **Checking** | **DV** (only the domain — Let's Encrypt, free) < **OV** (organisation) < **EV** (strict) |
| **How many domains** | Single · **Wildcard** (`*.gujarat.gov.in` — one level) · **SAN / Multi-domain** |
| **Self-signed** | Signed by oneself — the browser warns |

- **Validity is getting shorter:** 398 days → **200 days from 15 March 2026** → 100 from 2027 → **47 days** from 2029 → renew **automatically (ACME)**, not by hand.
- **Certificate Transparency (CT)** = a **public register** of every certificate → a wrong one is caught · **Pinning** = an app accepts only a **fixed** certificate.
- Files: `.crt/.cer/.pem` (certificate), `.key` (private), `.csr` (application), `.pfx/.p12` (both, with a password).

### 5. How does a Digital Signature work?
**Sender:** document → **Hash** → sign with own **Private key** → document + signature + certificate.
**Receiver:** opens the signature with the sender's **Public key** to get the hash; makes the hash of the document again; **same? → valid ✔**.
- It gives: **Authentication + Integrity + Non-repudiation**. It **does not give secrecy** (the document can be read)!

### 6. PKI in India

| Name | Details |
|---|---|
| **CCA** | Controller of Certifying Authorities — IT Act **section 17**; runs **RCAI** (Root CA of India) |
| **Licensed CAs** | **eMudhra**, **(n)Code Solutions (GNFC, Gujarat)**, Capricorn, IDRBT (banks), C-DAC, Safescrypt, CSC, Protean, VSign |
| **DSC (Digital Signature Certificate)** | In a USB **token** (FIPS 140-2); **Class 3** — the highest; Class 2 stopped from January **2021**; valid 1–3 years |
| **eSign** | **Online signature** by Aadhaar OTP/biometric, without a token; ESP: C-DAC, eMudhra… |

- **Where is DSC used?** e-Tender, ITR (company), GST, MCA, e-Office.

## Tricks
- **CA = gives, RA = checks identity, VA = tells if valid.**
- **CRL = a list (may be old), OCSP = ask online (fresh).**
- Signature = **own Private**; lock = **the other's Public**.
- **A digital signature does not give secrecy** — a common trap.
- CA + (n)Code + Gujarat = **GNFC**.

## Examples
**Example 1:** The browser says "Certificate not trusted — self-signed". Why? → there is no valid **CA chain**

**Example 2:** The private key was stolen. What to do? → tell the CA to **Revoke** → it comes in the CRL/OCSP

**Example 3:** Does the `*.gujarat.gov.in` certificate work on `dst.gujarat.gov.in`? On `a.dst.gujarat.gov.in`? → **Yes; No** (only one level)

**Example 4:** One digit was changed in the document after signing. → different Hash → **signature is invalid** (Integrity)
