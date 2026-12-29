---
title_en: Networks — Last-minute Revision
---

The main points and tricks of every chapter on one page. If you cannot recall something, press the chapter title and read the full page.

### 1. [Network Types and Topologies](/ta-networks/network-types-topologies)

|  | Full name | Area | Example |
|---|---|---|---|
| **BAN** | Body Area | Body | Smart watch |
| **PAN** | Personal Area | ~10 m | **Bluetooth** |
| **LAN** | **Local Area** | Room, building (~1 km) | Office, school |
| **CAN** | Campus Area | College, Secretariat |  |
| **MAN** | **Metropolitan Area** | **City** | Cable TV, city Wi-Fi |
| **WAN** | **Wide Area** | Country, world | **Internet, GSWAN**, bank |
| **SAN** | **Storage Area** | data centre | Server ↔ storage |

| Topology | How | Benefit | Weakness |
|---|---|---|---|
| **Bus** | One main cable, **Terminators** at the ends | Cheap | Cable breaks → **all stop**; collisions |
| **Star** | All joined to a **Switch/Hub** in the middle | **Most used**; one cable breaks, only one stops | **Switch fails → all stop** |
| **Ring** | Round; a **Token** moves | No collisions | One breaks → stops (Dual ring is the remedy: old **FDDI** — fiber, 100 Mbps) |
| **Mesh** | Each with each | **Most reliable** | **Costliest** |
| **Tree** | A tree of Stars | Can be extended | Root breaks → a part stops |
| **Hybrid** | Two or more together | Flexible | Complex |

- **P < L < M < W** — "**purse, library, metro city, world**".
- **Star = if the centre falls, all fall; Mesh = nothing falls (but costly); Bus = main cable; Ring = Token.**
- Used in offices now: **Physical Star**. Logical bus/star — depends on the switch.
- Mesh cables: the handshake problem = n(n−1)/2.

### 2. [Network Devices (NIC, Switch, Router …)](/ta-networks/network-devices)

| Device | OSI layer | What it does | What it looks at |
|---|---|---|---|
| **NIC** (Network Interface Card) | 1–2 | Joins a PC to the network; the **MAC address** is here | — |
| **Repeater** | **1** | Makes a weak signal **strong again** | bit |
| **Hub** | **1** | Sends to **everyone** (Broadcast) — not clever | bit |
| **Bridge** | **2** | Joins/divides **two LANs** | MAC |
| **Switch** | **2** (L3 switch too) | **Only to the one who needs it** — clever | **MAC** |
| **Router** | **3** | Joins **different networks**, finds the way | **IP** |
| **Gateway** | **All (up to 7)** | Translates between networks with **different protocols** |  |
| **Modem** | 1 | **Digital ↔ Analog** (MOdulator–DEModulator) |  |
| **Wi-Fi Access Point** | 2 | Joins to the LAN without wire |  |
| **Firewall** | 3–7 | **Stops** traffic by rules | IP, port, content |

|  | **Hub** | **Switch** | **Router** |
|---|---|---|---|
| Layer | 1 | 2 | 3 |
| Sends | To all | To a certain port | To another network |
| **Collision domain** | **1** (one for all) | **Each port separate** | Each port separate |
| **Broadcast domain** | 1 | **1** (without VLAN) | **Each port separate** |
| Duplex | Half | **Full** | Full |
| Security | Little | Good | More |

- Remember the layers: **"R-H 1, B-S 2, R 3, G all"** — **R**epeater-**H**ub, **B**ridge-**S**witch, **R**outer, **G**ateway.
- **Hub = loudspeaker (all hear); Switch = phone (one hears).**
- **Router = stops Broadcast; Switch = stops Collision.**
- "**Different protocols**" → **Gateway**. "**Different networks**" → **Router**.

### 3. [Transmission Media and Data Transmission](/ta-networks/transmission-media)

|  | **Twisted Pair** | **Coaxial** | **Optical Fiber** |
|---|---|---|---|
| What flows | Electricity | Electricity | **Light** |
| Made of | Twisted pairs of copper | Copper in the middle, a mesh over it | **Glass/plastic** |
| Speed | 10 Mbps – 40 Gbps | Medium | **Highest** (Tbps) |
| Distance | **100 m** | ~500 m | **Many km** |
| Price | **Cheapest** | Medium | Costly |
| Interference (EMI) | Yes | Less | **No** |
| Connector | **RJ45** | BNC, F-type | **SC, LC, ST** |
| Example | LAN, telephone (RJ11) | Cable TV | BharatNet, submarine |

