---
title_gu: શરૂઆત — હાર્ડવેર અને OS ના મૂળ શબ્દો
title_en: "Basics: Computer Hardware and Operating System"
section: ta-licenses
order: 0
marks_weight: 1
---

## આ શું છે?
- **કમ્પ્યુટર** = માહિતી લે (**Input**) → ગણતરી કરે (**Process**) → જવાબ આપે (**Output**). રસોડા જેવું: શાક આવે, રંધાય, થાળી પીરસાય.
- **હાર્ડવેર (Hardware)** = હાથથી અડી શકાય તે ભાગ · **સોફ્ટવેર (Software)** = તેને કામ કહેતી સૂચનાઓ.
- **OS (Operating System)** = **મેનેજર**: કયો પ્રોગ્રામ ક્યારે ચાલે, કોને કેટલી મેમરી, કઈ ફાઇલ ક્યાં. દા.ત. Windows, Linux, Android.
- **વધારાનું પાનું:** જાહેરાતમાં OS અલગ લાઇનમાં **નથી**, પણ "Hardware" અને બીજાં પાનાં સમજવા આ શબ્દો જોઈએ.

## નિયમ
### 1. CPU — કમ્પ્યુટરનું મગજ

| ભાગ | કામ |
|---|---|
| **ALU** | ગણતરી અને સરખામણી (Arithmetic Logic Unit) |
| **CU** | બધાને હુકમ આપે (Control Unit) |
| **Register** | CPU ની અંદરની **સૌથી ઝડપી, સૌથી નાની** મેમરી |
| **Cache** | CPU અને RAM વચ્ચે; **L1** સૌથી ઝડપી → L2 → L3 |
| **Clock speed** | સેકન્ડે કેટલા ધબકારા — **GHz** |

- ચક્ર: **Fetch → Decode → Execute** · **Multi-core** = એક ચિપમાં ઘણા CPU · 32-bit OS → વધુમાં વધુ **4 GB** RAM.

### 2. મેમરી (અગત્યનું)

| | **RAM** | **ROM** |
|---|---|---|
| વીજળી જાય તો | **ભૂંસાય** (Volatile) | **રહે** (Non-volatile) |
| કામ | ચાલુ કામ | Firmware (BIOS) |
| પ્રકાર | **SRAM** (ઝડપી, cache) · **DRAM** (સસ્તી, મુખ્ય RAM, refresh જોઈએ) | PROM (1 વાર લખાય) · EPROM (**UV** પ્રકાશથી ભૂંસાય) · **EEPROM / Flash** (વીજળીથી) |

- **ઝડપનો ક્રમ:** Register > Cache > RAM > SSD > HDD > Tape. નીચે જતાં **ધીમી, સસ્તી, મોટી**.
- **એકમ:** 4 bit = **Nibble** · 8 bit = **Byte** · 1024 Byte = 1 KB → MB → GB → TB → **PB → EB → ZB → YB**.

### 3. સ્ટોરેજ, સાધનો, પોર્ટ

| | વિગત |
|---|---|
| **HDD** | ફરતી ચકતી, ધીમી, સસ્તી |
| **SSD** | Flash ચિપ, ફરતો ભાગ નહીં, ઝડપી; **NVMe** (PCIe) સૌથી ઝડપી |
| CD / DVD / Blu-ray | 700 MB / 4.7 GB / 25 GB |
| **Input** | Keyboard, Mouse, Scanner, **OMR** (જવાબપત્ર), **MICR** (ચેક), **OCR** (લખાણ ઓળખે), Barcode |
| **Output** | Monitor, Speaker, Plotter; પ્રિન્ટર — **Impact** (Dot-matrix), **Non-impact** (Laser, Inkjet) |
| **પોર્ટ** | USB, HDMI (ચિત્ર + અવાજ), VGA (ફક્ત ચિત્ર), **RJ-45** (LAN) |
| **SMPS** | AC → **DC** વીજળી · **UPS** = વીજળી જાય ત્યારે થોડી વાર ચાલુ રાખે |

### 4. OS નાં કામ અને પ્રકાર
- **કામ:** Process · Memory · File · Device · Security સંભાળવી. **Kernel** = OS નું હૃદય · **Shell** = વપરાશકર્તા અને kernel વચ્ચે.
- **પ્રકાર:** Batch · Time-sharing (Multi-tasking) · **Real-time (RTOS** — રોકેટ, હૉસ્પિટલ) · Distributed · Network · Mobile.
- **Process** = ચાલતો પ્રોગ્રામ (પોતાની મેમરી) · **Thread** = process ની અંદરનું નાનું કામ (મેમરી **વહેંચે**).

