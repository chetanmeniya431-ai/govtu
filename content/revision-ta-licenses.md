---
title_gu: હાર્ડવેર અને લાઇસન્સ — છેલ્લી રિવિઝન
title_en: Hardware & Licenses — Last-minute Revision
---

દરેક પ્રકરણના મુખ્ય મુદ્દા અને ટ્રિક, એક જ પાના પર. કંઈ યાદ ન આવે તો પ્રકરણનું શીર્ષક દબાવી આખું પાનું વાંચો.

### 0. [શરૂઆત — હાર્ડવેર અને OS ના મૂળ શબ્દો](/ta-licenses/basics)
- **ALU** = ગણતરી અને સરખામણી (Arithmetic Logic Unit) · **CU** = બધાને હુકમ આપે (Control Unit) · **Register** = CPU ની અંદરની **સૌથી ઝડપી, સૌથી નાની** મેમરી · **Cache** = CPU અને RAM વચ્ચે; **L1** સૌથી ઝડપી → L2 → L3 · **Clock speed** = સેકન્ડે કેટલા ધબકારા — **GHz**
- **RAM = કાચી પાટી** (બંધ થતાં ભૂંસાય) · **ROM = પાકું પુસ્તક**.
- **SRAM = Speed (cache); DRAM = Daily (મુખ્ય મેમરી).**
- **chmod:** r = 4, w = 2, x = 1 → 755 = rwx r-x r-x · 644 = rw- r-- r--.
- **Deadlock ની 4 શરત = "M-H-N-C":** એક પણ તોડો → deadlock નહીં.

### 1. [સોફ્ટવેર લાઇસન્સ અને EULA](/ta-licenses/software-licenses)

| પ્રકાર | મફત? | સોર્સ કોડ? | ઉદાહરણ |
|---|---|---|---|
| **Proprietary (Commercial)** | ના | ના | Windows, MS Office, Photoshop |
| **Freeware** | **હા, કાયમ** | **ના** | WhatsApp, Chrome, Adobe Acrobat Reader |
| **Shareware / Trialware** | **થોડા દિવસ** કે અડધી સુવિધા, પછી પૈસા | ના | WinRAR (40 દિવસ) |
| **Freemium** | મૂળ મફત, વધારાનું પૈસે | ના | Canva, Zoom |
| **Adware** | મફત, પણ **જાહેરાત** | ના |  |
| **Open Source / FOSS** | મોટેભાગે | **હા** | Linux, LibreOffice, Firefox |
| **Public Domain** | હા, કોઈ હક નહીં | હા | SQLite |

- **Freeware = મફત પણ બંધ ડબ્બો; Open source = ખુલ્લી રેસિપી; Shareware = ચાખો, પછી ખરીદો.**
- **OEM = "મશીન સાથે જન્મે, મશીન સાથે મરે".**
- **Perpetual = ઘર ખરીદવું; Subscription = ભાડે રહેવું.**
- "I Agree" = **EULA (Clickwrap)**.

### 2. [ઓપન સોર્સ લાઇસન્સ — GPL, MIT, Apache](/ta-licenses/open-source-licenses)

|  | **GNU GPL** | **MIT** | **Apache 2.0** |
|---|---|---|---|
| પ્રકાર | **Strong Copyleft** | **Permissive** (સૌથી સાદું) | **Permissive** |
| બદલીને **બંધ (proprietary)** બનાવાય? | **ના** — એ જ GPL રાખવું | **હા** | **હા** |
| સોર્સ આપવો પડે? | **હા** (વહેંચો ત્યારે) | ના | ના |
| કૉપીરાઇટ નોંધ રાખવી | હા | **હા (એક જ શરત)** | હા + **NOTICE** ફાઇલ |
| **Patent નો હક** | GPLv3 માં હા | લખેલો નથી | **સ્પષ્ટ આપે** |
| બદલ્યું તે લખવું | હા | ના | **હા** |
| ઉદાહરણ | **Linux kernel (v2)**, Git, WordPress, Bash | **React, jQuery, Node.js**, Rails, Laravel | **Android (AOSP), Kubernetes, TensorFlow**, Hadoop, Swift |

- **G-PL = "Give back" (પાછું આપો). MIT = "Mast — જે કરવું હોય તે કરો (નામ રાખો)". Apache = MIT + Patent.**
- "**Copyleft**" → GPL પરિવાર. "**Permissive**" → MIT, BSD, Apache.
- "**SaaS પણ પકડે**" → **AGPL**. "**Library**" → **LGPL**.
- Linux kernel = **GPLv2** (v3 નહીં) — સીધું પૂછાય.

### 3. [હાર્ડવેર વોરંટી, AMC અને લાઇફસાઇકલ](/ta-licenses/warranty-amc-lifecycle)

|  | **Comprehensive (CAMC)** | **Non-comprehensive (NCMC)** |
|---|---|---|
| મજૂરી (Service) | ✔ | ✔ |
| **ભાગ (Spare parts)** | **✔ સામેલ** | **✗ અલગ પૈસા** |
| કિંમત | **વધુ** (~સાધનની કિંમતના 8–12%) | ઓછી |

- **Warranty = Wait (મફત, શરૂઆતનો સમય); AMC = After (પછી, પૈસે).**
- **Comprehensive = "C = Complete" → ભાગ પણ સામેલ.**
- "**Degauss SSD પર નકામું**" — SSD માં ચુંબક નથી.
- Lifecycle: **"P-P-D-U-R-D"** (Plan, Procure, Deploy, Use, Refresh, Dispose).

### 4. [BIOS અને UEFI](/ta-licenses/bios-uefi)

|  | **BIOS** | **UEFI** |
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

- **BIOS–MBR–2TB–16bit** અને **UEFI–GPT–ZB–64bit** — બે જોડી ગોખો.
- **"U = ઉપર ગયું": ચિત્ર, mouse, Secure Boot, મોટી ડિસ્ક.**
- ઘડિયાળ ખોટી → **CMOS battery**. Beep → **POST ભૂલ** (મોટેભાગે RAM).
- "VM ચાલતું નથી, Virtualization disabled" → **BIOS/UEFI** માં ચાલુ કરો.
