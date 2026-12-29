---
title_en: Hardware & Licenses — Last-minute Revision
---

The main points and tricks of every chapter on one page. If you cannot recall something, press the chapter title and read the full page.

### 0. [Start — basic words of hardware and OS](/ta-licenses/basics)
- **ALU** = calculation and comparison (Arithmetic Logic Unit) · **CU** = gives orders to all (Control Unit) · **Register** = the **fastest, smallest** memory inside the CPU · **Cache** = between CPU and RAM; **L1** fastest → L2 → L3 · **Clock speed** = beats per second — **GHz**
- **RAM = a slate** (wiped when switched off) · **ROM = a printed book**.
- **SRAM = Speed (cache); DRAM = Daily (main memory).**
- **chmod:** r = 4, w = 2, x = 1 → 755 = rwx r-x r-x · 644 = rw- r-- r--.
- **4 conditions of Deadlock = "M-H-N-C":** break any one → no deadlock.

### 1. [Software Licences and EULA](/ta-licenses/software-licenses)

| Type | Free? | Source code? | Examples |
|---|---|---|---|
| **Proprietary (Commercial)** | No | No | Windows, MS Office, Photoshop |
| **Freeware** | **Yes, for ever** | **No** | WhatsApp, Chrome, Adobe Acrobat Reader |
| **Shareware / Trialware** | **A few days** or half the features, then pay | No | WinRAR (40 days) |
| **Freemium** | Basic free, extra for money | No | Canva, Zoom |
| **Adware** | Free, but with **advertisements** | No |  |
| **Open Source / FOSS** | Mostly | **Yes** | Linux, LibreOffice, Firefox |
| **Public Domain** | Yes, no rights kept | Yes | SQLite |

- **Freeware = free but a closed box; Open source = an open recipe; Shareware = taste, then buy.**
- **OEM = "born with the machine, dies with the machine".**
- **Perpetual = buying a house; Subscription = living on rent.**
- "I Agree" = **EULA (Clickwrap)**.

### 2. [Open Source Licences — GPL, MIT, Apache](/ta-licenses/open-source-licenses)

|  | **GNU GPL** | **MIT** | **Apache 2.0** |
|---|---|---|---|
| Type | **Strong Copyleft** | **Permissive** (simplest) | **Permissive** |
| Can it be changed and made **closed (proprietary)**? | **No** — must stay GPL | **Yes** | **Yes** |
| Must the source be given? | **Yes** (when you distribute) | No | No |
| Keep the copyright notice | Yes | **Yes (the only condition)** | Yes + **NOTICE** file |
| **Patent rights** | Yes in GPLv3 | Not written | **Given clearly** |
| Write what was changed | Yes | No | **Yes** |
| Examples | **Linux kernel (v2)**, Git, WordPress, Bash | **React, jQuery, Node.js**, Rails, Laravel | **Android (AOSP), Kubernetes, TensorFlow**, Hadoop, Swift |

- **G-PL = "Give back". MIT = "Do what you like (keep the name)". Apache = MIT + Patent.**
- "**Copyleft**" → the GPL family. "**Permissive**" → MIT, BSD, Apache.
- "**Covers SaaS too**" → **AGPL**. "**Library**" → **LGPL**.
- Linux kernel = **GPLv2** (not v3) — asked directly.

### 3. [Hardware Warranty, AMC and Lifecycle](/ta-licenses/warranty-amc-lifecycle)

|  | **Comprehensive (CAMC)** | **Non-comprehensive (NCMC)** |
|---|---|---|
| Labour (Service) | ✔ | ✔ |
| **Spare parts** | **✔ Included** | **✗ Paid separately** |
| Price | **More** (~8–12% of the price of the equipment) | Less |

- **Warranty = at the start, free; AMC = After, for money.**
- **Comprehensive = "C = Complete" → parts included too.**
- "**Degauss is useless on an SSD**" — an SSD has no magnet.
- Lifecycle: **"P-P-D-U-R-D"** (Plan, Procure, Deploy, Use, Refresh, Dispose).

### 4. [BIOS and UEFI](/ta-licenses/bios-uefi)

|  | **BIOS** | **UEFI** |
|---|---|---|
| Full name | Basic Input/Output System | Unified Extensible Firmware Interface |
| Began | 1975 (CP/M), 1981 IBM PC | Intel EFI (around 2000) → UEFI 2005+ |
| Mode | **16-bit** | **32/64-bit** |
| Screen | Blue, keyboard only | **Graphics + mouse**, network |
| Partition | **MBR** | **GPT** |
| Disk limit | **2 TB** | **9.4 ZB** (512-byte sector) |
| Primary partition | **4** | **128** (Windows) |
| Boot speed | Slow | **Fast** |
| **Secure Boot** | **No** | **Yes** |
| Where it is kept | Chip + CMOS | Chip + **EFI System Partition (ESP, FAT32)** |

- **BIOS–MBR–2TB–16bit** and **UEFI–GPT–ZB–64bit** — learn the two sets by heart.
- **"U = Upgraded": graphics, mouse, Secure Boot, large disk.**
- Wrong clock → **CMOS battery**. Beep → **POST error** (mostly RAM).
- "VM does not run, Virtualization disabled" → turn it on in **BIOS/UEFI**.
