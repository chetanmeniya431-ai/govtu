---
title_en: Responsible AI, AI Governance, Bias and Explainable AI (XAI)
---

## What is it?
- Suppose a bank's AI **refuses** your loan and gives no reason. Or refuses only people of one caste/gender. **If it goes wrong, who is responsible?** The answer to these questions:
  - **Responsible AI** = making and using AI in a **fair, transparent, safe** way.
  - **XAI (Explainable AI)** = a person can understand **why** the AI took this decision.
  - **AI Governance** = the **rules, bodies, checks** for this.

## Rules
### 1. Principles of Responsible AI (learn by heart)

| Principle | Meaning |
|---|---|
| **Fairness** | No discrimination against anyone |
| **Transparency** | Say that AI is being used |
| **Explainability** | The **reason** for a decision |
| **Accountability** | A **person** is responsible, not the machine |
| **Privacy & Security** | Data is safe |
| **Safety / Reliability** | Without mistakes, trustworthy |
| **Inclusiveness** | Persons with disabilities, the poor, all languages |
| **Human Oversight** | **Human-in-the-loop** — the last decision is a person's |

### 2. Bias

| Type | What | Example |
|---|---|---|
| **Data / Sampling Bias** | **Few** of some people in the data | Trained only on city photos |
| **Historical Bias** | Old discrimination in the data | Jobs were earlier given only to men |
| **Algorithmic Bias** | In the design of the model | Too much weight to one factor |
| **Automation Bias** | A **person** believes the machine blindly | "The computer said it, so it is right" |

- **Remedy:** varied data, checking (audit), measuring errors group by group, a person's eye.

### 3. XAI

| **Black Box** | **White / Glass Box** |
|---|---|
| What happened inside is not understood | Clearly seen |
| **Deep Neural Network** | **Decision Tree**, Linear Regression |
| Accuracy is often more | Understanding is more |

- Known tools: **LIME** (explains one decision), **SHAP** (the **share** of each factor).
- A good explanation: "Loan refused: low income (60%), old loan pending (40%)."

### 4. Rules of the world

| | Year | What |
|---|---|---|
| **OECD AI Principles** | 2019 | The first intergovernmental principles |
| **UNESCO** Ethics of AI | Nov 2021 | The first global ethical standard |
| **NIST AI RMF** (US) | 2023 | **Govern, Map, Measure, Manage** |
| **ISO/IEC 42001** | 2023 | AI Management System |
| **EU AI Act** | In force **1 August 2024** | The first broad AI **law**; risk-based (rules for High-risk now from 2 December 2027) |

**4 levels of the EU AI Act:**

| Risk | Example | What to do |
|---|---|---|
| **Unacceptable** | social scoring | **Banned** |
| **High** | Recruitment, loans, police | Strict rules |
| **Limited** | chatbot, deepfake | **Say** that it is AI |
| **Minimal** | Spam filter, games | Free |

### 5. India (important)

| Point | Details |
|---|---|
| **National Strategy for AI** | NITI Aayog, **June 2018**, slogan **#AIforAll** |
| **AI Governance Guidelines** | MeitY, **5 November 2025** — **7 sutras**; **no** separate AI law |
| **AI Safety Institute** | Under the IndiaAI Mission |
| **IT Rules amendment** | From **20 February 2026**: a **label** on AI-made content; remove within **3 hours** of an order |

**7 sutras:** Trust · People First · Innovation over Restraint · Fairness & Equity · Accountability · Understandable by Design · Safety, Resilience & Sustainability.

- **Deepfake** = a fake face/voice made by AI. To recognise: eyes and lips do not match, wrong shadows; report: 1930 / cybercrime.gov.in.

## Tricks
- **Explainable = "why?"; Transparent = "say it is AI"; Accountable = "who answers?"**
- **The EU's 4 levels: "ban – strict – say it – free".**
- **LIME = one (Local); SHAP = share (Share).**
- India: **guidelines, not a law** (the opposite of the EU).

## Examples
**Example 1:** AI refused an application but nobody knows the reason. Which principle is broken? → **Explainability** (Black box)

**Example 2:** 900 of 1,000 training photos are of men. More mistakes with women. Which bias? → **Data / Sampling bias** (90% : 10%)

**Example 3:** Social scoring that gives "marks" to citizens. In the EU? → **Unacceptable** — banned

**Example 4:** Which model is easiest to explain: Deep Neural Network or **Decision Tree**? → **Decision Tree**
