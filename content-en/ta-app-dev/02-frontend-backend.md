---
title_en: Front-end and Back-end Development
---

## What is it?
- Think of a restaurant:
  - **Front-end** = the **dining hall and menu** — what the user **sees and touches** (runs in the browser — **Client-side**).
  - **Back-end** = the **kitchen** — not seen, but the real work is here (**Server-side**): rules, calculation, database.
  - **API** = the **waiter** — takes the order, brings the dish.
- **Full-stack developer** = knows both.

## Rules
### 1. Comparison

| | **Front-end** | **Back-end** |
|---|---|---|
| Where it runs | Browser | Server |
| Languages | **HTML, CSS, JavaScript**, TypeScript | **PHP, Java, Python, Node.js, C#, Go** |
| Framework | **React, Angular, Vue**, Svelte | **Laravel** (PHP), **Spring** (Java), **Django / Flask** (Python), **Express** (Node), **ASP.NET** (C#), Rails (Ruby) |
| Work | Look, quick response, first check of a form | Login, rules, database, files, security |
| Is the code visible? | **Yes** (View Source) | **No** |

- **Golden rule:** front-end checks are for **convenience**, back-end checks are for **security**. Anyone can bypass the browser's check → **check again in the back-end**.

### 2. Who made it (asked directly)

| Framework / language | Made by |
|---|---|
| **React** | **Meta (Facebook)** — library, Virtual DOM, JSX |
| **Angular** | **Google** — a full framework, TypeScript |
| **Vue** | Evan You |
| **TypeScript** | **Microsoft** — JS + types |
| **Node.js** | Ryan Dahl (2009), Chrome's V8 engine |
| **PHP** | Rasmus Lerdorf |
| **Laravel** | Taylor Otwell |
| Next.js | Vercel (on React) |

### 3. Where is the page made? (Rendering)

| Method | Meaning | Benefit |
|---|---|---|
| **SSR** (Server-Side) | The server makes the HTML on each request | SEO, fast first page |
| **CSR** (Client-Side) | Empty HTML + JS builds it in the browser | Fast afterwards |
| **SSG** (Static) | HTML made in advance | **Fastest** |
| **SPA** (Single Page App) | One page, only parts change | Like Gmail |

### 4. Parts of a web app — **3-tier**
**Browser (Presentation) → Web/App Server (Logic) → Database (Data)**

| Term | What it does |
|---|---|
| **Web server** | Gives static files — **Nginx, Apache**, IIS |
| **Application server** | Runs the code — Tomcat, PHP-FPM |
| **Reverse proxy** | Stands in front of the server and passes on requests |
| **Load balancer** | Shares the load among many servers |
| **Cache** | Remembers what is often needed — **Redis**, Memcached |
| **CDN** | Nearby servers around the world — pictures, CSS |

- **Stack names:** **LAMP** = Linux, Apache, MySQL, PHP · **MEAN** = MongoDB, Express, **Angular**, Node · **MERN** = … **React** … · **WAMP / XAMPP** (Windows / any).
- **Tools:** npm (package), **Vite / Webpack** (bundler), Babel, ESLint · **Tailwind CSS, Bootstrap** (CSS framework).
- **MVC:** Model – View – Controller (Laravel, Rails, Spring MVC).
- **Middleware** = a **layer between** the request and the code (login check, log, CORS) · **Template engine** = fills data in HTML (Blade, Jinja) · **jQuery** = an older popular JS library: `$("#id")` · **Event-driven** = code runs when an **event** such as a click happens.
- **CMS** (websites without code): **WordPress, Drupal**, Joomla.

### 5. How is a Session remembered?
Login → the server makes a **Session ID** → sent to the browser in a **Cookie** → the cookie comes back every time → the server recognises you.
- Safe cookie: `HttpOnly` (JS cannot read it), `Secure` (only HTTPS), `SameSite` (against CSRF).

## Tricks
- **MEAN = A for Angular, MERN = R for React.** In LAMP **M = MySQL**, **P = PHP** (or Python/Perl).
- **React = Library, Angular = Framework.** React → Facebook; Angular → Google.
- "**Seen in View Source**" → Front-end. "**Database password**" → **never** in the front-end.

## Examples
**Example 1:** Which database in MERN? → **MongoDB**

**Example 2:** A form checks age only with JavaScript. The weakness? → wrong data can be sent with JS off or from Postman → **validation on the server too**

**Example 3:** A news site should show well in Google. CSR or SSR? → **SSR / SSG** (gets ready HTML)

**Example 4:** In 3-tier, where is the SQL query written? → sent from the **Application (Logic) tier** to the Data tier; **not** from the Browser
