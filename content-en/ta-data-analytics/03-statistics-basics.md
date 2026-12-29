---
title_en: Basic Statistical Measures
---

## What is it?
- Explaining many numbers by **one or two numbers** = **Statistics**.
- **Mean (average)** = how much each gets if all is shared equally · **Median** = the **middle** one after arranging · **Mode** = the one that comes **most often**.
- **Standard Deviation** = **how scattered** the numbers are from the mean. Two classes have mean 50 — in one all got 48–52, in the other 10 and 90. SD shows the difference.

## Rules
### 1. Measures of the centre (Central Tendency)

| | Formula | When good | Effect of an Outlier |
|---|---|---|---|
| **Mean** | Σx ÷ n | Normal data | **A lot** |
| **Median** | Arrange; n odd → the (n+1)/2 th; even → average of the middle two | **Income, house price** | **None** |
| **Mode** | Most often | **Names / types** (shoe size) | None |

- **Weighted mean** = Σ(w × x) ÷ Σw · **Relation (in mildly skewed data):** **Mode ≈ 3 Median − 2 Mean**.
- **Skewness:** pulled to the right (Positive) → **Mean > Median > Mode**; to the left → the reverse; even (Normal) → all three are **equal**.

### 2. Measures of spread (Dispersion)

| | Formula |
|---|---|
| **Range** | largest − smallest |
| **Variance (σ²)** | Σ(x − mean)² ÷ n |
| **Standard Deviation (σ)** | **√Variance** — in the original unit |
| **IQR** | Q3 − Q1 (the middle 50%) |
| **CV** (Coefficient of Variation) | SD ÷ Mean × 100 — to compare different units |

- For a Sample use **n − 1** instead of n (Bessel).
- **Population** = all people · **Sample** = a few of them. Ways to choose: **Random** (lottery) · **Stratified** (some from each group) · **Systematic** (every 10th) · **Cluster** (choose whole villages) · **Convenience** (whoever is found — biased).
- **Percentile:** 90th percentile = 90% of people are **below** you. **Q1 = 25th, median = 50th, Q3 = 75th**.
- **Add k to each:** Mean + k, **SD the same**. **Multiply each by k:** Mean × k, SD × |k|, Variance × k².

### 3. Normal Distribution (bell shape)
- **68 – 95 – 99.7 rule:** **68%** within Mean ± 1σ, **95%** within ± 2σ, **99.7%** within ± 3σ.
- **Z-score = (x − mean) ÷ SD** = how many SDs away from the mean. |z| > 3 → usually an **Outlier**.
- **Outlier (IQR method):** smaller than Q1 − 1.5 × IQR or larger than Q3 + 1.5 × IQR.
- **Kurtosis** = how **pointed** the curve is and how heavy its ends (Normal = 3); **Skewness** = to which side it leans.

### 4. Correlation
- **r = −1 to +1**. +1 = rise together, −1 = one rises and the other falls, **0 = no straight-line relation**. **Correlation ≠ Causation**.
- **Regression** = estimating one from the other: **y = a + bx**.

### 5. Hypothesis testing (names only)
- **H₀ (Null)** = "no difference" · **p-value < 0.05** → reject H₀ · **Type I error** = rejecting a true H₀ (False alarm) · **Type II** = accepting a false H₀ (a miss).

## Tricks
- **M-M-M:** Mean = **share equally**, Median = **middle**, Mode = **most in fashion**.
- A crorepati comes to the village → the Mean jumps, **the Median stays**. "Income of an ordinary person" → **Median**.
- SD quickly: difference → square → average → square root (**"D-S-A-R"**).
- All numbers equal → SD = **0**.

## Examples
**Example 1:** 4, 8, 6, 5, 3, 7, 8, 9, 4, 6 → arrange: 3, 4, 4, 5, 6, 6, 7, 8, 8, 9
- Mean = 60 ÷ 10 = **6** · Median = (6 + 6) ÷ 2 = **6** · Mode = **4, 6, 8** (three) · Range = **6**

**Example 2 (SD):** 2, 4, 4, 4, 5, 5, 7, 9. Mean = 40 ÷ 8 = 5
- Squares of differences: 9, 1, 1, 1, 0, 0, 4, 16 → 32 ÷ 8 = 4 (Variance) → SD = **2**

**Example 3 (Z-score):** Mean 70, SD 10, Reena got 85. z? → 15 ÷ 10 = **1.5**

**Example 4:** The mean of 10 numbers is 20, SD 4. 5 is added to each, then each is doubled (× 2). → Mean = (20 + 5) × 2 = **50**, SD = 4 × 2 = **8**

**Example 5:** Class A: mean 50, SD 15; class B: mean 40, SD 8. Which is more uniform? → CV: 30% and **20%** → **B**
