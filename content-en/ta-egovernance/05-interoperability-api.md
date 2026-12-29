---
title_en: APIs, API Gateway, EDI, Interoperability and Data Exchange
---

## What is it?
- **Interoperability** = systems of different companies, written in different languages, **can work with each other** — as any bank's card works in any ATM.
- **API** = the **waiter** between two programs: ask → it brings. **API Gateway** = **one door + watchman** for all waiters.
- **EDI (Electronic Data Interchange)** = business papers (bills, orders) **from computer to computer**, in a fixed format — nobody has to type again.

## Rules
### 1. What does an API Gateway do? (important)

| Job | Meaning |
|---|---|
| **Single entry point** | All requests through one door |
| **Authentication** | Checks API key / token |
| **Rate limiting** | Not more than 100 a minute |
| **Routing** | Sends to the right service |
| **Load balancing, Caching** | Speed |
| **Transformation** | XML ↔ JSON |
| **Logging / Monitoring** | Who used how much |

- In India: **API Setu** (NeGD, **March 2020**; 6,400+ APIs) = a **market** of government APIs. Tools: Kong, WSO2, Apigee.
- API: **REST + JSON** (today), SOAP + XML (old). Types: **Open/Public**, Partner, **Internal**.

### 2. EDI

| Point | Details |
|---|---|
| Standard | **UN/EDIFACT** (world), **ANSI X12** (USA) |
| Path | **VAN** (Value Added Network), AS2, now API |
| Documents | Purchase Order, Invoice, Bill of Lading |
| India | **ICEGATE** — customs (import-export); ports — PCS; GST e-invoice |

- Benefits: speed, fewer mistakes, no paper. **EDI ≠ email** — EDI is read by a **machine**, email by a **person**.
- **Steps:** document → **change to EDI format (Translator)** → send (VAN) → change back on the other side → into the system by itself.

### 3. Levels of Interoperability (important)

| Level | Question | Example |
|---|---|---|
| **Technical** | Does it **connect**? | HTTP, TCP/IP |
| **Syntactic** | Same **format**? | XML, JSON |
| **Semantic** | Same **meaning**? | "DOB" = date of birth, dd-mm-yyyy (→ **MDDS**) |
| **Organisational** | Do the **processes** match? | Who gives approval |
| **Legal** | Does the law **allow** it? | Consent to share data |

- India's framework: **IFEG (Interoperability Framework for e-Governance), October 2015** — MeitY.

### 4. Data Exchange and Integration

| Way | Meaning |
|---|---|
| **Point-to-point** | Each pair direct — n systems → **n(n − 1) ÷ 2** connections (a tangle) |
| **Hub / ESB** | One bus in between → **n** connections |
| **API-led** | Through a gateway |
| **Event streaming** | Kafka — as soon as an event happens |
| **ETL** | To the data warehouse from time to time |

- Examples: **NSDG/SSDG** (government gateway), Estonia's **X-Road**, **Account Aggregator** (financial data, with consent), **DEPA**, **UIDAI e-KYC**, **NAPIX** (NIC's API platform).

### 5. Collaborative Digital Platforms

| Platform | For what |
|---|---|
| **MyGov** (26 July 2014) | Citizens' suggestions, contests |
| **e-Office** (NIC) | Paperless **files**; Gujarat: **eSarkar** |
| **Sandes** (NIC) | Government **chat** (like WhatsApp) |
| **GovDrive, Collab Files** | Sharing documents |
| **PM GatiShakti** | Ministries **plan** together |
| **OpenForge** (openforge.gov.in) | Sharing government **source code** |
| **PRAGATI** | PM's **project review** (2015) |

## Tricks
- Levels: **"T-S-S-O-L" — connects? format? meaning? process? law?**
- **Syntactic = grammar (format), Semantic = meaning** — the biggest trap.
- **API Gateway = door; API Setu = market.**
- EDI = **machine to machine, fixed format.**

## Examples
**Example 1:** 8 departments connect directly with each other. Connections? By ESB? → 8 × 7 ÷ 2 = **28**; **8**

**Example 2:** One system writes "M/F", another "1/2". Which level failed? → **Semantic**

**Example 3:** Export papers online in customs. Which portal? → **ICEGATE** (EDI)

**Example 4:** One app sends 10,000 requests a minute and brings the server down. Who stops it? → **API Gateway — Rate limiting**
