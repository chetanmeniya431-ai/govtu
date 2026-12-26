---
title_gu: પ્રોગ્રેસિવ વેબ એપ (PWA)
title_en: Progressive Web Apps
section: ta-app-dev
order: 11
marks_weight: 2
---

## આ શું છે?
- **PWA (Progressive Web App)** = એવી **વેબસાઇટ જે એપ જેવી** વર્તે: હોમ સ્ક્રીન પર આઇકન, **ઇન્ટરનેટ વગર પણ** થોડી ચાલે, notification મોકલે — પણ **Play Store થી ડાઉનલોડ નહીં**.
- ધીમા નેટ અને ઓછી જગ્યાવાળા ફોન માટે ઉત્તમ. નામ: 2015, Google ના Alex Russell અને Frances Berriman.
- "Progressive" = જેટલું સારું બ્રાઉઝર, તેટલી વધુ સુવિધા; જૂનામાં પણ સાદી સાઇટ ચાલે.

## નિયમ
### 1. ત્રણ આધારસ્તંભ (ગોખો)

| ભાગ | કામ |
|---|---|
| **HTTPS** | સુરક્ષિત જોડાણ — **ફરજિયાત** |
| **Web App Manifest** (`manifest.json`) | નામ, **આઇકન**, રંગ, શરૂઆતનું પાનું → "Add to Home Screen" |
| **Service Worker** (`sw.js`) | પાછળ ચાલતી JS ફાઇલ: **offline, cache, push notification** |

```json
{
  "name": "ગુજરાત સેવા",
  "short_name": "સેવા",
  "start_url": "/",
  "display": "standalone",
  "theme_color": "#059669",
  "icons": [{ "src": "icon-192.png", "sizes": "192x192", "type": "image/png" }]
}
```
- `display`: **standalone** (એપ જેવું, address bar નહીં), fullscreen, minimal-ui, browser.

### 2. Service Worker
- બ્રાઉઝર અને નેટવર્ક **વચ્ચે બેઠેલો ચોકીદાર (Proxy)** — દરેક વિનંતી પકડી cache માંથી જવાબ આપી શકે.
- **મુખ્ય thread થી અલગ**, **DOM ને અડી ન શકે**, ફક્ત HTTPS (કે localhost) પર.
- **જીવનચક્ર:** **Register → Install → Activate → Fetch/Push સાંભળે**.

```js
self.addEventListener('install', e =>
  e.waitUntil(caches.open('v1').then(c => c.addAll(['/', '/app.css', '/offline.html']))));
self.addEventListener('fetch', e =>
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request))));
```

### 3. Cache ની રીતો (Strategies)

| રીત | પહેલાં ક્યાં જુએ | ક્યારે |
|---|---|---|
| **Cache First** | cache, પછી network | logo, CSS (બદલાય નહીં) |
| **Network First** | network, નિષ્ફળ તો cache | સમાચાર, ભાવ |
| **Stale-While-Revalidate** | cache તરત બતાવો + પાછળ નવું લાવો | profile ચિત્ર |
| Network Only / Cache Only | એક જ | ચુકવણી / offline પાનું |

### 4. PWA vs Native vs સાદી વેબસાઇટ

| | વેબસાઇટ | **PWA** | Native App |
|---|---|---|---|
| Install | ના | **હોમ સ્ક્રીન (વૈકલ્પિક)** | Store થી |
| Offline | ના | **હા** | હા |
| Push notification | ના* | **હા** | હા |
| કદ | — | **બહુ નાનું** | મોટું |
| હાર્ડવેર (Bluetooth, NFC) | ઓછું | **મર્યાદિત** | પૂરું |
| Update | આપમેળે | **આપમેળે** | Store થી |
| Search માં મળે | હા | **હા** | ના |

- \* સામાન્ય સાઇટ notification માટે પણ Service Worker જોઈએ.
- iOS: iOS 16.4 (2023) થી હોમ સ્ક્રીન પર મૂકેલી PWA ને push મળે; સુવિધા Android કરતાં ઓછી.

### 5. ગુણધર્મ અને ચકાસણી
**Responsive** · **Installable** · **Offline (Connectivity independent)** · **App-like** · **Fresh** · **Safe (HTTPS)** · **Discoverable** · **Linkable** (URL થી વહેંચો) · **Re-engageable** (push).
- ઝડપ ચકાસવી: **Lighthouse**; **Core Web Vitals:** **LCP** (મુખ્ય ભાગ દેખાય, ≤ 2.5 સે), **INP** (જવાબ, ≤ 200 ms), **CLS** (પાનું ન કૂદે, ≤ 0.1).
- ઉદાહરણ: Twitter Lite, Starbucks. સાધન: **Workbox** (Google).

- **બ્રાઉઝરમાં સાચવવાની જગ્યા:** **Cache API** (પાનાં, ચિત્ર) · **IndexedDB** (બ્રાઉઝરની અંદરનો ડેટાબેઝ — ઘણો ડેટા) · localStorage (નાનું, લગભગ 5 MB; Service Worker માં **ન** ચાલે).

## ટ્રિક
- **PWA = H-M-S:** **H**TTPS, **M**anifest, **S**ervice Worker.
- **Manifest = ઓળખપત્ર (આઇકન, નામ); Service Worker = કામદાર (offline, push).**
- "Offline કોણ કરાવે?" → **Service Worker**. "Home Screen આઇકન?" → **Manifest**.

## ઉદાહરણ
**ઉદાહરણ 1:** ગામમાં નેટ આવે-જાય; ખેડૂત યોજનાનું પાનું offline પણ જોઈ શકે એ માટે? → **Service Worker + Cache**

**ઉદાહરણ 2:** નીચેનામાંથી PWA માટે ફરજિયાત **નથી**? (A) HTTPS (B) Service Worker (C) Play Store (D) Manifest → **C**

**ઉદાહરણ 3:** બજારભાવ પાનું: તાજું જોઈએ, નેટ ન હોય તો જૂનું ચાલે. કઈ strategy? → **Network First**

**ઉદાહરણ 4:** Service Worker થી `document.getElementById` ચાલે? → **ના** (DOM ને પહોંચ નથી)
