---
title_gu: એપ્લિકેશન ડેવલપમેન્ટ — છેલ્લી રિવિઝન
title_en: App Development — Last-minute Revision
---

દરેક પ્રકરણના મુખ્ય મુદ્દા અને ટ્રિક, એક જ પાના પર. કંઈ યાદ ન આવે તો પ્રકરણનું શીર્ષક દબાવી આખું પાનું વાંચો.

### 1. [વેબ ટેકનોલોજીના પાયા (HTML, CSS, JavaScript, HTTP)](/ta-app-dev/web-fundamentals)

| Status | જૂથ | યાદ રાખવાના |
|---|---|---|
| **1xx** | માહિતી | 101 |
| **2xx** | **સફળ** | **200 OK**, 201 Created, 204 No Content |
| **3xx** | બીજે મોકલ્યા | **301** કાયમી, **302** હંગામી, 304 Not Modified |
| **4xx** | **તમારી (Client) ભૂલ** | 400, **401** (login નથી), **403** (મનાઈ), **404** (નથી મળ્યું), 429 (બહુ વિનંતી) |
| **5xx** | **સર્વરની ભૂલ** | **500**, 502, **503** (બંધ/વ્યસ્ત), 504 |

- `<!DOCTYPE html>` = આ HTML5 છે · `<h1>` … `<h6>` = મથાળું (h1 **સૌથી મોટું**) · `<p>`, `<br>`, `<hr>` = ફકરો, નવી લાઇન, આડી લીટી · `<a href="">` = લિંક (`target="_blank"` → નવી ટૅબ) · `<img src="" alt="">` = ચિત્ર; `alt` = ચિત્ર ન દેખાય તો લખાણ (**દિવ્યાંગ માટે જરૂરી**) · `<ul>`, `<ol>`, `<li>` = ટપકાં યાદી, નંબર યાદી · `<table>`, `<tr>`, `<th>`, `<td>` = કોષ્ટક, હાર, મથાળું, ખાનું · `<form>`, `<input>` = ફોર્મ · `<div>` / `<span>` = block / inline ડબ્બો
- **"4 = ગ્રાહકની ભૂલ, 5 = સર્વરની ભૂલ."** 401 = "તમે **કોણ**?" · 403 = "ઓળખું છું, પણ **મનાઈ**".
- Box model: **"C-P-B-M"** — ચોકલેટ (Content), કાગળ (Padding), ડબ્બો (Border), ડબ્બા વચ્ચેની જગ્યા (Margin).
- **`#` = id (એક જ), `.` = class (ઘણાં).**
- **301 કાયમી, 302 હંગામી** — "1 = એક જ વાર કાયમ".

### 2. [ફ્રન્ટ-એન્ડ અને બૅક-એન્ડ (Front-end & Back-end)](/ta-app-dev/frontend-backend)
- **React** = **Meta (Facebook)** — library, Virtual DOM, JSX · **Angular** = **Google** — પૂરું framework, TypeScript · **Vue** = Evan You · **TypeScript** = **Microsoft** — JS + પ્રકાર (types) · **Node.js** = Ryan Dahl (2009), Chrome નું V8 engine · **PHP** = Rasmus Lerdorf · **Laravel** = Taylor Otwell · Next.js = Vercel (React પર)
- **MEAN = A for Angular, MERN = R for React.** LAMP માં **M = MySQL**, **P = PHP** (કે Python/Perl).
- **React = Library, Angular = Framework.** React → Facebook; Angular → Google.
- "**View Source માં દેખાય**" → Front-end. "**ડેટાબેઝ પાસવર્ડ**" → **ક્યારેય** front-end માં નહીં.

### 3. [API બનાવવી અને જોડવી (API Development & Integration)](/ta-app-dev/api-development)

