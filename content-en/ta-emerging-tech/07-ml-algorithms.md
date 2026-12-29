---
title_en: ML Algorithms, Neural Networks and Confusion Matrix
---

## What is it?
- **Algorithm** = a **method** of learning. As there are many ways to make dal, there are many ways of ML; the exam asks which for what.
- How good is the model? We measure it by a **Confusion Matrix** (a table of right and wrong).

## Rules
### 1. Table of Algorithms (learn by heart)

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

- **Ensemble:** **Bagging** (side by side, majority: Random Forest) and **Boosting** (one after another, corrects mistakes: AdaBoost, **XGBoost**).

### 2. Three easy examples
- **KNN (K = 3):** of the 3 houses nearest to a new neighbour, 2 are "farmer", 1 "trader" → **farmer**. Keep K **odd** so that votes are not equal.
- **K-Means (K = 2):** numbers 2, 4, 10, 12; starting centres 2 and 12 → groups {2, 4}, {10, 12} → new centres **3 and 11** → groups do not change → done. The right K: **Elbow Method**.
- **Decision Tree:** "Is it raining?" → yes → "Is there an umbrella?" → … to choose the questions: **Entropy / Information Gain** or **Gini Index**.

### 3. Neural Network
**Input layer → Hidden layers → Output layer**; modelled on brain cells. **Perceptron** = one cell (Rosenblatt, 1958).

| Word | Meaning |
|---|---|
| **Weight, Bias** | Importance of each connection |
| **Activation Function** | Does the cell turn on? — **ReLU, Sigmoid, Tanh, Softmax** (many classes) |
| **Backpropagation** | Sending the error **back** to correct the weights |

| Network | For what |
|---|---|
| **CNN** (Convolutional) | **Pictures** |
| **RNN / LSTM** | **Sequence**: text, sound, time |
| **GAN** | New pictures |
| **Transformer** | LLM |

### 4. Confusion Matrix (very important)

| | Predicted: **yes** | Predicted: **no** |
|---|---|---|
| Really: **yes** | **TP** = 40 | **FN** = 20 (missed) |
| Really: **no** | **FP** = 10 (false alarm) | **TN** = 130 |

| Measure | Formula | Above |
|---|---|---|
| **Accuracy** | (TP + TN) ÷ all | 170 ÷ 200 = **85%** |
| **Precision** | TP ÷ (TP + **FP**) | 40 ÷ 50 = **80%** |
| **Recall** (Sensitivity) | TP ÷ (TP + **FN**) | 40 ÷ 60 = **66.7%** |
| **Specificity** | TN ÷ (TN + FP) | 130 ÷ 140 ≈ **92.9%** |
| **F1 Score** | 2PR ÷ (P + R) | ≈ **72.7%** |

- **FP = Type I error** (false charge); **FN = Type II error** (the guilty one escaped).
- **Which when?** Checking for disease → **Recall** (no patient must be missed). Spam → **Precision** (useful mail must not go to spam).
- For **numbers (Regression)**: **MAE, MSE, RMSE, R²**. Another: **ROC–AUC** (1 = excellent, 0.5 = tossing a coin).

## Tricks
- **K-Means = Unsupervised; KNN = Supervised.** (Means → groups; **NN = Neighbours** → class.)
- **Precision = "of those it called yes, how many are right?"; Recall = "of those really yes, how many did it catch?"**
- **FP** in Precision, **FN** in Recall — "**P with P**".
- First letter (T/F) = was it right/wrong; second (P/N) = **what was predicted**.
- **CNN = Camera (pictures), RNN = Running (sequence).**

## Examples
**Example 1:** y = 2x + 5, x = 10. Predicted value? → 2(10) + 5 = **25**

**Example 2:** TP 90, FP 10. Precision? → 90 ÷ 100 = **90%**

**Example 3:** 990 of 1,000 are healthy. The model calls everyone "healthy". Accuracy? Recall? → Accuracy **99%**, but Recall **0%** — useless! (So do not look at Accuracy alone.)

**Example 4:** Which is unsupervised: SVM, Naive Bayes, **K-Means**, Decision Tree? → **K-Means**

**Example 5:** The person was ill, but the model said "no". → **FN**
