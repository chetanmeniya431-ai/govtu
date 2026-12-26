---
title_gu: ડેટાબેઝ એડમિનિસ્ટ્રેશન — સુરક્ષા, Backup, Recovery
title_en: "Database Administration: Security, Backup and Recovery"
section: ta-database
order: 13
marks_weight: 4
---

## આ શું છે?
- **DBA (Database Administrator)** = ડેટાબેઝનો **ચોકીદાર અને ડૉક્ટર**: કોણ અંદર આવે, ડેટાની નકલ, ઝડપ, બીમારી (ભૂલ) સુધારવી.
- **Backup (બૅકઅપ)** = ડેટાની **બીજી નકલ** બીજે મૂકવી. **Recovery (રિકવરી)** = તે નકલથી **પાછું લાવવું**.
- લગ્નના ફોટા ફક્ત ફોનમાં હોય અને ફોન ખોવાય તો? — એ જ કારણ.

## નિયમ
### 1. DBA નાં કામ
સ્થાપના અને upgrade · **User અને છૂટ (Privileges)** · **Backup-Recovery** · **Performance** · સુરક્ષા અને audit · Storage · Replication · Patch.

### 2. Database Security

| જોખમ | ઉપાય |
|---|---|
| **SQL Injection** (`' OR '1'='1`) | **Prepared statement / Parameterized query**, input validation |
| વધારે અધિકાર | **Least Privilege**, **RBAC** (Role), અલગ user |
| ચોરી (ડિસ્ક) | **TDE** (Transparent Data Encryption — **at rest**) |
| વચ્ચે સાંભળવું | **TLS** (**in transit**) |
| અંદરના માણસ | **Audit log**, **Data Masking** (આધાર XXXX-1234), Separation of duties |
| નબળો પાસવર્ડ | મજબૂત નીતિ, default ખાતાં બંધ |
| સીધો ઇન્ટરનેટ | Private network, Firewall; 3306 / 5432 બહાર ન ખોલો |

```sql
CREATE USER 'report'@'10.0.0.%' IDENTIFIED BY '...';
GRANT SELECT ON hr.* TO 'report'@'10.0.0.%';  -- ફક્ત વાંચવું
CREATE ROLE clerk_role;  -- Role થી છૂટ
```

### 3. Backup ના 3 પ્રકાર (અગત્યનું)

| | **Full** | **Incremental** | **Differential** |
|---|---|---|---|
| શું લે | **બધું** | **છેલ્લા કોઈ પણ backup** પછીનું | **છેલ્લા Full** પછીનું |
| સમય / જગ્યા | સૌથી વધુ | **સૌથી ઓછી** | રોજ વધતી |
| Restore માટે જોઈએ | ફક્ત Full | **Full + બધાં incremental** | **Full + છેલ્લું differential** |
| Restore ઝડપ | **સૌથી ઝડપી** | **ધીમું** | મધ્યમ |

**રવિવારે Full; ગુરુવારે સવારે બગડ્યું (રોજ રાત્રે backup):**
- Incremental: રવિ + સોમ + મંગળ + બુધ = **4** · Differential: રવિ + બુધ = **2**

- **Logical** (`mysqldump` — SQL લખાણ) vs **Physical** (ફાઇલની નકલ — મોટા ડેટા માટે ઝડપી).
- **Hot** (ચાલુ હોય ત્યારે) · **Warm** (ફક્ત વાંચવું) · **Cold** (બંધ કરીને).

### 4. 3-2-1 નિયમ
**3** નકલ · **2** જુદા માધ્યમ · **1** બીજી જગ્યાએ (Off-site). આધુનિક **3-2-1-1-0**: + **1** offline/બદલી ન શકાય એવી (Immutable — ransomware સામે) + **0** ભૂલ (restore ચકાસેલું).

### 5. RPO અને RTO

| | અર્થ | ઉદાહરણ |
|---|---|---|
| **RPO** (Recovery **Point** Objective) | **કેટલો ડેટા** ગુમાવવો ચાલે | 1 કલાક → કલાકે backup |
| **RTO** (Recovery **Time** Objective) | **કેટલા સમયમાં** ચાલુ | 4 કલાક |

### 6. Recovery ની ટેકનિક
- **WAL (Write-Ahead Logging)** = ડેટા બદલતા **પહેલાં log** લખો.
- **UNDO** = commit ન થયેલું **પાછું ફેરવો** · **REDO** = commit થયેલું **ફરી કરો**.
- **Checkpoint** = "અહીં સુધી બધું ડિસ્ક પર છે" → recovery ત્યાંથી શરૂ · **ARIES** = Analysis → Redo → Undo.
- **PITR (Point-in-Time Recovery)** = Full backup + **binlog/WAL** → "બપોરે 2:59" સુધી પાછા.
- **Shadow paging** = નવું પાનું લખી પછી બદલવું (log વગર).

### 7. Replication
- **Primary–Replica (Master–Slave)**: લખવું primary પર, વાંચવું replica પર. **Synchronous** (ડેટા ન જાય, ધીમું) vs **Asynchronous** (ઝડપી, થોડું પાછળ).
- **Replication ≠ Backup:** ભૂલથી DELETE થાય તો replica પર પણ **તરત** થાય!

## ટ્રિક
- **I = છેલ્લા ગમે તે પછી, D = છેલ્લા Full પછી.** "**D** = **D**eep ભેગું થતું જાય".
- **Backup ઝડપી → Incremental; Restore ઝડપી → Full** (પછી Differential).
- **RP-O = Point = ડેટા; RT-O = Time = સમય.**
- "Restore કરી જોયું ન હોય તેવું backup = backup નથી".

## ઉદાહરણ
**ઉદાહરણ 1:** રવિવારે Full, રોજ Differential. શનિવારે બગડ્યું (શુક્રવાર રાત સુધીનું છે). શું જોઈએ? → Full + **શુક્રવારનું** Differential = **2**

**ઉદાહરણ 2:** backup રોજ રાત્રે 12. બપોરે 3 વાગે ડિસ્ક ગઈ. ડેટા કેટલો ગયો? → **15 કલાક** → RPO 15 કલાક (binlog હોય તો ઓછું)

**ઉદાહરણ 3:** Login ફોર્મમાં `' OR 1=1 --` નાખતાં અંદર ગયા. ઉપાય? → **Prepared Statement**

**ઉદાહરણ 4:** ક્રેશ પછી log માં T1 commit, T2 commit વગર. → **T1 REDO, T2 UNDO**
