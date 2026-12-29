---
title_en: "Mobile Platforms: Flutter and React Native"
---

## What is it?
- Mobile apps are for two main OSs: **Android (Google)** and **iOS (Apple)**.
- **Native app** = **separate code** for each (double work). **Cross-platform** = **one code, both places** — one key, two locks.
- **Flutter** and **React Native** = the best-known cross-platform frameworks.

## Rules
### 1. Types of apps

| Type | Made with | Speed | Example |
|---|---|---|---|
| **Native** | Android: **Kotlin** / Java · iOS: **Swift** / Objective-C | **Fastest** | Google Maps |
| **Cross-platform** | **Flutter, React Native**, .NET MAUI, Kotlin Multiplatform | Almost native | |
| **Hybrid** | HTML/CSS/JS + WebView: **Ionic, Cordova** | Slow | |
| **Web / PWA** | In the browser | Depends on the internet | |

### 2. Flutter vs React Native (named in the syllabus)

| | **Flutter** | **React Native** |
|---|---|---|
| Made by | **Google** (2017; stable 1.0 — December 2018) | **Meta (Facebook)** (2015) |
| Language | **Dart** | **JavaScript / TypeScript** |
| Look | **Widget** — "everything is a widget" | React **Component**, JSX |
| Who draws the screen | **Its own engine — Impeller** (older: Skia) | **The OS's own (native) parts** |
| Code | AOT → **machine code** | Hermes JS engine; new architecture (Fabric, TurboModules, **JSI**) |
| Look on both OSs | **The same** | Differs by OS |
| Quick changes | **Hot Reload** | **Fast Refresh** |
| Web / Desktop | Also possible | Mainly mobile |

- **Flutter:** `StatelessWidget` (does not change) · `StatefulWidget` (changes, `setState()`).
- **React Native:** `<View>`, `<Text>`, `useState()`; **Expo** = an easy start.

### 3. Basic Android terms

| Term | Meaning |
|---|---|
| **Activity** | One screen. Life cycle: onCreate → onStart → onResume → onPause → onStop → onDestroy |
| **Service** | Work running in the background (a song) |
| **Broadcast Receiver** | Listens to announcements like "battery low" |
| **Content Provider** | Data shared with other apps (contacts) |
| **Intent** | A message from one part to another |
| **Manifest** | The app's information and **Permissions** |
| **APK / AAB** | Install file / for the Play Store (Android App Bundle) |

- iOS file = **IPA**. Stores: **Google Play** ($25 once), **App Store** ($99 yearly).
- Tools: **Android Studio** (Android), **Xcode** (iOS — **needs a Mac**).

### 4. Points to note in mobile apps
- Works **Offline** (SQLite, Room, Hive) · **Push notification** (FCM — Firebase Cloud Messaging; APNs for Apple) · battery, slow internet.
- Security: **OWASP Mobile Top 10 (2024)** — number 1 "Improper Credential Usage" → **do not write keys** in the app; Certificate pinning; Root/Jailbreak check.

## Tricks
- **"Flutter — Dart — Google"; "React — JS — Facebook".** Learn these threes.
- **Flutter draws by itself, React Native asks the OS to draw.**
- Android language: **Kotlin** (Google's first choice since 2019); iOS: **Swift**.
- A Mac is needed to build an iOS app — even with Flutter.

## Examples
**Example 1:** The team knows JavaScript/React and quickly needs apps for both OSs. → **React Native**

**Example 2:** In Flutter, a number changes when text is tapped. Which widget? → **StatefulWidget**

**Example 3:** A heavy 3D game or AR app. Which type? → **Native** (maximum speed)

**Example 4:** The language of Flutter? (A) Java (B) Kotlin (C) Dart (D) Swift → **C**
