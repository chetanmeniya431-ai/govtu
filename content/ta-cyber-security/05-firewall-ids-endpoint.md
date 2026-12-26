---
title_gu: ફાયરવોલ, IDS/IPS, VPN અને Endpoint Security
title_en: Firewalls, IDS/IPS, VPN and Endpoint Security (EDR)
section: ta-cyber-security
order: 5
marks_weight: 5
---

## આ શું છે?
- **Firewall (ફાયરવોલ)** = નેટવર્કનો **ચોકીદાર** — યાદી પ્રમાણે કોને આવવા-જવા દેવા.
- **IDS** = **CCTV + એલાર્મ** — ચોર દેખાય તો **ચેતવે**. **IPS** = **રોકે પણ ખરો**.
- **VPN** = જાહેર રસ્તામાં **ખાનગી ટનલ**.
- **Endpoint** = નેટવર્કના છેડે રહેલું સાધન (laptop, ફોન, સર્વર). **EDR** = દરેક endpoint પર બેઠેલો **જાસૂસ + ડૉક્ટર**.

## નિયમ
### 1. Firewall ના પ્રકાર

| પ્રકાર | શું જુએ | OSI |
|---|---|---|
| **Packet filtering** (Stateless) | IP, port — દરેક પૅકેટ અલગ | 3–4 |
| **Stateful inspection** | **ચાલુ connection યાદ** રાખે | 3–4 |
| **Proxy / Application gateway** | વચ્ચે બેસી content જુએ | 7 |
| **NGFW** (Next-Gen) | Stateful + **એપ ઓળખ + IPS + TLS તપાસ** | 3–7 |
| **WAF** | **ફક્ત વેબ** — SQL injection, XSS | 7 |
| **Host-based** | એક મશીન પર (Windows Defender Firewall) | |
| **Cloud / FWaaS** | cloud માં (Security Group) | |

- **નિયમ ઉપરથી નીચે** વંચાય, પહેલો મળે તે લાગુ; છેલ્લે **Default Deny / Implicit deny** (જે લખ્યું નથી તે બંધ).
- **DMZ** = અંદર અને બહાર **વચ્ચેનો** વિસ્તાર — વેબ/મેલ સર્વર ત્યાં. **Bastion host / Jump server** = admin માટે એક જ મજબૂત દરવાજો.

### 2. IDS vs IPS

| | **IDS** | **IPS** |
|---|---|---|
| કામ | **શોધે, ચેતવે** | **શોધે અને રોકે** |
| ક્યાં | બાજુમાં (**Out-of-band**, SPAN port) | **રસ્તામાં (Inline)** |
| ભૂલ થાય તો | ખોટી ચેતવણી | **સાચો ટ્રાફિક અટકે** |

- **HIDS** (એક મશીન) / **NIDS** (આખું નેટવર્ક). સાધન: **Snort, Suricata**, OSSEC.
- **શોધવાની રીત:** **Signature-based** (જાણીતી છાપ — નવું ન પકડે) · **Anomaly-based** (સામાન્યથી જુદું — zero-day પકડે, પણ **ખોટી ચેતવણી વધુ**).

| | હુમલો છે | હુમલો નથી |
|---|---|---|
| **ચેતવણી આપી** | True Positive ✔ | **False Positive** (ખોટી બૂમ) |
| **ન આપી** | **False Negative** (સૌથી ખતરનાક) | True Negative ✔ |

- **Honeypot** = હુમલાખોરને ફસાવવા **નકલી** સર્વર · **Sandbox** = શંકાસ્પદ ફાઇલ અલગ ડબ્બામાં ચલાવી જોવી · **NAC** = નેટવર્કમાં જોડાતાં પહેલાં સાધનની તપાસ · **DLP** = ડેટા બહાર જતો રોકે · **UTM** = બધું એક box માં.

### 3. VPN

| | **Remote Access VPN** | **Site-to-Site VPN** |
|---|---|---|
| કોણ | એક કર્મચારી → ઑફિસ | ઑફિસ ↔ ઑફિસ |

- Protocol: **IPsec** (AH = અખંડતા; **ESP = ગુપ્તતા + અખંડતા**; IKE = ચાવી; mode: **Transport** (ફક્ત payload), **Tunnel** (આખું પૅકેટ)), **SSL/TLS VPN**, **WireGuard** (ઝડપી, નવું), OpenVPN, L2TP; **PPTP — અસુરક્ષિત**.
- **Split tunnel** = ઑફિસનું જ VPN થી, બાકી સીધું. ખામી: એક વાર અંદર → આખું નેટવર્ક → તેથી **Zero Trust (ZTNA)**.

### 4. Endpoint Security

| | કામ |
|---|---|
| **Antivirus (AV)** | જાણીતી signature |
| **NGAV** | AI, વર્તન |
| **EDR** (Endpoint Detection & Response) | સતત નોંધ, **શોધ + તપાસ + અલગ પાડવું** |
| **XDR** | Endpoint + નેટવર્ક + ઈમેલ + cloud **એકસાથે** |
| **MDR** | બહારની કંપની 24×7 સંભાળે |
| **MDM / UEM** | ફોન-સાધનની નીતિ |
| **Disk encryption** | BitLocker, FileVault |
| **Patch management** | સમયસર update |
| **Application whitelisting** | માન્ય એપ જ |

## ટ્રિક
- **IDS = D for Detect; IPS = P for Prevent.**
- **WAF = Web ની જ; NGFW = બધું.**
- **False Negative = ચોર આવ્યો, એલાર્મ ન વાગ્યો** → સૌથી ખરાબ.
- **EDR = "એક સાધન", XDR = "eXtended — બધું".**
- Firewall ની છેલ્લી લીટી હંમેશા **Deny all**.

## ઉદાહરણ
**ઉદાહરણ 1:** SQL injection રોકવા કયું? → **WAF**

**ઉદાહરણ 2:** નિયમ: (1) Allow 443 any; (2) Deny 10.0.0.5 any; (3) Deny all. 10.0.0.5 થી port 443? → પહેલો નિયમ → **Allow** (ક્રમ ખોટો; Deny ઉપર જોઈએ)

**ઉદાહરણ 3:** IDS એ 200 ચેતવણી આપી, 150 ખોટી. False positive? → **150** (75%)

**ઉદાહરણ 4:** laptop માં malware, SOC એ દૂરથી તેને નેટવર્કથી અલગ કર્યું. → **EDR**

**ઉદાહરણ 5:** નવો, ક્યારેય ન જોયેલો હુમલો કઈ રીત પકડે? → **Anomaly-based**
