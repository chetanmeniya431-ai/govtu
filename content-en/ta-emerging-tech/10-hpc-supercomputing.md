---
title_en: High Performance Computing (HPC), Supercomputing and National Supercomputing Mission
---

## What is it?
- **Supercomputer** = **lakhs of times** faster than an ordinary computer. **HPC (High Performance Computing)** = a way to make thousands of processors work **together**.
- If 1 person writes 1,000 pages it takes 1,000 hours; if **1,000 people** write, 1 hour. This is **Parallel Processing**.
- **FLOPS** = **Floating Point Operations Per Second** — how many decimal calculations in 1 second. The speed of a supercomputer is measured in this (**not in GHz**).

## Rules
### 1. Measures of FLOPS (learn by heart)

| | How much | Remember |
|---|---|---|
| **Giga** FLOPS | 10⁹ | billion |
| **Tera** | 10¹² | |
| **Peta** (PF) | **10¹⁵** | India's supercomputers |
| **Exa** (EF, Exaflop) | **10¹⁸** | The world's top ones |
| **Zetta** | 10²¹ | Future |

- Each step is **× 1,000**.

### 2. Parts of an HPC Cluster

| Part | What it does |
|---|---|
| **Compute Node** | Calculation (CPU + **GPU**) |
| **Login / Head Node** | The user's door |
| **Interconnect** | Very fast cable (**InfiniBand**; India's **Trinetra**) |
| **Parallel Storage** | Lustre |
| **Scheduler** | Gives turns (Slurm) |

**Flynn's Taxonomy:**

| | Meaning | Example |
|---|---|---|
| **SISD** | 1 instruction, 1 data | Old PC |
| **SIMD** | **1 instruction, many data** | **GPU** |
| **MISD** | many instructions, 1 data | Rare |
| **MIMD** | many instructions, many data | **multi-core, cluster** |

- **CPU** = a few clever workers; **GPU** = thousands of simple workers (AI, graphics).
- **To write parallel code:** **MPI** (**messages** between different nodes) · **OpenMP** (**shared memory** in one node) · **CUDA** (NVIDIA's **GPU**).
- **Amdahl's Law:** speed = 1 ÷ [(1 − P) + P/N]. P = the part that can be parallel, N = processors. **The part that cannot be parallel sets the limit.**

### 3. World — TOP500
**2 times** a year (June, November); measure: **HPL (Linpack)**. For low power: **Green500**.

| Rank (**November 2026**) | Name | Country | Speed |
|---|---|---|---|
| **1** | **LineShine** (Shenzhen) | **China** | **2.198 EF** |
| 2 | **El Capitan** | US | 1.809 EF |
| 3 | Frontier | US | 1.353 EF |
| 4 | Aurora | US | 1.012 EF |
| 5 | **JUPITER** | Germany | 1.000 EF |

- LineShine is first since **June 2026**; before it El Capitan. (If old notes say El Capitan, correct them.)

### 4. India — National Supercomputing Mission (very important)

| Point | Details |
|---|---|
| Began | **2015**, **₹4,500 crore** |
| Who | **MeitY + DST** |
| Carried out by | **C-DAC, Pune** and **IISc, Bengaluru** |
| First | **PARAM Shivay**, IIT-BHU (Varanasi), **2019** |
| Now (Dec 2026) | **43** supercomputers, total ~**100 PF** |

| India's supercomputer | |
|---|---|
| **PARAM 8000** (**1991**) | The **first**; C-DAC, **Dr. Vijay Bhatkar** |
| **PARAM Pravega** | IISc |
| **PARAM Ananta** | **IIT Gandhinagar**, 838 TF, 2022 |
| **PARAM Siddhi-AI, AIRAWAT** | For AI, C-DAC Pune |
| **PARAM Rudra** | Indian-made servers; 3 by the PM on **26 September 2024** (Pune, Delhi, Kolkata) |
| **Pratyush, Mihir** (2018); **Arka, Arunika** (26 Sept 2024) | For **weather**: IITM Pune (Pratyush, Arka) · NCMRWF Noida (Mihir, Arunika) |

- PARAM = **PAR**allel **M**achine; in Sanskrit "**param**" = supreme.

### 5. Uses
**Weather** (cyclones, Bharat Forecast System — 6 km) · finding medicines · earthquakes, oil · **AI training** · nuclear, rockets · genome · financial risk.

## Tricks
- **G-T-P-E-Z** ("**Good Teachers Praise Every Zero**"): 9, 12, 15, 18, 21 — **+3**.
- **PARAM = C-DAC = Pune.** NSM = **2** ministries/departments + **2** institutes.
- "India's first" = PARAM **8000** (1991); "first **of NSM**" = PARAM **Shivay** (2019). Read the question!
- **Look at the latest TOP500 again before the exam** (June 2027).

## Examples
**Example 1:** 1 PF = how many TF? → **1,000**

**Example 2:** 10¹⁸ calculations on a machine of 100 PF? → 10¹⁸ ÷ 10¹⁷ = **10 seconds**

**Example 3:** 90% is parallel, 10 processors. Speed? → 1 ÷ (0.1 + 0.09) = 1 ÷ 0.19 ≈ **5.3 times** (not 10!)

**Example 4:** The same instruction on lakhs of pixels. → **SIMD**

**Example 5:** How much more is LineShine than El Capitan? → 2.198 − 1.809 = **0.389 EF** (≈ 21.5%)
