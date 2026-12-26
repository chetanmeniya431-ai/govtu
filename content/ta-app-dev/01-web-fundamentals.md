---
title_gu: વેબ ટેકનોલોજીના પાયા (HTML, CSS, JavaScript, HTTP)
title_en: "Web Technologies: Fundamentals"
section: ta-app-dev
order: 1
marks_weight: 5
---

## આ શું છે?
- **વેબસાઇટ (Website)** = ઇન્ટરનેટ પર રાખેલાં પાનાંનો સમૂહ. **બ્રાઉઝર (Browser)** = તે પાનાં બતાવતું સોફ્ટવેર (Chrome, Firefox). **વેબ સર્વર (Web Server)** = પાનાં મોકલતું કમ્પ્યુટર.
- એક પાનું ત્રણ ચીજથી બને — માણસની જેમ:
  - **HTML** = **હાડકાં** (માળખું) · **CSS** = **કપડાં** (દેખાવ) · **JavaScript** = **સ્નાયુ** (હલનચલન, વર્તન).
- **HTTP** = બ્રાઉઝર અને સર્વર વચ્ચે વાત કરવાની **ભાષા (Protocol)**.

## નિયમ
### 1. HTML — HyperText Markup Language
- **Markup** ભાષા છે, programming ભાષા **નથી**. બનાવનાર: **ટિમ બર્નર્સ-લી (Tim Berners-Lee), CERN**. હાલ **HTML5** (HTML Living Standard, WHATWG).

| Tag | કામ |
|---|---|
| `<!DOCTYPE html>` | આ HTML5 છે |
| `<h1>` … `<h6>` | મથાળું (h1 **સૌથી મોટું**) |
| `<p>`, `<br>`, `<hr>` | ફકરો, નવી લાઇન, આડી લીટી |
| `<a href="">` | લિંક (`target="_blank"` → નવી ટૅબ) |
| `<img src="" alt="">` | ચિત્ર; `alt` = ચિત્ર ન દેખાય તો લખાણ (**દિવ્યાંગ માટે જરૂરી**) |
| `<ul>`, `<ol>`, `<li>` | ટપકાં યાદી, નંબર યાદી |
| `<table>`, `<tr>`, `<th>`, `<td>` | કોષ્ટક, હાર, મથાળું, ખાનું |
| `<form>`, `<input>` | ફોર્મ |
| `<div>` / `<span>` | block / inline ડબ્બો |

- **Void (બંધ ન કરવાના) tag:** `<br> <hr> <img> <input> <meta> <link>`.
- **HTML5 ના નવા (Semantic):** `<header> <nav> <main> <article> <section> <aside> <footer>`, અને `<video> <audio> <canvas>`, `input type="email/date/number"`.
- `colspan` = આડાં ખાનાં ભેળવો · `rowspan` = ઊભાં.

### 2. CSS — Cascading Style Sheets

```css
p        { color: green; }  /* element */
.note    { font-size: 18px; }  /* class  — ઘણાં પર */
#header  { margin: 10px; }  /* id — એક જ પર */
```
- **3 રીત:** Inline (`style=""`) > Internal (`<style>`) , External (`.css` ફાઇલ — **શ્રેષ્ઠ**, ફરી વપરાય).
- `p`, `.note`, `#header` = **Selector** (કોને સજાવવું) · `color` = Property · `green` = Value.
- **અગ્રતા (Specificity):** `!important` > inline > **#id** > **.class** > element.
- **Box Model (અંદરથી બહાર):** **Content → Padding → Border → Margin**.
- **Layout:** **Flexbox** (એક દિશા), **Grid** (હાર + કૉલમ). **Responsive** = `@media (max-width: 600px)` — મોબાઇલ પ્રમાણે બદલાય.
- `position`: static, relative, absolute, fixed, sticky · `display`: block, inline, none, flex, grid.

