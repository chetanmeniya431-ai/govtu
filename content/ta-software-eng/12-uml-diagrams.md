---
title_gu: UML ડાયાગ્રામ (Use Case, Class, Sequence)
title_en: UML Diagrams
section: ta-software-eng
order: 12
marks_weight: 4
---

## આ શું છે?
- **UML (Unified Modeling Language)** = સોફ્ટવેરનો **ચિત્ર દ્વારા નકશો** દોરવાની પ્રમાણિત ભાષા. ઇલેક્ટ્રિશિયન સર્કિટનું ચિત્ર દોરે તેમ.
- બનાવનાર **"Three Amigos"**: Grady **Booch**, James **Rumbaugh**, Ivar **Jacobson**. ધોરણ સાચવે: **OMG** (1997). હાલ **UML 2.5.1**, કુલ **14 ડાયાગ્રામ**.
- UML **પ્રોગ્રામિંગ ભાષા નથી**; ભાષાથી સ્વતંત્ર છે.

## નિયમ
### 1. બે જૂથ (7 + 7 = 14)

| **Structural (સ્થિર — "શું છે")** | **Behavioral (વર્તન — "શું થાય")** |
|---|---|
| **Class**, Object, Component, Deployment, Package, Composite structure, Profile | **Use Case**, Activity, State machine, અને 4 **Interaction**: **Sequence**, Communication, Timing, Interaction overview |

### 2. Use Case Diagram — "કોણ શું કરી શકે?"
- **Actor** (લાકડી-માણસ) = સિસ્ટમની **બહાર**: માણસ કે બીજી સિસ્ટમ · **Use Case** (લંબગોળ) = કામ · **System boundary** (ચોરસ) · **Association** (લીટી).

<svg viewBox="0 0 320 170" width="320" height="170" role="img" aria-label="યુઝ કેસ: નાગરિક અરજી કરે, અરજી include કરે OTP, extend કરે ફી ભરવી">
  <rect x="80" y="8" width="230" height="155" fill="none" stroke="#9ca3af"/><text x="150" y="22" font-size="11" fill="currentColor">દાખલા પોર્ટલ</text>
  <g stroke="currentColor" fill="none"><circle cx="30" cy="60" r="8"/><path d="M30 68 V92 M18 76 H42 M30 92 L20 108 M30 92 L40 108"/></g><text x="10" y="124" font-size="11" fill="currentColor">નાગરિક</text>
  <g fill="#d1fae5" stroke="#059669"><ellipse cx="135" cy="80" rx="42" ry="18"/><ellipse cx="260" cy="48" rx="42" ry="16"/><ellipse cx="260" cy="128" rx="42" ry="16"/></g>
  <g font-size="11" fill="#065f46" text-anchor="middle"><text x="135" y="84">અરજી કરો</text><text x="260" y="52">OTP ચકાસો</text><text x="260" y="132">તાત્કાલિક ફી</text></g>
  <line x1="44" y1="80" x2="93" y2="80" stroke="currentColor"/>
  <g stroke="currentColor" stroke-dasharray="4" fill="none"><path d="M172 71 L218 55"/><path d="M220 120 L170 92"/></g>
  <g stroke="currentColor" fill="none"><path d="M211 53 L218 55 L214 61"/><path d="M174 99 L170 92 L178 92"/></g>
  <g font-size="9" fill="currentColor"><text x="162" y="52">«include»</text><text x="168" y="122">«extend»</text></g>
</svg>

| સંબંધ | અર્થ | તીર |
|---|---|---|
| **«include»** | **હંમેશા** થાય (ફરજિયાત) | મૂળ → સમાવેલ |
| **«extend»** | **ક્યારેક** થાય (વૈકલ્પિક) | વધારાનું → મૂળ |
| Generalization | પ્રકાર (ખેડૂત ⟶ નાગરિક) | ખાલી ત્રિકોણ |

### 3. Class Diagram — સૌથી વધુ વપરાતો
- **ડબ્બાના 3 ખાનાં:** **નામ / Attributes / Methods**. ચિહ્ન: `+` public · `-` private · `#` protected · `~` package.

```text
+--------------------------+
|        Citizen           |   ← નામ
+--------------------------+
| - name : String          |   ← attributes
| # aadhaarRef : String    |
+--------------------------+
| + apply(form) : Boolean  |   ← methods
+--------------------------+
```

| સંબંધ | ચિહ્ન | ઉદાહરણ |
|---|---|---|
| **Association** | સાદી લીટી | શિક્ષક — વિદ્યાર્થી |
| **Aggregation** (નબળો has-a) | **ખાલી હીરો ◇** | વિભાગ ◇— શિક્ષક |
| **Composition** (મજબૂત has-a) | **ભરેલો હીરો ◆** | ઘર ◆— રૂમ |
| **Generalization** (is-a) | **ખાલી ત્રિકોણ △** | કાર ⟶ વાહન |
| **Realization** | તૂટક લીટી + △ | class ⇢ interface |
| **Dependency** | તૂટક લીટી + તીર | થોડો સમય વાપરે |

- **Multiplicity:** `1`, `0..1`, `*` (કોઈ પણ), `1..*` (ઓછામાં ઓછો એક).

### 4. Sequence Diagram — "કયા **ક્રમમાં** સંદેશ જાય"
- **Lifeline** (તૂટક ઊભી લીટી) · **Activation bar** (સાંકડો લંબચોરસ) · **સમય ઉપરથી નીચે** · **Synchronous** = ભરેલું તીર →  જવાબની રાહ · **Asynchronous** = ખુલ્લું તીર · **Return** = તૂટક લીટી.
- ટુકડા: **alt** (if-else), **opt** (if), **loop**, **par** (સાથે-સાથે).

### 5. બીજા ઝડપથી

| ડાયાગ્રામ | એક લાઇન |
|---|---|
| **Activity** | Flowchart જેવું; **Swimlane** (કોણ કરે), fork/join |
| **State machine** | એક object ની સ્થિતિ: અરજી → ચકાસણી → મંજૂર |
| **Component** | સોફ્ટવેરના ભાગ |
| **Deployment** | કયું સોફ્ટવેર કયા **હાર્ડવેર** પર |
| **Object** | એક ક્ષણનો class diagram |
| **Communication** | Sequence જેવું, પણ ભાર **સંબંધ** પર |

## ટ્રિક
- **ભરેલો હીરો = "સાથે મરે" (Composition); ખાલી હીરો = "અલગ જીવે" (Aggregation).**
- **include = ફરજિયાત (I = Important), extend = વધારાનું (E = Extra).**
- પ્રશ્નમાં "**સમય / ક્રમ**" → Sequence · "**સ્થિર માળખું**" → Class · "**વપરાશકર્તાની નજરે**" → Use Case · "**સર્વર/હાર્ડવેર**" → Deployment.

## ઉદાહરણ
**ઉદાહરણ 1:** ATM માં "પૈસા ઉપાડો" દર વખતે "PIN ચકાસો" માગે. સંબંધ? → **«include»**

**ઉદાહરણ 2:** લાઇબ્રેરી અને પુસ્તક — લાઇબ્રેરી બંધ થાય તો પણ પુસ્તક રહે. → **Aggregation (◇)**

**ઉદાહરણ 3:** `- balance : double` માં `-` નો અર્થ? → **private**

**ઉદાહરણ 4:** Login સમયે User → App → Server → Database વચ્ચે સંદેશાનો ક્રમ બતાવવો. → **Sequence Diagram**
