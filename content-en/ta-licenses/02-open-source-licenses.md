---
title_en: "Open Source Licenses: GNU GPL, MIT, Apache"
---

## What is it?
- **Open Source Software (OSS)** = software whose **source code is open** — read, change, share. Grandmother's recipe was written out for everyone; improve it and share it again.
- But "open" does **not** mean "**no rules**" — each has a **licence**: GPL, MIT, Apache.
- **Copyleft** = "use and change my code — but **keep what you make open too**." (The opposite of copyright, yet based on copyright.)

## Rules
### 1. The 4 freedoms of Free Software (FSF — Richard Stallman)

| # | Freedom |
|---|---|
| **0** | To **run** it for any purpose |
| **1** | To **study and change** the code |
| **2** | To **share copies** |
| **3** | To share **improved** copies |

- **GNU Project** 1983, **FSF** 1985 (Stallman) · **OSI (Open Source Initiative)** 1998 — "Open Source Definition" (10 conditions).

### 2. Three main licences (named in the syllabus)

| | **GNU GPL** | **MIT** | **Apache 2.0** |
|---|---|---|---|
| Type | **Strong Copyleft** | **Permissive** (simplest) | **Permissive** |
| Can it be changed and **closed (proprietary)**? | **No** — must stay GPL | **Yes** | **Yes** |
| Must the source be given? | **Yes** (when you distribute) | No | No |
| Keep the copyright notice | Yes | **Yes (the only condition)** | Yes + **NOTICE** file |
| **Patent right** | Yes in GPLv3 | Not written | **Clearly given** |
| State what you changed | Yes | No | **Yes** |
| Examples | **Linux kernel (v2)**, Git, WordPress, Bash | **React, jQuery, Node.js**, Rails, Laravel | **Android (AOSP), Kubernetes, TensorFlow**, Hadoop, Swift |

- GPLv2 (1991), **GPLv3 (2007)** — against "Tivoization" (blocking by hardware) and patents.

### 3. Know the others

| Licence | Feature | Examples |
|---|---|---|
| **LGPL** (Lesser GPL) | **Weak copyleft**: a library can be **joined to a closed app** | GTK, FFmpeg |
| **AGPL** | GPL + give the code even if you only offer a **service over a network** | Nextcloud, Grafana |
| **BSD** (2-, 3-clause) | Like MIT | FreeBSD, Nginx |
| **MPL 2.0** | **File-level** copyleft | Firefox |
| **Creative Commons** | Not for code — **text, pictures**: CC BY, BY-SA, BY-NC | Wikipedia (CC BY-SA) |
| Dual license | Two ways: GPL or money | MySQL, Qt |

- **Order of strictness:** Public Domain → **MIT/BSD → Apache** → MPL → LGPL → **GPL → AGPL** (strictest).

### 4. Points in practice
- Use GPL code **only inside the organisation** (not distributed outside) → **no need** to publish the source. With **AGPL** it is needed if it is a web service.
- **Apache 2.0 code can go into GPLv3**; **not into GPLv2-only**.
- A GitHub repo **without a licence** = **all rights with the owner** — you cannot use it!
- **Benefits:** free/cheap, transparent, no vendor lock-in, help of the community. **Drawbacks:** support yourself, take care of licences.
- India: **OpenForge** (openforge.gov.in, NeGD) — a platform to share government code; **BOSS Linux** (C-DAC); GODL-India = the licence for government **data**.

## Tricks
- **G-PL = "Give back". MIT = "do what you like (keep the name)". Apache = MIT + Patent.**
- "**Copyleft**" → GPL family. "**Permissive**" → MIT, BSD, Apache.
- "**Catches SaaS too**" → **AGPL**. "**Library**" → **LGPL**.
- Linux kernel = **GPLv2** (not v3) — asked directly.

## Examples
**Example 1:** A company wants to change GPL code and sell it as **closed** software. Allowed? → **No** — the source must be given under GPL

**Example 2:** Which licence gives the user a **clear patent right**? → **Apache 2.0**

**Example 3:** The shortest, with only the condition of keeping the copyright notice? → **MIT**

**Example 4:** You found code on GitHub without a LICENSE file. Can you use it? → **No** (not without the owner's permission)
