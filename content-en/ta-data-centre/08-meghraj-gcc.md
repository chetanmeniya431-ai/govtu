---
title_en: MeghRaj GI Cloud, Government Community Cloud and Data Sovereignty
---

## What is it?
- **MeghRaj = GI Cloud (Government of India Cloud)** = the government's **cloud programme**, so that each department need not build its own server room. Started by **MeitY** (then DeitY), run by **NIC**; NIC's National Cloud service began in **February 2014**.
- **GCC (Government Community Cloud)** = a private company's cloud, but a **separate part only for government customers** — a separate block for government staff in a colony.
- **Data Sovereignty** = data is under **the laws of the country where it is**. India's government data stays **in India**, so that other countries' laws do not apply.

## Rules
### 1. Aims of MeghRaj
- **Good use** of resources, not doing the same work twice · **Quick** start of e-services · standards and security · **Reuse** of apps (eGov AppStore).
- Structure: **National Cloud (NIC)** + **State Clouds (SDC)** + **chosen private companies (Empanelled CSP)**.

### 2. Process for a private company (important)

| Step | Who |
|---|---|
| 1. Application | Cloud Service Provider (AWS, Azure, Google, Jio, Yotta, ESDS, Sify…) |
| 2. Conditions checked, **Empanelment** | **MeitY** |
| 3. **Audit** | **STQC** (Standardisation Testing and Quality Certification) |
| 4. Purchase | Department → **GeM** portal |

**3 deployment models that are empanelled:**

| Model | Meaning |
|---|---|
| **Public Cloud** | Ordinary, shared |
| **Virtual Private Cloud (VPC)** | Logically separate |
| **Government Community Cloud (GCC)** | **Only government** customers, **physically/logically separate** |

- **Conditions:** data centre **in India**, data must **not go outside** India, **ISO 27001, 27017, 27018, 20000**; checks by STQC from time to time.

### 3. Services of GCC
- **Compute (VM), Storage, Database, Backup, DR, Load Balancer, WAF, Monitoring, Analytics, AI**. IaaS, PaaS, SaaS.
- **Services on NIC Cloud (MeghRaj):** DigiLocker, eOffice, eHospital, MyGov, NIC email … (many government apps).
- **MeghRaj 2.0** — the modern form (NIC); by October 2026 **2,330 departments/organisations** use it.
- **Cloud Selection Framework (MeitY, March 2026):** choose the cloud by how sensitive the data is; **NIC and State Data Centres are the first choice**, Hybrid if needed.

### 4. Three similar-looking terms (a trap)

| Term | Meaning |
|---|---|
| **Data Residency** | **Where** the data is kept (place) |
| **Data Sovereignty** | **Whose law** applies |
| **Data Localisation** | A **duty** by law — keep it only in the country |

- Examples in India: **RBI, April 2018** — payment data only in India · **CERT-In 2022** — logs in India for 180 days · DPDP Act — the government can **ban** sending data to certain countries (Negative list).
- **Why needed?** Under the **CLOUD Act (2018)** of the US, the US government can ask for data held by American companies.
- **Sovereign Cloud** = data, operations and technology all three under the country's control.

### 5. Gujarat
- **GSDC (Gujarat State Data Centre)** — the state's private cloud; looked after by **DST / GIL**; joined with GSWAN.

## Tricks
- **MeghRaj = GI Cloud = NIC + MeitY.** Audit by **STQC**, empanelment by **MeitY**.
- **GCC here = Government Community Cloud**, not "Global Capability Centre" (in Gujarat's GCC Policy it has that other meaning!).
- **Residency = Room (where), Sovereignty = State (whose law), Localisation = Law (duty).**

## Examples
**Example 1:** Who does the security check of MeghRaj's cloud providers? → **STQC**

**Example 2:** A cloud kept separate only for government departments is which NIST model? → **Community Cloud**

**Example 3:** The data is in India, but the company is foreign and there is a fear of a foreign law applying. Which issue? → **Data Sovereignty** (even though Residency is in India)

**Example 4:** RBI's order "payment data only in India" = → **Data Localisation**
