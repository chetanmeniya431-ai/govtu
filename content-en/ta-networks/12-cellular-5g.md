---
title_en: "Cellular Technologies: 1G to 5G"
---

## What is it?
- **Cellular** = divide an area into **small hexagons (Cells)**, with one **tower (Base Station)** in each. Like a honeycomb.
- **Why small cells?** The same frequency can be **used again** in a distant cell (**Frequency reuse**) → more people.
- A call continues in a moving car — the phone moves from one tower to another = **Handover / Handoff**.
- **Roaming** = the phone works on **another company's / another country's** network (Handover = changing towers during a call).
- **G = Generation**: a new one about every ~10 years.

## Rules
### 1. Generations (learn the table)

| | Year | Technique | Maximum speed | Special |
|---|---|---|---|---|
| **1G** | 1980s | **Analog** (AMPS), FDMA | 2.4 kbps | Voice only |
| **2G** | 1991 | **Digital** — **GSM, CDMA (IS-95)** | 64 kbps | **SMS**, SIM |
| 2.5G / 2.75G | | **GPRS / EDGE** | 114 / 384 kbps | MMS, web |
| **3G** | 2001 | **UMTS (WCDMA), CDMA2000**, HSPA | 2 Mbps (HSPA+ 42) | **Video call**, mobile internet |
| **4G** | 2009 | **LTE**, OFDMA, MIMO, **All-IP** | 100 Mbps (moving) – 1 Gbps | HD video, **VoLTE** |
| **5G** | 2019 | **NR (New Radio)**, OFDM, Massive MIMO | **20 Gbps** (in theory) | **1 ms** latency, IoT |
| **6G** | ~2030 | THz, AI, **IMT-2030** | ~1 Tbps (target) | |

### 2. GSM vs CDMA (important)

| | **GSM** | **CDMA** |
|---|---|---|
| Full name | Global System for Mobile Communications | Code Division Multiple Access |
| Sharing | **TDMA + FDMA** (time + frequency) | **A different code for each**, same frequency, together |
| **SIM** | **Separate** (change the phone, same SIM) | In the phone itself (mostly without SIM) |
| Use | **Most used** in the world | Some in the US, **closed** in India |
| Handoff | **Hard** (leave, then catch) | **Soft** (catch both, then leave) |

- Compare — many people in one room: **FDMA** = separate rooms · **TDMA** = speak in turn · **CDMA** = together, **in different languages** · **OFDMA** = very fine pieces (4G/5G).

### 3. 4G LTE
- **LTE = Long Term Evolution**; the network is **All-IP** (voice is data too — **VoLTE**). Tower = **eNodeB**. **LTE-Advanced** = true 4G.
- **VoWiFi** = calls over Wi-Fi · **MIMO** = many antennas.

### 4. 5G — 3 uses (important)

| | Full name | Example |
|---|---|---|
| **eMBB** | enhanced Mobile Broadband | 4K/8K, AR/VR |
| **URLLC** | Ultra-Reliable Low-Latency | Remote **surgery**, self-driving car |
| **mMTC** | massive Machine-Type | **IoT** — 10 lakh devices in 1 km² |

- **Bands:** Low (700 MHz — **far reach**), **Mid (3.3–3.67 GHz — balance)**, **High / mmWave (26 GHz — fastest, short distance)**.
- **NSA (Non-Standalone)** = 4G core + 5G radio · **SA (Standalone)** = **full 5G core** → Network Slicing.
- **Network Slicing** = separate "slices" of one network for different work (a separate one for ambulances) · **Beamforming** = signal only towards the phone · **Small cells** · **Edge computing (MEC)**.
- Tower = **gNodeB**. Standard: **3GPP Release 15** (from 2018); ITU = **IMT-2020**.

### 5. India
- First mobile call: **31 July 1995** · 3G: 2008–09 · 4G: 2012 (Airtel, Kolkata) · **5G: 1 October 2022** (PM, India Mobile Congress).
- **BSNL's indigenous 4G stack** (TCS, C-DOT, Tejas) — launched by the PM on **27 September 2025**; ~97,500 towers.
- 5G towers **5.15 lakh+**; Ericsson (November 2026): **57 crore** 5G connections in India at the end of 2026 — **44%** of the total.
- **Bharat 6G Vision** (March 2023): to lead in 6G by 2030; target of **10%** of the world's 6G patents. **Bharat 6G Alliance**.
- Law: **Telecommunications Act, 2023** (in place of the old Telegraph Act 1885).
- **eSIM** = a SIM built into the phone · **MNP** = same number, change the company · **IMEI** = the phone's 15-digit number (`*#06#`) · **Sanchar Saathi / CEIR** = get a stolen phone blocked.

## Tricks
- Generations: **"1 voice, 2 SMS, 3 Video call, 4 HD + IP, 5 machines".**
- **GSM = take out the SIM; CDMA = code.** Jio 4G in India = **LTE** (not CDMA).
- **E-U-M:** eMBB speed, URLLC reliability, mMTC machines.
- Frequency **higher → more speed, less distance**.

## Examples
**Example 1:** Surgery by a robot from far away. Which use of 5G? → **URLLC**

**Example 2:** Far reach from one tower in a village. Which band? → **700 MHz (Low band)**

**Example 3:** In 4G voice also goes as data. What is it called? → **VoLTE**

**Example 4:** How long does a 100 GB file take at 1 Gbps? → 100 × 8 = 800 Gb ÷ 1 = **800 seconds (≈ 13 minutes 20 s)**
