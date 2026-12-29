---
title_en: "Data Centre Security: IAM, Encryption, Zero Trust, Logging, Audit"
---

## What is it?
- **Data Centre Security** = all of the government's data is in one building, so **layers like an onion**: outer gate → building → server room → rack → server → data.
- **Monitoring** = watching all the time · **Logging** = **recording everything** (a register) · **Auditing** = **checking** the records and rules (checking accounts).

## Rules
### 1. Layers of security

| Layer | Tools |
|---|---|
| **1. Perimeter** | Fence, guard, CCTV, bollard |
| **2. Building** | ID card, visitors' register |
| **3. Server room** | **Biometric + card, Mantrap** (two doors, only one opens at a time → stops tailgating) |
| **4. Rack** | Lock, camera |
| **5. System** | Hardening, patch, EDR |
| **6. Data** | Encryption, backup |

- **Environment:** temperature 18–27°C, humidity, water-leak sensor, smoke (**VESDA**), gas fire suppression.

### 2. IAM in a data centre
- **RBAC + Least Privilege + MFA**; for admins **PAM** (vault, session recording, Just-in-Time) · **no** shared `admin` account · change the keys of a **Service account** regularly · **Break-glass account** = for emergencies, sealed · close the rights of a leaving employee at once.

### 3. Encryption

| Where | What |
|---|---|
| **At rest** (disk) | **AES-256**, **TDE** (database), SED (a disk that encrypts itself) |
| **In transit** | **TLS 1.3**, IPsec, SSH, MACsec |
| **In use** | Confidential computing (TEE) |
| **Keys (Key management)** | In an **HSM / KMS**, **apart** from the data; change regularly (rotation) |
| **Destruction** | **Crypto-shredding** = erase the key → data is useless; degauss, shred |

### 4. Network Security
- **Segmentation:** VLAN, **DMZ**, Management network **separate** · Firewall: outside **North–South** (coming and going), inside **East–West** (server to server) — **Micro-segmentation** · IDS/IPS, **WAF**, DDoS scrubbing · Jump server.

### 5. Zero Trust Architecture (a glance)
- Being inside the network ≠ trust. Every request: **identity + device + context** → **Policy Engine** → allow/refuse. Each server is its own "fort".

### 6. Monitoring — NOC vs SOC

| | **NOC** | **SOC** |
|---|---|---|
| Full name | Network Operations Centre | Security Operations Centre |
| Question | "Is it **running**?" | "Is it **safe**?" |
| Watches | Uptime, CPU, bandwidth | Attacks, malware |
| Tools | Zabbix, Nagios, Prometheus | **SIEM**, SOAR |

- **DCIM** = power, cooling. **SNMP** (161/162) = condition of devices.

### 7. Logging
- **What to record?** logins (successful **and** failed), change of rights, change of files, work of admins, firewall deny.
- **5 W** in every log: **Who**, **What**, **When**, **Where** (from — IP), **Outcome**.
- Seriousness levels **0–7** of **Syslog** (port **514**): 0 Emergency, 1 Alert, 2 Critical, 3 Error, 4 Warning, 5 Notice, 6 Informational, 7 Debug — **0 is the most serious**.
- **NTP** (123) keeps **all clocks the same** (CERT-In: NTP of NIC/NPL) — otherwise the order of events cannot be found.
- In a **central** place, that cannot be changed (**WORM / Immutable**), **180 days** in India (**Log retention**, CERT-In). **No** passwords or Aadhaar numbers **in logs**.

### 8. Auditing

| Type | Who |
|---|---|
| **Internal (1st party)** | Oneself |
| **2nd party** | Customer |
| **External (3rd party)** | An independent body |

- **Steps:** Planning → Fieldwork (evidence) → Findings (**Non-conformity**) → Report → **Corrective action** → Follow-up.
- **Standards:** **ISO 27001**, ISO 22301, TIA-942, Uptime Tier, PCI DSS, **SOC 2** — **Type I** (is the design right on one day?) vs **Type II** (did it really work for **6–12 months**?).
- ⚠ **SOC 2** (audit report, System and Organization Controls) ≠ **SOC** (control room).
- **Log = evidence, Audit = checking.** Audit trail = the chain of a job from beginning to end.

## Tricks
- **NOC = is it running?, SOC = is it safe?**
- Syslog: **0 = fire, 7 = chatter (debug)**.
- **North–South = outside-inside, East–West = server to server.**
- **Type I = a photo, Type II = a video.**

## Examples
**Example 1:** Syslog levels 3 and 5. Which is more serious? → **3 (Error)** — the smaller number

**Example 2:** 10:05 in the firewall log and 10:12 in the server log for the same event. Reason? → clocks differ → **NTP**

**Example 3:** An admin erased logs to hide a wrong act. To stop it? → **Central, Immutable (WORM) logs** + Separation of Duties

**Example 4:** Two people entered on one person's card. Which device stops it? → **Mantrap**
