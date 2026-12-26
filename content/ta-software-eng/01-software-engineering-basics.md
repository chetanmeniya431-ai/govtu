---
title_gu: સોફ્ટવેર એન્જિનિયરિંગના પાયા
title_en: Software Engineering Fundamentals
section: ta-software-eng
order: 1
marks_weight: 3
---

## આ શું છે?
- **સોફ્ટવેર (Software)** = પ્રોગ્રામ **+ ડેટા + દસ્તાવેજ (Documentation)**. ફક્ત કોડ નહીં.
- **સોફ્ટવેર એન્જિનિયરિંગ (Software Engineering)** = સોફ્ટવેરને **પદ્ધતિસર, માપી શકાય એવી, શિસ્તબદ્ધ** રીતે બનાવવું, ચલાવવું અને જાળવવું.
  - એક રૂમ કડિયો અંદાજે બનાવી દે; પણ 20 માળના ટાવર માટે **ઇજનેર, નકશો, ચકાસણી** જોઈએ. મોટા સોફ્ટવેરમાં પણ એવું જ.
- **SDLC (Software Development Life Cycle)** = સોફ્ટવેર બનવાના તબક્કા, વિચારથી નિવૃત્તિ સુધી.
- **સોફ્ટવેર કટોકટી (Software Crisis)** — 1960 ના દાયકામાં પ્રોજેક્ટ મોડા, મોંઘા અને ભૂલવાળા → **1968 ની NATO પરિષદ**માં "Software Engineering" શબ્દ પ્રચલિત થયો.

## નિયમ
### 1. SDLC ના તબક્કા

| # | તબક્કો | શું થાય | પરિણામ |
|---|---|---|---|
| 1 | **Planning / Feasibility** | શક્ય છે? ખર્ચ? | Feasibility report |
| 2 | **Requirement Analysis** | શું જોઈએ? | **SRS** |
| 3 | **Design** | કેવી રીતે? (HLD, LLD) | Design document |
| 4 | **Coding / Implementation** | કોડ લખવો | Source code |
| 5 | **Testing** | ભૂલ શોધવી | Test report |
| 6 | **Deployment** | વપરાશમાં મૂકવું | Live system |
| 7 | **Maintenance** | સુધારા, ભૂલ સુધારવી | નવાં version |

- **સૌથી લાંબો અને મોંઘો તબક્કો = Maintenance** (આશરે 60–70% ખર્ચ).
- ભૂલ **જેટલી મોડી** પકડાય, **તેટલી મોંઘી** — requirement ની ભૂલ live થયા પછી સુધારવી અનેક ગણી મોંઘી.

### 2. સોફ્ટવેરની ખાસિયત (હાર્ડવેરથી ફરક)

| સોફ્ટવેર | હાર્ડવેર |
|---|---|
| **વિકસાવાય (Developed)**, કારખાનામાં બનતું નથી | બને (Manufactured) |
| **ઘસાય નહીં (Doesn't wear out)**, પણ વારંવાર ફેરફારથી **બગડે (Deteriorate)** | ઘસાય — **Bathtub curve** |
| મોટાભાગે ખાસ બનાવેલું (Custom), reuse વધતું જાય | ભાગ જોડીને |

### 3. સારા સોફ્ટવેરના ગુણ (Sommerville)
**Maintainability** (સુધારી શકાય) · **Dependability & Security** (ભરોસાપાત્ર, સુરક્ષિત) · **Efficiency** (ઝડપ, મેમરી) · **Acceptability / Usability** (વાપરવું સહેલું).

### 4. સ્તર — Layered Technology (Pressman)
**Tools → Methods → Process → Quality Focus (પાયો)**.
- **Process framework ની 5 પ્રવૃત્તિ:** **Communication → Planning → Modeling → Construction → Deployment**.
- **Umbrella activities** (આખો સમય ચાલે): પ્રોજેક્ટ ટ્રેકિંગ, Risk management, SQA, Configuration management, Reviews.

### 5. સોફ્ટવેરના પ્રકાર
**System** (OS, driver) · **Application** (એકાઉન્ટિંગ) · **Embedded** (વૉશિંગ મશીન) · **Web / Mobile** · **Scientific** · **AI**.

### 6. દંતકથા (Myths) → સાચું

| Myth | હકીકત |
|---|---|
| "મોડું થાય તો વધુ પ્રોગ્રામર ઉમેરો" | **Brooks's Law:** મોડા પ્રોજેક્ટમાં માણસ ઉમેરવાથી **વધુ મોડું** થાય |
| "કોડ ચાલે એટલે કામ પૂરું" | મોટો ભાગ maintenance |
| "જરૂરિયાત ગમે ત્યારે બદલી શકાય, સોફ્ટવેર તો લવચીક" | જેટલી મોડી, તેટલી મોંઘી |

## ટ્રિક
- SDLC ક્રમ: **"પ્લા-જ-ડિ-કો-ટે-ડિ-મે"** (Planning, જરૂરિયાત, Design, Coding, Testing, Deployment, Maintenance).
- **Verification = "Are we building the product **right**?"** (પ્રક્રિયા, દસ્તાવેજ) · **Validation = "Are we building the **right** product?"** (ગ્રાહકને જોઈતું).
- પ્રશ્ન "પાયો (bedrock)" પૂછે → **Quality focus**.

## ઉદાહરણ
**ઉદાહરણ 1:** SRS દસ્તાવેજ કયા તબક્કાનું પરિણામ? → **Requirement Analysis**

**ઉદાહરણ 2:** સોફ્ટવેર "ઘસાતું" નથી, પણ વારંવાર ફેરફારથી ભૂલ વધે. આ શું કહેવાય? → **Deterioration (બગડવું)**

**ઉદાહરણ 3:** ડિઝાઇન દસ્તાવેજ SRS પ્રમાણે છે કે નહીં તે તપાસવું? → **Verification** (ચલાવ્યા વગર)

**ઉદાહરણ 4:** 9 મહિના મોડા પ્રોજેક્ટમાં 10 નવા પ્રોગ્રામર ઉમેર્યા. Brooks મુજબ? → **વધુ મોડો થશે** (શીખવવાનો અને વાતચીતનો સમય)
