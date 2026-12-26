---
title_gu: ગુણવત્તા ખાતરી (Software Quality Assurance)
title_en: Software Quality Assurance
section: ta-software-eng
order: 6
marks_weight: 3
---

## આ શું છે?
- **Quality (ગુણવત્તા)** = સોફ્ટવેર **જરૂરિયાત પ્રમાણે** અને **વાપરવા લાયક** હોવું.
- **SQA (Software Quality Assurance)** = **પ્રક્રિયા** જ એવી રાખવી કે ભૂલ **થાય જ નહીં** (અટકાવવું). હલવાઈનું રસોડું સાફ, વજન-કાંટો બરાબર.
- **SQC (Quality Control)** = બનેલી **વસ્તુ** તપાસી ભૂલ **શોધવી** (લાડુ ચાખવો). **Testing** = SQC નો એક ભાગ.

## નિયમ
### 1. SQA vs SQC vs Testing

| | **SQA** | **SQC** | **Testing** |
|---|---|---|---|
| ધ્યાન | **પ્રક્રિયા (Process)** | **વસ્તુ (Product)** | વસ્તુ |
| હેતુ | ભૂલ **અટકાવવી** | ભૂલ **શોધવી** | ભૂલ શોધવી |
| ઉદાહરણ | ધોરણ, તાલીમ, audit | review, inspection | પ્રોગ્રામ ચલાવવો |

**Verification vs Validation (V&V):**

| | **Verification** | **Validation** |
|---|---|---|
| પ્રશ્ન | કામ **બરાબર રીતે** થાય છે? (building the product **right**) | **સાચી વસ્તુ** બની? (building the **right** product) |
| રીત | દસ્તાવેજ, ડિઝાઇન, કોડની review (Static) | પ્રોગ્રામ ચલાવી testing, UAT (Dynamic) |
| સામે સરખાવો | **SRS** | **ગ્રાહકની ખરી જરૂરિયાત** |

### 2. CMMI — 5 સ્તર (ક્રમ ગોખો)

| સ્તર | નામ | ઓળખ |
|---|---|---|
| 1 | **Initial** | અવ્યવસ્થિત (Ad hoc), હીરો પર આધાર |
| 2 | **Managed** | પ્રોજેક્ટ સ્તરે આયોજન |
| 3 | **Defined** | આખી સંસ્થાનું એક ધોરણ |
| 4 | **Quantitatively Managed** | **આંકડાથી** માપે |
| 5 | **Optimizing** | સતત સુધારો |

- CMMI = Capability Maturity Model Integration (મૂળ: SEI, Carnegie Mellon University).

### 3. ધોરણો (Standards)

| ધોરણ | શેનું |
|---|---|
| **ISO 9001** | Quality Management System (કોઈ પણ ઉદ્યોગ) |
| **ISO/IEC 25010** | Software **product quality** ના ગુણ (જૂનું: ISO 9126) |
| **ISO/IEC 27001** | Information Security Management |
| **ISO/IEC 20000** | IT Service Management |
| **ISO/IEC 12207** | Software life cycle processes |
| **Six Sigma** | 10 લાખ તકમાં **3.4 ખામી**; **DMAIC** (Define, Measure, Analyze, Improve, Control) |

- ભારત: **STQC** (Standardisation Testing and Quality Certification, MeitY) — સરકારી સોફ્ટવેર અને વેબસાઇટ (GIGW) ની ચકાસણી.
- **ISO 25010:2023 ના 9 ગુણ:** Functional suitability, Performance efficiency, Compatibility, Interaction capability (Usability), Reliability, Security, Maintainability, Flexibility (Portability), Safety.

### 4. Reviews — ચલાવ્યા વગર તપાસ (Static)

| પ્રકાર | કેવું |
|---|---|
| **Walkthrough** | અનૌપચારિક; **લેખક** પોતે સમજાવે |
| **Inspection** (Fagan) | **ઔપચારિક**, moderator, checklist — સૌથી અસરકારક |
| **Audit** | બહારની તપાસ, નિયમ પ્રમાણે છે? |

### 5. ખર્ચ — Cost of Quality
**Prevention** (તાલીમ) + **Appraisal** (તપાસ) = સારી ગુણવત્તાનો ખર્ચ · **Internal failure** (rework) + **External failure** (ગ્રાહક પાસે તૂટે) = ખરાબ ગુણવત્તાનો ખર્ચ.

### 6. માપ (Metrics)

| માપ | સૂત્ર |
|---|---|
| **Defect density** | ખામી ÷ KLOC |
| **MTBF** | MTTF + MTTR (બે ખામી વચ્ચેનો સમય) |
| **Availability** | MTTF ÷ (MTTF + MTTR) × 100 |
| **Cyclomatic Complexity** (McCabe) | **V(G) = E − N + 2P** = નિર્ણય (Decision) + 1 |

- **99.9% ચાલુ** = વર્ષે ~8.76 કલાક બંધ · 99.99% = ~52.6 મિનિટ.

## ટ્રિક
- **QA = અટકાવ (Prevention), QC = શોધ (Detection).** "A = Avoid, C = Catch".
- CMMI: **"I-M-D-Q-O"** → Initial, Managed, Defined, Quantitatively, Optimizing.
- 27001 = **સુરક્ષા** (2-7 = "તાળું"), 9001 = **ગુણવત્તા**, 20000 = **સેવા**.
- V(G) = 1 + if/while/for ની સંખ્યા (case પણ ગણાય).

## ઉદાહરણ
**ઉદાહરણ 1:** Control flow graph માં 9 edge, 7 node. V(G)? → 9 − 7 + 2 = **4** (એટલે ઓછામાં ઓછાં 4 test path)

**ઉદાહરણ 2:** સંસ્થા પ્રક્રિયાને આંકડાથી માપે છે. CMMI સ્તર? → **4**

**ઉદાહરણ 3:** 15 KLOC માં 30 ખામી → density = **2 પ્રતિ KLOC**

**ઉદાહરણ 4:** MTTF 990 કલાક, MTTR 10 કલાક → Availability = 990 ÷ 1000 = **99%**
