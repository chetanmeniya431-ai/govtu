---
title_en: Software Architecture and Design
---

## What is it?
- **Architecture** = the **big map** of the system: which parts, how they are joined. **Design** = the **inner detail** of each part.
- A city map (roads, areas) = Architecture (**HLD**). The plan of one house = **LLD**.
- Good design = easy to change, easy to understand, and if one part breaks the whole does not.

## Rules
### 1. HLD vs LLD

| | **HLD** (High-Level) | **LLD** (Low-Level) |
|---|---|---|
| What | module, database, server, links | class, method, algorithm, table columns |
| Who | Architect | Developer |
| When | First | Later |

### 2. Basic ideas of design
- **Abstraction** (hide detail) · **Modularity** (divide into parts) · **Information Hiding** (inner things stay inside) · **Separation of Concerns** · **Refinement** (from the top towards detail).
- **Top-down** = from big to small · **Bottom-up** = by joining ready small parts.

### 3. Cohesion and Coupling (important)
- **Cohesion (unity)** = the things inside one module serve one job → **more is better**.
- **Coupling (ties)** = how much two modules depend on each other → **less is better**.

| Cohesion — best to worst | Coupling — best to worst |
|---|---|
| 1. **Functional** (only one job) | 1. **Data** (only the needed data) |
| 2. Sequential (output of one is input of the next) | 2. Stamp (the whole record) |
| 3. Communicational (on the same data) | 3. Control (sends a flag to change behaviour) |
| 4. Procedural (order) | 4. External (outside format / device) |
| 5. Temporal (at the same time) | 5. Common (**global** data) |
| 6. Logical (of the same kind) | 6. **Content** (changes the inside of another) |
| 7. **Coincidental** (no relation) | |

### 4. Architecture Styles

| Style | What it is like | Examples |
|---|---|---|
| **Layered (N-tier)** | Layers: **Presentation → Business logic → Data** | Bank, ERP; **3-tier** |
| **Client–Server** | Client asks, server gives | Website |
| **MVC** | **Model** (data), **View** (look), **Controller** (in between) | Laravel, Django (MVT) |
| **Microservices** | Small independent services, through APIs | Netflix, Amazon |
| **Monolithic** | Everything in one big program | Small app |
| **SOA** | Services joined by an **ESB** | Large company |
| **Event-driven** | An event happens → a response | Kafka, IoT |
| **Pipe and Filter** | Data passes through filters one after another | Unix `\|`, compiler |
| **Repository** | One central data store | IDE, database-centred |
| **Peer-to-Peer** | All are equal | Blockchain, torrent |

**1-tier** = everything on one PC · **2-tier** = Client + Database · **3-tier** = Client + App server + Database (**secure and Scalable**).

### 5. 4+1 View Model (Kruchten)
**Logical** (class) · **Process** (thread) · **Development** (code module) · **Physical** (server) **+ Scenarios** (Use case).

### 6. Scalability
- **Vertical (Scale up)** = a bigger machine · **Horizontal (Scale out)** = more machines + a **Load Balancer**.

## Tricks
- **"High Cohesion, Low Coupling" (H-C, L-C)** → important.
- **Functional + Data = the best pair; Coincidental + Content = the worst pair.**
- **MVC:** "Model = the material (data), View = the look, Controller = the conductor (between both)".
- Global variable → **Common coupling**. Flag parameter → **Control coupling**.

## Examples
**Example 1:** An `initialize()` function opens a file, clears the screen and sets the clock — only because all of it happens at the start. Which cohesion? → **Temporal**

**Example 2:** Two modules use the same global variable. → **Common coupling**

**Example 3:** In a web framework, which part talks to the database? → **Model**

**Example 4:** When traffic grew, 5 servers were used instead of 1. → **Horizontal scaling (Scale out)**
