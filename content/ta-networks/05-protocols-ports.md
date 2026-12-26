---
title_gu: પ્રોટોકૉલ અને Port નંબર
title_en: Common Protocols and Port Numbers
section: ta-networks
order: 5
marks_weight: 5
---

## આ શું છે?
- **Protocol (પ્રોટોકૉલ)** = વાત કરવાના **નક્કી નિયમ**. ફોન પર "હેલો" થી શરૂ, "આવજો" થી પૂરું.
- **Port (પોર્ટ)** = એક જ કમ્પ્યુટરમાં **કઈ સેવા** — એક ઇમારત (IP) નો **રૂમ નંબર**. રૂમ 80 = વેબ, રૂમ 25 = ઈમેલ.
- **Socket = IP + Port**: `10.0.0.5:443`.

## નિયમ
### 1. Port નંબર (ગોખવું જ પડે)

| Port | Protocol | કામ | TCP/UDP |
|---|---|---|---|
| **20, 21** | **FTP** | ફાઇલ (20 = data, 21 = control) | TCP |
| **22** | **SSH / SFTP** | **સુરક્ષિત** remote login | TCP |
| **23** | **Telnet** | remote login — **અસુરક્ષિત** (સાદું લખાણ) | TCP |
| **25** | **SMTP** | ઈમેલ **મોકલવો** | TCP |
| **53** | **DNS** | નામ → IP | **UDP** (+TCP) |
| **67, 68** | **DHCP** | આપમેળે IP (67 = server, 68 = client) | UDP |
| 69 | TFTP | સાદી ફાઇલ | UDP |
| **80** | **HTTP** | વેબ | TCP |
| **110** | **POP3** | ઈમેલ **ઉતારવો** | TCP |
| 123 | NTP | સમય | UDP |
| **143** | **IMAP** | ઈમેલ સર્વર પર જ | TCP |
| 161, 162 | SNMP | નેટવર્ક દેખરેખ | UDP |
| 389 / 636 | LDAP / LDAPS | Directory | TCP |
| **443** | **HTTPS** | સુરક્ષિત વેબ | TCP (HTTP/3: UDP) |
| 445 | SMB | Windows ફાઇલ | TCP |
| 465, 587 | SMTPS, Submission | સુરક્ષિત ઈમેલ | TCP |
| 993, 995 | IMAPS, POP3S | સુરક્ષિત | TCP |
| 1433 | SQL Server | | TCP |
| 1521 | Oracle | | TCP |
| **3306** | **MySQL** | | TCP |
| **3389** | **RDP** | Windows Remote Desktop | TCP |
| 5432 | PostgreSQL | | TCP |

**Port ની વહેંચણી (0–65535):** **Well-known 0–1023** · **Registered 1024–49151** · **Dynamic/Private 49152–65535**. કુલ = 2¹⁶ = 65,536.

### 2. સુરક્ષિત જોડી

| અસુરક્ષિત | સુરક્ષિત |
|---|---|
| HTTP (80) | **HTTPS** (443) — **TLS** |
| Telnet (23) | **SSH** (22) |
| FTP (21) | **SFTP** (22) / FTPS (990) |
| SMTP (25) | SMTP + TLS (587/465) |
| SNMPv1/v2 | **SNMPv3** |

### 3. બીજા અગત્યના

| Protocol | કામ | સ્તર |
|---|---|---|
| **ICMP** | ભૂલ-સંદેશ; **ping**, **traceroute** | 3 |
| **ARP** | IP → MAC | 2–3 |
| **IGMP** | Multicast જૂથ | 3 |
| **TLS** (જૂનું SSL) | એન્ક્રિપ્શન; હાલ **TLS 1.3** (RFC 8446, 2018) | 4–7 |
| **RTP / SIP** | અવાજ-વીડિયો / કૉલ શરૂ | 7 |
| **MQTT, CoAP** | IoT | 7 |
| **OSPF, BGP, RIP** | Routing | 3 |
| **PPP** | બે સાધન સીધાં | 2 |

### 4. FTP vs HTTP; SSH
- FTP = **બે જોડાણ** (control + data), login · HTTP = એક, stateless.
- SSH = remote terminal + ફાઇલ + tunnel, એન્ક્રિપ્ટેડ.

### 5. તપાસવાના આદેશ

| આદેશ | કામ |
|---|---|
| `ping` | પહોંચે છે? (ICMP) |
| `tracert` / `traceroute` | વચ્ચે કયાં router |
| `ipconfig` / `ip a` | મારો IP |
| `nslookup` / `dig` | DNS તપાસ |
| `netstat` / `ss` | ખુલ્લા port, જોડાણ |
| `arp -a` | IP–MAC ની યાદી |

## ટ્રિક
- **20-21 ફાઇલ, 22 સુરક્ષિત, 23 ખુલ્લું, 25 મોકલો, 53 નામ, 80 વેબ, 110 ઉતારો, 143 રાખો, 443 તાળું.**
- **SMTP = Sending Mail To People (મોકલવું)**; POP/IMAP = **લેવું**.
- **S ઉમેરાય = Secure**: HTTPS, SFTP, IMAPS.
- **DNS, DHCP → UDP.** "ભરોસો" → TCP.

## ઉદાહરણ
**ઉદાહરણ 1:** `https://` સાઇટ કયા port પર? → **443**

**ઉદાહરણ 2:** Linux સર્વર દૂરથી સુરક્ષિત રીતે સંભાળવું. Telnet કે SSH? Port? → **SSH, 22**

**ઉદાહરણ 3:** `ping 8.8.8.8` ચાલે પણ `ping google.com` ન ચાલે. ખામી? → **DNS**

**ઉદાહરણ 4:** Firewall માં port 3306 બહારથી ખુલ્લો. જોખમ? → **MySQL** ડેટાબેઝ ઇન્ટરનેટ પર → બંધ કરો
