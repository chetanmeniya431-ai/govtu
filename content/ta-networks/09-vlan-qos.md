---
title_gu: VLAN અને QoS
title_en: VLAN and QoS (Basic)
section: ta-networks
order: 9
marks_weight: 4
---

## આ શું છે?
- **VLAN (Virtual LAN)** = **એક જ switch** માં **જુદાં-જુદાં નેટવર્ક** બનાવવાં — દીવાલ ચણ્યા વગર ઓરડાના ભાગ. હિસાબ વિભાગ અને મહેમાન Wi-Fi એક જ switch પર, છતાં એકબીજાને ન જુએ.
- **QoS (Quality of Service)** = કયા ટ્રાફિકને **પહેલાં જવા દેવો** — રસ્તા પર **એમ્બ્યુલન્સને પહેલાં**. Video call પહેલાં, મૂવી ડાઉનલોડ પછી.

## નિયમ
### 1. VLAN

| વગર VLAN | VLAN સાથે |
|---|---|
| બધા એક **broadcast domain** | **દરેક VLAN નો પોતાનો** broadcast domain |
| કોઈ પણ કોઈને જુએ | **અલગ → સુરક્ષા** |
| વિભાગ બદલો → cable બદલો | ફક્ત **સેટિંગ** બદલો |

- VLAN **Layer 2** પર. બે VLAN વચ્ચે વાત → **Router કે Layer-3 Switch** જોઈએ (**Inter-VLAN Routing**; "Router-on-a-stick").
- **VLAN ID:** **1 – 4094** (12 બિટ; 0 અને 4095 અનામત). **VLAN 1** = default.
- ધોરણ: **IEEE 802.1Q** — frame માં **4 byte tag** ઉમેરે.

| Port | અર્થ |
|---|---|
| **Access port** | **એક** VLAN; PC, પ્રિન્ટર; tag નહીં |
| **Trunk port** | **ઘણા** VLAN; switch–switch, switch–router; **tag** સાથે |
| Native VLAN | trunk પર tag વગરનું |

- **પ્રકાર:** Data VLAN, **Voice VLAN**, Management VLAN, Guest VLAN. **VXLAN** = data centre માટે 1.6 કરોડ (2²⁴) નેટવર્ક.

<svg viewBox="0 0 330 105" width="330" height="105" role="img" aria-label="VLAN: એક સ્વિચમાં VLAN 10 હિસાબ અને VLAN 20 મહેમાન, trunk થી રાઉટર">
  <rect x="70" y="36" width="150" height="28" fill="#f3f4f6" stroke="#374151"/><rect x="74" y="40" width="68" height="20" fill="#d1fae5" stroke="#059669"/><rect x="148" y="40" width="68" height="20" fill="#fef3c7" stroke="#d97706"/>
  <g font-size="10" text-anchor="middle"><text x="108" y="54" fill="#065f46">VLAN 10</text><text x="182" y="54" fill="#92400e">VLAN 20</text></g>
  <g stroke="currentColor"><line x1="90" y1="60" x2="80" y2="80"/><line x1="125" y1="60" x2="125" y2="80"/><line x1="168" y1="60" x2="165" y2="80"/><line x1="200" y1="60" x2="208" y2="80"/><line x1="220" y1="50" x2="262" y2="50" stroke-width="3"/></g>
  <rect x="262" y="36" width="56" height="28" rx="6" fill="#d1fae5" stroke="#059669"/>
  <g font-size="10" fill="currentColor" text-anchor="middle"><text x="103" y="93">હિસાબ PC</text><text x="187" y="93">મહેમાન</text><text x="242" y="42">Trunk</text><text x="290" y="54">Router</text><text x="145" y="28">એક Switch</text></g>
</svg>

### 2. QoS

**4 માપ:** **Bandwidth** (જગ્યા), **Latency / Delay** (મોડું), **Jitter** (મોડામાં વધ-ઘટ), **Packet loss** (ખોવાવું).

- Voice માટે સારું: Latency **≤ 150 ms**, Jitter **≤ 30 ms**, Loss **≤ 1%**.

**3 રીત (Models):**

| રીત | અર્થ |
|---|---|
| **Best Effort** | કોઈ અગ્રતા નહીં (સામાન્ય ઇન્ટરનેટ) |
| **IntServ** | પહેલેથી **જગ્યા અનામત** (**RSVP**) — મોટા નેટવર્કમાં અઘરું |
| **DiffServ** | packet પર **નિશાન** કરી વર્ગ પ્રમાણે (**DSCP**, 6 બિટ) — **સૌથી વપરાતું** |

**પગલાં:** **Classification** (કયો પ્રકાર) → **Marking** (DSCP / 802.1p CoS) → **Queuing** (લાઇન: FIFO, Priority, WFQ, LLQ) → **Shaping / Policing**.

| **Shaping** | **Policing** |
|---|---|
| વધારાનું **રોકીને પછી મોકલે** | વધારાનું **ફેંકી દે** |
| મોડું થાય, નુકસાન નહીં | ઝડપી, પણ loss |
| **Leaky / Token bucket** થી | |

- **Leaky bucket** = એકધારું ટપકતું · **Token bucket** = બચાવેલા token થી થોડી વાર ઝડપ (burst) ચાલે.

## ટ્રિક
- **VLAN = V for Virtual દીવાલ → Broadcast તૂટે.** VLAN વચ્ચે વાત → **Layer 3**.
- **Access = Aek (એક), Trunk = Truck (ઘણું સામાન).**
- QoS: **Voice > Video > Data > Download**.
- 802.1**Q** = VLAN tag; 802.1**p** = Priority; 802.1**X** = પ્રવેશ ચકાસણી.

## ઉદાહરણ
**ઉદાહરણ 1:** 1 switch, 3 VLAN. Broadcast domain? → **3**

**ઉદાહરણ 2:** VLAN 10 નો PC, VLAN 20 ના PC ને ping નથી કરી શકતો. શું જોઈએ? → **Router / L3 Switch**

**ઉદાહરણ 3:** Zoom call અટકે છે જ્યારે બીજા ડાઉનલોડ કરે. ઉપાય? → **QoS** — voice/video ને અગ્રતા

**ઉદાહરણ 4:** બે switch વચ્ચે VLAN 10, 20, 30 એક જ cable થી. port કેવો? → **Trunk (802.1Q)**
