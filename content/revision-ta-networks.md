---
title_gu: કમ્પ્યુટર નેટવર્ક્સ — છેલ્લી રિવિઝન
title_en: Networks — Last-minute Revision
---

દરેક પ્રકરણના મુખ્ય મુદ્દા અને ટ્રિક, એક જ પાના પર. કંઈ યાદ ન આવે તો પ્રકરણનું શીર્ષક દબાવી આખું પાનું વાંચો.

### 1. [નેટવર્કના પ્રકાર અને ટોપોલોજી](/ta-networks/network-types-topologies)

|  | પૂરું નામ | વિસ્તાર | ઉદાહરણ |
|---|---|---|---|
| **BAN** | Body Area | શરીર | Smart watch |
| **PAN** | Personal Area | ~10 m | **Bluetooth** |
| **LAN** | **Local Area** | ઓરડો, ઇમારત (~1 km) | કચેરી, શાળા |
| **CAN** | Campus Area | કૉલેજ, સચિવાલય |  |
| **MAN** | **Metropolitan Area** | **શહેર** | Cable TV, શહેર Wi-Fi |
| **WAN** | **Wide Area** | દેશ, દુનિયા | **ઇન્ટરનેટ, GSWAN**, બેંક |
| **SAN** | **Storage Area** | data centre | સર્વર ↔ સ્ટોરેજ |

| ટોપોલોજી | કેવી | ફાયદો | ખામી |
|---|---|---|---|
| **Bus** | એક મુખ્ય cable, છેડે **Terminator** | સસ્તું | cable તૂટે → **બધું બંધ**; ટકરાવ |
| **Star** | બધા વચ્ચેના **Switch/Hub** સાથે | **સૌથી વપરાતું**; એક cable તૂટે તો એક જ બંધ | **Switch બગડે → બધું બંધ** |
| **Ring** | ગોળ; **Token** ફરે | ટકરાવ નહીં | એક તૂટે → અટકે (Dual ring ઉપાય: જૂનું **FDDI** — fiber, 100 Mbps) |
| **Mesh** | દરેક દરેક સાથે | **સૌથી ભરોસાપાત્ર** | **સૌથી મોંઘું** |
| **Tree** | Star નું વૃક્ષ | વિસ્તારી શકાય | મૂળ તૂટે → ભાગ બંધ |
| **Hybrid** | બે કે વધુ ભેગી | લવચીક | જટિલ |

- **P < L < M < W** — "**પર્સ, લાઇબ્રેરી, મહાનગર, વિશ્વ**".
- **Star = કેન્દ્ર પડે તો બધું; Mesh = કંઈ ન પડે (પણ મોંઘું); Bus = મુખ્ય cable; Ring = Token.**
- હાલ ઓફિસમાં વપરાતી: **Physical Star**. Logical bus/star — Switch પર આધાર.
- Mesh cable: હાથ મિલાવવાનો પ્રશ્ન = n(n−1)/2.

### 2. [નેટવર્કનાં સાધનો (NIC, Switch, Router …)](/ta-networks/network-devices)

| સાધન | OSI સ્તર | કામ | શું જુએ |
|---|---|---|---|
| **NIC** (Network Interface Card) | 1–2 | PC ને નેટવર્ક સાથે જોડે; **MAC address** અહીં | — |
| **Repeater** | **1** | નબળું સિગ્નલ **ફરી મજબૂત** કરે | bit |
| **Hub** | **1** | આવેલું **બધાને** મોકલે (Broadcast) — મૂર્ખ | bit |
| **Bridge** | **2** | **બે LAN** જોડે/ભાગ પાડે | MAC |
| **Switch** | **2** (L3 switch પણ) | **ફક્ત જેને જોઈએ તેને** — બુદ્ધિશાળી | **MAC** |
| **Router** | **3** | **જુદાં નેટવર્ક** જોડે, રસ્તો શોધે | **IP** |
| **Gateway** | **બધાં (7 સુધી)** | **જુદા protocol** વાળાં નેટવર્ક વચ્ચે અનુવાદ |  |
| **Modem** | 1 | **Digital ↔ Analog** (MOdulator–DEModulator) |  |
| **Wi-Fi Access Point** | 2 | wire વગર LAN સાથે જોડે |  |
| **Firewall** | 3–7 | નિયમ પ્રમાણે ટ્રાફિક **રોકે** | IP, port, content |

