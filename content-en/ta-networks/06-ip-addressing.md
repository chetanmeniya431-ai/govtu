---
title_en: IPv4 Addressing and Subnetting
---

## What is it?
- **IP Address** = the **address** of a device in a network. **IPv4** = **32 bits**, 4 parts (octets), each 0–255: `192.168.1.10`.
- An address has 2 parts: **Network** (which society) + **Host** (which house).
- **Subnet Mask** = shows how many bits belong to the network: `255.255.255.0` = **/24** (first 24 bits are network).
- **Subnetting** = dividing a large network into **smaller parts** — plots of a big field.

## Rules
### 1. Classes of IPv4 (Classful) — learn by heart

| Class | First octet | Default mask | Hosts in each | Use |
|---|---|---|---|---|
| **Class A** | **1 – 126** | 255.0.0.0 (/8) | 1,67,77,214 | Very large |
| **Class B** | **128 – 191** | 255.255.0.0 (/16) | 65,534 | Medium |
| **Class C** | **192 – 223** | 255.255.255.0 (/24) | **254** | Small |
| **Class D** | 224 – 239 | — | — | **Multicast** |
| **Class E** | 240 – 255 | — | — | Research |

- **127.x.x.x = Loopback** (your own PC; `127.0.0.1` = localhost).

### 2. Special addresses

| | Range |
|---|---|
| **Private** (home/office; does not work on the internet) — RFC 1918 | **10.0.0.0/8**, **172.16.0.0/12** (172.16–172.31), **192.168.0.0/16** |
| **APIPA** (when DHCP is not found) | **169.254.x.x** |
| CGNAT | 100.64.0.0/10 |
| Broadcast (local) | 255.255.255.255 |
| Default route | 0.0.0.0 |

### 3. Subnetting formulas
- **Hosts = 2ʰ − 2** (h = remaining bits; −2 = **Network address** and **Broadcast address**).
- **Block size = 256 − the last octet** of the mask.

| CIDR | Mask | Block | Host |
|---|---|---|---|
| /24 | .0 | 256 | **254** |
| /25 | .128 | 128 | 126 |
| /26 | **.192** | 64 | 62 |
| /27 | **.224** | 32 | 30 |
| /28 | **.240** | 16 | 14 |
| /29 | .248 | 8 | 6 |
| /30 | .252 | 4 | **2** (router–router) |

- **CIDR** (Classless Inter-Domain Routing, 1993) = without classes, `/n` · **VLSM** = subnets of different sizes · **Supernetting** = joining small ones.

### 4. Method — 4 steps (`192.168.10.75/26`)
1. Mask 255.255.255.**192** → Block = 256 − 192 = **64**
2. Blocks: 0, **64**, 128, 192 → 75 is in 64–127
3. **Network = 192.168.10.64**, **Broadcast = 192.168.10.127**
4. Hosts = **.65 to .126** (62)

### 5. Others
- **Public vs Private** — **NAT** is needed to go outside · **Static vs Dynamic** (DHCP).
- **Unicast** (to one) · **Broadcast** (to all) · **Multicast** (to a group).
- ICANN / IANA → region: **APNIC** (Asia) → India: **IRINN** (NIXI). IPv4 total 2³² ≈ **430 crore** — finished → **IPv6**.

## Tricks
- Classes: **"126, 191, 223"** — learn the three ends (A ≤ 126, B ≤ 191, C ≤ 223).
- **Last number of the mask:** 128, 192, 224, 240, 248, 252 — half is added each time.
- If 169.254 is seen → **DHCP is not working**.
- In the network address host bits are **all 0**, in the broadcast **all 1**.

## Examples
**Example 1:** Which class is 172.20.5.1? Private? → **B**, and it is within 172.16–31 → **Private**

**Example 2:** How many hosts in /27? → 2⁵ − 2 = **30**

**Example 3:** Divide 200.10.20.0/24 among 6 departments. → 2³ = 8 ≥ 6 → 3 bits → **/27**, 30 hosts in each

**Example 4:** Network and broadcast of 10.1.1.100/28? → Block 16: 96–111 → **10.1.1.96**, **10.1.1.111**

**Example 5:** The smallest subnet for 50 PCs? → **/26** with 62 hosts
