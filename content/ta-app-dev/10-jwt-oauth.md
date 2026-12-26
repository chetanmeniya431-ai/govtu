---
title_gu: JWT અને OAuth (Authentication)
title_en: Authentication using JWT and OAuth
section: ta-app-dev
order: 10
marks_weight: 4
---

## આ શું છે?
- **Authentication (AuthN)** = "**તમે કોણ છો?**" — ઓળખપત્ર બતાવવું. **Authorization (AuthZ)** = "**તમને શું કરવાની છૂટ?**" — કયા રૂમમાં જવાય.
- **Token (ટોકન)** = login પછી મળતો **પાસ** — મેળાનો બેલ્ટ: દર વખતે ટિકિટબારીએ નહીં, બેલ્ટ બતાવો.
- **JWT** = તે પાસનું **પ્રમાણિત રૂપ (Format)**. **OAuth** = "મારો પાસવર્ડ આપ્યા વગર, આ એપને **મર્યાદિત છૂટ** આપો" ની **રીત (Framework)** — હોટેલની **વૅલેટ ચાવી**: ગાડી ચલાવે, ડેકી ન ખૂલે.

## નિયમ
### 1. JWT — JSON Web Token (RFC 7519)
રૂપ: **`header.payload.signature`** — ટપકાંથી જોડાયેલા 3 ભાગ.

| ભાગ | શું | ઉદાહરણ |
|---|---|---|
| **Header** | પ્રકાર + algorithm | `{"alg":"HS256","typ":"JWT"}` |
| **Payload** | **Claims** (માહિતી) | `{"sub":"7","role":"clerk","exp":1798700000}` |
| **Signature** | બદલાયું નથી તેની સાબિતી | HMAC(header + "." + payload, secret) |

- **Base64URL encoding છે, encryption નથી** → payload **કોઈ પણ વાંચી શકે** → પાસવર્ડ, આધાર **ન મૂકો**. (JWS = સહી; JWE = એન્ક્રિપ્ટ.)
- સામાન્ય claims: `iss` (કોણે આપ્યું), `sub` (કોણ), `aud` (કોના માટે), **`exp`** (ક્યારે પૂરું), `iat` (ક્યારે બન્યું).
- **HS256** = એક જ ગુપ્ત key (Symmetric) · **RS256 / ES256** = Private key થી સહી, Public key થી તપાસ.
- મોકલવું: `Authorization: Bearer <token>`.

### 2. Session vs JWT

| | **Session** | **JWT** |
|---|---|---|
| ક્યાં સચવાય | **સર્વર** | **Client** |
| સર્વર | Stateful | **Stateless** |
| તરત રદ (Logout) | **સહેલું** | **અઘરું** (exp સુધી ચાલે) |
| ઘણા સર્વર | સહિયારો store (Redis) જોઈએ | સહેલું |

- **Access token** = ટૂંકો (5–15 મિનિટ) · **Refresh token** = લાંબો; નવો access token લેવા.

### 3. OAuth 2.0 (RFC 6749) — 4 પાત્ર

| પાત્ર | કોણ | "Google થી login" માં |
|---|---|---|
| **Resource Owner** | માણસ | તમે |
| **Client** | એપ જેને છૂટ જોઈએ | મુસાફરી એપ |
| **Authorization Server** | પૂછે અને token આપે | Google Accounts |
| **Resource Server** | જ્યાં ડેટા છે | Google Calendar API |

**Authorization Code Flow (સૌથી સુરક્ષિત, PKCE સાથે):**
1. એપ → "Google પર જાઓ" → 2. તમે Google પર login + **"છૂટ આપું છું"** → 3. Google **code** આપે → 4. એપ પાછળથી code → **access token** → 5. token થી API.

| Grant | ક્યારે |
|---|---|
| **Authorization Code + PKCE** | વેબ, મોબાઇલ, SPA — **ભલામણ** |
| **Client Credentials** | સર્વર ↔ સર્વર (માણસ નહીં) |
| **Device Code** | ટીવી |
| Implicit, Password | **જૂના — ન વાપરો** |

- **OAuth 2.1** = 2.0 ની સારી રીતોને ભેગી કરતો મુસદ્દો (PKCE ફરજિયાત, Implicit અને Password દૂર). ડિસેમ્બર 2026 સુધી હજી **draft**, RFC નહીં.
- **Scope** = કેટલી છૂટ: `calendar.readonly`.

### 4. OpenID Connect અને SAML

| | કામ | Format |
|---|---|---|
| **OAuth 2.0** | **Authorization** (છૂટ) | access token |
| **OpenID Connect (OIDC)** | **Authentication** (ઓળખ) — OAuth **ઉપર** | **ID token (JWT)** |
| **SAML** | કંપનીનું SSO | **XML** |

- **SSO (Single Sign-On)** = એક login, ઘણી સેવા. ભારત: **Jan Parichay / Parichay** (NIC), **MeriPehchaan** (National SSO).
- **Passkey (FIDO2 / WebAuthn)** = પાસવર્ડ **વગર**; ફોનમાં private key, ફિંગરપ્રિન્ટથી — phishing સામે મજબૂત.

## ટ્રિક
- **AuthN = "N = Naam (કોણ)", AuthZ = "Z = Zone (ક્યાં જવાય)".** 401 → AuthN, 403 → AuthZ.
- **JWT = "H.P.S"** — Header, Payload, Signature. બે ટપકાં.
- **JWT = પાસનું રૂપ; OAuth = પાસ આપવાની રીત.** બંને સાથે વપરાય — "JWT vs OAuth" સીધી હરીફાઈ નથી.
- OAuth = છૂટ, **OIDC = ઓળખ**.

## ઉદાહરણ
**ઉદાહરણ 1:** JWT નો payload બદલી `role: admin` કર્યું. શું થાય? → **Signature મેળ ન ખાય** → સર્વર નકારે

**ઉદાહરણ 2:** "Google વડે સાઇન-ઇન કરો" — તમારું નામ-ઈમેલ મળે. કયું ધોરણ? → **OpenID Connect** (OAuth 2.0 પર)

**ઉદાહરણ 3:** રાત્રે એક સર્વર બીજા સર્વર પાસે રિપોર્ટ લે, માણસ નથી. કયો grant? → **Client Credentials**

**ઉદાહરણ 4:** JWT ચોરાયો, `exp` 24 કલાક. નુકસાન ઘટાડવા? → **ટૂંકી exp + refresh token**, HTTPS, HttpOnly cookie
