---
title_gu: Quantum Computing
title_en: "Quantum Computing: Qubits, Quantum Communication, QKD and National Quantum Mission"
section: ta-emerging-tech
order: 11
marks_weight: 6
---

## આ શું છે?
- સામાન્ય કમ્પ્યુટરનો **bit** = સિક્કો ટેબલ પર: **0 અથવા 1**. **Qubit (ક્યૂબિટ)** = **ફરતો સિક્કો**: જોઈએ નહીં ત્યાં સુધી **બંને**.
- **Quantum Computing (ક્વૉન્ટમ કમ્પ્યુટિંગ)** = અણુ જેવા નાના કણોના નિયમોથી ગણતરી; **અમુક** અઘરા સવાલ (મોટી સંખ્યાના ભાગ, દવાના અણુ) ખૂબ ઝડપથી.
- **તે સામાન્ય કમ્પ્યુટરની જગ્યા નહીં લે** — Word કે YouTube માટે નકામું.

## નિયમ
### 1. પાયાના શબ્દો (ખૂબ અગત્યનું)

| શબ્દ | અર્થ | ઉપમા |
|---|---|---|
| **Qubit** | Quantum bit | ફરતો સિક્કો |
| **Superposition** (અધ્યારોપણ) | **એકસાથે 0 અને 1** | હવામાં સિક્કો |
| **Entanglement** (ગૂંથણ) | બે qubit **જોડાયેલા**: એક માપો તો બીજાનું ખબર પડે, ગમે એટલા દૂર | જોડિયા મોજાં |
| **Interference** | સાચો જવાબ વધારવો, ખોટા ઘટાડવા | મોજાં ભેગાં થવાં |
| **Measurement** | માપતાં જ 0 કે 1 બની જાય | સિક્કો પડ્યો |
| **Decoherence** | ગરમી/ઘોંઘાટથી qubit **બગડે** | |
| **Error Correction** | ઘણા **physical** qubit → 1 **logical** qubit | |

- **n qubit = 2ⁿ સ્થિતિ એકસાથે:** 3 → 8, 10 → 1,024.
- **Quantum Gates:** **Hadamard (H)** = superposition બનાવે; **Pauli-X** = NOT; **CNOT** = entanglement.
- **Bloch sphere** = એક qubit ની સ્થિતિ બતાવતો **ગોળો** (ઉપલો છેડો 0, નીચલો 1, વચ્ચે superposition).
- **Quantum advantage / supremacy** = સામાન્ય કમ્પ્યુટર ન કરી શકે એવી ગણતરી કરી બતાવવી (Google **Sycamore**, 2019).

| | **Bit** | **Qubit** |
|---|---|---|
| કિંમત | 0 **અથવા** 1 | 0 **અને** 1 |
| નકલ | થાય | **ન થાય (No-cloning)** |
| તાપમાન | સામાન્ય | ઘણી વાર **−273°C** નજીક |

### 2. Qubit બનાવવાની રીત
**Superconducting** (IBM, Google) · **Trapped Ion** (IonQ, Quantinuum) · **Photonic** (પ્રકાશ) · **Neutral Atom** · **Topological** (Microsoft).

- **Quantum annealing** = સૌથી સસ્તો / ટૂંકો ઉકેલ શોધવાની ખાસ રીત (**D-Wave**); બધાં કામ માટે નહીં.

### 3. Algorithms

| | કામ | અસર |
|---|---|---|
| **Shor's** (1994) | મોટી સંખ્યાના **અવયવ** | **RSA, ECC તૂટે** |
| **Grover's** (1996) | અવ્યવસ્થિત યાદીમાં **શોધ**, √N પગલાં | AES નબળું પડે → **AES-256** વાપરો |

### 4. Quantum Communication અને Cryptography

- **QKD (Quantum Key Distribution)** = કણોથી **ગુપ્ત ચાવી** મોકલવી. વચ્ચે કોઈ **સાંભળે તો કણ બદલાઈ જાય → પકડાઈ જાય**.
- પહેલો protocol: **BB84** (Bennett–Brassard, 1984). બીજો: E91 (entanglement પર).

