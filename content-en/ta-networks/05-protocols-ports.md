---
title_en: Common Protocols and Port Numbers
---

## What is it?
- **Protocol** = the **fixed rules** of talking. On the phone we begin with "hello" and end with "goodbye".
- **Port** = **which service** inside one computer — the **room number** in a building (IP). Room 80 = web, room 25 = email.
- **Socket = IP + Port**: `10.0.0.5:443`.

## Rules
### 1. Port numbers (must be learnt by heart)

| Port | Protocol | What it does | TCP/UDP |
|---|---|---|---|
| **20, 21** | **FTP** | Files (20 = data, 21 = control) | TCP |
| **22** | **SSH / SFTP** | **Secure** remote login | TCP |
| **23** | **Telnet** | remote login — **not secure** (plain text) | TCP |
| **25** | **SMTP** | **Sending** email | TCP |
| **53** | **DNS** | Name → IP | **UDP** (+TCP) |
| **67, 68** | **DHCP** | Automatic IP (67 = server, 68 = client) | UDP |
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
| 993, 995 | IMAPS, POP3S | Secure | TCP |
| 1433 | SQL Server | | TCP |
| 1521 | Oracle | | TCP |
| **3306** | **MySQL** | | TCP |
| **3389** | **RDP** | Windows Remote Desktop | TCP |
| 5432 | PostgreSQL | | TCP |

**Division of ports (0–65535):** **Well-known 0–1023** · **Registered 1024–49151** · **Dynamic/Private 49152–65535**. Total = 2¹⁶ = 65,536.

### 2. Secure pairs

| Not secure | Secure |
|---|---|
| HTTP (80) | **HTTPS** (443) — **TLS** |
| Telnet (23) | **SSH** (22) |
| FTP (21) | **SFTP** (22) / FTPS (990) |
| SMTP (25) | SMTP + TLS (587/465) |
| SNMPv1/v2 | **SNMPv3** |

### 3. Other important ones

| Protocol | What it does | Layer |
|---|---|---|
| **ICMP** | Error messages; **ping**, **traceroute** | 3 |
| **ARP** | IP → MAC | 2–3 |
| **IGMP** | Multicast groups | 3 |
| **TLS** (older SSL) | Encryption; now **TLS 1.3** (RFC 8446, 2018) | 4–7 |
| **RTP / SIP** | Voice-video / starting a call | 7 |
| **MQTT, CoAP** | IoT | 7 |
| **OSPF, BGP, RIP** | Routing | 3 |
| **PPP** | Two devices directly | 2 |

### 4. FTP vs HTTP; SSH
- FTP = **two connections** (control + data), login · HTTP = one, stateless.
- SSH = remote terminal + files + tunnel, encrypted.

### 5. Commands for checking

| Command | What it does |
|---|---|
| `ping` | Does it reach? (ICMP) |
| `tracert` / `traceroute` | Which routers are in between |
| `ipconfig` / `ip a` | My IP |
| `nslookup` / `dig` | DNS check |
| `netstat` / `ss` | Open ports, connections |
| `arp -a` | List of IP–MAC |

## Tricks
- **20-21 files, 22 secure, 23 open, 25 send, 53 names, 80 web, 110 download, 143 keep, 443 lock.**
- **SMTP = Sending Mail To People**; POP/IMAP = **receiving**.
- **An added S = Secure**: HTTPS, SFTP, IMAPS.
- **DNS, DHCP → UDP.** "Reliable" → TCP.

## Examples
**Example 1:** On which port is an `https://` site? → **443**

**Example 2:** To manage a Linux server from far away securely. Telnet or SSH? Port? → **SSH, 22**

**Example 3:** `ping 8.8.8.8` works but `ping google.com` does not. The fault? → **DNS**

**Example 4:** Port 3306 is open to the outside in the firewall. The risk? → the **MySQL** database is on the internet → close it
