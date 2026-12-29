---
title_en: DNS, DHCP and NAT
---

## What is it?
- **DNS (Domain Name System)** = the **phone book** of the internet: the name `gujarat.gov.in` → a number (IP). We remember names, computers need numbers.
- **DHCP (Dynamic Host Configuration Protocol)** = the **reception** of a hotel: when you arrive you get a room number (IP) automatically, and return it when you leave.
- **NAT (Network Address Translation)** = an office's **one main phone number**: 200 extensions inside (Private IP), only one number (Public IP) seen outside.

## Rules
### 1. How does DNS search?
**Browser cache → OS cache / hosts file → Recursive Resolver (ISP / 8.8.8.8) → Root server (.) → TLD server (.in) → Authoritative server → IP comes back**

- **13 Root server** names (A–M), hundreds of copies in the world by anycast · **TTL** = how long to keep it in cache.
- **Recursive query** = "bring me the final answer" · **Iterative** = "I don't know, ask that one".

**DNS Records (important):**

| Record | What it does |
|---|---|
| **A** | Name → **IPv4** |
| **AAAA** | Name → **IPv6** |
| **CNAME** | Name → another name (alias) |
| **MX** | **Email** server |
| **NS** | DNS server of this domain |
| **PTR** | **IP → name** (Reverse) |
| **TXT** | Text — **SPF, DKIM, DMARC** (email security) |
| **SOA** | Basic information of the domain |

- **Tree of a domain:** `www` . `gsssb` . `gujarat` . `gov` . `in` → from the right: **TLD** `.in` (**ccTLD**), `.gov.in` (government, NIC), `.com/.org` (gTLD). India: **NIXI** (.in, since 2003). In Indian languages `.bharat` (written in the script).
- **Port 53** (UDP; TCP for large answers/zone transfer). Security: **DNSSEC** (signature), **DoH / DoT** (encrypted). Attacks: **DNS Spoofing / Cache poisoning**, DNS amplification DDoS.

### 2. DHCP — DORA (4 steps, important)

| Step | Who | Meaning |
|---|---|---|
| **D — Discover** | Client → everyone | "Is there any DHCP?" |
| **O — Offer** | Server | "Take this IP" |
| **R — Request** | Client | "Yes, I want that one" |
| **A — Acknowledge** | Server | "It is yours for this much time (**Lease**)" |

- It gives: **IP + Subnet mask + Default gateway + DNS**. Port **67 (server), 68 (client)**, UDP.
- **Reservation** = always the same IP to a fixed MAC (printer) · **Scope** = range of IPs · **Exclusion** = IPs not to be given.
- If none is found → **169.254.x.x (APIPA)**. In another subnet → **DHCP Relay Agent**. Attacks: **Rogue DHCP**, DHCP starvation → remedy: DHCP Snooping.

### 3. Types of NAT

| Type | Meaning | Where |
|---|---|---|
| **Static NAT** | 1 private ↔ 1 public, **permanent** | Web server |
| **Dynamic NAT** | From a **pool** of public IPs | |
| **PAT / NAT Overload** | **Many private ↔ 1 public**, by different **ports** | **Home Wi-Fi** |

| Inside | Public |
|---|---|
| 192.168.1.5 : 5001 | 103.10.20.30 : 40001 |
| 192.168.1.6 : 5001 | 103.10.20.30 : **40002** |

- **Benefits:** saves IPv4, hides inner addresses. **Drawbacks:** breaks end-to-end connection, trouble in VoIP/games. **Port forwarding** = a path from outside to an inner server.

## Tricks
- **DNS = phone book (53), DHCP = reception (67/68), NAT = the one number at reception.**
- **The "DORA" cartoon** → Discover, Offer, Request, Acknowledge.
- **A = IPv4, AAAA = IPv6** (four times as long → four A). **MX = Mail eXchange.**
- Does not open by name but opens by IP → **DNS**. 169.254 → **DHCP**.

## Examples
**Example 1:** Which record tells to which server email must go? → **MX**

**Example 2:** An office has 300 PCs and only one Public IP. What is used? → **PAT (NAT Overload)**

**Example 3:** In DHCP, the step after Offer? → **Request**

**Example 4:** The IP of `www.example.in` changed 1 hour ago, but some still see the old one. Why? → the **DNS cache (TTL)** has not ended
