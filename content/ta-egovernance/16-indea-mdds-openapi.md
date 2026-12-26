---
title_gu: IndEA, MDDS, Open API પોલિસી અને ServicePlus
title_en: IndEA, Metadata and Data Standards (MDDS), Open API Policy, ServicePlus
section: ta-egovernance
order: 16
marks_weight: 5
---

## આ શું છે?
- **Enterprise Architecture (EA)** = આખી સંસ્થાના IT નો **નકશો** — શહેરનો માસ્ટર પ્લાન: કયો રસ્તો ક્યાં, પાણીની લાઇન ક્યાં.
- **IndEA (India Enterprise Architecture)** = સરકાર માટે એવો માસ્ટર પ્લાન, જેથી બધા વિભાગ **"એક સરકાર" (ONE Government)** તરીકે કામ કરે.
- **Metadata (મેટાડેટા)** = **ડેટા વિશેનો ડેટા** — પુસ્તકનું નામ, લેખક, વર્ષ. **MDDS (Metadata and Data Standards)** = દરેક વિભાગ "જન્મતારીખ" **એક જ રીતે** લખે તેનું ધોરણ.
- **ServicePlus (સર્વિસપ્લસ)** = કોડ લખ્યા વગર **ઈ-સેવા બનાવવાનું** તૈયાર મંચ.

## નિયમ
### 1. IndEA (સિલેબસમાં નામથી)

| મુદ્દો | વિગત |
|---|---|
| કોણ | **MeitY** (STQC ની સમિતિ); ધોરણ: **ઑક્ટોબર 2018** |
| ધ્યેય | **ONE Government** — નાગરિકને એક જ સરકાર દેખાય |
| આધાર | TOGAF જેવી પદ્ધતિ |
| આગળ | **Agile IndEA** (2019), **InDEA 2.0** (India **Digital Ecosystem** Architecture — મુસદ્દો, જાન્યુ. 2022) |

**8 Reference Models:**

| મોડેલ | પ્રશ્ન |
|---|---|
| **Performance** | પરિણામ કેવી રીતે માપવું? |
| **Business** | કઈ સેવા, કઈ પ્રક્રિયા? |
| **Application** | કઈ એપ? |
| **Data** | કયો ડેટા, કયું ધોરણ? |
| **Technology** | કયાં સર્વર, નેટવર્ક? |
| **Integration** | કેવી રીતે જોડાય? (API) |
| **Security** | સુરક્ષા |
| **Governance** | કોણ નક્કી કરે? |

- EA ના મૂળ 4 થર: **Business → Application → Data → Technology (B-A-D-T)**.
- ફાયદા: એક જ કામ ફરી નહીં (**Reuse**), ખર્ચ ઓછો, interoperability, નાગરિકને સીધી-સાદી સેવા.

### 2. MDDS અને Metadata (ખાસ)

| Metadata નો પ્રકાર | શું | ફોટાનું ઉદાહરણ |
|---|---|---|
| **Descriptive** | શોધવા માટે | નામ, વિષય |
| **Structural** | રચના | આલ્બમમાં ક્રમ |
| **Administrative** | સંભાળ, હક | કૅમેરા, તારીખ, copyright |

- **MDDS – Demographic** (આવૃત્તિ 1.1, નવેમ્બર 2011): બે ભાગ — **Person Identification** (નામ, લિંગ, જન્મતારીખ, સરનામું) અને **Land Region Codification** (રાજ્ય, જિલ્લો, તાલુકો, ગામના **કોડ**).
- દરેક ડેટા-ભાગ (Data element) માટે: નામ, વ્યાખ્યા, પ્રકાર, **લંબાઈ**, મંજૂર કિંમત. ક્ષેત્ર પ્રમાણે MDDS: આરોગ્ય, શિક્ષણ, પંચાયત, કૃષિ…
- **LGD (Local Government Directory)** — lgdirectory.gov.in: દરેક **ગામ, પંચાયત, વોર્ડનો કાયમી કોડ** (પંચાયતી રાજ મંત્રાલય).
- પોર્ટલ: **egovstandards.gov.in**. દુનિયાનું ધોરણ: **ISO/IEC 11179** (metadata registry). **Semantic interoperability** નો પાયો.

| પહેલાં (ધોરણ વગર) | MDDS પછી |
|---|---|
| `01/02/2000`, `1-Feb-00`, `2000.2.1` | એક જ રીત: `DD/MM/YYYY` |
| "M", "પુરુષ", "1" | નક્કી કોડ |

### 3. Open API Policy (2015)

| મુદ્દો | વિગત |
|---|---|
| નામ | **Policy on Open Application Programming Interfaces (APIs) for Government of India** |
| ક્યારે | **જુલાઈ 2015**, DeitY (હાલ MeitY) |
| કહે | સરકારી સિસ્ટમ પોતાનો ડેટા અને કામ **API થી ખોલે**, જેથી બીજા વિભાગ/નાગરિક વાપરે |
| લાગુ | કેન્દ્ર સરકારની બધી સંસ્થા; રાજ્ય અપનાવી શકે |
| અમલ | **API Setu** (માર્ચ 2020) |

- હેતુ: સિસ્ટમ **interoperable**, ડેટા **ઝડપથી** અને **સુરક્ષિત** મળે, સમાન ધોરણ, દસ્તાવેજ સાથે.
- **ભાઈ-બહેન નીતિઓ:** Open **Standards** (2010) · Open **Source** Software (2015) · Open **API** (2015) · Collaborative Application Development — source code ખોલવો (2015).

### 4. ServicePlus (ઝલક)

| મુદ્દો | વિગત |
|---|---|
| બનાવ્યું | **NIC** |
| શું | **Metadata-based e-Service Delivery Framework** — **Low-code** |
| પોર્ટલ | serviceonline.gov.in |
| કેવી રીતે | વિભાગ જાતે **ફોર્મ દોરે → workflow ગોઠવે → પ્રમાણપત્ર નમૂનો** → સેવા તૈયાર (દિવસોમાં) |
| જોડાણ | આધાર, DigiLocker, eSign, ચુકવણી, SMS |
| સેવાના પ્રકાર | **Regulatory** (લાઇસન્સ), **Statutory** (જન્મ-મરણ), **Developmental** (યોજના), **Consumer utility** (બિલ) |

- એક જ મંચ, ઘણાં રાજ્ય (**Multi-tenant**). સેવાનો અધિકાર કાયદાની સમયમર્યાદા પર નજર.

## ટ્રિક
- **IndEA = નકશો, MDDS = શબ્દકોશ, Open API = દરવાજો, ServicePlus = કારખાનું.**
- IndEA ના 8: **"P-B-A-D-T + I-S-G"**.
- **Metadata = પુસ્તકનું કાર્ડ, પુસ્તક નહીં.**
- વર્ષ: **Open Standards 2010, MDDS 2011, NDSAP 2012, Open API 2015, IndEA 2018, API Setu 2020.**

## ઉદાહરણ
**ઉદાહરણ 1:** ફોટો `IMG1.jpg` નું કદ, તારીખ, GPS = ? → **Metadata**

**ઉદાહરણ 2:** તાલુકા કચેરીને 7 દિવસમાં નવી ઑનલાઇન અરજી બનાવવી, developer નથી. → **ServicePlus** (low-code)

**ઉદાહરણ 3:** IndEA નો મુખ્ય ધ્યેય? → **ONE Government**

**ઉદાહરણ 4:** બે વિભાગમાં એક જ ગામના જુદા સ્પેલિંગ → ડેટા ન મળે. ઉપાય? → **LGD કોડ / MDDS**
