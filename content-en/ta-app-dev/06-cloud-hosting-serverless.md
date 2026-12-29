---
title_en: Cloud-based Application Hosting and Serverless
---

## What is it?
- **Hosting** = putting your website/app on a computer that is **on 24 hours** and opens over the internet.
- **Cloud** = **renting** a server instead of buying one; the bill is for what you use — like an **electricity meter**.
- **Serverless** = there are servers, but **you do not manage them**; give the code and it runs only when called. Like an **auto-rickshaw**: fare only while you ride; free while parked.

## Rules
### 1. Types of hosting

| Type | What it is like | Compared with housing |
|---|---|---|
| **Shared** | One server, many sites — cheap | Hostel |
| **VPS** | A virtual part of your own | Flat |
| **Dedicated** | The whole server | Bungalow |
| **Cloud** | Grows and shrinks (Elastic) | Hotel — as many rooms as needed |
| **Static / CDN** | Only HTML/CSS/JS | Notice board |

### 2. Service models — who manages what? (important)

| | **On-Prem** | **IaaS** | **PaaS** | **FaaS** | **SaaS** |
|---|---|---|---|---|---|
| Application | You | You | **You** | **You** (function) | Company |
| Data | You | You | **You** | **You** | You (what you put in) |
| Runtime, OS | You | **You** | Company | Company | Company |
| Server, Storage | You | Company | Company | Company | Company |
| Examples | Your own | **EC2, Azure VM** | **App Engine, Heroku**, Beanstalk | **AWS Lambda** | **Gmail, Office 365** |

- **Pizza:** make at home (On-prem) · rent the dough and oven (IaaS) · ready base, your topping (PaaS) · eat in a restaurant (SaaS).

### 3. Serverless and FaaS
- **FaaS (Function as a Service)** = an **Event** happens → one **function** runs → stops.
- **BaaS (Backend as a Service)** = ready login, database (Firebase, Supabase).

| | Normal server | **Serverless** |
|---|---|---|
| Managing the server | You | Company |
| Growing and shrinking (Scaling) | Must be set up | **Automatic, down to 0** |
| Bill | As long as it is on | **Only while running** (requests + milliseconds) |
| First request | Fast | **Cold start** — a little late |
| Long work | Possible | Limited (AWS Lambda: **15 minutes**) |
| Memory | Can be kept | **Stateless** — data outside (S3, DB) |

- Examples: **AWS Lambda** (2014, the first famous one), **Azure Functions**, **Google Cloud Run functions**, Cloudflare Workers.
- **Drawbacks:** Cold start, **Vendor lock-in**, hard to debug, not for long work.

### 4. Steps to put an app on the cloud
**Code (Git) → Build → Container / Package → Domain + DNS → HTTPS (TLS) → Load Balancer + Auto-scaling → Database (managed) → Monitoring + Backup**

### 5. Special terms

| Term | Meaning |
|---|---|
| **Region / Availability Zone** | An area (Mumbai) / separate data centres inside it |
| **Auto-scaling** | Servers increase and decrease with load |
| **Vertical scaling (Scale up)** | More RAM / CPU in the **same** server — has a limit |
| **Horizontal scaling (Scale out)** | **More servers** + Load balancer |
| **Elasticity** | Grows and shrinks **at once** as needed |
| **Pay-as-you-go** | Pay for what you use |
| **12-Factor App** | 12 rules for a good cloud app (config in the environment, stateless …) |
| **Cloud-native** | Container + Microservices + CI/CD + API |
| **Shared Responsibility** | Security **of** the cloud: company; your data and passwords **in** the cloud: **you** |

- **Moving to the cloud — 6 R:** Rehost (Lift & Shift), Replatform, Refactor, Repurchase, Retain, Retire.
- Government India: **MeghRaj (GI Cloud)** — in Gujarat **GSDC**.

## Tricks
- **I-P-F-S:** IaaS → PaaS → FaaS → SaaS — as you go along, **your responsibility decreases**.
- **"Serverless = there is no server" is wrong** — "there is no **worry** about the server".
- "Who installs the OS patch?" → IaaS: **you**; PaaS/SaaS: **the company**.
- Work that runs only now and then → **Serverless is cheaper**; heavy load for 24 hours → a normal server is cheaper.

## Examples
**Example 1:** When a photo is uploaded, make its small form (thumbnail). Suitable? → **FaaS (Lambda)** — event-based

**Example 2:** A team wants only to write code, not manage the OS, but the app runs all the time. → **PaaS**

**Example 3:** 100 times the traffic on result day, normal the next day. Which quality of the cloud? → **Elasticity (Auto-scaling)**

**Example 4:** A Function that must run for 20 minutes on Lambda? → **No** (limit 15 minutes) → Container / VM
