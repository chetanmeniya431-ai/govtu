---
title_en: "Storage: DAS, NAS, SAN, RAID and Storage Types"
---

## What is it?
- Three ways to keep data:
  - **DAS (Direct Attached)** = the **cupboard in your house** — directly with you (USB disk, a disk inside the server).
  - **NAS (Network Attached)** = the **society's library** — all take **files** over the network.
  - **SAN (Storage Area Network)** = a **big godown with its own private road** — the server feels the disk is inside it (**block**).
- **RAID** = many disks joined for **speed or safety** — data is not lost if one fails.

## Rules
### 1. DAS vs NAS vs SAN (important)

| | **DAS** | **NAS** | **SAN** |
|---|---|---|---|
| Connection | Direct (SATA, SAS, USB) | **LAN (Ethernet)** | **Separate network** (Fibre Channel, iSCSI) |
| What it gives | Block | **File** | **Block** |
| Protocol | SCSI, SATA, NVMe | **NFS** (Linux), **SMB/CIFS** (Windows) | **FC, iSCSI, FCoE, NVMe-oF** |
| Shared? | No | Yes, many use it | Yes, many **servers** |
| Speed | Good (for one) | Medium | **Fastest** |
| Price | **Cheap** | Medium | **Costly, complex** |
| Where | One PC / server | Office files | **Database, VM**, bank |

- Parts of a SAN: **HBA** (card in the server), **FC Switch (Fabric)**, Storage array. **LUN** = one piece of the SAN; its identity is the **WWN**. **Zoning** = who can see whom.
- **iSCSI** = SCSI over an ordinary IP network (**a cheap SAN**), port 3260.

### 2. Block vs File vs Object (named in the syllabus)

| | **Block** | **File** | **Object** |
|---|---|---|---|
| Arrangement | Equal pieces | Folder-file | **Flat — ID + Metadata** |
| Access | Direct, fast | NFS, SMB | **HTTP / REST API** |
| Where | Database, VM | Office files | Photo, video, **backup**, Data Lake |
| Cloud | **AWS EBS** | **EFS** | **S3**, Azure Blob |
| Like | Blank papers | Drawers of a cupboard | **A parcel with a number** |

### 3. RAID (asked the most)

| RAID | Method | Minimum disks | Usable | Works if how many fail |
|---|---|---|---|---|
| **0** | **Striping** (pieces) | 2 | **N** (100%) | **0** — only speed |
| **1** | **Mirroring** (copy) | 2 | N/2 (50%) | 1 (in each pair) |
| **5** | Striping + **1 Parity** | **3** | **N − 1** | **1** |
| **6** | Striping + **2 Parity** | **4** | **N − 2** | **2** |
| **10** | Mirror + Stripe | 4 | N/2 | 1 from each pair |

- **Parity** = a mark (XOR) to calculate lost data from the remaining disks. **Hot spare** = a ready disk that joins automatically.
- ⚠ **RAID ≠ Backup** — RAID does not help against deletion by mistake, fire, ransomware.

### 4. Media

| | Speed (IOPS) | Price |
|---|---|---|
| **HDD** (rotating disk) | Low | Cheap |
| **SSD** (SATA) | More | Medium |
| **NVMe SSD** (PCIe) | **Highest** | Costly |
| **Tape (LTO)** | Slow | **Cheapest** — long-term archive |

- **Storage Tiering** = often needed on SSD (**Hot**), less on HDD (**Warm**), rarely on Tape/Glacier (**Cold**).
- **Primary** (RAM, cache — used directly by the CPU, empty when power goes) → **Secondary** (HDD, SSD — permanent) → **Tertiary** (Tape, optical — archive).
- **Deduplication** (keep only one copy) · **Compression** · **Thin provisioning** (promise 1 TB, use only what is really needed) · **Snapshot** (a photo of that moment).

## Tricks
- **N-AS = "a Network of Files"; S-AN = "a separate network of Blocks".** Read NAS backwards → SAN.
- RAID: **0 = Zero safety, 1 = two same, 5 = 1 parity, 6 = 2 parity.**
- RAID 5 = (N − 1) × the smallest disk; RAID 6 = (N − 2).
- "**S3**" → **Object**. "**Database**" → **Block/SAN**. "**Shared folder**" → **NAS**.

## Examples
**Example 1:** 5 disks of 4 TB, RAID 5. Usable? → (5 − 1) × 4 = **16 TB**; RAID 6? → **12 TB**

**Example 2:** 8 disks of 2 TB in RAID 10. → 8 × 2 ÷ 2 = **8 TB**

**Example 3:** In RAID 5 disk D1 = 1011, D2 = 0110; Parity = XOR = 1101. D1 failed. Get it back? → D2 XOR P = 0110 ⊕ 1101 = **1011** ✔

**Example 4:** 50 employees share one folder. → **NAS**

**Example 5:** Fast shared disks for many VMs. → **SAN**
