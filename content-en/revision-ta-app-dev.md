---
title_en: App Development — Last-minute Revision
---

The main points and tricks of every chapter on one page. If you cannot recall something, press the chapter title and read the full page.

### 1. [Web Fundamentals (HTML, CSS, JavaScript, HTTP)](/ta-app-dev/web-fundamentals)

| Status | Group | To remember |
|---|---|---|
| **1xx** | Information | 101 |
| **2xx** | **Success** | **200 OK**, 201 Created, 204 No Content |
| **3xx** | Sent elsewhere | **301** permanent, **302** temporary, 304 Not Modified |
| **4xx** | **Your (Client) error** | 400, **401** (not logged in), **403** (forbidden), **404** (not found), 429 (too many requests) |
| **5xx** | **Server's error** | **500**, 502, **503** (down/busy), 504 |

- `<!DOCTYPE html>` = this is HTML5 · `<h1>` … `<h6>` = headings (h1 the **largest**) · `<p>`, `<br>`, `<hr>` = paragraph, new line, horizontal line · `<a href="">` = link (`target="_blank"` → new tab) · `<img src="" alt="">` = picture; `alt` = text if the picture is not seen (**needed for persons with disabilities**) · `<ul>`, `<ol>`, `<li>` = bullet list, numbered list · `<table>`, `<tr>`, `<th>`, `<td>` = table, row, heading, cell · `<form>`, `<input>` = form · `<div>` / `<span>` = block / inline box
- **"4 = the client's error, 5 = the server's error."** 401 = "**who** are you?" · 403 = "I know you, but it is **forbidden**".
- Box model: **"C-P-B-M"** — chocolate (Content), paper (Padding), box (Border), space between boxes (Margin).
- **`#` = id (only one), `.` = class (many).**
- **301 permanent, 302 temporary** — "1 = once and for all".

### 2. [Front-end & Back-end](/ta-app-dev/frontend-backend)
- **React** = **Meta (Facebook)** — library, Virtual DOM, JSX · **Angular** = **Google** — full framework, TypeScript · **Vue** = Evan You · **TypeScript** = **Microsoft** — JS + types · **Node.js** = Ryan Dahl (2009), Chrome's V8 engine · **PHP** = Rasmus Lerdorf · **Laravel** = Taylor Otwell · Next.js = Vercel (on React)
- **MEAN = A for Angular, MERN = R for React.** In LAMP **M = MySQL**, **P = PHP** (or Python/Perl).
- **React = Library, Angular = Framework.** React → Facebook; Angular → Google.
- "**Seen in View Source**" → Front-end. "**Database password**" → **never** in the front-end.

### 3. [API Development & Integration](/ta-app-dev/api-development)

| Method | What it does | CRUD | Safe? | **Idempotent?** |
|---|---|---|---|---|
| **GET** | Read | Read | ✔ | ✔ |
| **POST** | Make new | Create | ✗ | **✗** |
| **PUT** | Change the **whole** | Update | ✗ | ✔ |
| **PATCH** | Change **a little** | Update | ✗ | ✗ (not necessarily) |
| **DELETE** | Remove | Delete | ✗ | ✔ |

- **G-P-P-D → R-C-U-D** (Get=Read, Post=Create, Put=Update, Delete).
- **"POST = a letter — post it twice and two arrive" → not Idempotent.**
- **PUT = fill the whole form again; PATCH = correct one box (a patch).**
- **API = "ask", Webhook = "we will tell you".** A webhook is better than polling (asking again and again).

### 4. [REST vs GraphQL (comparison)](/ta-app-dev/rest-graphql)

|  | **REST** | **GraphQL** |
|---|---|---|
| Endpoint | **Many** — `/users`, `/orders` | **Only one** — `/graphql` |
| Who decides what comes | **Server** | **Client** |
| **Over-fetching** (extra data) | Happens | **No** |
| **Under-fetching** (too little data → call again) | Happens | **No** |
| Method | GET, POST, PUT, DELETE | Mostly **POST** |
| Errors | HTTP status (404, 500) | Mostly **200** + an `errors` field |
| **Caching** | **Easy** (HTTP) | Hard |
| Schema / types | Optional (OpenAPI) | **Compulsory**, strongly typed |
| Version | `/v1`, `/v2` | No versions; old fields are "deprecated" |
| File upload | Easy | Hard |
| When | Simple CRUD, public API | **Mobile**, complex screens, many relations |

- **REST = a fixed thali, GraphQL = a buffet.** Over = too much; Under = too little → **GraphQL solves both**.
- **"One endpoint" → GraphQL**, **"many endpoints" → REST**.
- **Q-M-S:** Query reads, Mutation changes, Subscription live.
- GraphQL is **not a database** — do not be misled by "Graph / QL" in the name.

### 5. [UI/UX Design](/ta-app-dev/ui-ux)

|  | **UI** | **UX** |
|---|---|---|
| Question | **How does it look?** | **How does it work / feel?** |
| Work | Colour, font, icon, animation | Research, flow, testing |
| Result | Final design | Persona, User journey, **Wireframe** |
| Order | Later | **First** |

- **UI = "I = Image (look)", UX = "X = eXperience".**
- Order **S-W-M-P:** Sketch → Wireframe → Mockup → Prototype.
- **Mockup = photo (still), Prototype = video game (can be clicked).**
- Fitts = **F**inger (button size), Hick = **H**ow many (options).

### 6. [Cloud Hosting and Serverless](/ta-app-dev/cloud-hosting-serverless)

