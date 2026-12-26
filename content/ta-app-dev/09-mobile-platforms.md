---
title_gu: મોબાઇલ પ્લેટફોર્મ — Flutter / React Native
title_en: "Mobile Platforms: Flutter and React Native"
section: ta-app-dev
order: 9
marks_weight: 3
---

## આ શું છે?
- મોબાઇલ એપ બે મુખ્ય OS માટે: **Android (Google)** અને **iOS (Apple)**.
- **Native app** = દરેક માટે **અલગ કોડ** (બે વાર મહેનત). **Cross-platform** = **એક કોડ, બંને જગ્યાએ** — એક ચાવી, બે તાળાં.
- **Flutter** અને **React Native** = સૌથી જાણીતા cross-platform framework.

## નિયમ
### 1. એપના પ્રકાર

| પ્રકાર | શેમાં બને | ઝડપ | ઉદાહરણ |
|---|---|---|---|
| **Native** | Android: **Kotlin** / Java · iOS: **Swift** / Objective-C | **સૌથી ઝડપી** | Google Maps |
| **Cross-platform** | **Flutter, React Native**, .NET MAUI, Kotlin Multiplatform | લગભગ native | |
| **Hybrid** | HTML/CSS/JS + WebView: **Ionic, Cordova** | ધીમું | |
| **Web / PWA** | બ્રાઉઝરમાં | ઇન્ટરનેટ પર આધાર | |

### 2. Flutter vs React Native (સિલેબસમાં નામથી)

| | **Flutter** | **React Native** |
|---|---|---|
| કોણે | **Google** (2017; સ્થિર 1.0 — ડિસેમ્બર 2018) | **Meta (Facebook)** (2015) |
| ભાષા | **Dart** | **JavaScript / TypeScript** |
| દેખાવ | **Widget** — "બધું જ widget છે" | React **Component**, JSX |
| ચિત્ર કોણ દોરે | **પોતાનું engine — Impeller** (જૂનું: Skia) | **OS ના પોતાના (native) ભાગ** |
| કોડ | AOT → **machine code** | Hermes JS engine; નવું architecture (Fabric, TurboModules, **JSI**) |
| દેખાવ બંને OS પર | **એકસરખો** | OS પ્રમાણે જુદો |
| ઝડપી બદલાવ | **Hot Reload** | **Fast Refresh** |
| Web / Desktop | પણ બને | મુખ્યત્વે મોબાઇલ |

- **Flutter:** `StatelessWidget` (બદલાય નહીં) · `StatefulWidget` (બદલાય, `setState()`).
- **React Native:** `<View>`, `<Text>`, `useState()`; **Expo** = સહેલી શરૂઆત.

### 3. Android ના મૂળ શબ્દો

| શબ્દ | અર્થ |
|---|---|
| **Activity** | એક સ્ક્રીન. જીવનચક્ર: onCreate → onStart → onResume → onPause → onStop → onDestroy |
| **Service** | પાછળ ચાલતું કામ (ગીત) |
| **Broadcast Receiver** | "બૅટરી ઓછી" જેવી જાહેરાત સાંભળે |
| **Content Provider** | બીજી એપ સાથે ડેટા (contacts) |
| **Intent** | એક ભાગથી બીજા ભાગને સંદેશ |
| **Manifest** | એપની માહિતી અને **પરવાનગી (Permissions)** |
| **APK / AAB** | સ્થાપવાની ફાઇલ / Play Store માટે (Android App Bundle) |

- iOS ફાઇલ = **IPA**. Store: **Google Play** ($25 એક વાર), **App Store** ($99 વાર્ષિક).
- સાધન: **Android Studio** (Android), **Xcode** (iOS — **Mac જોઈએ**).

### 4. મોબાઇલ એપમાં ધ્યાન
- **Offline** ચાલે (SQLite, Room, Hive) · **Push notification** (FCM — Firebase Cloud Messaging; Apple માટે APNs) · બૅટરી, ધીમું નેટ.
- સુરક્ષા: **OWASP Mobile Top 10 (2024)** — નંબર 1 "Improper Credential Usage" → એપમાં **key ન લખો**; Certificate pinning; Root/Jailbreak તપાસ.

## ટ્રિક
- **"ફ્લટર — ડાર્ટ — ગૂગલ"; "રિએક્ટ — JS — ફેસબુક".** આ ત્રણ-ત્રણની જોડ ગોખો.
- **Flutter પોતે દોરે, React Native OS પાસે દોરાવે.**
- Android ભાષા: **Kotlin** (2019 થી Google ની પહેલી પસંદ); iOS: **Swift**.
- iOS એપ બનાવવા Mac જોઈએ — Flutter હોય તો પણ.

## ઉદાહરણ
**ઉદાહરણ 1:** ટીમને JavaScript/React આવડે છે, ઝડપથી બંને OS ની એપ જોઈએ. → **React Native**

**ઉદાહરણ 2:** Flutter માં લખાણ દબાવતાં સંખ્યા બદલાય. કયું widget? → **StatefulWidget**

**ઉદાહરણ 3:** ભારે 3D ગેમ કે AR એપ. કયો પ્રકાર? → **Native** (મહત્તમ ઝડપ)

**ઉદાહરણ 4:** Flutter ની ભાષા? (A) Java (B) Kotlin (C) Dart (D) Swift → **C**
