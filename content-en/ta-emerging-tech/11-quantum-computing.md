---
title_en: "Quantum Computing: Qubits, Quantum Communication, QKD and National Quantum Mission"
---

## What is it?
- The **bit** of an ordinary computer = a coin on the table: **0 or 1**. **Qubit** = a **spinning coin**: **both** until you look.
- **Quantum Computing** = calculating by the laws of tiny particles like atoms; **some** hard problems (factors of a large number, molecules of medicine) very fast.
- **It will not replace ordinary computers** — useless for Word or YouTube.

## Rules
### 1. Basic words (very important)

| Word | Meaning | Like |
|---|---|---|
| **Qubit** | Quantum bit | A spinning coin |
| **Superposition** | **0 and 1 together** | A coin in the air |
| **Entanglement** | Two qubits **linked**: measure one and the other is known, however far | A pair of socks |
| **Interference** | Raising the right answer, lowering the wrong ones | Waves meeting |
| **Measurement** | On measuring it becomes 0 or 1 | The coin fell |
| **Decoherence** | Heat/noise **spoils** the qubit | |
| **Error Correction** | Many **physical** qubits → 1 **logical** qubit | |

- **n qubits = 2ⁿ states together:** 3 → 8, 10 → 1,024.
- **Quantum Gates:** **Hadamard (H)** = makes superposition; **Pauli-X** = NOT; **CNOT** = entanglement.
- **Bloch sphere** = a **ball** that shows the state of one qubit (top end 0, bottom end 1, superposition between).
- **Quantum advantage / supremacy** = doing a calculation that an ordinary computer cannot (Google **Sycamore**, 2019).

| | **Bit** | **Qubit** |
|---|---|---|
| Value | 0 **or** 1 | 0 **and** 1 |
| Copy | Possible | **Not possible (No-cloning)** |
| Temperature | Ordinary | Often near **−273°C** |

### 2. Ways to make a Qubit
**Superconducting** (IBM, Google) · **Trapped Ion** (IonQ, Quantinuum) · **Photonic** (light) · **Neutral Atom** · **Topological** (Microsoft).

- **Quantum annealing** = a special way to find the cheapest / shortest solution (**D-Wave**); not for all work.

### 3. Algorithms

| | What it does | Effect |
|---|---|---|
| **Shor's** (1994) | **Factors** of a large number | **RSA, ECC break** |
| **Grover's** (1996) | **Search** in an unsorted list, √N steps | AES gets weaker → use **AES-256** |

### 4. Quantum Communication and Cryptography

- **QKD (Quantum Key Distribution)** = sending a **secret key** by particles. If anyone **listens** in between, **the particles change → caught**.
- First protocol: **BB84** (Bennett–Brassard, 1984). Another: E91 (on entanglement).

| | **QKD** | **PQC (Post-Quantum Cryptography)** |
|---|---|---|
| Based on | **Physics** | New **mathematics** |
| Needs | Special **equipment**, fibre/satellite | Only a **software** update |
| Standard | | NIST (August 2024): **ML-KEM** (FIPS 203), **ML-DSA** (204), **SLH-DSA** (205) |

- **"Harvest now, decrypt later"** = steal and keep today, open when a quantum machine comes → so PQC **from now**. India's plan: critical infrastructure by **2029**.

### 5. National Quantum Mission (very important)

| Point | Details |
|---|---|
| Approved | **19 April 2023** |
| Amount | **₹6,003.65 crore** |
| Period | **2023-24 to 2030-31** (8 years) |
| Who | **DST** (not MeitY!) |
| Target | **50–1,000** physical qubits in 8 years; **2,000 km** satellite QKD |

**4 T-Hub (Thematic Hub):**

| Subject | Where |
|---|---|
| **Quantum Computing** | **IISc Bengaluru** |
| **Quantum Communication** | **IIT Madras** (with C-DOT) |
| **Quantum Sensing & Metrology** | **IIT Bombay** |
| **Quantum Materials & Devices** | **IIT Delhi** |

- India: **QpiAI-Indus** — 25 qubits (April 2025) · **Amaravati Quantum Valley** (Andhra Pradesh) · 1,000 km quantum-safe communication (2026).
- World: Google **Willow** — 105 qubits (Dec 2024) · **Nobel 2025** in Physics: Clarke, Devoret, Martinis · **2025** = International Year of Quantum · **14 April** = World Quantum Day.

### 6. Uses
Medicines and new materials · secure communication (army, bank) · **best route** in traffic/transport · accurate sensors (direction without GPS) · AI.

## Tricks
- **SEI:** **S**uperposition (both) · **E**ntanglement (pair) · **I**nterference (filtering).
- **Shor = breaks (RSA); Grover = searches.** (G = Go and look!)
- Hubs: **"computing Bengaluru, communication Chennai, sensors Mumbai, materials Delhi".**
- **6,003 = DST; 10,372 = AI (MeitY).**
- **QKD = equipment, PQC = mathematics.**

## Examples
**Example 1:** How many states do 5 qubits hold together? → 2⁵ = **32**

**Example 2:** Search among 10,00,000 names by Grover ≈ how many steps? → √10,00,000 = **1,000**

**Example 3:** In QKD a thief read the key on the way. What happens? → the state of the particles changes, **errors rise, caught** → throw the key away

**Example 4:** The Communication Hub of NQM? → **IIT Madras**

**Example 5:** Which is **broken** by quantum: AES-256, SHA-256, **RSA-2048**? → **RSA** (Shor)
