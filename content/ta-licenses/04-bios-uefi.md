---
title_gu: BIOS અને UEFI
title_en: BIOS and UEFI
section: ta-licenses
order: 4
marks_weight: 4
---

## આ શું છે?
- કમ્પ્યુટર ચાલુ કરો ત્યારે Windows **સીધું** નથી આવતું. પહેલાં **motherboard ની ચિપ** માંથી નાનો પ્રોગ્રામ જાગે, બધું તપાસે, પછી OS ને બોલાવે. એ પ્રોગ્રામ = **BIOS** (જૂનો) કે **UEFI** (નવો).
- **Firmware (ફર્મવેર)** = હાર્ડવેરમાં કાયમી રહેતું સોફ્ટવેર.
- નિશાળ જેવું: પટાવાળો વહેલો આવી બારણાં ખોલે, લાઇટ તપાસે (**POST**), પછી આચાર્યને (OS) બોલાવે.

## નિયમ
### 1. Boot ની પ્રક્રિયા (ક્રમ ગોખો)
**Power On → BIOS/UEFI → POST → Boot device શોધો → Boot loader (MBR / EFI) → OS Kernel → Login**

- **POST (Power-On Self-Test)** = RAM, CPU, keyboard, ડિસ્ક બરાબર છે? ભૂલ હોય તો **beep code**.
- **Bootstrap / Bootloader** = OS ને RAM માં લાવનાર: Windows Boot Manager, **GRUB** (Linux).
- **Dual boot** = એક PC માં બે OS (Windows + Linux); ચાલુ કરતાં **GRUB** જેવું boot menu પૂછે કે કયું.
- **Cold boot** = બંધથી ચાલુ (POST પૂરો) · **Warm boot** = Restart.

### 2. BIOS vs UEFI (અગત્યનું)

| | **BIOS** | **UEFI** |
|---|---|---|
| પૂરું નામ | Basic Input/Output System | Unified Extensible Firmware Interface |
| શરૂઆત | 1975 (CP/M), 1981 IBM PC | Intel EFI (2000 આસપાસ) → UEFI 2005+ |
| Mode | **16-bit** | **32/64-bit** |
| સ્ક્રીન | વાદળી, ફક્ત keyboard | **ચિત્ર + mouse**, નેટવર્ક |
| Partition | **MBR** | **GPT** |
| ડિસ્ક મર્યાદા | **2 TB** | **9.4 ZB** (512-byte sector) |
| Primary partition | **4** | **128** (Windows) |
| Boot ઝડપ | ધીમી | **ઝડપી** |
| **Secure Boot** | **ના** | **હા** |
| ક્યાં સચવાય | ચિપ + CMOS | ચિપ + **EFI System Partition (ESP, FAT32)** |

- **CSM (Compatibility Support Module / Legacy)** = UEFI માં જૂનું BIOS mode.

### 3. Secure Boot અને TPM
- **Secure Boot** = ફક્ત **સહી કરેલો (digitally signed)** bootloader ચાલે → **Bootkit / Rootkit** અટકે. Keys: **PK → KEK → db (મંજૂર) / dbx (પ્રતિબંધિત)**.
- **TPM (Trusted Platform Module)** = key સાચવતી સુરક્ષા ચિપ → **BitLocker**. **Windows 11 માટે TPM 2.0 + UEFI Secure Boot (capable)** જરૂરી.
- **2026 ની ઘટના:** Microsoft ની **2011 ની Secure Boot certificates** જૂન 2026 થી પૂરી થવા લાગી → **2023 ની** નવી certificate જોઈએ, નહીં તો boot ભાગના સુરક્ષા સુધારા ન મળે.

### 4. CMOS
- **CMOS** = તારીખ-સમય અને BIOS સેટિંગ સાચવતી નાની મેમરી; **CR2032** સિક્કા-બેટરીથી ચાલે.
- **ઘડિયાળ વારંવાર પાછળ / સેટિંગ ભૂંસાય** → **CMOS battery** ખલાસ. BIOS password ભૂલ્યા → **Clear CMOS** (jumper).

### 5. BIOS/UEFI માં શું બદલાય?
Boot order (USB પહેલાં) · તારીખ-સમય · **Virtualization (Intel VT-x / AMD-V)** ચાલુ · Secure Boot · પાસવર્ડ · Fan, RAM ઝડપ.
- ખોલવા: **Del, F2, F10, F12** (boot menu), Esc — કંપની પ્રમાણે.
- **Flashing** = firmware update — વચ્ચે વીજળી ન જવી જોઈએ. ચિપ = **Flash / EEPROM** (પહેલાં ROM).

### 6. MBR vs GPT

| | **MBR** | **GPT** |
|---|---|---|
| જગ્યા | પહેલો sector (**512 byte**; 446 code + 64 table + 2 signature) | શરૂઆત **અને છેડે નકલ** |
| સુરક્ષા | નકલ નહીં | **Backup + CRC32** |
| ડિસ્ક | 2 TB | 2 TB થી ઘણી મોટી |

## ટ્રિક
- **BIOS–MBR–2TB–16bit** અને **UEFI–GPT–ZB–64bit** — બે જોડી ગોખો.
- **"U = ઉપર ગયું": ચિત્ર, mouse, Secure Boot, મોટી ડિસ્ક.**
- ઘડિયાળ ખોટી → **CMOS battery**. Beep → **POST ભૂલ** (મોટેભાગે RAM).
- "VM ચાલતું નથી, Virtualization disabled" → **BIOS/UEFI** માં ચાલુ કરો.

## ઉદાહરણ
**ઉદાહરણ 1:** 4 TB ડિસ્કની પૂરી જગ્યા boot drive તરીકે જોઈએ. → **GPT + UEFI**

**ઉદાહરણ 2:** ચાલુ કરતાં 3 beep, સ્ક્રીન કાળી. કયો તબક્કો નિષ્ફળ? → **POST**

**ઉદાહરણ 3:** દર સવારે તારીખ 2002 બતાવે. → **CMOS battery (CR2032)** બદલો

**ઉદાહરણ 4:** Windows 11 upgrade નથી થતું: "TPM 2.0 required". ક્યાં તપાસશો? → **UEFI સેટિંગ** (fTPM / PTT ચાલુ કરો)
