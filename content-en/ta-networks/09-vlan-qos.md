---
title_en: VLAN and QoS (Basic)
---

## What is it?
- **VLAN (Virtual LAN)** = making **separate networks** in **one switch** — dividing a room without building a wall. Accounts department and guest Wi-Fi on the same switch, yet they cannot see each other.
- **QoS (Quality of Service)** = which traffic to **let go first** — an **ambulance first** on the road. Video call first, movie download later.

## Rules
### 1. VLAN

| Without VLAN | With VLAN |
|---|---|
| All in one **broadcast domain** | **Each VLAN has its own** broadcast domain |
| Anyone can see anyone | **Separate → security** |
| Change department → change the cable | Only change a **setting** |

- VLAN is at **Layer 2**. For two VLANs to talk → a **Router or Layer-3 Switch** is needed (**Inter-VLAN Routing**; "Router-on-a-stick").
- **VLAN ID:** **1 – 4094** (12 bits; 0 and 4095 are reserved). **VLAN 1** = default.
- Standard: **IEEE 802.1Q** — adds a **4 byte tag** to the frame.

| Port | Meaning |
|---|---|
| **Access port** | **One** VLAN; PC, printer; no tag |
| **Trunk port** | **Many** VLANs; switch–switch, switch–router; with **tags** |
| Native VLAN | Untagged traffic on a trunk |

- **Types:** Data VLAN, **Voice VLAN**, Management VLAN, Guest VLAN. **VXLAN** = 1.6 crore (2²⁴) networks, for data centres.

<svg viewBox="0 0 330 105" width="330" height="105" role="img" aria-label="VLAN: in one switch VLAN 10 accounts and VLAN 20 guests, trunk to the router">
  <rect x="70" y="36" width="150" height="28" fill="#f3f4f6" stroke="#374151"/><rect x="74" y="40" width="68" height="20" fill="#d1fae5" stroke="#059669"/><rect x="148" y="40" width="68" height="20" fill="#fef3c7" stroke="#d97706"/>
  <g font-size="10" text-anchor="middle"><text x="108" y="54" fill="#065f46">VLAN 10</text><text x="182" y="54" fill="#92400e">VLAN 20</text></g>
  <g stroke="currentColor"><line x1="90" y1="60" x2="80" y2="80"/><line x1="125" y1="60" x2="125" y2="80"/><line x1="168" y1="60" x2="165" y2="80"/><line x1="200" y1="60" x2="208" y2="80"/><line x1="220" y1="50" x2="262" y2="50" stroke-width="3"/></g>
  <rect x="262" y="36" width="56" height="28" rx="6" fill="#d1fae5" stroke="#059669"/>
  <g font-size="10" fill="currentColor" text-anchor="middle"><text x="103" y="93">Accounts PC</text><text x="187" y="93">Guest</text><text x="242" y="42">Trunk</text><text x="290" y="54">Router</text><text x="145" y="28">One Switch</text></g>
</svg>

### 2. QoS

**4 measures:** **Bandwidth** (space), **Latency / Delay**, **Jitter** (change in delay), **Packet loss**.

- Good for voice: Latency **≤ 150 ms**, Jitter **≤ 30 ms**, Loss **≤ 1%**.

**3 Models:**

| Model | Meaning |
|---|---|
| **Best Effort** | No priority (ordinary internet) |
| **IntServ** | **Reserves space** in advance (**RSVP**) — hard in a large network |
| **DiffServ** | Packets are **marked** and treated by class (**DSCP**, 6 bits) — **most used** |

**Steps:** **Classification** (which type) → **Marking** (DSCP / 802.1p CoS) → **Queuing** (line: FIFO, Priority, WFQ, LLQ) → **Shaping / Policing**.

| **Shaping** | **Policing** |
|---|---|
| **Holds the extra and sends it later** | **Throws away** the extra |
| Delay, no loss | Fast, but loss |
| By **Leaky / Token bucket** | |

- **Leaky bucket** = drips at a steady rate · **Token bucket** = saved tokens allow speed for a while (burst).

## Tricks
- **VLAN = V for Virtual wall → breaks up Broadcast.** Talk between VLANs → **Layer 3**.
- **Access = A single one, Trunk = Truck (a lot of goods).**
- QoS: **Voice > Video > Data > Download**.
- 802.1**Q** = VLAN tag; 802.1**p** = Priority; 802.1**X** = entry check.

## Examples
**Example 1:** 1 switch, 3 VLANs. Broadcast domains? → **3**

**Example 2:** A PC in VLAN 10 cannot ping a PC in VLAN 20. What is needed? → **Router / L3 Switch**

**Example 3:** A Zoom call gets stuck when others download. Remedy? → **QoS** — priority to voice/video

**Example 4:** VLANs 10, 20, 30 between two switches on one cable. What kind of port? → **Trunk (802.1Q)**
