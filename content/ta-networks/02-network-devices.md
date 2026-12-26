---
title_gu: નેટવર્કનાં સાધનો (NIC, Switch, Router …)
title_en: Network Components and Devices
section: ta-networks
order: 2
marks_weight: 5
---

## આ શું છે?
- નેટવર્કમાં ડેટા ટપાલની જેમ જાય છે. દરેક સાધનનું એક કામ:
  - **NIC** = તમારા ઘરની **ટપાલપેટી** · **Switch** = સોસાયટીનો **ચોકીદાર** (કયું ઘર એ જાણે) · **Router** = **પોસ્ટ ઑફિસ** (બીજા શહેર મોકલે) · **Firewall** = દરવાજે **સિક્યુરિટી**.
- **MAC address** = કાર્ડનું કાયમી સરનામું (જન્મનો નંબર) · **IP address** = હાલનું સરનામું (ઘર બદલો તો બદલાય).

## નિયમ
### 1. બધાં સાધન અને OSI સ્તર (કોષ્ટક ગોખો)

| સાધન | OSI સ્તર | કામ | શું જુએ |
|---|---|---|---|
| **NIC** (Network Interface Card) | 1–2 | PC ને નેટવર્ક સાથે જોડે; **MAC address** અહીં | — |
| **Repeater** | **1** | નબળું સિગ્નલ **ફરી મજબૂત** કરે | bit |
| **Hub** | **1** | આવેલું **બધાને** મોકલે (Broadcast) — મૂર્ખ | bit |
| **Bridge** | **2** | **બે LAN** જોડે/ભાગ પાડે | MAC |
| **Switch** | **2** (L3 switch પણ) | **ફક્ત જેને જોઈએ તેને** — બુદ્ધિશાળી | **MAC** |
| **Router** | **3** | **જુદાં નેટવર્ક** જોડે, રસ્તો શોધે | **IP** |
| **Gateway** | **બધાં (7 સુધી)** | **જુદા protocol** વાળાં નેટવર્ક વચ્ચે અનુવાદ | |
| **Modem** | 1 | **Digital ↔ Analog** (MOdulator–DEModulator) | |
| **Wi-Fi Access Point** | 2 | wire વગર LAN સાથે જોડે | |
| **Firewall** | 3–7 | નિયમ પ્રમાણે ટ્રાફિક **રોકે** | IP, port, content |

### 2. Hub vs Switch vs Router (ખાસ)

| | **Hub** | **Switch** | **Router** |
|---|---|---|---|
| સ્તર | 1 | 2 | 3 |
| મોકલે | બધાને | ચોક્કસ port | જુદા નેટવર્કમાં |
| **Collision domain** | **1** (બધાનો એક) | **દરેક port અલગ** | દરેક port અલગ |
| **Broadcast domain** | 1 | **1** (VLAN વગર) | **દરેક port અલગ** |
| Duplex | Half | **Full** | Full |
| સુરક્ષા | ઓછી | સારી | વધુ |

### 3. Switch કેવી રીતે શીખે?
1. Frame આવે → મોકલનારનો **MAC + port** નોંધે (**MAC / CAM table**).
2. મેળવનાર ખબર → ફક્ત તે port. ન ખબર → **Flood** (બધાને).
- **Managed** (VLAN, QoS સેટિંગ) vs **Unmanaged** · **PoE (Power over Ethernet)** = એ જ cable થી વીજળી (CCTV, AP) · **STP (Spanning Tree, 802.1D)** = ફરતા રસ્તા (loop) અટકાવે.

### 4. MAC Address
- **48 બિટ = 6 byte = 12 hex અંક**: `00:1A:2B:3C:4D:5E`. પહેલા 24 બિટ = **OUI (કંપની)**, પછીના 24 = કાર્ડ. Broadcast = `FF:FF:FF:FF:FF:FF`.
- **ARP** = IP → MAC શોધે · RARP = MAC → IP (જૂનું).
- જોવા: Windows `ipconfig /all`, Linux `ip a`.

### 5. Router ના શબ્દો
- **Routing table** · **Default gateway** = તમારા નેટવર્કની બહાર જવાનો દરવાજો (router નો IP).
- **Static routing** (હાથે) vs **Dynamic**: **RIP** (hop count, મહત્તમ **15**), **OSPF** (link-state, cost), **EIGRP** (Cisco), **BGP** (**ઇન્ટરનેટ**, AS વચ્ચે).
- **3 રીત:** **Distance vector** = પાડોશીને પૂછીને (**RIP**) · **Link state** = આખો નકશો પોતે બનાવે (**OSPF**, Dijkstra) · **Path vector** = AS ની યાદી (**BGP**). **Metric** = રસ્તાની "કિંમત" (hop, cost) — **ઓછી** હોય તે રસ્તો.

### 6. બીજાં
**Load balancer** (ભાર વહેંચે) · **Proxy** (તમારા વતી) · **IDS / IPS** (હુમલો શોધે / રોકે) · **ONT** (ફાઇબર ઘરે આવે ત્યાં) · **Brouter** (Bridge + Router) · **Patch panel, Rack** (cable ગોઠવણી).

## ટ્રિક
- સ્તર યાદ: **"R-H 1, B-S 2, R 3, G બધાં"** — **R**epeater-**H**ub, **B**ridge-**S**witch, **R**outer, **G**ateway.
- **Hub = માઇક (બધા સાંભળે); Switch = ફોન (એક સાંભળે).**
- **Router = Broadcast રોકે; Switch = Collision રોકે.**
- "**જુદા protocol**" → **Gateway**. "**જુદા નેટવર્ક**" → **Router**.

## ઉદાહરણ
**ઉદાહરણ 1:** 8-port hub અને 8-port switch. Collision domain કેટલાં? → **1** અને **8**

**ઉદાહરણ 2:** 4-port router, દરેક port પર 1 switch (24 port). Broadcast domain? → **4**

**ઉદાહરણ 3:** 100 m થી આગળ Ethernet લંબાવવું. ફક્ત સિગ્નલ મજબૂત કરતું સાધન? → **Repeater**

**ઉદાહરણ 4:** ટેલિફોન લાઇનથી ઇન્ટરનેટ — Analog ને Digital બનાવતું સાધન? → **Modem**
