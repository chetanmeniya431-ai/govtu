---
title_en: Transmission Media, Bandwidth and Data Transmission
---

## What is it?
- **Transmission Media** = the **path** through which data flows — cable or air.
- **Wired (Guided)** = Twisted Pair, Coaxial, Optical Fiber. **Wireless (Unguided)** = air: Radio, Microwave, Infrared, Satellite.
- **Bandwidth** = the **width** of the road — the **most** data in one second (bps). **Throughput** = what really arrived.

## Rules
### 1. Three cables (important)

| | **Twisted Pair** | **Coaxial** | **Optical Fiber** |
|---|---|---|---|
| What flows | Electricity | Electricity | **Light** |
| Made of | Twisted copper pairs | Copper in the middle, mesh above | **Glass/plastic** |
| Speed | 10 Mbps – 40 Gbps | Medium | **Highest** (Tbps) |
| Distance | **100 m** | ~500 m | **Many km** |
| Price | **Cheapest** | Medium | Costly |
| Interference (EMI) | Yes | Less | **None** |
| Connector | **RJ45** | BNC, F-type | **SC, LC, ST** |
| Examples | LAN, telephone (RJ11) | Cable TV | BharatNet, submarine |

**Twisted Pair:** **UTP** (Unshielded — common) · **STP** (Shielded — less interference). **Why twisted?** It reduces interference (**Crosstalk**).

| Category | Speed |
|---|---|
| Cat 5e | 1 Gbps |
| **Cat 6** | 1 Gbps (100 m), 10 Gbps (55 m) |
| **Cat 6a** | 10 Gbps (100 m) |
| Cat 8 | 25–40 Gbps (30 m) |

- **Straight-through** = different devices (PC–Switch) · **Crossover** = same devices (PC–PC) — new devices understand by themselves with **Auto-MDIX**. Standard: T568A / **T568B**.

### 2. Optical Fiber
- Principle: **Total Internal Reflection**. Parts: **Core** (glass, higher refractive index) → **Cladding** → Jacket.

| | **Single-mode (SMF)** | **Multi-mode (MMF)** |
|---|---|---|
| Core | ~9 µm | 50 / 62.5 µm |
| Light | **Laser** | LED / VCSEL |
| Distance | **Long (10–100+ km)** | Short (~550 m) |
| Colour | Yellow | Orange / Aqua |

### 3. Wireless

| | Frequency | Example |
|---|---|---|
| **Radio wave** | 3 kHz – 1 GHz | FM; **in all directions**, through walls |
| **Microwave** | 1 – 300 GHz | Towers; **Line of sight** |
| **Infrared** | 300 GHz – 400 THz | TV remote; **not through walls** |
| **Satellite** | GEO **35,786 km** | DTH, VSAT; delay (~250 ms); less in LEO (Starlink ~550 km) |
| **Li-Fi** | Visible light | Experimental |

### 4. Direction (Transmission Modes) — important

| | Meaning | Example |
|---|---|---|
| **Simplex** | One direction only | Radio, Keyboard, TV |
| **Half duplex** | Both, but **in turn** | **Walkie-talkie**, Hub |
| **Full duplex** | Both **together** | **Telephone**, Switch |

- **Serial** (bit after bit — USB) vs **Parallel** (together — old printers) · **Synchronous** (with a clock) vs **Asynchronous** (start/stop bits).

### 5. Calculation
- **1 byte = 8 bit** → 100 **Mbps** = 12.5 **MB/s**. **b** (bit) in networks, **B** (Byte) in files.
- **Time = file (bits) ÷ speed (bps)**.
- **Nyquist** (no noise): C = 2B log₂ L · **Shannon** (with noise): **C = B log₂(1 + S/N)**.
- **Modulation** = **putting** data on a wave (device: **Modem**). For analog **AM** (height), **FM** (frequency), **PM** (phase) · for digital **ASK, FSK, PSK**, **QAM** (height + phase — Wi-Fi, 4G, 5G).
- **Baud rate** = how many **signals** per second · **Bit rate = Baud × log₂ L** (L = kinds of signal). 1,000 baud, 16-QAM → 1,000 × 4 = **4,000 bps**.
- **Latency** (delay) · **Jitter** (change in delay) · **Attenuation** (weakening) · **Noise**.
- **Baseband** (one signal — Ethernet) vs **Broadband** (many channels) · **Multiplexing:** FDM (frequency), **TDM** (time), **WDM** (colour of light — fiber), CDM (code).

## Tricks
- **Speed + distance + no interference → Fiber. Cheap + LAN → UTP. Cable TV → Coaxial.**
- **Walkie-Talkie = Half (you must say "over"); phone = Full; radio = Simplex.**
- bit and Byte: **"Mbps ÷ 8 = MB/s"**.
- **S**ingle-mode = **S**uper far.

## Examples
**Example 1:** 50 MB file, 20 Mbps. Time? → 50 × 8 = 400 Mb ÷ 20 = **20 seconds**

**Example 2:** B = 3000 Hz, S/N = 1023. Shannon limit? → 3000 × log₂ 1024 = 3000 × 10 = **30,000 bps**

**Example 3:** Heavy electrical machines nearby. Which cable? → **Optical Fiber** (no effect of EMI)

**Example 4:** Two government buildings 5 km apart. → **Single-mode Fiber**
