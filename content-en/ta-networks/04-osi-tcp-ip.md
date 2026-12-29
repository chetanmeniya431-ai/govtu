---
title_en: OSI Model and TCP/IP Model
---

## What is it?
- **OSI (Open Systems Interconnection) model** = an **understanding (Reference model)** that divides the work of a network into **7 layers**. **ISO, 1984**.
- Like sending post: you write a letter → envelope → address → postman → truck → ... the other side opens it in reverse order.
- **TCP/IP model** = what is **really used** on the internet, **4 layers** (US DoD).
- **Encapsulation** = going down, each layer adds its own **envelope (Header)**. The reverse on the other side = Decapsulation.

## Rules
### 1. The 7 OSI layers (learn 100%)

| # | Layer | What it does | Name of data (PDU) | Protocol / device |
|---|---|---|---|---|
| **7** | **Application** | Services to the user | Data | HTTP, FTP, SMTP, DNS |
| **6** | **Presentation** | **Conversion, Encryption, Compression** | Data | JPEG, ASCII, (TLS) |
| **5** | **Session** | **Start-keep-end** a conversation | Data | NetBIOS, RPC |
| **4** | **Transport** | **End-to-end**, port, reliability | **Segment** (TCP) / Datagram (UDP) | **TCP, UDP** |
| **3** | **Network** | **Path (Routing)**, IP address | **Packet** | **IP, ICMP**, Router |
| **2** | **Data Link** | **node to node**, MAC, error detection | **Frame** | Ethernet, PPP, **Switch** |
| **1** | **Physical** | **bits** into signals | **Bit** | Cable, **Hub**, Repeater |

- 2 parts of Data Link: **LLC** (upper) and **MAC** (lower).

### 2. OSI vs TCP/IP

| OSI (7) | TCP/IP (4) | Protocol |
|---|---|---|
| Application, Presentation, Session | **Application** | HTTP, SMTP, DNS |
| Transport | **Transport** | TCP, UDP |
| Network | **Internet** | IP, ICMP, ARP |
| Data Link, Physical | **Network Access (Link)** | Ethernet, Wi-Fi |

- Some books count TCP/IP as **5 layers** (Data Link and Physical separate).

### 3. TCP vs UDP (important)

| | **TCP** | **UDP** |
|---|---|---|
| Connection | **Connection-oriented** | **Connectionless** |
| Reliability | **Guaranteed** (ACK, sends again) | No guarantee |
| Order | Kept | Not kept |
| Speed | Slow | **Fast** |
| Header | **20–60 byte** | **8 byte** |
| Control | Flow + Congestion control | None |
| Where | Web, email, files (HTTP/1.1, HTTP/2, SMTP, FTP) | **Video call, DNS, DHCP, games, HTTP/3 (QUIC)** |
| Like | **Registered post** | Ordinary post |

### 4. TCP 3-way Handshake (starting a connection)
1. Client → **SYN** ("shall we talk?")
2. Server → **SYN + ACK** ("yes, are you ready?")
3. Client → **ACK** ("ready") → data starts
- To close: **4 steps** (FIN, ACK, FIN, ACK). **SYN Flood** = an attack that tires the server with incomplete SYNs.

### 5. Finding errors and Flow control
- Error detection: **Parity bit, Checksum, CRC** · can also correct (Error correction): **Hamming code**.
- **Sliding window** (TCP) · **Stop-and-Wait** · **Go-Back-N** · **Selective Repeat**.
- Medium access: **CSMA/CD** (old Ethernet — **detect** collisions), **CSMA/CA** (**Wi-Fi** — **avoid** collisions).

## Tricks
- From the bottom: **"P-D-N-T-S-P-A" → "Please Do Not Throw Sausage Pizza Away"**. From the top: "**All People Seem To Need Data Processing**".
- In order: **"Physical – Data Link – Network – Transport – Session – Presentation – Application"**.
- PDU from the top: **"D-S-P-F-B" (Data, Segment, Packet, Frame, Bit)**.
- **Encryption/Compression → Presentation (6). Routing → 3. MAC → 2. Port → 4.**

## Examples
**Example 1:** At which layer is a router? → **3 (Network)** · A switch? → **2 (Data Link)**

**Example 2:** In a video call a few lost packets are fine, but there must be no delay. → **UDP**

**Example 3:** The OSI layer where data is compressed and encrypted? → **Presentation (6)**

**Example 4:** The second step of the 3-way handshake? → **SYN-ACK**
