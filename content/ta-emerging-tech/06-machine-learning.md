---
title_gu: Machine Learning ના પાયા
title_en: "Machine Learning: Fundamentals, Learning Techniques and Overfitting"
section: ta-emerging-tech
order: 6
marks_weight: 6
---

## આ શું છે?
- **Machine Learning (ML, મશીન લર્નિંગ)** = કમ્પ્યુટરને નિયમ ન લખો, **ઉદાહરણ બતાવો**; તે જાતે ઢબ (pattern) શોધે.
- બાળકને કેરી ઓળખતાં શીખવવા જેવું: વ્યાખ્યા નથી આપતા, 20 કેરી બતાવીએ છીએ.

| | **સામાન્ય પ્રોગ્રામ** | **Machine Learning** |
|---|---|---|
| આપો | ડેટા + **નિયમ** | ડેટા + **જવાબ** |
| મળે | જવાબ | **નિયમ (model)** |

- શબ્દ: **Arthur Samuel**, 1959. **Feature** = લક્ષણ (ઘરનું ક્ષેત્રફળ); **Label** = સાચો જવાબ (કિંમત).

## નિયમ
### 1. શીખવાની રીતો (ખૂબ અગત્યનું)

| રીત | ડેટામાં જવાબ (label)? | કામ | ઉદાહરણ |
|---|---|---|---|
| **Supervised** (નિરીક્ષિત) | **હા** | **Classification** (વર્ગ), **Regression** (આંકડો) | સ્પામ? ઘરની કિંમત |
| **Unsupervised** (અનિરીક્ષિત) | **ના** | **Clustering**, Association, Dimensionality reduction | ગ્રાહકનાં જૂથ |
| **Semi-supervised** | થોડામાં | | થોડા X-ray પર નિદાન |
| **Reinforcement** (પ્રબલન) | **ઇનામ / સજા** | અનુભવથી | રમત, રોબોટ, self-driving |
| **Self-supervised** | ડેટા **પોતે** જવાબ બને | ખાલી શબ્દ પૂરે | **LLM** |

- યાદ: Supervised = **શિક્ષક** સાથે; Unsupervised = **જાતે**; Reinforcement = **કૂતરાને બિસ્કિટ** આપી શીખવવું.

### 2. Classification અને Regression

| | **Classification** | **Regression** |
|---|---|---|
| જવાબ | **વર્ગ** (હા/ના, A/B/C) | **સંખ્યા** |
| ઉદાહરણ | પાક બીમાર છે? | કાલનું તાપમાન કેટલું? |

### 3. Reinforcement ના શબ્દો
**Agent** (શીખનાર) → **Action** (કામ) → **Environment** → **Reward** (ઇનામ) → નવી **State**; નિયમાવલી = **Policy**. **Exploration** (નવું અજમાવો) સામે **Exploitation** (જાણીતું વાપરો).

### 4. ML નાં પગલાં
**1. પ્રશ્ન નક્કી → 2. ડેટા ભેગો → 3. સાફ → 4. Feature પસંદ → 5. તાલીમ (Train) → 6. ચકાસણી (Test) → 7. મૂકવું (Deploy) → 8. દેખરેખ.**

| ડેટાનો ભાગ | કામ | સામાન્ય |
|---|---|---|
| **Training** | શીખવું | 70–80% |
| **Validation** | સેટિંગ સુધારવું | 10–15% |
| **Test** | છેલ્લી **પરીક્ષા** — પહેલાં ન જોયેલો ડેટા | 10–20% |

- **K-fold Cross-validation:** ડેટાના K ભાગ; દર વખતે 1 ભાગ test, બાકીના train; K વાર; સરેરાશ.
- સમય જતાં દુનિયા બદલાય અને model ખોટું પડે = **Model / Data Drift** → ફરી તાલીમ.

### 5. Overfitting અને Underfitting (અગત્યનું)

| | **Underfitting** | **બરાબર** | **Overfitting** |
|---|---|---|---|
| ઉપમા | વાંચ્યું જ નહીં | સમજીને ભણ્યો | **ગોખ્યું** |
| Training માં | ખરાબ | સારું | **ખૂબ સારું** |
| Test માં | ખરાબ | સારું | **ખરાબ** |
| કારણ | મોડેલ બહુ સરળ | | બહુ જટિલ, ડેટા ઓછો |
| Bias / Variance | **High bias** | સંતુલન | **High variance** |

