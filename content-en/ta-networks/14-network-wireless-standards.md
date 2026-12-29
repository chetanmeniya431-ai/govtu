---
title_en: Common Network and Wireless Standards
---

## What is it?
- **Standard** = all companies follow the same rules, so one's phone works with another's Wi-Fi. Like the same plug everywhere.
- **IEEE** (the institute of electrical and electronics engineers) made the LAN/MAN standards under the name **802** (February 19**80** → **80**.2).
- **Wi-Fi** = **IEEE 802.11** (the name is from the Wi-Fi Alliance).

## Rules
### 1. IEEE 802 (learn by heart)

| Standard | For what |
|---|---|
| **802.1D** | Spanning Tree (STP) |
| **802.1Q** | **VLAN** |
| **802.1X** | Entry check (Port-based NAC) |
| **802.3** | **Ethernet (LAN)** |
| 802.3af / at / bt | PoE (15.4 / 30 / 60–90 W) |
| 802.5 | Token Ring |
| **802.11** | **Wi-Fi (WLAN)** |
| **802.15.1** | **Bluetooth** (original) |
| **802.15.4** | Base of **Zigbee**, Thread |
| **802.16** | **WiMAX** (MAN) |
| 802.22 | WRAN (TV white space) |

### 2. Ethernet (802.3)

| Name | Speed |
|---|---|
| 10BASE-T | 10 Mbps |
| 100BASE-TX | 100 Mbps (Fast) |
| **1000BASE-T** | **1 Gbps** (Gigabit) |
| 10GBASE-T | 10 Gbps |

- Reading it: **10** = Mbps, **BASE** = Baseband, **T** = Twisted pair, F/S/L = Fiber. Frame: 64–**1518** byte; **MTU = 1500**.

### 3. Generations of Wi-Fi (asked directly)

| Wi-Fi | Standard | Year | Band | Maximum |
|---|---|---|---|---|
| (1) | 802.11b | 1999 | 2.4 GHz | 11 Mbps |
| (2) | 802.11a | 1999 | **5 GHz** | 54 Mbps |
| (3) | 802.11g | 2003 | 2.4 | 54 Mbps |
| **Wi-Fi 4** | **802.11n** | 2009 | 2.4 + 5 | 600 Mbps |
| **Wi-Fi 5** | **802.11ac** | 2013 | 5 | 6.9 Gbps |
| **Wi-Fi 6 / 6E** | **802.11ax** | 2021 | 2.4 + 5 (+ **6 GHz** = 6E) | 9.6 Gbps |
| **Wi-Fi 7** | **802.11be** | 2024–25 | 2.4 + 5 + 6 | **46 Gbps** |
| Wi-Fi 8 | 802.11bn | ~2028 | same | Stress on **reliability** |

- **2.4 GHz** = far, slow, crowded (channels 1, 6, 11 are separate) · **5/6 GHz** = near, fast.
- **India:** in January 2026 the **lower 6 GHz (5925–6425 MHz)** became **licence-free** for Wi-Fi.
- Security: **WEP** (broken) → **WPA** → **WPA2 (AES)** → **WPA3** (best). **SSID** = name of the network.

### 4. Short-distance technology

| | Distance | Speed | Where |
|---|---|---|---|
| **NFC** | **~4 cm** | 424 kbps | **Tap & Pay**, Metro card |
| **RFID** | cm – 100 m | Low | **FASTag**, library |
| **Bluetooth** | ~10 m (100 m+ by class) | 1–3 Mbps | Earphone; BLE = low power |
| **Zigbee** | 10–100 m, **mesh** | 250 kbps | Smart home, sensor |
| **UWB** | ~10 m, cm accuracy | High | AirTag |
| **LoRaWAN** | 2–15 km | Very low | Farming, meters |
| Infrared | 1–5 m, straight line | | Remote |

- Bluetooth: the standard is now kept by the **Bluetooth SIG**; named after King Harald Bluetooth of Denmark; **Piconet** = 1 master + **7** slaves; frequency 2.4 GHz.

### 5. Other standards bodies
**ISO** (OSI, 27001) · **ITU** (telecom; IMT-2020 = 5G) · **3GPP** (4G/5G) · **IETF** (TCP/IP, RFC) · **TIA/EIA** (cable — T568B) · **ANSI** · India: **BIS**, **TSDSI** (telecom).

## Tricks
- **802.3 = wire, 802.11 = air, 802.15 = near, 802.16 = city.**
- **1Q = VLAN ("Q = separate Queues"), 1X = "eXamine" (checking).**
- Wi-Fi order: **"b-a-g-n-ac-ax-be"** → 4 = n, 5 = ac, 6 = ax, 7 = be.
- **NFC = Near (cm), Zigbee = Zig-zag through many (mesh), LoRa = Long Range.**

## Examples
**Example 1:** The IEEE standard of Wi-Fi 6? → **802.11ax**

**Example 2:** Payment at a toll without stopping the car. Technology? → **RFID (FASTag)**

**Example 3:** Meaning of 1000BASE-T? → 1000 Mbps, Baseband, Twisted pair

**Example 4:** What do Tap & Pay cards work on? → **NFC** (13.56 MHz)
