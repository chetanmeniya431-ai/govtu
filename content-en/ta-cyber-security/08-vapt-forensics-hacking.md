---
title_en: VAPT, Digital Forensics and Ethical Hacking
---

## What is it?
- **VA (Vulnerability Assessment)** = a **list** of weaknesses — a doctor's full body check-up.
- **PT (Penetration Testing)** = really **trying to get in** to see if a weakness can be used — a trial theft with permission.
- **Ethical Hacking** = thinking like an attacker, with **written permission**, to find flaws.
- **Digital Forensics** = taking evidence out of a computer that **will stand in court**.

## Rules
### 1. VA vs PT (important)

| | **VA** | **Penetration Testing** |
|---|---|---|
| Question | "**What** is weak?" | "**How deep** can one get in?" |
| Method | **Automatic** scan | **By hand**, exploit |
| Wide/deep | **Wide** | **Deep** |
| How often | Monthly / quarterly | 1–2 times a year |
| False positive | More | Fewer |
| Tools | **Nessus, OpenVAS, Qualys** | **Metasploit, Burp Suite, Nmap**, Kali Linux |

| Test | What the tester knows |
|---|---|
| **Black box** | **Nothing** (like an outside attacker) |
| **White box** | **Everything** (code, plan) |
| **Grey box** | A little (an ordinary login) |

- **Steps:** Planning + **written permission (Rules of Engagement)** → Reconnaissance → Scanning → Exploitation → report → **check again** after repairs.
- **CVSS** (seriousness 0–10): Low 0.1–3.9 · **Medium 4.0–6.9** · **High 7.0–8.9** · **Critical 9.0–10**. **CVE** = number of a publicly known flaw (CVE-2021-44228 = Log4Shell) · **CWE** = type of flaw · **NVD** = NIST's database.
- Before hosting a government website, a "Safe to host" audit by a **CERT-In empanelled auditor**; CERT-In's 2025 guidelines — **at least one** audit **a year**.

### 2. Hackers and teams

| | Who |
|---|---|
| **White hat** | **With permission**, for good |
| **Black hat** | Criminal |
| **Grey hat** | **Without** permission, but no wish to harm (still illegal) |
| **Script kiddie** | A beginner using others' tools |
| **Hacktivist** | For an ideology |
| **State-sponsored (APT)** | Backed by a country |

- **Red Team** = attack · **Blue Team** = defence · **Purple** = both learn together · **Bug Bounty** = a reward to one who finds a flaw.
- **Responsible disclosure** = if you find a flaw, first tell the **company / CERT-In**; make it public only **after** it is repaired.
- **5 phases:** **Reconnaissance** (information) → **Scanning** → **Gaining Access** → **Maintaining Access** → **Clearing Tracks**. Passive recon = no direct contact (Google, WHOIS); Active = direct (port scan).

### 3. Steps of digital forensics
**Identification → Preservation → Collection → Examination → Analysis → Presentation / Reporting**

| Rule | Meaning |
|---|---|
| **Chain of Custody** | The evidence was **with whom, when, why** — a written chain of every handover; if it breaks → the court will not accept |
| **Write blocker** | **Nothing can be written** on the original disk |
| **Bit-stream image** | An **exact copy** of the whole disk; **work on the copy**, not the original |
| **Hash (SHA-256)** | **Proof** that copy = original |

- **Order of Volatility** (first what is lost soonest): **CPU register/cache → RAM → network state → disk → log/backup**.
- **Types:** Disk, Memory (Volatility), Network (Wireshark), Mobile (Cellebrite), Cloud, Email. Tools: **Autopsy, EnCase, FTK**.
- **Law:** electronic evidence — **Bharatiya Sakshya Adhiniyam 2023, section 63** (old Evidence Act **65B**), with a certificate; IT Act **79A** = examiner of electronic evidence. In Gujarat **NFSU (National Forensic Sciences University), Gandhinagar**.
- **Anti-forensics:** erasing data, steganography, changing logs.

## Tricks
- **VA = "list", PT = "get in".** Black box = **blindfolded**.
- **White hat = permission** — the difference is not the intention but the **permission**.
- **RAM first, disk later** (Volatility).
- **Chain of Custody = signature in a register** — who took it, who gave it.
- CVSS: Medium, High, Critical start at **4-7-9**.

## Examples
**Example 1:** A flaw has CVSS 9.8. Level? → **Critical** → patch at once

**Example 2:** A seized laptop is on. What do you take first? → **RAM** (lost when switched off)

**Example 3:** The SHA-256 of the copy and the original disk are the same. What is proved? → **Integrity** — the copy is exact

**Example 4:** Found a flaw in a friend's site without permission and told them. Which hacker? → **Grey hat**

**Example 5:** The tester was given the source code and plan. → **White box**
