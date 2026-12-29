---
title_en: Hardware Warranty, AMC and Lifecycle
---

## What is it?
- **Warranty** = a company's **promise**: "if it breaks within this time we will **repair it free**." Comes **free** with the purchase.
- **AMC (Annual Maintenance Contract)** = a **yearly maintenance contract** made **after the warranty ends** — for **money**. Like the yearly service of a home RO/AC.
- **Hardware Lifecycle** = the whole life of a device: from planning to **disposal**.

## Rules
### 1. Warranty vs Guarantee vs AMC

| | **Warranty** | **Guarantee** | **AMC** |
|---|---|---|---|
| What | **Repair** | **Replacement or money back** | Care for a year |
| When | From purchase | From purchase | **After the warranty** |
| Price | Included in the price | Included | **Separate money** |
| In writing | Yes | Can be oral too | **Written contract** |

- **Extended warranty** = paying to lengthen the warranty. **Limited warranty** = only some parts.

**Types of warranty service:** **On-site** (the engineer comes to you) · **Carry-in / Return-to-base** (you take it) · **NBD (Next Business Day)** · **24×7×4** (within 4 hours — for servers) · **DMR / KYHD** (Keep Your Hard Drive — the failed disk is **not given back**, for data security).
- **Not covered by warranty:** dropping, water, voltage shock, broken seal, things that get used up such as battery/toner (Consumables).
- **DOA (Dead on Arrival)** = does not work when the box is opened → the seller gives a new one.

### 2. Types of AMC (asked directly)

| | **Comprehensive (CAMC)** | **Non-comprehensive (NCMC)** |
|---|---|---|
| Labour (Service) | ✔ | ✔ |
| **Spare parts** | **✔ included** | **✗ separate money** |
| Price | **More** (~8–12% of the device price) | Less |

- **Preventive maintenance (PM)** = regular cleaning and checking (every 3 months) · **Corrective / Breakdown** = when it fails.
- In an AMC contract: **list of devices, SLA** (reply in how many hours), **Uptime** (98%), **Penalty**, number of PMs, standby device, period.
- **Uptime % = (total time − down time) ÷ total time × 100**
- **Response time** = how soon after a complaint the engineer **comes / replies** · **Resolution time** = how soon it is **working again**.
- **MTTR** = average time to repair (less is better) · **MTBF** = average time **between** two failures (more is better).

### 3. Hardware Lifecycle — 6 steps

| # | Step | What |
|---|---|---|
| 1 | **Plan** | Need, budget |
| 2 | **Procure** | Buying — in government **GeM** / tender, **GFR 2017** |
| 3 | **Deploy** | Setting up, **Asset tag**, inventory |
| 4 | **Use & Maintain** | Warranty / AMC, patch, firmware |
| 5 | **Refresh / Replace** | PC ~4–5 years, server ~5–7 years |
| 6 | **Dispose** | **Erase the data** → E-waste |

- **TCO (Total Cost of Ownership)** = purchase + electricity + maintenance + support + disposal (not only the price).
- **Depreciation** = counting the price of a device as falling every year in accounts.
- **EOL (End of Life)** = sale stops · **EOSL / EOS (End of Support)** = patches and parts stop → **security risk**, replace it.
- **Bathtub curve:** more failures at the start (**Infant mortality**) → fewer in the middle → more at the end from **wear**.

### 4. Erasing data — NIST SP 800-88

| Method | Meaning | Example |
|---|---|---|
| **Clear** | Writing over by software | Overwrite, factory reset |
| **Purge** | Cannot be recovered even in a lab | **Cryptographic erase, Degaussing** (only magnetic disks — not SSD) |
| **Destroy** | Physical destruction | Shredding, melting |

- **E-Waste (Management) Rules, 2022** (from 1 April 2023): **EPR** (Extended Producer Responsibility) — the maker takes it back; give only to registered recyclers; CPCB.
- **4 R:** Reduce, Reuse, Recycle, Recover.

## Tricks
- **Warranty = Wait (free, early period); AMC = After (later, paid).**
- **Comprehensive = "C = Complete" → parts included too.**
- "**Degaussing is useless on an SSD**" — an SSD has no magnet.
- Lifecycle: **"P-P-D-U-R-D"** (Plan, Procure, Deploy, Use, Refresh, Dispose).

## Examples
**Example 1:** Under the AMC a printer part was changed and a bill came. Which AMC? → **Non-comprehensive**

**Example 2:** A device was down 7.2 hours in 30 days. Uptime? → (720 − 7.2) ÷ 720 = **99%**

**Example 3:** An SSD with secret data before disposal. Will Degaussing do? → **No** → Cryptographic erase / Shred

**Example 4:** PC ₹50,000; CAMC 10% × 3 years; electricity ₹3,000/year × 5; disposal ₹500. TCO?
- 50,000 + 15,000 + 15,000 + 500 = **₹80,500**
