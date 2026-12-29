---
title_en: Encryption (Symmetric, Asymmetric) and Hashing
---

## What is it?
- **Encryption** = **locking** a message — it cannot be read without the right **key**. **Plaintext** (plain) → **Ciphertext** (scrambled) → back with the key (**Decryption**).
- **Hashing** = the **fingerprint** of any data — small, of fixed length; the original data **cannot be got back** from it. File changed? → the print changes.
- **Encoding** (Base64) = only **changing the form**, not security.

## Rules
### 1. Symmetric vs Asymmetric (very important)

| | **Symmetric** (same key) | **Asymmetric** (pair) |
|---|---|---|
| Key | **Only one** (Secret key) | **Two: Public + Private** |
| Speed | **Fast** | Slow (100–1000 times) |
| Difficulty | How to **deliver** the key? | Heavy calculation |
| Use | **Large data** (disk, Wi-Fi) | **Key exchange, Digital signature** |
| Examples | **AES**, DES, 3DES, Blowfish, RC4, ChaCha20 | **RSA**, **ECC**, Diffie–Hellman, DSA, ElGamal |
| Keys for n people | **n(n − 1) ÷ 2** | **2n** |

- **Whose key?** To send a secret → lock with the **receiver's Public** key, it opens with their **Private** key. To sign → with the **sender's Private** key, checked with their **Public** key.
- **Hybrid (HTTPS / TLS):** the key is exchanged by asymmetric, then **the data by AES** → benefit of both.

### 2. Main algorithms

| Name | Special |
|---|---|
| **DES** | 64-bit block, **56-bit** key — **broken** |
| **3DES** | DES three times — now retired |
| **AES** (Rijndael, 2001) | **128-bit block**; keys **128 / 192 / 256**; rounds **10 / 12 / 14** — **today's standard** |
| **RSA** (1977 — Rivest, Shamir, Adleman) | **Factors of a large number** are hard; 2048+ bit |
| **ECC** | **Small key**, same security (256-bit ≈ RSA 3072) — mobiles |
| **Diffie–Hellman** | **To agree on a key** (key exchange), not encryption |

- **Block cipher** (in pieces — AES) vs **Stream cipher** (bit by bit — RC4, ChaCha20). Mode: **ECB** (weak — same blocks look the same), CBC, **GCM** (secrecy + integrity).

### 3. Hashing

| | **Hash** | Encryption |
|---|---|---|
| Can we get it back? | **No (One-way)** | Yes |
| Key | No | Yes |
| Length | **Fixed** | Depends on the data |
| Use | **Integrity, passwords**, blockchain, digital signature | Confidentiality |

| Hash | Length | Status |
|---|---|---|
| **MD5** | **128 bit** | **Broken** |
| **SHA-1** | **160 bit** | **Broken** (2017) |
| **SHA-256** (SHA-2) | **256 bit** | Safe |
| **SHA-3** | 224–512 | New (Keccak, 2015) |

- **Qualities:** fixed length · same input → same output · **Avalanche** (change one letter → everything changes) · **Collision resistant** (cannot find two different data with the same print).
- **For passwords:** a slow hash — **bcrypt, Argon2, PBKDF2** + **Salt** (a different random piece for each → rainbow table is useless). **Pepper** = a secret on the server.
- **HMAC** = hash + key → integrity **and** the sender.

### 4. Which one where?
- **Data at rest** (disk): AES-256, BitLocker · **Data in transit** (on the way): **TLS 1.3**, IPsec · **Data in use** (RAM): Confidential computing · **End-to-End (E2EE)** = even the company in between cannot read (WhatsApp) · **Steganography** = **hiding** in a photo.
- **Kerckhoffs's principle:** security lies **in the key**, not in keeping the algorithm secret.
- A **quantum computer** can break RSA, ECC → **PQC** (ML-KEM, ML-DSA). AES-256 will hold.
- **Harvest now, decrypt later** = **steal and keep** data **today**, open it when quantum comes → so PQC is needed **from now**.

## Tricks
- **S = Single (Symmetric, one key), A = A Pair (Asymmetric, two).**
- **"Receiver's Public = lock; my Private = signature".**
- Lengths: **MD5 128, SHA-1 160, SHA-256 → 256.**
- AES rounds: **128→10, 192→12, 256→14** (+2 each time).
- "**Key exchange**" → Diffie–Hellman. "**To store passwords**" → Hash + Salt.

## Examples
**Example 1:** 10 people, every pair talks in secret. Keys? → Symmetric: 10 × 9 ÷ 2 = **45**; Asymmetric: **20**

**Example 2 (small RSA):** p = 3, q = 11 → n = 33, φ = 2 × 10 = 20. e = 7, d = 3 (7 × 3 = 21 ≡ 1 mod 20). Message 4 → 4⁷ = 16384 mod 33 = **16**. Open: 16³ = 4096 mod 33 = **4** ✔

**Example 3 (Diffie–Hellman):** p = 23, g = 5. Private 4 and 3. They send: 5⁴ mod 23 = **4**, 5³ mod 23 = **10**. Key of both: 10⁴ mod 23 = 4³ mod 23 = **18** ✔

**Example 4:** SHA-256("Gujarat") = 0fbdfdab…, SHA-256("gujarat") = 866e67fd… — one letter became small and **121 bits** of 256 changed. Quality? → **Avalanche effect**

**Example 5:** Caesar (+3): GUJARAT → **JXMDUDW**
