---
title_en: IndEA, Metadata and Data Standards (MDDS), Open API Policy, ServicePlus
---

## What is it?
- **Enterprise Architecture (EA)** = the **map** of a whole organisation's IT — a city's master plan: which road where, which water line where.
- **IndEA (India Enterprise Architecture)** = such a master plan for the government, so that all departments work as **"one government" (ONE Government)**.
- **Metadata** = **data about data** — a book's name, author, year. **MDDS (Metadata and Data Standards)** = the standard so that each department writes "date of birth" **in one way**.
- **ServicePlus** = a ready platform to **make e-services** without writing code.

## Rules
### 1. IndEA (named in the syllabus)

| Point | Details |
|---|---|
| Who | **MeitY** (a committee of STQC); standard: **October 2018** |
| Aim | **ONE Government** — the citizen sees just one government |
| Base | A method like TOGAF |
| Next | **Agile IndEA** (2019), **InDEA 2.0** (India **Digital Ecosystem** Architecture — draft, Jan 2022) |

**8 Reference Models:**

| Model | Question |
|---|---|
| **Performance** | How to measure results? |
| **Business** | Which service, which process? |
| **Application** | Which app? |
| **Data** | Which data, which standard? |
| **Technology** | Which servers, network? |
| **Integration** | How do they connect? (API) |
| **Security** | Safety |
| **Governance** | Who decides? |

- The basic 4 layers of EA: **Business → Application → Data → Technology (B-A-D-T)**.
- Benefits: the same work is not done again (**Reuse**), less cost, interoperability, simple service to citizens.

### 2. MDDS and Metadata (important)

| Type of Metadata | What | Example of a photo |
|---|---|---|
| **Descriptive** | For finding | Name, subject |
| **Structural** | Structure | Order in the album |
| **Administrative** | Care, rights | Camera, date, copyright |

- **MDDS – Demographic** (version 1.1, November 2011): two parts — **Person Identification** (name, gender, date of birth, address) and **Land Region Codification** (**codes** of state, district, taluka, village).
- For each Data element: name, definition, type, **length**, allowed values. MDDS by sector: health, education, panchayat, agriculture…
- **LGD (Local Government Directory)** — lgdirectory.gov.in: a **permanent code for each village, panchayat, ward** (Ministry of Panchayati Raj).
- Portal: **egovstandards.gov.in**. World standard: **ISO/IEC 11179** (metadata registry). The base of **Semantic interoperability**.

| Before (without a standard) | After MDDS |
|---|---|
| `01/02/2000`, `1-Feb-00`, `2000.2.1` | One way: `DD/MM/YYYY` |
| "M", "Male", "1" | A fixed code |

### 3. Open API Policy (2015)

| Point | Details |
|---|---|
| Name | **Policy on Open Application Programming Interfaces (APIs) for Government of India** |
| When | **July 2015**, DeitY (now MeitY) |
| It says | Government systems should **open** their data and work **through APIs**, so that other departments/citizens can use them |
| Applies to | All central government bodies; states may adopt it |
| Carried out by | **API Setu** (March 2020) |

- Aim: systems are **interoperable**, data is available **fast** and **safely**, same standards, with documents.
- **Sister policies:** Open **Standards** (2010) · Open **Source** Software (2015) · Open **API** (2015) · Collaborative Application Development — opening source code (2015).

### 4. ServicePlus (a glance)

| Point | Details |
|---|---|
| Made by | **NIC** |
| What | **Metadata-based e-Service Delivery Framework** — **Low-code** |
| Portal | serviceonline.gov.in |
| How | The department itself **draws the form → sets the workflow → certificate template** → service is ready (in days) |
| Linked with | Aadhaar, DigiLocker, eSign, payment, SMS |
| Types of service | **Regulatory** (licence), **Statutory** (birth-death), **Developmental** (scheme), **Consumer utility** (bill) |

- One platform, many states (**Multi-tenant**). Watches the time limits of the right to service law.

## Tricks
- **IndEA = map, MDDS = dictionary, Open API = door, ServicePlus = factory.**
- The 8 of IndEA: **"P-B-A-D-T + I-S-G"**.
- **Metadata = the card of a book, not the book.**
- Years: **Open Standards 2010, MDDS 2011, NDSAP 2012, Open API 2015, IndEA 2018, API Setu 2020.**

## Examples
**Example 1:** Size, date, GPS of the photo `IMG1.jpg` = ? → **Metadata**

**Example 2:** A taluka office must make a new online application in 7 days, with no developer. → **ServicePlus** (low-code)

**Example 3:** The main aim of IndEA? → **ONE Government**

**Example 4:** The same village is spelt differently in two departments → data does not match. Remedy? → **LGD code / MDDS**
