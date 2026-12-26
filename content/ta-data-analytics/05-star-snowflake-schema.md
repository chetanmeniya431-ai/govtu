---
title_gu: સ્ટાર, સ્નોફ્લેક અને ફેક્ટ કોન્સ્ટેલેશન સ્કીમા
title_en: Star, Snowflake and Fact Constellation Schemas
section: ta-data-analytics
order: 5
marks_weight: 4
---

## આ શું છે?
- Data Warehouse માં બે પ્રકારનાં ટેબલ:
  - **Fact Table (ફેક્ટ ટેબલ)** = **ગણી શકાય** એવી ઘટના — વેચાણની રકમ, સંખ્યા. **"કેટલું?"**
  - **Dimension Table (ડાઇમેન્શન)** = તેની **ઓળખ** — કોણ, ક્યાં, ક્યારે, શું.
- આ બે કેવી રીતે જોડાય તેના 3 નકશા: **Star (તારો)**, **Snowflake (બરફની કણી)**, **Fact Constellation (તારામંડળ)**.

## નિયમ
### 1. Fact vs Dimension

| | **Fact Table** | **Dimension Table** |
|---|---|---|
| શું | **Measure** (રકમ, સંખ્યા) + foreign keys | વર્ણન (નામ, શહેર, મહિનો) |
| હાર | **બહુ વધુ** (કરોડો) | ઓછી |
| કૉલમ | ઓછી | વધુ |
| ક્યાં | **વચ્ચે** | આજુબાજુ |
| ઉદાહરણ | `sales(date_id, shop_id, item_id, qty, amount)` | `shop(shop_id, name, city, district)` |

- **Grain** = એક હાર **કેટલી ઝીણી** (એક બિલ? એક દિવસ?) — **સૌથી પહેલો નિર્ણય**.
- Measure: **Additive** (રકમ — બધે સરવાળો), **Semi-additive** (બેલેન્સ — સમય પર નહીં), **Non-additive** (ટકા, ભાવ).
- **Factless fact** = ફક્ત ઘટના (હાજરી), સંખ્યા નહીં.
- **Surrogate key** = warehouse એ જાતે આપેલો અર્થ વગરનો નંબર (1, 2, 3 …) · મૂળ સિસ્ટમની ચાવી (કર્મચારી નં.) = **Natural / Business key**.

### 2. Star vs Snowflake (અગત્યનું)

| | **Star Schema** | **Snowflake Schema** |
|---|---|---|
| આકાર | વચ્ચે fact, **સીધાં** dimension | dimension ના પણ **પેટા-ટેબલ** |
| Dimension | **Denormalized** | **Normalized** |
| JOIN | **ઓછા** | વધુ |
| ઝડપ | **ઝડપી** | ધીમી |
| જગ્યા | વધુ (પુનરાવર્તન) | **ઓછી** |
| સમજવું | **સહેલું** | અઘરું |
| ઉદાહરણ | shop: શહેર, જિલ્લો એક જ ટેબલમાં | shop → city → district અલગ |

### 3. Fact Constellation (Galaxy Schema)
- **બે કે વધુ fact table**, અને dimension **સહિયારા** (**Conformed dimensions**). ઉદાહરણ: `sales` અને `returns` બંને `date`, `item` વાપરે.
- મોટી સંસ્થા, આખા enterprise warehouse માટે; સૌથી **જટિલ**.

<svg viewBox="0 0 330 150" width="330" height="150" role="img" aria-label="ડાબે star, વચ્ચે snowflake, જમણે constellation">
  <g stroke="currentColor"><line x1="52" y1="62" x2="20" y2="25"/><line x1="52" y1="62" x2="86" y2="25"/><line x1="52" y1="62" x2="20" y2="100"/><line x1="52" y1="62" x2="86" y2="100"/>
  <line x1="162" y1="62" x2="135" y2="32"/><line x1="162" y1="62" x2="190" y2="32"/><line x1="162" y1="62" x2="190" y2="96"/><line x1="190" y1="32" x2="208" y2="12"/><line x1="190" y1="96" x2="212" y2="116"/><line x1="135" y1="32" x2="118" y2="12"/>
  <line x1="258" y1="40" x2="290" y2="66"/><line x1="312" y1="92" x2="290" y2="66"/><line x1="258" y1="40" x2="252" y2="92"/><line x1="312" y1="92" x2="252" y2="92"/><line x1="258" y1="40" x2="306" y2="22"/></g>
  <g fill="#059669"><rect x="40" y="52" width="24" height="20"/><rect x="150" y="52" width="24" height="20"/><rect x="246" y="30" width="24" height="20"/><rect x="300" y="82" width="24" height="20"/></g>
  <g fill="#d1fae5" stroke="#059669"><circle cx="20" cy="25" r="9"/><circle cx="86" cy="25" r="9"/><circle cx="20" cy="100" r="9"/><circle cx="86" cy="100" r="9"/><circle cx="135" cy="32" r="9"/><circle cx="190" cy="32" r="9"/><circle cx="190" cy="96" r="9"/><circle cx="208" cy="12" r="6"/><circle cx="212" cy="116" r="6"/><circle cx="118" cy="12" r="6"/><circle cx="290" cy="66" r="9"/><circle cx="252" cy="92" r="9"/><circle cx="306" cy="22" r="9"/></g>
  <g font-size="11" fill="currentColor" text-anchor="middle"><text x="52" y="136">Star</text><text x="164" y="136">Snowflake</text><text x="284" y="136">Constellation</text><text x="52" y="147" font-size="9">■ = Fact ● = Dimension</text></g>
</svg>

### 4. SCD — Dimension બદલાય ત્યારે (Slowly Changing Dimension)

| પ્રકાર | રીત | ઇતિહાસ? |
|---|---|---|
| **Type 1** | **ઉપર લખો** (Overwrite) | ના |
| **Type 2** | **નવી હાર** (from–to તારીખ) | **પૂરો** — સૌથી વપરાતું |
| Type 3 | **નવી કૉલમ** (જૂનું, નવું) | છેલ્લો જ |

## ટ્રિક
- **Fact = આંકડા (કેટલું), Dimension = પ્રશ્ન (કોણ-ક્યાં-ક્યારે).**
- **Star = સાદો તારો, ઝડપી; Snowflake = ડાળી-ડાળી, normalized; Constellation = ઘણા તારા (ઘણા fact).**
- "**Normalized dimension**" → **Snowflake**. "**Shared dimensions, multiple facts**" → **Fact Constellation / Galaxy**.
- Star = S = Speed.

## ઉદાહરણ
**ઉદાહરણ 1:** ગ્રાહક → શહેર → જિલ્લો → રાજ્ય જુદા ટેબલમાં. કયો schema? → **Snowflake**

**ઉદાહરણ 2:** `quantity_sold` કયા ટેબલમાં? → **Fact Table**

**ઉદાહરણ 3:** કર્મચારીનો વિભાગ બદલાયો; જૂના રિપોર્ટમાં જૂનો વિભાગ દેખાવો જોઈએ. → **SCD Type 2**

**ઉદાહરણ 4:** ખરીદી અને વેચાણ બે fact, `date` અને `product` સહિયારા. → **Fact Constellation**