| Method | કામ | CRUD | Safe? | **Idempotent?** |
|---|---|---|---|---|
| **GET** | વાંચો | Read | ✔ | ✔ |
| **POST** | નવું બનાવો | Create | ✗ | **✗** |
| **PUT** | **આખું** બદલો | Update | ✗ | ✔ |
| **PATCH** | **થોડું** બદલો | Update | ✗ | ✗ (જરૂરી નહીં) |
| **DELETE** | કાઢો | Delete | ✗ | ✔ |

- **G-P-P-D → R-C-U-D** (Get=Read, Post=Create, Put=Update, Delete).
- **"POST = ટપાલ — બે વાર નાખો તો બે પહોંચે" → Idempotent નહીં.**
- **PUT = આખું ફોર્મ ફરી ભરો; PATCH = એક ખાનું સુધારો (થીગડું).**
- **API = "પૂછો", Webhook = "અમે કહીશું".** Polling (વારંવાર પૂછવું) કરતાં webhook સારું.

### 4. [REST vs GraphQL (સરખામણી)](/ta-app-dev/rest-graphql)

|  | **REST** | **GraphQL** |
|---|---|---|
| Endpoint | **ઘણા** — `/users`, `/orders` | **એક જ** — `/graphql` |
| કોણ નક્કી કરે શું આવશે | **સર્વર** | **Client** |
| **Over-fetching** (વધારે ડેટા) | થાય | **ના** |
| **Under-fetching** (ઓછો ડેટા → વારંવાર બોલાવો) | થાય | **ના** |
| Method | GET, POST, PUT, DELETE | મોટેભાગે **POST** |
| ભૂલ | HTTP status (404, 500) | મોટેભાગે **200** + `errors` ખાનું |
| **Caching** | **સહેલું** (HTTP) | અઘરું |
| Schema / પ્રકાર | વૈકલ્પિક (OpenAPI) | **ફરજિયાત**, strongly typed |
| Version | `/v1`, `/v2` | version વગર; જૂનું field "deprecated" |
| ફાઇલ અપલોડ | સહેલું | અઘરું |
| ક્યારે | સાદું CRUD, public API | **મોબાઇલ**, જટિલ સ્ક્રીન, ઘણા સંબંધ |

- **REST = થાળી, GraphQL = બુફે.** Over = વધારે; Under = ઓછું → **GraphQL બંને ઉકેલે**.
- **"એક endpoint" → GraphQL**, **"ઘણા endpoint" → REST**.
- **Q-M-S:** Query વાંચે, Mutation બદલે, Subscription live.
- GraphQL **ડેટાબેઝ નથી** — નામમાં "Graph / QL" જોઈ ભૂલ ન કરો.

### 5. [UI/UX ડિઝાઇન](/ta-app-dev/ui-ux)

|  | **UI** | **UX** |
|---|---|---|
| પ્રશ્ન | **કેવું દેખાય?** | **કેવું કામ કરે / લાગે?** |
| કામ | રંગ, font, icon, animation | સંશોધન, પ્રવાહ (Flow), ચકાસણી |
| પરિણામ | અંતિમ ડિઝાઇન | Persona, User journey, **Wireframe** |
| ક્રમ | પછી | **પહેલાં** |

- **UI = "I = Image (દેખાવ)", UX = "X = eXperience".**
- ક્રમ **S-W-M-P:** Sketch → Wireframe → Mockup → Prototype.
- **Mockup = ફોટો (સ્થિર), Prototype = વીડિયો ગેમ (ક્લિક થાય).**
- Fitts = **F**inger (બટનનું કદ), Hick = **H**ow many (વિકલ્પ).

### 6. [ક્લાઉડ હોસ્ટિંગ અને સર્વરલેસ](/ta-app-dev/cloud-hosting-serverless)

|  | **On-Prem** | **IaaS** | **PaaS** | **FaaS** | **SaaS** |
|---|---|---|---|---|---|
| Application | તમે | તમે | **તમે** | **તમે** (function) | કંપની |
| Data | તમે | તમે | **તમે** | **તમે** | તમે (આપેલો) |
| Runtime, OS | તમે | **તમે** | કંપની | કંપની | કંપની |
| Server, Storage | તમે | કંપની | કંપની | કંપની | કંપની |
| ઉદાહરણ | પોતાનું | **EC2, Azure VM** | **App Engine, Heroku**, Beanstalk | **AWS Lambda** | **Gmail, Office 365** |

