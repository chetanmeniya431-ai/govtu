---
title_gu: ઓપન સોર્સ લાઇસન્સ — GPL, MIT, Apache
title_en: "Open Source Licenses: GNU GPL, MIT, Apache"
section: ta-licenses
order: 2
marks_weight: 4
---

## આ શું છે?
- **Open Source Software (OSS)** = જેનો **સોર્સ કોડ ખુલ્લો** — વાંચો, બદલો, વહેંચો. દાદીની રેસિપી બધાને લખી આપી; સુધારો કરીને પાછી વહેંચો.
- પણ "ખુલ્લું" એટલે "**કોઈ નિયમ નહીં**" એવું **નહીં** — દરેકનું **લાઇસન્સ** હોય: GPL, MIT, Apache.
- **Copyleft (કૉપીલેફ્ટ)** = "મારો કોડ વાપરો, બદલો — પણ **તમે બનાવેલું પણ ખુલ્લું** રાખો." (કૉપીરાઇટની ઊલટી વાત, પણ કૉપીરાઇટના આધારે જ.)

## નિયમ
### 1. Free Software ની 4 સ્વતંત્રતા (FSF — રિચર્ડ સ્ટૉલમેન, Richard Stallman)

| # | સ્વતંત્રતા |
|---|---|
| **0** | કોઈ પણ હેતુ માટે **ચલાવવું** |
| **1** | કોડ **ભણવો અને બદલવો** |
| **2** | **નકલ વહેંચવી** |
| **3** | **સુધારેલી** નકલ વહેંચવી |

- **GNU Project** 1983, **FSF** 1985 (Stallman) · **OSI (Open Source Initiative)** 1998 — "Open Source Definition" (10 શરત).

### 2. ત્રણ મુખ્ય લાઇસન્સ (સિલેબસમાં નામથી)

| | **GNU GPL** | **MIT** | **Apache 2.0** |
|---|---|---|---|
| પ્રકાર | **Strong Copyleft** | **Permissive** (સૌથી સાદું) | **Permissive** |
| બદલીને **બંધ (proprietary)** બનાવાય? | **ના** — એ જ GPL રાખવું | **હા** | **હા** |
| સોર્સ આપવો પડે? | **હા** (વહેંચો ત્યારે) | ના | ના |
| કૉપીરાઇટ નોંધ રાખવી | હા | **હા (એક જ શરત)** | હા + **NOTICE** ફાઇલ |
| **Patent નો હક** | GPLv3 માં હા | લખેલો નથી | **સ્પષ્ટ આપે** |
| બદલ્યું તે લખવું | હા | ના | **હા** |
| ઉદાહરણ | **Linux kernel (v2)**, Git, WordPress, Bash | **React, jQuery, Node.js**, Rails, Laravel | **Android (AOSP), Kubernetes, TensorFlow**, Hadoop, Swift |

- GPLv2 (1991), **GPLv3 (2007)** — "Tivoization" (હાર્ડવેરથી રોકવું) અને patent સામે.

### 3. બીજાં ઓળખો

| લાઇસન્સ | ખાસિયત | ઉદાહરણ |
|---|---|---|
| **LGPL** (Lesser GPL) | **Weak copyleft**: library ને **બંધ એપ સાથે જોડી** શકાય | GTK, FFmpeg |
| **AGPL** | GPL + **નેટવર્ક પર સેવા** આપો તો પણ કોડ આપો | Nextcloud, Grafana |
| **BSD** (2-, 3-clause) | MIT જેવું | FreeBSD, Nginx |
| **MPL 2.0** | **ફાઇલ સ્તરનું** copyleft | Firefox |
| **Creative Commons** | કોડ માટે નહીં — **લખાણ, ચિત્ર**: CC BY, BY-SA, BY-NC | Wikipedia (CC BY-SA) |
| Dual license | બે રસ્તા: GPL અથવા પૈસા | MySQL, Qt |

- **કડકાઈનો ક્રમ:** Public Domain → **MIT/BSD → Apache** → MPL → LGPL → **GPL → AGPL** (સૌથી કડક).

### 4. વ્યવહારમાં ધ્યાન
- GPL કોડ **ફક્ત સંસ્થાની અંદર** વાપરો (બહાર ન વહેંચો) → સોર્સ જાહેર કરવાની **જરૂર નથી**. **AGPL** માં વેબ સેવા હોય તો જરૂર.
- **Apache 2.0 કોડ GPLv3 માં** ભળે; **GPLv2-only માં નહીં**.
- **License વગરનું GitHub repo** = **બધા હક માલિકના** — વાપરી ન શકાય!
- **ફાયદા:** મફત/સસ્તું, પારદર્શક, vendor lock-in નહીં, સમુદાયની મદદ. **ખામી:** સહાય જાતે, લાઇસન્સનું ધ્યાન.
- ભારત: **OpenForge** (openforge.gov.in, NeGD) — સરકારી કોડ વહેંચવાનું મંચ; **BOSS Linux** (C-DAC); GODL-India = સરકારી **ડેટા**નું લાઇસન્સ.

## ટ્રિક
- **G-PL = "Give back" (પાછું આપો). MIT = "Mast — જે કરવું હોય તે કરો (નામ રાખો)". Apache = MIT + Patent.**
- "**Copyleft**" → GPL પરિવાર. "**Permissive**" → MIT, BSD, Apache.
- "**SaaS પણ પકડે**" → **AGPL**. "**Library**" → **LGPL**.
- Linux kernel = **GPLv2** (v3 નહીં) — સીધું પૂછાય.

## ઉદાહરણ
**ઉદાહરણ 1:** કંપની GPL કોડ બદલી **બંધ** સોફ્ટવેર તરીકે વેચવા માગે છે. ચાલે? → **ના** — સોર્સ GPL હેઠળ આપવો પડે

**ઉદાહરણ 2:** કયા લાઇસન્સમાં વાપરનારને **patent નો સ્પષ્ટ હક**? → **Apache 2.0**

**ઉદાહરણ 3:** સૌથી ટૂંકું, ફક્ત કૉપીરાઇટ નોંધ રાખવાની શરત? → **MIT**

**ઉદાહરણ 4:** GitHub પર LICENSE ફાઇલ વગરનો કોડ મળ્યો. વાપરી શકાય? → **ના** (માલિકની પરવાનગી વગર)
