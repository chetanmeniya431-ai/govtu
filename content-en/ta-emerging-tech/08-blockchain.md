---
title_en: "Blockchain: Distributed Ledger, Consensus, Smart Contracts and Cryptography"
---

## What is it?
- **Blockchain** = an **account book** with copies **with many people**, whose old pages **nobody can change secretly**.
- A village society: if the accounts are only in one secretary's book, they can be altered. But if there is a copy **in each member's house** and each page has the **signature of the page before**, one person's change is caught at once. That is blockchain.
- **Distributed Ledger** = this book of "many copies". **DLT** is its short name; Blockchain is **one type** of it.

## Rules
### 1. What is in a Block

<svg viewBox="0 0 340 92" width="340" height="92" role="img" aria-label="Three blocks: each block has the hash of the block before">
  <defs><marker id="bcA" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#059669"/></marker></defs>
  <g fill="#d1fae5" stroke="#059669"><rect x="4" y="10" width="96" height="66" rx="6"/><rect x="122" y="10" width="96" height="66" rx="6"/><rect x="240" y="10" width="96" height="66" rx="6"/></g>
  <g stroke="#059669" stroke-width="2"><line x1="122" y1="62" x2="102" y2="62" marker-end="url(#bcA)"/><line x1="240" y1="62" x2="220" y2="62" marker-end="url(#bcA)"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="52" y="26" font-weight="bold">Genesis</text><text x="52" y="46">Hash: A1</text><text x="52" y="66">Prev: 0</text><text x="170" y="26" font-weight="bold">Block 2</text><text x="170" y="46">Hash: B7</text><text x="170" y="66">Prev: A1</text><text x="288" y="26" font-weight="bold">Block 3</text><text x="288" y="46">Hash: C4</text><text x="288" y="66">Prev: B7</text></g>
</svg>

| Part | What it does |
|---|---|
| **Data** | Transactions |
| **Timestamp** | Time |
| **Previous Hash** | The **signature** of the block before — this is the **chain** |
| **Nonce** | A number used once (in mining) |
| **Merkle Root** | **One** hash of all transactions |

- First block = **Genesis Block**.
- **Hash** = the fingerprint of text (**SHA-256**). A small change → a fully different hash:

```text
A pays B 100  →  d1347af6c758…
A pays B 900  →  9e5c47e869af…
```

### 2. Special qualities of Blockchain
**Decentralised** (no single owner) · **Immutable** (does not change) · **Transparent** · **Consensus** (all agree) · **Traceable** (full history).

### 3. Types

| Type | Who joins | Example |
|---|---|---|
| **Public** (Permissionless) | Anyone | **Bitcoin, Ethereum** |
| **Private** (Permissioned) | **One** organisation decides | A company's inner chain |
| **Consortium** (Federated) | **Many** organisations together | A group of banks; **Hyperledger Fabric** |
| **Hybrid** | Some open, some closed | Land records |

### 4. Consensus Mechanism (way of agreeing — very important)

| Way | Who adds a new block | Special |
|---|---|---|
| **Proof of Work (PoW)** | Who first solves a **hard puzzle** (**miner**) | **Bitcoin**; a lot of **electricity** |
| **Proof of Stake (PoS)** | Who has put coins **at stake** (**validator**) | **Ethereum** (since Sept 2022); ~99.9% less power |
| **DPoS** | **Elected** representatives | |
| **PBFT** | Voting; works if fewer than 1/3 are false | Permissioned |
| **PoA** | A known, **trusted** body | Government |

- **Real mining:** find a nonce to put after "A pays B 100 #…" so that the hash starts with **000** → nonce = **16732** → hash `00026bc33256…`. Finding is **hard**, checking is **easy**.
- **51% Attack** = more than half the power in one hand → fraud is possible. **Double Spending** = the same coin twice; consensus stops it.

### 5. Smart Contract
- **Smart Contract** = a contract on the blockchain that **carries itself out**: "if… then…". Example: **rain below 100 mm → insurance money to the farmer by itself.**
- Idea: **Nick Szabo** (in the 1990s); made popular by: **Ethereum** (Vitalik Buterin, 2015); language **Solidity**; fee = **Gas**. What brings outside information (rain) is the **Oracle**.

### 6. Cryptography and coins
- **Hash** = whether changed or not; **Digital Signature** (sign with the private key, check with the public key) = who did it. **Private key lost = everything lost.**

| Point | Details |
|---|---|
| **Bitcoin** | **Satoshi Nakamoto**, paper 2008, began **3 Jan 2009**; at most **2.1 crore** coins |
| **NFT** | Non-Fungible Token — a **one and only** digital thing |
| **DApp, DeFi** | Decentralised app, finance |
| **e₹ (CBDC)** | **RBI**'s digital rupee — **legal tender** (1 Nov / 1 Dec 2022) |

- In India crypto has **30% tax + 1% TDS** (2022); it is **not a currency**.
- **P2P (Peer-to-peer)** = no server in between, all nodes equal · **Fork** = the chain divides when rules change: **Soft fork** (old nodes still work) · **Hard fork** (old ones do not → two chains, such as Ethereum Classic).

### 7. India and uses

| **National Blockchain Framework** | Details |
|---|---|
| Began | **4 September 2024**, MeitY, ₹64.76 crore |
| Parts | **Vishvasya** (Blockchain-as-a-Service), **NBFLite** (sandbox for startups), **Praamaanik** (checks genuine apps), National Blockchain Portal |
| Chains | Certificate, Document, **Property**, Judiciary, Logistics; 34 crore+ documents verified (Oct 2025) |

**Uses:** marksheets/certificates, land records, medicine supply chain, voting (trial), insurance, payments across borders.

## Tricks
- **Work = labour (electricity); Stake = a bet (coins); Authority = identity.**
- **BITCOIN = PoW, ETHEREUM = now PoS.**
- "Immutable" = **I**-mutable = does not change. To correct a mistake, add a **new** transaction.
- **Every blockchain is a DLT; every DLT is not a blockchain.**
- **CBDC ≠ Cryptocurrency** (one is the government's, the other private).

## Examples
**Example 1:** Someone changed the data of Block 2. What happens? → its hash changes → it **does not match the Previous Hash** of Block 3 → caught

**Example 2:** 5 banks run it together, no outsider joins. Type? → **Consortium**

**Example 3:** Flight 3 hours late → compensation by itself. What is it? → **Smart Contract**

**Example 4:** 10 nodes in PBFT. How many may be false and it still works? → n = 3f + 1 → 10 = 3f + 1 → f = **3**
