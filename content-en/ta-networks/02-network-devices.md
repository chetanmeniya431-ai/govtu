---
title_en: Network Components and Devices
---

## What is it?
- In a network, data travels like post. Each device has one job:
  - **NIC** = the **letter box** of your house · **Switch** = the society's **watchman** (knows which house) · **Router** = the **post office** (sends to another city) · **Firewall** = **security** at the gate.
- **MAC address** = the card's permanent address (a birth number) · **IP address** = the present address (changes if you move house).

## Rules
### 1. All devices and their OSI layer (learn the table)

| Device | OSI layer | What it does | What it looks at |
|---|---|---|---|
| **NIC** (Network Interface Card) | 1–2 | Joins the PC to the network; the **MAC address** is here | — |
| **Repeater** | **1** | Makes a weak signal **strong again** | bit |
| **Hub** | **1** | Sends what comes to **everyone** (Broadcast) — unintelligent | bit |
| **Bridge** | **2** | Joins/divides **two LANs** | MAC |
| **Switch** | **2** (L3 switches too) | **Only to the one who needs it** — intelligent | **MAC** |
| **Router** | **3** | Joins **different networks**, finds the path | **IP** |
| **Gateway** | **All (up to 7)** | Translates between networks with **different protocols** | |
| **Modem** | 1 | **Digital ↔ Analog** (MOdulator–DEModulator) | |
| **Wi-Fi Access Point** | 2 | Joins to the LAN without wires | |
| **Firewall** | 3–7 | **Stops** traffic by rules | IP, port, content |

### 2. Hub vs Switch vs Router (important)

| | **Hub** | **Switch** | **Router** |
|---|---|---|---|
| Layer | 1 | 2 | 3 |
| Sends to | Everyone | A specific port | A different network |
| **Collision domain** | **1** (one for all) | **Separate per port** | Separate per port |
| **Broadcast domain** | 1 | **1** (without VLAN) | **Separate per port** |
| Duplex | Half | **Full** | Full |
| Security | Low | Good | More |

### 3. How does a switch learn?
1. A frame comes → it notes the sender's **MAC + port** (**MAC / CAM table**).
2. Receiver known → only that port. Not known → **Flood** (to all).
- **Managed** (VLAN, QoS settings) vs **Unmanaged** · **PoE (Power over Ethernet)** = electricity on the same cable (CCTV, AP) · **STP (Spanning Tree, 802.1D)** = stops circular paths (loops).

### 4. MAC Address
- **48 bits = 6 bytes = 12 hex digits**: `00:1A:2B:3C:4D:5E`. First 24 bits = **OUI (company)**, next 24 = the card. Broadcast = `FF:FF:FF:FF:FF:FF`.
- **ARP** = finds IP → MAC · RARP = MAC → IP (old).
- To see it: Windows `ipconfig /all`, Linux `ip a`.

### 5. Router terms
- **Routing table** · **Default gateway** = the door out of your network (the router's IP).
- **Static routing** (by hand) vs **Dynamic**: **RIP** (hop count, maximum **15**), **OSPF** (link-state, cost), **EIGRP** (Cisco), **BGP** (**internet**, between AS).
- **3 ways:** **Distance vector** = by asking neighbours (**RIP**) · **Link state** = makes the whole map itself (**OSPF**, Dijkstra) · **Path vector** = a list of AS (**BGP**). **Metric** = the "price" of a path (hop, cost) — the **lowest** path wins.

### 6. Others
**Load balancer** (shares the load) · **Proxy** (on your behalf) · **IDS / IPS** (detects / stops attacks) · **ONT** (where fiber enters the house) · **Brouter** (Bridge + Router) · **Patch panel, Rack** (cable arrangement).

## Tricks
- Layers: **"R-H 1, B-S 2, R 3, G all"** — **R**epeater-**H**ub, **B**ridge-**S**witch, **R**outer, **G**ateway.
- **Hub = a loudspeaker (all hear); Switch = a phone (one hears).**
- **Router = stops Broadcast; Switch = stops Collision.**
- "**Different protocols**" → **Gateway**. "**Different networks**" → **Router**.

## Examples
**Example 1:** An 8-port hub and an 8-port switch. How many collision domains? → **1** and **8**

**Example 2:** A 4-port router with 1 switch (24 ports) on each port. Broadcast domains? → **4**

**Example 3:** To extend Ethernet beyond 100 m. The device that only strengthens the signal? → **Repeater**

**Example 4:** Internet over a telephone line — the device that turns Analog into Digital? → **Modem**
