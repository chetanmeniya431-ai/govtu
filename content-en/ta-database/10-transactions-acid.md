---
title_en: Transactions, ACID Properties and Concurrency
---

## What is it?
- **Transaction** = an **unbreakable group** of actions counted as one — **either all or nothing**.
- Example: ₹500 is cut from my account **and** added to yours. What if the power goes in between? Both are **cancelled** — money does not hang in the air.

## Rules
### 1. ACID (important)

| | Meaning | Example | Who looks after it |
|---|---|---|---|
| **A — Atomicity** | **All or nothing** | Cut **and** added, both | Transaction manager (Undo log) |
| **C — Consistency** | **Rules are kept** before and after | The total stays the same | Constraints + app |
| **I — Isolation** | Transactions running together **do not disturb each other** | Two people do not get the last ticket | Concurrency control |
| **D — Durability** | **Permanent** after COMMIT, even if the power goes | "Success" was shown → it will stay | **Redo log / WAL** |

### 2. States of a Transaction
**Active → Partially Committed → Committed → Terminated** · on an error **Active/Partially Committed → Failed → Aborted (Rollback)** → start again or stop.

### 3. Problems when running together

| Problem | What happens |
|---|---|
| **Dirty Read** | Read another's **uncommitted** data, which was then cancelled |
| **Non-repeatable Read** | Read the same row twice and the **value changed** (UPDATE) |
| **Phantom Read** | The same query twice, and **new rows** came (INSERT) |
| **Lost Update** | Both wrote, and one's was **lost** |

### 4. Isolation Levels (learn the table)

| Level | Dirty | Non-repeatable | Phantom |
|---|---|---|---|
| **Read Uncommitted** | Possible | Possible | Possible |
| **Read Committed** | ✗ | Possible | Possible |
| **Repeatable Read** | ✗ | ✗ | Possible |
| **Serializable** | ✗ | ✗ | ✗ |

- From top to bottom: **safety increases, speed decreases**. Default: **MySQL (InnoDB) = Repeatable Read**; Oracle, PostgreSQL, SQL Server = **Read Committed**.

### 5. Lock

| | **Shared (S)** — to read | **Exclusive (X)** — to write |
|---|---|---|
| With S? | **Yes** | No |
| With X? | No | No |

- **2PL (Two-Phase Locking):** first only **take locks (Growing)**, then only **release (Shrinking)** → guarantees **Serializability** (deadlock is possible). **Strict 2PL** = X locks are held until commit.
- **Deadlock** = A has 1 and wants 2; B has 2 and wants 1 → both wait for ever. Solution: find a cycle in the **Wait-for graph**, make one the **victim** and roll it back; **Wait-Die / Wound-Wait**; take locks **in the same order**.
- **MVCC** = each gets the version of its own time → "a reader **does not block** a writer" (PostgreSQL, InnoDB, Oracle).
- **Optimistic** (few conflicts; check the version at the end) vs **Pessimistic** (lock in advance: `SELECT … FOR UPDATE`).

### 6. Schedule and Serializability
- **Serial** = one after another · **Conflict serializable** = can become serial without changing the order of conflicts → **no cycle in the Precedence graph**.
- **Conflict** = **different** transactions, the **same** data, at least **one write** (R-W, W-R, W-W).
- **2-Phase Commit (2PC)** = across many databases: **Prepare (vote)** → **Commit** (different — do not mix it with 2PL).

## Tricks
- **A-C-I-D = "all-or-nothing, rules, separate, permanent".**
- "The power went but the data stayed" → **D**. "Half-done work is cancelled" → **A**. "Two people together" → **I**.
- Going down the isolation levels, each stops **one more problem**: Dirty → Non-repeatable → Phantom.
- **S+S is allowed, nothing else.**

## Examples
**Example 1:** The power went while an ATM was giving money; the amount cut from the account came back. Which property? → **Atomicity**

**Example 2:** T1 changed balance 500 → 300 (not committed). T2 read 300. T1 rollback. → **Dirty Read**

**Example 3:** A "seats left" query → 10; again in the same transaction → 11 (a new row). → **Phantom Read** → Serializable

**Example 4:** r1(A) w2(A) w1(A) — conflict serializable? → T1 → T2 (r1–w2) and T2 → T1 (w2–w1) → **cycle → no**
