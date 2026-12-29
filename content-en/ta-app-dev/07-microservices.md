---
title_en: Microservices
---

## What is it?
- **Monolith** = the whole app **in one big piece** — one large shop where one broken counter closes the whole shop.
- **Microservices** = dividing an app into **small, independent services** — like a mall: a clothes shop, a shoe shop; if one closes, the others run.
- Each service does **one job** (login, payment, SMS), keeps its **own database**, and talks to others by **API**.

## Rules
### 1. Monolith vs Microservices (important)

| | **Monolith** | **Microservices** |
|---|---|---|
| Deploy | The whole app together | Each service **separately** |
| Scaling | The whole app must grow | **Only the service that needs it** |
| Technology | One language | Each may differ (**Polyglot**) |
| Database | One shared | **Each has its own** (Database per service) |
| Failure | One error → everything may stop | **Fault isolation** — only one service stops |
| Starting | **Easy, quick** | Hard |
| Debug / Test | Easy | **Hard** (many services, network) |
| When | Small team, new app | Large team, heavy load |

- The middle way: **Modular Monolith** (one deploy, but clear parts inside).

### 2. Characteristics
**One job (Single responsibility)** · **independent deploy** · **Loose coupling** · **decentralised data** · **divided by Business** (the **Bounded Context** of **Domain-Driven Design**) · **automated (CI/CD, Container)**.

### 3. How do services talk?

| | **Synchronous** (waits) | **Asynchronous** (does not wait) |
|---|---|---|
| Method | REST, **gRPC** | **Message queue** — Kafka, RabbitMQ |
| Like | A phone call | A WhatsApp message |
| Benefit | Immediate answer | The message is kept even if a service is down |

### 4. Important parts and patterns

| Name | What it does |
|---|---|
| **API Gateway** | **One door** for all outside requests: login, routing, rate limit |
| **Service Discovery** | The address for "where is the payment service?" (Consul, Eureka) |
| **Load Balancer** | Shares the load |
| **Circuit Breaker** | Another service keeps failing → **stop calling** it for a while (like a fuse). States: **Closed → Open → Half-open** |
| **Saga** | A transaction spread over many services; on failure, **reverse steps (Compensation)** |
| **CQRS** | Separate models for reading and writing |
| **Event Sourcing** | Save every event; the state is built from them |
| **Sidecar / Service Mesh** | A small companion with each service — security, log (**Istio**, Linkerd) |
| **Strangler Fig** | Replacing an old monolith **slowly** |
| **Distributed tracing** | Which services one request went through (Jaeger, **OpenTelemetry**) |

### 5. Difference from SOA

| SOA | Microservices |
|---|---|
| Big services, for the whole company | Small services, for one app |
| **ESB** (a heavy bus in between) | Simple API ("**smart endpoints, dumb pipes**") |
| Data often shared | Each has its own |

## Tricks
- **"Mono = one, Micro = many small ones."**
- "**The service deploys by itself**", "**its own database**" → Microservices.
- **Circuit Breaker = the MCB at home** — it trips on a short circuit, then tests slowly.
- For a small team microservices bring **more complexity** — the option "microservices are always better" is **wrong**.

## Examples
**Example 1:** On result day, only the "See result" part has load. Benefit of Microservices? → **scale only that service**

**Example 2:** The SMS service is down; the payment service keeps calling it and hangs itself. Which pattern? → **Circuit Breaker**

**Example 3:** The order was placed and money taken, but there is no stock → money back. Which pattern? → **Saga (Compensating transaction)**

**Example 4:** So that a mobile app need not keep the addresses of 12 services? → **API Gateway**
