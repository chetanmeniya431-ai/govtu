---
title_gu: Wi-Fi સિક્યોરિટી અને ઝીરો ટ્રસ્ટ
title_en: Wi-Fi Security (WEP to WPA3) and Zero Trust
section: ta-cyber-security
order: 6
marks_weight: 5
---

## આ શું છે?
- **Wi-Fi Security** — તરંગ દીવાલની **બહાર પણ** જાય, તેથી કોઈ પણ સાંભળી શકે → એન્ક્રિપ્શન જરૂરી.
- **Zero Trust (ઝીરો ટ્રસ્ટ)** = **"Never trust, always verify"** — કોઈ પર **આપમેળે** વિશ્વાસ નહીં, અંદરના માણસ પર પણ નહીં. જૂની રીત: કિલ્લો — દરવાજો વટાવ્યો એટલે આખો મહેલ ખુલ્લો. નવી રીત: **દરેક રૂમે** ઓળખકાર્ડ.

## નિયમ
### 1. Wi-Fi સુરક્ષાનો વિકાસ (ખાસ)

| | વર્ષ | એન્ક્રિપ્શન | સ્થિતિ |
|---|---|---|---|
| **WEP** | 1999 | **RC4**, 24-bit IV | **મિનિટમાં તૂટે** |
| **WPA** | 2003 | RC4 + **TKIP** | કામચલાઉ, જૂનું |
| **WPA2** | 2004 | **AES-CCMP** (802.11i) | ચાલે; **KRACK** (2017) ખામી |
| **WPA3** | **2018** | **SAE** (Dragonfly), Enterprise 192-bit | **સૌથી સુરક્ષિત** |

- **WPA3 ના ફાયદા:** **SAE** → offline dictionary હુમલો ન થાય · **Forward Secrecy** (જૂની વાત પાછળથી ન ખૂલે) · **PMF** ફરજિયાત (deauth રોકે) · **OWE / Enhanced Open** (પાસવર્ડ વગરના Wi-Fi માં પણ એન્ક્રિપ્શન).
- **Personal (PSK)** = બધાનો એક પાસવર્ડ (ઘર) · **Enterprise (802.1X + RADIUS)** = **દરેકનો પોતાનો login** (ઑફિસ).

### 2. Wi-Fi હુમલા અને બચાવ

| હુમલો | શું |
|---|---|
| **Evil Twin** | **સરખા નામનું નકલી** Wi-Fi ("Airport_Free") |
| **Rogue AP** | ઑફિસમાં મંજૂરી વગરનું router |
| **Deauthentication** | connection તોડાવવું |
| **Wardriving** | ફરીને ખુલ્લાં Wi-Fi શોધવાં |
| **WPS PIN** | 8 અંકનો PIN સહેલાઈથી તૂટે → **WPS બંધ કરો** |

- **ઘરનું router:** default **admin પાસવર્ડ બદલો**, WPA3/WPA2-AES, WPS બંધ, firmware update, **Guest network અલગ**. SSID છુપાવવું અને MAC filter — **સાચી સુરક્ષા નથી**.
- **જાહેર Wi-Fi:** બેંક નહીં, HTTPS જુઓ, VPN, Auto-connect બંધ.

### 3. Zero Trust — 3 સિદ્ધાંત
1. **Verify explicitly** — દરેક વખતે ઓળખ, સાધન, જગ્યા, જોખમ ચકાસો.
2. **Least privilege** — ઓછામાં ઓછો હક, થોડા સમય માટે (Just-in-Time).
3. **Assume breach** — માની લો કે હુમલાખોર **અંદર છે જ** → **Micro-segmentation** (નાના ભાગ), બધું એન્ક્રિપ્ટ, નોંધ.

### 4. ભાગ (NIST SP 800-207, 2020)

| ભાગ | કામ |
|---|---|
| **Policy Engine (PE)** | **નિર્ણય** — આપવું કે નહીં |
| **Policy Administrator (PA)** | રસ્તો ખોલે/બંધ કરે |
| **Policy Enforcement Point (PEP)** | **દરવાજો** — અમલ |

- PE + PA = **PDP (Policy Decision Point)**.
- **5 સ્તંભ (CISA):** Identity, Devices, Networks, Applications & Workloads, Data.
- શબ્દ આપ્યો: **John Kindervag** (Forrester, 2010). Google નું **BeyondCorp**.

| | **VPN (જૂની રીત)** | **ZTNA (Zero Trust Network Access)** |
|---|---|---|
| મળે | **આખું નેટવર્ક** | **ફક્ત એક એપ** |
| ચકાસણી | એક વાર, શરૂઆતમાં | **સતત** |
| સાધનની તપાસ | સામાન્ય રીતે નહીં | હા |

- **SASE** = નેટવર્ક + સુરક્ષા (SD-WAN + ZTNA + SWG + CASB + FWaaS) cloud થી.
- **Lateral movement** = એક મશીનથી બીજા પર ફેલાવું → micro-segmentation રોકે.

## ટ્રિક
- **W-E-P = "Weak Encryption Protocol" યાદ રાખો** (સાચું નામ Wired Equivalent Privacy).
- **WPA2 = AES, WPA3 = SAE** (અક્ષરો જ આડાઅવળા!).
- Zero Trust = **"દરેક રૂમે ઓળખકાર્ડ"**; 3 સિદ્ધાંત **V-L-A** (Verify, Least, Assume).
- PEP = **P**raveshdwar (દરવાજો); PE = મગજ.

## ઉદાહરણ
**ઉદાહરણ 1:** ઑફિસમાં દરેક કર્મચારીએ પોતાના ID થી Wi-Fi. → **WPA2/WPA3-Enterprise (802.1X + RADIUS)**

**ઉદાહરણ 2:** કૅફેમાં "Cafe_WiFi" નામનાં બે નેટવર્ક, એક હેકરનું. → **Evil Twin**

**ઉદાહરણ 3:** કર્મચારી ઑફિસની અંદરથી છે, તો પણ MFA અને સાધનની તપાસ. કયો સિદ્ધાંત? → **Zero Trust — Verify explicitly**

**ઉદાહરણ 4:** એક laptop પર malware આવ્યું, પણ બીજા વિભાગ સુધી ન પહોંચ્યું. કારણ? → **Micro-segmentation**
