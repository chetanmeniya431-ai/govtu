---
title_en: High Availability, Fault Tolerance, BCP and DR (RPO, RTO)
---

## What is it?
- **High Availability (HA)** = the service is **almost always on** — two doctors in a hospital; if one is on leave the other comes (a few seconds).
- **Fault Tolerance (FT)** = even on a fault it **does not stop for a moment** — two engines of an aeroplane run together.
- **BCP (Business Continuity Planning)** = how the **whole work** goes on in a disaster. **DR (Disaster Recovery)** = the part of it that **starts the IT systems again**.

## Rules
### 1. HA vs FT vs DR

| | **High Availability** | **Fault Tolerance** | **Disaster Recovery** |
|---|---|---|---|
| Does it stop? | **A few seconds/minutes** | **Zero** | Hours–days |
| How | **Failover** (another server) | **Two running** together | A site **in another city** |
| Cost | Medium | **Highest** | Medium–high |
| Which fault | One server | One part | **Flood, earthquake, fire** |

- **Active–Active** = both servers work (load is shared) · **Active–Passive** = one works, the other is ready · **Heartbeat** = the message "I am alive" · **Failover** = moving to the other, **Failback** = coming back · **SPOF (Single Point of Failure)** = one part whose failure stops everything → remove it.
- **Split-brain** = the link between them breaks and **both** think they are the head → data is spoiled. Remedy: **Quorum** = only the side with **more than half** the servers runs (2 of 3) — so keep an **odd** number of servers.
- **Synchronous replication** = says "done" only **after** writing at both sites (RPO ≈ 0; near sites) · **Asynchronous** = here first, there later (far sites; a little data may be lost).

### 2. The "nines" of Availability

| % | Down per year |
|---|---|
| 99% (two nines) | 3.65 days |
| **99.9%** | **8.76 hours** |
| **99.99%** | **52.6 minutes** |
| **99.999%** (five nines) | **5.26 minutes** |

- **Availability = MTBF ÷ (MTBF + MTTR)**.
- **MTTF** = how long a thing that **cannot be repaired** (disk, bulb) lives · **SLA** = the company's written promise (e.g. 99.9%); if not kept, a penalty / credit.
- **Series** — both are needed: multiply: 0.99 × 0.99 = **98.01%** · **Parallel** — one is enough: 1 − (0.01 × 0.01) = **99.99%**.

### 3. RPO and RTO (very important)

| | **RPO** — Recovery **Point** | **RTO** — Recovery **Time** |
|---|---|---|
| Question | **How much data** may be lost? | **In how much time** will it run? |
| Direction | Time **before** the disaster | Time **after** the disaster |
| Decides | How often to back up | How ready the DR site is |

- **MTD (Maximum Tolerable Downtime)** = if down longer than this the organisation breaks → **RTO < MTD** · **WRT** = time to check the data.

<svg viewBox="0 0 320 95" width="320" height="95" role="img" aria-label="RPO before the disaster, RTO after it">
  <line x1="10" y1="45" x2="310" y2="45" stroke="currentColor" stroke-width="2"/>
  <g stroke="#059669" stroke-width="2"><line x1="50" y1="37" x2="50" y2="53"/><line x1="270" y1="37" x2="270" y2="53"/></g><line x1="150" y1="30" x2="150" y2="60" stroke="#dc2626" stroke-width="3"/>
  <g stroke="#059669" fill="none"><path d="M54 72 H146"/><path d="M154 72 H266"/></g>
  <g font-size="11" fill="currentColor" text-anchor="middle"><text x="50" y="30">Last backup</text><text x="150" y="20">Disaster</text><text x="270" y="30">Service on</text><text x="100" y="88">RPO (data lost)</text><text x="212" y="88">RTO (time taken)</text></g>
</svg>

### 4. Types of DR Site (important)

| | **Hot site** | **Warm site** | **Cold site** |
|---|---|---|---|
| What is ready | **Everything + fresh data** | Equipment, data a little old | **Only space, power** |
| To start | **Minutes** | Hours | **Days–weeks** |
| Cost | **Highest** | Medium | **Low** |

- The DR site is in a different **Seismic zone**, far from the main place. **Mirrored site** = always identical. **Near DR** = close by, no data lost (Zero data loss). Cloud: **DRaaS**, Pilot light.

### 5. Steps of BCP
**1. Start → 2. BIA (Business Impact Analysis — which work matters most?) → 3. Risk Assessment → 4. Strategy → 5. Write the plan → 6. Training + testing → 7. Keep improving**
- **Testing:** Checklist → **Tabletop** (discussion) → Simulation → Parallel → **Full interruption** (most real, risky).
- Standard: **ISO 22301** (BCM). **DR ⊂ BCP** (DR is a part of BCP).

## Tricks
- **RPO = Past (behind, data); RTO = Time (ahead, time).**
- **Hot = hot roti ready; Warm = the dough is made; Cold = only a kitchen.**
- **HA = "gets up quickly"; FT = "never falls".**
- BCP is the big circle, DR the inner one.

## Examples
**Example 1:** Backup every 6 hours (6, 12, 18, 0). Disaster at 16:30, running at 20:30. How much data was lost, how much time? → 12:00 to 16:30 = **4.5 hours** of data; downtime **4 hours** (maximum data loss 6 hours = RPO)

**Example 2:** MTBF 999 hours, MTTR 1 hour. Availability? → **99.9%**

**Example 3:** Two servers of 99% in parallel. → 1 − 0.0001 = **99.99%**

**Example 4:** A bank must run again in 15 minutes with almost no data loss. → **Hot site** + synchronous replication
