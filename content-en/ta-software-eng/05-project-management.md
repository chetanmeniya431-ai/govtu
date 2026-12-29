---
title_en: Software Project Management
---

## What is it?
- **Project Management** = getting work done **in time, in budget and with good quality**. Like planning a wedding: list, cost, who does what, and what if it rains?
- **Triple Constraint (Iron triangle):** **Scope – Time – Cost**; Quality in the middle. Change one and the others are affected.
- **4 P (Pressman):** **People, Product, Process, Project** — the most important is **People**.

## Rules
### 1. Estimation

| Method | What |
|---|---|
| **LOC / KLOC** | Lines of code — depends on the language |
| **Function Point (FP)** | Counts input, output, inquiry, file, interface — **independent of language** |
| **COCOMO** (Barry Boehm, 1981) | A formula from KLOC |
| **Delphi** | Secret estimates by experts, repeated |
| Story points | In Agile |

**COCOMO Basic:** Effort **E = a × (KLOC)ᵇ** person-month · Time **D = c × (E)ᵈ** months

| Type | Kind of project | a | b | c | d |
|---|---|---|---|---|---|
| **Organic** | Small, experienced team, familiar | 2.4 | 1.05 | 2.5 | 0.38 |
| **Semi-detached** | Medium, mixed | 3.0 | 1.12 | 2.5 | 0.35 |
| **Embedded** | Tight limits (hardware, defence) | 3.6 | 1.20 | 2.5 | 0.32 |

- Levels: Basic → Intermediate (15 cost drivers) → Detailed. Newer: **COCOMO II**.

### 2. Scheduling

| Tool | What |
|---|---|
| **WBS** (Work Breakdown Structure) | Breaking big work into small tasks |
| **Gantt Chart** | **Bar chart** — which task when |
| **PERT** | Uncertain time: **3 estimates** (Probabilistic) |
| **CPM** | Certain time; **Critical Path** = the **longest path** = the minimum time |

- **PERT formula:** **tₑ = (tₒ + 4tₘ + tₚ) ÷ 6** (o = optimistic, m = most likely, p = pessimistic) · Variance = ((tₚ − tₒ) ÷ 6)²
- **Slack / Float** = how much a task can be delayed; **on the Critical path Slack = 0**.
- **Milestone** = an important point (zero time) · **Deliverable** = a thing to be handed over.

### 3. Risk Management
**Identify → Analyze → Plan → Monitor**
- **Risk Exposure = Probability (P) × Loss (Cost)**
- Types: **Project** (people, budget), **Technical** (technology), **Business** (market).
- 4 ways: **Avoid**, **Mitigate** (reduce), **Transfer** (insurance / Outsource), **Accept**. **RMMM** plan = Mitigation, Monitoring, Management.

### 4. Earned Value (EVM)

| Term | Meaning |
|---|---|
| **PV** | Value of the planned work |
| **EV** | Value of the work really done |
| **AC** | Money really spent |

- **CPI = EV ÷ AC** (less than 1 → over cost) · **SPI = EV ÷ PV** (less than 1 → late).

### 5. Responsibility — RACI
**R**esponsible (**does** the work) · **A**ccountable (**answerable** — only **one** person per task) · **C**onsulted (ask **before**) · **I**nformed (tell **after**).

## Tricks
- **PERT = Probabilistic (3 estimates), CPM = Certain (1 estimate).** "P-P, C-C".
- **Critical path = the longest**, but it is the "minimum" time of the project.
- COCOMO: Organic → **2.4, 1.05**; larger b = harder project.
- CPI/SPI: "**below 1 = bad**".

## Examples
**Example 1 (PERT):** Optimistic 4, most likely 6, pessimistic 14 days. Expected?
- (4 + 24 + 14) ÷ 6 = 42 ÷ 6 = **7 days**

**Example 2 (CPM):** A(3) → B(4) → D(2) and A(3) → C(6) → D(2). Project time? Slack of B?
- A-B-D = 9, A-C-D = 11 → **11 days**, B slack = 11 − 9 = **2**

**Example 3 (COCOMO):** 10 KLOC, Organic. Effort?
- 2.4 × 10^1.05 = 2.4 × 11.22 ≈ **27 person-month** · D = 2.5 × 27^0.38 ≈ 8.7 months → ≈ 3 people

**Example 4 (Risk):** 30% probability, ₹10 lakh loss → Exposure = **₹3 lakh**

**Example 5 (EVM):** Budget ₹10 lakh; planned 50%, done 40%, spent ₹5 lakh. CPI, SPI?
- PV = 5, EV = 4, AC = 5 → CPI = **0.8**, SPI = **0.8** → late **and** over cost
