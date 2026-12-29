---
title_en: "Security Operations: SOC, SIEM and Incident Response"
---

## What is it?
- **SOC (Security Operations Centre)** = the **24×7 control room** of cyber security — like a police control room.
- **SIEM (Security Information and Event Management, say "seem")** = software that **collects logs** of all devices, **connects them** and warns — one big screen of hundreds of CCTVs that itself says "something is wrong here".
- **Incident Response (IR)** = **fixed steps** when an attack happens — a fire brigade drill.

## Rules
### 1. Event → Alert → Incident

| Word | Meaning |
|---|---|
| **Event** | Anything that happened (login) |
| **Alert** | Doubtful → a warning |
| **Incident** | **Real** harm/danger to CIA |
| **Breach** | Data **went out** |

### 2. People of the SOC

| Level | Work |
|---|---|
| **Tier 1 — Triage Analyst** | Sees alerts, separates true and false |
| **Tier 2 — Incident Responder** | Deep investigation, stops it |
| **Tier 3 — Threat Hunter** | Searches for **hidden** attacks actively |
| **SOC Manager / CISO** | Management |

- SOC = **People + Process + Technology**. Gujarat: **GSOC** (Gujarat Security Operations Centre, May 2022).

### 3. SIEM

**SIEM = SIM (keeping logs, reports) + SEM (immediate alerts).**
**Steps:** Collect → same form (**Normalize**) → **Correlate** → alert → report.
- Tools: **Splunk, IBM QRadar, Microsoft Sentinel, Elastic, Wazuh** (open source).

| | What it does |
|---|---|
| **SIEM** | **Sees, warns** |
| **SOAR** | **Automatic action** (Playbook: block an IP) |
| **XDR** | endpoint + network + email in one place |
| **UEBA** | Changes in people's **behaviour** |
| **Threat Intelligence** | Information on attacks in the world |

- **IoC (Indicator of Compromise)** = proof that an attack **happened** (bad IP, hash) · **IoA (Indicator of Attack)** = an attack **is going on**.
- **MITRE ATT&CK** = a dictionary of attackers' methods (TTP).
- **Cyber Kill Chain** (Lockheed Martin) — 7: Reconnaissance → Weaponization → Delivery → Exploitation → Installation → **Command & Control (C2)** → Actions on Objectives. **Break it early = less harm.**

### 4. Steps of Incident Response (very important)

| **NIST SP 800-61 (4)** | **SANS (6) — PICERL** |
|---|---|
| 1. **Preparation** | 1. **P**reparation |
| 2. **Detection & Analysis** | 2. **I**dentification |
| 3. **Containment, Eradication & Recovery** | 3. **C**ontainment (**stop the spread**) |
| | 4. **E**radication (**remove the root**) |
| | 5. **R**ecovery (running again) |
| 4. **Post-Incident Activity** | 6. **L**essons Learned |

- The new NIST SP 800-61 **Rev. 3 (April 2025)** joins these steps to the 6 functions of **CSF 2.0**.
- **Inform CERT-In within 6 hours** (order of 28 April 2022); logs for **180 days** in India. Personal data lost → DPDP: inform the Data Protection Board and the people (from May 2027).
- **Containment:** **cut the machine off from the network** — **do not power it off**, evidence in RAM is lost.

### 5. Measures (KPI)

| Measure | Meaning |
|---|---|
| **MTTD** | Average time **to detect** |
| **MTTR** | Average time **to respond/repair** |
| **MTTC** | **To stop the spread** |
| **Dwell time** | How long the attacker stayed hidden |
| False positive rate | % of false alerts |

## Tricks
- **PICERL: "Prepare, Identify, Contain, Eradicate, Recover, Learn".**
- **Containment = stop the fire from spreading; Eradication = remove the cause of the fire** (the biggest trap).
- **SIEM = eyes, SOAR = hands.**
- "**Finds meaning by connecting (Correlation)**" → SIEM.

## Examples
**Example 1:** Ransomware was seen. The **first** thing to do? → **cut the machine off from the network** (Containment)

**Example 2:** The same ID logged in from Ahmedabad at 9:00 and Russia at 9:10. Who catches it? → **SIEM / UEBA ("Impossible travel")**

**Example 3:** 4 incidents were detected after 2, 4, 6, 12 hours. MTTD? → 24 ÷ 4 = **6 hours**

**Example 4:** The malware was removed, passwords changed, the flaw patched. Which step? → **Eradication**

**Example 5:** A bad IP is seen and it is blocked in the firewall by itself. → **SOAR**
