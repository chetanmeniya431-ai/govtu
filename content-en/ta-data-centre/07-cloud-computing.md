---
title_en: "Cloud Computing: Service and Deployment Models"
---

## What is it?
- **Cloud Computing** = servers, storage, software **rented over the internet** — like **electricity**: no power plant at home, press the switch, pay by the meter.
- **Definition by NIST (SP 800-145):** **5 characteristics + 3 service models + 4 deployment models**.

## Rules
### 1. 5 characteristics (NIST)

| Characteristic | Meaning |
|---|---|
| **On-demand self-service** | By yourself, at once, without asking anyone |
| **Broad network access** | Over the internet, from any device |
| **Resource pooling** | Shared resources (**Multi-tenancy**) |
| **Rapid elasticity** | **Grows and shrinks at once** as needed |
| **Measured service** | **Measured and billed** for what you use |

- **Scalability** = can be increased (long term) · **Elasticity** = grows and shrinks **automatically, at once**.
- **Scale up (Vertical)** = make one server **bigger** · **Scale out (Horizontal)** = add **more servers**.

### 2. The 3 service models (very important)

| | **IaaS** | **PaaS** | **SaaS** |
|---|---|---|---|
| Full name | Infrastructure as a Service | Platform as a Service | Software as a Service |
| What you get | Server, disk, network | A **ready platform** for code | **Ready software** |
| You manage | OS, runtime, app, data | **Only app and data** | Only use |
| Who uses it | System admin | **Developer** | **Ordinary people** |
| Examples | **EC2, Azure VM**, GCE | **App Engine, Heroku, Azure App Service** | **Gmail, Microsoft 365, Zoom** |
| House | Empty plot + bricks | Flat without furniture | Hotel room |

- Others: **FaaS** (Lambda), **DBaaS** (RDS), **DaaS** (Desktop), **BaaS, DRaaS** · all = **XaaS**.

### 3. Deployment models

| | For whom | Benefit | Examples |
|---|---|---|---|
| **Public** | Everyone | Cheap, unlimited | AWS, Azure, GCP |
| **Private** | **Only one** organisation | Control, security | GSDC, OpenStack |
| **Community** | Organisations with the same needs | Shared cost | **Government Community Cloud (MeghRaj)** |
| **Hybrid** | **Public + Private** joined | Secret data inside, extra load outside (**Cloud bursting**) | |

- **Multi-cloud** = **two or more public** clouds (AWS + Azure) — to avoid **vendor lock-in**. Not among NIST's 4, but it is in the syllabus.
- **Hybrid ≠ Multi-cloud:** Hybrid = **different types** (Private + Public); Multi = **different companies**.

### 4. Benefits and challenges

| Benefits | Challenges |
|---|---|
| **No CapEx → OpEx** (no big cost at first) | Depends on the internet |
| Quick start | **Data security, privacy** |
| Elasticity | **Vendor lock-in** |
| Backup, DR are easy | **The bill grows** → **FinOps** |
| Anywhere in the world | **Data sovereignty** (data in which country?) |
| Automatic updates | Downtime |

- **Shared Responsibility:** company = security **of** the cloud (building, hardware); you = security **in** the cloud (data, login, settings).
- **CSA (Cloud Security Alliance), CASB** (sits in between and enforces policy), **CSPM** (finds wrong settings). ISO **27017** (cloud security), **27018** (personal data in the cloud).

## Tricks
- **I-P-S = "bricks, flat, hotel".** Higher up → less work, less control.
- **5-3-4** = characteristics-service-deployment.
- "**All ready, in the browser**" → SaaS; "**only code**" → PaaS; "**you choose the OS**" → IaaS.
- **CapEx = Capital (big, once), OpEx = Operating (monthly).**

## Examples
**Example 1:** Which model is Google Docs? → **SaaS**

**Example 2:** A developer only puts PHP code; the company looks after server and OS. → **PaaS**

**Example 3:** Aadhaar data in one's own cloud, the public website on AWS, both joined. → **Hybrid**

**Example 4:** VM ₹6/hour, 8 hours × 22 days. Bill? Saving against 24×7 (30 days)? → 6 × 176 = **₹1,056** against 6 × 720 = ₹4,320 → **₹3,264 saved**
