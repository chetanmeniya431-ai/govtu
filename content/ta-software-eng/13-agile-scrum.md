---
title_gu: Agile અને Scrum (પાયાની સમજ)
title_en: Agile and Scrum Basics
section: ta-software-eng
order: 13
marks_weight: 4
---

## આ શું છે?
- **Agile (એજાઇલ)** = સોફ્ટવેર **નાના-નાના ટુકડામાં**, ગ્રાહકને વારંવાર બતાવી, ફેરફાર સ્વીકારીને બનાવવાની **વિચારસરણી**. **2001 ના Agile Manifesto** થી (17 લોકો, Snowbird, Utah).
- **Scrum (સ્ક્રમ)** = Agile **કરવાની સૌથી જાણીતી રીત (Framework)**. નામ રગ્બી રમત પરથી — આખી ટીમ સાથે ધક્કો.
- Agile = "તંદુરસ્ત રહો" (વિચાર); Scrum = "રોજ 30 મિનિટ કસરતનું ટાઇમટેબલ" (રીત).

## નિયમ
### 1. Agile Manifesto ના 4 મૂલ્ય

| **વધુ મહત્વ** | ઓછું (પણ નકામું નહીં) |
|---|---|
| **Individuals & interactions** (લોકો, વાતચીત) | Processes & tools |
| **Working software** (ચાલતું સોફ્ટવેર) | Comprehensive documentation |
| **Customer collaboration** (ગ્રાહક સાથે) | Contract negotiation |
| **Responding to change** (ફેરફાર) | Following a plan |

- સાથે **12 સિદ્ધાંત** (પહેલો: વહેલી અને સતત ડિલિવરીથી ગ્રાહકને સંતોષ).

### 2. Scrum = 3-5-3 (Scrum Guide 2020)

**3 જવાબદારી (Accountabilities / Roles):**

| ભૂમિકા | કામ |
|---|---|
| **Product Owner** | **શું** બનાવવું; Product Backlog નો ક્રમ; મૂલ્ય વધારે — **એક જ** માણસ |
| **Scrum Master** | Scrum બરાબર ચાલે, **અડચણ દૂર કરે**; "**Servant leader**" — બૉસ નહીં |
| **Developers** | **કેવી રીતે** બનાવવું; ખરેખર બનાવે |

- આખી Scrum Team **10 કે ઓછા** લોકો; **self-managing**, cross-functional. "Project Manager" ભૂમિકા **નથી**.

**5 ઘટના (Events):**

| ઘટના | ક્યારે | સમય (1 મહિનાના Sprint માટે મહત્તમ) |
|---|---|---|
| **Sprint** | બધાને સમાવતું ચક્ર | **≤ 1 મહિનો** (મોટેભાગે 2 અઠવાડિયાં) |
| **Sprint Planning** | શરૂઆતે | 8 કલાક |
| **Daily Scrum** | રોજ, એક જ સમયે | **15 મિનિટ** |
| **Sprint Review** | અંતે — **વસ્તુ** બતાવો, ગ્રાહક સાથે | 4 કલાક |
| **Sprint Retrospective** | છેલ્લે — **કામની રીત** સુધારો, ફક્ત ટીમ | 3 કલાક |

**3 Artifact (અને તેની પ્રતિબદ્ધતા):**

| Artifact | શું | Commitment |
|---|---|---|
| **Product Backlog** | બધાં કામની ક્રમવાર યાદી | **Product Goal** |
| **Sprint Backlog** | આ Sprint નાં કામ | **Sprint Goal** |
| **Increment** | તૈયાર, વાપરી શકાય એવો ટુકડો | **Definition of Done** |

- **3 સ્તંભ:** **Transparency, Inspection, Adaptation**. **5 મૂલ્ય:** Commitment, Focus, Openness, Respect, Courage.

### 3. User Story અને અંદાજ
- **"As a [કોણ], I want [શું], so that [કેમ]"** — "ખેડૂત તરીકે, મારે સહાયની સ્થિતિ મોબાઇલ પર જોવી છે, જેથી કચેરી ન જવું પડે."
- સારી story = **INVEST**: Independent, Negotiable, Valuable, Estimable, Small, Testable.
- **Story point** = મહેનતનો સાપેક્ષ અંદાજ, **Fibonacci** (1, 2, 3, 5, 8, 13), **Planning Poker** થી · **Velocity** = એક Sprint માં પૂરા થયેલા point.
- **Epic** (મોટું) → Feature → **Story** → Task.
- **Burndown chart** = બાકી કામ **ઘટતું** જાય · **Burnup** = થયેલું કામ વધે.

### 4. Agile ની બીજી રીતો

| રીત | ઓળખ |
|---|---|
| **Kanban** | બોર્ડ: To Do – Doing – Done; **WIP limit**; Sprint નથી; સતત પ્રવાહ |
| **XP (Extreme Programming)** — Kent Beck | **Pair programming, TDD**, સતત refactoring |
| **Scrumban** | Scrum + Kanban |
| **Lean** | બગાડ (Waste) દૂર |
| **SAFe** | મોટી કંપનીમાં ઘણી ટીમ |
| Crystal, FDD, DSDM | ઓછા વપરાતા |

## ટ્રિક
- **Scrum = 3 રોલ, 5 ઘટના, 3 વસ્તુ → "3-5-3".**
- **Review = "શું બનાવ્યું?" (Product); Retrospective = "કેવી રીતે કામ કર્યું?" (Process).**
- **Product Owner = "શું", Developers = "કેવી રીતે", Scrum Master = "અડચણ દૂર".**
- Sprint ચાલુ હોય ત્યારે **Sprint Goal જોખમાય એવો ફેરફાર ન થાય**; Sprint રદ ફક્ત **Product Owner** કરી શકે.
- "WIP limit" → **Kanban**; "Pair programming" → **XP**.

## ઉદાહરણ
**ઉદાહરણ 1:** Product Backlog માં કયું કામ પહેલું એ કોણ નક્કી કરે? → **Product Owner**

**ઉદાહરણ 2:** ટીમને ટેસ્ટ સર્વર મળતું નથી. કોણ ઉકેલ લાવે? → **Scrum Master**

**ઉદાહરણ 3:** બાકી 120 story point; છેલ્લા 3 Sprint માં 18, 22, 20 પૂરા. કેટલા Sprint?
- Velocity = 60 ÷ 3 = 20 → 120 ÷ 20 = **6 Sprint**

**ઉદાહરણ 4:** "આવતા Sprint માં મિટિંગ ટૂંકી રાખીએ" — કઈ ઘટનામાં નક્કી થાય? → **Sprint Retrospective**
