---
title_gu: VPN (Virtual Private Network)
title_en: "VPN: Introduction"
section: ta-networks
order: 11
marks_weight: 3
---

## આ શું છે?
- **VPN (Virtual Private Network)** = જાહેર ઇન્ટરનેટ પર બનાવેલી **ખાનગી સુરંગ (Tunnel)**. બહારનો જુએ કે "કંઈક જાય છે", પણ **અંદર શું છે તે ન જુએ**.
- જાહેર રસ્તા પર **બંધ કાચની સરકારી ગાડી** જેવું.
- ઉપયોગ: ઘરેથી કચેરીનું નેટવર્ક વાપરવું, બે શહેરની કચેરી જોડવી, જાહેર Wi-Fi પર સુરક્ષા.

## નિયમ
### 1. VPN શું કરે? — 3 કામ
1. **Tunneling** = packet ને બીજા packet ની **અંદર** મૂકવું (Encapsulation).
2. **Encryption** = કોઈ વાંચી ન શકે (**AES-256**).
3. **Authentication** = બંને છેડા સાચા છે.
- સાથે: તમારો **IP છુપાય**, VPN સર્વરનો IP દેખાય.

### 2. પ્રકાર (ખાસ)

| | **Remote Access VPN** | **Site-to-Site VPN** |
|---|---|---|
| કોણ જોડાય | **એક માણસ** ↔ કચેરી | **બે કચેરી** (આખું નેટવર્ક) |
| Software | દરેક PC માં **VPN client** | ફક્ત બંને **router/firewall** માં |
| ઉદાહરણ | ઘરેથી કામ | ગાંધીનગર ↔ સુરત કચેરી |
| ક્યારે ચાલુ | જરૂર પડે ત્યારે | **હંમેશા** |

- Site-to-Site: **Intranet-based** (પોતાની શાખા) / **Extranet-based** (ભાગીદાર). **MPLS VPN** = ISP દ્વારા.

### 3. VPN Protocol

| Protocol | સ્તર | ખાસિયત |
|---|---|---|
| **PPTP** | 2 | સૌથી **જૂનું, અસુરક્ષિત** — ન વાપરો (port 1723) |
| **L2TP / IPsec** | 2 + 3 | L2TP પોતે encrypt **ન કરે** → IPsec સાથે |
| **IPsec** | **3** | સૌથી વપરાતું site-to-site |
| **SSL/TLS VPN** | 4–7 | **બ્રાઉઝરથી** પણ ચાલે (443) |
| **OpenVPN** | | open-source, TLS |
| **WireGuard** | 3 | **નવું, હળવું, ઝડપી** (ફક્ત UDP) |
| **IKEv2** | | મોબાઇલ માટે સારું (નેટવર્ક બદલાય તો પણ ચાલે) |

### 4. IPsec ના ભાગ

| ભાગ | કામ |
|---|---|
| **AH** (Authentication Header) | સાચું + બદલાયું નથી; **encryption નહીં** |
| **ESP** (Encapsulating Security Payload) | **encryption** + authentication |
| **IKE** | key ની આપ-લે |

| **Transport mode** | **Tunnel mode** |
|---|---|
| ફક્ત **payload** encrypt | **આખું packet** encrypt + નવું header |
| Host ↔ Host | **Site ↔ Site (VPN)** |

### 5. ફાયદા, ખામી અને ભારત
- **ફાયદા:** સુરક્ષા, ગોપનીયતા, ભાડાની લાઇન કરતાં **સસ્તું**. **ખામી:** ઝડપ થોડી ઘટે, VPN કંપની પર ભરોસો, એક વાર અંદર → બધું ખુલ્લું (→ **ZTNA / Zero Trust** નો વિચાર).
- **CERT-In (28 એપ્રિલ 2022):** VPN આપનારે વપરાશકર્તાનાં નામ, IP, સંપર્ક **5 વર્ષ** સાચવવાં. (કંપનીના **પોતાના** કર્મચારી માટેના VPN ને આ લાગુ નથી.)
- VPN **વાપરવું ગેરકાયદે નથી**, પણ તેનાથી ગુનો કરવો ગુનો છે.
- **VPN ≠ સંપૂર્ણ અનામી**; **VPN ≠ antivirus**. **Split tunneling** = ફક્ત કચેરીનો ટ્રાફિક VPN માંથી.

## ટ્રિક
- **V-P-N = "વ્યક્તિગત પાઇપ નેટવર્કમાં"** — સુરંગ + તાળું + ઓળખ.
- **AH = "A for Authentic" (ફક્ત સાચું), ESP = "E for Encrypt".**
- **Transport = સામાન ઢાંકો; Tunnel = આખી ગાડી ઢાંકો.**
- PPTP → "જૂનું, અસુરક્ષિત"; WireGuard → "નવું, ઝડપી".

## ઉદાહરણ
**ઉદાહરણ 1:** અધિકારી ઘરેથી કચેરીની ફાઇલ જુએ છે. કયો VPN? → **Remote Access**

**ઉદાહરણ 2:** 33 જિલ્લા કચેરી ગાંધીનગર સાથે કાયમ જોડવી. → **Site-to-Site (IPsec Tunnel mode)**

**ઉદાહરણ 3:** IPsec માં encryption કોણ આપે? → **ESP** (AH નહીં)

**ઉદાહરણ 4:** એરપોર્ટના મફત Wi-Fi પર બેંકનું કામ. સૌથી સારું? → પોતાનો મોબાઇલ ડેટા, નહીં તો **VPN + HTTPS**