|  | **Hub** | **Switch** | **Router** |
|---|---|---|---|
| સ્તર | 1 | 2 | 3 |
| મોકલે | બધાને | ચોક્કસ port | જુદા નેટવર્કમાં |
| **Collision domain** | **1** (બધાનો એક) | **દરેક port અલગ** | દરેક port અલગ |
| **Broadcast domain** | 1 | **1** (VLAN વગર) | **દરેક port અલગ** |
| Duplex | Half | **Full** | Full |
| સુરક્ષા | ઓછી | સારી | વધુ |

- સ્તર યાદ: **"R-H 1, B-S 2, R 3, G બધાં"** — **R**epeater-**H**ub, **B**ridge-**S**witch, **R**outer, **G**ateway.
- **Hub = માઇક (બધા સાંભળે); Switch = ફોન (એક સાંભળે).**
- **Router = Broadcast રોકે; Switch = Collision રોકે.**
- "**જુદા protocol**" → **Gateway**. "**જુદા નેટવર્ક**" → **Router**.

### 3. [ટ્રાન્સમિશન મીડિયા અને ડેટા ટ્રાન્સમિશન](/ta-networks/transmission-media)

|  | **Twisted Pair** | **Coaxial** | **Optical Fiber** |
|---|---|---|---|
| શું વહે | વીજળી | વીજળી | **પ્રકાશ** |
| બનાવટ | તાંબાના વળ આપેલા જોડા | વચ્ચે તાંબું, ઉપર જાળી | **કાચ/પ્લાસ્ટિક** |
| ઝડપ | 10 Mbps – 40 Gbps | મધ્યમ | **સૌથી વધુ** (Tbps) |
| અંતર | **100 m** | ~500 m | **અનેક km** |
| ભાવ | **સૌથી સસ્તું** | મધ્યમ | મોંઘું |
| દખલ (EMI) | થાય | ઓછી | **નહીં** |
| Connector | **RJ45** | BNC, F-type | **SC, LC, ST** |
| ઉદાહરણ | LAN, ટેલિફોન (RJ11) | Cable TV | BharatNet, સબમરીન |

|  | અર્થ | ઉદાહરણ |
|---|---|---|
| **Simplex** | એક જ દિશા | Radio, Keyboard, TV |
| **Half duplex** | બંને, પણ **વારાફરતી** | **Walkie-talkie**, Hub |
| **Full duplex** | બંને **સાથે** | **ટેલિફોન**, Switch |

- **ઝડપ + અંતર + દખલ નહીં → Fiber. સસ્તું + LAN → UTP. Cable TV → Coaxial.**
- **Walkie-Talkie = Half ("ઓવર" બોલવું પડે); ફોન = Full; રેડિયો = Simplex.**
- bit અને Byte: **"Mbps ÷ 8 = MB/s"**.
- **S**ingle-mode = **S**uper દૂર.

### 4. [OSI અને TCP/IP મોડેલ](/ta-networks/osi-tcp-ip)

| # | સ્તર | કામ | ડેટાનું નામ (PDU) | Protocol / સાધન |
|---|---|---|---|---|
| **7** | **Application** | વપરાશકર્તાની સેવા | Data | HTTP, FTP, SMTP, DNS |
| **6** | **Presentation** | **રૂપાંતર, Encryption, Compression** | Data | JPEG, ASCII, (TLS) |
| **5** | **Session** | વાતચીત **શરૂ-ચાલુ-બંધ** | Data | NetBIOS, RPC |
| **4** | **Transport** | **છેડેથી છેડે (End-to-end)**, port, ભરોસો | **Segment** (TCP) / Datagram (UDP) | **TCP, UDP** |
| **3** | **Network** | **રસ્તો (Routing)**, IP address | **Packet** | **IP, ICMP**, Router |
| **2** | **Data Link** | **node થી node**, MAC, ભૂલ શોધ | **Frame** | Ethernet, PPP, **Switch** |
| **1** | **Physical** | **bit** ને સિગ્નલમાં | **Bit** | Cable, **Hub**, Repeater |

- નીચેથી ઉપર: **"P-D-N-T-S-P-A" → "Please Do Not Throw Sausage Pizza Away"**. ઉપરથી: "**All People Seem To Need Data Processing**".
- ગુજરાતીમાં: **"ભૌતિક – કડી – નેટવર્ક – વાહન – સત્ર – રજૂઆત – ઉપયોગ"**.
- PDU ઉપરથી: **"D-S-P-F-B" (Data, Segment, Packet, Frame, Bit)**.
- **Encryption/Compression → Presentation (6). Routing → 3. MAC → 2. Port → 4.**

### 5. [પ્રોટોકૉલ અને Port નંબર](/ta-networks/protocols-ports)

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

