---
title_en: "Web Technologies: Fundamentals"
---

## What is it?
- **Website** = a set of pages kept on the internet. **Browser** = software that shows those pages (Chrome, Firefox). **Web Server** = the computer that sends the pages.
- A page is made of three things — like a person:
  - **HTML** = the **bones** (structure) · **CSS** = the **clothes** (look) · **JavaScript** = the **muscles** (movement, behaviour).
- **HTTP** = the **language (Protocol)** in which browser and server talk.

## Rules
### 1. HTML — HyperText Markup Language
- It is a **Markup** language, **not** a programming language. Made by: **Tim Berners-Lee, CERN**. Now **HTML5** (HTML Living Standard, WHATWG).

| Tag | What it does |
|---|---|
| `<!DOCTYPE html>` | This is HTML5 |
| `<h1>` … `<h6>` | Heading (h1 is the **largest**) |
| `<p>`, `<br>`, `<hr>` | Paragraph, new line, horizontal line |
| `<a href="">` | Link (`target="_blank"` → new tab) |
| `<img src="" alt="">` | Picture; `alt` = text if the picture is not seen (**needed for persons with disabilities**) |
| `<ul>`, `<ol>`, `<li>` | Bullet list, numbered list |
| `<table>`, `<tr>`, `<th>`, `<td>` | Table, row, heading cell, cell |
| `<form>`, `<input>` | Form |
| `<div>` / `<span>` | block / inline box |

- **Void tags (not closed):** `<br> <hr> <img> <input> <meta> <link>`.
- **New in HTML5 (Semantic):** `<header> <nav> <main> <article> <section> <aside> <footer>`, and `<video> <audio> <canvas>`, `input type="email/date/number"`.
- `colspan` = join cells across · `rowspan` = join cells down.

### 2. CSS — Cascading Style Sheets

```css
p        { color: green; }  /* element */
.note    { font-size: 18px; }  /* class  — on many */
#header  { margin: 10px; }  /* id — on only one */
```
- **3 ways:** Inline (`style=""`) > Internal (`<style>`) , External (`.css` file — **best**, reusable).
- `p`, `.note`, `#header` = **Selector** (what to style) · `color` = Property · `green` = Value.
- **Priority (Specificity):** `!important` > inline > **#id** > **.class** > element.
- **Box Model (inside to outside):** **Content → Padding → Border → Margin**.
- **Layout:** **Flexbox** (one direction), **Grid** (rows + columns). **Responsive** = `@media (max-width: 600px)` — changes to suit a mobile.
- `position`: static, relative, absolute, fixed, sticky · `display`: block, inline, none, flex, grid.

### 3. JavaScript
- A language that **runs in the browser**; **Brendan Eich, 1995, Netscape**. It has **no relation** to Java. Standard = **ECMAScript**.
- **DOM (Document Object Model)** = the tree of a page, which JS changes: `document.getElementById("x").textContent = "Hello"`.
- `var` (old) · **`let`** (can be changed) · **`const`** (cannot be assigned again) · `===` (value **and** type).
- **Type changes by itself (Type coercion):** `"5" + 3` → **"53"** (joined) · `"5" - 3` → **2** · `"5" == 5` → true · `"5" === 5` → **false** · `typeof null` → `"object"`.
- **AJAX / `fetch()`** = getting data without reloading the page · **Promise, async/await** = ways to wait.
- **Event loop** = JavaScript runs on a single thread; it keeps long work (fetch, timer) aside and runs its callback **when its turn comes**. Even `setTimeout(f, 0)` runs only **after** the current code.
- **Regular expression (Regex)** = a **pattern** of text: `^` start · `$` end · `\d` digit · `{n}` n times · `+` one or more · `*` zero or more. Mobile: `^[6-9]\d{9}$`.

### 4. HTTP and HTTPS
- **Request → Response**, and **Stateless** (each request is separate, nothing old is remembered) → to remember, **Cookie / Session / Token**.
- **HTTP = port 80**, **HTTPS = port 443** (encrypted by TLS). HTTP/2 = many requests in one connection · **HTTP/3 = QUIC (UDP)**.

| Status | Group | To remember |
|---|---|---|
| **1xx** | Information | 101 |
| **2xx** | **Success** | **200 OK**, 201 Created, 204 No Content |
| **3xx** | Sent elsewhere | **301** permanent, **302** temporary, 304 Not Modified |
| **4xx** | **Your (Client) error** | 400, **401** (not logged in), **403** (forbidden), **404** (not found), 429 (too many requests) |
| **5xx** | **Server error** | **500**, 502, **503** (down/busy), 504 |

### 5. Parts of a URL
`https://gsssb.gujarat.gov.in:443/exam/list?year=2026#ta`
→ **Protocol** `https` · **Host** `gsssb.gujarat.gov.in` · **Port** 443 · **Path** `/exam/list` · **Query** `year=2026` · **Fragment** `ta` (does **not** go to the server).

### 6. Where data is stored

| | Cookie | localStorage | sessionStorage |
|---|---|---|---|
| Size | ~4 KB | ~5 MB+ | ~5 MB |
| Sent to the server | **Every time** | No | No |
| How long | A fixed date | **Always** | Until the **tab is closed** |

- Organisation: **W3C** (web standards; founder Tim Berners-Lee, 1994).

## Tricks
- **"4 = the client's error, 5 = the server's error."** 401 = "**who** are you?" · 403 = "I know you, but it is **forbidden**".
- Box model: **"C-P-B-M"** — chocolate (Content), wrapper (Padding), box (Border), space between boxes (Margin).
- **`#` = id (only one), `.` = class (many).**
- **301 permanent, 302 temporary** — "1 = once and for all".

## Examples
**Example 1:** `<p id="a" class="b" style="color:red">` and in CSS `#a{color:blue} .b{color:green}`. Colour? → Inline wins → **red**

**Example 2:** width 200px, padding 10px, border 5px, margin 20px (content-box). Visible width (with border)?
- 200 + 2×10 + 2×5 = **230px** (margin is outside; counting it, 270)

**Example 3:** An account page was opened without Login. Correct status? → **401** · Logged in but not admin → **403**

**Example 4:** On choosing a district, the list of talukas appears without reloading the page. Which technique? → **AJAX (fetch)**
