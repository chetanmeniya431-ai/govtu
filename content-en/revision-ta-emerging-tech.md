---
title_en: Emerging Tech — Last-minute Revision
---

The main points and tricks of every chapter on one page. If you cannot recall something, press the chapter title and read the full page.

### 1. [AI Fundamentals](/ta-emerging-tech/ai-fundamentals)
- **1950** = **Alan Turing** — **Turing Test** (if talk does not reveal whether it is a human or a machine, the machine passes) · **1956** = **John McCarthy** — the name "**Artificial Intelligence**" at the Dartmouth conference → **father of AI** · 1966 = **ELIZA** — the first chatbot · 1974–80, after 1987 = **AI Winter** — hopes were not met, money and interest fell · 1997 = **Deep Blue** beat chess champion Kasparov · 2016 = **AlphaGo** (Google DeepMind) — beat Lee Sedol in Go · 2017 = **Transformer** (Google) · **30 Nov 2022** = **ChatGPT** (OpenAI) · 2024 = **Nobel** for AI: Physics — Hopfield, **Hinton**; Chemistry — Baker, Hassabis, Jumper (AlphaFold)
- **N → G → S = "small → like a human → biggest".** **Any** AI of today = **Narrow**.
- **Weak = Narrow, Strong = General.**
- **Turing = Test (both T); McCarthy = gave the name.**
- "Every DL is ML, but every ML is **not** DL" (remember the circles).

### 2. [Responsible AI, AI Governance and XAI](/ta-emerging-tech/responsible-ai)
- **Fairness** = no discrimination against anyone · **Transparency** = say that AI is being used · **Explainability** = the **reason** for a decision · **Accountability** = a **person** is responsible, not the machine · **Privacy & Security** = data is safe · **Safety / Reliability** = without mistakes, trustworthy · **Inclusiveness** = persons with disabilities, the poor, all languages · **Human Oversight** = **Human-in-the-loop** — the last decision is a person's
- **National Strategy for AI** = NITI Aayog, **June 2018**, slogan **#AIforAll** · **AI Governance Guidelines** = MeitY, **5 November 2025** — **7 sutras**; **no** separate AI law · **AI Safety Institute** = under the IndiaAI Mission · **IT Rules amendment** = from **20 February 2026**: a **label** on AI-made content; remove within **3 hours** of an order
- **Explainable = "why?"; Transparent = "say it is AI"; Accountable = "who answers?"**
- **The EU's 4 levels: "ban – strict – say it – free".**
- **LIME = one (Local); SHAP = share (Share).**
- India: **guidelines, not a law** (the opposite of the EU).

### 3. [AI Agents and Agentic AI](/ta-emerging-tech/ai-agents)

| Type | Based on | Example |
|---|---|---|
| **Simple Reflex** | Only the **present** state, IF–THEN | thermostat |
| **Model-based Reflex** | + **memory** of the world (model) | Robot vacuum (where it has cleaned) |
| **Goal-based** | + a **goal** | Navigation that finds the way |
| **Utility-based** | + **how good** (fastest? cheapest?) | The best route |
| **Learning** | + **improves with experience** | YouTube suggestions |

- 5 types: **"present → memory → goal → best → learns"** (S-M-G-U-L).
- **Goal = to reach; Utility = to reach in the best way.**
- **MCP = tools; A2A = agent to agent** (it is in the name).
- **A chatbot talks, an agent does.**

### 4. [Generative AI and LLM](/ta-emerging-tech/generative-ai)
- **Hallucination** = **wrong, but with confidence** — shows a law/book that does not exist · **Knowledge Cut-off** = does not know events after training · **Bias** = the bias of the data · **Privacy** = what you write may go out · **Copyright** = others' text/pictures · **Cost, power** = GPU, water
- **T in GPT = Transformer.** · **GAN = thief and police.** · **Diffusion = a picture out of fog.**
- **Hallucination = wrong with confidence.** Remedy → **RAG** + a person's check.
- **RAG = open the book; Fine-tuning = study again.**
- Count tokens: words ÷ 0.75.

### 5. [Prompt Engineering](/ta-emerging-tech/prompt-engineering)

| Part | Question | Example |
|---|---|---|
| **Role** | Who are you? | "You are a teacher" |
| **Task** | What to do? | "Write a summary" |
| **Context** | For whom, why? | "For class 8" |
| **Input** | Which text? | The application |
| **Format** | How should it look? | "In a table", "JSON" |
| **Constraints** | What not to do? | "100 words; if you do not know, say so" |

