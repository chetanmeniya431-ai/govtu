---
title_gu: ડેટા વેરહાઉસ અને OLAP
title_en: Data Warehouse, OLTP vs OLAP and Data Cubes
section: ta-data-analytics
order: 4
marks_weight: 5
---

## આ શું છે?
- દુકાનનું **બિલ મશીન** રોજના બિલ બનાવે (= **OLTP**). પણ "પાંચ વર્ષમાં કયા મહિને, કયા શહેરમાં, કઈ ચીજ વધુ વેચાઈ?" પૂછવા માટે **અલગ મોટું ગોડાઉન** જોઈએ જ્યાં બધી દુકાનનો જૂનો ડેટા ભેગો હોય (= **Data Warehouse**).
- **Data Warehouse (ડેટા વેરહાઉસ)** = વિશ્લેષણ માટે ઘણા સ્રોતમાંથી **ભેગો કરેલો, સાફ, ઇતિહાસવાળો** ડેટા.
- **OLAP** = તે ગોડાઉનમાં **જુદા-જુદા ખૂણેથી** પ્રશ્ન પૂછવાની રીત. **Data Cube** = તે ખૂણા (Dimension) વાળું ઘન.

## નિયમ
### 1. Data Warehouse ના 4 ગુણ — Bill Inmon ("પિતા")

| ગુણ | અર્થ |
|---|---|
| **Subject-oriented** | વિષય પ્રમાણે — વેચાણ, નાગરિક (એપ પ્રમાણે નહીં) |
| **Integrated** | જુદા સ્રોત, **એકસરખું** (M/F, Male/Female → એક) |
| **Time-variant** | **ઇતિહાસ** — 5–10 વર્ષ |
| **Non-volatile** | **ભૂંસાય/બદલાય નહીં**, ફક્ત ઉમેરાય અને વંચાય |

- **Inmon** = ઉપરથી નીચે (પહેલાં આખું warehouse) · **Ralph Kimball** = નીચેથી ઉપર (પહેલાં data mart).
- **Data Mart** = **એક વિભાગનું** નાનું warehouse · **ODS** = તાજો, હાલનો ડેટા · **Metadata** = ડેટા વિશે માહિતી.

**3-tier:** નીચે: Warehouse સર્વર (ETL થી ભરાય) → વચ્ચે: **OLAP સર્વર** → ઉપર: રિપોર્ટ, BI સાધન.

### 2. OLTP vs OLAP (અગત્યનું)

| | **OLTP** | **OLAP** |
|---|---|---|
| પૂરું નામ | Online **Transaction** Processing | Online **Analytical** Processing |
| કામ | રોજનો વ્યવહાર | વિશ્લેષણ, નિર્ણય |
| કોણ | ક્લાર્ક, ગ્રાહક | અધિકારી, analyst |
| ડેટા | **હાલનો** | **ઇતિહાસ**, સરવાળો |
| ક્રિયા | INSERT, UPDATE | **SELECT** (વાંચવું) |
| Query | નાની, ઝડપી | મોટી, જટિલ |
| ડિઝાઇન | **Normalized (3NF)** | **Denormalized (Star)** |
| કદ | GB | **TB – PB** |
| ઉદાહરણ | ATM, રેલવે ટિકિટ | "5 વર્ષનો વેચાણ વલણ" |

### 3. Data Cube અને OLAP ની 5 ક્રિયા (ખાસ)
ત્રણ ખૂણા: **સમય × જિલ્લો × યોજના** → ખાનામાં **રકમ (Measure)**.

| ક્રિયા | શું | ઉદાહરણ |
|---|---|---|
| **Roll-up (Drill-up)** | વિગત **ઓછી**, સરવાળો વધુ | તાલુકો → જિલ્લો; મહિનો → વર્ષ |
| **Drill-down** | વિગત **વધુ** | વર્ષ → મહિનો → દિવસ |
| **Slice** | **એક** dimension નક્કી કરો | ફક્ત "2026" |
| **Dice** | **બે કે વધુ** dimension પર શરત | 2025–26 **અને** સુરત, રાજકોટ |
| **Pivot (Rotate)** | ખૂણો ફેરવો | હાર ↔ કૉલમ અદલાબદલી |

<svg viewBox="0 0 200 150" width="200" height="150" role="img" aria-label="ડેટા ક્યુબ: સમય, જિલ્લો, યોજના">
  <g fill="#d1fae5" stroke="#059669"><path d="M50 50 H130 V130 H50 Z"/><path d="M50 50 L80 25 H160 L130 50 Z"/><path d="M130 50 L160 25 V105 L130 130 Z"/></g>
  <g stroke="#059669"><path d="M77 50 V130 M103 50 V130 M50 77 H130 M50 103 H130 M130 77 L160 52 M130 103 L160 78 M77 50 L107 25 M103 50 L133 25 M60 42 H140 M70 33 H150"/></g>
  <g font-size="11" fill="currentColor"><text x="70" y="145">સમય</text><text x="4" y="92">જિલ્લો</text><text x="152" y="122">યોજના</text></g>
</svg>

- **n dimension → 2ⁿ cuboid** (hierarchy વગર). Hierarchy સાથે: દરેકના (સ્તર + 1) નો **ગુણાકાર**.

### 4. OLAP સર્વરના પ્રકાર

| | ડેટા ક્યાં | ખાસિયત |
|---|---|---|
| **MOLAP** | **Cube** (બહુ-પરિમાણી) | **સૌથી ઝડપી**, જગ્યા મર્યાદિત |
| **ROLAP** | **Relational ટેબલ** | મોટો ડેટા, ધીમું |
| **HOLAP** | બંને | સંતુલન |

- જાણીતા warehouse: **Snowflake, Amazon Redshift, Google BigQuery**, Azure Synapse, Teradata.

## ટ્રિક
- **OLT-P = "Paisa નો વ્યવહાર" (રોજ), OLA-P = "Analysis".**
- Warehouse ગુણ: **"S-I-T-N"** — "**સીટ-એન**" (Subject, Integrated, Time-variant, Non-volatile).
- **Slice = બ્રેડની એક સ્લાઇસ (એક શરત); Dice = નાનો ઘન (ઘણી શરત).**
- **Roll-up = ઉપર ચડો (ઓછી વિગત); Drill-down = ઊંડે ખોદો.**

## ઉદાહરણ
**ઉદાહરણ 1:** જિલ્લાના આંકડા જોઈ તાલુકા, પછી ગામ જોવું. → **Drill-down**

**ઉદાહરણ 2:** 4 dimension ના cube માં કેટલા cuboid? → 2⁴ = **16**

**ઉદાહરણ 3:** બેંકનું ATM. OLTP કે OLAP? → **OLTP**

**ઉદાહરણ 4:** સમય (દિવસ, મહિનો, વર્ષ), સ્થળ (શહેર, રાજ્ય), ચીજ (4 સ્તર) → કુલ cuboid? → (3+1) × (2+1) × (4+1) = **60**
