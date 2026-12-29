---
title_en: Edge Computing, Robotics, 5G/6G, Digital Identity and Future Trends
---

## What is it?
5 emerging subjects on this page:
- **Edge Computing** = calculation **where the data is made** — treatment at the **village clinic** instead of going to the city hospital.
- **Robotics** = machines that do physical work.
- **5G/6G** = generations of mobile networks.
- **Digital Identity** = proving online "who I am".
- **Future trends.**

## Rules
### 1. Edge Computing

| | **Edge** | **Fog** | **Cloud** |
|---|---|---|---|
| Where | On the device | Nearby gateway | Far data centre |
| Delay | **1–10 ms** | 10–50 ms | 50–200 ms |
| Power | Little | Medium | **Very large** |
| Example | Brakes of a car, a face in CCTV | A factory's server | Monthly report |

- **MEC** (Multi-access Edge Computing) = a server near the 5G tower. **Edge AI / TinyML** = AI on the phone/sensor itself.

### 2. Robotics

| Part | What it does |
|---|---|
| **Sensor** | Sees |
| **Controller** | Brain |
| **Actuator** | Motor, muscle |
| **End Effector** | The **hand** at the end (gripper, welder) |
| **DoF** (Degrees of Freedom) | In how many directions it moves — a usual arm has **6** |

| Type | Example |
|---|---|
| **Industrial** | Welding arm |
| **Cobot** | Works **with** people |
| **Humanoid** | Like a human |
| **AGV / AMR** | In godowns: AGV = on a **fixed** track, AMR = finds the way **itself** |
| **Drone (UAV)** | In the sky |
| **RPA** | A **software** robot (no body) |

- The word **"Robot"**: **Karel Čapek**, 1920 (the play R.U.R.). **Asimov's 3 laws** (1942): do not harm people → obey orders → protect yourself.
- **India:** **Vyommitra** (ISRO, Gaganyaan), **Daksh** (DRDO, bomb disposal), **Bandicoot** (sewer cleaning), Manav.
- **Drones (India):** **Drone Rules 2021**; regulator **DGCA**, portal **Digital Sky**. 5 types by weight: **Nano** ≤ 250 g · **Micro** ≤ 2 kg · **Small** ≤ 25 · **Medium** ≤ 150 · **Large** > 150. In the **Green zone** flying up to 400 feet without permission.

### 3. 5G and 6G

| | **5G** (IMT-2020) | **6G** (IMT-2030) |
|---|---|---|
| Top speed | **20 Gbps** | ITU target **50–200 Gbps** (talk of 1 Tbps in the lab) |
| Delay | **1 ms** | **0.1–1 ms** |
| Uses | **eMBB, URLLC, mMTC** (3) | **6** (below) |
| When | India: **1 October 2022** | ~**2030** |
| Special | mmWave, Network Slicing | **THz**, AI inside, satellites, **sensing** |

**6 uses of 6G (ITU):** Immersive · Massive · **HRLLC** (extremely reliable) · **Ubiquitous Connectivity** (everywhere) · **AI + Communication** · **Integrated Sensing** (the network itself is a radar).

- **Bharat 6G Vision:** 22/23 March **2023**; a leader by **2030**; **Bharat 6G Alliance**; target of **10%** of the world's 6G patents.

### 4. Digital Identity

| Model | Who looks after it | Example |
|---|---|---|
| **Centralised** | One body | **Aadhaar** |
| **Federated** | One login, many places (**SSO**) | **MeriPehchaan**, Google login |
| **Decentralised / SSI** | **The person**, in a wallet | **DID + Verifiable Credential** (W3C) |

- **SSI** (Self-Sovereign Identity): show only the **needed** detail ("above 18: yes", not the date of birth). EU: **Digital Identity Wallet**.

### 5. Future trends (one line)

| Point | Details |
|---|---|
| **Physical AI** | AI + a robot body |
| **Autonomous Vehicle** | **SAE Level 0–5**; 5 = fully automatic |
| **Brain–Computer Interface** | Computer by the brain (Neuralink) |
| **Neuromorphic Chip** | A chip like the brain |
| **3D / 4D Printing** | A thing from layers / changes shape with time |
| **Wearable** | Worn on the body: smart watch, ECG strip |
| **Web3** | Web based on blockchain |
| **Industry 4.0 → 5.0** | automation → **human + machine** together |
| **Green IT** | Less electricity |
| **DNA Storage** | Data in DNA |

## Tricks
- **Quick decision → Edge; heavy calculation → Cloud.**
- **Actuator = muscle; End Effector = finger.**
- **5G has three: e-U-m; 6G = six.** (**6** uses in 6G!)
- **C-F-D: Central → Federated → Decentralised** = control moves from the government to the person.
- **RPA = a robot without a body.**

## Examples
**Example 1:** How far does a car at 100 km/h go in 100 ms? → 27.8 m/s × 0.1 = **≈ 2.8 metres** → so brakes are on the **Edge**

**Example 2:** 5G has 20 Gbps, 6G 200 Gbps. How many times? → **10**

**Example 3:** A robot delivers goods by finding its own way without a track. → **AMR**

**Example 4:** Proving "18+" to a shopkeeper without showing the date of birth. Which model? → **SSI / Verifiable Credential**

**Example 5:** The Indian robot that cleans sewers? → **Bandicoot**