- **zero-one-few = the number of examples** (Zero, One, Few). Not "zero effort"!
- **CoT = "Step by step".** Most useful in maths.
- **Injection = attack from outside text; Jailbreak = the user breaks the rules.**
- Formula: **role + task + context + format + constraints**.

### 6. [Machine Learning Basics](/ta-emerging-tech/machine-learning)

| Way | Is the answer (label) in the data? | Work | Example |
|---|---|---|---|
| **Supervised** | **Yes** | **Classification** (class), **Regression** (number) | Spam? House price |
| **Unsupervised** | **No** | **Clustering**, Association, Dimensionality reduction | Groups of customers |
| **Semi-supervised** | In a few |  | Diagnosis on a few X-rays |
| **Reinforcement** | **Reward / punishment** | From experience | Games, robots, self-driving |
| **Self-supervised** | The data **itself** becomes the answer | Fills the blank word | **LLM** |

- **There is a Label → Supervised; none → Unsupervised; reward → Reinforcement.** Look for these words in the question.
- **Answer is a number → Regression; answer is a name/class → Classification.**
- **Training good + Test bad = Overfitting.** Both bad = Underfitting.
- Trap: **Logistic Regression** has Regression in its name but does **Classification**.

### 7. [ML Algorithms and the Confusion Matrix](/ta-emerging-tech/ml-algorithms)

| Algorithm | Type | In one line |
|---|---|---|
| **Linear Regression** | Supervised, number | A **straight line** y = mx + c |
| **Logistic Regression** | Supervised, **class** | Chance of yes/no (0–1), **Sigmoid** |
| **Decision Tree** | Supervised | A tree of **yes/no questions** |
| **Random Forest** | Supervised | **Many** Decision Trees, **majority** |
| **KNN** (K-Nearest Neighbours) | Supervised | Like the nearest **K neighbours** |
| **SVM** (Support Vector Machine) | Supervised | The **widest road** between two classes (margin, hyperplane) |
| **Naive Bayes** | Supervised | **Probability**; spam filter |
| **K-Means** | **Unsupervised** | K groups, **centre (centroid)** |
| **Hierarchical, DBSCAN** | Unsupervised | Tree of groups / density |
| **Apriori** | Unsupervised | Things bought together (Association) |
| **PCA** | Unsupervised | Many features → **few** |
| **Q-Learning** | Reinforcement | By reward |

- **K-Means = Unsupervised; KNN = Supervised.** (Means → groups; **NN = Neighbours** → class.)
- **Precision = "of those it called yes, how many are right?"; Recall = "of those really yes, how many did it catch?"**
- **FP** in Precision, **FN** in Recall — "**P with P**".
- First letter (T/F) = was it right/wrong; second (P/N) = **what was predicted**.
- **CNN = Camera (pictures), RNN = Running (sequence).**

