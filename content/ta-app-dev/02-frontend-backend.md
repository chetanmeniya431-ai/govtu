---
title_gu: ફ્રન્ટ-એન્ડ અને બૅક-એન્ડ (Front-end & Back-end)
title_en: Front-end and Back-end Development
section: ta-app-dev
order: 2
marks_weight: 4
---

## આ શું છે?
- હોટેલ જેવું વિચારો:
  - **Front-end (ફ્રન્ટ-એન્ડ)** = **ડાઇનિંગ હૉલ, મેનુ** — જે વપરાશકર્તા **જુએ અને અડે** (બ્રાઉઝરમાં ચાલે — **Client-side**).
  - **Back-end (બૅક-એન્ડ)** = **રસોડું** — દેખાય નહીં, પણ ખરું કામ અહીં (**Server-side**): નિયમ, ગણતરી, ડેટાબેઝ.
  - **API** = **વેઇટર** — ઓર્ડર લઈ જાય, વાનગી લાવે.
- **Full-stack developer** = બંને જાણે.

## નિયમ
### 1. સરખામણી

| | **Front-end** | **Back-end** |
|---|---|---|
| ક્યાં ચાલે | બ્રાઉઝર | સર્વર |
| ભાષા | **HTML, CSS, JavaScript**, TypeScript | **PHP, Java, Python, Node.js, C#, Go** |
| Framework | **React, Angular, Vue**, Svelte | **Laravel** (PHP), **Spring** (Java), **Django / Flask** (Python), **Express** (Node), **ASP.NET** (C#), Rails (Ruby) |
| કામ | દેખાવ, ઝડપી જવાબ, form ની પહેલી તપાસ | Login, નિયમ, database, ફાઇલ, સુરક્ષા |
| કોડ દેખાય? | **હા** (View Source) | **ના** |

- **સુવર્ણ નિયમ:** ફ્રન્ટ-એન્ડની તપાસ **સગવડ** માટે, બૅક-એન્ડની તપાસ **સુરક્ષા** માટે. બ્રાઉઝરની તપાસ કોઈ પણ બાયપાસ કરી શકે → **બૅક-એન્ડમાં ફરી તપાસો**.

### 2. કોણે બનાવ્યું (સીધું પૂછાય)

| Framework / ભાષા | કોણે |
|---|---|
| **React** | **Meta (Facebook)** — library, Virtual DOM, JSX |
| **Angular** | **Google** — પૂરું framework, TypeScript |
| **Vue** | Evan You |
| **TypeScript** | **Microsoft** — JS + પ્રકાર (types) |
| **Node.js** | Ryan Dahl (2009), Chrome નું V8 engine |
| **PHP** | Rasmus Lerdorf |
| **Laravel** | Taylor Otwell |
| Next.js | Vercel (React પર) |

### 3. પાનું ક્યાં બને? (Rendering)

| રીત | અર્થ | ફાયદો |
|---|---|---|
| **SSR** (Server-Side) | દરેક વિનંતી પર સર્વર HTML બનાવે | SEO, પહેલું પાનું ઝડપી |
| **CSR** (Client-Side) | ખાલી HTML + JS બ્રાઉઝરમાં બનાવે | પછી ઝડપી |
| **SSG** (Static) | પહેલેથી બનાવેલું HTML | **સૌથી ઝડપી** |
| **SPA** (Single Page App) | એક જ પાનું, ફક્ત ભાગ બદલાય | Gmail જેવું |

### 4. વેબ એપના ભાગ — **3-tier**
**Browser (Presentation) → Web/App Server (Logic) → Database (Data)**

| શબ્દ | કામ |
|---|---|
| **Web server** | static ફાઇલ આપે — **Nginx, Apache**, IIS |
| **Application server** | કોડ ચલાવે — Tomcat, PHP-FPM |
| **Reverse proxy** | સર્વરની આગળ ઊભો, વિનંતી વહેંચે |
| **Load balancer** | ઘણા સર્વરમાં ભાર વહેંચે |
| **Cache** | વારંવાર જોઈતું યાદ રાખે — **Redis**, Memcached |
| **CDN** | દુનિયાભરમાં નજીકના સર્વર — ચિત્ર, CSS |

- **Stack ના નામ:** **LAMP** = Linux, Apache, MySQL, PHP · **MEAN** = MongoDB, Express, **Angular**, Node · **MERN** = … **React** … · **WAMP / XAMPP** (Windows / કોઈ પણ).
- **Tools:** npm (package), **Vite / Webpack** (bundler), Babel, ESLint · **Tailwind CSS, Bootstrap** (CSS framework).
- **MVC:** Model – View – Controller (Laravel, Rails, Spring MVC).
- **Middleware** = વિનંતી અને કોડ **વચ્ચેનું પડ** (login તપાસ, log, CORS) · **Template engine** = HTML માં ડેટા ભરે (Blade, Jinja) · **jQuery** = જૂની લોકપ્રિય JS library: `$("#id")` · **Event-driven** = ક્લિક જેવી **ઘટના** થાય ત્યારે કોડ ચાલે.
- **CMS** (કોડ વગર વેબસાઇટ): **WordPress, Drupal**, Joomla.

### 5. Session કેવી રીતે યાદ રહે?
Login → સર્વર **Session ID** બનાવે → **Cookie** માં બ્રાઉઝરને → દર વખતે cookie પાછી આવે → સર્વર ઓળખે.
- સુરક્ષિત cookie: `HttpOnly` (JS વાંચી ન શકે), `Secure` (ફક્ત HTTPS), `SameSite` (CSRF સામે).

## ટ્રિક
- **MEAN = A for Angular, MERN = R for React.** LAMP માં **M = MySQL**, **P = PHP** (કે Python/Perl).
- **React = Library, Angular = Framework.** React → Facebook; Angular → Google.
- "**View Source માં દેખાય**" → Front-end. "**ડેટાબેઝ પાસવર્ડ**" → **ક્યારેય** front-end માં નહીં.

## ઉદાહરણ
**ઉદાહરણ 1:** MERN માં ડેટાબેઝ કયો? → **MongoDB**

**ઉદાહરણ 2:** ફોર્મમાં ઉંમર ફક્ત JavaScript થી તપાસી. ખામી? → JS બંધ કરીને કે Postman થી ખોટો ડેટા મોકલી શકાય → **સર્વર પર પણ validation** જોઈએ

**ઉદાહરણ 3:** સમાચારની સાઇટ Google માં સારી દેખાવી જોઈએ. CSR કે SSR? → **SSR / SSG** (તૈયાર HTML મળે)

**ઉદાહરણ 4:** 3-tier માં SQL query ક્યાં લખાય? → **Application (Logic) tier** માંથી Data tier ને મોકલાય; Browser માંથી **નહીં**
