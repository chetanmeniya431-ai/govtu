---
title_en: "Emerging Trends: Edge, Green Data Centres, AIOps, SDDC"
---

## What is it?
- **Edge Computing** = calculation **where the data is made** — do not ask Gandhinagar for every small thing, let the talati decide.
- **Green Data Centre** = a data centre that uses **less power, less water, less carbon**.
- **AI in Data Centre Operations (AIOps)** = AI itself manages cooling and spots faults **in advance**.
- **SDDC (Software-Defined Data Centre)** = servers, storage, network — **all set up by software** and running automatically.

## Rules
### 1. Edge vs Cloud vs Fog

| | **Edge** | **Fog** | **Cloud** |
|---|---|---|---|
| Where | **On / next to the device** | In between (LAN gateway) | Far, data centre |
| Latency | **Lowest (ms)** | Low | More |
| Power | Low | Medium | **Unlimited** |
| Without internet | Works | A little | No |
| Example | A CCTV recognises a face itself | Gateway of a factory | Analysis of years |

- Benefits: speed, **saves bandwidth**, privacy. Drawbacks: care in many places, security. **5G MEC** = edge near the tower.

### 2. Green Data Centre
- **PUE** (1.0 ideal), **WUE** (water: L/kWh), **CUE** (carbon). In India **BIS** adopted the standard for measuring PUE, **IS/ISO/IEC 30134-2** (2026).

| Remedy | How |
|---|---|
| **Renewable energy** | Solar, wind; **PPA** |
| **Free cooling** | Cold air/water from outside |
| **Hot/Cold aisle containment** | Hot and cold air do not mix |
| **Liquid / Immersion cooling** | Dip servers in a liquid — for **AI GPUs** |
| **Virtualization** | Fewer servers |
| **Reusing heat** | To warm buildings |
| Raise the temperature | ASHRAE: 18–27°C is fine |

- Certificates: **LEED, IGBC, GRIHA, BEE Star**. India's target **Net Zero 2070**. Gujarat policy: **51% green power**.

### 3. AI and the data centre — two sides

| **AI for DC** (AI helps) | **DC for AI** (a DC for AI) |
|---|---|
| **Predictive maintenance** — before a disk fails | **GPU** servers, a lot of power (40–100+ kW per rack) |
| Control of cooling (Google **DeepMind** — cooling power fell by ~**40%**, 2016) | Liquid cooling |
| Finds the unusual in logs, reduces alerts | "**AI Factory**" |
| Capacity planning | Google–**Visakhapatnam** AI hub (~$15 billion) |

- **Steps of AIOps:** Observe (collect) → Engage (understand) → Act (automatic repair).

### 4. SDDC — four parts

| Part | What |
|---|---|
| **SDC — Compute** | Server virtualization (VM) |
| **SDS — Storage** | vSAN, Ceph |
| **SDN — Network** | NSX, OpenFlow |
| **Management / Automation** | Automatic by Policy |

- **HCI (Hyper-Converged Infrastructure)** = compute + storage + network **in one box** by software (Nutanix, vSAN) → the simple road to SDDC.
- The term was made popular by VMware (2012). Benefits: speed, automation, freedom from hardware companies. Challenges: skills, complexity.

### 5. Other trends
**Modular / Micro data centre** · **Underwater** (Microsoft Project Natick — a successful experiment, now closed) · plans for power from **small nuclear reactors (SMR)** · **Lights-out** (without people) · experiments of a **Space data centre**.

## Tricks
- **Edge = the edge (near), Cloud = the cloud (far), Fog = fog (in between).**
- **SDDC = SD-Compute + SD-Storage + SD-Network** — all three are "SD".
- PUE: **lower is better**; Uptime: **higher is better**.
- "GPU + great heat" → **Liquid cooling**.

## Examples
**Example 1:** A driverless car must brake within 10 ms. Where to calculate? → **Edge**

**Example 2:** PUE from 2.0 to 1.25. IT load 500 kW. Saving? → 1,000 − 625 = **375 kW**

**Example 3:** To change a disk before it fails. → **Predictive maintenance (AIOps)**

**Example 4:** compute, storage, network all by software and policy. → **SDDC**
