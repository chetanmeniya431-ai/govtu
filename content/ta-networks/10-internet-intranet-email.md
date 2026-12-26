---
title_gu: ઇન્ટરનેટ, ઇન્ટ્રાનેટ, વેબ સર્વર અને ઈમેલ
title_en: Internet, Intranet, Extranet, Browsers, Web Servers and Email
section: ta-networks
order: 10
marks_weight: 4
---

## આ શું છે?
- **Internet (ઇન્ટરનેટ)** = દુનિયાનાં નેટવર્કનું **નેટવર્ક** — જાહેર રસ્તો, કોઈ પણ ચાલે.
- **Intranet (ઇન્ટ્રાનેટ)** = સંસ્થાનું **અંદરનું** ખાનગી નેટવર્ક — કંપનીનો કૅમ્પસ.
- **Extranet (એક્સ્ટ્રાનેટ)** = intranet નો એક ભાગ **ભાગીદાર/ગ્રાહક** માટે ખોલેલો — મુલાકાતી પાસ.
- **WWW (World Wide Web)** ઇન્ટરનેટ **પર ચાલતી એક સેવા** છે — ઇન્ટરનેટ પોતે નહીં. (Tim Berners-Lee, 1989–91, CERN.)

## નિયમ
### 1. ત્રણેય સાથે

| | **Internet** | **Intranet** | **Extranet** |
|---|---|---|---|
| કોણ વાપરે | બધા | **કર્મચારી** | કર્મચારી + **ભાગીદાર** |
| માલિક | કોઈ એક નહીં | સંસ્થા | સંસ્થા |
| સુરક્ષા | ઓછી | વધુ | વધુ (login, VPN) |
| ઉદાહરણ | google.com | કચેરીનું HR પોર્ટલ | Vendor / dealer પોર્ટલ |

### 2. Web Browser vs Web Server vs Search Engine

| | કામ | ઉદાહરણ |
|---|---|---|
| **Web Browser** | પાનું **માગે અને બતાવે** (Client) | Chrome, Firefox, Edge, Safari |
| **Web Server** | પાનું **આપે** | **Apache, Nginx, IIS**, LiteSpeed |
| **Search Engine** | પાનાં **શોધે** (Crawl → Index → Rank) | Google, Bing, DuckDuckGo |

- **પહેલું બ્રાઉઝર:** WorldWideWeb (પછી Nexus), 1990; **Mosaic (1993)** એ લોકપ્રિય બનાવ્યું. **Browser engine:** Blink (Chrome, Edge), Gecko (Firefox), WebKit (Safari).
- **Cookie** (નાની નોંધ), **Cache** (સાચવેલી ફાઇલ), **Incognito** (history ન રહે, પણ **ISP/કચેરી જોઈ શકે**).

**URL ખોલો ત્યારે:** DNS → TCP (3-way) → TLS → HTTP request → server જવાબ → browser HTML વાંચી CSS, JS, ચિત્ર લાવે → પાનું.

### 3. ઈમેલ કેવી રીતે જાય (ખાસ)

| Protocol | કામ | Port (સુરક્ષિત) |
|---|---|---|
| **SMTP** | **મોકલવો** (client → server, server → server) | 25 (587 / 465) |
| **POP3** | **ઉતારીને** સામાન્ય રીતે સર્વર પરથી કાઢે — **એક** સાધન | 110 (995) |
| **IMAP** | **સર્વર પર જ** રાખે, બધે સરખું — **ઘણાં** સાધન | 143 (993) |

- **MIME** = ચિત્ર/ફાઇલ જોડવી · **To** (મુખ્ય), **CC** (Carbon Copy — બધાને દેખાય), **BCC** (**છુપાયેલું**).
- **Webmail** = બ્રાઉઝરમાં ઈમેલ (Gmail — HTTPS) · **Email client** = અલગ સોફ્ટવેર (Outlook, Thunderbird — IMAP / POP3).
- સરનામું: `user@domain` — પહેલું ઈમેલ: **Ray Tomlinson, 1971** (`@` નો ઉપયોગ).
- **Spam** (વણજોઈતું), **Phishing** (છેતરવું). રોકવા: **SPF** (કયું સર્વર મોકલી શકે), **DKIM** (સહી), **DMARC** (નીતિ).
- સરકારી ઈમેલ: **@gov.in / @nic.in** — હાલ Zoho ના મંચ પર ચાલતી NIC ની સેવા; સરકારી કામ **Gmail માં ન કરવું**.

### 4. ઇન્ટરનેટનો વહીવટ

| સંસ્થા | કામ |
|---|---|
| **ICANN / IANA** | Domain નામ અને IP |
| **IETF** | Protocol ના ધોરણ (**RFC**) |
| **W3C** | વેબ (HTML, CSS) |
| **IEEE** | Ethernet, Wi-Fi |
| **ISP** | જોડાણ આપે (BSNL, Jio, Airtel) |
| **NIXI** | ભારત: ઇન્ટરનેટ exchange, `.in`, IRINN |
| **TRAI / DoT** | ભારત: નિયમન / લાઇસન્સ |

### 5. બીજા શબ્દો
**Web 1.0** (ફક્ત વાંચો) → **Web 2.0** (લખો, social) → **Web 3.0** (Semantic / Blockchain) · **Deep web** (login પાછળનું) ⊃ **Dark web** (Tor, છુપાયેલું) · **Broadband** ની વ્યાખ્યા ભારતમાં: ઓછામાં ઓછું **2 Mbps** (2023 થી) · **IXP** = ISP ને જોડતું મથક.

## ટ્રિક
- **Inter = વચ્ચે (બધા), Intra = અંદર, Extra = થોડા બહારના.**
- **SMTP = મોકલો; POP = Pull કરી કાઢો; IMAP = Internet પર જ રાખો.**
- ફોન + લૅપટોપ બંનેમાં એ જ ઈમેલ → **IMAP**.
- "Internet = WWW" → **ખોટું**. "Chrome search engine છે" → **ખોટું**.

## ઉદાહરણ
**ઉદાહરણ 1:** કંપની પોતાના સપ્લાયરને સ્ટોક જોવાની છૂટ આપે છે. → **Extranet**

**ઉદાહરણ 2:** 50 લોકોને ઈમેલ, કોઈને બીજાનું સરનામું ન દેખાવું જોઈએ. → **BCC**

**ઉદાહરણ 3:** ઈમેલ ફોનમાં વાંચ્યો, લૅપટોપમાં પણ "વાંચેલો" દેખાય. કયો protocol? → **IMAP**

**ઉદાહરણ 4:** Nginx શું છે? (A) Browser (B) Web server (C) Search engine (D) Protocol → **B**
