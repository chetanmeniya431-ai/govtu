---
title_en: Software Engineering Fundamentals
---

## What is it?
- **Software** = programs **+ data + documents (Documentation)**. Not just code.
- **Software Engineering** = building, running and maintaining software in a **systematic, measurable, disciplined** way.
  - A mason can build one room by guess; but a 20-floor tower needs an **engineer, a plan and checks**. Big software is the same.
- **SDLC (Software Development Life Cycle)** = the phases of making software, from idea to retirement.
- **Software Crisis** — in the 1960s projects were late, costly and full of errors → the term "Software Engineering" became popular at the **1968 NATO conference**.

## Rules
### 1. Phases of the SDLC

| # | Phase | What happens | Result |
|---|---|---|---|
| 1 | **Planning / Feasibility** | Is it possible? Cost? | Feasibility report |
| 2 | **Requirement Analysis** | What is needed? | **SRS** |
| 3 | **Design** | How? (HLD, LLD) | Design document |
| 4 | **Coding / Implementation** | Writing code | Source code |
| 5 | **Testing** | Finding errors | Test report |
| 6 | **Deployment** | Putting it into use | Live system |
| 7 | **Maintenance** | Changes, fixing errors | New versions |

- **Longest and costliest phase = Maintenance** (about 60–70% of the cost).
- The **later** an error is caught, the **costlier** it is — fixing a requirement error after going live costs many times more.

### 2. Features of software (difference from hardware)

| Software | Hardware |
|---|---|
| Is **Developed**, not made in a factory | Is made (Manufactured) |
| **Doesn't wear out**, but **deteriorates** with repeated changes | Wears out — **Bathtub curve** |
| Mostly custom-built, reuse is growing | By joining parts |

### 3. Qualities of good software (Sommerville)
**Maintainability** (can be changed) · **Dependability & Security** (reliable, safe) · **Efficiency** (speed, memory) · **Acceptability / Usability** (easy to use).

### 4. Layers — Layered Technology (Pressman)
**Tools → Methods → Process → Quality Focus (the base)**.
- **5 activities of the process framework:** **Communication → Planning → Modeling → Construction → Deployment**.
- **Umbrella activities** (run all the time): project tracking, Risk management, SQA, Configuration management, Reviews.

### 5. Types of software
**System** (OS, driver) · **Application** (accounting) · **Embedded** (washing machine) · **Web / Mobile** · **Scientific** · **AI**.

### 6. Myths → the truth

| Myth | Fact |
|---|---|
| "If late, add more programmers" | **Brooks's Law:** adding people to a late project makes it **later** |
| "The code runs, so the job is done" | The larger part is maintenance |
| "Requirements can change any time, software is flexible" | The later, the costlier |

## Tricks
- SDLC order: **"P-R-D-C-T-D-M"** (Planning, Requirements, Design, Coding, Testing, Deployment, Maintenance).
- **Verification = "Are we building the product **right**?"** (process, documents) · **Validation = "Are we building the **right** product?"** (what the customer needs).
- If the question asks for the "base (bedrock)" → **Quality focus**.

## Examples
**Example 1:** The SRS document is the result of which phase? → **Requirement Analysis**

**Example 2:** Software does not "wear out", but errors grow with repeated changes. What is this called? → **Deterioration**

**Example 3:** Checking whether the design document follows the SRS? → **Verification** (without running)

**Example 4:** 10 new programmers are added to a project that is 9 months late. According to Brooks? → **It will be later still** (time for training and communication)