<svg viewBox="0 0 330 105" width="330" height="105" role="img" aria-label="Underfitting સીધી લીટી, બરાબર વળાંક, Overfitting દરેક બિંદુમાંથી પસાર">
  <g stroke="#94a3b8"><path d="M10 8V80H100" fill="none"/><path d="M120 8V80H210" fill="none"/><path d="M230 8V80H320" fill="none"/></g>
  <g fill="#065f46"><circle cx="20" cy="70" r="3"/><circle cx="38" cy="40" r="3"/><circle cx="55" cy="30" r="3"/><circle cx="72" cy="22" r="3"/><circle cx="90" cy="34" r="3"/><circle cx="130" cy="70" r="3"/><circle cx="148" cy="40" r="3"/><circle cx="165" cy="30" r="3"/><circle cx="182" cy="22" r="3"/><circle cx="200" cy="34" r="3"/><circle cx="240" cy="70" r="3"/><circle cx="258" cy="40" r="3"/><circle cx="275" cy="30" r="3"/><circle cx="292" cy="22" r="3"/><circle cx="310" cy="34" r="3"/></g>
  <g fill="none" stroke="#059669" stroke-width="2"><path d="M15 58L95 24"/><path d="M127 74Q165 0 205 34"/><path d="M240 70C246 20 252 70 258 40S269 12 275 30S286 44 292 22S303 8 310 34"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="55" y="97">Underfit</text><text x="165" y="97">બરાબર</text><text x="275" y="97">Overfit</text></g>
</svg>

**Overfitting ના ઉપાય:** વધુ ડેટા · સરળ મોડેલ · **Regularization** (L1 = Lasso, L2 = Ridge) · **Dropout** · **Early stopping** · Cross-validation.

**Bias–Variance tradeoff:** મોડેલ વધુ જટિલ → bias **ઘટે**, variance **વધે**. શ્રેષ્ઠ = વચ્ચે.

### 6. બીજા શબ્દો

| શબ્દ | અર્થ |
|---|---|
| **Epoch** | આખો training ડેટા **1 વાર** જોવો |
| **Batch** | એકસાથે કેટલા નમૂના |
| **Learning Rate** | દર વખતે કેટલું બદલવું |
| **Loss Function** | ભૂલ કેટલી |
| **Gradient Descent** | ભૂલ ઘટાડતાં-ઘટાડતાં **ઢાળ ઊતરવો** |
| **Hyperparameter** | આપણે પહેલેથી નક્કી કરીએ (K, learning rate) |
| **Transfer Learning** | એક કામ માટે શીખેલું મોડેલ **બીજા કામમાં** (થોડા ડેટાથી ચાલે) |

**સાધન:** scikit-learn, **TensorFlow** (Google), **PyTorch** (Meta એ બનાવ્યું), Keras, Pandas; ભાષા: **Python, R**.

## ટ્રિક
- **Label છે → Supervised; નથી → Unsupervised; ઇનામ → Reinforcement.** પ્રશ્નમાં આ શબ્દ શોધો.
- **જવાબ સંખ્યા → Regression; જવાબ નામ/વર્ગ → Classification.**
- **Training સારું + Test ખરાબ = Overfitting.** બંને ખરાબ = Underfitting.
- ફસામણી: **Logistic Regression** નામમાં Regression, કામ **Classification** નું.

## ઉદાહરણ
**ઉદાહરણ 1:** 1,000 રેકોર્ડ, 80:20 ભાગ. Test માં કેટલા? → **200**

**ઉદાહરણ 2:** 500 નમૂના, batch 50. 1 epoch માં કેટલી batch? → 500 ÷ 50 = **10**

**ઉદાહરણ 3:** Training 99%, Test 62%. → **Overfitting**

**ઉદાહરણ 4:** ખરીદીના ડેટા પરથી ગ્રાહકનાં જૂથ, label નથી. → **Unsupervised (Clustering)**

**ઉદાહરણ 5:** 5-fold: 1,000 નમૂના. દર વખતે train માં? → 4 ભાગ = **800**
