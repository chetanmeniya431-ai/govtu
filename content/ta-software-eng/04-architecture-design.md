---
title_gu: સોફ્ટવેર આર્કિટેક્ચર અને ડિઝાઇન
title_en: Software Architecture and Design
section: ta-software-eng
order: 4
marks_weight: 3
---

## આ શું છે?
- **Architecture (આર્કિટેક્ચર)** = સિસ્ટમનો **મોટો નકશો**: કયા ભાગ, કેવી રીતે જોડાય. **Design (ડિઝાઇન)** = દરેક ભાગની **અંદરની વિગત**.
- શહેરનો નકશો (રસ્તા, વિસ્તાર) = Architecture (**HLD**). એક ઘરનો નકશો = **LLD**.
- સારી ડિઝાઇન = બદલવી સહેલી, સમજવી સહેલી, તૂટે તો આખું ન તૂટે.

## નિયમ
### 1. HLD vs LLD

| | **HLD** (High-Level) | **LLD** (Low-Level) |
|---|---|---|
| શું | module, database, સર્વર, જોડાણ | class, method, algorithm, table ની કૉલમ |
| કોણ | Architect | Developer |
| ક્યારે | પહેલાં | પછી |

### 2. ડિઝાઇનના મૂળ વિચાર
- **Abstraction** (વિગત છુપાવવી) · **Modularity** (ભાગ પાડવા) · **Information Hiding** (અંદરની વાત બહાર નહીં) · **Separation of Concerns** · **Refinement** (ઉપરથી વિગત તરફ).
- **Top-down** = મોટાથી નાનું · **Bottom-up** = તૈયાર નાના ભાગ જોડીને.

### 3. Cohesion અને Coupling (ખાસ)
- **Cohesion (એકતા)** = એક module ની અંદરની વાતો એક જ કામની → **વધુ સારું**.
- **Coupling (જોડાણ)** = બે module એકબીજા પર આધાર → **ઓછું સારું**.

| Cohesion — શ્રેષ્ઠથી ખરાબ | Coupling — શ્રેષ્ઠથી ખરાબ |
|---|---|
| 1. **Functional** (એક જ કામ) | 1. **Data** (ફક્ત જરૂરી ડેટા) |
| 2. Sequential (એકનું output બીજાનું input) | 2. Stamp (આખો record) |
| 3. Communicational (એક જ ડેટા પર) | 3. Control (flag મોકલી વર્તન બદલે) |
| 4. Procedural (ક્રમ) | 4. External (બહારનું format / device) |
| 5. Temporal (એક જ સમયે) | 5. Common (**global** ડેટા) |
| 6. Logical (એક જ પ્રકારનું) | 6. **Content** (બીજાની અંદરનું બદલે) |
| 7. **Coincidental** (કોઈ સંબંધ નહીં) | |

### 4. Architecture ના પ્રકાર (Styles)

| Style | કેવું | ઉદાહરણ |
|---|---|---|
| **Layered (N-tier)** | સ્તર: **Presentation → Business logic → Data** | બેંક, ERP; **3-tier** |
| **Client–Server** | Client માગે, server આપે | વેબસાઇટ |
| **MVC** | **Model** (ડેટા), **View** (દેખાવ), **Controller** (વચ્ચે) | Laravel, Django (MVT) |
| **Microservices** | નાની સ્વતંત્ર સેવા, API થી | Netflix, Amazon |
| **Monolithic** | બધું એક જ મોટું પ્રોગ્રામ | નાની એપ |
| **SOA** | સેવાઓ, **ESB** થી જોડાયેલી | મોટી કંપની |
| **Event-driven** | ઘટના બને → જવાબ | Kafka, IoT |
| **Pipe and Filter** | ડેટા એક પછી એક ગાળણીમાં | Unix `\|`, compiler |
| **Repository** | એક જ central data store | IDE, database-કેન્દ્રિત |
| **Peer-to-Peer** | બધા સરખા | Blockchain, torrent |

**1-tier** = બધું એક PC · **2-tier** = Client + Database · **3-tier** = Client + App server + Database (**સુરક્ષિત અને Scalable**).

### 5. 4+1 View Model (Kruchten)
**Logical** (class) · **Process** (thread) · **Development** (code module) · **Physical** (server) **+ Scenarios** (Use case).

### 6. Scalability
- **Vertical (Scale up)** = મોટું મશીન · **Horizontal (Scale out)** = વધુ મશીન + **Load Balancer**.

## ટ્રિક
- **"High Cohesion, Low Coupling" (H-C, L-C)** → અગત્યનું.
- **Functional + Data = શ્રેષ્ઠ જોડી; Coincidental + Content = ખરાબ જોડી.**
- **MVC:** "Model = માલ (ડેટા), View = દેખાવ, Controller = કંડક્ટર (બંને વચ્ચે)".
- Global variable → **Common coupling**. Flag parameter → **Control coupling**.

## ઉદાહરણ
**ઉદાહરણ 1:** `initialize()` ફંક્શન ફાઇલ ખોલે, સ્ક્રીન સાફ કરે, ઘડિયાળ સેટ કરે — બધું શરૂઆતમાં થાય એટલે. કયું cohesion? → **Temporal**

**ઉદાહરણ 2:** બે module એક જ global variable વાપરે. → **Common coupling**

**ઉદાહરણ 3:** વેબ ફ્રેમવર્કમાં ડેટાબેઝની વાત કયો ભાગ કરે? → **Model**

**ઉદાહરણ 4:** ટ્રાફિક વધે તો 1 સર્વરને બદલે 5 સર્વર મૂક્યા. → **Horizontal scaling (Scale out)**
