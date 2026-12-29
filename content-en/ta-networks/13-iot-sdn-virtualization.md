---
title_en: IoT, SDN and Network Virtualization
---

## What is it?
- **IoT (Internet of Things)** = everyday things (bulb, meter, water tank) join the internet and **send information themselves**.
- **SDN (Software Defined Networking)** = the network's **brain (decisions) in one place, in software**; switches are only hands and feet. Instead of police at every crossing, **one control room** runs all signals.
- **Network Virtualization** = **many virtual networks** on one real network. **NFV** = turning **boxes** such as firewall and router **into software**.

## Rules
### 1. The 4 layers of IoT

| Layer | What |
|---|---|
| **Perception (Sensing)** | Sensor, RFID |
| **Network** | Sending — Wi-Fi, 5G, LoRa |
| **Processing (Middleware)** | Edge / Cloud |
| **Application** | App — Smart city, farming |

**IoT protocols:** **MQTT** (**publish–subscribe**, broker, light, TCP 1883) · **CoAP** (UDP, like REST) · **HTTP** · **AMQP**.
**By distance:** NFC < BLE < **Zigbee / Z-Wave** < Wi-Fi < **LoRaWAN, NB-IoT (LPWAN — up to km, little battery)**.
- **Risk:** default passwords, no updates → **Mirai botnet (2016)**. (Details: the IoT page of the Emerging Technologies section.)

### 2. The 3 layers of SDN (important)

| Layer | What it does | Link in between |
|---|---|---|
| **Application plane** | Network apps (firewall, load balancing) | **Northbound API** (REST) ↓ |
| **Control Plane** | **The brain — SDN Controller**: decides the path | **Southbound API** (**OpenFlow**) ↓ |
| **Data (Forwarding) Plane** | Switch: only **sends forward** | |

| | Ordinary network | **SDN** |
|---|---|---|
| Brain | In **every** switch/router | In **one Controller** |
| Changes | By hand in each device | **From one place, by program** |
| Company | Tied | Free (open standard) |
| Risk | — | Controller fails/hacked → everything (**Single point of failure**) |

- Controller: **OpenDaylight, ONOS**, Ryu, Cisco ACI · **OpenFlow** = the first southbound standard (Stanford; ONF) · **SD-WAN** = SDN for WAN — chooses the best of many lines (Broadband, 5G, MPLS).

<svg viewBox="0 0 320 130" width="320" height="130" role="img" aria-label="SDN: application on top, controller in the middle, switches below">
  <g fill="#d1fae5" stroke="#059669"><rect x="60" y="6" width="200" height="24" rx="4"/><rect x="90" y="52" width="140" height="26" rx="4"/><rect x="20" y="100" width="70" height="22" rx="4"/><rect x="125" y="100" width="70" height="22" rx="4"/><rect x="230" y="100" width="70" height="22" rx="4"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="160" y="22">Application (Firewall, LB)</text><text x="160" y="69">SDN Controller</text><text x="55" y="115">Switch</text><text x="160" y="115">Switch</text><text x="265" y="115">Switch</text></g>
  <g stroke="currentColor"><line x1="160" y1="30" x2="160" y2="52"/><line x1="130" y1="78" x2="60" y2="100"/><line x1="160" y1="78" x2="160" y2="100"/><line x1="190" y1="78" x2="260" y2="100"/></g>
  <g font-size="10" fill="currentColor"><text x="168" y="45">Northbound API</text><text x="222" y="86">OpenFlow (South)</text></g>
</svg>

### 3. Network Virtualization and NFV

| | **Network Virtualization** | **NFV** |
|---|---|---|
| What | One physical → many **virtual networks** (or the reverse) | Network **services** in software (VM/container) |
| Examples | **VLAN, VXLAN, VRF, VPN** | virtual firewall, virtual router, vEPC |
| Benefit | Separation, made quickly | **Without special boxes**, on ordinary servers |

- Parts of **NFV** (ETSI, 2012): **VNF** (service), **NFVI** (hardware-virtual), **MANO** (management).
- **SDN ≠ NFV, but they work together:** SDN = "**who decides** the path", NFV = "**in what** the service runs".
- **vSwitch** = a virtual switch joining VMs inside a server (Open vSwitch) · **vNIC** = a VM's card · **Overlay** = a network built on top of the physical one (Underlay).

## Tricks
- **S-D-N = "Separate — D(ata) and N(eural/brain) apart".** Keyword: **separating the Control plane from the Data plane**.
- **North = up towards the apps, South = down towards the switches (OpenFlow).**
- **NFV = box (Function) → software.**
- MQTT = "**M**achine **post** — with a broker in between".

## Examples
**Example 1:** The well-known protocol between Controller and Switch in SDN? → **OpenFlow**

**Example 2:** A company runs its firewall in a VM instead of a hardware firewall. → **NFV**

**Example 3:** A soil moisture sensor in a field 10 km away, battery lasts 5 years. → **LoRaWAN / NB-IoT (LPWAN)**

**Example 4:** To change the policy of 500 switches from one place. → **SDN** (Centralized control)
