---
title_gu: હાર્ડવેર વોરંટી, AMC અને લાઇફસાઇકલ
title_en: Hardware Warranty, AMC and Lifecycle
section: ta-licenses
order: 3
marks_weight: 4
---

## આ શું છે?
- **Warranty (વોરંટી)** = કંપનીનું **વચન**: "આટલા સમયમાં બગડે તો **મફત સુધારી** આપીશું." ખરીદી સાથે **મફત**.
- **AMC (Annual Maintenance Contract)** = વોરંટી **પૂરી થયા પછી** કરેલો **વાર્ષિક જાળવણી કરાર** — **પૈસા** આપીને. ઘરના RO/AC ની વાર્ષિક સર્વિસ જેવું.
- **Hardware Lifecycle (લાઇફસાઇકલ)** = સાધનની આખી જિંદગી: આયોજનથી **નિકાલ** સુધી.

## નિયમ
### 1. Warranty vs Guarantee vs AMC

| | **Warranty** | **Guarantee** | **AMC** |
|---|---|---|---|
| શું | **સુધારવું** (Repair) | **બદલવું કે પૈસા પાછા** | વર્ષની સંભાળ |
| ક્યારે | ખરીદીથી | ખરીદીથી | **વોરંટી પછી** |
| કિંમત | કિંમતમાં સામેલ | સામેલ | **અલગ પૈસા** |
| લેખિત | હા | મૌખિક પણ હોઈ શકે | **લેખિત કરાર** |

- **Extended warranty** = પૈસા આપી વોરંટી લંબાવવી. **Limited warranty** = અમુક ભાગ જ.

**વોરંટી સેવાના પ્રકાર:** **On-site** (ઇજનેર તમારે ત્યાં) · **Carry-in / Return-to-base** (તમે લઈ જાઓ) · **NBD (Next Business Day)** · **24×7×4** (4 કલાકમાં — સર્વર માટે) · **DMR / KYHD** (Keep Your Hard Drive — બગડેલી ડિસ્ક **પાછી ન આપવી**, ડેટા સુરક્ષા).
- **વોરંટીમાં ન આવે:** પડવું, પાણી, વીજળીનો ઝટકો, seal તૂટવી, બેટરી/ટોનર જેવી વપરાતી ચીજ (Consumables).
- **DOA (Dead on Arrival)** = ડબ્બો ખોલતાં જ બંધ નીકળે → વેચનાર નવું આપે.

### 2. AMC ના પ્રકાર (સીધું પૂછાય)

| | **Comprehensive (CAMC)** | **Non-comprehensive (NCMC)** |
|---|---|---|
| મજૂરી (Service) | ✔ | ✔ |
| **ભાગ (Spare parts)** | **✔ સામેલ** | **✗ અલગ પૈસા** |
| કિંમત | **વધુ** (~સાધનની કિંમતના 8–12%) | ઓછી |

- **Preventive maintenance (PM)** = નિયમિત સફાઈ-તપાસ (દર 3 મહિને) · **Corrective / Breakdown** = બગડે ત્યારે.
- AMC કરારમાં: **સાધનની યાદી, SLA** (કેટલા કલાકમાં જવાબ), **Uptime** (98%), **દંડ (Penalty)**, PM ની સંખ્યા, standby સાધન, સમયગાળો.
- **Uptime % = (કુલ સમય − બંધ સમય) ÷ કુલ સમય × 100**
- **Response time** = ફરિયાદ પછી ઇજનેર કેટલા સમયમાં **આવે / જવાબ આપે** · **Resolution time** = કેટલા સમયમાં **ચાલુ કરે**.
- **MTTR** = સુધારવાનો સરેરાશ સમય (ઓછો સારો) · **MTBF** = બે ખામી **વચ્ચેનો** સરેરાશ સમય (વધુ સારો).

### 3. Hardware Lifecycle — 6 પગલાં

| # | પગલું | શું |
|---|---|---|
| 1 | **Plan** | જરૂરિયાત, બજેટ |
| 2 | **Procure** | ખરીદી — સરકારમાં **GeM** / ટેન્ડર, **GFR 2017** |
| 3 | **Deploy** | ગોઠવવું, **Asset tag**, inventory |
| 4 | **Use & Maintain** | Warranty / AMC, patch, firmware |
| 5 | **Refresh / Replace** | PC ~4–5 વર્ષ, સર્વર ~5–7 વર્ષ |
| 6 | **Dispose** | **ડેટા ભૂંસો** → E-waste |

- **TCO (Total Cost of Ownership)** = ખરીદી + વીજળી + જાળવણી + સહાય + નિકાલ (ફક્ત કિંમત નહીં).
- **Depreciation (ઘસારો)** = હિસાબમાં સાધનની કિંમત દર વર્ષે ઘટતી ગણવી.
- **EOL (End of Life)** = વેચાણ બંધ · **EOSL / EOS (End of Support)** = patch અને ભાગ બંધ → **સુરક્ષા જોખમ**, બદલો.
- **Bathtub curve:** શરૂઆતમાં ખામી વધુ (**Infant mortality**) → વચ્ચે ઓછી → છેડે **ઘસારાથી** વધુ.

### 4. ડેટા ભૂંસવો — NIST SP 800-88

| રીત | અર્થ | ઉદાહરણ |
|---|---|---|
| **Clear** | સોફ્ટવેરથી ઉપર લખવું | Overwrite, factory reset |
| **Purge** | લૅબમાં પણ પાછું ન મળે | **Cryptographic erase, Degaussing** (ફક્ત ચુંબકીય ડિસ્ક — SSD પર નહીં) |
| **Destroy** | ભૌતિક નાશ | Shredding, ઓગાળવું |

- **E-Waste (Management) Rules, 2022** (1 એપ્રિલ 2023 થી): **EPR** (Extended Producer Responsibility) — બનાવનાર પાછું લે; નોંધાયેલા recycler ને જ આપો; CPCB.
- **4 R:** Reduce, Reuse, Recycle, Recover.

## ટ્રિક
- **Warranty = Wait (મફત, શરૂઆતનો સમય); AMC = After (પછી, પૈસે).**
- **Comprehensive = "C = Complete" → ભાગ પણ સામેલ.**
- "**Degauss SSD પર નકામું**" — SSD માં ચુંબક નથી.
- Lifecycle: **"P-P-D-U-R-D"** (Plan, Procure, Deploy, Use, Refresh, Dispose).

## ઉદાહરણ
**ઉદાહરણ 1:** AMC માં પ્રિન્ટરનો ભાગ બદલ્યો અને બિલ આવ્યું. કયો AMC? → **Non-comprehensive**

**ઉદાહરણ 2:** 30 દિવસમાં સાધન 7.2 કલાક બંધ. Uptime? → (720 − 7.2) ÷ 720 = **99%**

**ઉદાહરણ 3:** નિકાલ પહેલાં ગુપ્ત ડેટાવાળી SSD. Degaussing ચાલે? → **ના** → Cryptographic erase / Shred

**ઉદાહરણ 4:** PC ₹50,000; CAMC 10% × 3 વર્ષ; વીજળી ₹3,000/વર્ષ × 5; નિકાલ ₹500. TCO?
- 50,000 + 15,000 + 15,000 + 500 = **₹80,500**