- **20-21 ફાઇલ, 22 સુરક્ષિત, 23 ખુલ્લું, 25 મોકલો, 53 નામ, 80 વેબ, 110 ઉતારો, 143 રાખો, 443 તાળું.**
- **SMTP = Sending Mail To People (મોકલવું)**; POP/IMAP = **લેવું**.
- **S ઉમેરાય = Secure**: HTTPS, SFTP, IMAPS.
- **DNS, DHCP → UDP.** "ભરોસો" → TCP.

### 6. [IP એડ્રેસ અને સબનેટિંગ (IPv4)](/ta-networks/ip-addressing)

| Class | પહેલો octet | Default mask | Host દરેકમાં | ઉપયોગ |
|---|---|---|---|---|
| **Class A** | **1 – 126** | 255.0.0.0 (/8) | 1,67,77,214 | બહુ મોટું |
| **Class B** | **128 – 191** | 255.255.0.0 (/16) | 65,534 | મધ્યમ |
| **Class C** | **192 – 223** | 255.255.255.0 (/24) | **254** | નાનું |
| **Class D** | 224 – 239 | — | — | **Multicast** |
| **Class E** | 240 – 255 | — | — | સંશોધન |

- **Private** (ઘર/ઑફિસ; ઇન્ટરનેટ પર ન ચાલે) — RFC 1918 = **10.0.0.0/8**, **172.16.0.0/12** (172.16–172.31), **192.168.0.0/16** · **APIPA** (DHCP ન મળે ત્યારે) = **169.254.x.x** · CGNAT = 100.64.0.0/10 · Broadcast (સ્થાનિક) = 255.255.255.255 · Default route = 0.0.0.0
- Class: **"126, 191, 223"** — ત્રણ છેડા ગોખો (A ≤ 126, B ≤ 191, C ≤ 223).
- **Mask નો છેલ્લો અંક:** 128, 192, 224, 240, 248, 252 — દર વખતે અડધો ઉમેરાય.
- 169.254 દેખાય → **DHCP કામ નથી કરતું**.
- Network address માં host બિટ **બધા 0**, broadcast માં **બધા 1**.

### 7. [IPv6](/ta-networks/ipv6)

|  | **IPv4** | **IPv6** |
|---|---|---|
| કદ | **32 બિટ** (4 byte) | **128 બિટ** (16 byte) |
| લખાણ | Decimal, ટપકાં (`.`) | **Hexadecimal**, કોલન (`:`) |
| સંખ્યા | ~4.3 × 10⁹ | ~3.4 × 10³⁸ |
| Header | 20–60 byte, **checksum છે** | **40 byte નક્કી**, checksum **નથી** |
| Broadcast | છે | **નથી** → Multicast, **Anycast** |
| સુરક્ષા (IPsec) | વૈકલ્પિક | મૂળમાં જ સમાવેલું (વાપરવું ભલામણ) |
| NAT | જરૂરી | જરૂર **નથી** |
| આપમેળે સરનામું | DHCP | **SLAAC** કે DHCPv6 |
| Fragmentation | router પણ કરે | **ફક્ત મોકલનાર** |
| MAC શોધ | ARP | **NDP** (Neighbor Discovery) |
| Loopback | 127.0.0.1 | **::1** |

- **v4 = 32 બિટ, v6 = 128 બિટ** (6 નહીં, 4 ગણું). **8 × 16 = 128**.
- **`::` એક જ વાર** — બે વાર વિકલ્પ **ખોટો**.
- **fe80 = ઘરમાં (link-local); ff = જૂથ (multicast); 2/3 = બહાર (global).**
- "IPv6 માં broadcast" → **નથી** (સીધું પૂછાય).

### 8. [DNS, DHCP અને NAT](/ta-networks/dns-dhcp-nat)
- **A** = નામ → **IPv4** · **AAAA** = નામ → **IPv6** · **CNAME** = નામ → બીજું નામ (ઉપનામ) · **MX** = **ઈમેલ** સર્વર · **NS** = આ domain નો DNS સર્વર · **PTR** = **IP → નામ** (Reverse) · **TXT** = લખાણ — **SPF, DKIM, DMARC** (ઈમેલ સુરક્ષા) · **SOA** = domain ની મૂળ માહિતી
- **DNS = ફોનબુક (53), DHCP = રિસેપ્શન (67/68), NAT = રિસેપ્શનનો એક નંબર.**
- **"DORA" કાર્ટૂન** → Discover, Offer, Request, Acknowledge.
- **A = IPv4, AAAA = IPv6** (ચાર ગણું → ચાર A). **MX = Mail eXchange.**
- નામથી ન ખૂલે, IP થી ખૂલે → **DNS**. 169.254 → **DHCP**.