|  | **On-Prem** | **IaaS** | **PaaS** | **FaaS** | **SaaS** |
|---|---|---|---|---|---|
| Application | You | You | **You** | **You** (function) | Company |
| Data | You | You | **You** | **You** | You (what you gave) |
| Runtime, OS | You | **You** | Company | Company | Company |
| Server, Storage | You | Company | Company | Company | Company |
| Example | Your own | **EC2, Azure VM** | **App Engine, Heroku**, Beanstalk | **AWS Lambda** | **Gmail, Office 365** |

- **Region / Availability Zone** = area (Mumbai) / separate data centres inside it · **Auto-scaling** = servers increase and decrease with load · **Vertical scaling (Scale up)** = more RAM / CPU in the **same** server — has a limit · **Horizontal scaling (Scale out)** = **more servers** + Load balancer · **Elasticity** = grows and shrinks **at once** as needed · **Pay-as-you-go** = pay for what you use · **12-Factor App** = 12 rules of a good cloud app (config in the environment, stateless …) · **Cloud-native** = Container + Microservices + CI/CD + API · **Shared Responsibility** = security **of** the cloud: the company; your data and passwords **in** the cloud: **you**
- **I-P-F-S:** IaaS → PaaS → FaaS → SaaS — as you go on, **your responsibility falls**.
- **"Serverless = no server" is wrong** — "no **worry** about the server".
- "Who patches the OS?" → IaaS: **you**; PaaS/SaaS: **the company**.
- Work that runs only sometimes → **Serverless is cheap**; heavy load 24 hours → an ordinary server is cheap.

### 7. [Microservices](/ta-app-dev/microservices)

|  | **Monolith** | **Microservices** |
|---|---|---|
| Deploy | The whole app together | Each service **separately** |
| Scaling | The whole app must grow | **Only the needed service** |
| Technology | One language | Each can differ (**Polyglot**) |
| Database | One shared | **Each its own** (Database per service) |
| Weakness | One error → everything may stop | **Fault isolation** — only one service stops |
| Start | **Easy, fast** | Hard |
| Debug / Test | Easy | **Hard** (many services, network) |
| When | Small team, new app | Large team, heavy load |

- **"Mono = one, Micro = many small ones."**
- "**The service deploys by itself**", "**its own database**" → Microservices.
- **Circuit Breaker = the MCB at home** — trips on a short circuit, then tests slowly.
- For a small team microservices give **more confusion** — the option "microservices are always better" is **wrong**.

### 8. [Docker & Containerization](/ta-app-dev/docker-containers)

|  | **Virtual Machine** | **Container** |
|---|---|---|
| What is inside | A **full OS** (Guest OS) | Only app + libraries |
| OS kernel | Each its own | **Shared with the Host** |
| Size | **GB** | **MB** |
| To start | **Minutes** | **Seconds** |
| Managed by | **Hypervisor** | **Container engine** (Docker) |
| Isolation | **Strong** | A little less |
| On one server | A few | **Many** |

- **Dockerfile → (build) → Image → (run) → Container.** Like Class and Object: **Image = Class, Container = Object**.
- `-p 8080:80` → "**outside : inside**".
- **Namespace = wall, cgroup = ration.**
- To keep data → **Volume** (otherwise it goes with the container).

### 9. [Mobile Platforms — Flutter / React Native](/ta-app-dev/mobile-platforms)

| Type | Made in | Speed | Example |
|---|---|---|---|
| **Native** | Android: **Kotlin** / Java · iOS: **Swift** / Objective-C | **Fastest** | Google Maps |
| **Cross-platform** | **Flutter, React Native**, .NET MAUI, Kotlin Multiplatform | Almost native |  |
| **Hybrid** | HTML/CSS/JS + WebView: **Ionic, Cordova** | Slow |  |
| **Web / PWA** | In the browser | Depends on the internet |  |

- **"Flutter — Dart — Google"; "React — JS — Facebook".** Learn these sets of three by heart.
- **Flutter draws by itself, React Native asks the OS to draw.**
- Android language: **Kotlin** (Google's first choice since 2019); iOS: **Swift**.
- To build an iOS app you need a Mac — even with Flutter.

### 10. [JWT and OAuth (Authentication)](/ta-app-dev/jwt-oauth)

| Part | What | Example |
|---|---|---|
| **Header** | Type + algorithm | `{"alg":"HS256","typ":"JWT"}` |
| **Payload** | **Claims** (information) | `{"sub":"7","role":"clerk","exp":1798700000}` |
| **Signature** | Proof that it is not changed | HMAC(header + "." + payload, secret) |

| Role | Who | In "Login with Google" |
|---|---|---|
| **Resource Owner** | The person | You |
| **Client** | The app that wants permission | Travel app |
| **Authorization Server** | Asks and gives the token | Google Accounts |
| **Resource Server** | Where the data is | Google Calendar API |

- **AuthN = "N = Name (who)", AuthZ = "Z = Zone (where you may go)".** 401 → AuthN, 403 → AuthZ.
- **JWT = "H.P.S"** — Header, Payload, Signature. Two dots.
- **JWT = the form of the pass; OAuth = the way of giving the pass.** Both are used together — "JWT vs OAuth" is not a direct contest.
- OAuth = permission, **OIDC = identity**.

### 11. [Progressive Web Apps (PWA)](/ta-app-dev/pwa)
- **HTTPS** = secure connection — **compulsory** · **Web App Manifest** (`manifest.json`) = name, **icon**, colour, start page → "Add to Home Screen" · **Service Worker** (`sw.js`) = a JS file that runs behind: **offline, cache, push notification**
- **PWA = H-M-S:** **H**TTPS, **M**anifest, **S**ervice Worker.
- **Manifest = identity card (icon, name); Service Worker = worker (offline, push).**
- "What makes it work offline?" → **Service Worker**. "Home Screen icon?" → **Manifest**.