|  | Meaning | Example |
|---|---|---|
| **Simplex** | One direction only | Radio, Keyboard, TV |
| **Half duplex** | Both, but **in turn** | **Walkie-talkie**, Hub |
| **Full duplex** | Both **together** | **Telephone**, Switch |

- **Speed + distance + no interference → Fiber. Cheap + LAN → UTP. Cable TV → Coaxial.**
- **Walkie-Talkie = Half (you must say "over"); phone = Full; radio = Simplex.**
- bit and Byte: **"Mbps ÷ 8 = MB/s"**.
- **S**ingle-mode = **S**uper far.

### 4. [OSI and TCP/IP Models](/ta-networks/osi-tcp-ip)

| # | Layer | What it does | Name of data (PDU) | Protocol / device |
|---|---|---|---|---|
| **7** | **Application** | Service to the user | Data | HTTP, FTP, SMTP, DNS |
| **6** | **Presentation** | **Conversion, Encryption, Compression** | Data | JPEG, ASCII, (TLS) |
| **5** | **Session** | **Start-continue-end** a conversation | Data | NetBIOS, RPC |
| **4** | **Transport** | **End-to-end**, port, reliability | **Segment** (TCP) / Datagram (UDP) | **TCP, UDP** |
| **3** | **Network** | **Routing**, IP address | **Packet** | **IP, ICMP**, Router |
| **2** | **Data Link** | **node to node**, MAC, error detection | **Frame** | Ethernet, PPP, **Switch** |
| **1** | **Physical** | **bits** into signals | **Bit** | Cable, **Hub**, Repeater |

- From the bottom: **"P-D-N-T-S-P-A" → "Please Do Not Throw Sausage Pizza Away"**. From the top: "**All People Seem To Need Data Processing**".
- In simple words: **"wire – link – network – transport – session – presentation – use"**.
- PDU from the top: **"D-S-P-F-B" (Data, Segment, Packet, Frame, Bit)**.
- **Encryption/Compression → Presentation (6). Routing → 3. MAC → 2. Port → 4.**

### 5. [Protocols and Port Numbers](/ta-networks/protocols-ports)

| Port | Protocol | What it does | TCP/UDP |
|---|---|---|---|
| **20, 21** | **FTP** | Files (20 = data, 21 = control) | TCP |
| **22** | **SSH / SFTP** | **Secure** remote login | TCP |
| **23** | **Telnet** | remote login — **not secure** (plain text) | TCP |
| **25** | **SMTP** | **Sending** email | TCP |
| **53** | **DNS** | Name → IP | **UDP** (+TCP) |
| **67, 68** | **DHCP** | IP automatically (67 = server, 68 = client) | UDP |
| 69 | TFTP | Simple files | UDP |
| **80** | **HTTP** | Web | TCP |
| **110** | **POP3** | **Downloading** email | TCP |
| 123 | NTP | Time | UDP |
| **143** | **IMAP** | Email stays on the server | TCP |
| 161, 162 | SNMP | Watching the network | UDP |
| 389 / 636 | LDAP / LDAPS | Directory | TCP |
| **443** | **HTTPS** | Secure web | TCP (HTTP/3: UDP) |
| 445 | SMB | Windows files | TCP |
| 465, 587 | SMTPS, Submission | Secure email | TCP |

- **20-21 files, 22 secure, 23 open, 25 send, 53 names, 80 web, 110 download, 143 keep, 443 lock.**
- **SMTP = Sending Mail To People**; POP/IMAP = **receiving**.
- **S added = Secure**: HTTPS, SFTP, IMAPS.
- **DNS, DHCP → UDP.** "Reliable" → TCP.

### 6. [IP Addressing and Subnetting (IPv4)](/ta-networks/ip-addressing)

| Class | First octet | Default mask | Hosts in each | Use |
|---|---|---|---|---|
| **Class A** | **1 – 126** | 255.0.0.0 (/8) | 1,67,77,214 | Very large |
| **Class B** | **128 – 191** | 255.255.0.0 (/16) | 65,534 | Medium |
| **Class C** | **192 – 223** | 255.255.255.0 (/24) | **254** | Small |
| **Class D** | 224 – 239 | — | — | **Multicast** |
| **Class E** | 240 – 255 | — | — | Research |

- **Private** (home/office; not usable on the internet) — RFC 1918 = **10.0.0.0/8**, **172.16.0.0/12** (172.16–172.31), **192.168.0.0/16** · **APIPA** (when DHCP is not found) = **169.254.x.x** · CGNAT = 100.64.0.0/10 · Broadcast (local) = 255.255.255.255 · Default route = 0.0.0.0
- Class: **"126, 191, 223"** — learn the three ends by heart (A ≤ 126, B ≤ 191, C ≤ 223).
- **Last number of the mask:** 128, 192, 224, 240, 248, 252 — each time half is added.
- If you see 169.254 → **DHCP is not working**.
- In the network address the host bits are **all 0**, in the broadcast **all 1**.