### 9. [VLAN અને QoS](/ta-networks/vlan-qos)
- બધા એક **broadcast domain** = **દરેક VLAN નો પોતાનો** broadcast domain · કોઈ પણ કોઈને જુએ = **અલગ → સુરક્ષા** · વિભાગ બદલો → cable બદલો = ફક્ત **સેટિંગ** બદલો
- **VLAN = V for Virtual દીવાલ → Broadcast તૂટે.** VLAN વચ્ચે વાત → **Layer 3**.
- **Access = Aek (એક), Trunk = Truck (ઘણું સામાન).**
- QoS: **Voice > Video > Data > Download**.
- 802.1**Q** = VLAN tag; 802.1**p** = Priority; 802.1**X** = પ્રવેશ ચકાસણી.

### 10. [ઇન્ટરનેટ, ઇન્ટ્રાનેટ, વેબ સર્વર અને ઈમેલ](/ta-networks/internet-intranet-email)

| Protocol | કામ | Port (સુરક્ષિત) |
|---|---|---|
| **SMTP** | **મોકલવો** (client → server, server → server) | 25 (587 / 465) |
| **POP3** | **ઉતારીને** સામાન્ય રીતે સર્વર પરથી કાઢે — **એક** સાધન | 110 (995) |
| **IMAP** | **સર્વર પર જ** રાખે, બધે સરખું — **ઘણાં** સાધન | 143 (993) |

- **Inter = વચ્ચે (બધા), Intra = અંદર, Extra = થોડા બહારના.**
- **SMTP = મોકલો; POP = Pull કરી કાઢો; IMAP = Internet પર જ રાખો.**
- ફોન + લૅપટોપ બંનેમાં એ જ ઈમેલ → **IMAP**.
- "Internet = WWW" → **ખોટું**. "Chrome search engine છે" → **ખોટું**.

### 11. [VPN (Virtual Private Network)](/ta-networks/vpn)

|  | **Remote Access VPN** | **Site-to-Site VPN** |
|---|---|---|
| કોણ જોડાય | **એક માણસ** ↔ કચેરી | **બે કચેરી** (આખું નેટવર્ક) |
| Software | દરેક PC માં **VPN client** | ફક્ત બંને **router/firewall** માં |
| ઉદાહરણ | ઘરેથી કામ | ગાંધીનગર ↔ સુરત કચેરી |
| ક્યારે ચાલુ | જરૂર પડે ત્યારે | **હંમેશા** |

- **V-P-N = "વ્યક્તિગત પાઇપ નેટવર્કમાં"** — સુરંગ + તાળું + ઓળખ.
- **AH = "A for Authentic" (ફક્ત સાચું), ESP = "E for Encrypt".**
- **Transport = સામાન ઢાંકો; Tunnel = આખી ગાડી ઢાંકો.**
- PPTP → "જૂનું, અસુરક્ષિત"; WireGuard → "નવું, ઝડપી".

### 12. [સેલ્યુલર ટેકનોલોજી (GSM, CDMA, 3G, 4G, 5G)](/ta-networks/cellular-5g)

|  | વર્ષ | ટેકનિક | મહત્તમ ઝડપ | ખાસ |
|---|---|---|---|---|
| **1G** | 1980 ના દાયકા | **Analog** (AMPS), FDMA | 2.4 kbps | ફક્ત અવાજ |
| **2G** | 1991 | **Digital** — **GSM, CDMA (IS-95)** | 64 kbps | **SMS**, SIM |
| 2.5G / 2.75G |  | **GPRS / EDGE** | 114 / 384 kbps | MMS, વેબ |
| **3G** | 2001 | **UMTS (WCDMA), CDMA2000**, HSPA | 2 Mbps (HSPA+ 42) | **Video call**, મોબાઇલ ઇન્ટરનેટ |
| **4G** | 2009 | **LTE**, OFDMA, MIMO, **All-IP** | 100 Mbps (ચાલતાં) – 1 Gbps | HD video, **VoLTE** |
| **5G** | 2019 | **NR (New Radio)**, OFDM, Massive MIMO | **20 Gbps** (સિદ્ધાંત) | **1 ms** latency, IoT |
| **6G** | ~2030 | THz, AI, **IMT-2030** | ~1 Tbps (લક્ષ્ય) |  |

