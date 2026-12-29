---
title_en: Software Maintenance
---

## What is it?
- **Maintenance** = all changes made **after** the software is in use: fixing errors, changing for new rules, making it faster.
- After buying a car come servicing, tyres, a new CNG kit — you buy once, but spend for years.
- The **longest and costliest** phase of the SDLC (about 60–70%).

## Rules
### 1. Four types (important question)

| Type | When | Example | Rough share |
|---|---|---|---|
| **Corrective** | **An error was found** → fix | The total was coming out wrong | 20% |
| **Adaptive** | **Something outside changed** (OS, law, hardware) | GST rate changed; Windows 11 | 25% |
| **Perfective** | **Better / new feature** | A new filter in a report, speed | **50%** |
| **Preventive** | To prevent **future** trouble | Cleaned the code (Refactoring), improved documents | 5% |

- **Most** = **Perfective** · **least** = Preventive. (Percentages differ a little from book to book.)
- **Emergency** = a fix needed at once (hotfix) — in ISO/IEC 14764 it is a part of corrective.

### 2. Lehman's laws (Software Evolution)
1. **Continuing Change:** software that does not change slowly becomes useless.
2. **Increasing Complexity:** without care, the tangle grows.
3. **Continuing Growth** · **Declining Quality** …

### 3. Reverse, Re-, Forward Engineering

| Term | Direction | Example |
|---|---|---|
| **Forward Engineering** | Design → code | Normal development |
| **Reverse Engineering** | **Code → design** | An ER diagram from old code |
| **Re-engineering** | Understand the old → build it **anew** | COBOL → Java |
| **Refactoring** | Cleaner code, **same behaviour** | Split a long function |
| **Restructuring** | Change the structure, same work | |

- **Re-engineering = Reverse + changes + Forward.**
- **Legacy system** = an old but important system. Options: keep, maintain, Re-engineer, Wrap (cover it with an API), replace.

### 4. Important terms
- **Patch** = a small fix (security) · **Hotfix** = at once, in live · **Service pack** = many patches · **Upgrade** = a big new version.
- **SLA (Service Level Agreement)** = in how much time a reply / fix is given · **MTTR** = average time to repair.
- **Annual Change Traffic (ACT)** = code changed + added in a year ÷ total code. **Maintenance effort = ACT × Development effort** (Boehm).
- **Technical debt** = a shortcut taken in a hurry; its "interest" = more work later. The way to repay: **Refactoring**.
- **End of Life (EOL)** = the company's support ends — free support for Windows 10 ended on **14 October 2025**.

### 5. Moving from the old system to the new (Changeover)
| Method | How | Benefit / risk |
|---|---|---|
| **Direct (Big bang)** | One day the old stops and the new starts | Cheap, but **the riskiest** |
| **Parallel** | Run both **together**, compare results | **The safest**, but double cost |
| **Phased** | Replace **module** by module | Risk is spread, takes time |
| **Pilot** | First try it in **one office** | Errors are caught in a small place |

- **Steps of Data migration:** take out the old data → clean it → put it in the new form (**mapping**) → load → **compare and verify** → a plan to go back if needed (**Rollback**).

## Tricks
- **C-A-P-P:** "**C**orrect = error, **A**dapt = surroundings, **P**erfect = better/new, **P**revent = future".
- Words in the question: "**new law / new OS**" → Adaptive · "**the user asked for it**" → Perfective · "**bug**" → Corrective · "**to make it easier in future**" → Preventive.
- "**Design from code**" → **Reverse** (the opposite direction).

## Examples
**Example 1:** The government changed the income tax slab, so the payroll software was updated. → **Adaptive**

**Example 2:** Employees asked for a "Download to Excel" button. → **Perfective**

**Example 3:** In 50,000 LOC, 4,000 were changed and 1,000 added in a year. Development effort 100 person-month. Annual maintenance?
- ACT = 5,000 ÷ 50,000 = 0.1 → 0.1 × 100 = **10 person-month**

**Example 4:** The documents of an old program were lost; the design was made by reading the code. → **Reverse Engineering**
