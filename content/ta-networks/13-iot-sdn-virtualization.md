---
title_gu: IoT નેટવર્ક, SDN અને નેટવર્ક વર્ચ્યુઅલાઇઝેશન
title_en: IoT, SDN and Network Virtualization
section: ta-networks
order: 13
marks_weight: 4
---

## આ શું છે?
- **IoT (Internet of Things)** = રોજની ચીજો (બલ્બ, મીટર, પાણીની ટાંકી) ઇન્ટરનેટ સાથે જોડાઈ **પોતે માહિતી મોકલે**.
- **SDN (Software Defined Networking)** = નેટવર્કનું **મગજ (નિર્ણય) એક જગ્યાએ સોફ્ટવેરમાં**, switch ફક્ત હાથ-પગ. દરેક ચાર રસ્તે પોલીસને બદલે **એક કંટ્રોલ રૂમ** બધાં સિગ્નલ ચલાવે.
- **Network Virtualization** = એક સાચા નેટવર્ક પર **ઘણાં કાલ્પનિક નેટવર્ક**. **NFV** = firewall, router જેવાં **ડબ્બાને સોફ્ટવેર** બનાવવા.

## નિયમ
### 1. IoT ના 4 સ્તર

| સ્તર | શું |
|---|---|
| **Perception (Sensing)** | Sensor, RFID |
| **Network** | મોકલવું — Wi-Fi, 5G, LoRa |
| **Processing (Middleware)** | Edge / Cloud |
| **Application** | એપ — Smart city, ખેતી |

**IoT ના protocol:** **MQTT** (**publish–subscribe**, broker, હળવું, TCP 1883) · **CoAP** (UDP, REST જેવું) · **HTTP** · **AMQP**.
**અંતર પ્રમાણે:** NFC < BLE < **Zigbee / Z-Wave** < Wi-Fi < **LoRaWAN, NB-IoT (LPWAN — km સુધી, ઓછી બેટરી)**.
- **જોખમ:** default પાસવર્ડ, update નહીં → **Mirai botnet (2016)**. (વિગતે: Emerging Technologies વિભાગનું IoT પાનું.)

### 2. SDN ના 3 સ્તર (ખાસ)

| સ્તર | કામ | વચ્ચેનું જોડાણ |
|---|---|---|
| **Application plane** | નેટવર્ક એપ (firewall, load balancing) | **Northbound API** (REST) ↓ |
| **Control Plane** | **મગજ — SDN Controller**: રસ્તો નક્કી કરે | **Southbound API** (**OpenFlow**) ↓ |
| **Data (Forwarding) Plane** | Switch: ફક્ત **આગળ મોકલે** | |

| | સામાન્ય નેટવર્ક | **SDN** |
|---|---|---|
| મગજ | **દરેક** switch/router માં | **એક Controller** માં |
| બદલાવ | એક-એક સાધનમાં હાથે | **એક જગ્યાએથી, પ્રોગ્રામથી** |
| કંપની | બંધાયેલા | મુક્ત (open standard) |
| જોખમ | — | Controller બગડે/હેક → બધું (**Single point of failure**) |

- Controller: **OpenDaylight, ONOS**, Ryu, Cisco ACI · **OpenFlow** = પહેલું southbound ધોરણ (Stanford; ONF) · **SD-WAN** = WAN માટે SDN — ઘણી લાઇન (Broadband, 5G, MPLS) માંથી સારી પસંદ કરે.

<svg viewBox="0 0 320 130" width="320" height="130" role="img" aria-label="SDN: ઉપર એપ્લિકેશન, વચ્ચે કંટ્રોલર, નીચે સ્વિચ">
  <g fill="#d1fae5" stroke="#059669"><rect x="60" y="6" width="200" height="24" rx="4"/><rect x="90" y="52" width="140" height="26" rx="4"/><rect x="20" y="100" width="70" height="22" rx="4"/><rect x="125" y="100" width="70" height="22" rx="4"/><rect x="230" y="100" width="70" height="22" rx="4"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="160" y="22">Application (Firewall, LB)</text><text x="160" y="69">SDN Controller</text><text x="55" y="115">Switch</text><text x="160" y="115">Switch</text><text x="265" y="115">Switch</text></g>
  <g stroke="currentColor"><line x1="160" y1="30" x2="160" y2="52"/><line x1="130" y1="78" x2="60" y2="100"/><line x1="160" y1="78" x2="160" y2="100"/><line x1="190" y1="78" x2="260" y2="100"/></g>
  <g font-size="10" fill="currentColor"><text x="168" y="45">Northbound API</text><text x="222" y="86">OpenFlow (South)</text></g>
</svg>

### 3. Network Virtualization અને NFV

| | **Network Virtualization** | **NFV** |
|---|---|---|
| શું | એક physical → ઘણાં **virtual network** (કે ઊલટું) | network ની **સેવા** ને સોફ્ટવેર (VM/container) માં |
| ઉદાહરણ | **VLAN, VXLAN, VRF, VPN** | virtual firewall, virtual router, vEPC |
| ફાયદો | અલગતા, ઝડપથી બને | **ખાસ ડબ્બા વગર**, સામાન્ય સર્વર પર |

- **NFV** ના ભાગ (ETSI, 2012): **VNF** (સેવા), **NFVI** (હાર્ડવેર-virtual), **MANO** (વ્યવસ્થા).
- **SDN ≠ NFV, પણ સાથે ચાલે:** SDN = "રસ્તો **કોણ નક્કી કરે**", NFV = "સેવા **શેમાં ચાલે**".
- **vSwitch** = સર્વરની અંદર VM ને જોડતી virtual switch (Open vSwitch) · **vNIC** = VM નું card · **Overlay** = physical (Underlay) ઉપર બનાવેલું નેટવર્ક.

## ટ્રિક
- **S-D-N = "Separate — D(ata) અને N(eural/મગજ) અલગ".** કીવર્ડ: **Control plane ને Data plane થી અલગ કરવું**.
- **North = ઉપર એપ તરફ, South = નીચે switch તરફ (OpenFlow).**
- **NFV = ડબ્બો (Function) → સોફ્ટવેર.**
- MQTT = "**M**achine ની **ટપાલ** — broker વચ્ચે".

## ઉદાહરણ
**ઉદાહરણ 1:** SDN માં Controller અને Switch વચ્ચેનો જાણીતો protocol? → **OpenFlow**

**ઉદાહરણ 2:** કંપની હાર્ડવેર firewall ને બદલે VM માં firewall ચલાવે. → **NFV**

**ઉદાહરણ 3:** 10 km દૂર ખેતરનો ભેજ sensor, બેટરી 5 વર્ષ ચાલે. → **LoRaWAN / NB-IoT (LPWAN)**

**ઉદાહરણ 4:** 500 switch ની નીતિ એક જ જગ્યાએથી બદલવી. → **SDN** (Centralized control)
