---
title_gu: સ્ટોરેજ — DAS, NAS, SAN, RAID, Object
title_en: "Storage: DAS, NAS, SAN, RAID and Storage Types"
section: ta-data-centre
order: 2
marks_weight: 5
---

## આ શું છે?
- ડેટા રાખવાની ત્રણ રીત:
  - **DAS (Direct Attached)** = **તમારા ઘરનું કબાટ** — સીધું તમારી સાથે (USB ડિસ્ક, સર્વરની અંદરની ડિસ્ક).
  - **NAS (Network Attached)** = **સોસાયટીની લાઇબ્રેરી** — બધા નેટવર્કથી **ફાઇલ** લે.
  - **SAN (Storage Area Network)** = **અલગ ખાનગી રસ્તાવાળું મોટું ગોડાઉન** — સર્વરને લાગે કે ડિસ્ક અંદર જ છે (**block**).
- **RAID** = ઘણી ડિસ્ક ભેગી કરી **ઝડપ કે સુરક્ષા** — એક બગડે તો ડેટા ન જાય.

## નિયમ
### 1. DAS vs NAS vs SAN (અગત્યનું)

| | **DAS** | **NAS** | **SAN** |
|---|---|---|---|
| જોડાણ | સીધું (SATA, SAS, USB) | **LAN (Ethernet)** | **અલગ નેટવર્ક** (Fibre Channel, iSCSI) |
| શું આપે | Block | **File** | **Block** |
| Protocol | SCSI, SATA, NVMe | **NFS** (Linux), **SMB/CIFS** (Windows) | **FC, iSCSI, FCoE, NVMe-oF** |
| વહેંચાય? | ના | હા, ઘણા વાપરે | હા, ઘણાં **સર્વર** |
| ઝડપ | સારી (એક માટે) | મધ્યમ | **સૌથી ઝડપી** |
| ભાવ | **સસ્તું** | મધ્યમ | **મોંઘું, જટિલ** |
| ક્યાં | એક PC / સર્વર | ઓફિસની ફાઇલ | **Database, VM**, બેંક |

- SAN ના ભાગ: **HBA** (સર્વરમાં card), **FC Switch (Fabric)**, Storage array. **LUN** = SAN નો એક ટુકડો; ઓળખ **WWN**. **Zoning** = કોણ કોને જુએ.
- **iSCSI** = SCSI ને સામાન્ય IP નેટવર્ક પર (**સસ્તું SAN**), port 3260.

### 2. Block vs File vs Object (સિલેબસમાં નામથી)

| | **Block** | **File** | **Object** |
|---|---|---|---|
| ગોઠવણી | સરખા ટુકડા | ફોલ્ડર-ફાઇલ | **સપાટ — ID + Metadata** |
| પહોંચ | સીધી, ઝડપી | NFS, SMB | **HTTP / REST API** |
| ક્યાં | Database, VM | ઓફિસની ફાઇલ | ફોટો, video, **backup**, Data Lake |
| ક્લાઉડ | **AWS EBS** | **EFS** | **S3**, Azure Blob |
| સરખામણી | કોરા કાગળ | કબાટનાં ખાનાં | **પાર્સલ નંબર સાથે** |

### 3. RAID (સૌથી વધુ પૂછાય)

| RAID | રીત | ઓછામાં ઓછી ડિસ્ક | વાપરવા મળે | કેટલી બગડે તો ચાલે |
|---|---|---|---|---|
| **0** | **Striping** (ટુકડા) | 2 | **N** (100%) | **0** — ફક્ત ઝડપ |
| **1** | **Mirroring** (નકલ) | 2 | N/2 (50%) | 1 (દરેક જોડીમાં) |
| **5** | Striping + **1 Parity** | **3** | **N − 1** | **1** |
| **6** | Striping + **2 Parity** | **4** | **N − 2** | **2** |
| **10** | Mirror + Stripe | 4 | N/2 | દરેક જોડીમાંથી 1 |

- **Parity** = બાકીની ડિસ્ક પરથી ખોવાયેલો ડેટા ગણી કાઢવાની નિશાની (XOR). **Hot spare** = તૈયાર ડિસ્ક, આપમેળે લાગે.
- ⚠ **RAID ≠ Backup** — ભૂલથી ડિલીટ, આગ, ransomware સામે RAID કામ ન આવે.

### 4. માધ્યમ (Media)

| | ઝડપ (IOPS) | ભાવ |
|---|---|---|
| **HDD** (ફરતી ડિસ્ક) | ઓછી | સસ્તું |
| **SSD** (SATA) | વધુ | મધ્યમ |
| **NVMe SSD** (PCIe) | **સૌથી વધુ** | મોંઘું |
| **Tape (LTO)** | ધીમું | **સૌથી સસ્તું** — લાંબા ગાળાનું archive |

- **Storage Tiering** = વારંવાર જોઈતું SSD પર (**Hot**), ઓછું HDD (**Warm**), ભાગ્યે Tape/Glacier (**Cold**).
- **Primary** (RAM, cache — CPU સીધું વાપરે, વીજળી જાય તો ખાલી) → **Secondary** (HDD, SSD — કાયમી) → **Tertiary** (Tape, optical — archive).
- **Deduplication** (એક જ નકલ રાખો) · **Compression** · **Thin provisioning** (વચન 1 TB, ખરેખર વપરાય એટલું જ) · **Snapshot** (તે ક્ષણનો ફોટો).

## ટ્રિક
- **N-AS = "File ની Network"; S-AN = "Block નું અલગ નેટવર્ક".** NAS ઊંધું વાંચો → SAN.
- RAID: **0 = Zero સુરક્ષા, 1 = બે સરખી, 5 = 1 parity, 6 = 2 parity.**
- RAID 5 = (N − 1) × નાની ડિસ્ક; RAID 6 = (N − 2).
- "**S3**" → **Object**. "**ડેટાબેઝ**" → **Block/SAN**. "**શેર ફોલ્ડર**" → **NAS**.

## ઉદાહરણ
**ઉદાહરણ 1:** 4 TB ની 5 ડિસ્ક, RAID 5. વાપરવા મળે? → (5 − 1) × 4 = **16 TB**; RAID 6? → **12 TB**

**ઉદાહરણ 2:** 2 TB ની 8 ડિસ્ક RAID 10. → 8 × 2 ÷ 2 = **8 TB**

**ઉદાહરણ 3:** RAID 5 માં ડિસ્ક D1 = 1011, D2 = 0110; Parity = XOR = 1101. D1 બગડી. પાછું? → D2 XOR P = 0110 ⊕ 1101 = **1011** ✔

**ઉદાહરણ 4:** 50 કર્મચારીએ એક ફોલ્ડર વહેંચવું. → **NAS**

**ઉદાહરણ 5:** ઘણા VM ને ઝડપી shared ડિસ્ક. → **SAN**
