---
title_en: Federated Learning and Privacy Enhancing Technologies (PETs)
---

## What is it?
- AI needs data to learn, but a hospital **cannot give out** patients' files. The remedy:
- **Federated Learning** = **do not send the data, send the model.** The model goes to each hospital and learns **there**; only the **learned numbers (weights)** come back.
- As a teacher goes to each village and learns, and does not carry away the village's books.
- **PETs (Privacy Enhancing Technologies)** = all the ways in which data **is used but the person is not identified**.

## Rules
### 1. Steps of Federated Learning

<svg viewBox="0 0 330 118" width="330" height="118" role="img" aria-label="Central server and three hospitals: the model goes down, learned numbers come up">
  <g stroke="#059669" stroke-width="2"><line x1="140" y1="34" x2="60" y2="80"/><line x1="165" y1="34" x2="165" y2="80"/><line x1="190" y1="34" x2="270" y2="80"/></g>
  <g fill="#d1fae5" stroke="#059669"><rect x="100" y="6" width="130" height="28" rx="5"/><rect x="10" y="80" width="96" height="30" rx="5"/><rect x="118" y="80" width="96" height="30" rx="5"/><rect x="226" y="80" width="96" height="30" rx="5"/></g>
  <g font-size="12" fill="#065f46" text-anchor="middle"><text x="165" y="24">Server: model</text><text x="58" y="99">Hospital A</text><text x="166" y="99">Hospital B</text><text x="274" y="99">Hospital C</text><text x="52" y="56" font-size="11">model ↓</text><text x="280" y="56" font-size="11">weights ↑</text></g>
</svg>

1. The server sends the first **model**.
2. Each place trains it on **its own data** (the data **does not go out**).
3. Only **weights / gradients** go back.
4. The server takes the **average** — **FedAvg** (more data, more weight).
5. Again from 1.

| | **Ordinary (Centralised) ML** | **Federated Learning** |
|---|---|---|
| What moves | **Data** | **Model** |
| Privacy | Less | **More** |
| Difficulty | Risk in one place | Slow, more communication, different data (**Non-IID**) |

- **Types:** **Horizontal** (same features, **different people** — hospitals of two cities) · **Vertical** (**same people**, different features — bank + shop) · **Cross-device** (lakhs of phones) / **Cross-silo** (a few organisations).
- **Example:** the next-word suggestion of Google **Gboard** (Google, since 2016–17).
- **Risks:** **Model Poisoning** (someone teaches wrong things); guessing from the weights → so use **Differential Privacy** with it.

### 2. Table of PETs (very important)

| PET | In one line | Like |
|---|---|---|
| **Differential Privacy** | A little **noise** in the result; cannot tell if any **one** person is in it | "About 40" |
| **Homomorphic Encryption (HE)** | Calculation **without opening the lock** | Working in a closed glass box with gloves |
| **SMPC** (Secure Multi-Party Computation) | Many calculate together, **nobody tells their own number** | Average salary |
| **Zero-Knowledge Proof (ZKP)** | **Prove without telling** | "I am 18+", not the date of birth |
| **TEE** (Trusted Execution Environment) | A **safe room** in the chip (**Confidential Computing**) | Counting while sitting inside a vault |
| **Synthetic Data** | **Made-up**, but statistically like the real | Fake patients |
| **Federated Learning** | Data at home, the model travels | |

### 3. Anonymisation and Pseudonymisation

| | **Anonymisation** | **Pseudonymisation** |
|---|---|---|
| What | Identity erased **for ever** | A **code** (ID-101) in place of the name |
| Can we get it back? | **No** | **Yes**, with the key |
| Is it personal data? | No | **Yes** (still) |

- Other ways: **Masking** (XXXX-XXXX-1234), **Tokenisation** (a token in place of the card number), **Generalisation** (age 27 → 20–30).
- **k-Anonymity:** each person looks like at least **k** people. k = 3 → ≥ 3 with the same age-village-gender.

### 4. Understand by numbers
- **HE (a toy for learning):** lock = "× 3". 5 → 15, 7 → 21. Add **inside the lock**: 36. Open: 36 ÷ 3 = **12 = 5 + 7** ✔
- **Types of HE:** **Partial** (one operation) → **Somewhat** (a few) → **Fully (FHE)** (all, but slow; Craig Gentry, 2009).
- **SMPC:** salaries of A, B, C (thousands) 20, 30, 40. A adds a secret 1,000 and gives 1,020 → B 1,050 → C 1,090 → A takes away 1,000 = 90 → average **30**. Nobody told their salary!
- The number of **Differential Privacy** is **ε (epsilon)**: **small ε = more privacy, less accuracy**.

### 5. India
**DPDP Act 2023** (least data, consent) · **DEPA** (sharing data with consent; Account Aggregator) · privacy tools in IndiaAI's **Safe & Trusted AI** · **Aadhaar VID / Masked Aadhaar**.

## Tricks
- **Federated = the model travels; HE = calculate in the lock; SMPC = calculate together; ZKP = prove without telling; DP = noise; TEE = safe room.**
- **If you see "noise" → Differential Privacy. "calculation on encrypted data" → Homomorphic.**
- **P**seudo = **P**ossible to get back; **A**nonymous = **A**lways gone.
- 3 times for Encryption: **at rest, in transit, in use** — for **in use** HE and TEE.

## Examples
**Example 1:** FedAvg: 100 records in A, weight 0.8; 300 in B, weight 0.6. New? → (100×0.8 + 300×0.6) ÷ 400 = 260 ÷ 400 = **0.65**

**Example 2:** The cloud adds data without opening it. → **Homomorphic Encryption**

**Example 3:** The true count in a survey is 40, 42 was announced. → **Differential Privacy**

**Example 4:** Patient's name → "P-1023", the list in a separate lock. → **Pseudonymisation** (still personal data)

**Example 5:** A bank and a mall have the **same customers**, different information. Which Federated? → **Vertical**
