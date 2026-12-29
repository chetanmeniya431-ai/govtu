---
title_en: Wi-Fi Security (WEP to WPA3) and Zero Trust
---

## What is it?
- **Wi-Fi Security** — waves go **outside** the walls too, so anyone can listen → encryption is needed.
- **Zero Trust** = **"Never trust, always verify"** — no **automatic** trust in anyone, not even insiders. Old way: a fort — cross the gate and the whole palace is open. New way: an ID card **at every room**.

## Rules
### 1. Growth of Wi-Fi security (important)

| | Year | Encryption | Status |
|---|---|---|---|
| **WEP** | 1999 | **RC4**, 24-bit IV | **Broken in minutes** |
| **WPA** | 2003 | RC4 + **TKIP** | Temporary, old |
| **WPA2** | 2004 | **AES-CCMP** (802.11i) | Works; the **KRACK** (2017) flaw |
| **WPA3** | **2018** | **SAE** (Dragonfly), Enterprise 192-bit | **Safest** |

- **Benefits of WPA3:** **SAE** → no offline dictionary attack · **Forward Secrecy** (old talk cannot be opened later) · **PMF** compulsory (stops deauth) · **OWE / Enhanced Open** (encryption even in Wi-Fi without a password).
- **Personal (PSK)** = one password for all (home) · **Enterprise (802.1X + RADIUS)** = **each has their own login** (office).

### 2. Wi-Fi attacks and protection

| Attack | What |
|---|---|
| **Evil Twin** | A **fake Wi-Fi with the same name** ("Airport_Free") |
| **Rogue AP** | A router in the office without approval |
| **Deauthentication** | Making the connection break |
| **Wardriving** | Going round to find open Wi-Fi |
| **WPS PIN** | An 8-digit PIN is easily broken → **turn WPS off** |

- **Home router:** **change the default admin password**, WPA3/WPA2-AES, WPS off, firmware update, **separate Guest network**. Hiding the SSID and MAC filters — **not real security**.
- **Public Wi-Fi:** no banking, see HTTPS, VPN, Auto-connect off.

### 3. Zero Trust — 3 principles
1. **Verify explicitly** — check identity, device, place, risk every time.
2. **Least privilege** — the least rights, for a short time (Just-in-Time).
3. **Assume breach** — suppose the attacker **is already inside** → **Micro-segmentation** (small parts), encrypt all, keep records.

### 4. Parts (NIST SP 800-207, 2020)

| Part | What it does |
|---|---|
| **Policy Engine (PE)** | The **decision** — allow or not |
| **Policy Administrator (PA)** | Opens/closes the path |
| **Policy Enforcement Point (PEP)** | The **door** — carries it out |

- PE + PA = **PDP (Policy Decision Point)**.
- **5 pillars (CISA):** Identity, Devices, Networks, Applications & Workloads, Data.
- The term was given by: **John Kindervag** (Forrester, 2010). Google's **BeyondCorp**.

| | **VPN (old way)** | **ZTNA (Zero Trust Network Access)** |
|---|---|---|
| You get | **The whole network** | **Only one app** |
| Checking | Once, at the start | **Continuous** |
| Device check | Usually not | Yes |

- **SASE** = network + security (SD-WAN + ZTNA + SWG + CASB + FWaaS) from the cloud.
- **Lateral movement** = spreading from one machine to another → stopped by micro-segmentation.

## Tricks
- **Remember W-E-P = "Weak Encryption Protocol"** (its true name is Wired Equivalent Privacy).
- **WPA2 = AES, WPA3 = SAE** (just the letters rearranged!).
- Zero Trust = **"an ID card at every room"**; 3 principles **V-L-A** (Verify, Least, Assume).
- PEP = **P**orch (door); PE = brain.

## Examples
**Example 1:** In the office each employee uses Wi-Fi with their own ID. → **WPA2/WPA3-Enterprise (802.1X + RADIUS)**

**Example 2:** In a café there are two networks named "Cafe_WiFi", one is a hacker's. → **Evil Twin**

**Example 3:** An employee is inside the office, still MFA and a device check. Which principle? → **Zero Trust — Verify explicitly**

**Example 4:** Malware came on one laptop but did not reach another department. The reason? → **Micro-segmentation**
