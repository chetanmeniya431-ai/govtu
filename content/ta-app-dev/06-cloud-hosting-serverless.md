---
title_gu: ક્લાઉડ હોસ્ટિંગ અને સર્વરલેસ
title_en: Cloud-based Application Hosting and Serverless
section: ta-app-dev
order: 6
marks_weight: 4
---

## આ શું છે?
- **Hosting (હોસ્ટિંગ)** = તમારી વેબસાઇટ/એપને એવા કમ્પ્યુટર પર મૂકવી જે **24 કલાક ચાલુ** રહે અને ઇન્ટરનેટથી ખૂલે.
- **Cloud (ક્લાઉડ)** = પોતાનું સર્વર ખરીદવાને બદલે **ભાડે** લેવું; જેટલું વાપરો તેટલું બિલ — **વીજળીના મીટર** જેવું.
- **Serverless (સર્વરલેસ)** = સર્વર છે તો ખરા, પણ **તમારે સંભાળવાના નહીં**; કોડ આપો, કોઈ બોલાવે ત્યારે જ ચાલે. **ઓટો-રિક્ષા** જેવું: બેસો તેટલું જ ભાડું; ઊભી હોય તો મફત.

## નિયમ
### 1. હોસ્ટિંગના પ્રકાર

| પ્રકાર | કેવું | રહેઠાણ સાથે સરખામણી |
|---|---|---|
| **Shared** | એક સર્વર, ઘણી સાઇટ — સસ્તું | છાત્રાલય |
| **VPS** | વર્ચ્યુઅલ ભાગ પોતાનો | ફ્લૅટ |
| **Dedicated** | આખું સર્વર | બંગલો |
| **Cloud** | વધ-ઘટ થાય (Elastic) | હોટેલ — જોઈએ તેટલા રૂમ |
| **Static / CDN** | ફક્ત HTML/CSS/JS | નોટિસ બોર્ડ |

### 2. સેવાનાં મોડેલ — કોણ શું સંભાળે? (ખાસ)

| | **On-Prem** | **IaaS** | **PaaS** | **FaaS** | **SaaS** |
|---|---|---|---|---|---|
| Application | તમે | તમે | **તમે** | **તમે** (function) | કંપની |
| Data | તમે | તમે | **તમે** | **તમે** | તમે (આપેલો) |
| Runtime, OS | તમે | **તમે** | કંપની | કંપની | કંપની |
| Server, Storage | તમે | કંપની | કંપની | કંપની | કંપની |
| ઉદાહરણ | પોતાનું | **EC2, Azure VM** | **App Engine, Heroku**, Beanstalk | **AWS Lambda** | **Gmail, Office 365** |

- **પિઝા:** ઘરે બનાવો (On-prem) · લોટ-ઓવન ભાડે (IaaS) · તૈયાર base, topping તમે (PaaS) · હોટેલમાં ખાઓ (SaaS).

### 3. Serverless અને FaaS
- **FaaS (Function as a Service)** = એક **ઘટના (Event)** બને → એક **function** ચાલે → બંધ.
- **BaaS (Backend as a Service)** = તૈયાર login, database (Firebase, Supabase).

| | સામાન્ય સર્વર | **Serverless** |
|---|---|---|
| સર્વર સંભાળવું | તમે | કંપની |
| વધ-ઘટ (Scaling) | ગોઠવવું પડે | **આપમેળે, 0 સુધી** |
| બિલ | ચાલુ હોય ત્યાં સુધી | **ફક્ત ચાલે ત્યારે** (વિનંતી + મિલી-સેકન્ડ) |
| પહેલી વિનંતી | ઝડપી | **Cold start** — થોડું મોડું |
| લાંબું કામ | થાય | મર્યાદા (AWS Lambda: **15 મિનિટ**) |
| યાદશક્તિ | રાખી શકાય | **Stateless** — ડેટા બહાર (S3, DB) |

- ઉદાહરણ: **AWS Lambda** (2014, પ્રખ્યાત પહેલું), **Azure Functions**, **Google Cloud Run functions**, Cloudflare Workers.
- **ખામી:** Cold start, **Vendor lock-in**, debug અઘરું, લાંબા કામ માટે નહીં.

### 4. એપ ક્લાઉડ પર મૂકવાનાં પગલાં
**કોડ (Git) → Build → Container / Package → Domain + DNS → HTTPS (TLS) → Load Balancer + Auto-scaling → Database (managed) → Monitoring + Backup**

### 5. ખાસ શબ્દો

| શબ્દ | અર્થ |
|---|---|
| **Region / Availability Zone** | વિસ્તાર (મુંબઈ) / તેની અંદરનાં અલગ data centre |
| **Auto-scaling** | ભાર પ્રમાણે સર્વર વધ-ઘટ |
| **Vertical scaling (Scale up)** | **એ જ** સર્વરમાં વધુ RAM / CPU — મર્યાદા આવે |
| **Horizontal scaling (Scale out)** | **વધુ સર્વર** + Load balancer |
| **Elasticity** | જરૂર મુજબ **તરત** વધે અને ઘટે |
| **Pay-as-you-go** | વાપરો તેટલું |
| **12-Factor App** | ક્લાઉડ માટે સારી એપના 12 નિયમ (config environment માં, stateless …) |
| **Cloud-native** | Container + Microservices + CI/CD + API |
| **Shared Responsibility** | ક્લાઉડની **સુરક્ષા** કંપની; ક્લાઉડ**માં** તમારો ડેટા-પાસવર્ડ **તમે** |

- **ક્લાઉડ પર ખસેડવું — 6 R:** Rehost (Lift & Shift), Replatform, Refactor, Repurchase, Retain, Retire.
- સરકારી ભારત: **MeghRaj (GI Cloud)** — ગુજરાતમાં **GSDC**.

## ટ્રિક
- **I-P-F-S:** IaaS → PaaS → FaaS → SaaS — જેમ આગળ જાઓ તેમ **તમારી જવાબદારી ઘટે**.
- **"Serverless = સર્વર નથી" ખોટું** — "સર્વરની **ચિંતા** નથી".
- "OS નો patch કોણ નાખે?" → IaaS: **તમે**; PaaS/SaaS: **કંપની**.
- ક્યારેક જ ચાલતું કામ → **Serverless સસ્તું**; 24 કલાક ભારે ભાર → સામાન્ય સર્વર સસ્તું.

## ઉદાહરણ
**ઉદાહરણ 1:** ફોટો અપલોડ થાય ત્યારે તેનું નાનું રૂપ (thumbnail) બનાવવું. યોગ્ય? → **FaaS (Lambda)** — ઘટના આધારિત

**ઉદાહરણ 2:** ટીમને ફક્ત કોડ લખવો છે, OS સંભાળવું નથી, પણ એપ સતત ચાલે. → **PaaS**

**ઉદાહરણ 3:** પરિણામના દિવસે 100 ગણો ટ્રાફિક, બીજા દિવસે સામાન્ય. ક્લાઉડનો કયો ગુણ? → **Elasticity (Auto-scaling)**

**ઉદાહરણ 4:** Function 20 મિનિટ ચાલતી રહે એવું કામ Lambda પર? → **નહીં** (મર્યાદા 15 મિનિટ) → Container / VM
