---
title_en: Software Requirements and SRS
---

## What is it?
- **Requirement** = **what** the software must do. Like asking "how many rooms?" before building a house.
- **Requirement Engineering** = **finding, understanding, writing, checking and managing** requirements.
- **SRS (Software Requirements Specification)** = the **written agreement** of all requirements — accepted by both the customer and the team.

## Rules
### 1. The process (order is asked)
**Feasibility study → Elicitation (gathering) → Analysis → Specification (SRS) → Validation → Management**

**5 types of Feasibility — "TELOS":** **T**echnical (is there the technology?), **E**conomic (cost-benefit), **L**egal (law), **O**perational (will people use it?), **S**chedule (in time?).

### 2. Elicitation Techniques

| Technique | When |
|---|---|
| **Interview** | To know in detail; Open / Closed questions |
| **Questionnaire / Survey** | **Many** people, far away |
| **Brainstorming** | New ideas |
| **JAD (Joint Application Development)** | A workshop with everyone |
| **Observation / Ethnography** | How employees really work |
| **Prototyping** | Unclear requirements |
| **Document analysis** | Old forms, GRs, rules |
| **Use case / Scenario** | A story of use |

### 3. Types

| | **Functional** | **Non-functional** |
|---|---|---|
| Question | **What** does the system do? | **How well** does it do it? |
| Examples | Sends an OTP, prints a report | Opens in 2 seconds, 10,000 people, 99.9% up, encryption |
| Names | features | Performance, Security, Usability, Reliability, Portability |

- **Domain requirement:** rules of the field (GST calculation). · **User requirement** (plain language) vs **System requirement** (technical detail).

### 4. Qualities of a good SRS (IEEE 830 → now ISO/IEC/IEEE 29148)
**Correct** · **Unambiguous** (only one meaning) · **Complete** · **Consistent** (no contradiction) · **Verifiable** (can be checked) · **Modifiable** · **Traceable** · **Ranked** (ordered by importance).
- "The system should be **fast**" ✗ (not verifiable) → "The report opens **in 3 seconds**" ✔.
- **RTM (Requirement Traceability Matrix)** = a table that links each requirement ↔ design ↔ code ↔ test.
- **Stakeholder** = anyone affected by the system: citizen, employee, officer, the team that builds it.
- **Scope creep** = requirements **slowly keep growing** after work starts → remedy: a written **Change request**.

### 5. Analysis tools

| Tool | What it shows |
|---|---|
| **DFD (Data Flow Diagram)** | **From where to where** data goes; Level 0 = **Context diagram** (only one process) |
| **ER Diagram** | Structure of the data |
| **Structure chart** | Which module calls which (Structured design; made from the DFD) |
| **Decision table / tree** | Conditions and decisions |
| **Data Dictionary** | Meaning and type of each data item |
| Use case, State diagram | Behaviour |

- **DFD symbols:** circle = Process · arrow = Data flow · two parallel lines = Data store · rectangle = External entity. A DFD has **no conditions/loops** (a flowchart has).

### 6. Priority — MoSCoW
**M**ust have · **S**hould have · **C**ould have · **W**on't have (not this time).

## Tricks
- **Functional = a "verb"** (sends, prints, searches) · **Non-functional = an "adjective"** (fast, safe, easy) + a number.
- An SRS does not say **"how" (design)**, only "**what**".
- Many people + little time → **Questionnaire**; deep understanding → **Interview**.

## Examples
**Example 1:** "A citizen can apply online for an income certificate." → **Functional**

**Example 2:** "The system handles 5,000 users at the same time." → **Non-functional (Performance)**

**Example 3:** The SRS gives the password length as 8 in one place and 12 in another. Which quality is broken? → **Consistent**

**Example 4:** If what employees say and what they really do differ, the best technique? → **Observation (Ethnography)**
