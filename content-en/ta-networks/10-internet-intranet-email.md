---
title_en: Internet, Intranet, Extranet, Browsers, Web Servers and Email
---

## What is it?
- **Internet** = the **network of networks** of the world — a public road, anyone may use it.
- **Intranet** = an organisation's **inner** private network — a company campus.
- **Extranet** = a part of the intranet opened for **partners/customers** — a visitor's pass.
- **WWW (World Wide Web)** is **one service running on** the internet — not the internet itself. (Tim Berners-Lee, 1989–91, CERN.)

## Rules
### 1. All three together

| | **Internet** | **Intranet** | **Extranet** |
|---|---|---|---|
| Who uses it | Everyone | **Employees** | Employees + **partners** |
| Owner | No single one | Organisation | Organisation |
| Security | Low | More | More (login, VPN) |
| Example | google.com | Office HR portal | Vendor / dealer portal |

### 2. Web Browser vs Web Server vs Search Engine

| | What it does | Examples |
|---|---|---|
| **Web Browser** | **Asks for and shows** a page (Client) | Chrome, Firefox, Edge, Safari |
| **Web Server** | **Gives** the page | **Apache, Nginx, IIS**, LiteSpeed |
| **Search Engine** | **Finds** pages (Crawl → Index → Rank) | Google, Bing, DuckDuckGo |

- **First browser:** WorldWideWeb (later Nexus), 1990; **Mosaic (1993)** made it popular. **Browser engine:** Blink (Chrome, Edge), Gecko (Firefox), WebKit (Safari).
- **Cookie** (a small note), **Cache** (saved files), **Incognito** (no history kept, but the **ISP/office can see**).

**When you open a URL:** DNS → TCP (3-way) → TLS → HTTP request → server's answer → browser reads HTML, fetches CSS, JS, pictures → page.

### 3. How email travels (important)

| Protocol | What it does | Port (secure) |
|---|---|---|
| **SMTP** | **Sends** (client → server, server → server) | 25 (587 / 465) |
| **POP3** | **Downloads** and usually removes it from the server — **one** device | 110 (995) |
| **IMAP** | Keeps it **on the server**, same everywhere — **many** devices | 143 (993) |

- **MIME** = attaching pictures/files · **To** (main), **CC** (Carbon Copy — seen by all), **BCC** (**hidden**).
- **Webmail** = email in the browser (Gmail — HTTPS) · **Email client** = separate software (Outlook, Thunderbird — IMAP / POP3).
- Address: `user@domain` — first email: **Ray Tomlinson, 1971** (use of `@`).
- **Spam** (unwanted), **Phishing** (cheating). To stop: **SPF** (which server may send), **DKIM** (signature), **DMARC** (policy).
- Government email: **@gov.in / @nic.in** — an NIC service now running on Zoho's platform; government work must **not be done in Gmail**.

### 4. Running of the internet

| Organisation | What it does |
|---|---|
| **ICANN / IANA** | Domain names and IP |
| **IETF** | Protocol standards (**RFC**) |
| **W3C** | Web (HTML, CSS) |
| **IEEE** | Ethernet, Wi-Fi |
| **ISP** | Gives the connection (BSNL, Jio, Airtel) |
| **NIXI** | India: internet exchange, `.in`, IRINN |
| **TRAI / DoT** | India: regulation / licences |

### 5. Other terms
**Web 1.0** (read only) → **Web 2.0** (write, social) → **Web 3.0** (Semantic / Blockchain) · **Deep web** (behind a login) ⊃ **Dark web** (Tor, hidden) · Definition of **Broadband** in India: at least **2 Mbps** (since 2023) · **IXP** = a place joining ISPs.

## Tricks
- **Inter = between (all), Intra = inside, Extra = some from outside.**
- **SMTP = send; POP = Pull and remove; IMAP = kept on the Internet.**
- The same email on both phone and laptop → **IMAP**.
- "Internet = WWW" → **wrong**. "Chrome is a search engine" → **wrong**.

## Examples
**Example 1:** A company lets its supplier see the stock. → **Extranet**

**Example 2:** Email to 50 people, nobody should see another's address. → **BCC**

**Example 3:** An email read on the phone also shows as "read" on the laptop. Which protocol? → **IMAP**

**Example 4:** What is Nginx? (A) Browser (B) Web server (C) Search engine (D) Protocol → **B**
