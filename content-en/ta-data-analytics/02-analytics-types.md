---
title_en: Descriptive, Diagnostic, Predictive, Prescriptive Analytics
---

## What is it?
- Four questions, like a doctor:
  - **Descriptive** — "**What happened?**" → the fever is 102°.
  - **Diagnostic** — "**Why did it happen?**" → because of dengue.
  - **Predictive** — "**What will happen next?**" → platelets will fall next week.
  - **Prescriptive** — "**What should be done?**" → this medicine, this much rest.

## Rules
### 1. All four together (important)

| | Question | Time | Method | In e-Governance |
|---|---|---|---|---|
| **Descriptive** | What **happened**? | Past | Report, dashboard, average | 12,000 complaints last month |
| **Diagnostic** | **Why**? | Past | **Drill-down**, correlation, root cause | 40% of complaints are about water, from 3 talukas |
| **Predictive** | What **will happen**? | Future | **ML, regression**, forecasting | Will double in summer |
| **Prescriptive** | **What to do**? | Future | **Optimization, simulation**, AI | Send 25 tankers to these villages |

<svg viewBox="0 0 320 130" width="320" height="130" role="img" aria-label="Ladder of analytics: value and difficulty keep increasing">
  <g fill="#d1fae5" stroke="#059669"><rect x="10" y="85" width="70" height="35"/><rect x="85" y="62" width="70" height="58"/><rect x="160" y="39" width="70" height="81"/><rect x="235" y="16" width="75" height="104"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="45" y="100">Descriptive</text><text x="45" y="114">What?</text><text x="120" y="77">Diagnostic</text><text x="120" y="91">Why?</text><text x="195" y="54">Predictive</text><text x="195" y="68">What next?</text><text x="272" y="31">Prescriptive</text><text x="272" y="45">What to do?</text></g>
  <text x="14" y="30" font-size="11" fill="currentColor">↗ Value and difficulty rise</text>
</svg>

### 2. In detail
- **Descriptive** = the **easiest and most used** (~most organisations are here). Tools: Excel, Power BI, SQL.
- **Diagnostic** — ⚠ **Correlation ≠ Causation:** ice cream sales and drowning cases rise together — the cause is not ice cream but **summer** (Confounding variable).
- **Predictive** — gives a probability, **not a guarantee**. Methods: Regression (number), Classification (yes/no), Time series (ARIMA).
- **Prescriptive** — suggests a decision; the **hardest and most valuable**. Example: a route in Google Maps.
- **Cognitive analytics** = understanding like a human with AI (sometimes a 5th type).

### 3. Divided in another way

| | Meaning |
|---|---|
| **EDA** (Exploratory Data Analysis) | First **look at and understand** the data (John Tukey) |
| **Batch analytics** | Collected and done at night |
| **Real-time / Stream analytics** | As it comes (fraud, traffic) |
| **Text analytics / Sentiment analysis** | People's opinion: positive/negative |
| **Web analytics** | Visitors of a website (Google Analytics) |

### 4. Languages and tools
**Python** (Pandas, NumPy, Scikit-learn), **R** (statistics), **SQL**, Excel · **Power BI, Tableau**, Looker · **SAS, SPSS** · Apache Spark.

## Tricks
- Order: **"D-D-P-P"** → "**what happened, why, what will happen, what to do**".
- In the question "**forecast**" → **Predictive**; "**recommend / suggest**" → **Prescriptive**; "**dashboard / summary**" → **Descriptive**; "**drill-down / root cause**" → **Diagnostic**.
- **Pre-dict = say in advance; Pre-scribe = a doctor writes the medicine.**

## Examples
**Example 1:** "In 2025 a total of 4.2 lakh certificates were issued." → **Descriptive**

**Example 2:** "From weather and the last 5 years, cotton production will fall by 12%." → **Predictive**

**Example 3:** "Place 8 ambulances at these places to reach all villages at low cost." → **Prescriptive**

**Example 4:** "The reason applications are stuck in Rajkot — a wrong photo in 60%." → **Diagnostic**
