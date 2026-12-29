---
title_en: Progressive Web Apps
---

## What is it?
- **PWA (Progressive Web App)** = a **website that behaves like an app**: icon on the home screen, works a little **even without internet**, sends notifications — but **no download from the Play Store**.
- Excellent for slow internet and phones with little space. Named in: 2015, by Alex Russell of Google and Frances Berriman.
- "Progressive" = the better the browser, the more features; a simple site still works in old ones.

## Rules
### 1. Three pillars (learn by heart)

| Part | What it does |
|---|---|
| **HTTPS** | Secure connection — **compulsory** |
| **Web App Manifest** (`manifest.json`) | Name, **icon**, colour, start page → "Add to Home Screen" |
| **Service Worker** (`sw.js`) | A JS file running in the background: **offline, cache, push notification** |

```json
{
  "name": "Gujarat Seva",
  "short_name": "Seva",
  "start_url": "/",
  "display": "standalone",
  "theme_color": "#059669",
  "icons": [{ "src": "icon-192.png", "sizes": "192x192", "type": "image/png" }]
}
```
- `display`: **standalone** (like an app, no address bar), fullscreen, minimal-ui, browser.

### 2. Service Worker
- A **watchman (Proxy) sitting between** browser and network — it can catch each request and answer from the cache.
- **Separate from the main thread**, **cannot touch the DOM**, only on HTTPS (or localhost).
- **Life cycle:** **Register → Install → Activate → listens to Fetch/Push**.

```js
self.addEventListener('install', e =>
  e.waitUntil(caches.open('v1').then(c => c.addAll(['/', '/app.css', '/offline.html']))));
self.addEventListener('fetch', e =>
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request))));
```

### 3. Cache strategies

| Strategy | Where it looks first | When |
|---|---|---|
| **Cache First** | cache, then network | logo, CSS (do not change) |
| **Network First** | network, if it fails then cache | News, prices |
| **Stale-While-Revalidate** | Show cache at once + bring the new in the background | profile picture |
| Network Only / Cache Only | Only one | Payment / offline page |

### 4. PWA vs Native vs plain website

| | Website | **PWA** | Native App |
|---|---|---|---|
| Install | No | **Home screen (optional)** | From the Store |
| Offline | No | **Yes** | Yes |
| Push notification | No* | **Yes** | Yes |
| Size | — | **Very small** | Large |
| Hardware (Bluetooth, NFC) | Little | **Limited** | Full |
| Update | Automatic | **Automatic** | From the Store |
| Found in Search | Yes | **Yes** | No |

- \* A normal site also needs a Service Worker for notifications.
- iOS: from iOS 16.4 (2023) a PWA placed on the home screen gets push; fewer features than Android.

### 5. Qualities and checking
**Responsive** · **Installable** · **Offline (Connectivity independent)** · **App-like** · **Fresh** · **Safe (HTTPS)** · **Discoverable** · **Linkable** (share by URL) · **Re-engageable** (push).
- To check speed: **Lighthouse**; **Core Web Vitals:** **LCP** (main part appears, ≤ 2.5 s), **INP** (response, ≤ 200 ms), **CLS** (page does not jump, ≤ 0.1).
- Examples: Twitter Lite, Starbucks. Tool: **Workbox** (Google).

- **Storage places in the browser:** **Cache API** (pages, pictures) · **IndexedDB** (a database inside the browser — a lot of data) · localStorage (small, about 5 MB; does **not** work in a Service Worker).

## Tricks
- **PWA = H-M-S:** **H**TTPS, **M**anifest, **S**ervice Worker.
- **Manifest = ID card (icon, name); Service Worker = the worker (offline, push).**
- "What makes it work Offline?" → **Service Worker**. "Home Screen icon?" → **Manifest**.

## Examples
**Example 1:** In a village the internet comes and goes; for a farmer to see a scheme page offline? → **Service Worker + Cache**

**Example 2:** Which of these is **not** compulsory for a PWA? (A) HTTPS (B) Service Worker (C) Play Store (D) Manifest → **C**

**Example 3:** A market price page: fresh is needed, but old will do if there is no internet. Which strategy? → **Network First**

**Example 4:** Does `document.getElementById` work in a Service Worker? → **No** (no access to the DOM)
