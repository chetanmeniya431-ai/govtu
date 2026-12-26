---
title_gu: SDLC મોડેલ (Process Models)
title_en: SDLC Process Models
section: ta-software-eng
order: 2
marks_weight: 4
---

## આ શું છે?
- **Process Model** = SDLC ના તબક્કા **કયા ક્રમમાં અને કેટલી વાર** કરવા તેની રીત.
- ઘર બનાવવાની બે રીત: (1) આખો નકશો પાસ કરાવી એકસાથે બાંધો = **Waterfall**. (2) પહેલાં એક રૂમ બાંધી રહેવા લાગો, પછી બીજો રૂમ = **Incremental**.

## નિયમ
### 1. મુખ્ય મોડેલ

| મોડેલ | રીત | ક્યારે સારું | ખામી |
|---|---|---|---|
| **Waterfall** (Royce, 1970) | એક પછી એક, પાછા ન જવાય | જરૂરિયાત **સ્પષ્ટ અને સ્થિર**, નાનું | મોડું દેખાય, ફેરફાર અઘરો |
| **V-Model** | દરેક વિકાસ તબક્કા સામે **ટેસ્ટિંગનો તબક્કો** | સુરક્ષા-મહત્વનું (મેડિકલ, વિમાન) | કડક |
| **Prototype** | પહેલાં **નમૂનો** બનાવી ગ્રાહકને બતાવો | જરૂરિયાત **અસ્પષ્ટ**, UI | નમૂનાને જ અંતિમ માની લે |
| **Incremental** | **ટુકડે-ટુકડે** કામ કરતું સોફ્ટવેર | વહેલું વાપરવું હોય | architecture પહેલેથી જોઈએ |
| **Iterative** | આખું કાચું બનાવી **વારંવાર સુધારો** | મોટું, ધીમે સમજાય એવું | — |
| **Spiral** (Barry Boehm) | ચક્રમાં: આયોજન → **Risk analysis** → બનાવો → મૂલ્યાંકન | **મોટું, જોખમી, મોંઘું** | ખર્ચાળ, risk નિષ્ણાત જોઈએ |
| **RAD** | ઝડપી, 60–90 દિવસ, તૈયાર ભાગ | ભાગમાં વહેંચી શકાય | મોટી ટીમ જોઈએ |
| **Agile** | 1–4 અઠવાડિયાના ટુકડા, ગ્રાહક સાથે | જરૂરિયાત **બદલાતી રહે** | દસ્તાવેજ ઓછા |
| **Big Bang** | કોઈ આયોજન નહીં | બહુ નાનું / પ્રયોગ | જોખમી |

### 2. V-Model ની જોડી (સીધું પૂછાય)

| ડાબી (વિકાસ) | જમણી (ટેસ્ટ) |
|---|---|
| Requirement | **Acceptance testing** |
| System design | **System testing** |
| Architecture (HLD) | **Integration testing** |
| Module design (LLD) | **Unit testing** |

- V-Model = **Verification (ડાબે) + Validation (જમણે)**; ટેસ્ટનું આયોજન વહેલું થાય.

<svg viewBox="0 0 330 165" width="330" height="165" role="img" aria-label="વી મોડેલ: ડાબે વિકાસ, જમણે ટેસ્ટ, નીચે કોડિંગ">
  <polyline points="85,14 165,140 245,14" fill="none" stroke="#059669" stroke-width="2"/>
  <g font-size="10" fill="currentColor"><g text-anchor="end"><text x="80" y="22">Requirement</text><text x="98" y="50">System design</text><text x="115" y="78">HLD</text><text x="133" y="106">LLD</text></g><g text-anchor="start"><text x="250" y="22">Acceptance</text><text x="232" y="50">System test</text><text x="215" y="78">Integration</text><text x="197" y="106">Unit</text></g><text x="165" y="156" text-anchor="middle">Coding</text></g>
  <g stroke="#9ca3af" stroke-dasharray="3"><line x1="92" y1="19" x2="238" y2="19"/><line x1="110" y1="47" x2="220" y2="47"/><line x1="128" y1="75" x2="202" y2="75"/><line x1="146" y1="103" x2="184" y2="103"/></g>
</svg>

### 3. Spiral ના 4 ભાગ (Quadrants)
1. **ધ્યેય અને વિકલ્પ નક્કી** (Objectives) → 2. **જોખમ ઓળખો અને ઉકેલો** (Risk analysis) → 3. **બનાવો અને ટેસ્ટ** → 4. **આગળના ચક્રનું આયોજન**.
- **Radius (ત્રિજ્યા) = અત્યાર સુધીનો ખર્ચ** · **Angle = પ્રગતિ**. Spiral = "**Meta-model**" (બીજા મોડેલ તેમાં સમાય).

### 4. Waterfall vs Agile

| | Waterfall | Agile |
|---|---|---|
| ફેરફાર | અઘરો | **આવકાર** |
| ડિલિવરી | અંતે એક વાર | **વારંવાર** |
| ગ્રાહક | શરૂઆત-અંત | **સતત** |
| દસ્તાવેજ | વધુ | જરૂર પૂરતા |
| ટેસ્ટિંગ | કોડ પછી | દરેક ટુકડામાં |

## ટ્રિક
- પ્રશ્નનો **એક શબ્દ** જુઓ: "**risk**" → Spiral · "**unclear requirement / નમૂનો**" → Prototype · "**well-defined, stable**" → Waterfall · "**frequently changing**" → Agile · "**testing parallel**" → V-Model · "**60–90 days**" → RAD.
- **Throwaway prototype** = બતાવીને ફેંકી દેવાનો · **Evolutionary** = તેને જ વિકસાવવો.

## ઉદાહરણ
**ઉદાહરણ 1:** ગ્રાહક કહે "મને ખબર નથી કે સ્ક્રીન કેવી જોઈએ." કયું મોડેલ? → **Prototype**

**ઉદાહરણ 2:** મોટી બેંકિંગ સિસ્ટમ, નવી ટેકનોલોજી, જોખમ ઘણું. → **Spiral**

**ઉદાહરણ 3:** V-Model માં High-level design સામે કયું ટેસ્ટિંગ? → **Integration testing**

**ઉદાહરણ 4:** કયા મોડેલમાં ગ્રાહકને પહેલી કામ કરતી વસ્તુ સૌથી મોડી મળે? → **Waterfall**
