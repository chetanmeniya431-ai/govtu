---
title_en: Software Quality Assurance
---

## What is it?
- **Quality** = the software is **as required** and **fit for use**.
- **SQA (Software Quality Assurance)** = keeping the **process** such that errors **do not happen at all** (prevention). A sweet maker's clean kitchen and correct scales.
- **SQC (Quality Control)** = checking the finished **product** to **find** errors (tasting the laddu). **Testing** = one part of SQC.

## Rules
### 1. SQA vs SQC vs Testing

| | **SQA** | **SQC** | **Testing** |
|---|---|---|---|
| Focus | **Process** | **Product** | Product |
| Purpose | **Prevent** errors | **Find** errors | Find errors |
| Examples | Standards, training, audit | review, inspection | Running the program |

**Verification vs Validation (V&V):**

| | **Verification** | **Validation** |
|---|---|---|
| Question | Is the work done **the right way**? (building the product **right**) | Was the **right thing** built? (building the **right** product) |
| Method | Review of documents, design, code (Static) | Testing by running, UAT (Dynamic) |
| Compare with | **SRS** | **The customer's real need** |

### 2. CMMI — 5 levels (learn the order)

| Level | Name | Mark |
|---|---|---|
| 1 | **Initial** | Disorderly (Ad hoc), depends on heroes |
| 2 | **Managed** | Planning at project level |
| 3 | **Defined** | One standard for the whole organisation |
| 4 | **Quantitatively Managed** | Measured **with numbers** |
| 5 | **Optimizing** | Continuous improvement |

- CMMI = Capability Maturity Model Integration (origin: SEI, Carnegie Mellon University).

### 3. Standards

| Standard | For what |
|---|---|
| **ISO 9001** | Quality Management System (any industry) |
| **ISO/IEC 25010** | Qualities of Software **product quality** (older: ISO 9126) |
| **ISO/IEC 27001** | Information Security Management |
| **ISO/IEC 20000** | IT Service Management |
| **ISO/IEC 12207** | Software life cycle processes |
| **Six Sigma** | **3.4 defects** in 10 lakh chances; **DMAIC** (Define, Measure, Analyze, Improve, Control) |

- India: **STQC** (Standardisation Testing and Quality Certification, MeitY) — tests government software and websites (GIGW).
- **The 9 qualities of ISO 25010:2023:** Functional suitability, Performance efficiency, Compatibility, Interaction capability (Usability), Reliability, Security, Maintainability, Flexibility (Portability), Safety.

### 4. Reviews — checking without running (Static)

| Type | What it is like |
|---|---|
| **Walkthrough** | Informal; the **author** explains it |
| **Inspection** (Fagan) | **Formal**, moderator, checklist — most effective |
| **Audit** | A check by outsiders: does it follow the rules? |

### 5. Cost of Quality
**Prevention** (training) + **Appraisal** (checking) = cost of good quality · **Internal failure** (rework) + **External failure** (breaks at the customer) = cost of poor quality.

### 6. Metrics

| Metric | Formula |
|---|---|
| **Defect density** | defects ÷ KLOC |
| **MTBF** | MTTF + MTTR (time between two failures) |
| **Availability** | MTTF ÷ (MTTF + MTTR) × 100 |
| **Cyclomatic Complexity** (McCabe) | **V(G) = E − N + 2P** = decisions + 1 |

- **99.9% up** = ~8.76 hours down per year · 99.99% = ~52.6 minutes.

## Tricks
- **QA = Prevention, QC = Detection.** "A = Avoid, C = Catch".
- CMMI: **"I-M-D-Q-O"** → Initial, Managed, Defined, Quantitatively, Optimizing.
- 27001 = **security** (2-7 = "a lock"), 9001 = **quality**, 20000 = **service**.
- V(G) = 1 + number of if/while/for (each case also counts).

## Examples
**Example 1:** A Control flow graph has 9 edges and 7 nodes. V(G)? → 9 − 7 + 2 = **4** (so 4 independent test paths)

**Example 2:** An organisation measures its process with numbers. CMMI level? → **4**

**Example 3:** 30 defects in 15 KLOC → density = **2 per KLOC**

**Example 4:** MTTF 990 hours, MTTR 10 hours → Availability = 990 ÷ 1000 = **99%**
