---
title_en: BIOS and UEFI
---

## What is it?
- When you switch on a computer Windows does **not** come **directly**. First a small program wakes up from a **chip on the motherboard**, checks everything, then calls the OS. That program = **BIOS** (old) or **UEFI** (new).
- **Firmware** = software that lives permanently in hardware.
- Like a school: the peon comes early, opens the doors, checks the lights (**POST**), then calls the principal (OS).

## Rules
### 1. The Boot process (learn the order)
**Power On → BIOS/UEFI → POST → find the Boot device → Boot loader (MBR / EFI) → OS Kernel → Login**

- **POST (Power-On Self-Test)** = are RAM, CPU, keyboard and disk all right? On an error, a **beep code**.
- **Bootstrap / Bootloader** = brings the OS into RAM: Windows Boot Manager, **GRUB** (Linux).
- **Dual boot** = two OSs in one PC (Windows + Linux); at start a boot menu such as **GRUB** asks which one.
- **Cold boot** = from off to on (full POST) · **Warm boot** = Restart.

### 2. BIOS vs UEFI (important)

| | **BIOS** | **UEFI** |
|---|---|---|
| Full name | Basic Input/Output System | Unified Extensible Firmware Interface |
| Began | 1975 (CP/M), 1981 IBM PC | Intel EFI (around 2000) → UEFI 2005+ |
| Mode | **16-bit** | **32/64-bit** |
| Screen | Blue, keyboard only | **Pictures + mouse**, network |
| Partition | **MBR** | **GPT** |
| Disk limit | **2 TB** | **9.4 ZB** (512-byte sector) |
| Primary partition | **4** | **128** (Windows) |
| Boot speed | Slow | **Fast** |
| **Secure Boot** | **No** | **Yes** |
| Where kept | Chip + CMOS | Chip + **EFI System Partition (ESP, FAT32)** |

- **CSM (Compatibility Support Module / Legacy)** = the old BIOS mode inside UEFI.

### 3. Secure Boot and TPM
- **Secure Boot** = only a **digitally signed** bootloader runs → stops **Bootkits / Rootkits**. Keys: **PK → KEK → db (allowed) / dbx (banned)**.
- **TPM (Trusted Platform Module)** = a security chip that keeps keys → **BitLocker**. **Windows 11 needs TPM 2.0 + UEFI Secure Boot (capable)**.
- **Event of 2026:** Microsoft's **Secure Boot certificates of 2011** began to expire from June 2026 → the new certificates **of 2023** are needed, otherwise security fixes for the boot part will not come.

### 4. CMOS
- **CMOS** = a small memory that keeps date-time and BIOS settings; runs on a **CR2032** coin battery.
- **Clock goes back again and again / settings are lost** → the **CMOS battery** is dead. BIOS password forgotten → **Clear CMOS** (jumper).

### 5. What can be changed in BIOS/UEFI?
Boot order (USB first) · date-time · turning on **Virtualization (Intel VT-x / AMD-V)** · Secure Boot · password · Fan, RAM speed.
- To open: **Del, F2, F10, F12** (boot menu), Esc — depends on the company.
- **Flashing** = firmware update — power must not go in between. Chip = **Flash / EEPROM** (earlier ROM).

### 6. MBR vs GPT

| | **MBR** | **GPT** |
|---|---|---|
| Place | First sector (**512 byte**; 446 code + 64 table + 2 signature) | At the start **and a copy at the end** |
| Safety | No copy | **Backup + CRC32** |
| Disk | 2 TB | Much larger than 2 TB |

## Tricks
- **BIOS–MBR–2TB–16bit** and **UEFI–GPT–ZB–64bit** — learn the two sets.
- **"U = Upgraded": pictures, mouse, Secure Boot, large disks.**
- Wrong clock → **CMOS battery**. Beep → **POST error** (mostly RAM).
- "VM does not run, Virtualization disabled" → turn it on in **BIOS/UEFI**.

## Examples
**Example 1:** The full space of a 4 TB disk is wanted as the boot drive. → **GPT + UEFI**

**Example 2:** 3 beeps at start, black screen. Which stage failed? → **POST**

**Example 3:** Every morning the date shows 2002. → change the **CMOS battery (CR2032)**

**Example 4:** Windows 11 upgrade fails: "TPM 2.0 required". Where will you check? → **UEFI settings** (turn on fTPM / PTT)
