---
title_en: Network Types and Topologies
---

## What is it?
- **Computer Network** = two or more devices **joined to share data and resources** (files, printer, internet).
- **Topology** = **in what shape** the devices are joined — a map of a village's roads.
- **Node** = any connected device · **Protocol** = the rules of talking.
- First in the world: **ARPANET (1969)**. In India: **ERNET (1986)**, **NICNET** (NIC, government), public internet **15 August 1995 (VSNL)**.

## Rules
### 1. By area (small to large)

| | Full name | Area | Example |
|---|---|---|---|
| **BAN** | Body Area | Body | Smart watch |
| **PAN** | Personal Area | ~10 m | **Bluetooth** |
| **LAN** | **Local Area** | Room, building (~1 km) | Office, school |
| **CAN** | Campus Area | College, secretariat | |
| **MAN** | **Metropolitan Area** | **City** | Cable TV, city Wi-Fi |
| **WAN** | **Wide Area** | Country, world | **Internet, GSWAN**, bank |
| **SAN** | **Storage Area** | data centre | Server ↔ storage |

| | LAN | WAN |
|---|---|---|
| Speed | More | Less |
| Owner | One organisation | Many / rented |
| Cost | Less | More |
| Errors | Fewer | More |

### 2. Topology (important)

| Topology | What it is like | Advantage | Drawback |
|---|---|---|---|
| **Bus** | One main cable, **Terminators** at the ends | Cheap | Cable breaks → **everything stops**; collisions |
| **Star** | All joined to a central **Switch/Hub** | **Most used**; one cable breaks, only one stops | **Switch fails → everything stops** |
| **Ring** | A circle; a **Token** goes round | No collisions | One breaks → stops (remedy, Dual ring: old **FDDI** — fiber, 100 Mbps) |
| **Mesh** | Each joined to each | **Most reliable** | **Costliest** |
| **Tree** | A tree of stars | Can be extended | Root breaks → that part stops |
| **Hybrid** | Two or more together | Flexible | Complex |

<svg viewBox="0 0 330 110" width="330" height="110" role="img" aria-label="Topologies: bus, star, ring, mesh">
  <g stroke="#059669" stroke-width="2" fill="none"><line x1="6" y1="45" x2="74" y2="45"/><line x1="18" y1="45" x2="18" y2="22"/><line x1="40" y1="45" x2="40" y2="68"/><line x1="62" y1="45" x2="62" y2="22"/>
  <line x1="122" y1="45" x2="98" y2="20"/><line x1="122" y1="45" x2="146" y2="20"/><line x1="122" y1="45" x2="98" y2="70"/><line x1="122" y1="45" x2="146" y2="70"/><circle cx="205" cy="45" r="25"/>
  <path d="M265 20 L315 20 L315 70 L265 70 Z M265 20 L315 70 M315 20 L265 70"/></g>
  <g fill="#d1fae5" stroke="#059669"><circle cx="18" cy="18" r="6"/><circle cx="40" cy="72" r="6"/><circle cx="62" cy="18" r="6"/><rect x="115" y="38" width="14" height="14"/><circle cx="98" cy="20" r="6"/><circle cx="146" cy="20" r="6"/><circle cx="98" cy="70" r="6"/><circle cx="146" cy="70" r="6"/><circle cx="205" cy="20" r="6"/><circle cx="230" cy="45" r="6"/><circle cx="205" cy="70" r="6"/><circle cx="180" cy="45" r="6"/><circle cx="265" cy="20" r="6"/><circle cx="315" cy="20" r="6"/><circle cx="265" cy="70" r="6"/><circle cx="315" cy="70" r="6"/></g>
  <g font-size="12" fill="currentColor" text-anchor="middle"><text x="40" y="100">Bus</text><text x="122" y="100">Star</text><text x="205" y="100">Ring</text><text x="290" y="100">Mesh</text></g>
</svg>

### 3. Mesh formula (sums are asked)
- **n devices Full mesh → cables = n(n − 1) ÷ 2** · ports in each device = **n − 1**.
- Star: n cable · Ring: n cable · Bus: 1 backbone + n drop line.

### 4. By work

| | **Client–Server** | **Peer-to-Peer (P2P)** |
|---|---|---|
| Who is senior | Server gives, Client asks | **All are equal** |
| Security | Central, good | Less |
| Cost | More | Less |
| Example | Web, bank | Torrent, Blockchain |

### 5. How data travels (Switching)
**Circuit switching** (the whole line is kept busy — old telephone) · **Packet switching** (pieces, by different paths — **internet**) · **Message switching** (whole message store-and-forward).

- 2 types of packet switching: **Datagram** (each piece by its own path, order may change — **IP**) · **Virtual circuit** (path fixed first, all go that way — **MPLS, ATM**).

## Tricks
- **P < L < M < W** — "**Purse, Library, Metro city, World**".
- **Star = if the centre falls, all fall; Mesh = nothing falls (but costly); Bus = main cable; Ring = Token.**
- Used in offices now: **Physical Star**. Logical bus/star — depends on the switch.
- Mesh cables: the handshake question = n(n−1)/2.

## Examples
**Example 1:** 8 devices in Full mesh. Cables? Ports? → 8 × 7 ÷ 2 = **28**, **7** in each

**Example 2:** In an office one PC's cable broke, the others work. Which topology? → **Star**

**Example 3:** GSWAN, which joins all taluka offices of the Gujarat government — which type? → **WAN**

**Example 4:** 45 cables in a Full mesh. How many devices? → n(n−1) = 90 → **10**
