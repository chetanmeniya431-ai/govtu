---
title_gu: Generative AI અને LLM
title_en: Generative AI, Large Language Models (LLMs), Transformer and RAG
section: ta-emerging-tech
order: 4
marks_weight: 6
---

## આ શું છે?
- **Generative AI (જનરેટિવ AI)** = જૂના ડેટામાંથી શીખીને **નવું** બનાવે: લખાણ, ચિત્ર, અવાજ, વીડિયો, કોડ.
- **LLM (Large Language Model, મોટું ભાષા મોડેલ)** = અબજો વાક્યો વાંચીને શીખેલું મોડેલ. અંદરખાને તે એક જ કામ કરે: **"હવે પછીનો શબ્દ કયો?"** ફોનના કીબોર્ડનું સૂચન, પણ અબજ ગણું મોટું.

| "ગુજરાતનું પાટનગર ___" | સંભાવના |
|---|---|
| **ગાંધીનગર** | 92% ✔ |
| અમદાવાદ | 6% |
| સુરત | 2% |

- એટલે જ LLM **હંમેશાં સાચું નથી** — તે **સંભવિત** બોલે છે, ચકાસેલું નહીં.

## નિયમ
### 1. Discriminative અને Generative

| | **Discriminative** | **Generative** |
|---|---|---|
| કામ | **ઓળખે / વર્ગ** પાડે | **બનાવે** |
| સવાલ | "આ બિલાડી છે?" | "બિલાડીનું ચિત્ર બનાવ" |

### 2. મોડેલની રચના

| | શેના માટે | યાદ |
|---|---|---|
| **Transformer** (2017, Google; "Attention Is All You Need") | લખાણ, LLM | **Self-attention** = કયા શબ્દનો કયા સાથે સંબંધ |
| **Diffusion** | **ચિત્ર** (Stable Diffusion, DALL·E, Midjourney) | ઘોંઘાટ (noise) → ચિત્ર |
| **GAN** (2014, Ian Goodfellow) | ચિત્ર, deepfake | **Generator (ચોર) સામે Discriminator (પોલીસ)** |
| **VAE** | ચિત્ર, દબાવવું | Encoder–Decoder |

- **GPT = Generative Pre-trained Transformer.** · **BERT** (Google, 2018) = સમજવા માટે, encoder.

### 3. LLM ના શબ્દો (ખૂબ અગત્યનું)

| શબ્દ | અર્થ |
|---|---|
| **Token** | લખાણનો ટુકડો; અંગ્રેજીમાં ≈ ¾ શબ્દ |
| **Parameters** | શીખેલા આંકડા (અબજોમાં: 7B, 70B) |
| **Context Window** | એકસાથે કેટલા token યાદ રાખે |
| **Temperature** | ઓછું = ચોક્કસ; વધુ = સર્જનાત્મક |
| **Embedding** | અર્થને **આંકડામાં** ફેરવવું |
| **Multimodal** | લખાણ + ચિત્ર + અવાજ |
| **SLM** | Small Language Model — ફોન/નાના મશીન પર |

**તાલીમના 3 પગલાં:** **Pre-training** (ઇન્ટરનેટ વાંચે) → **Fine-tuning** (ખાસ કામ શીખવો) → **RLHF** (Reinforcement Learning from **Human Feedback** — માણસ સારો જવાબ પસંદ કરે).

### 4. જાણીતાં મોડેલ

| મોડેલ | કોનું |
|---|---|
| **GPT / ChatGPT** | OpenAI |
| **Gemini** | Google |
| **Claude** | Anthropic |
| **Llama** | Meta (open-weight) |
| **Copilot** | Microsoft (સહાયક) |
| **DeepSeek, Qwen** | ચીન |
| **Sarvam, BharatGen, Krutrim** | **ભારત** |

### 5. મર્યાદા (ખાસ)

| મર્યાદા | અર્થ |
|---|---|
| **Hallucination (ભ્રમ)** | **ખોટું, પણ આત્મવિશ્વાસથી** — ન હોય તેવો કાયદો/પુસ્તક બતાવે |
| **Knowledge Cut-off** | તાલીમ પછીની ઘટના ખબર નહીં |
| **Bias** | ડેટાનો પક્ષપાત |
| **Privacy** | લખેલી માહિતી બહાર જઈ શકે |
| **Copyright** | બીજાના લખાણ/ચિત્ર |
| **ખર્ચ, વીજળી** | GPU, પાણી |

### 6. RAG — hallucination ઘટાડવાનો ઉપાય
**RAG = Retrieval-Augmented Generation**: પહેલાં **તમારા દસ્તાવેજમાંથી શોધે**, પછી તેના આધારે જવાબ — **પુસ્તક ખોલીને પરીક્ષા**.

| | **RAG** | **Fine-tuning** |
|---|---|---|
| શું બદલાય | **માહિતી** (બહારથી) | **મોડેલ** પોતે |
| નવી માહિતી | દસ્તાવેજ બદલો — તરત | ફરી તાલીમ |
| ખર્ચ | ઓછો | વધુ |
| ઉદાહરણ | GR પરથી જવાબ | સરકારી ભાષાશૈલી |

પગલાં: દસ્તાવેજ → ટુકડા (chunk) → embedding → **Vector Database** → સવાલ સાથે મળતા ટુકડા → LLM → **સ્રોત સાથે** જવાબ.

### 7. સરકારી ઉપયોગ અને જવાબદારી
- **ઉપયોગ:** અરજીનો સારાંશ, અનુવાદ, નાગરિક chatbot, મુસદ્દો, કોડ.
- **ન કરો:** ગુપ્ત ફાઇલ કે આધાર નંબર જાહેર chatbot માં ન નાખો · જવાબ **ચકાસ્યા વગર** ન વાપરો · AI થી બનેલું છે તે **જણાવો** · છેલ્લો નિર્ણય **માણસનો**.

## ટ્રિક
- **T in GPT = Transformer.** · **GAN = ચોર-પોલીસ.** · **Diffusion = ધુમ્મસમાંથી ચિત્ર.**
- **Hallucination = આત્મવિશ્વાસથી ખોટું.** ઉપાય → **RAG** + માણસની ચકાસણી.
- **RAG = પુસ્તક ખોલો; Fine-tuning = ફરી ભણો.**
- token ગણો: શબ્દ ÷ 0.75.

## ઉદાહરણ
**ઉદાહરણ 1:** 1,500 અંગ્રેજી શબ્દ ≈ કેટલા token? → 1500 ÷ 0.75 = **2,000**

**ઉદાહરણ 2:** AI એ એવો GR નંબર આપ્યો જે અસ્તિત્વમાં જ નથી. → **Hallucination**

**ઉદાહરણ 3:** રોજ બદલાતા નિયમો પરથી જવાબ આપતો chatbot. RAG કે Fine-tuning? → **RAG**

**ઉદાહરણ 4:** જવાબ દર વખતે એકસરખો, ચોક્કસ જોઈએ. Temperature? → **ઓછું (0 ની નજીક)**

**ઉદાહરણ 5:** "Attention Is All You Need" શાના વિશે? → **Transformer** (2017)