- **Region / Availability Zone** = વિસ્તાર (મુંબઈ) / તેની અંદરનાં અલગ data centre · **Auto-scaling** = ભાર પ્રમાણે સર્વર વધ-ઘટ · **Vertical scaling (Scale up)** = **એ જ** સર્વરમાં વધુ RAM / CPU — મર્યાદા આવે · **Horizontal scaling (Scale out)** = **વધુ સર્વર** + Load balancer · **Elasticity** = જરૂર મુજબ **તરત** વધે અને ઘટે · **Pay-as-you-go** = વાપરો તેટલું · **12-Factor App** = ક્લાઉડ માટે સારી એપના 12 નિયમ (config environment માં, stateless …) · **Cloud-native** = Container + Microservices + CI/CD + API · **Shared Responsibility** = ક્લાઉડની **સુરક્ષા** કંપની; ક્લાઉડ**માં** તમારો ડેટા-પાસવર્ડ **તમે**
- **I-P-F-S:** IaaS → PaaS → FaaS → SaaS — જેમ આગળ જાઓ તેમ **તમારી જવાબદારી ઘટે**.
- **"Serverless = સર્વર નથી" ખોટું** — "સર્વરની **ચિંતા** નથી".
- "OS નો patch કોણ નાખે?" → IaaS: **તમે**; PaaS/SaaS: **કંપની**.
- ક્યારેક જ ચાલતું કામ → **Serverless સસ્તું**; 24 કલાક ભારે ભાર → સામાન્ય સર્વર સસ્તું.

### 7. [માઇક્રોસર્વિસ (Microservices)](/ta-app-dev/microservices)

|  | **Monolith** | **Microservices** |
|---|---|---|
| Deploy | આખી એપ એકસાથે | દરેક સેવા **અલગ** |
| Scaling | આખી એપ વધારવી પડે | **ફક્ત જરૂરી સેવા** |
| ટેકનોલોજી | એક જ ભાષા | દરેકની જુદી ચાલે (**Polyglot**) |
| ડેટાબેઝ | એક સહિયારો | **દરેકનો પોતાનો** (Database per service) |
| ખામી | એક ભૂલ → બધું બંધ થઈ શકે | **Fault isolation** — એક જ સેવા બંધ |
| શરૂઆત | **સહેલી, ઝડપી** | અઘરી |
| Debug / Test | સહેલું | **અઘરું** (ઘણી સેવા, નેટવર્ક) |
| ક્યારે | નાની ટીમ, નવી એપ | મોટી ટીમ, મોટો ભાર |

- **"Mono = એક, Micro = નાના ઘણા."**
- "**સેવા પોતે deploy થાય**", "**પોતાનો ડેટાબેઝ**" → Microservices.
- **Circuit Breaker = ઘરનો MCB** — શોર્ટ થાય તો પડે, પછી ધીમેથી ચકાસે.
- નાની ટીમને microservices **વધારે ગૂંચવણ** આપે — "હંમેશા microservices સારું" વિકલ્પ **ખોટો**.

### 8. [ડોકર અને કન્ટેનર (Docker & Containerization)](/ta-app-dev/docker-containers)

|  | **Virtual Machine** | **Container** |
|---|---|---|
| અંદર શું | **પૂરું OS** (Guest OS) | ફક્ત એપ + લાઇબ્રેરી |
| OS kernel | દરેકનો પોતાનો | **Host નો સહિયારો** |
| વજન | **GB** | **MB** |
| શરૂ થવા | **મિનિટ** | **સેકન્ડ** |
| સંભાળનાર | **Hypervisor** | **Container engine** (Docker) |
| અલગતા (Isolation) | **મજબૂત** | થોડી ઓછી |
| એક સર્વર પર | થોડાં | **ઘણાં** |

