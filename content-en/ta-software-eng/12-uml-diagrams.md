---
title_en: UML Diagrams
---

## What is it?
- **UML (Unified Modeling Language)** = a standard language to draw a **picture plan** of software. Like the circuit drawing of an electrician.
- Made by the **"Three Amigos"**: Grady **Booch**, James **Rumbaugh**, Ivar **Jacobson**. The standard is kept by: **OMG** (1997). Now **UML 2.5.1**, **14 diagrams** in all.
- UML is **not a programming language**; it does not depend on any language.

## Rules
### 1. Two groups (7 + 7 = 14)

| **Structural (static — "what there is")** | **Behavioral ("what happens")** |
|---|---|
| **Class**, Object, Component, Deployment, Package, Composite structure, Profile | **Use Case**, Activity, State machine, and 4 **Interaction**: **Sequence**, Communication, Timing, Interaction overview |

### 2. Use Case Diagram — "who can do what?"
- **Actor** (stick man) = **outside** the system: a person or another system · **Use Case** (oval) = a task · **System boundary** (box) · **Association** (line).

<svg viewBox="0 0 320 170" width="320" height="170" role="img" aria-label="Use case: a citizen applies; Apply includes OTP check; urgent fee extends it">
  <rect x="80" y="8" width="230" height="155" fill="none" stroke="#9ca3af"/><text x="135" y="22" font-size="11" fill="currentColor">Certificate portal</text>
  <g stroke="currentColor" fill="none"><circle cx="30" cy="60" r="8"/><path d="M30 68 V92 M18 76 H42 M30 92 L20 108 M30 92 L40 108"/></g><text x="10" y="124" font-size="11" fill="currentColor">Citizen</text>
  <g fill="#d1fae5" stroke="#059669"><ellipse cx="135" cy="80" rx="42" ry="18"/><ellipse cx="260" cy="48" rx="42" ry="16"/><ellipse cx="260" cy="128" rx="42" ry="16"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="135" y="84">Apply</text><text x="260" y="52">Check OTP</text><text x="260" y="132">Urgent fee</text></g>
  <line x1="44" y1="80" x2="93" y2="80" stroke="currentColor"/>
  <g stroke="currentColor" stroke-dasharray="4" fill="none"><path d="M172 71 L218 55"/><path d="M220 120 L170 92"/></g>
  <g stroke="currentColor" fill="none"><path d="M211 53 L218 55 L214 61"/><path d="M174 99 L170 92 L178 92"/></g>
  <g font-size="9" fill="currentColor"><text x="162" y="52">«include»</text><text x="168" y="122">«extend»</text></g>
</svg>

| Relation | Meaning | Arrow |
|---|---|---|
| **«include»** | **Always** happens (compulsory) | Base → included |
| **«extend»** | **Sometimes** happens (optional) | Extra → base |
| Generalization | A kind of (farmer ⟶ citizen) | Hollow triangle |

### 3. Class Diagram — the most used
- **3 compartments of the box:** **Name / Attributes / Methods**. Symbols: `+` public · `-` private · `#` protected · `~` package.

```text
+--------------------------+
|        Citizen           |   ← Name
+--------------------------+
| - name : String          |   ← attributes
| # aadhaarRef : String    |
+--------------------------+
| + apply(form) : Boolean  |   ← methods
+--------------------------+
```

| Relation | Symbol | Example |
|---|---|---|
| **Association** | Plain line | Teacher — Student |
| **Aggregation** (weak has-a) | **Hollow diamond ◇** | Department ◇— Teacher |
| **Composition** (strong has-a) | **Filled diamond ◆** | House ◆— Room |
| **Generalization** (is-a) | **Hollow triangle △** | Car ⟶ Vehicle |
| **Realization** | Dashed line + △ | class ⇢ interface |
| **Dependency** | Dashed line + arrow | Uses it for a short time |

- **Multiplicity:** `1`, `0..1`, `*` (any number), `1..*` (at least one).

### 4. Sequence Diagram — "in what **order** messages go"
- **Lifeline** (dashed vertical line) · **Activation bar** (thin rectangle) · **time goes from top to bottom** · **Synchronous** = filled arrow → waits for the answer · **Asynchronous** = open arrow · **Return** = dashed line.
- Fragments: **alt** (if-else), **opt** (if), **loop**, **par** (in parallel).

### 5. The others, quickly

| Diagram | One line |
|---|---|
| **Activity** | Like a flowchart; **Swimlane** (who does it), fork/join |
| **State machine** | States of one object: applied → checked → approved |
| **Component** | Parts of the software |
| **Deployment** | Which software on which **hardware** |
| **Object** | A class diagram of one moment |
| **Communication** | Like Sequence, but the stress is on **links** |

## Tricks
- **Filled diamond = "die together" (Composition); hollow diamond = "live apart" (Aggregation).**
- **include = compulsory (I = Important), extend = extra (E = Extra).**
- In the question, "**time / order**" → Sequence · "**static structure**" → Class · "**from the user's view**" → Use Case · "**server/hardware**" → Deployment.

## Examples
**Example 1:** In an ATM, "Withdraw money" always needs "Check PIN". Relation? → **«include»**

**Example 2:** Library and book — the book remains even if the library closes. → **Aggregation (◇)**

**Example 3:** What does `-` mean in `- balance : double`? → **private**

**Example 4:** To show the order of messages between User → App → Server → Database at Login. → **Sequence Diagram**
