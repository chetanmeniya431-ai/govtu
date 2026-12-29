---
title_en: "Database Administration: Security, Backup and Recovery"
---

## What is it?
- **DBA (Database Administrator)** = the **watchman and doctor** of the database: who may enter, copies of data, speed, curing illness (errors).
- **Backup** = keeping a **second copy** of data elsewhere. **Recovery** = **bringing it back** from that copy.
- What if the wedding photos are only in the phone and the phone is lost? — that is the reason.

## Rules
### 1. Work of a DBA
Installation and upgrade · **Users and Privileges** · **Backup-Recovery** · **Performance** · security and audit · Storage · Replication · Patch.

### 2. Database Security

| Risk | Remedy |
|---|---|
| **SQL Injection** (`' OR '1'='1`) | **Prepared statement / Parameterized query**, input validation |
| Too many rights | **Least Privilege**, **RBAC** (Role), separate users |
| Theft (disk) | **TDE** (Transparent Data Encryption — **at rest**) |
| Listening in between | **TLS** (**in transit**) |
| Insiders | **Audit log**, **Data Masking** (Aadhaar XXXX-1234), Separation of duties |
| Weak password | Strong policy, default accounts closed |
| Directly on the internet | Private network, Firewall; do not open 3306 / 5432 outside |

```sql
CREATE USER 'report'@'10.0.0.%' IDENTIFIED BY '...';
GRANT SELECT ON hr.* TO 'report'@'10.0.0.%';  -- read only
CREATE ROLE clerk_role;  -- permission by Role
```

### 3. The 3 types of Backup (important)

| | **Full** | **Incremental** | **Differential** |
|---|---|---|---|
| What it takes | **Everything** | Since the **last backup of any kind** | Since the **last Full** |
| Time / space | Most | **Least** | Grows daily |
| Needed to Restore | Only the Full | **Full + all incrementals** | **Full + the last differential** |
| Restore speed | **Fastest** | **Slow** | Medium |

**Full on Sunday; it failed on Thursday morning (backup every night):**
- Incremental: Sun + Mon + Tue + Wed = **4** · Differential: Sun + Wed = **2**

- **Logical** (`mysqldump` — SQL text) vs **Physical** (a copy of files — faster for large data).
- **Hot** (while running) · **Warm** (reading only) · **Cold** (after stopping).

### 4. The 3-2-1 rule
**3** copies · **2** different media · **1** in another place (Off-site). Modern **3-2-1-1-0**: + **1** offline/unchangeable (Immutable — against ransomware) + **0** errors (restore tested).

### 5. RPO and RTO

| | Meaning | Example |
|---|---|---|
| **RPO** (Recovery **Point** Objective) | **How much data** may be lost | 1 hour → hourly backup |
| **RTO** (Recovery **Time** Objective) | **In how much time** it runs again | 4 hours |

### 6. Recovery techniques
- **WAL (Write-Ahead Logging)** = write the **log before** changing the data.
- **UNDO** = **turn back** what was not committed · **REDO** = **do again** what was committed.
- **Checkpoint** = "everything up to here is on disk" → recovery starts from there · **ARIES** = Analysis → Redo → Undo.
- **PITR (Point-in-Time Recovery)** = Full backup + **binlog/WAL** → back to "2:59 in the afternoon".
- **Shadow paging** = write a new page, then switch (without a log).

### 7. Replication
- **Primary–Replica (Master–Slave)**: write on the primary, read from the replica. **Synchronous** (no data loss, slow) vs **Asynchronous** (fast, a little behind).
- **Replication ≠ Backup:** a DELETE by mistake happens on the replica **at once** too!

## Tricks
- **I = since the last of any kind, D = since the last Full.** "**D** = **D**eeper every day".
- **Fast Backup → Incremental; fast Restore → Full** (then Differential).
- **RP-O = Point = data; RT-O = Time = time.**
- "A backup that has never been restored as a test = no backup".

## Examples
**Example 1:** Full on Sunday, Differential daily. It failed on Saturday (backups exist up to Friday night). What is needed? → Full + **Friday's** Differential = **2**

**Example 2:** Backup every night at 12. The disk failed at 3 in the afternoon. How much data was lost? → **15 hours** → RPO 15 hours (less if there is a binlog)

**Example 3:** Putting `' OR 1=1 --` in the Login form let someone in. Remedy? → **Prepared Statement**

**Example 4:** After a crash the log shows T1 committed, T2 not. → **T1 REDO, T2 UNDO**
