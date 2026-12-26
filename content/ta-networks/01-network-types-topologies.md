---
title_gu: નેટવર્કના પ્રકાર અને ટોપોલોજી
title_en: Network Types and Topologies
section: ta-networks
order: 1
marks_weight: 5
---

## આ શું છે?
- **કમ્પ્યુટર નેટવર્ક (Computer Network)** = બે કે વધુ સાધન **જોડાઈને ડેટા અને સાધનો વહેંચે** (ફાઇલ, પ્રિન્ટર, ઇન્ટરનેટ).
- **ટોપોલોજી (Topology)** = સાધનો **કયા આકારમાં** જોડાયેલાં છે — ગામના રસ્તાનો નકશો.
- **Node** = જોડાયેલું કોઈ પણ સાધન · **Protocol** = વાત કરવાના નિયમ.
- દુનિયાનું પહેલું: **ARPANET (1969)**. ભારતમાં: **ERNET (1986)**, **NICNET** (NIC, સરકારી), જાહેર ઇન્ટરનેટ **15 ઑગસ્ટ 1995 (VSNL)**.

## નિયમ
### 1. વિસ્તાર પ્રમાણે (નાનાથી મોટું)

| | પૂરું નામ | વિસ્તાર | ઉદાહરણ |
|---|---|---|---|
| **BAN** | Body Area | શરીર | Smart watch |
| **PAN** | Personal Area | ~10 m | **Bluetooth** |
| **LAN** | **Local Area** | ઓરડો, ઇમારત (~1 km) | કચેરી, શાળા |
| **CAN** | Campus Area | કૉલેજ, સચિવાલય | |
| **MAN** | **Metropolitan Area** | **શહેર** | Cable TV, શહેર Wi-Fi |
| **WAN** | **Wide Area** | દેશ, દુનિયા | **ઇન્ટરનેટ, GSWAN**, બેંક |
| **SAN** | **Storage Area** | data centre | સર્વર ↔ સ્ટોરેજ |

| | LAN | WAN |
|---|---|---|
| ઝડપ | વધુ | ઓછી |
| માલિક | એક સંસ્થા | ઘણા / ભાડે |
| ખર્ચ | ઓછો | વધુ |
| ભૂલ (error) | ઓછી | વધુ |

### 2. ટોપોલોજી (અગત્યનું)

| ટોપોલોજી | કેવી | ફાયદો | ખામી |
|---|---|---|---|
| **Bus** | એક મુખ્ય cable, છેડે **Terminator** | સસ્તું | cable તૂટે → **બધું બંધ**; ટકરાવ |
| **Star** | બધા વચ્ચેના **Switch/Hub** સાથે | **સૌથી વપરાતું**; એક cable તૂટે તો એક જ બંધ | **Switch બગડે → બધું બંધ** |
| **Ring** | ગોળ; **Token** ફરે | ટકરાવ નહીં | એક તૂટે → અટકે (Dual ring ઉપાય: જૂનું **FDDI** — fiber, 100 Mbps) |
| **Mesh** | દરેક દરેક સાથે | **સૌથી ભરોસાપાત્ર** | **સૌથી મોંઘું** |
| **Tree** | Star નું વૃક્ષ | વિસ્તારી શકાય | મૂળ તૂટે → ભાગ બંધ |
| **Hybrid** | બે કે વધુ ભેગી | લવચીક | જટિલ |