| | **QKD** | **PQC (Post-Quantum Cryptography)** |
|---|---|---|
| આધાર | **ભૌતિકશાસ્ત્ર** | નવું **ગણિત** |
| જોઈએ | ખાસ **સાધન**, ફાઇબર/ઉપગ્રહ | ફક્ત **સોફ્ટવેર** update |
| ધોરણ | | NIST (ઑગસ્ટ 2024): **ML-KEM** (FIPS 203), **ML-DSA** (204), **SLH-DSA** (205) |

- **"Harvest now, decrypt later"** = આજે ચોરી રાખો, ક્વૉન્ટમ મશીન આવે ત્યારે ખોલો → એટલે **અત્યારથી** PQC. ભારતની યોજના: મહત્ત્વનાં માળખાં **2029** સુધીમાં.

### 5. National Quantum Mission (ખૂબ અગત્યનું)

| મુદ્દો | વિગત |
|---|---|
| મંજૂરી | **19 એપ્રિલ 2023** |
| રકમ | **₹6,003.65 કરોડ** |
| મુદત | **2023-24 થી 2030-31** (8 વર્ષ) |
| કોણ | **DST** (MeitY નહીં!) |
| લક્ષ્ય | 8 વર્ષમાં **50–1,000** physical qubit; **2,000 કિમી** ઉપગ્રહ QKD |

**4 T-Hub (Thematic Hub):**

| વિષય | ક્યાં |
|---|---|
| **Quantum Computing** | **IISc બેંગલુરુ** |
| **Quantum Communication** | **IIT મદ્રાસ** (C-DOT સાથે) |
| **Quantum Sensing & Metrology** | **IIT બૉમ્બે** |
| **Quantum Materials & Devices** | **IIT દિલ્હી** |

- ભારત: **QpiAI-Indus** — 25 qubit (એપ્રિલ 2025) · **Amaravati Quantum Valley** (આંધ્રપ્રદેશ) · 1,000 કિમી ક્વૉન્ટમ-સુરક્ષિત સંચાર (2026).
- દુનિયા: Google **Willow** — 105 qubit (ડિસે. 2024) · ભૌતિકનો **નોબેલ 2025**: Clarke, Devoret, Martinis · **2025** = આંતરરાષ્ટ્રીય ક્વૉન્ટમ વર્ષ · **14 એપ્રિલ** = World Quantum Day.

### 6. ઉપયોગ
દવા અને નવા પદાર્થ · સુરક્ષિત સંચાર (સેના, બેંક) · ટ્રાફિક/માલ-વહનમાં **શ્રેષ્ઠ રસ્તો** · ચોકસાઈવાળું સેન્સર (GPS વગર દિશા) · AI.

## ટ્રિક
- **SEI:** **S**uperposition (બંને) · **E**ntanglement (જોડી) · **I**nterference (ગાળવું).
- **Shor = તોડે (RSA); Grover = ગોતે.** (G = ગોતે!)
- Hub: **"કમ્પ્યુટિંગ બેંગલુરુ, કમ્યુનિકેશન ચેન્નઈ, સેન્સર મુંબઈ, મટીરિયલ દિલ્હી".**
- **6,003 = DST; 10,372 = AI (MeitY).**
- **QKD = સાધન, PQC = ગણિત.**

## ઉદાહરણ
**ઉદાહરણ 1:** 5 qubit એકસાથે કેટલી સ્થિતિ? → 2⁵ = **32**

**ઉદાહરણ 2:** 10,00,000 નામમાંથી Grover થી શોધ ≈ કેટલાં પગલાં? → √10,00,000 = **1,000**

**ઉદાહરણ 3:** QKD માં ચોરે વચ્ચે ચાવી વાંચી. શું થાય? → કણની સ્થિતિ બદલાય, **ભૂલ વધે, પકડાય** → ચાવી ફેંકી દો

**ઉદાહરણ 4:** NQM નો Communication Hub? → **IIT મદ્રાસ**

**ઉદાહરણ 5:** કયું ક્વૉન્ટમથી **તૂટે**: AES-256, SHA-256, **RSA-2048**? → **RSA** (Shor)
