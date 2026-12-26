---
title_gu: સેલ્યુલર ટેકનોલોજી (GSM, CDMA, 3G, 4G, 5G)
title_en: "Cellular Technologies: 1G to 5G"
section: ta-networks
order: 12
marks_weight: 5
---

## આ શું છે?
- **Cellular (સેલ્યુલર)** = વિસ્તારને **નાના ષટ્કોણ (Cell)** માં વહેંચો; દરેકમાં એક **ટાવર (Base Station)**. મધપૂડા જેવું.
- **કેમ નાના cell?** એક જ આવૃત્તિ દૂરના cell માં **ફરી વાપરી** શકાય (**Frequency reuse**) → વધુ લોકો.
- ચાલતી ગાડીમાં વાત ચાલુ રહે — ફોન એક ટાવરથી બીજા પર જાય = **Handover / Handoff**.
- **Roaming** = **બીજી કંપની / બીજા દેશના** નેટવર્ક પર ફોન ચાલવો (Handover = ચાલુ વાતે ટાવર બદલવો).
- **G = Generation (પેઢી)**: દર ~10 વર્ષે નવી.

## નિયમ
### 1. પેઢીઓ (કોષ્ટક ગોખો)

| | વર્ષ | ટેકનિક | મહત્તમ ઝડપ | ખાસ |
|---|---|---|---|---|
| **1G** | 1980 ના દાયકા | **Analog** (AMPS), FDMA | 2.4 kbps | ફક્ત અવાજ |
| **2G** | 1991 | **Digital** — **GSM, CDMA (IS-95)** | 64 kbps | **SMS**, SIM |
| 2.5G / 2.75G | | **GPRS / EDGE** | 114 / 384 kbps | MMS, વેબ |
| **3G** | 2001 | **UMTS (WCDMA), CDMA2000**, HSPA | 2 Mbps (HSPA+ 42) | **Video call**, મોબાઇલ ઇન્ટરનેટ |
| **4G** | 2009 | **LTE**, OFDMA, MIMO, **All-IP** | 100 Mbps (ચાલતાં) – 1 Gbps | HD video, **VoLTE** |
| **5G** | 2019 | **NR (New Radio)**, OFDM, Massive MIMO | **20 Gbps** (સિદ્ધાંત) | **1 ms** latency, IoT |
| **6G** | ~2030 | THz, AI, **IMT-2030** | ~1 Tbps (લક્ષ્ય) | |

### 2. GSM vs CDMA (અગત્યનું)

| | **GSM** | **CDMA** |
|---|---|---|
| પૂરું નામ | Global System for Mobile Communications | Code Division Multiple Access |
| વહેંચણી | **TDMA + FDMA** (સમય + આવૃત્તિ) | **દરેકને જુદો કોડ**, એક જ આવૃત્તિ, સાથે |
| **SIM** | **અલગ થાય** (ફોન બદલો, SIM એ જ) | ફોનમાં જ (મોટેભાગે SIM વગર) |
| વપરાશ | દુનિયામાં **સૌથી વધુ** | US ના અમુક, ભારતમાં **બંધ** |
| Handoff | **Hard** (છોડો, પછી પકડો) | **Soft** (બંને પકડો, પછી છોડો) |

- સરખામણી — એક રૂમમાં ઘણા લોકો: **FDMA** = જુદા રૂમ · **TDMA** = વારાફરતી બોલો · **CDMA** = એકસાથે, **જુદી ભાષામાં** · **OFDMA** = ઝીણા-ઝીણા ભાગ (4G/5G).

### 3. 4G LTE
- **LTE = Long Term Evolution**; નેટવર્ક **All-IP** (અવાજ પણ data — **VoLTE**). ટાવર = **eNodeB**. **LTE-Advanced** = ખરું 4G.
- **VoWiFi** = Wi-Fi પર કૉલ · **MIMO** = ઘણા antenna.

