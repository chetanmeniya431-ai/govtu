---
title_gu: DNS, DHCP અને NAT
title_en: DNS, DHCP and NAT
section: ta-networks
order: 8
marks_weight: 5
---

## આ શું છે?
- **DNS (Domain Name System)** = ઇન્ટરનેટની **ફોનબુક**: નામ `gujarat.gov.in` → નંબર (IP). આપણને નામ યાદ રહે, કમ્પ્યુટરને નંબર જોઈએ.
- **DHCP (Dynamic Host Configuration Protocol)** = હોટેલનું **રિસેપ્શન**: આવો એટલે આપમેળે રૂમ નંબર (IP) મળે, જાઓ એટલે પાછો.
- **NAT (Network Address Translation)** = કચેરીનો **એક મુખ્ય ફોન નંબર**: અંદર 200 એક્સટેન્શન (Private IP), બહાર એક જ નંબર (Public IP) દેખાય.

## નિયમ
### 1. DNS કેવી રીતે શોધે?
**Browser cache → OS cache / hosts file → Recursive Resolver (ISP / 8.8.8.8) → Root server (.) → TLD server (.in) → Authoritative server → IP પાછો**

- **13 Root server** નામ (A–M), anycast થી દુનિયામાં સેંકડો નકલ · **TTL** = કેટલી વાર cache રાખવું.
- **Recursive query** = "મને અંતિમ જવાબ લાવી આપો" · **Iterative** = "મને ખબર નથી, એને પૂછો".

**DNS Records (ખાસ):**

| Record | કામ |
|---|---|
| **A** | નામ → **IPv4** |
| **AAAA** | નામ → **IPv6** |
| **CNAME** | નામ → બીજું નામ (ઉપનામ) |
| **MX** | **ઈમેલ** સર્વર |
| **NS** | આ domain નો DNS સર્વર |
| **PTR** | **IP → નામ** (Reverse) |
| **TXT** | લખાણ — **SPF, DKIM, DMARC** (ઈમેલ સુરક્ષા) |
| **SOA** | domain ની મૂળ માહિતી |

- **Domain નું વૃક્ષ:** `www` . `gsssb` . `gujarat` . `gov` . `in` → જમણેથી: **TLD** `.in` (**ccTLD**), `.gov.in` (સરકારી, NIC), `.com/.org` (gTLD). ભારત: **NIXI** (.in, 2003 થી). ભારતીય ભાષામાં `.ભારત`.
- **Port 53** (UDP; મોટો જવાબ/zone transfer TCP). સુરક્ષા: **DNSSEC** (સહી), **DoH / DoT** (એન્ક્રિપ્ટેડ). હુમલા: **DNS Spoofing / Cache poisoning**, DNS amplification DDoS.

### 2. DHCP — DORA (4 પગલાં, અગત્યનું)

| પગલું | કોણ | અર્થ |
|---|---|---|
| **D — Discover** | Client → બધાને | "કોઈ DHCP છે?" |
| **O — Offer** | Server | "આ IP લઈ લે" |
| **R — Request** | Client | "હા, એ જ જોઈએ" |
| **A — Acknowledge** | Server | "તારો, આટલા સમય (**Lease**) માટે" |

- આપે: **IP + Subnet mask + Default gateway + DNS**. Port **67 (server), 68 (client)**, UDP.
- **Reservation** = નક્કી MAC ને હંમેશા એ જ IP (પ્રિન્ટર) · **Scope** = IP ની મર્યાદા · **Exclusion** = ન આપવાના IP.
- ન મળે → **169.254.x.x (APIPA)**. બીજા subnet માં → **DHCP Relay Agent**. હુમલો: **Rogue DHCP**, DHCP starvation → ઉપાય: DHCP Snooping.

### 3. NAT ના પ્રકાર

| પ્રકાર | અર્થ | ક્યાં |
|---|---|---|
| **Static NAT** | 1 private ↔ 1 public, **કાયમી** | વેબ સર્વર |
| **Dynamic NAT** | public IP ના **pool** માંથી | |
| **PAT / NAT Overload** | **ઘણા private ↔ 1 public**, જુદા **port** થી | **ઘરનું Wi-Fi** |

| Inside | Public |
|---|---|
| 192.168.1.5 : 5001 | 103.10.20.30 : 40001 |
| 192.168.1.6 : 5001 | 103.10.20.30 : **40002** |

- **ફાયદા:** IPv4 બચે, અંદરનાં સરનામાં છુપાય. **ખામી:** end-to-end જોડાણ તૂટે, VoIP/ગેમમાં તકલીફ. **Port forwarding** = બહારથી અંદરના સર્વર સુધી રસ્તો.

## ટ્રિક
- **DNS = ફોનબુક (53), DHCP = રિસેપ્શન (67/68), NAT = રિસેપ્શનનો એક નંબર.**
- **"DORA" કાર્ટૂન** → Discover, Offer, Request, Acknowledge.
- **A = IPv4, AAAA = IPv6** (ચાર ગણું → ચાર A). **MX = Mail eXchange.**
- નામથી ન ખૂલે, IP થી ખૂલે → **DNS**. 169.254 → **DHCP**.

## ઉદાહરણ
**ઉદાહરણ 1:** ઈમેલ કયા સર્વર પર જવો તે કયો record કહે? → **MX**

**ઉદાહરણ 2:** કચેરીમાં 300 PC, એક જ Public IP. શું વપરાય છે? → **PAT (NAT Overload)**

**ઉદાહરણ 3:** DHCP માં Offer પછીનું પગલું? → **Request**

**ઉદાહરણ 4:** `www.example.in` નું IP 1 કલાકમાં બદલાયું, પણ કેટલાકને જૂનું જ દેખાય. કેમ? → **DNS cache (TTL)** પૂરો થયો નથી
