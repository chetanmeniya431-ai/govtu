---
title_en: SDLC Process Models
---

## What is it?
- **Process Model** = the way the SDLC phases are done: **in what order and how many times**.
- Two ways to build a house: (1) get the full plan approved and build it all at once = **Waterfall**. (2) First build one room and move in, then another room = **Incremental**.

## Rules
### 1. Main models

| Model | Method | Good when | Drawback |
|---|---|---|---|
| **Waterfall** (Royce, 1970) | One after another, no going back | Requirements are **clear and stable**, small | Seen late, hard to change |
| **V-Model** | A **testing phase** for each development phase | Safety-critical (medical, aircraft) | Rigid |
| **Prototype** | First make a **sample** and show the customer | Requirements are **unclear**, UI | The sample is taken as the final product |
| **Incremental** | Working software **piece by piece** | Early use is wanted | Architecture needed from the start |
| **Iterative** | Make a rough whole and **improve again and again** | Large, understood slowly | — |
| **Spiral** (Barry Boehm) | In cycles: planning → **Risk analysis** → build → evaluation | **Large, risky, costly** | Expensive, needs risk experts |
| **RAD** | Fast, 60–90 days, ready-made parts | Can be divided into parts | Needs a large team |
| **Agile** | Pieces of 1–4 weeks, with the customer | Requirements **keep changing** | Fewer documents |
| **Big Bang** | No planning at all | Very small / experiment | Risky |

### 2. Pairs in the V-Model (asked directly)

| Left (development) | Right (test) |
|---|---|
| Requirement | **Acceptance testing** |
| System design | **System testing** |
| Architecture (HLD) | **Integration testing** |
| Module design (LLD) | **Unit testing** |

- V-Model = **Verification (left) + Validation (right)**; tests are planned early.

<svg viewBox="0 0 330 165" width="330" height="165" role="img" aria-label="V-Model: development on the left, tests on the right, coding at the bottom">
  <polyline points="85,14 165,140 245,14" fill="none" stroke="#059669" stroke-width="2"/>
  <g font-size="10" fill="currentColor"><g text-anchor="end"><text x="80" y="22">Requirement</text><text x="98" y="50">System design</text><text x="115" y="78">HLD</text><text x="133" y="106">LLD</text></g><g text-anchor="start"><text x="250" y="22">Acceptance</text><text x="232" y="50">System test</text><text x="215" y="78">Integration</text><text x="197" y="106">Unit</text></g><text x="165" y="156" text-anchor="middle">Coding</text></g>
  <g stroke="#9ca3af" stroke-dasharray="3"><line x1="92" y1="19" x2="238" y2="19"/><line x1="110" y1="47" x2="220" y2="47"/><line x1="128" y1="75" x2="202" y2="75"/><line x1="146" y1="103" x2="184" y2="103"/></g>
</svg>

### 3. The 4 parts (Quadrants) of the Spiral
1. **Fix goals and options** (Objectives) → 2. **Identify and resolve risks** (Risk analysis) → 3. **Build and test** → 4. **Plan the next cycle**.
- **Radius = cost so far** · **Angle = progress**. Spiral = a "**Meta-model**" (other models fit inside it).

### 4. Waterfall vs Agile

| | Waterfall | Agile |
|---|---|---|
| Change | Hard | **Welcome** |
| Delivery | Once, at the end | **Again and again** |
| Customer | At the start and end | **All the time** |
| Documents | More | Just enough |
| Testing | After the code | In every piece |

## Tricks
- Look for **one word** in the question: "**risk**" → Spiral · "**unclear requirement / sample**" → Prototype · "**well-defined, stable**" → Waterfall · "**frequently changing**" → Agile · "**testing parallel**" → V-Model · "**60–90 days**" → RAD.
- **Throwaway prototype** = shown and then thrown away · **Evolutionary** = the same one is developed further.

## Examples
**Example 1:** The customer says "I don't know what the screen should look like." Which model? → **Prototype**

**Example 2:** A large banking system, new technology, high risk. → **Spiral**

**Example 3:** In the V-Model, which testing matches High-level design? → **Integration testing**

**Example 4:** In which model does the customer get the first working thing the latest? → **Waterfall**
