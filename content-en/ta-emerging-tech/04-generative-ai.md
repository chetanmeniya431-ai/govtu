---
title_en: Generative AI, Large Language Models (LLMs), Transformer and RAG
---

## What is it?
- **Generative AI** = learns from old data and **makes new** things: text, pictures, sound, video, code.
- **LLM (Large Language Model)** = a model that learned by reading billions of sentences. Inside it does just one thing: **"which word comes next?"** Like the suggestion on a phone keyboard, but a billion times bigger.

| "The capital of Gujarat is ___" | Chance |
|---|---|
| **Gandhinagar** | 92% ✔ |
| Ahmedabad | 6% |
| Surat | 2% |

- That is why an LLM is **not always right** — it says what is **likely**, not what is checked.

## Rules
### 1. Discriminative and Generative

| | **Discriminative** | **Generative** |
|---|---|---|
| Work | **Recognises / classifies** | **Makes** |
| Question | "Is this a cat?" | "Make a picture of a cat" |

### 2. Design of the model

| | For what | Remember |
|---|---|---|
| **Transformer** (2017, Google; "Attention Is All You Need") | Text, LLM | **Self-attention** = which word is related to which |
| **Diffusion** | **Pictures** (Stable Diffusion, DALL·E, Midjourney) | noise → picture |
| **GAN** (2014, Ian Goodfellow) | Pictures, deepfake | **Generator (thief) against Discriminator (police)** |
| **VAE** | Pictures, compressing | Encoder–Decoder |

- **GPT = Generative Pre-trained Transformer.** · **BERT** (Google, 2018) = for understanding, encoder.

### 3. Words of LLM (very important)

| Word | Meaning |
|---|---|
| **Token** | A piece of text; in English ≈ ¾ of a word |
| **Parameters** | Learned numbers (in billions: 7B, 70B) |
| **Context Window** | How many tokens it can remember at a time |
| **Temperature** | Low = exact; high = creative |
| **Embedding** | Turning meaning **into numbers** |
| **Multimodal** | Text + pictures + sound |
| **SLM** | Small Language Model — on a phone/small machine |

**3 steps of training:** **Pre-training** (reads the internet) → **Fine-tuning** (teach a special job) → **RLHF** (Reinforcement Learning from **Human Feedback** — a person chooses the good answer).

### 4. Known models

| Model | Whose |
|---|---|
| **GPT / ChatGPT** | OpenAI |
| **Gemini** | Google |
| **Claude** | Anthropic |
| **Llama** | Meta (open-weight) |
| **Copilot** | Microsoft (assistant) |
| **DeepSeek, Qwen** | China |
| **Sarvam, BharatGen, Krutrim** | **India** |

### 5. Limits (important)

| Limit | Meaning |
|---|---|
| **Hallucination** | **Wrong, but with confidence** — shows a law/book that does not exist |
| **Knowledge Cut-off** | Does not know events after training |
| **Bias** | The bias of the data |
| **Privacy** | What you write may go out |
| **Copyright** | Others' text/pictures |
| **Cost, power** | GPU, water |

### 6. RAG — a remedy to reduce hallucination
**RAG = Retrieval-Augmented Generation**: first **searches in your documents**, then answers from them — an **open-book exam**.

| | **RAG** | **Fine-tuning** |
|---|---|---|
| What changes | **Information** (from outside) | The **model** itself |
| New information | Change the document — at once | Train again |
| Cost | Less | More |
| Example | Answers from GRs | Government style of language |

Steps: document → pieces (chunk) → embedding → **Vector Database** → pieces that match the question → LLM → answer **with the source**.

### 7. Use in government and responsibility
- **Uses:** summary of applications, translation, chatbot for citizens, drafts, code.
- **Do not:** put secret files or Aadhaar numbers in a public chatbot · use an answer **without checking** · **say** that it is made by AI · the last decision is a **person's**.

## Tricks
- **T in GPT = Transformer.** · **GAN = thief and police.** · **Diffusion = a picture out of fog.**
- **Hallucination = wrong with confidence.** Remedy → **RAG** + a person's check.
- **RAG = open the book; Fine-tuning = study again.**
- Count tokens: words ÷ 0.75.

## Examples
**Example 1:** 1,500 English words ≈ how many tokens? → 1500 ÷ 0.75 = **2,000**

**Example 2:** AI gave a GR number that does not exist. → **Hallucination**

**Example 3:** A chatbot answering from rules that change daily. RAG or Fine-tuning? → **RAG**

**Example 4:** The answer must be the same and exact each time. Temperature? → **Low (near 0)**

**Example 5:** What is "Attention Is All You Need" about? → **Transformer** (2017)