### 3. JavaScript
- **બ્રાઉઝરમાં ચાલતી** ભાષા; **બ્રેન્ડન આઇક (Brendan Eich), 1995, Netscape**. Java સાથે **સંબંધ નથી**. ધોરણ = **ECMAScript**.
- **DOM (Document Object Model)** = પાનાનું વૃક્ષ, જેને JS બદલે: `document.getElementById("x").textContent = "નમસ્તે"`.
- `var` (જૂનું) · **`let`** (બદલી શકાય) · **`const`** (ફરી assign ન થાય) · `===` (કિંમત **અને** પ્રકાર).
- **પ્રકાર આપમેળે બદલાય (Type coercion):** `"5" + 3` → **"53"** (જોડાય) · `"5" - 3` → **2** · `"5" == 5` → true · `"5" === 5` → **false** · `typeof null` → `"object"`.
- **AJAX / `fetch()`** = પાનું ફરી લોડ કર્યા વગર ડેટા લાવવો · **Promise, async/await** = રાહ જોવાની રીત.
- **Event loop** = JavaScript એક જ thread પર ચાલે; લાંબું કામ (fetch, timer) બાજુએ મૂકી, પૂરું થતાં તેનો callback **વારો આવે ત્યારે** ચલાવે. `setTimeout(f, 0)` પણ ચાલુ કોડ **પછી** જ ચાલે.
- **Regular expression (Regex)** = લખાણની **ઢબ**: `^` શરૂ · `$` અંત · `\d` અંક · `{n}` n વાર · `+` એક કે વધુ · `*` શૂન્ય કે વધુ. મોબાઇલ: `^[6-9]\d{9}$`.

### 4. HTTP અને HTTPS
- **Request → Response**, અને **Stateless** (દરેક વિનંતી અલગ, જૂનું યાદ નહીં) → યાદ રાખવા **Cookie / Session / Token**.
- **HTTP = port 80**, **HTTPS = port 443** (TLS થી એન્ક્રિપ્ટ). HTTP/2 = એક જોડાણમાં ઘણી વિનંતી · **HTTP/3 = QUIC (UDP)**.

| Status | જૂથ | યાદ રાખવાના |
|---|---|---|
| **1xx** | માહિતી | 101 |
| **2xx** | **સફળ** | **200 OK**, 201 Created, 204 No Content |
| **3xx** | બીજે મોકલ્યા | **301** કાયમી, **302** હંગામી, 304 Not Modified |
| **4xx** | **તમારી (Client) ભૂલ** | 400, **401** (login નથી), **403** (મનાઈ), **404** (નથી મળ્યું), 429 (બહુ વિનંતી) |
| **5xx** | **સર્વરની ભૂલ** | **500**, 502, **503** (બંધ/વ્યસ્ત), 504 |

### 5. URL ના ભાગ
`https://gsssb.gujarat.gov.in:443/exam/list?year=2026#ta`
→ **Protocol** `https` · **Host** `gsssb.gujarat.gov.in` · **Port** 443 · **Path** `/exam/list` · **Query** `year=2026` · **Fragment** `ta` (સર્વરને **ન** જાય).

### 6. સાચવવાની જગ્યા

| | Cookie | localStorage | sessionStorage |
|---|---|---|---|
| કદ | ~4 KB | ~5 MB+ | ~5 MB |
| સર્વરને જાય | **દર વખતે** | ના | ના |
| ક્યાં સુધી | નક્કી તારીખ | **કાયમ** | **ટૅબ બંધ** સુધી |

- સંસ્થા: **W3C** (વેબનાં ધોરણ; સ્થાપક Tim Berners-Lee, 1994).

## ટ્રિક
- **"4 = ગ્રાહકની ભૂલ, 5 = સર્વરની ભૂલ."** 401 = "તમે **કોણ**?" · 403 = "ઓળખું છું, પણ **મનાઈ**".
- Box model: **"C-P-B-M"** — ચોકલેટ (Content), કાગળ (Padding), ડબ્બો (Border), ડબ્બા વચ્ચેની જગ્યા (Margin).
- **`#` = id (એક જ), `.` = class (ઘણાં).**
- **301 કાયમી, 302 હંગામી** — "1 = એક જ વાર કાયમ".

## ઉદાહરણ
**ઉદાહરણ 1:** `<p id="a" class="b" style="color:red">` અને CSS માં `#a{color:blue} .b{color:green}`. રંગ? → Inline જીતે → **લાલ**

**ઉદાહરણ 2:** width 200px, padding 10px, border 5px, margin 20px (content-box). દેખાતી પહોળાઈ (border સાથે)?
- 200 + 2×10 + 2×5 = **230px** (margin બહાર; સાથે ગણો તો 270)

**ઉદાહરણ 3:** Login વગર ખાતાનું પાનું ખોલ્યું. યોગ્ય status? → **401** · Login છે પણ admin નથી → **403**

**ઉદાહરણ 4:** પાનું ફરી લોડ કર્યા વગર જિલ્લો પસંદ કરતાં તાલુકાની યાદી આવે. કઈ ટેકનિક? → **AJAX (fetch)**
