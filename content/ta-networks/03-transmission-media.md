---
title_gu: ટ્રાન્સમિશન મીડિયા અને ડેટા ટ્રાન્સમિશન
title_en: Transmission Media, Bandwidth and Data Transmission
section: ta-networks
order: 3
marks_weight: 4
---

## આ શું છે?
- **Transmission Media (માધ્યમ)** = ડેટા જેમાંથી વહે તે **રસ્તો** — cable કે હવા.
- **Wired (Guided)** = તાર: Twisted Pair, Coaxial, Optical Fiber. **Wireless (Unguided)** = હવા: Radio, Microwave, Infrared, Satellite.
- **Bandwidth (બૅન્ડવિડ્થ)** = રસ્તાની **પહોળાઈ** — એક સેકન્ડમાં **વધુમાં વધુ** કેટલો ડેટા (bps). **Throughput** = ખરેખર પહોંચ્યો તે.

## નિયમ
### 1. ત્રણ cable (અગત્યનું)

| | **Twisted Pair** | **Coaxial** | **Optical Fiber** |
|---|---|---|---|
| શું વહે | વીજળી | વીજળી | **પ્રકાશ** |
| બનાવટ | તાંબાના વળ આપેલા જોડા | વચ્ચે તાંબું, ઉપર જાળી | **કાચ/પ્લાસ્ટિક** |
| ઝડપ | 10 Mbps – 40 Gbps | મધ્યમ | **સૌથી વધુ** (Tbps) |
| અંતર | **100 m** | ~500 m | **અનેક km** |
| ભાવ | **સૌથી સસ્તું** | મધ્યમ | મોંઘું |
| દખલ (EMI) | થાય | ઓછી | **નહીં** |
| Connector | **RJ45** | BNC, F-type | **SC, LC, ST** |
| ઉદાહરણ | LAN, ટેલિફોન (RJ11) | Cable TV | BharatNet, સબમરીન |

**Twisted Pair:** **UTP** (Unshielded — સામાન્ય) · **STP** (Shielded — દખલ ઓછી). **વળ કેમ?** દખલ (**Crosstalk**) ઘટે.

| Category | ઝડપ |
|---|---|
| Cat 5e | 1 Gbps |
| **Cat 6** | 1 Gbps (100 m), 10 Gbps (55 m) |
| **Cat 6a** | 10 Gbps (100 m) |
| Cat 8 | 25–40 Gbps (30 m) |

- **Straight-through** = જુદાં સાધન (PC–Switch) · **Crossover** = સરખાં (PC–PC) — નવાં સાધન **Auto-MDIX** થી જાતે સમજે. ધોરણ: T568A / **T568B**.

### 2. Optical Fiber
- સિદ્ધાંત: **પૂર્ણ આંતરિક પરાવર્તન (Total Internal Reflection)**. ભાગ: **Core** (કાચ, ઊંચો વક્રીભવનાંક) → **Cladding** → Jacket.

| | **Single-mode (SMF)** | **Multi-mode (MMF)** |
|---|---|---|
| Core | ~9 µm | 50 / 62.5 µm |
| પ્રકાશ | **Laser** | LED / VCSEL |
| અંતર | **લાંબું (10–100+ km)** | ટૂંકું (~550 m) |
| રંગ | પીળો | નારંગી / Aqua |

### 3. Wireless

| | આવૃત્તિ | ઉદાહરણ |
|---|---|---|
| **Radio wave** | 3 kHz – 1 GHz | FM; **બધી દિશામાં**, દીવાલ પાર |
| **Microwave** | 1 – 300 GHz | ટાવર; **Line of sight** |
| **Infrared** | 300 GHz – 400 THz | TV રિમોટ; **દીવાલ પાર નહીં** |
| **Satellite** | GEO **35,786 km** | DTH, VSAT; વિલંબ (~250 ms); LEO (Starlink ~550 km) ઓછો |
| **Li-Fi** | દેખાતો પ્રકાશ | પ્રયોગ |

### 4. દિશા (Transmission Modes) — ખાસ

| | અર્થ | ઉદાહરણ |
|---|---|---|
| **Simplex** | એક જ દિશા | Radio, Keyboard, TV |
| **Half duplex** | બંને, પણ **વારાફરતી** | **Walkie-talkie**, Hub |
| **Full duplex** | બંને **સાથે** | **ટેલિફોન**, Switch |

- **Serial** (એક પછી એક બિટ — USB) vs **Parallel** (સાથે — જૂનું પ્રિન્ટર) · **Synchronous** (ઘડિયાળ સાથે) vs **Asynchronous** (start/stop બિટ).

### 5. ગણતરી
- **1 byte = 8 bit** → 100 **Mbps** = 12.5 **MB/s**. નેટવર્કમાં **b** (bit), ફાઇલમાં **B** (Byte).
- **સમય = ફાઇલ (bit) ÷ ઝડપ (bps)**.
- **Nyquist** (અવાજ વગર): C = 2B log₂ L · **Shannon** (અવાજ સાથે): **C = B log₂(1 + S/N)**.
- **Modulation** = ડેટાને તરંગ પર **બેસાડવો** (સાધન: **Modem**). Analog માટે **AM** (ઊંચાઈ), **FM** (આવૃત્તિ), **PM** (કળા) · Digital માટે **ASK, FSK, PSK**, **QAM** (ઊંચાઈ + કળા — Wi-Fi, 4G, 5G).
- **Baud rate** = સેકન્ડમાં કેટલા **સિગ્નલ** · **Bit rate = Baud × log₂ L** (L = સિગ્નલના પ્રકાર). 1,000 baud, 16-QAM → 1,000 × 4 = **4,000 bps**.
- **Latency** (મોડું થવું) · **Jitter** (મોડામાં વધ-ઘટ) · **Attenuation** (નબળું થવું) · **Noise**.
- **Baseband** (એક સિગ્નલ — Ethernet) vs **Broadband** (ઘણા ચેનલ) · **Multiplexing:** FDM (આવૃત્તિ), **TDM** (સમય), **WDM** (પ્રકાશનો રંગ — fiber), CDM (કોડ).

## ટ્રિક
- **ઝડપ + અંતર + દખલ નહીં → Fiber. સસ્તું + LAN → UTP. Cable TV → Coaxial.**
- **Walkie-Talkie = Half ("ઓવર" બોલવું પડે); ફોન = Full; રેડિયો = Simplex.**
- bit અને Byte: **"Mbps ÷ 8 = MB/s"**.
- **S**ingle-mode = **S**uper દૂર.

## ઉદાહરણ
**ઉદાહરણ 1:** 50 MB ફાઇલ, 20 Mbps. સમય? → 50 × 8 = 400 Mb ÷ 20 = **20 સેકન્ડ**

**ઉદાહરણ 2:** B = 3000 Hz, S/N = 1023. Shannon મર્યાદા? → 3000 × log₂ 1024 = 3000 × 10 = **30,000 bps**

**ઉદાહરણ 3:** નજીકમાં ભારે વીજળીનાં મશીન. કયો cable? → **Optical Fiber** (EMI ની અસર નહીં)

**ઉદાહરણ 4:** 5 km દૂર બે સરકારી ઇમારત. → **Single-mode Fiber**
