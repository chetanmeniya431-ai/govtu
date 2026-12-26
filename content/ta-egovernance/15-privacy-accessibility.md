---
title_gu: પ્રાઇવસી, ડેટા પ્રોટેક્શન અને એક્સેસિબિલિટી
title_en: Privacy, Data Protection, Accessibility and Inclusive Digital Services
section: ta-egovernance
order: 15
marks_weight: 5
---

## આ શું છે?
- **Privacy (ગોપનીયતા)** = તમારી માહિતી પર **તમારો કાબૂ** — કોણ જુએ, શેના માટે.
- **Data Protection (ડેટા પ્રોટેક્શન)** = તે માહિતી **સુરક્ષિત રાખવાની રીતો અને નિયમો**.
- **Security** = તાળું; **Privacy** = કોને ચાવી આપવી તેનો **હક**. (તાળું હોય તો પણ માલિક જ વાંચી લે → privacy નથી.)
- **Accessibility (એક્સેસિબિલિટી)** = વેબસાઇટ **દિવ્યાંગ** પણ વાપરી શકે — અંધ વ્યક્તિને screen reader વાંચી સંભળાવે.
- **Inclusive (સમાવેશી)** = ગામડું, વૃદ્ધ, ઓછું ભણેલા, જુદી ભાષા — **બધા** માટે.

## નિયમ
### 1. ગોપનીયતાના સિદ્ધાંતો

| સિદ્ધાંત | અર્થ |
|---|---|
| **Lawfulness, Consent** | સંમતિ / કાયદેસર કારણ |
| **Purpose Limitation** | જે કામ માટે લીધું **તે જ** |
| **Data Minimisation** | **જરૂર પૂરતું જ** લો |
| **Accuracy** | સાચું, સુધારી શકાય |
| **Storage Limitation** | કામ પૂરું → ભૂંસો |
| **Security** | એન્ક્રિપ્શન, હક |
| **Accountability** | જવાબદાર કોણ |

- **PII** (Personally Identifiable Information) = નામ, આધાર, ફોન. **Sensitive** = આરોગ્ય, બાયોમેટ્રિક, પૈસા.
- **Privacy by Design** (Ann Cavoukian) = શરૂઆતથી જ ગોપનીયતા; **by Default** = મૂળ સેટિંગ જ ખાનગી.
- **PIA / DPIA** = સિસ્ટમ બનાવતાં પહેલાં ગોપનીયતાની અસર તપાસો.

| | **Anonymisation** | **Pseudonymisation** | **Masking** |
|---|---|---|---|
| શું | ઓળખ **કાયમ** હટાવો | નામની જગ્યાએ **કોડ**, ચાવી અલગ | થોડું છુપાવો (XXXX-XXXX-1234) |
| પાછું? | **ના** | **હા** | થોડું દેખાય |

- કાયદો: **DPDP Act, 2023**, પુટ્ટાસ્વામી (2017) — અનુચ્છેદ 21. (આખી વિગત: સાયબર સિક્યોરિટીમાં DPDP પાનું.)

### 2. Accessibility — GIGW અને WCAG (ખાસ)

| મુદ્દો | વિગત |
|---|---|
| **GIGW** | **Guidelines for Indian Government Websites (and apps)** — **NIC**, 2009; આવૃત્તિ **3.0 (2023)** — CERT-In, STQC સાથે |
| **WCAG** | **Web Content Accessibility Guidelines — W3C**; GIGW 3.0 = **WCAG 2.1 AA** |
| ચકાસણી | **STQC** — "Certified Quality Website" પ્રમાણપત્ર |
| કાયદો | **RPwD Act, 2016** (21 પ્રકારની દિવ્યાંગતા) |
| અભિયાન | **સુગમ્ય ભારત (Accessible India), 3 ડિસેમ્બર 2015** |
| અદાલત | **Pragya Prasun કેસ, 30 એપ્રિલ 2025** — ડિજિટલ પહોંચ **અનુચ્છેદ 21** નો ભાગ; e-KYC દિવ્યાંગ માટે સહેલું કરો |

**WCAG ના 4 સિદ્ધાંત — POUR:**

| | અર્થ | ઉદાહરણ |
|---|---|---|
| **P**erceivable | **જોઈ/સાંભળી** શકાય | ફોટામાં **alt text**, વીડિયોમાં caption |
| **O**perable | **ચલાવી** શકાય | **ફક્ત keyboard** થી |
| **U**nderstandable | **સમજાય** | સાદી ભાષા, સ્પષ્ટ ભૂલ-સંદેશ |
| **R**obust | **બધાં સાધન** પર | screen reader સાથે, સાચું HTML |

- **સ્તર: A < AA < AAA.** AA માં અક્ષર-પૃષ્ઠભૂમિનો **contrast ઓછામાં ઓછો 4.5 : 1** (મોટા અક્ષર 3 : 1).

```html
<img src="cm.jpg" alt="મુખ્યમંત્રી શાળાનું ઉદ્ઘાટન કરે છે">
<label for="mob">મોબાઇલ નંબર</label> <input id="mob" type="tel">
```

- **સહાયક સાધન:** Screen reader (**NVDA** — મફત, JAWS, TalkBack), Braille display, Magnifier, Voice typing.

### 3. સમાવેશી સેવા — કેવી રીતે?
**ભાષા** (BHASHINI — 22 ભાષા) · **ઓછા ડેટામાં** ચાલે · **Offline / IVRS / SMS** · **Assisted** (CSC નો VLE) · મોટા અક્ષર, icon, અવાજ · એક જ રીત ફરજિયાત નહીં (OTP **અથવા** આંગળી **અથવા** ચહેરો) · મહિલા, વૃદ્ધ, આદિવાસી વિસ્તાર.
- **Universal Design** = શરૂઆતથી **બધા** માટે (પછીથી સુધારા નહીં).

## ટ્રિક
- **POUR = "રેડો": જુઓ – ચલાવો – સમજો – ચાલે.**
- **GIGW = ભારત (NIC), WCAG = દુનિયા (W3C).**
- **Anonymise = પાછું નહીં; Pseudonymise = ચાવીથી પાછું.**
- 3 ડિસેમ્બર = **વિશ્વ દિવ્યાંગ દિવસ** → સુગમ્ય ભારત એ જ દિવસે.

## ઉદાહરણ
**ઉદાહરણ 1:** રંગ `#777777` સફેદ પર — contrast 4.48 : 1. AA પાસ? → **ના** (4.5 જોઈએ); `#767676` = 4.54 → **હા**

**ઉદાહરણ 2:** શાળા-એપ વિદ્યાર્થીની location માગે, જરૂર નથી. કયો સિદ્ધાંત તૂટે? → **Data Minimisation**

**ઉદાહરણ 3:** ફોટામાં alt text નથી. POUR નો કયો? → **Perceivable**

**ઉદાહરણ 4:** નામની જગ્યાએ "P-1024", યાદી અલગ લૉકરમાં. → **Pseudonymisation**