<svg viewBox="0 0 330 110" width="330" height="110" role="img" aria-label="ટોપોલોજી: bus, star, ring, mesh">
  <g stroke="#059669" stroke-width="2" fill="none"><line x1="6" y1="45" x2="74" y2="45"/><line x1="18" y1="45" x2="18" y2="22"/><line x1="40" y1="45" x2="40" y2="68"/><line x1="62" y1="45" x2="62" y2="22"/>
  <line x1="122" y1="45" x2="98" y2="20"/><line x1="122" y1="45" x2="146" y2="20"/><line x1="122" y1="45" x2="98" y2="70"/><line x1="122" y1="45" x2="146" y2="70"/><circle cx="205" cy="45" r="25"/>
  <path d="M265 20 L315 20 L315 70 L265 70 Z M265 20 L315 70 M315 20 L265 70"/></g>
  <g fill="#d1fae5" stroke="#059669"><circle cx="18" cy="18" r="6"/><circle cx="40" cy="72" r="6"/><circle cx="62" cy="18" r="6"/><rect x="115" y="38" width="14" height="14"/><circle cx="98" cy="20" r="6"/><circle cx="146" cy="20" r="6"/><circle cx="98" cy="70" r="6"/><circle cx="146" cy="70" r="6"/><circle cx="205" cy="20" r="6"/><circle cx="230" cy="45" r="6"/><circle cx="205" cy="70" r="6"/><circle cx="180" cy="45" r="6"/><circle cx="265" cy="20" r="6"/><circle cx="315" cy="20" r="6"/><circle cx="265" cy="70" r="6"/><circle cx="315" cy="70" r="6"/></g>
  <g font-size="12" fill="currentColor" text-anchor="middle"><text x="40" y="100">Bus</text><text x="122" y="100">Star</text><text x="205" y="100">Ring</text><text x="290" y="100">Mesh</text></g>
</svg>

### 3. Mesh નું સૂત્ર (ગણતરી પૂછાય)
- **n સાધન Full mesh → cable = n(n − 1) ÷ 2** · દરેક સાધનમાં port = **n − 1**.
- Star: n cable · Ring: n cable · Bus: 1 backbone + n drop line.

### 4. કામ પ્રમાણે

| | **Client–Server** | **Peer-to-Peer (P2P)** |
|---|---|---|
| કોણ મોટો | Server આપે, Client માગે | **બધા સરખા** |
| સુરક્ષા | કેન્દ્રિત, સારી | ઓછી |
| ખર્ચ | વધુ | ઓછો |
| ઉદાહરણ | વેબ, બેંક | Torrent, Blockchain |

### 5. કેવી રીતે ડેટા જાય (Switching)
**Circuit switching** (આખી લાઇન રોકાય — જૂનો ટેલિફોન) · **Packet switching** (ટુકડા, જુદા રસ્તે — **ઇન્ટરનેટ**) · **Message switching** (આખો સંદેશ store-and-forward).

- Packet switching ના 2 પ્રકાર: **Datagram** (દરેક ટુકડો પોતાના રસ્તે, ક્રમ બદલાય — **IP**) · **Virtual circuit** (પહેલાં રસ્તો નક્કી, બધા એ જ રસ્તે — **MPLS, ATM**).

## ટ્રિક
- **P < L < M < W** — "**પર્સ, લાઇબ્રેરી, મહાનગર, વિશ્વ**".
- **Star = કેન્દ્ર પડે તો બધું; Mesh = કંઈ ન પડે (પણ મોંઘું); Bus = મુખ્ય cable; Ring = Token.**
- હાલ ઓફિસમાં વપરાતી: **Physical Star**. Logical bus/star — Switch પર આધાર.
- Mesh cable: હાથ મિલાવવાનો પ્રશ્ન = n(n−1)/2.

## ઉદાહરણ
**ઉદાહરણ 1:** 8 સાધન Full mesh. Cable? Port? → 8 × 7 ÷ 2 = **28**, દરેકમાં **7**

**ઉદાહરણ 2:** કચેરીમાં એક PC નો cable તૂટ્યો, બાકીના ચાલે છે. કઈ ટોપોલોજી? → **Star**

**ઉદાહરણ 3:** ગુજરાત સરકારની તમામ તાલુકા કચેરીઓને જોડતું GSWAN — કયો પ્રકાર? → **WAN**

**ઉદાહરણ 4:** Full mesh માં 45 cable. કેટલાં સાધન? → n(n−1) = 90 → **10**
