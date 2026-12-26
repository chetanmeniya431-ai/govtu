---
title_gu: સોફ્ટવેર લાઇસન્સ અને EULA
title_en: Software Licensing Basics and EULA
section: ta-licenses
order: 1
marks_weight: 4
---

## આ શું છે?
- **Software License (સોફ્ટવેર લાઇસન્સ)** = સોફ્ટવેર **વાપરવાની શરતી છૂટ**. તમે સોફ્ટવેર "ખરીદતા" નથી, **વાપરવાનો અધિકાર** ખરીદો છો — સિનેમાની ટિકિટ જેવું: ફિલ્મ જોઈ શકો, ફિલ્મના માલિક ન બનો.
- **EULA (End User License Agreement)** = "**I Agree**" દબાવતા પહેલાં દેખાતો લાંબો **કરાર** — વાપરનાર અને કંપની વચ્ચે: શું કરી શકાય, શું નહીં.
- સોફ્ટવેર પર **Copyright (કૉપીરાઇટ)** લાગે — ભારતમાં **કૉપીરાઇટ અધિનિયમ, 1957** હેઠળ કમ્પ્યુટર પ્રોગ્રામ "literary work" ગણાય.

## નિયમ
### 1. કિંમત અને છૂટ પ્રમાણે પ્રકાર (ખાસ)

| પ્રકાર | મફત? | સોર્સ કોડ? | ઉદાહરણ |
|---|---|---|---|
| **Proprietary (Commercial)** | ના | ના | Windows, MS Office, Photoshop |
| **Freeware** | **હા, કાયમ** | **ના** | WhatsApp, Chrome, Adobe Acrobat Reader |
| **Shareware / Trialware** | **થોડા દિવસ** કે અડધી સુવિધા, પછી પૈસા | ના | WinRAR (40 દિવસ) |
| **Freemium** | મૂળ મફત, વધારાનું પૈસે | ના | Canva, Zoom |
| **Adware** | મફત, પણ **જાહેરાત** | ના | |
| **Open Source / FOSS** | મોટેભાગે | **હા** | Linux, LibreOffice, Firefox |
| **Public Domain** | હા, કોઈ હક નહીં | હા | SQLite |

- **Freeware ≠ Open Source:** freeware મફત છે પણ કોડ બંધ. **Free software** (FSF) માં "free" = **સ્વતંત્રતા**, મફત નહીં ("free speech, not free beer").

### 2. ચુકવણી અને વપરાશ પ્રમાણે

| મોડેલ | અર્થ | ઉદાહરણ |
|---|---|---|
| **Perpetual (કાયમી)** | **એક વાર** પૈસા, કાયમ વપરાશ (update/સહાય માટે અલગ) | Office 2024 |
| **Subscription** | **દર મહિને/વર્ષે** પૈસા, બંધ કરો તો વપરાશ બંધ | Microsoft 365, Adobe CC |
| **Per-user / Named user** | નક્કી માણસ દીઠ | |
| **Per-device** | મશીન દીઠ | |
| **Concurrent (Floating)** | **એકસાથે** કેટલા — 50 કર્મચારી, 10 લાઇસન્સ | |
| **Site / Enterprise / Volume** | આખી સંસ્થા | |
| **OEM** | નવા PC **સાથે જ**; બીજા મશીનમાં **ન ખસે** | લૅપટોપનું Windows |
| **Per-core / Per-CPU** | સર્વરના core દીઠ | Oracle, SQL Server |
| **CAL** (Client Access License) | સર્વર વાપરનાર દીઠ | Windows Server |
| **Academic / Educational** | વિદ્યાર્થી-શિક્ષક માટે સસ્તું કે મફત; **ધંધામાં ન ચાલે** | |
| **Metered / Pay-per-use** | વાપરો તેટલું | Cloud API |

### 3. EULA માં શું હોય?
- **Grant** (શું છૂટ) · **Restrictions** (કૉપી, ભાડે, **reverse engineering** મનાઈ) · **કેટલાં મશીન** · **Warranty disclaimer** ("જેવું છે તેવું" — as-is) · **Limitation of liability** · **Termination** (તોડો તો રદ) · **Data collection** · કયો કાયદો લાગુ.
- **Clickwrap** = "I Agree" દબાવવું · **Shrinkwrap** = બૉક્સ ખોલ્યું એટલે મંજૂર · **Browsewrap** = સાઇટ વાપરો એટલે મંજૂર. · **SLA** થી જુદું: SLA = સેવાની ગુણવત્તાનો કરાર.

### 4. કાયદો અને ચાંચિયાગીરી (Piracy)
- **Piracy** = લાઇસન્સ વગર કૉપી/વપરાશ. પ્રકાર: End-user copying, Counterfeiting (નકલી), Internet piracy, **Hard-disk loading** (દુકાનદાર નાખી આપે), Softlifting (એક લાઇસન્સ, ઘણાં PC).
- **કૉપીરાઇટ અધિનિયમ કલમ 63B:** ચાંચિયા નકલ જાણી જોઈને વાપરવી → **7 દિવસથી 3 વર્ષ** જેલ + **₹50,000 થી ₹2 લાખ** દંડ. હક: લેખકના મૃત્યુ પછી **60 વર્ષ**.
- **SAM (Software Asset Management)** = સંસ્થામાં કેટલાં લાઇસન્સ, કેટલાં વપરાય તેનો હિસાબ (**ISO/IEC 19770**) → audit માં દંડ ન થાય, નકામા પૈસા બચે.
- સરકારમાં ખરીદી: **GeM** પોર્ટલ; open source ને પ્રાથમિકતા: **"Policy on Adoption of Open Source Software for Government of India" (2015)**.

### 5. સોફ્ટવેર હકના 4 પ્રકાર (IPR)
**Copyright** (કોડ) · **Patent** (શોધ) · **Trademark** (નામ, લોગો) · **Trade secret** (ગુપ્ત algorithm).

## ટ્રિક
- **Freeware = મફત પણ બંધ ડબ્બો; Open source = ખુલ્લી રેસિપી; Shareware = ચાખો, પછી ખરીદો.**
- **OEM = "મશીન સાથે જન્મે, મશીન સાથે મરે".**
- **Perpetual = ઘર ખરીદવું; Subscription = ભાડે રહેવું.**
- "I Agree" = **EULA (Clickwrap)**.

## ઉદાહરણ
**ઉદાહરણ 1:** WhatsApp મફત છે પણ કોડ મળતો નથી. પ્રકાર? → **Freeware**

**ઉદાહરણ 2:** 100 કર્મચારી, એક સમયે વધુમાં વધુ 20 વાપરે. સસ્તું લાઇસન્સ? → **Concurrent (Floating)** — 20 પૂરતાં

**ઉદાહરણ 3:** જૂના લૅપટોપનું OEM Windows નવા PC માં નાખી શકાય? → **ના**

**ઉદાહરણ 4:** 30 દિવસ મફત, પછી પૈસા. → **Shareware / Trialware**
