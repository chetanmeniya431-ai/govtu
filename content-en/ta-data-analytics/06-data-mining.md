---
title_en: "Data Mining: Basics and Techniques"
---

## What is it?
- **Data Mining** = finding **hidden Patterns** in large data — like getting gold from a mine: tonnes of soil, a little gold.
- A famous story: a supermarket saw that "those who buy **bread** also buy **butter**" → put them close together = **Association Rule**.
- **KDD (Knowledge Discovery in Databases)** = the whole process; Data Mining is **one step** of it.

## Rules
### 1. Steps of KDD (order is asked)
**Data Cleaning → Integration → Selection → Transformation → Data Mining → Pattern Evaluation → Knowledge Presentation**

- In words: clean → combine → select → shape → **mine** → evaluate → present.

### 2. Main techniques (important)

| Technique | What it does | Learning | Algorithm | Example |
|---|---|---|---|---|
| **Classification** | Puts into a **fixed class** | Supervised | Decision Tree, Naive Bayes, SVM, k-NN | Spam / Not spam; will the loan be repaid? |
| **Regression** | Estimates a **number** | Supervised | Linear regression | House price |
| **Clustering** | Groups **similar** ones by itself | **Unsupervised** | **K-Means**, DBSCAN, Hierarchical | Groups of customers |
| **Association** | The rule of "come together" | Unsupervised | **Apriori, FP-Growth** | Market Basket |
| **Anomaly / Outlier Detection** | The **unusual** | | Isolation Forest | Card fraud |
| **Sequential pattern** | In order | | GSP | phone → cover → charger |
| Summarization | In short | | | Report |

- **Predictive**: Classification, Regression · **Descriptive**: Clustering, Association.
- **Classification vs Clustering:** in Classification the **classes are known already** (label); in Clustering they are **not known**.

### 3. Maths of an Association Rule (asked)
Rule **A → B**:

| Measure | Formula | Meaning |
|---|---|---|
| **Support** | (A and B together) ÷ total | How common |
| **Confidence** | (A and B together) ÷ (A) | Chance of B if there is A |
| **Lift** | Confidence ÷ Support(B) | **>1** a true relation, **=1** independent, **<1** opposite |

- **Rule of Apriori:** **all subsets** of a frequent group are frequent too (the reverse: a subset is rare → leave the larger group).

### 4. K-Means (4 steps)
1. Choose k centres → 2. put each point with the **nearest** centre → 3. new centre = **average** of the group → 4. until nothing changes.
- How big should k be? → **Elbow method**.
- **k-NN is different:** Supervised, class by the **votes** of the k nearest neighbours. How good is a model → [Confusion Matrix, Precision, Recall](/ta-emerging-tech/ml-algorithms).

### 5. Where Data Mining is used, and difficulties
- **Where:** fraud (bank), tax evasion, health, CRM, education. · **Difficulties:** bad data ("**Garbage In, Garbage Out**"), **privacy**, **Overfitting**.
- Tools: **WEKA, RapidMiner, Orange, KNIME**, Python Scikit-learn, R.
- **Text mining** (text), **Web mining** (Content, Structure, Usage), **Process mining** (a process from logs).

## Tricks
- **Class-ification = the Class is there already; Clust-ering = the crowd forms by itself.**
- **Confidence = "of those who took A, how many took B".** The divisor below is **A** (the left).
- KDD order: **"C-I-S-T-M-E-P"**.
- "Market Basket" → **Association / Apriori**.

## Examples
**Example 1:** 5 bills: {milk, bread, butter}, {bread, butter}, {milk, bread}, {milk, butter}, {bread, butter, jam}. Rule **bread → butter**?
- Together = 3 bills → **Support = 3/5 = 60%** · bread = 4 bills → **Confidence = 3/4 = 75%**
- butter = 4/5 = 80% → **Lift = 75/80 = 0.94** (< 1 → it does not really help!)

**Example 2 (K-Means, k = 2):** 2, 3, 4, 10, 11, 12; starting centres 2 and 10.
- Groups {2, 3, 4}, {10, 11, 12} → new centres **3 and 11** (no change after that)

**Example 3:** To put an applicant in "approved / rejected" from 10,000 old decisions. → **Classification**

**Example 4:** Farmers into 4 groups by similarity, without labels. → **Clustering**