### 8. [Blockchain Technology](/ta-emerging-tech/blockchain)
- **Data** = transactions · **Timestamp** = time · **Previous Hash** = the **signature** of the block before — this is the **chain** · **Nonce** = a number used once (in mining) · **Merkle Root** = **one** hash of all transactions
- **Work = labour (electricity); Stake = a bet (coins); Authority = identity.**
- **BITCOIN = PoW, ETHEREUM = now PoS.**
- "Immutable" = **I**-mutable = does not change. To correct a mistake, add a **new** transaction.
- **Every blockchain is a DLT; every DLT is not a blockchain.**
- **CBDC ≠ Cryptocurrency** (one is the government's, the other private).

### 9. [Internet of Things (IoT)](/ta-emerging-tech/iot)

| 3 layers | What it does | Example |
|---|---|---|
| **1. Perception** (bottom) | **Sees and measures** | Sensor, Actuator, RFID |
| **2. Network** | **Sends** | Wi-Fi, 4G/5G, LoRaWAN, Gateway |
| **3. Application** (top) | **Uses** | App, dashboard |

- **Sensor = eyes and ears (brings); Actuator = hands (does).**
- **MQTT = TCP + Broker; CoAP = UDP + Request.** ("**C**oAP = **C**lient-server".)
- **Far + little data + runs for years = LoRaWAN.**
- Layers from the bottom: **P-N-A** ("**see, send, use**").
- **Arduino = control; Raspberry Pi = computer.**

### 10. [HPC and Supercomputing](/ta-emerging-tech/hpc-supercomputing)

|  | How much | Remember |
|---|---|---|
| **Giga** FLOPS | 10⁹ | billion |
| **Tera** | 10¹² |  |
| **Peta** (PF) | **10¹⁵** | India's supercomputers |
| **Exa** (EF, Exaflop) | **10¹⁸** | The world's top ones |
| **Zetta** | 10²¹ | Future |

- **G-T-P-E-Z** ("**Good Teachers Praise Every Zero**"): 9, 12, 15, 18, 21 — **+3**.
- **PARAM = C-DAC = Pune.** NSM = **2** ministries/departments + **2** institutes.
- "India's first" = PARAM **8000** (1991); "first **of NSM**" = PARAM **Shivay** (2019). Read the question!
- **Look at the latest TOP500 again before the exam** (June 2027).

### 11. [Quantum Computing](/ta-emerging-tech/quantum-computing)

| Word | Meaning | Like |
|---|---|---|
| **Qubit** | Quantum bit | A spinning coin |
| **Superposition** | **0 and 1 together** | A coin in the air |
| **Entanglement** | Two qubits **linked**: measure one and the other is known, however far | A pair of socks |
| **Interference** | Raising the right answer, lowering the wrong ones | Waves meeting |
| **Measurement** | On measuring it becomes 0 or 1 | The coin fell |
| **Decoherence** | Heat/noise **spoils** the qubit |  |
| **Error Correction** | Many **physical** qubits → 1 **logical** qubit |  |

- **SEI:** **S**uperposition (both) · **E**ntanglement (pair) · **I**nterference (filtering).
- **Shor = breaks (RSA); Grover = searches.** (G = Go and look!)
- Hubs: **"computing Bengaluru, communication Chennai, sensors Mumbai, materials Delhi".**
- **6,003 = DST; 10,372 = AI (MeitY).**
- **QKD = equipment, PQC = mathematics.**

### 12. [Spatial Computing: GIS, Digital Twin, AR/VR/MR](/ta-emerging-tech/spatial-computing)

|  | **Augmented Reality (AR)** | **Virtual Reality (VR)** | **Mixed Reality (MR)** |
|---|---|---|---|
| In simple words | Reality with something added | An unreal world | A mixed world |
| Real world | **Seen**, with digital things added on top | **Not at all** | Seen, and the digital thing **behaves with the real one** |
| Device | **Phone**, glasses | **Headset** (Meta Quest) | HoloLens, Apple Vision Pro |
| Example | **Pokémon Go**, Lenskart, Maps Live View | Flight training, games | A digital ball bounces off a **real table** |

- **A = Add; V = Vanish (the real world goes away); M = Mix (both play).**
- **The digital thing "touches" the real one → MR; only seen on top → AR.**
- **Only with live data is it a Digital Twin**, otherwise just a 3D Model.
- **Vector = lines; Raster = photo.**

### 13. [Edge Computing, Robotics, 5G/6G, Digital Identity](/ta-emerging-tech/edge-robotics-6g)

|  | **Edge** | **Fog** | **Cloud** |
|---|---|---|---|
| Where | On the device | Nearby gateway | Far data centre |
| Delay | **1–10 ms** | 10–50 ms | 50–200 ms |
| Power | Little | Medium | **Very large** |
| Example | Brakes of a car, a face in CCTV | A factory's server | Monthly report |

- **Quick decision → Edge; heavy calculation → Cloud.**
- **Actuator = muscle; End Effector = finger.**
- **5G has three: e-U-m; 6G = six.** (**6** uses in 6G!)
- **C-F-D: Central → Federated → Decentralised** = control moves from the government to the person.
- **RPA = a robot without a body.**

### 14. [Federated Learning and Privacy Enhancing Technologies](/ta-emerging-tech/federated-learning-pets)

|  | **Ordinary (Centralised) ML** | **Federated Learning** |
|---|---|---|
| What moves | **Data** | **Model** |
| Privacy | Less | **More** |
| Difficulty | Risk in one place | Slow, more communication, different data (**Non-IID**) |

- **Federated = the model travels; HE = calculate in the lock; SMPC = calculate together; ZKP = prove without telling; DP = noise; TEE = safe room.**
- **If you see "noise" → Differential Privacy. "calculation on encrypted data" → Homomorphic.**
- **P**seudo = **P**ossible to get back; **A**nonymous = **A**lways gone.
- 3 times for Encryption: **at rest, in transit, in use** — for **in use** HE and TEE.