|  | પૂરું નામ | ઉદાહરણ |
|---|---|---|
| **eMBB** | enhanced Mobile Broadband | 4K/8K, AR/VR |
| **URLLC** | Ultra-Reliable Low-Latency | દૂરથી **ઑપરેશન**, સ્વયં ચાલતી ગાડી |
| **mMTC** | massive Machine-Type | **IoT** — 1 km² માં 10 લાખ સાધન |

- પેઢી: **"1 અવાજ, 2 SMS, 3 Video call, 4 HD + IP, 5 મશીનો".**
- **GSM = SIM કાઢો; CDMA = કોડ.** ભારતમાં Jio 4G = **LTE** (CDMA નહીં).
- **E-U-M:** eMBB ઝડપ, URLLC ભરોસો, mMTC મશીન.
- આવૃત્તિ **ઊંચી → ઝડપ વધુ, અંતર ઓછું**.

### 13. [IoT નેટવર્ક, SDN અને નેટવર્ક વર્ચ્યુઅલાઇઝેશન](/ta-networks/iot-sdn-virtualization)

| સ્તર | કામ | વચ્ચેનું જોડાણ |
|---|---|---|
| **Application plane** | નેટવર્ક એપ (firewall, load balancing) | **Northbound API** (REST) ↓ |
| **Control Plane** | **મગજ — SDN Controller**: રસ્તો નક્કી કરે | **Southbound API** (**OpenFlow**) ↓ |
| **Data (Forwarding) Plane** | Switch: ફક્ત **આગળ મોકલે** |  |

|  | સામાન્ય નેટવર્ક | **SDN** |
|---|---|---|
| મગજ | **દરેક** switch/router માં | **એક Controller** માં |
| બદલાવ | એક-એક સાધનમાં હાથે | **એક જગ્યાએથી, પ્રોગ્રામથી** |
| કંપની | બંધાયેલા | મુક્ત (open standard) |
| જોખમ | — | Controller બગડે/હેક → બધું (**Single point of failure**) |

- **S-D-N = "Separate — D(ata) અને N(eural/મગજ) અલગ".** કીવર્ડ: **Control plane ને Data plane થી અલગ કરવું**.
- **North = ઉપર એપ તરફ, South = નીચે switch તરફ (OpenFlow).**
- **NFV = ડબ્બો (Function) → સોફ્ટવેર.**
- MQTT = "**M**achine ની **ટપાલ** — broker વચ્ચે".

### 14. [નેટવર્ક અને વાયરલેસ ધોરણો (IEEE, Wi-Fi, Bluetooth)](/ta-networks/network-wireless-standards)

| Wi-Fi | ધોરણ | વર્ષ | Band | મહત્તમ |
|---|---|---|---|---|
| (1) | 802.11b | 1999 | 2.4 GHz | 11 Mbps |
| (2) | 802.11a | 1999 | **5 GHz** | 54 Mbps |
| (3) | 802.11g | 2003 | 2.4 | 54 Mbps |
| **Wi-Fi 4** | **802.11n** | 2009 | 2.4 + 5 | 600 Mbps |
| **Wi-Fi 5** | **802.11ac** | 2013 | 5 | 6.9 Gbps |
| **Wi-Fi 6 / 6E** | **802.11ax** | 2021 | 2.4 + 5 (+ **6 GHz** = 6E) | 9.6 Gbps |
| **Wi-Fi 7** | **802.11be** | 2024–25 | 2.4 + 5 + 6 | **46 Gbps** |
| Wi-Fi 8 | 802.11bn | ~2028 | એ જ | **ભરોસા** પર ભાર |

- **802.1D** = Spanning Tree (STP) · **802.1Q** = **VLAN** · **802.1X** = પ્રવેશ ચકાસણી (Port-based NAC) · **802.3** = **Ethernet (LAN)** · 802.3af / at / bt = PoE (15.4 / 30 / 60–90 W) · 802.5 = Token Ring · **802.11** = **Wi-Fi (WLAN)** · **802.15.1** = **Bluetooth** (મૂળ) · **802.15.4** = **Zigbee** (નો આધાર), Thread · **802.16** = **WiMAX** (MAN) · 802.22 = WRAN (TV white space)
- **802.3 = તાર, 802.11 = હવા, 802.15 = નજીક, 802.16 = શહેર.**
- **1Q = VLAN ("Q = ક્યુ અલગ"), 1X = "eXamine" (ચકાસણી).**
- Wi-Fi ક્રમ: **"b-a-g-n-ac-ax-be"** → 4 = n, 5 = ac, 6 = ax, 7 = be.
- **NFC = Near (cm), Zigbee = ઝાઝા (mesh), LoRa = Long Range.**
