---
title_en: "Machine Learning: Fundamentals, Learning Techniques and Overfitting"
---

## What is it?
- **Machine Learning (ML)** = do not write rules for the computer, **show it examples**; it finds the pattern itself.
- Like teaching a child to know a mango: we do not give a definition, we show 20 mangoes.

| | **Ordinary program** | **Machine Learning** |
|---|---|---|
| Give | data + **rules** | data + **answers** |
| Get | Answers | **Rules (model)** |

- The term: **Arthur Samuel**, 1959. **Feature** = a property (area of a house); **Label** = the right answer (price).

## Rules
### 1. Ways of learning (very important)

| Way | Is the answer (label) in the data? | Work | Example |
|---|---|---|---|
| **Supervised** | **Yes** | **Classification** (class), **Regression** (number) | Spam? House price |
| **Unsupervised** | **No** | **Clustering**, Association, Dimensionality reduction | Groups of customers |
| **Semi-supervised** | In a few | | Diagnosis on a few X-rays |
| **Reinforcement** | **Reward / punishment** | From experience | Games, robots, self-driving |
| **Self-supervised** | The data **itself** becomes the answer | Fills the blank word | **LLM** |

- Remember: Supervised = with a **teacher**; Unsupervised = **by itself**; Reinforcement = teaching a **dog with biscuits**.

### 2. Classification and Regression

| | **Classification** | **Regression** |
|---|---|---|
| Answer | **Class** (yes/no, A/B/C) | **Number** |
| Example | Is the crop diseased? | What is tomorrow's temperature? |

### 3. Words of Reinforcement
**Agent** (learner) → **Action** (work) → **Environment** → **Reward** → new **State**; the set of rules = **Policy**. **Exploration** (try new) against **Exploitation** (use the known).

### 4. Steps of ML
**1. Fix the question → 2. Collect data → 3. Clean → 4. Choose Features → 5. Train → 6. Test → 7. Deploy → 8. Watch.**

| Part of data | What it does | Usual |
|---|---|---|
| **Training** | Learning | 70–80% |
| **Validation** | Improving the settings | 10–15% |
| **Test** | The last **exam** — data not seen before | 10–20% |

- **K-fold Cross-validation:** K parts of the data; each time 1 part is test, the rest train; K times; average.
- With time the world changes and the model goes wrong = **Model / Data Drift** → train again.

### 5. Overfitting and Underfitting (important)

| | **Underfitting** | **Right** | **Overfitting** |
|---|---|---|---|
| Like | Did not read at all | Studied with understanding | **Learnt by rote** |
| In Training | Bad | Good | **Very good** |
| In Test | Bad | Good | **Bad** |
| Reason | Model too simple | | Too complex, little data |
| Bias / Variance | **High bias** | Balance | **High variance** |

<svg viewBox="0 0 330 105" width="330" height="105" role="img" aria-label="Underfitting is a straight line, right is a curve, overfitting passes through every point">
  <g stroke="#94a3b8"><path d="M10 8V80H100" fill="none"/><path d="M120 8V80H210" fill="none"/><path d="M230 8V80H320" fill="none"/></g>
  <g fill="#065f46"><circle cx="20" cy="70" r="3"/><circle cx="38" cy="40" r="3"/><circle cx="55" cy="30" r="3"/><circle cx="72" cy="22" r="3"/><circle cx="90" cy="34" r="3"/><circle cx="130" cy="70" r="3"/><circle cx="148" cy="40" r="3"/><circle cx="165" cy="30" r="3"/><circle cx="182" cy="22" r="3"/><circle cx="200" cy="34" r="3"/><circle cx="240" cy="70" r="3"/><circle cx="258" cy="40" r="3"/><circle cx="275" cy="30" r="3"/><circle cx="292" cy="22" r="3"/><circle cx="310" cy="34" r="3"/></g>
  <g fill="none" stroke="#059669" stroke-width="2"><path d="M15 58L95 24"/><path d="M127 74Q165 0 205 34"/><path d="M240 70C246 20 252 70 258 40S269 12 275 30S286 44 292 22S303 8 310 34"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="55" y="97">Underfit</text><text x="165" y="97">Right</text><text x="275" y="97">Overfit</text></g>
</svg>

**Remedies for Overfitting:** more data · simpler model · **Regularization** (L1 = Lasso, L2 = Ridge) · **Dropout** · **Early stopping** · Cross-validation.

**Bias–Variance tradeoff:** more complex model → bias **falls**, variance **rises**. Best = in between.

### 6. Other words

| Word | Meaning |
|---|---|
| **Epoch** | Seeing the whole training data **once** (1 time) |
| **Batch** | How many samples together |
| **Learning Rate** | How much to change each time |
| **Loss Function** | How big the error is |
| **Gradient Descent** | **Going down the slope** to reduce the error |
| **Hyperparameter** | We fix it in advance (K, learning rate) |
| **Transfer Learning** | A model trained for one job used **in another job** (works with little data) |

**Tools:** scikit-learn, **TensorFlow** (Google), **PyTorch** (made by Meta), Keras, Pandas; languages: **Python, R**.

## Tricks
- **There is a Label → Supervised; none → Unsupervised; reward → Reinforcement.** Look for these words in the question.
- **Answer is a number → Regression; answer is a name/class → Classification.**
- **Training good + Test bad = Overfitting.** Both bad = Underfitting.
- Trap: **Logistic Regression** has Regression in its name but does **Classification**.

## Examples
**Example 1:** 1,000 records, split 80:20. How many in Test? → **200**

**Example 2:** 500 samples, batch 50. How many batches in 1 epoch? → 500 ÷ 50 = **10**

**Example 3:** Training 99%, Test 62%. → **Overfitting**

**Example 4:** Groups of customers from buying data, no label. → **Unsupervised (Clustering)**

**Example 5:** 5-fold: 1,000 samples. How many in train each time? → 4 parts = **800**
