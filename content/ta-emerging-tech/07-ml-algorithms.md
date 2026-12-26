---
title_gu: ML Algorithms અને Confusion Matrix
title_en: ML Algorithms, Neural Networks and Confusion Matrix
section: ta-emerging-tech
order: 7
marks_weight: 6
---

## આ શું છે?
- **Algorithm (અલ્ગોરિધમ)** = શીખવાની **રીત**. જેમ દાળ બનાવવાની ઘણી રીત, તેમ ML ની ઘણી રીત; કયા કામે કઈ, એ પરીક્ષામાં પૂછાય.
- મોડેલ કેટલું સારું? તે **Confusion Matrix** (સાચા-ખોટાનું કોષ્ટક) થી માપીએ.

## નિયમ
### 1. Algorithm નું કોષ્ટક (ગોખો)

| Algorithm | પ્રકાર | એક લીટીમાં |
|---|---|---|
| **Linear Regression** | Supervised, આંકડો | **સીધી લીટી** y = mx + c |
| **Logistic Regression** | Supervised, **વર્ગ** | હા/ના ની સંભાવના (0–1), **Sigmoid** |
| **Decision Tree** | Supervised | **હા/ના સવાલ** નું ઝાડ |
| **Random Forest** | Supervised | **ઘણાં** Decision Tree, **બહુમતી** |
| **KNN** (K-Nearest Neighbours) | Supervised | નજીકના **K પાડોશી** જેવું |
| **SVM** (Support Vector Machine) | Supervised | બે વર્ગ વચ્ચે **સૌથી પહોળો રસ્તો** (margin, hyperplane) |
| **Naive Bayes** | Supervised | **સંભાવના**; સ્પામ ફિલ્ટર |
| **K-Means** | **Unsupervised** | K જૂથ, **કેન્દ્ર (centroid)** |
| **Hierarchical, DBSCAN** | Unsupervised | જૂથનું ઝાડ / ઘનતા |
| **Apriori** | Unsupervised | સાથે ખરીદાતી વસ્તુ (Association) |
| **PCA** | Unsupervised | ઘણાં લક્ષણ → **થોડાં** |
| **Q-Learning** | Reinforcement | ઇનામથી |

- **Ensemble:** **Bagging** (સાથે-સાથે, બહુમતી: Random Forest) અને **Boosting** (એક પછી એક, ભૂલ સુધારે: AdaBoost, **XGBoost**).

### 2. ત્રણ સહેલાં ઉદાહરણ
- **KNN (K = 3):** નવા પાડોશીના સૌથી નજીકના 3 ઘરમાંથી 2 "ખેડૂત", 1 "વેપારી" → **ખેડૂત**. K **વિષમ** રાખો જેથી સરખા મત ન થાય.
- **K-Means (K = 2):** આંકડા 2, 4, 10, 12; શરૂનાં કેન્દ્ર 2 અને 12 → જૂથ {2, 4}, {10, 12} → નવાં કેન્દ્ર **3 અને 11** → જૂથ બદલાતાં નથી → પૂરું. યોગ્ય K: **Elbow Method**.
- **Decision Tree:** "વરસાદ છે?" → હા → "છત્રી છે?" → … સવાલ પસંદ કરવા **Entropy / Information Gain** કે **Gini Index**.

### 3. Neural Network (ન્યુરલ નેટવર્ક)
**Input layer → Hidden layers → Output layer**; મગજના કોષ પરથી. **Perceptron** = એક કોષ (Rosenblatt, 1958).

| શબ્દ | અર્થ |
|---|---|
| **Weight, Bias** | દરેક જોડાણનું મહત્ત્વ |
| **Activation Function** | કોષ ચાલુ થાય? — **ReLU, Sigmoid, Tanh, Softmax** (ઘણા વર્ગ) |
| **Backpropagation** | ભૂલ **પાછળ** મોકલી weight સુધારવા |

| Network | શેના માટે |
|---|---|
| **CNN** (Convolutional) | **ચિત્ર** |
| **RNN / LSTM** | **ક્રમ**: લખાણ, અવાજ, સમય |
| **GAN** | નવું ચિત્ર |
| **Transformer** | LLM |

### 4. Confusion Matrix (ખૂબ અગત્યનું)

| | ભાખ્યું: **હા** | ભાખ્યું: **ના** |
|---|---|---|
| હકીકત: **હા** | **TP** = 40 | **FN** = 20 (ચૂક્યા) |
| હકીકત: **ના** | **FP** = 10 (ખોટી ચેતવણી) | **TN** = 130 |

| માપ | સૂત્ર | ઉપરનું |
|---|---|---|
| **Accuracy** | (TP + TN) ÷ બધા | 170 ÷ 200 = **85%** |
| **Precision** | TP ÷ (TP + **FP**) | 40 ÷ 50 = **80%** |
| **Recall** (Sensitivity) | TP ÷ (TP + **FN**) | 40 ÷ 60 = **66.7%** |
| **Specificity** | TN ÷ (TN + FP) | 130 ÷ 140 ≈ **92.9%** |
| **F1 Score** | 2PR ÷ (P + R) | ≈ **72.7%** |

- **FP = Type I ભૂલ** (ખોટો આરોપ); **FN = Type II ભૂલ** (ગુનેગાર છૂટ્યો).
- **ક્યારે કયું?** રોગની તપાસ → **Recall** (દર્દી છૂટવો ન જોઈએ). સ્પામ → **Precision** (કામનો મેઇલ સ્પામમાં ન જાય).
- **આંકડા (Regression)** માટે: **MAE, MSE, RMSE, R²**. બીજું: **ROC–AUC** (1 = ઉત્તમ, 0.5 = સિક્કો ઉછાળવો).

## ટ્રિક
- **K-Means = Unsupervised; KNN = Supervised.** (Means → જૂથ; **NN = Neighbours** → વર્ગ.)
- **Precision = "હા કહ્યું તેમાંથી કેટલા સાચા?"; Recall = "ખરેખર હા હતા તેમાંથી કેટલા પકડ્યા?"**
- Precision માં **FP**, Recall માં **FN** — "**P સાથે P**".
- પહેલો અક્ષર (T/F) = સાચું/ખોટું પડ્યું; બીજો (P/N) = **ભાખ્યું શું**.
- **CNN = Camera (ચિત્ર), RNN = Running (ક્રમ).**

## ઉદાહરણ
**ઉદાહરણ 1:** y = 2x + 5, x = 10. ભાખેલી કિંમત? → 2(10) + 5 = **25**

**ઉદાહરણ 2:** TP 90, FP 10. Precision? → 90 ÷ 100 = **90%**

**ઉદાહરણ 3:** 1,000 માંથી 990 સ્વસ્થ. મોડેલ બધાને "સ્વસ્થ" કહે. Accuracy? Recall? → Accuracy **99%**, પણ Recall **0%** — નકામું! (તેથી ફક્ત Accuracy ન જુઓ.)

**ઉદાહરણ 4:** કયું unsupervised: SVM, Naive Bayes, **K-Means**, Decision Tree? → **K-Means**

**ઉદાહરણ 5:** રોગી હતો, પણ મોડેલે "નથી" કહ્યું. → **FN**
