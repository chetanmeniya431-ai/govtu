---
title_gu: પ્રોજેક્ટ મેનેજમેન્ટ (Project Management)
title_en: Software Project Management
section: ta-software-eng
order: 5
marks_weight: 3
---

## આ શું છે?
- **Project Management** = કામને **સમયમાં, બજેટમાં, સારી ગુણવત્તાથી** પૂરું કરાવવું. લગ્ન આયોજન જેવું: યાદી, ખર્ચ, કોણ શું કરશે, વરસાદ આવે તો?
- **Triple Constraint (લોખંડી ત્રિકોણ):** **Scope (કામ) – Time (સમય) – Cost (ખર્ચ)**; વચ્ચે Quality. એક બદલો તો બીજા પર અસર.
- **4 P (Pressman):** **People, Product, Process, Project** — સૌથી મહત્વનું **People**.

## નિયમ
### 1. અંદાજ (Estimation)

| રીત | શું |
|---|---|
| **LOC / KLOC** | કોડની લાઇન — ભાષા પર આધાર |
| **Function Point (FP)** | input, output, inquiry, file, interface ની ગણતરી — **ભાષાથી સ્વતંત્ર** |
| **COCOMO** (Barry Boehm, 1981) | KLOC થી સૂત્ર |
| **Delphi** | નિષ્ણાતોનો ગુપ્ત અંદાજ, વારંવાર |
| Story points | Agile માં |

**COCOMO Basic:** Effort **E = a × (KLOC)ᵇ** person-month · Time **D = c × (E)ᵈ** મહિના

| પ્રકાર | કેવો પ્રોજેક્ટ | a | b | c | d |
|---|---|---|---|---|---|
| **Organic** | નાનો, અનુભવી ટીમ, જાણીતું | 2.4 | 1.05 | 2.5 | 0.38 |
| **Semi-detached** | મધ્યમ, મિશ્ર | 3.0 | 1.12 | 2.5 | 0.35 |
| **Embedded** | કડક મર્યાદા (હાર્ડવેર, સંરક્ષણ) | 3.6 | 1.20 | 2.5 | 0.32 |

- સ્તર: Basic → Intermediate (15 cost driver) → Detailed. નવું: **COCOMO II**.

### 2. સમયપત્રક (Scheduling)

| સાધન | શું |
|---|---|
| **WBS** (Work Breakdown Structure) | મોટા કામને નાના કામમાં તોડવું |
| **Gantt Chart** | **Bar chart** — કયું કામ ક્યારે |
| **PERT** | અનિશ્ચિત સમય: **3 અંદાજ** (Probabilistic) |
| **CPM** | નિશ્ચિત સમય; **Critical Path** = **સૌથી લાંબો રસ્તો** = ઓછામાં ઓછો સમય |

- **PERT સૂત્ર:** **tₑ = (tₒ + 4tₘ + tₚ) ÷ 6** (o = આશાવાદી, m = સંભવિત, p = નિરાશાવાદી) · Variance = ((tₚ − tₒ) ÷ 6)²
- **Slack / Float** = કામ કેટલું મોડું થઈ શકે; **Critical path પર Slack = 0**.
- **Milestone** = મહત્વનો પડાવ (શૂન્ય સમય) · **Deliverable** = આપવાની વસ્તુ.

### 3. જોખમ સંચાલન (Risk Management)
**ઓળખો (Identify) → વિશ્લેષણ (Analyze) → આયોજન (Plan) → દેખરેખ (Monitor)**
- **Risk Exposure = સંભાવના (P) × નુકસાન (Cost)**
- પ્રકાર: **Project** (માણસ, બજેટ), **Technical** (ટેકનોલોજી), **Business** (બજાર).
- 4 રસ્તા: **Avoid** (ટાળો), **Mitigate** (ઘટાડો), **Transfer** (વીમો / Outsource), **Accept**. **RMMM** plan = Mitigation, Monitoring, Management.

### 4. Earned Value (EVM)

| શબ્દ | અર્થ |
|---|---|
| **PV** | આયોજિત કામની કિંમત |
| **EV** | ખરેખર થયેલા કામની કિંમત |
| **AC** | ખરેખર થયેલો ખર્ચ |

- **CPI = EV ÷ AC** (1 થી ઓછું → ખર્ચ વધ્યો) · **SPI = EV ÷ PV** (1 થી ઓછું → મોડું).

### 5. જવાબદારી — RACI
**R**esponsible (કામ **કરે**) · **A**ccountable (**જવાબદાર** — એક કામ માટે **એક જ** વ્યક્તિ) · **C**onsulted (**પહેલાં** પૂછો) · **I**nformed (**પછી** જાણ કરો).

## ટ્રિક
- **PERT = Probabilistic (3 અંદાજ), CPM = Certain (1 અંદાજ).** "P-P, C-C".
- **Critical path = સૌથી લાંબો**, પણ પ્રોજેક્ટનો સમય "ઓછામાં ઓછો".
- COCOMO: ઓર્ગેનિક → **2.4, 1.05**; b વધે = પ્રોજેક્ટ અઘરો.
- CPI/SPI: "**1 થી નીચે = ખરાબ**".

## ઉદાહરણ
**ઉદાહરણ 1 (PERT):** આશાવાદી 4, સંભવિત 6, નિરાશાવાદી 14 દિવસ. અપેક્ષિત?
- (4 + 24 + 14) ÷ 6 = 42 ÷ 6 = **7 દિવસ**

**ઉદાહરણ 2 (CPM):** A(3) → B(4) → D(2) અને A(3) → C(6) → D(2). પ્રોજેક્ટ? B નો slack?
- A-B-D = 9, A-C-D = 11 → **11 દિવસ**, B slack = 11 − 9 = **2**

**ઉદાહરણ 3 (COCOMO):** 10 KLOC, Organic. Effort?
- 2.4 × 10^1.05 = 2.4 × 11.22 ≈ **27 person-month** · D = 2.5 × 27^0.38 ≈ 8.7 મહિના → ≈ 3 માણસ

**ઉદાહરણ 4 (Risk):** 30% સંભાવના, ₹10 લાખ નુકસાન → Exposure = **₹3 લાખ**

**ઉદાહરણ 5 (EVM):** બજેટ ₹10 લાખ; આયોજિત 50%, થયું 40%, ખર્ચ ₹5 લાખ. CPI, SPI?
- PV = 5, EV = 4, AC = 5 → CPI = **0.8**, SPI = **0.8** → મોડું **અને** મોંઘું