- **Dockerfile → (build) → Image → (run) → Container.** Class અને Object જેવું: **Image = Class, Container = Object**.
- `-p 8080:80` → "**બહાર : અંદર**".
- **Namespace = દીવાલ, cgroup = રેશન.**
- ડેટા સાચવવો હોય → **Volume** (નહીં તો કન્ટેનર સાથે જાય).

### 9. [મોબાઇલ પ્લેટફોર્મ — Flutter / React Native](/ta-app-dev/mobile-platforms)

| પ્રકાર | શેમાં બને | ઝડપ | ઉદાહરણ |
|---|---|---|---|
| **Native** | Android: **Kotlin** / Java · iOS: **Swift** / Objective-C | **સૌથી ઝડપી** | Google Maps |
| **Cross-platform** | **Flutter, React Native**, .NET MAUI, Kotlin Multiplatform | લગભગ native |  |
| **Hybrid** | HTML/CSS/JS + WebView: **Ionic, Cordova** | ધીમું |  |
| **Web / PWA** | બ્રાઉઝરમાં | ઇન્ટરનેટ પર આધાર |  |

- **"ફ્લટર — ડાર્ટ — ગૂગલ"; "રિએક્ટ — JS — ફેસબુક".** આ ત્રણ-ત્રણની જોડ ગોખો.
- **Flutter પોતે દોરે, React Native OS પાસે દોરાવે.**
- Android ભાષા: **Kotlin** (2019 થી Google ની પહેલી પસંદ); iOS: **Swift**.
- iOS એપ બનાવવા Mac જોઈએ — Flutter હોય તો પણ.

### 10. [JWT અને OAuth (Authentication)](/ta-app-dev/jwt-oauth)

| ભાગ | શું | ઉદાહરણ |
|---|---|---|
| **Header** | પ્રકાર + algorithm | `{"alg":"HS256","typ":"JWT"}` |
| **Payload** | **Claims** (માહિતી) | `{"sub":"7","role":"clerk","exp":1798700000}` |
| **Signature** | બદલાયું નથી તેની સાબિતી | HMAC(header + "." + payload, secret) |

| પાત્ર | કોણ | "Google થી login" માં |
|---|---|---|
| **Resource Owner** | માણસ | તમે |
| **Client** | એપ જેને છૂટ જોઈએ | મુસાફરી એપ |
| **Authorization Server** | પૂછે અને token આપે | Google Accounts |
| **Resource Server** | જ્યાં ડેટા છે | Google Calendar API |

- **AuthN = "N = Naam (કોણ)", AuthZ = "Z = Zone (ક્યાં જવાય)".** 401 → AuthN, 403 → AuthZ.
- **JWT = "H.P.S"** — Header, Payload, Signature. બે ટપકાં.
- **JWT = પાસનું રૂપ; OAuth = પાસ આપવાની રીત.** બંને સાથે વપરાય — "JWT vs OAuth" સીધી હરીફાઈ નથી.
- OAuth = છૂટ, **OIDC = ઓળખ**.

### 11. [પ્રોગ્રેસિવ વેબ એપ (PWA)](/ta-app-dev/pwa)
- **HTTPS** = સુરક્ષિત જોડાણ — **ફરજિયાત** · **Web App Manifest** (`manifest.json`) = નામ, **આઇકન**, રંગ, શરૂઆતનું પાનું → "Add to Home Screen" · **Service Worker** (`sw.js`) = પાછળ ચાલતી JS ફાઇલ: **offline, cache, push notification**
- **PWA = H-M-S:** **H**TTPS, **M**anifest, **S**ervice Worker.
- **Manifest = ઓળખપત્ર (આઇકન, નામ); Service Worker = કામદાર (offline, push).**
- "Offline કોણ કરાવે?" → **Service Worker**. "Home Screen આઇકન?" → **Manifest**.
