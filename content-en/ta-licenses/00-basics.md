---
title_en: "Basics: Computer Hardware and Operating System"
---

## What is it?
- **Computer** = takes information (**Input**) → works on it (**Process**) → gives the answer (**Output**). Like a kitchen: vegetables come, are cooked, and the plate is served.
- **Hardware** = the parts you can touch · **Software** = the instructions that tell it what to do.
- **OS (Operating System)** = the **manager**: which program runs when, how much memory to whom, which file where. E.g. Windows, Linux, Android.
- **An extra page:** the notice does **not** have a separate line for OS, but these terms are needed to understand "Hardware" and other pages.

## Rules
### 1. CPU — the brain of the computer

| Part | What it does |
|---|---|
| **ALU** | Calculation and comparison (Arithmetic Logic Unit) |
| **CU** | Gives orders to all (Control Unit) |
| **Register** | The **fastest, smallest** memory, inside the CPU |
| **Cache** | Between CPU and RAM; **L1** fastest → L2 → L3 |
| **Clock speed** | How many beats per second — **GHz** |

- Cycle: **Fetch → Decode → Execute** · **Multi-core** = many CPUs in one chip · 32-bit OS → at most **4 GB** RAM.

### 2. Memory (important)

| | **RAM** | **ROM** |
|---|---|---|
| If the power goes | **Erased** (Volatile) | **Stays** (Non-volatile) |
| Work | Work in progress | Firmware (BIOS) |
| Types | **SRAM** (fast, cache) · **DRAM** (cheap, main RAM, needs refresh) | PROM (written 1 time) · EPROM (erased by **UV** light) · **EEPROM / Flash** (by electricity) |

- **Order of speed:** Register > Cache > RAM > SSD > HDD > Tape. Going down: **slower, cheaper, bigger**.
- **Units:** 4 bit = **Nibble** · 8 bit = **Byte** · 1024 Byte = 1 KB → MB → GB → TB → **PB → EB → ZB → YB**.

### 3. Storage, devices, ports

| | Details |
|---|---|
| **HDD** | Rotating disk, slow, cheap |
| **SSD** | Flash chip, no moving part, fast; **NVMe** (PCIe) is the fastest |
| CD / DVD / Blu-ray | 700 MB / 4.7 GB / 25 GB |
| **Input** | Keyboard, Mouse, Scanner, **OMR** (answer sheet), **MICR** (cheque), **OCR** (recognises text), Barcode |
| **Output** | Monitor, Speaker, Plotter; printers — **Impact** (Dot-matrix), **Non-impact** (Laser, Inkjet) |
| **Ports** | USB, HDMI (picture + sound), VGA (picture only), **RJ-45** (LAN) |
| **SMPS** | AC → **DC** power · **UPS** = keeps it on for a while when power goes |

### 4. Work and types of OS
- **Work:** managing Process · Memory · File · Device · Security. **Kernel** = the heart of the OS · **Shell** = between the user and the kernel.
- **Types:** Batch · Time-sharing (Multi-tasking) · **Real-time (RTOS** — rocket, hospital) · Distributed · Network · Mobile.
- **Process** = a running program (its own memory) · **Thread** = a small task inside a process (**shares** memory).

### 5. CPU Scheduling

| Method | Who goes first | Note |
|---|---|---|
| **FCFS** | Who comes first | A long job in front → all wait (**Convoy effect**) |
| **SJF** | The shortest | **Least average waiting** |
| **Round Robin** | Equal time to each (**Time quantum**) | For Time-sharing |
| **Priority** | The higher priority | **Starvation** → remedy **Aging** |

### 6. Deadlock and memory
- **Deadlock** = two processes wait for each other's thing → both stop. **4 conditions (only if all four hold together):** **Mutual exclusion · Hold and wait · No preemption · Circular wait**. To avoid: **Banker's algorithm**.
- **Paging** = equal pieces (page) · **Segmentation** = pieces of different sizes.
- **Virtual memory** = part of the disk used as RAM · **Page fault** = the needed page is not in RAM · **Thrashing** = all the time goes in moving pages, work stops → **add RAM**.
- **Page replacement** (RAM is full, which page to remove?): **FIFO** = the one that came first · **LRU** = the one not used for the longest time · **Optimal** = the one needed latest in future (only for comparison).
  - 3 frames, order 1, 2, 3, 1, 4, 1: when 4 comes FIFO **removes 1** → 5 faults · LRU **removes 2** → 4 faults.
- **Belady's anomaly** = in FIFO, page faults **increase even if you increase** the frames.

### 7. Linux commands and Windows tools

| Linux | What it does | Windows | What it does |
|---|---|---|---|
| `ls` / `pwd` | List / present folder | **Task Manager** | Ctrl + Shift + Esc; close a stuck program |
| `cp` / `mv` / `rm` | Copy / move / remove | **Device Manager** | Drivers |
| `chmod` / `chown` | Rights / owner | **Safe Mode** | Start with the fewest drivers |
| `grep` / `ps` / `kill` | Find text / process / stop | **Defragment** | Only **HDD** (not SSD) |

### 8. Generations and people
- **Generations:** 1 Vacuum tube → 2 **Transistor** → 3 **IC** → 4 **Microprocessor** (Intel 4004, 1971) → 5 AI.
- Father of the computer **Charles Babbage** · first programmer **Ada Lovelace** · ENIAC 1946 · WWW **Tim Berners-Lee** (1989) · Linux **Linus Torvalds** (1991).

## Tricks
- **RAM = a slate** (wiped when switched off) · **ROM = a printed book**.
- **SRAM = Speed (cache); DRAM = Daily (main memory).**
- **chmod:** r = 4, w = 2, x = 1 → 755 = rwx r-x r-x · 644 = rw- r-- r--.
- **4 conditions of Deadlock = "M-H-N-C":** break any one → no deadlock.

## Examples
**Example 1:** P1 = 6, P2 = 4, P3 = 2 ms, all arrived together. Average waiting?
- FCFS: 0, 6, 10 → 16 ÷ 3 = **5.33** · SJF (2, 4, 6): 0, 2, 6 → 8 ÷ 3 = **2.67** ms

**Example 2:** Meaning of `chmod 640`? → owner rw-, group r--, others --- → **others can do nothing**

**Example 3:** The computer is very slow, RAM is full, the disk light is always on. → **Thrashing** → add RAM

**Example 4:** 3 GB = how many MB? → 3 × 1024 = **3072 MB**
