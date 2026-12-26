---
title_gu: જરૂરિયાત અને SRS (Requirements)
title_en: Software Requirements and SRS
section: ta-software-eng
order: 3
marks_weight: 3
---

## આ શું છે?
- **Requirement (જરૂરિયાત)** = સોફ્ટવેરે **શું કરવું** તે. ઘર બાંધતાં પહેલાં "કેટલા રૂમ?" પૂછીએ તેમ.
- **Requirement Engineering** = જરૂરિયાત **શોધવી, સમજવી, લખવી, ચકાસવી અને સંભાળવી**.
- **SRS (Software Requirements Specification)** = બધી જરૂરિયાતનો **લેખિત કરાર** — ગ્રાહક અને ટીમ બંને તેને માને.

## નિયમ
### 1. પ્રક્રિયા (ક્રમ પૂછાય)
**Feasibility study → Elicitation (ભેગી કરવી) → Analysis → Specification (SRS) → Validation → Management**

**Feasibility ના 5 પ્રકાર — "TELOS":** **T**echnical (ટેકનિક છે?), **E**conomic (ખર્ચ-ફાયદો), **L**egal (કાયદો), **O**perational (લોકો વાપરશે?), **S**chedule (સમયમાં?).

### 2. ભેગી કરવાની રીતો (Elicitation Techniques)

| રીત | ક્યારે |
|---|---|
| **Interview (મુલાકાત)** | વિગતે જાણવું; Open / Closed પ્રશ્ન |
| **Questionnaire / Survey** | **ઘણા** અને દૂરના લોકો |
| **Brainstorming** | નવા વિચાર |
| **JAD (Joint Application Development)** | બધા સાથે વર્કશૉપ |
| **Observation / Ethnography** | કર્મચારી ખરેખર કેવી રીતે કામ કરે |
| **Prototyping** | અસ્પષ્ટ જરૂરિયાત |
| **Document analysis** | જૂનાં ફોર્મ, GR, નિયમ |
| **Use case / Scenario** | વપરાશની વાર્તા |

### 3. પ્રકાર (Types)

| | **Functional (કાર્યાત્મક)** | **Non-functional (બિન-કાર્યાત્મક)** |
|---|---|---|
| પ્રશ્ન | સિસ્ટમ **શું કરે**? | **કેટલી સારી રીતે** કરે? |
| ઉદાહરણ | OTP મોકલે, રિપોર્ટ છાપે | 2 સેકન્ડમાં ખૂલે, 10,000 લોકો, 99.9% ચાલુ, એન્ક્રિપ્શન |
| નામ | features | Performance, Security, Usability, Reliability, Portability |

- **Domain requirement:** ક્ષેત્રના નિયમ (GST ની ગણતરી). · **User requirement** (સાદી ભાષા) vs **System requirement** (ટેકનિકલ વિગત).

### 4. સારા SRS ના ગુણ (IEEE 830 → હવે ISO/IEC/IEEE 29148)
**Correct** · **Unambiguous** (એક જ અર્થ) · **Complete** · **Consistent** (વિરોધ નહીં) · **Verifiable** (ચકાસી શકાય) · **Modifiable** · **Traceable** · **Ranked** (મહત્વ પ્રમાણે ક્રમ).
- "સિસ્ટમ **ઝડપી** હોવી જોઈએ" ✗ (verifiable નથી) → "રિપોર્ટ **3 સેકન્ડમાં** ખૂલે" ✔.
- **RTM (Requirement Traceability Matrix)** = દરેક જરૂરિયાત ↔ ડિઝાઇન ↔ કોડ ↔ ટેસ્ટ જોડતું કોષ્ટક.
- **Stakeholder (હિતધારક)** = જેને સિસ્ટમથી ફરક પડે: નાગરિક, કર્મચારી, અધિકારી, બનાવનાર ટીમ.
- **Scope creep** = કામ શરૂ થયા પછી જરૂરિયાત **ધીમે-ધીમે વધતી જાય** → ઉપાય: લેખિત **Change request**.

### 5. વિશ્લેષણનાં સાધન

| સાધન | શું બતાવે |
|---|---|
| **DFD (Data Flow Diagram)** | ડેટા **ક્યાંથી ક્યાં** જાય; Level 0 = **Context diagram** (એક જ process) |
| **ER Diagram** | ડેટાનું માળખું |
| **Structure chart** | કયો મોડ્યુલ કોને બોલાવે (Structured design; DFD માંથી બને) |
| **Decision table / tree** | શરતો અને નિર્ણય |
| **Data Dictionary** | દરેક ડેટાનો અર્થ, પ્રકાર |
| Use case, State diagram | વર્તન |

- **DFD ચિહ્ન:** વર્તુળ = Process · તીર = Data flow · બે સમાંતર લીટી = Data store · લંબચોરસ = External entity. DFD માં **શરત/લૂપ નથી** (flowchart માં છે).

### 6. અગ્રતા — MoSCoW
**M**ust have · **S**hould have · **C**ould have · **W**on't have (આ વખતે નહીં).

## ટ્રિક
- **Functional = "ક્રિયાપદ"** (મોકલે, છાપે, શોધે) · **Non-functional = "વિશેષણ"** (ઝડપી, સુરક્ષિત, સહેલું) + આંકડો.
- SRS માં **"કેવી રીતે" (design)** ન લખાય, ફક્ત "**શું**".
- ઘણા લોકો + ઓછો સમય → **Questionnaire**; ઊંડી સમજ → **Interview**.

## ઉદાહરણ
**ઉદાહરણ 1:** "નાગરિક આવકના દાખલા માટે ઓનલાઇન અરજી કરી શકે." → **Functional**

**ઉદાહરણ 2:** "સિસ્ટમ 5,000 સાથે-સાથે વપરાશકર્તા સંભાળે." → **Non-functional (Performance)**

**ઉદાહરણ 3:** SRS માં બે જગ્યાએ પાસવર્ડની લંબાઈ 8 અને 12 લખી. કયો ગુણ તૂટ્યો? → **Consistent**

**ઉદાહરણ 4:** કર્મચારી કહે છે તે અને ખરેખર કરે છે તે જુદું હોય તો શ્રેષ્ઠ રીત? → **Observation (Ethnography)**
