---
title_gu: OSI અને TCP/IP મોડેલ
title_en: OSI Model and TCP/IP Model
section: ta-networks
order: 4
marks_weight: 5
---

## આ શું છે?
- **OSI (Open Systems Interconnection) મોડેલ** = નેટવર્કના કામને **7 સ્તરમાં** વહેંચતી **સમજ (Reference model)**. **ISO, 1984**.
- ટપાલ મોકલવા જેવું: તમે પત્ર લખો → પરબીડિયું → સરનામું → ટપાલી → ટ્રક → ... સામેવાળો ઊલટા ક્રમે ખોલે.
- **TCP/IP મોડેલ** = ઇન્ટરનેટમાં **ખરેખર વપરાતું**, **4 સ્તર** (US DoD).
- **Encapsulation** = નીચે ઊતરતાં દરેક સ્તર પોતાનું **પરબીડિયું (Header)** ઉમેરે. સામે ઊલટું = Decapsulation.

## નિયમ
### 1. OSI ના 7 સ્તર (100% ગોખો)

| # | સ્તર | કામ | ડેટાનું નામ (PDU) | Protocol / સાધન |
|---|---|---|---|---|
| **7** | **Application** | વપરાશકર્તાની સેવા | Data | HTTP, FTP, SMTP, DNS |
| **6** | **Presentation** | **રૂપાંતર, Encryption, Compression** | Data | JPEG, ASCII, (TLS) |
| **5** | **Session** | વાતચીત **શરૂ-ચાલુ-બંધ** | Data | NetBIOS, RPC |
| **4** | **Transport** | **છેડેથી છેડે (End-to-end)**, port, ભરોસો | **Segment** (TCP) / Datagram (UDP) | **TCP, UDP** |
| **3** | **Network** | **રસ્તો (Routing)**, IP address | **Packet** | **IP, ICMP**, Router |
| **2** | **Data Link** | **node થી node**, MAC, ભૂલ શોધ | **Frame** | Ethernet, PPP, **Switch** |
| **1** | **Physical** | **bit** ને સિગ્નલમાં | **Bit** | Cable, **Hub**, Repeater |

- Data Link ના 2 ભાગ: **LLC** (ઉપર) અને **MAC** (નીચે).

### 2. OSI vs TCP/IP

| OSI (7) | TCP/IP (4) | Protocol |
|---|---|---|
| Application, Presentation, Session | **Application** | HTTP, SMTP, DNS |
| Transport | **Transport** | TCP, UDP |
| Network | **Internet** | IP, ICMP, ARP |
| Data Link, Physical | **Network Access (Link)** | Ethernet, Wi-Fi |

- કેટલાંક પુસ્તકો TCP/IP ને **5 સ્તર** ગણે છે (Data Link અને Physical અલગ).

### 3. TCP vs UDP (અગત્યનું)

| | **TCP** | **UDP** |
|---|---|---|
| જોડાણ | **Connection-oriented** | **Connectionless** |
| ભરોસો | **ખાતરી** (ACK, ફરી મોકલે) | ખાતરી નહીં |
| ક્રમ | સચવાય | ન સચવાય |
| ઝડપ | ધીમું | **ઝડપી** |
| Header | **20–60 byte** | **8 byte** |
| નિયંત્રણ | Flow + Congestion control | નહીં |
| ક્યાં | વેબ, ઈમેલ, ફાઇલ (HTTP/1.1, HTTP/2, SMTP, FTP) | **Video call, DNS, DHCP, ગેમ, HTTP/3 (QUIC)** |
| સરખામણી | **રજિસ્ટર પોસ્ટ** | સામાન્ય ટપાલ |

### 4. TCP 3-way Handshake (જોડાણ શરૂ)
1. Client → **SYN** ("વાત કરીએ?")
2. Server → **SYN + ACK** ("હા, તું તૈયાર?")
3. Client → **ACK** ("તૈયાર") → ડેટા શરૂ
- બંધ કરવા: **4 પગલાં** (FIN, ACK, FIN, ACK). **SYN Flood** = અધૂરાં SYN મોકલી સર્વર થકવવાનો હુમલો.

### 5. ભૂલ શોધવી અને Flow control
- ભૂલ શોધ (Error detection): **Parity bit, Checksum, CRC** · સુધારી શકે (Error correction): **Hamming code**.
- **Sliding window** (TCP) · **Stop-and-Wait** · **Go-Back-N** · **Selective Repeat**.
- Medium access: **CSMA/CD** (જૂનું Ethernet — ટકરાવ **શોધો**), **CSMA/CA** (**Wi-Fi** — ટકરાવ **ટાળો**).

## ટ્રિક
- નીચેથી ઉપર: **"P-D-N-T-S-P-A" → "Please Do Not Throw Sausage Pizza Away"**. ઉપરથી: "**All People Seem To Need Data Processing**".
- ગુજરાતીમાં: **"ભૌતિક – કડી – નેટવર્ક – વાહન – સત્ર – રજૂઆત – ઉપયોગ"**.
- PDU ઉપરથી: **"D-S-P-F-B" (Data, Segment, Packet, Frame, Bit)**.
- **Encryption/Compression → Presentation (6). Routing → 3. MAC → 2. Port → 4.**

## ઉદાહરણ
**ઉદાહરણ 1:** Router કયા સ્તરે? → **3 (Network)** · Switch? → **2 (Data Link)**

**ઉદાહરણ 2:** Video call માં થોડા packet ખોવાય તો ચાલે, પણ મોડું ન થવું જોઈએ. → **UDP**

**ઉદાહરણ 3:** ડેટા compress અને encrypt થાય તે OSI સ્તર? → **Presentation (6)**

**ઉદાહરણ 4:** 3-way handshake નું બીજું પગલું? → **SYN-ACK**
