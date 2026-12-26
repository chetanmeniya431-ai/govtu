---
title_gu: MeghRaj (GI Cloud), GCC અને ડેટા સાર્વભૌમત્વ
title_en: MeghRaj GI Cloud, Government Community Cloud and Data Sovereignty
section: ta-data-centre
order: 8
marks_weight: 5
---

## આ શું છે?
- **MeghRaj (મેઘરાજ) = GI Cloud (Government of India Cloud)** = સરકારનો **ક્લાઉડ કાર્યક્રમ**, જેથી દરેક વિભાગને પોતાનું સર્વર-રૂમ ન બાંધવું પડે. **MeitY** (તે વખતે DeitY) એ શરૂ કર્યો, ચલાવે **NIC**; NIC ની National Cloud સેવા **ફેબ્રુઆરી 2014** માં શરૂ.
- **GCC (Government Community Cloud)** = ખાનગી કંપનીનું ક્લાઉડ, પણ **ફક્ત સરકારી ગ્રાહક** માટે **અલગ ભાગ** — કોલોનીમાં સરકારી કર્મચારીનો અલગ બ્લૉક.
- **Data Sovereignty (ડેટા સાર્વભૌમત્વ)** = ડેટા **જે દેશમાં છે તેના કાયદા** તેને લાગુ પડે. ભારતનો સરકારી ડેટા **ભારતમાં જ** રહે, જેથી બીજા દેશના કાયદા ન લાગે.

## નિયમ
### 1. MeghRaj ના હેતુ
- સાધનોનો **સારો ઉપયોગ**, એક જ કામ ફરી ન કરવું · **ઝડપથી** ઈ-સેવા શરૂ · ધોરણ અને સુરક્ષા · એપનો **ફરી ઉપયોગ** (eGov AppStore).
- માળખું: **National Cloud (NIC)** + **State Clouds (SDC)** + **પસંદ થયેલી ખાનગી કંપનીઓ (Empanelled CSP)**.

### 2. ખાનગી કંપનીની પ્રક્રિયા (ખાસ)

| પગલું | કોણ |
|---|---|
| 1. અરજી | Cloud Service Provider (AWS, Azure, Google, Jio, Yotta, ESDS, Sify…) |
| 2. શરતો તપાસ, **Empanelment** | **MeitY** |
| 3. **Audit** | **STQC** (Standardisation Testing and Quality Certification) |
| 4. ખરીદી | વિભાગ → **GeM** પોર્ટલ |

**Empanel થતા 3 deployment મોડેલ:**

| મોડેલ | અર્થ |
|---|---|
| **Public Cloud** | સામાન્ય, સહિયારું |
| **Virtual Private Cloud (VPC)** | તાર્કિક રીતે અલગ |
| **Government Community Cloud (GCC)** | **ફક્ત સરકારી** ગ્રાહક, **ભૌતિક/તાર્કિક અલગ** |

- **શરત:** ડેટા સેન્ટર **ભારતમાં**, ડેટા ભારતની **બહાર ન જાય**, **ISO 27001, 27017, 27018, 20000**; STQC ની સમયાંતરે તપાસ.

### 3. GCC ની સેવાઓ
- **Compute (VM), Storage, Database, Backup, DR, Load Balancer, WAF, Monitoring, Analytics, AI**. IaaS, PaaS, SaaS.
- **NIC Cloud (MeghRaj) પરની સેવાઓ:** DigiLocker, eOffice, eHospital, MyGov, NIC ઈમેલ … (ઘણી સરકારી એપ).
- **MeghRaj 2.0** — આધુનિક રૂપ (NIC); ઑક્ટોબર 2026 સુધીમાં **2,330 વિભાગ/સંસ્થા** સેવા લે છે.
- **Cloud Selection Framework (MeitY, માર્ચ 2026):** ડેટાની સંવેદનશીલતા પ્રમાણે ક્લાઉડ પસંદ કરો; **NIC અને State Data Centre ને પ્રથમ પસંદગી**, જરૂર પડે Hybrid.

### 4. ત્રણ સરખા લાગતા શબ્દો (ફસામણી)

| શબ્દ | અર્થ |
|---|---|
| **Data Residency** | ડેટા **ક્યાં સચવાયો** (જગ્યા) |
| **Data Sovereignty** | **કોના કાયદા** લાગુ પડે |
| **Data Localisation** | કાયદાથી **ફરજ** — દેશમાં જ રાખો |

- ભારતમાં ઉદાહરણ: **RBI, એપ્રિલ 2018** — ચુકવણીનો ડેટા ફક્ત ભારતમાં · **CERT-In 2022** — log 180 દિવસ ભારતમાં · DPDP Act — સરકાર અમુક દેશમાં ડેટા મોકલવા **પ્રતિબંધ** મૂકી શકે (Negative list).
- **કેમ જરૂરી?** US ના **CLOUD Act (2018)** થી અમેરિકી કંપની પાસેનો ડેટા US સરકાર માગી શકે.
- **Sovereign Cloud** = ડેટા, કામગીરી અને ટેકનોલોજી ત્રણે દેશના કાબૂમાં.

### 5. ગુજરાત
- **GSDC (Gujarat State Data Centre)** — રાજ્યનો private cloud; સંભાળ **DST / GIL**; GSWAN સાથે જોડાયેલું.

## ટ્રિક
- **MeghRaj = GI Cloud = NIC + MeitY.** Audit કરે **STQC**, empanel કરે **MeitY**.
- **GCC અહીં = Government Community Cloud**, "Global Capability Centre" નહીં (ગુજરાતની GCC Policy માં તે બીજો અર્થ છે!).
- **Residency = Room (ક્યાં), Sovereignty = Sarkar (કોનો કાયદો), Localisation = Law (ફરજ).**

## ઉદાહરણ
**ઉદાહરણ 1:** MeghRaj ના ક્લાઉડ આપનારની સુરક્ષા-તપાસ કોણ કરે? → **STQC**

**ઉદાહરણ 2:** ફક્ત સરકારી વિભાગો માટે અલગ રાખેલું ક્લાઉડ કયું NIST મોડેલ? → **Community Cloud**

**ઉદાહરણ 3:** ડેટા ભારતમાં છે, પણ કંપની વિદેશી છે અને વિદેશી કાયદો લાગે એવો ભય. કયો પ્રશ્ન? → **Data Sovereignty** (Residency ભારતમાં હોવા છતાં)

**ઉદાહરણ 4:** RBI નો આદેશ "payment data only in India" = → **Data Localisation**