### 5. CPU Scheduling

| રીત | કોને પહેલાં | ધ્યાન |
|---|---|---|
| **FCFS** | જે પહેલાં આવે | લાંબું કામ આગળ → બધા રાહ જુએ (**Convoy effect**) |
| **SJF** | સૌથી ટૂંકું | **સરેરાશ રાહ સૌથી ઓછી** |
| **Round Robin** | દરેકને સરખો સમય (**Time quantum**) | Time-sharing માટે |
| **Priority** | મોટી પ્રાથમિકતા | **Starvation** → ઉપાય **Aging** |

### 6. Deadlock અને મેમરી
- **Deadlock** = બે process એકબીજાની વસ્તુની રાહ જુએ → બંને અટકે. **4 શરત (ચારેય સાથે હોય તો જ):** **Mutual exclusion · Hold and wait · No preemption · Circular wait**. ટાળવા: **Banker's algorithm**.
- **Paging** = સરખા ટુકડા (page) · **Segmentation** = જુદા માપના ટુકડા.
- **Virtual memory** = ડિસ્કનો ભાગ RAM તરીકે · **Page fault** = જોઈતું page RAM માં નથી · **Thrashing** = આખો સમય page ની આવ-જામાં, કામ ઠપ → **RAM વધારો**.
- **Page replacement** (RAM ભરેલી, કયું page કાઢવું?): **FIFO** = સૌથી પહેલાં આવેલું · **LRU** = સૌથી લાંબા સમયથી ન વપરાયેલું · **Optimal** = ભવિષ્યમાં સૌથી મોડું જોઈતું (ફક્ત સરખામણી માટે).
  - 3 ખાનાં, ક્રમ 1, 2, 3, 1, 4, 1: FIFO 4 આવતાં **1 કાઢે** → 5 fault · LRU **2 કાઢે** → 4 fault.
- **Belady's anomaly** = FIFO માં ખાનાં **વધારો તોય** page fault **વધે**.

### 7. Linux આદેશ અને Windows સાધનો

| Linux | કામ | Windows | કામ |
|---|---|---|---|
| `ls` / `pwd` | યાદી / હાલનું ફોલ્ડર | **Task Manager** | Ctrl + Shift + Esc; અટકેલો પ્રોગ્રામ બંધ |
| `cp` / `mv` / `rm` | નકલ / ખસેડો / કાઢો | **Device Manager** | ડ્રાઇવર |
| `chmod` / `chown` | હક / માલિક | **Safe Mode** | ઓછામાં ઓછા ડ્રાઇવરથી ચાલુ |
| `grep` / `ps` / `kill` | લખાણ શોધો / process / બંધ | **Defragment** | ફક્ત **HDD** (SSD નહીં) |

### 8. પેઢી અને લોકો
- **પેઢી:** 1 Vacuum tube → 2 **Transistor** → 3 **IC** → 4 **Microprocessor** (Intel 4004, 1971) → 5 AI.
- કમ્પ્યુટરના પિતા **ચાર્લ્સ બેબેજ** · પ્રથમ પ્રોગ્રામર **Ada Lovelace** · ENIAC 1946 · WWW **Tim Berners-Lee** (1989) · Linux **Linus Torvalds** (1991).

## ટ્રિક
- **RAM = કાચી પાટી** (બંધ થતાં ભૂંસાય) · **ROM = પાકું પુસ્તક**.
- **SRAM = Speed (cache); DRAM = Daily (મુખ્ય મેમરી).**
- **chmod:** r = 4, w = 2, x = 1 → 755 = rwx r-x r-x · 644 = rw- r-- r--.
- **Deadlock ની 4 શરત = "M-H-N-C":** એક પણ તોડો → deadlock નહીં.

## ઉદાહરણ
**ઉદાહરણ 1:** P1 = 6, P2 = 4, P3 = 2 ms, ત્રણેય સાથે આવ્યા. સરેરાશ રાહ?
- FCFS: 0, 6, 10 → 16 ÷ 3 = **5.33** · SJF (2, 4, 6): 0, 2, 6 → 8 ÷ 3 = **2.67** ms

**ઉદાહરણ 2:** `chmod 640` નો અર્થ? → માલિક rw-, જૂથ r--, બીજા --- → **બીજા કંઈ ન કરી શકે**

**ઉદાહરણ 3:** કમ્પ્યુટર ખૂબ ધીમું, RAM ભરેલી, ડિસ્કની લાઇટ સતત ચાલુ. → **Thrashing** → RAM વધારો

**ઉદાહરણ 4:** 3 GB = કેટલા MB? → 3 × 1024 = **3072 MB**
