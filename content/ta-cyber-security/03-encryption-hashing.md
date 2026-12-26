---
title_gu: એન્ક્રિપ્શન અને હેશિંગ
title_en: Encryption (Symmetric, Asymmetric) and Hashing
section: ta-cyber-security
order: 3
marks_weight: 5
---

## આ શું છે?
- **Encryption (એન્ક્રિપ્શન)** = સંદેશને **તાળું મારવું** — સાચી **ચાવી** વગર વાંચી ન શકાય. **Plaintext** (સાદું) → **Ciphertext** (ગૂંચવાયેલું) → ચાવીથી પાછું (**Decryption**).
- **Hashing (હેશિંગ)** = કોઈ પણ ડેટાની **આંગળીની છાપ** — નાની, નક્કી લંબાઈની; તેમાંથી મૂળ ડેટા **પાછો ન મળે**. ફાઇલ બદલાઈ? → છાપ બદલાય.
- **Encoding** (Base64) = ફક્ત **રૂપ બદલવું**, સુરક્ષા નહીં.

## નિયમ
### 1. Symmetric vs Asymmetric (ખૂબ અગત્યનું)

| | **Symmetric** (સરખી ચાવી) | **Asymmetric** (જોડી) |
|---|---|---|
| ચાવી | **એક જ** (Secret key) | **બે: Public + Private** |
| ઝડપ | **ઝડપી** | ધીમી (100–1000 ગણી) |
| મુશ્કેલી | ચાવી **પહોંચાડવી** કેવી રીતે? | ભારે ગણતરી |
| ઉપયોગ | **મોટો ડેટા** (ડિસ્ક, Wi-Fi) | **ચાવીની આપ-લે, Digital signature** |
| ઉદાહરણ | **AES**, DES, 3DES, Blowfish, RC4, ChaCha20 | **RSA**, **ECC**, Diffie–Hellman, DSA, ElGamal |
| n જણને ચાવી | **n(n − 1) ÷ 2** | **2n** |

- **કોની ચાવી?** ગુપ્ત મોકલવું → **મેળવનારની Public** થી તાળું, તેની **Private** થી ખૂલે. સહી → **મોકલનારની Private** થી, તેની **Public** થી ચકાસો.
- **Hybrid (HTTPS / TLS):** ચાવી asymmetric થી આપ-લે, પછી **ડેટા AES** થી → બંનેનો ફાયદો.

### 2. મુખ્ય algorithm

| નામ | ખાસ |
|---|---|
| **DES** | 64-bit block, **56-bit** ચાવી — **તૂટેલું** |
| **3DES** | DES ત્રણ વાર — હવે બંધ |
| **AES** (Rijndael, 2001) | **128-bit block**; ચાવી **128 / 192 / 256**; round **10 / 12 / 14** — **આજનું ધોરણ** |
| **RSA** (1977 — Rivest, Shamir, Adleman) | **મોટી સંખ્યાના અવયવ** મુશ્કેલ; 2048+ bit |
| **ECC** | **નાની ચાવી**, સરખી સુરક્ષા (256-bit ≈ RSA 3072) — મોબાઇલ |
| **Diffie–Hellman** | **ચાવી નક્કી કરવા** (key exchange), એન્ક્રિપ્શન નહીં |

- **Block cipher** (ટુકડે — AES) vs **Stream cipher** (એક-એક bit — RC4, ChaCha20). Mode: **ECB** (નબળો — સરખા block સરખા દેખાય), CBC, **GCM** (ગુપ્તતા + અખંડતા).

### 3. Hashing

| | **Hash** | Encryption |
|---|---|---|
| પાછું મળે? | **ના (One-way)** | હા |
| ચાવી | નહીં | હા |
| લંબાઈ | **નક્કી** | ડેટા પ્રમાણે |
| ઉપયોગ | **Integrity, પાસવર્ડ**, blockchain, digital signature | Confidentiality |

| Hash | લંબાઈ | સ્થિતિ |
|---|---|---|
| **MD5** | **128 bit** | **તૂટેલું** |
| **SHA-1** | **160 bit** | **તૂટેલું** (2017) |
| **SHA-256** (SHA-2) | **256 bit** | સુરક્ષિત |
| **SHA-3** | 224–512 | નવું (Keccak, 2015) |

- **ગુણ:** નક્કી લંબાઈ · એકસરખું input → એકસરખું output · **Avalanche** (એક અક્ષર બદલો → આખું બદલાય) · **Collision resistant** (બે જુદા ડેટાની સરખી છાપ શોધવી અશક્ય).
- **પાસવર્ડ માટે:** ધીમો hash — **bcrypt, Argon2, PBKDF2** + **Salt** (દરેક માટે જુદો random ટુકડો → rainbow table નકામું). **Pepper** = સર્વર પરનું ગુપ્ત.
- **HMAC** = hash + ચાવી → અખંડતા **અને** મોકલનાર.

### 4. ક્યાં કયું?
- **Data at rest** (ડિસ્ક): AES-256, BitLocker · **Data in transit** (રસ્તામાં): **TLS 1.3**, IPsec · **Data in use** (RAM): Confidential computing · **End-to-End (E2EE)** = વચ્ચેની કંપની પણ ન વાંચે (WhatsApp) · **Steganography** = ફોટામાં **છુપાવવું**.
- **Kerckhoffs નો સિદ્ધાંત:** સુરક્ષા **ચાવીમાં**, algorithm ગુપ્ત રાખવામાં નહીં.
- **Quantum કમ્પ્યુટર** RSA, ECC તોડી શકે → **PQC** (ML-KEM, ML-DSA). AES-256 ટકે.
- **Harvest now, decrypt later** = ડેટા **આજે ચોરી રાખો**, quantum આવે ત્યારે ખોલો → એટલે PQC **અત્યારથી** જોઈએ.

## ટ્રિક
- **S = Single (Symmetric એક ચાવી), A = A Pair (Asymmetric બે).**
- **"મેળવનારની Public = તાળું; મારી Private = સહી".**
- લંબાઈ: **MD5 128, SHA-1 160, SHA-256 → 256.**
- AES round: **128→10, 192→12, 256→14** (દર વખતે +2).
- "**ચાવી આપ-લે**" → Diffie–Hellman. "**પાસવર્ડ સાચવવા**" → Hash + Salt.

## ઉદાહરણ
**ઉદાહરણ 1:** 10 જણ, દરેક જોડી ગુપ્ત વાત કરે. ચાવી? → Symmetric: 10 × 9 ÷ 2 = **45**; Asymmetric: **20**

**ઉદાહરણ 2 (RSA નાનું):** p = 3, q = 11 → n = 33, φ = 2 × 10 = 20. e = 7, d = 3 (7 × 3 = 21 ≡ 1 mod 20). સંદેશ 4 → 4⁷ = 16384 mod 33 = **16**. ખોલો: 16³ = 4096 mod 33 = **4** ✔

**ઉદાહરણ 3 (Diffie–Hellman):** p = 23, g = 5. ખાનગી 4 અને 3. મોકલે: 5⁴ mod 23 = **4**, 5³ mod 23 = **10**. બંનેની ચાવી: 10⁴ mod 23 = 4³ mod 23 = **18** ✔

**ઉદાહરણ 4:** SHA-256("Gujarat") = 0fbdfdab…, SHA-256("gujarat") = 866e67fd… — એક અક્ષર નાનો થયો ને 256 માંથી **121 bit** બદલાયા. ગુણ? → **Avalanche effect**

**ઉદાહરણ 5:** Caesar (+3): GUJARAT → **JXMDUDW**
