---
title_en: "Security Fundamentals: CIA Triad, Threat, Vulnerability, Risk"
---

## What is it?
- **Cyber Security** = protecting computers, networks and data from **theft, change and stoppage**.
- **Information Security** = protecting information, **even if it is on paper**. Cyber security is its digital part.
- **CIA Triad** — three foundations (understand by a bank locker):
  - **Confidentiality** — **only the owner** opens the locker.
  - **Integrity** — **nobody has changed** the things inside.
  - **Availability** — the locker **is open to you** when needed.

## Rules
### 1. CIA — what breaks it, what saves it (asked the most)

| | Meaning | Attack that breaks it | Protection |
|---|---|---|---|
| **C** Confidentiality | Only those with the right can **see** | Data leak, sniffing | **Encryption**, access control, MFA |
| **I** Integrity | Data is **not changed** | Tampering, MITM | **Hash**, digital signature |
| **A** Availability | **Available** in time | **DDoS**, ransomware, power failure | **Backup**, RAID, HA, DR |

- The opposite = **DAD**: **D**isclosure, **A**lteration, **D**estruction / Denial.
- **Beyond CIA:** **Authenticity** (really the same person), **Non-repudiation** (cannot say later "I did not do it" → **digital signature**), **Accountability** (who did it → log).

### 2. Four words (a trap)

| Word | Meaning | Example of a house |
|---|---|---|
| **Asset** | What is to be protected | Jewellery |
| **Threat** | What **can do** harm | Thief |
| **Vulnerability** | Our **weakness** | Open window |
| **Exploit** | The way of **using** the weakness | Climbing in through the window |
| **Risk** | **Chance × effect** of harm | Chance of a theft |
| **Control / Countermeasure** | Protection | Grille |

- **Risk = Threat × Vulnerability × Impact** (or Likelihood × Impact). No vulnerability → risk ≈ 0.
- **Attack surface** = **all** places that can be attacked (keep it small) · **Attack vector** = the path of attack (email, USB) · **Zero-day** = a flaw that has **no patch yet**.

### 3. 4 ways with Risk

| Way | Meaning | Example |
|---|---|---|
| **Mitigate** (reduce) | Put protection | Firewall |
| **Transfer** (hand over) | On someone else | **Insurance**, outsourcing |
| **Avoid** | Do not do the thing at all | Close a risky app |
| **Accept** | A small risk | Written approval |

- What remains after protection = **Residual risk**.
- **ALE = SLE × ARO**: SLE (loss in one event) = value of the Asset × Exposure %, ARO = how many times a year.

### 4. Types of Control

| By | Types |
|---|---|
| **Form** | **Administrative** (policy, training) · **Technical** (firewall) · **Physical** (lock, CCTV) |
| **Work** | **Preventive** (stops) · **Detective** (finds — IDS, log) · **Corrective** (repairs — backup) · **Deterrent** (scares — warning board) · **Compensating** (alternative) |

### 5. Important principles

| Principle | Meaning |
|---|---|
| **Defence in Depth** (Layered) | Many layers — a fort's moat, wall, gate |
| **Least Privilege** | The **least** rights enough for the work |
| **Need to Know** | Only the needed information |
| **Separation of Duties** | One person does not do the whole job (who makes the bill ≠ who approves it) |
| **Fail-safe / Fail-closed** | Stays **closed** if it fails |
| **Security by Design** | Security from the beginning |
| **Security through obscurity** | Depending only on hiding — **bad** |

- **AAA** = **Authentication** (who are you?) → **Authorization** (what can you do?) → **Accounting** (what did you do?).

## Tricks
- **CIA = "hide – don't change – keep running".**
- "Changed" → **I**; "was seen" → **C**; "site is down" → **A**.
- **Threat = thief, Vulnerability = open window, Risk = chance of theft.**
- **Insurance = Transfer** — an important question.

## Examples
**Example 1:** Someone entered the result website and changed marks. What was broken? → **Integrity**

**Example 2:** A server worth ₹1 crore, 40% loss in an attack, once in 4 years. Yearly loss? → SLE = ₹40 lakh, ARO = 0.25 → **ALE = ₹10 lakh**. Protection of ₹3 lakh is worth it ✔

**Example 3:** An old Windows without patches = ? → **Vulnerability** (not a Threat)

**Example 4:** An employee says "I did not send this order". Which property is needed? → **Non-repudiation**
