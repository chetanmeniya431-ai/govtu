---
title_gu: સોફ્ટવેર ટેસ્ટિંગ (Testing)
title_en: Software Testing
section: ta-software-eng
order: 7
marks_weight: 4
---

## આ શું છે?
- **Testing (ટેસ્ટિંગ)** = સોફ્ટવેર ચલાવીને **ભૂલ શોધવી**. નવી ગાડી ખરીદતાં પહેલાં ચલાવી જોઈએ તેમ.
- **Error (ભૂલ)** — માણસ કરે → **Defect / Bug (ખામી)** — કોડમાં રહે → **Failure (નિષ્ફળતા)** — ચલાવતાં દેખાય.
- "Testing બતાવી શકે કે ભૂલ **છે**; ભૂલ **નથી** એ સાબિત ન કરી શકે." — **ડાઇક્સ્ટ્રા (Dijkstra)**.

## નિયમ
### 1. ટેસ્ટિંગના સ્તર (Levels) — આ ક્રમમાં

| સ્તર | શું ચકાસે | કોણ |
|---|---|---|
| **Unit** | એક ફંક્શન / class | Developer (JUnit, PyTest) |
| **Integration** | module **જોડ્યા પછી** | Developer / Tester |
| **System** | આખી સિસ્ટમ | Tester |
| **Acceptance (UAT)** | ગ્રાહકને જોઈતું છે? | **ગ્રાહક** |

- **Alpha** = કંપનીની અંદર · **Beta** = બહારના થોડા વાપરનાર, તેમના મશીન પર.
- **Integration ની રીત:** **Top-down** → નીચેના ન બનેલા માટે **Stub** (ખોટો જવાબ આપે) · **Bottom-up** → ઉપરના માટે **Driver** (બોલાવે) · Sandwich · **Big bang** (બધું એકસાથે).

### 2. Black box vs White box (સૌથી વધુ પૂછાય)

| | **Black box** | **White box (Glass / Clear box)** |
|---|---|---|
| કોડ જુએ? | **ના** — ફક્ત input-output | **હા** — અંદરનો કોડ |
| કોણ | Tester | Developer |
| આધાર | SRS | કોડનું માળખું |
| રીત | **Equivalence Partitioning, Boundary Value Analysis, Decision table, State transition** | **Statement, Branch, Condition, Path coverage** |

- **Grey box** = થોડું જાણીને (API, database).
- **BVA:** 18–60 ઉંમર → **17, 18, 19, 59, 60, 61** ચકાસો (ભૂલ મોટેભાગે **સીમા પર**).
- **EP:** 3 વર્ગ — <18 (અમાન્ય), 18–60 (માન્ય), >60 (અમાન્ય); દરેકમાંથી એક.
- **Coverage મજબૂતી:** Path > Condition/Branch > Statement. **100% branch → 100% statement** (ઊલટું નહીં).

### 3. બીજા પ્રકાર

| પ્રકાર | એક લાઇન |
|---|---|
| **Regression** | ફેરફાર પછી **જૂનું** બગડ્યું તો નથી? |
| **Smoke** | build ચાલે છે? (મોટું-મોટું) |
| **Sanity** | આ ભૂલ સુધરી? (નાનું, ચોક્કસ) |
| **Load / Stress / Soak / Spike** | અપેક્ષિત ભાર / મર્યાદાથી વધુ / લાંબો સમય / અચાનક |
| **Security / Penetration** | હેક થાય? |
| **Usability, Compatibility** | સહેલું? બધા બ્રાઉઝરમાં? |
| **Retesting** | એ જ ભૂલ ફરી ચકાસવી |
| **Exploratory** | લખેલા test case વગર, શીખતાં-શીખતાં તપાસ |
| **Mutation** | કોડમાં **જાણી જોઈને** નાની ભૂલ મૂકો — test પકડે છે? |

- **Test plan** = શું, કોણ, ક્યારે ચકાસશે · **Test case** = input + પગલાં + **અપેક્ષિત પરિણામ** · **Test suite** = ઘણા test case નો સમૂહ.

### 4. Bug Life Cycle
**New → Assigned → Open → Fixed → Retest → Verified → Closed** (ન સુધરે → **Reopen**; બીજા: Rejected, Duplicate, Deferred).
- **Severity** = સિસ્ટમ પર **અસર** · **Priority** = **ક્યારે** સુધારવું. હોમપેજ પર વિભાગનું નામ ખોટું → **Low severity, High priority**.

### 5. Automation અને TDD
- Tools: **Selenium, Cypress** (વેબ), **JUnit** (Java), **Postman** (API), **JMeter** (load), Appium (મોબાઇલ).
- **TDD (Test-Driven Development):** **Red (test નિષ્ફળ) → Green (કોડ લખો) → Refactor**. **BDD:** Given–When–Then.

### 6. 7 સિદ્ધાંત (યાદ રાખવા જેવા)
ભૂલની હાજરી બતાવે, ગેરહાજરી નહીં · **બધું ટેસ્ટ અશક્ય (Exhaustive)** · **વહેલું ટેસ્ટ** · **ભૂલો ઝૂમખામાં (Defect clustering, 80-20)** · **Pesticide paradox** (એક જ test થી નવી ભૂલ ન મળે) · સંદર્ભ પર આધાર · "ભૂલ નથી" ≠ "ઉપયોગી છે".

## ટ્રિક
- **S-T-ub = Top-down (T), D-river = Bottom-up** → "Stub નીચે, Driver ઉપર".
- **Black = બહારથી, White = અંદરથી.**
- Smoke = પહોળું અને છીછરું · Sanity = સાંકડું અને ઊંડું.
- "ફેરફાર પછી" → **Regression** (લગભગ દરેક વખતે).

## ઉદાહરણ
**ઉદાહરણ 1:** ફૉર્મમાં 1 થી 100 ગુણ. BVA ના values? → **0, 1, 2, 99, 100, 101**

**ઉદાહરણ 2:** પેમેન્ટ module બન્યું નથી, પણ ઉપરનું module ચકાસવું છે. શું બનાવશો? → **Stub**

**ઉદાહરણ 3:** GST નો દર બદલ્યા પછી જૂના બધા રિપોર્ટ ફરી ચકાસ્યા. → **Regression testing**

**ઉદાહરણ 4:** કોડની દરેક `if` ની હા-ના બંને બાજુ ચકાસી. કયું coverage? → **Branch (Decision) coverage**

**ઉદાહરણ 5:** સૌથી છેલ્લું ટેસ્ટિંગ, ગ્રાહક કરે? → **Acceptance (UAT)**