### 4. 5G — 3 ઉપયોગ (ખાસ)

| | પૂરું નામ | ઉદાહરણ |
|---|---|---|
| **eMBB** | enhanced Mobile Broadband | 4K/8K, AR/VR |
| **URLLC** | Ultra-Reliable Low-Latency | દૂરથી **ઑપરેશન**, સ્વયં ચાલતી ગાડી |
| **mMTC** | massive Machine-Type | **IoT** — 1 km² માં 10 લાખ સાધન |

- **Band:** Low (700 MHz — **દૂર સુધી**), **Mid (3.3–3.67 GHz — સંતુલન)**, **High / mmWave (26 GHz — સૌથી ઝડપી, ટૂંકું અંતર)**.
- **NSA (Non-Standalone)** = 4G core + 5G radio · **SA (Standalone)** = **પૂરું 5G core** → Network Slicing.
- **Network Slicing** = એક નેટવર્કમાંથી જુદાં કામ માટે જુદા "ભાગ" (એમ્બ્યુલન્સ માટે અલગ) · **Beamforming** = ફોન તરફ જ સિગ્નલ · **Small cells** · **Edge computing (MEC)**.
- ટાવર = **gNodeB**. ધોરણ: **3GPP Release 15** (2018 થી); ITU = **IMT-2020**.

### 5. ભારત
- પહેલો મોબાઇલ કૉલ: **31 જુલાઈ 1995** · 3G: 2008–09 · 4G: 2012 (Airtel, કોલકાતા) · **5G: 1 ઑક્ટોબર 2022** (PM, India Mobile Congress).
- **BSNL નું સ્વદેશી 4G stack** (TCS, C-DOT, Tejas) — PM એ **27 સપ્ટેમ્બર 2025** એ શરૂ કર્યું; ~97,500 ટાવર.
- 5G ટાવર **5.15 લાખ+**; Ericsson (નવેમ્બર 2026): 2026 ના અંતે ભારતમાં **57 કરોડ** 5G જોડાણ — કુલના **44%**.
- **Bharat 6G Vision** (માર્ચ 2023): 2030 સુધીમાં 6G માં આગળ; દુનિયાની 6G patent માં **10%** નું લક્ષ્ય. **Bharat 6G Alliance**.
- કાયદો: **Telecommunications Act, 2023** (જૂનો Telegraph Act 1885 ની જગ્યાએ).
- **eSIM** = ફોનમાં જડેલું SIM · **MNP** = નંબર એ જ, કંપની બદલો · **IMEI** = ફોનનો 15 અંકનો નંબર (`*#06#`) · **Sanchar Saathi / CEIR** = ચોરાયેલો ફોન બંધ કરાવો.

## ટ્રિક
- પેઢી: **"1 અવાજ, 2 SMS, 3 Video call, 4 HD + IP, 5 મશીનો".**
- **GSM = SIM કાઢો; CDMA = કોડ.** ભારતમાં Jio 4G = **LTE** (CDMA નહીં).
- **E-U-M:** eMBB ઝડપ, URLLC ભરોસો, mMTC મશીન.
- આવૃત્તિ **ઊંચી → ઝડપ વધુ, અંતર ઓછું**.

## ઉદાહરણ
**ઉદાહરણ 1:** દૂરથી રોબોટ વડે ઑપરેશન. 5G નો કયો ઉપયોગ? → **URLLC**

**ઉદાહરણ 2:** ગામડામાં એક ટાવરથી દૂર સુધી. કયો band? → **700 MHz (Low band)**

**ઉદાહરણ 3:** 4G માં અવાજ પણ data રૂપે. શું કહેવાય? → **VoLTE**

**ઉદાહરણ 4:** 100 GB ની ફાઇલ 1 Gbps પર કેટલો સમય? → 100 × 8 = 800 Gb ÷ 1 = **800 સેકન્ડ (≈ 13 મિનિટ 20 સે.)**
