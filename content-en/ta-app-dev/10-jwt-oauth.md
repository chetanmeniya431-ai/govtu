---
title_en: Authentication using JWT and OAuth
---

## What is it?
- **Authentication (AuthN)** = "**Who are you?**" — showing an ID card. **Authorization (AuthZ)** = "**What are you allowed to do?**" — which rooms you may enter.
- **Token** = a **pass** you get after login — a fair's wristband: show the band, no need for the ticket window each time.
- **JWT** = a **standard Format** of that pass. **OAuth** = a **way (Framework)** to "give this app **limited permission** without giving my password" — a hotel's **valet key**: it drives the car but does not open the boot.

## Rules
### 1. JWT — JSON Web Token (RFC 7519)
Form: **`header.payload.signature`** — 3 parts joined by dots.

| Part | What | Example |
|---|---|---|
| **Header** | type + algorithm | `{"alg":"HS256","typ":"JWT"}` |
| **Payload** | **Claims** (information) | `{"sub":"7","role":"clerk","exp":1798700000}` |
| **Signature** | Proof that nothing was changed | HMAC(header + "." + payload, secret) |

- It is **Base64URL encoding, not encryption** → **anyone can read** the payload → **do not put** passwords or Aadhaar in it. (JWS = signed; JWE = encrypted.)
- Common claims: `iss` (who issued), `sub` (who), `aud` (for whom), **`exp`** (when it ends), `iat` (when it was made).
- **HS256** = one shared secret key (Symmetric) · **RS256 / ES256** = signed with a Private key, checked with a Public key.
- To send: `Authorization: Bearer <token>`.

### 2. Session vs JWT

| | **Session** | **JWT** |
|---|---|---|
| Where kept | **Server** | **Client** |
| Server | Stateful | **Stateless** |
| Cancel at once (Logout) | **Easy** | **Hard** (works until exp) |
| Many servers | Needs a shared store (Redis) | Easy |

- **Access token** = short (5–15 minutes) · **Refresh token** = long; to get a new access token.

### 3. OAuth 2.0 (RFC 6749) — 4 roles

| Role | Who | In "Login with Google" |
|---|---|---|
| **Resource Owner** | The person | You |
| **Client** | The app that wants permission | Travel app |
| **Authorization Server** | Asks and gives the token | Google Accounts |
| **Resource Server** | Where the data is | Google Calendar API |

**Authorization Code Flow (safest, with PKCE):**
1. App → "go to Google" → 2. You log in at Google + **"I allow"** → 3. Google gives a **code** → 4. App exchanges the code in the background → **access token** → 5. API with the token.

| Grant | When |
|---|---|
| **Authorization Code + PKCE** | Web, mobile, SPA — **recommended** |
| **Client Credentials** | Server ↔ server (no person) |
| **Device Code** | TV |
| Implicit, Password | **Old — do not use** |

- **OAuth 2.1** = a draft that gathers the good practices of 2.0 (PKCE compulsory, Implicit and Password removed). As of December 2026 still a **draft**, not an RFC.
- **Scope** = how much permission: `calendar.readonly`.

### 4. OpenID Connect and SAML

| | Job | Format |
|---|---|---|
| **OAuth 2.0** | **Authorization** (permission) | access token |
| **OpenID Connect (OIDC)** | **Authentication** (identity) — **on top of** OAuth | **ID token (JWT)** |
| **SAML** | A company's SSO | **XML** |

- **SSO (Single Sign-On)** = one login, many services. India: **Jan Parichay / Parichay** (NIC), **MeriPehchaan** (National SSO).
- **Passkey (FIDO2 / WebAuthn)** = **without** a password; a private key in the phone, by fingerprint — strong against phishing.

## Tricks
- **AuthN = "N = Name (who)", AuthZ = "Z = Zone (where you may go)".** 401 → AuthN, 403 → AuthZ.
- **JWT = "H.P.S"** — Header, Payload, Signature. Two dots.
- **JWT = the form of the pass; OAuth = the way of giving a pass.** Both are used together — "JWT vs OAuth" is not a straight contest.
- OAuth = permission, **OIDC = identity**.

## Examples
**Example 1:** Someone changed the JWT payload to `role: admin`. What happens? → **the Signature does not match** → the server rejects it

**Example 2:** "Sign in with Google" — gives your name and email. Which standard? → **OpenID Connect** (on OAuth 2.0)

**Example 3:** At night one server takes a report from another; no person is involved. Which grant? → **Client Credentials**

**Example 4:** A JWT is stolen, `exp` is 24 hours. To reduce the damage? → **short exp + refresh token**, HTTPS, HttpOnly cookie
