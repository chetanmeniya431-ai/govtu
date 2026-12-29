---
title_en: Data Backup, Recovery and Lifecycle Management
---

## What is it?
- **Backup** = a **second copy** of data — the photocopy at home and the original in a bank locker.
- **Data Lifecycle Management (DLM)** = the **life** of data: birth → use → gets old → archive → destruction. Where and how to keep it at each stage.
- **Archive ≠ Backup:** Backup = **to bring back when lost**; Archive = old data in a cheap place **for the long term** (for law).

## Rules
### 1. The 6 stages of the Data Lifecycle

| # | Stage | Note |
|---|---|---|
| 1 | **Create / Collect** | Give a class (public, secret) |
| 2 | **Store** | Encryption, RAID |
| 3 | **Use** | Who may see it |
| 4 | **Share** | In a safe way |
| 5 | **Archive** | Cheap, slow place (Tape, Glacier) |
| 6 | **Destroy** | Erase — NIST 800-88 |

- **Retention policy** = how many years to keep (CERT-In: logs **180 days**; accounts 7–8 years) · **Data classification:** Public → Internal → Confidential → Secret.
- **ILM** (Information Lifecycle Management) = as the **value** of data falls, move it to a cheaper place.

### 2. Types of Backup

| | What it takes | Backup speed | Restore speed | Space |
|---|---|---|---|---|
| **Full** | Everything | Slow | **Fastest** (1 set) | Most |
| **Incremental** | Since the **last backup of any kind** | **Fastest** | **Slow** (Full + all) | **Least** |
| **Differential** | Since the **last Full** | Medium | Medium (Full + 1) | Growing |
| **Synthetic Full** | A new Full made from the old Full + incrementals | | | |
| **Mirror** | An exact copy; deletions are copied too | | | |
| **CDP** (Continuous) | Every change at once | | | RPO ≈ 0 |

### 3. The 3-2-1-1-0 rule
**3** copies · **2** different media (disk + tape/cloud) · **1** in another place (Off-site) · **1** **Immutable / Air-gapped** (ransomware cannot change it) · **0** errors (restore tested).

### 4. Where to keep it?

| | Benefit | Drawback |
|---|---|---|
| **On-site** | Fast restore | Both are lost in a fire/flood |
| **Off-site** | Safe in a disaster | Slow |
| **Cloud (BaaS)** | From anywhere, grows and shrinks | Internet, privacy |
| **Tape** | Cheap, **offline** | Slow |

### 5. Rotation — using old tapes again
- **GFS (Grandfather–Father–Son):** **son = daily, father = weekly, grandfather = monthly**.
- **FIFO**, **Tower of Hanoi**.

### 6. Terms
- **Backup window** = the time available for backup (1–5 at night) · **Snapshot** = a quick copy of that moment (stays **in the same place** → not a backup) · **Replication** = continuous copy (deletions are copied too) · **Bare-metal restore** = the whole machine with its OS · **Restore drill** = really bring it back every 3–6 months as a test.
- **WORM (Write Once, Read Many)** = write once; after that it **cannot be changed or erased** (CD-R, Object Lock).

## Tricks
- **Archive = "old, rarely needed"; Backup = "current, in case of loss".**
- **I = since yesterday, D = since Sunday (Full).**
- **Best against ransomware? → Offline / Immutable backup.**
- GFS: the son meets you daily, the grandfather monthly.

## Examples
**Example 1:** Full = 500 GB, 20 GB new daily. Full on Sunday, then Mon–Sat. Space for the week?
- Incremental: 500 + 6 × 20 = **620 GB** · Differential: 500 + (20 + 40 + 60 + 80 + 100 + 120) = 500 + 420 = **920 GB**

**Example 2:** The office caught fire; the backup was in the same room. Which rule was broken? → 3-2-**1** (Off-site)

**Example 3:** Papers of 10-year-old cases, needed about once a year. → **Archive** (Cold storage)

**Example 4:** Why a backup when there is a replica? → a **deletion** by mistake/attack happens **in the replica too**
