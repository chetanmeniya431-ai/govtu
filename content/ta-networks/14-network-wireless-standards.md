---
title_gu: નેટવર્ક અને વાયરલેસ ધોરણો (IEEE, Wi-Fi, Bluetooth)
title_en: Common Network and Wireless Standards
section: ta-networks
order: 14
marks_weight: 4
---

## આ શું છે?
- **Standard (ધોરણ)** = બધી કંપની એકસરખા નિયમ પાળે, જેથી એકનો ફોન બીજાના Wi-Fi સાથે ચાલે. જેમ બધે પ્લગ સરખો.
- **IEEE** (ઇલેક્ટ્રિકલ-ઇલેક્ટ્રોનિક્સ ઇજનેરોની સંસ્થા) એ **802** નામે LAN/MAN ના ધોરણ બનાવ્યા (ફેબ્રુઆરી 19**80** → **80**.2).
- **Wi-Fi** = **IEEE 802.11** (નામ: Wi-Fi Alliance નું).

## નિયમ
### 1. IEEE 802 (ગોખો)

| ધોરણ | શેનું |
|---|---|
| **802.1D** | Spanning Tree (STP) |
| **802.1Q** | **VLAN** |
| **802.1X** | પ્રવેશ ચકાસણી (Port-based NAC) |
| **802.3** | **Ethernet (LAN)** |
| 802.3af / at / bt | PoE (15.4 / 30 / 60–90 W) |
| 802.5 | Token Ring |
| **802.11** | **Wi-Fi (WLAN)** |
| **802.15.1** | **Bluetooth** (મૂળ) |
| **802.15.4** | **Zigbee** (નો આધાર), Thread |
| **802.16** | **WiMAX** (MAN) |
| 802.22 | WRAN (TV white space) |

### 2. Ethernet (802.3)

| નામ | ઝડપ |
|---|---|
| 10BASE-T | 10 Mbps |
| 100BASE-TX | 100 Mbps (Fast) |
| **1000BASE-T** | **1 Gbps** (Gigabit) |
| 10GBASE-T | 10 Gbps |

- વાંચવું: **10** = Mbps, **BASE** = Baseband, **T** = Twisted pair, F/S/L = Fiber. Frame: 64–**1518** byte; **MTU = 1500**.

### 3. Wi-Fi ની પેઢીઓ (સીધું પૂછાય)

| Wi-Fi | ધોરણ | વર્ષ | Band | મહત્તમ |
|---|---|---|---|---|
| (1) | 802.11b | 1999 | 2.4 GHz | 11 Mbps |
| (2) | 802.11a | 1999 | **5 GHz** | 54 Mbps |
| (3) | 802.11g | 2003 | 2.4 | 54 Mbps |
| **Wi-Fi 4** | **802.11n** | 2009 | 2.4 + 5 | 600 Mbps |
| **Wi-Fi 5** | **802.11ac** | 2013 | 5 | 6.9 Gbps |
| **Wi-Fi 6 / 6E** | **802.11ax** | 2021 | 2.4 + 5 (+ **6 GHz** = 6E) | 9.6 Gbps |
| **Wi-Fi 7** | **802.11be** | 2024–25 | 2.4 + 5 + 6 | **46 Gbps** |
| Wi-Fi 8 | 802.11bn | ~2028 | એ જ | **ભરોસા** પર ભાર |

- **2.4 GHz** = દૂર, ધીમું, ભીડ (ચેનલ 1, 6, 11 જુદા) · **5/6 GHz** = નજીક, ઝડપી.
- **ભારત:** જાન્યુઆરી 2026 માં **નીચલો 6 GHz (5925–6425 MHz)** Wi-Fi માટે **લાઇસન્સ-મુક્ત** થયો.
- સુરક્ષા: **WEP** (તૂટેલું) → **WPA** → **WPA2 (AES)** → **WPA3** (સૌથી સારું). **SSID** = નેટવર્કનું નામ.

### 4. ટૂંકા અંતરની ટેકનોલોજી

| | અંતર | ઝડપ | ક્યાં |
|---|---|---|---|
| **NFC** | **~4 cm** | 424 kbps | **Tap & Pay**, Metro card |
| **RFID** | cm – 100 m | ઓછી | **FASTag**, પુસ્તકાલય |
| **Bluetooth** | ~10 m (વર્ગ પ્રમાણે 100 m+) | 1–3 Mbps | Earphone; BLE = ઓછી વીજળી |
| **Zigbee** | 10–100 m, **mesh** | 250 kbps | Smart home, sensor |
| **UWB** | ~10 m, cm ચોકસાઈ | ઊંચી | AirTag |
| **LoRaWAN** | 2–15 km | બહુ ઓછી | ખેતી, મીટર |
| Infrared | 1–5 m, સીધી લીટી | | રિમોટ |

- Bluetooth: ધોરણ હવે **Bluetooth SIG** સંભાળે; નામ — ડેનમાર્કના રાજા Harald Bluetooth; **Piconet** = 1 master + **7** slave; આવૃત્તિ 2.4 GHz.

### 5. બીજી ધોરણ સંસ્થા
**ISO** (OSI, 27001) · **ITU** (ટેલિકોમ; IMT-2020 = 5G) · **3GPP** (4G/5G) · **IETF** (TCP/IP, RFC) · **TIA/EIA** (cable — T568B) · **ANSI** · ભારત: **BIS**, **TSDSI** (ટેલિકોમ).

## ટ્રિક
- **802.3 = તાર, 802.11 = હવા, 802.15 = નજીક, 802.16 = શહેર.**
- **1Q = VLAN ("Q = ક્યુ અલગ"), 1X = "eXamine" (ચકાસણી).**
- Wi-Fi ક્રમ: **"b-a-g-n-ac-ax-be"** → 4 = n, 5 = ac, 6 = ax, 7 = be.
- **NFC = Near (cm), Zigbee = ઝાઝા (mesh), LoRa = Long Range.**

## ઉદાહરણ
**ઉદાહરણ 1:** Wi-Fi 6 નું IEEE ધોરણ? → **802.11ax**

**ઉદાહરણ 2:** ટોલનાકે ગાડી ઊભી રાખ્યા વગર ચુકવણી. ટેકનોલોજી? → **RFID (FASTag)**

**ઉદાહરણ 3:** 1000BASE-T નો અર્થ? → 1000 Mbps, Baseband, Twisted pair

**ઉદાહરણ 4:** Tap & Pay કાર્ડ કયા પર ચાલે? → **NFC** (13.56 MHz)