### 7. [IPv6](/ta-networks/ipv6)

|  | **IPv4** | **IPv6** |
|---|---|---|
| Size | **32 bits** (4 bytes) | **128 bits** (16 bytes) |
| Writing | Decimal, dots (`.`) | **Hexadecimal**, colons (`:`) |
| Count | ~4.3 × 10⁹ | ~3.4 × 10³⁸ |
| Header | 20–60 bytes, **has a checksum** | **Fixed 40 bytes**, **no** checksum |
| Broadcast | Yes | **No** → Multicast, **Anycast** |
| Security (IPsec) | Optional | Built in (use is recommended) |
| NAT | Needed | **Not** needed |
| Automatic address | DHCP | **SLAAC** or DHCPv6 |
| Fragmentation | Routers do it too | **Only the sender** |
| Finding the MAC | ARP | **NDP** (Neighbor Discovery) |
| Loopback | 127.0.0.1 | **::1** |

- **v4 = 32 bits, v6 = 128 bits** (not 6 times, 4 times). **8 × 16 = 128**.
- **`::` only once** — an option with it twice is **wrong**.
- **fe80 = at home (link-local); ff = group (multicast); 2/3 = outside (global).**
- "Broadcast in IPv6" → **there is none** (asked directly).

### 8. [DNS, DHCP and NAT](/ta-networks/dns-dhcp-nat)
- **A** = name → **IPv4** · **AAAA** = name → **IPv6** · **CNAME** = name → another name (alias) · **MX** = **email** server · **NS** = DNS server of this domain · **PTR** = **IP → name** (Reverse) · **TXT** = text — **SPF, DKIM, DMARC** (email security) · **SOA** = basic information of the domain
- **DNS = phone book (53), DHCP = reception (67/68), NAT = one number for the whole reception.**
- **The "DORA" cartoon** → Discover, Offer, Request, Acknowledge.
- **A = IPv4, AAAA = IPv6** (four times → four A's). **MX = Mail eXchange.**
- Does not open by name but opens by IP → **DNS**. 169.254 → **DHCP**.

### 9. [VLAN and QoS](/ta-networks/vlan-qos)
- (without VLAN = with VLAN) all in one **broadcast domain** = **each VLAN has its own** broadcast domain · anyone sees anyone = **separate → security** · change department → change the cable = only change the **setting**
- **VLAN = V for Virtual wall → breaks Broadcast.** Talk between VLANs → **Layer 3**.
- **Access = A single VLAN, Trunk = Truck (many goods).**
- QoS: **Voice > Video > Data > Download**.
- 802.1**Q** = VLAN tag; 802.1**p** = Priority; 802.1**X** = entry check.

### 10. [Internet, Intranet, Web Server and Email](/ta-networks/internet-intranet-email)

| Protocol | What it does | Port (secure) |
|---|---|---|
| **SMTP** | **Sending** (client → server, server → server) | 25 (587 / 465) |
| **POP3** | **Downloads** and usually removes from the server — **one** device | 110 (995) |
| **IMAP** | Keeps **on the server**, the same everywhere — **many** devices | 143 (993) |

- **Inter = between (all), Intra = inside, Extra = a few from outside.**
- **SMTP = send; POP = Pull and remove; IMAP = keep on the Internet.**
- The same email on phone + laptop → **IMAP**.
- "Internet = WWW" → **wrong**. "Chrome is a search engine" → **wrong**.

### 11. [VPN (Virtual Private Network)](/ta-networks/vpn)

|  | **Remote Access VPN** | **Site-to-Site VPN** |
|---|---|---|
| Who joins | **One person** ↔ office | **Two offices** (whole networks) |
| Software | A **VPN client** on each PC | Only in the two **routers/firewalls** |
| Example | Work from home | Gandhinagar ↔ Surat office |
| When is it on | When needed | **Always** |

- **V-P-N = "a private pipe in a public network"** — tunnel + lock + identity.
- **AH = "A for Authentic" (only genuine), ESP = "E for Encrypt".**
- **Transport = cover the goods; Tunnel = cover the whole vehicle.**
- PPTP → "old, not secure"; WireGuard → "new, fast".

### 12. [Cellular Technology (GSM, CDMA, 3G, 4G, 5G)](/ta-networks/cellular-5g)

|  | Year | Technique | Top speed | Special |
|---|---|---|---|---|
| **1G** | 1980s | **Analog** (AMPS), FDMA | 2.4 kbps | Voice only |
| **2G** | 1991 | **Digital** — **GSM, CDMA (IS-95)** | 64 kbps | **SMS**, SIM |
| 2.5G / 2.75G |  | **GPRS / EDGE** | 114 / 384 kbps | MMS, web |
| **3G** | 2001 | **UMTS (WCDMA), CDMA2000**, HSPA | 2 Mbps (HSPA+ 42) | **Video call**, mobile internet |
| **4G** | 2009 | **LTE**, OFDMA, MIMO, **All-IP** | 100 Mbps (moving) – 1 Gbps | HD video, **VoLTE** |
| **5G** | 2019 | **NR (New Radio)**, OFDM, Massive MIMO | **20 Gbps** (in theory) | **1 ms** latency, IoT |
| **6G** | ~2030 | THz, AI, **IMT-2030** | ~1 Tbps (target) |  |

|  | Full name | Example |
|---|---|---|
| **eMBB** | enhanced Mobile Broadband | 4K/8K, AR/VR |
| **URLLC** | Ultra-Reliable Low-Latency | **Surgery** from a distance, self-driving car |
| **mMTC** | massive Machine-Type | **IoT** — 10 lakh devices in 1 km² |

- Generations: **"1 voice, 2 SMS, 3 Video call, 4 HD + IP, 5 machines".**
- **GSM = take out the SIM; CDMA = code.** In India Jio 4G = **LTE** (not CDMA).
- **E-U-M:** eMBB speed, URLLC reliability, mMTC machines.
- **Higher** frequency → **more speed, less distance**.

### 13. [IoT Networks, SDN and Network Virtualization](/ta-networks/iot-sdn-virtualization)

| Layer | What it does | Link between |
|---|---|---|
| **Application plane** | Network apps (firewall, load balancing) | **Northbound API** (REST) ↓ |
| **Control Plane** | **Brain — SDN Controller**: decides the route | **Southbound API** (**OpenFlow**) ↓ |
| **Data (Forwarding) Plane** | Switch: only **sends forward** |  |

|  | Ordinary network | **SDN** |
|---|---|---|
| Brain | In **each** switch/router | In **one Controller** |
| Changes | By hand in each device | **From one place, by program** |
| Company | Tied | Free (open standard) |
| Risk | — | Controller fails/hacked → everything (**Single point of failure**) |

- **S-D-N = "Separate — D(ata) and N(eural/brain) apart".** Keyword: **separating the Control plane from the Data plane**.
- **North = up towards apps, South = down towards switches (OpenFlow).**
- **NFV = box (Function) → software.**
- MQTT = "**M**achines' **post** — with a broker in between".

### 14. [Network and Wireless Standards (IEEE, Wi-Fi, Bluetooth)](/ta-networks/network-wireless-standards)

| Wi-Fi | Standard | Year | Band | Maximum |
|---|---|---|---|---|
| (1) | 802.11b | 1999 | 2.4 GHz | 11 Mbps |
| (2) | 802.11a | 1999 | **5 GHz** | 54 Mbps |
| (3) | 802.11g | 2003 | 2.4 | 54 Mbps |
| **Wi-Fi 4** | **802.11n** | 2009 | 2.4 + 5 | 600 Mbps |
| **Wi-Fi 5** | **802.11ac** | 2013 | 5 | 6.9 Gbps |
| **Wi-Fi 6 / 6E** | **802.11ax** | 2021 | 2.4 + 5 (+ **6 GHz** = 6E) | 9.6 Gbps |
| **Wi-Fi 7** | **802.11be** | 2024–25 | 2.4 + 5 + 6 | **46 Gbps** |
| Wi-Fi 8 | 802.11bn | ~2028 | Same | Focus on **reliability** |

- **802.1D** = Spanning Tree (STP) · **802.1Q** = **VLAN** · **802.1X** = entry check (Port-based NAC) · **802.3** = **Ethernet (LAN)** · 802.3af / at / bt = PoE (15.4 / 30 / 60–90 W) · 802.5 = Token Ring · **802.11** = **Wi-Fi (WLAN)** · **802.15.1** = **Bluetooth** (original) · **802.15.4** = base of **Zigbee**, Thread · **802.16** = **WiMAX** (MAN) · 802.22 = WRAN (TV white space)
- **802.3 = wire, 802.11 = air, 802.15 = near, 802.16 = city.**
- **1Q = VLAN ("Q = separate queue"), 1X = "eXamine".**
- Wi-Fi order: **"b-a-g-n-ac-ax-be"** → 4 = n, 5 = ac, 6 = ax, 7 = be.
- **NFC = Near (cm), Zigbee = many (mesh), LoRa = Long Range.**
