---
title_en: Data Centre Basics and Tiers
---

## What is it?
- **Data Centre** = a **special building** to keep thousands of servers — power, cooling, internet and security for 24 hours. Like a **cold storage** for milk: if power goes the goods spoil, so a generator is a must.
- When you open DigiLocker or Digital Gujarat, the server that answers is in such a building.
- **Downtime** = the time the service was **off** · **Uptime** = the time it was on · **Redundancy** = an **extra device** kept ready (a spare tyre).

## Rules
### 1. Parts of a data centre

| Part | What |
|---|---|
| **Compute** | Server: **Tower, Rack, Blade**. Height of a rack in **U** (1U = 1.75 inch; a normal rack is **42U**) |
| **Storage** | DAS, NAS, SAN |
| **Network** | Switch, Router, Firewall — modern design **Spine–Leaf** |
| **Power** | Grid → **UPS** (at once, a few minutes) → **DG set** (generator, long time) → **PDU** |
| **Cooling** | **CRAC / CRAH** (AC), **Hot aisle – Cold aisle**, raised floor, **Liquid / Immersion cooling** (AI servers) |
| **Physical security** | Biometric, CCTV, **Mantrap**, fire suppression (**gas — FM-200 / Novec, not water**) |
| **Monitoring** | **DCIM** (Data Centre Infrastructure Management), **BMS** |

### 2. The 4 Tiers of the Uptime Institute (important)

| Tier | Name | Redundancy | Uptime | Down per year |
|---|---|---|---|---|
| **I** | Basic | **N** (nothing extra) | 99.671% | **28.8 hours** |
| **II** | Redundant components | **N+1** | 99.741% | **22 hours** |
| **III** | **Concurrently Maintainable** — repair without stopping | **N+1**, two paths (one active) | **99.982%** | **1.6 hours** |
| **IV** | **Fault Tolerant** — runs even on a fault | **2N / 2(N+1)**, two active paths | **99.995%** | **26.3 minutes** |

- **N** = as much as needed; **N+1** = one extra; **2N** = a whole second set. 5 UPS needed: N = 5, N+1 = 6, 2N = **10**.
- Another standard: **ANSI/TIA-942** (Rated 1–4).

### 3. Types

| Type | Whose |
|---|---|
| **Enterprise / Captive** | One's own organisation |
| **Colocation** | Space and power on rent, **servers are yours** |
| **Hyperscale** | Huge ones like Google, AWS (5,000+ servers) |
| **Edge** | A small one near the user |
| **Modular / Container** | In a ready-made box |

### 4. Saving power — PUE
- **PUE = power of the whole data centre ÷ power of IT equipment**. **Ideal = 1.0**. Lower = better. (World average ~1.5.)
- **DCiE = (1 ÷ PUE) × 100%**. **WUE** = water, **CUE** = carbon.

### 5. India and Gujarat
- **NIC's National Data Centres:** Shastri Park (Delhi), Hyderabad, Pune, Bhubaneswar. In every state an **SDC (State Data Centre)** — under NeGP.
- **GSDC (Gujarat State Data Centre), Gandhinagar** — 2010; looked after by DST / GIL.
- India's capacity: about 1.6–1.8 GW in mid 2026; **nearly half in Mumbai**.
- **Viksit Gujarat Data Centre Policy 2026–29** (9 July 2026): target **7.5 GW**, investment ₹6 lakh crore+, main place **Dholera**; at least 150 MW IT load; **51% green power** compulsory.

## Tricks
- Tier down time: **"28 – 22 – 1.6 hours – 26 minutes"**.
- **Tier 3 = "**repair** without stopping" (Maintainable); Tier 4 = "runs even on a **fault**" (Fault Tolerant).**
- UPS = **minutes**, Generator = **hours**.
- PUE **cannot be below** 1 — an option of 0.8 is wrong.

## Examples
**Example 1:** Total power 1,500 kW, IT equipment 1,000 kW. PUE, DCiE? → **1.5**, 66.7%

**Example 2:** PUE fell from 1.6 to 1.3, IT load 2,000 kW. Saving? → 3,200 − 2,600 = **600 kW**

**Example 3:** The UPS must be changed but the service must not stop. Lowest Tier? → **Tier III**

**Example 4:** Why not water to put out a fire in a data centre? → equipment is spoiled → **gas (FM-200)**
