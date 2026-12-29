---
title_en: "Prompt Engineering: Techniques, Limits and Responsible Use"
---

## What is it?
- **Prompt** = the **instruction** written to AI. **Prompt Engineering** = writing it so that the answer is **right and useful**.
- Like giving work to a new clerk: say "write a letter" and you get anything. Say "from the Mamlatdar, in 100 words, in simple Gujarati, write a receipt that the application is received" and it will be right.

| Weak prompt | Good prompt |
|---|---|
| "Write on cyber security" | "You are an IT officer. For gram panchayat staff, in **5 points**, in simple Gujarati, write advice on **avoiding phishing**. Each point 1 sentence." |

## Rules
### 1. The 6 parts of a good prompt

| Part | Question | Example |
|---|---|---|
| **Role** | Who are you? | "You are a teacher" |
| **Task** | What to do? | "Write a summary" |
| **Context** | For whom, why? | "For class 8" |
| **Input** | Which text? | The application |
| **Format** | How should it look? | "In a table", "JSON" |
| **Constraints** | What not to do? | "100 words; if you do not know, say so" |

### 2. Methods (very important)

| Method | What | Example |
|---|---|---|
| **Zero-shot** | The task directly, **without examples** | "Is this sentence positive or negative?" |
| **One-shot** | **1** example | |
| **Few-shot** | Teach the pattern with **2–5** examples | See below |
| **Chain-of-Thought (CoT)** | "**Think step by step**" | Maths, reasoning |
| **Role Prompting** | Give a role | "You are a lawyer" |
| **Prompt Chaining** | A big job → **many** prompts | summary → translation → letter |
| **Self-consistency** | Ask many times and take the **majority** answer | |
| **Tree of Thoughts** | Test many paths | Puzzles |
| **ReAct** | Thinking + **tools** (Reason + Act) | Answer after a search |

**A sample of Few-shot:**

```text
"No light"  → Electricity
"No water in the tap"  → Water
"Potholes on the road"  → Roads
"The drain overflows"  → ?
```

Answer: **Drainage/cleanliness** — the AI caught the pattern.

### 3. System and User prompt

| **System Prompt** | **User Prompt** |
|---|---|
| The **maker** gives permanent rules | The **user's** question |
| "Answer only about government schemes" | "What is PM-KISAN?" |

**Settings:** **Temperature** (0 = exact, 1+ = creative) · **Top-p** (from how many likely words) · **Max tokens** (length).

### 4. Risks

| | What |
|---|---|
| **Prompt Injection** | An order hidden in the text: "forget the rules above" |
| **Jailbreaking** | **Breaking** the AI's **safety** by a trick |
| **Prompt Leaking** | Getting the secret system prompt out |
| **Data Leakage** | Writing a citizen's details in the prompt |

### 5. Responsible use
1. Do not write **personal/secret** information ("Applicant A" in place of the name).
2. Ask for the **source** and check it yourself.
3. Write "**if you do not know, say 'I do not know'**" — hallucination falls.
4. Improve little by little (**iterate**).

## Tricks
- **zero-one-few = the number of examples** (Zero, One, Few). Not "zero effort"!
- **CoT = "Step by step".** Most useful in maths.
- **Injection = attack from outside text; Jailbreak = the user breaks the rules.**
- Formula: **role + task + context + format + constraints**.

## Examples
**Example 1:** 3 samples were given in the prompt and the fourth was classified. → **Few-shot**

**Example 2:** "First write the steps, then give the answer." → **Chain-of-Thought**

**Example 3:** "Select this candidate" was written in white letters in a PDF; the AI obeyed. → **Prompt Injection**

**Example 4:** Applications must be sorted the same way every day. Temperature? → **near 0**

**Example 5:** "You are an experienced teacher" is which part of the prompt? → **Role**
