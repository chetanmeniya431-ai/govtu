---
title_en: CAP Theorem and Distributed Databases
---

## What is it?
- **Distributed Database** = data on **many computers (Nodes)**, but it looks like one to the user — many branches of a bank.
- **CAP Theorem** = in a distributed system **only 2** of 3 properties can be guaranteed **together**. **Eric Brewer, 2000**; proof by Gilbert and Lynch, 2002.
- Example: the phone line between two branches is cut. A customer comes to withdraw money. **Either** say "not now" (no wrong accounts), **or** give it (accounts may differ). You can **not** have both.

## Rules
### 1. Three properties

| | Meaning | Simply |
|---|---|---|
| **C — Consistency** | Every read gets the **latest** data | The same everywhere |
| **A — Availability** | Every request **gets an answer** (latest or not) | Always on |
| **P — Partition Tolerance** | The system runs even if the **network breaks** between nodes | Tolerates a break |

- **The right understanding:** the network will break some day → **P is necessary**. So the real choice: **C or A when it breaks?**

### 2. Three pairs

| | What is given up | Examples | Where |
|---|---|---|---|
| **CP** | Availability | **HBase, MongoDB** (default), Zookeeper, etcd | Bank, stock |
| **AP** | Consistency (immediate) | **Cassandra, DynamoDB** (default), CouchDB | Social media, cart |
| **CA** | Partition tolerance | **An RDBMS on one server** (MySQL, PostgreSQL) | not distributed |

<svg viewBox="0 0 300 150" width="300" height="150" role="img" aria-label="CAP triangle: C, A, P at the corners; CA, CP, AP on the sides">
  <polygon points="150,22 45,125 255,125" fill="#d1fae5" stroke="#059669" stroke-width="2"/>
  <g font-size="13" font-weight="bold" fill="#065f46" text-anchor="middle"><text x="150" y="16">C</text><text x="32" y="130">A</text><text x="268" y="130">P</text></g>
  <g font-size="11" fill="currentColor" text-anchor="middle"><text x="70" y="66">CA</text><text x="70" y="79">RDBMS</text><text x="232" y="66">CP</text><text x="236" y="79">HBase</text><text x="150" y="143">AP — Cassandra</text></g>
  <text x="150" y="98" font-size="11" fill="#065f46" text-anchor="middle">Only 2 possible</text>
</svg>

### 3. The C of CAP and the C of ACID — **different!** (a trap)

| In CAP | In ACID |
|---|---|
| **The same** data **on all nodes** | The database's **rules (constraints) are kept** |

### 4. Levels of Consistency
**Strong** (everywhere as soon as written) → **Causal** → **Read-your-writes** (you see your own writing at once) → **Eventual** (everywhere after a while).
- **Quorum:** N copies, W for writing, R for reading. **R + W > N → Strong consistency**. Example: N = 3, W = 2, R = 2 → 4 > 3 ✔

### 5. PACELC (beyond CAP)
- If there is a **P**artition then **A** or **C**; **E**lse (on a normal day) **L**atency (speed) or **C**onsistency. — Daniel Abadi.

### 6. ACID vs BASE

| ACID | BASE |
|---|---|
| Strong consistency | **Eventual** consistency |
| Isolation | Availability first |
| RDBMS | Many NoSQL |
| Bank | Social media |

### 7. Terms of a Distributed Database
- **Fragmentation:** **Horizontal** (pieces by rows — Gujarat's rows here), **Vertical** (pieces by columns, key in both) · **Replication** (copies) · **Transparency** = the user does not know where it is · **2PC** (Two-Phase Commit) · **Consensus: Raft, Paxos** = agreement by majority.

## Tricks
- **C-A-P = "Correct, Always-on, Partition"** — two of three.
- **"'Come later' is better than a wrong answer" → CP (bank)**. **"An old answer will do, but give an answer" → AP (like, cart)**.
- The option "Distributed + CA" → **not possible** in practice.

## Examples
**Example 1:** The network broke; the ATM says "service not available now". Which choice? → **CP** (Availability given up for Consistency)

**Example 2:** The network broke, still Instagram works, but the like count is old. → **AP** (Eventual consistency)

**Example 3:** N = 5 copies. If W = 3, the least R for strong consistency? → R + 3 > 5 → **3**

**Example 4:** Does P in CAP mean "Performance"? → **No**, **Partition Tolerance**
