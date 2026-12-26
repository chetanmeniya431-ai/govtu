---
title_gu: બૅકઅપ અને ડેટા લાઇફસાઇકલ મેનેજમેન્ટ
title_en: Data Backup, Recovery and Lifecycle Management
section: ta-data-centre
order: 3
marks_weight: 4
---

## આ શું છે?
- **Backup (બૅકઅપ)** = ડેટાની **બીજી નકલ** — ઝેરોક્ષ ઘરે અને અસલ બેંકના લૉકરમાં.
- **Data Lifecycle Management (DLM)** = ડેટાની **જિંદગી**: જન્મ → વપરાશ → જૂનો થાય → આર્કાઇવ → નાશ. દરેક તબક્કે ક્યાં અને કેવી રીતે રાખવો.
- **Archive ≠ Backup:** Backup = **ખોવાય ત્યારે પાછું લાવવા**; Archive = **લાંબા ગાળા માટે** જૂનો ડેટા સસ્તી જગ્યાએ (કાયદા માટે).

## નિયમ
### 1. Data Lifecycle ના 6 તબક્કા

| # | તબક્કો | ધ્યાન |
|---|---|---|
| 1 | **Create / Collect** | વર્ગ આપો (જાહેર, ગુપ્ત) |
| 2 | **Store** | એન્ક્રિપ્શન, RAID |
| 3 | **Use** | કોણ જોઈ શકે |
| 4 | **Share** | સુરક્ષિત રીતે |
| 5 | **Archive** | સસ્તી, ધીમી જગ્યા (Tape, Glacier) |
| 6 | **Destroy** | ભૂંસો — NIST 800-88 |

- **Retention policy** = કેટલાં વર્ષ રાખવું (CERT-In: log **180 દિવસ**; હિસાબ 7–8 વર્ષ) · **Data classification:** Public → Internal → Confidential → Secret.
- **ILM** (Information Lifecycle Management) = ડેટાનું **મૂલ્ય** ઘટે તેમ સસ્તી જગ્યાએ ખસેડો.

### 2. Backup ના પ્રકાર

| | શું લે | Backup ઝડપ | Restore ઝડપ | જગ્યા |
|---|---|---|---|---|
| **Full** | બધું | ધીમું | **સૌથી ઝડપી** (1 set) | સૌથી વધુ |
| **Incremental** | **છેલ્લા કોઈ પણ** backup પછીનું | **સૌથી ઝડપી** | **ધીમું** (Full + બધા) | **ઓછી** |
| **Differential** | **છેલ્લા Full** પછીનું | મધ્યમ | મધ્યમ (Full + 1) | વધતી |
| **Synthetic Full** | જૂના Full + incremental જોડી નવો Full | | | |
| **Mirror** | ચોક્કસ નકલ; ડિલીટ પણ નકલ થાય | | | |
| **CDP** (Continuous) | દરેક ફેરફાર તરત | | | RPO ≈ 0 |

### 3. 3-2-1-1-0 નિયમ
**3** નકલ · **2** જુદા માધ્યમ (ડિસ્ક + ટેપ/cloud) · **1** બીજી જગ્યાએ (Off-site) · **1** **Immutable / Air-gapped** (ransomware બદલી ન શકે) · **0** ભૂલ (restore ચકાસેલું).

### 4. ક્યાં રાખવું?

| | ફાયદો | ખામી |
|---|---|---|
| **On-site** | ઝડપી restore | આગ/પૂરમાં બંને જાય |
| **Off-site** | આપત્તિમાં બચે | ધીમું |
| **Cloud (BaaS)** | ગમે ત્યાંથી, વધ-ઘટ | ઇન્ટરનેટ, ગોપનીયતા |
| **Tape** | સસ્તું, **ઑફલાઇન** | ધીમું |

### 5. Rotation — જૂની ટેપ ફરી વાપરવી
- **GFS (Grandfather–Father–Son):** **દીકરો = રોજ, પિતા = અઠવાડિયે, દાદા = મહિને**.
- **FIFO**, **Tower of Hanoi**.

### 6. શબ્દો
- **Backup window** = backup માટે મળતો સમય (રાત્રે 1–5) · **Snapshot** = તે ક્ષણની ઝડપી નકલ (**ત્યાં જ** રહે → backup નહીં) · **Replication** = સતત નકલ (ડિલીટ પણ નકલ થાય) · **Bare-metal restore** = OS સાથે આખું મશીન · **Restore drill** = દર 3–6 મહિને ખરેખર પાછું લાવીને ચકાસો.
- **WORM (Write Once, Read Many)** = એક વાર લખો; પછી **ન બદલાય, ન ભૂંસાય** (CD-R, Object Lock).

## ટ્રિક
- **Archive = "જૂનું, ભાગ્યે જોઈએ"; Backup = "હાલનું, ખોવાય તો".**
- **I = ગઈકાલ પછીનું, D = રવિવાર (Full) પછીનું.**
- **ransomware સામે કયું શ્રેષ્ઠ? → Offline / Immutable backup.**
- GFS: દીકરો રોજ મળે, દાદા મહિને.

## ઉદાહરણ
**ઉદાહરણ 1:** Full = 500 GB, રોજ 20 GB નવું. રવિવારે Full, સોમ–શનિ. અઠવાડિયાની જગ્યા?
- Incremental: 500 + 6 × 20 = **620 GB** · Differential: 500 + (20 + 40 + 60 + 80 + 100 + 120) = 500 + 420 = **920 GB**

**ઉદાહરણ 2:** ઑફિસમાં આગ; backup એ જ રૂમમાં હતું. કયો નિયમ તૂટ્યો? → 3-2-**1** (Off-site)

**ઉદાહરણ 3:** 10 વર્ષ જૂના કેસના દસ્તાવેજ, વર્ષે એકાદ વાર જોઈએ. → **Archive** (Cold storage)

**ઉદાહરણ 4:** Replica હોવા છતાં backup કેમ? → ભૂલ/હુમલાનું **ડિલીટ પણ replica માં** થાય
