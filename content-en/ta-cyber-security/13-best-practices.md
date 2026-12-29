---
title_en: "Best Practices: Passwords, Email, Remote Access, Mobile, Hygiene, KPI"
---

## What is it?
- **Cyber Hygiene** = a daily **habit of cleanliness** — like washing hands before eating: updates, strong passwords, backup, no doubtful links.
- Most attacks succeed through **human mistakes** — so training is as important as a firewall.
- **KPI (Key Performance Indicator)** = a **figure that shows how** security **is doing**.

## Rules
### 1. Password Management

| Do | Don't |
|---|---|
| **Long** (12–16+; passphrase: `Kesar-Vad-Chakli-92`) | Date of birth, `123456`, `Password@1` |
| **Different for each site** | The same everywhere |
| **Password Manager** (Bitwarden, KeePass) | On paper near the monitor |
| **MFA** on, **Passkey** where possible | Give the OTP to nobody |
| **Change at once** if leaked | |

- **New advice of NIST SP 800-63B:** **length > complexity**; a forced change every 90 days is **not needed**, only if a leak is suspected; check against the list of leaked ones.
- **Password policy** = the organisation's written rule: minimum length, lockout on wrong tries, MFA.

### 2. Email Security — SPF, DKIM, DMARC (important)

| | It asks | How |
|---|---|---|
| **SPF** | "Is this **server** allowed to send?" | A list of valid **IPs** in DNS |
| **DKIM** | "Was it **changed** on the way?" | **Digital signature** (public key in DNS) |
| **DMARC** | "Both failed → **what to do?**" | Policy: **none / quarantine / reject** + report |

- All three are **DNS TXT records**. Email encryption: **S/MIME** (certificate), **PGP** (Web of Trust). On the way: STARTTLS.
- **Recognise phishing:** hurry/fear ("will be closed in 24 hours") · wrong domain (`sbi-kyc.in`, `gujarat-gov.co`) · attachments `.exe, .html, .iso` · keep the mouse on a link to see the true address.
- For government work use **only government email (gov.in)**.

### 3. Internet Security
- See **HTTPS** (the lock only means encryption, not that the site is **genuine**!) · update the browser · few extensions · government sites are **.gov.in / .nic.in** · no unknown downloads · Ad blocker / DNS filtering.

### 4. Secure Remote Access (working from far)
- **VPN / ZTNA + MFA** · **do not leave RDP (3389) / SSH (22) directly open** to the internet → behind a VPN or **Jump server** · **SSH key**, not password · no Telnet, FTP → **SSH, SFTP** · session timeout in 10–15 minutes · AnyDesk / TeamViewer **never to strangers**.

### 5. Mobile Security

| | Meaning |
|---|---|
| **MDM** (Mobile Device Management) | Manages office phones **from far**: policy, apps, **Remote wipe** |
| **MAM** | Manages only the office **apps** |
| **BYOD** | Your own phone in the office → **Containerisation** (office and personal kept apart) |
| **COPE** | Office phone, personal use allowed |

- Only **Play Store / App Store**; do not open APK links (the "wedding card.apk" fraud!) · **No Root/Jailbreak** · check app **permissions** · Screen lock, Find My Device · if lost, block the IMEI in **CEIR (Sanchar Saathi)** · avoid public USB chargers (**Juice jacking**) · SIM suddenly dead → suspect a **SIM swap**.

### 6. Security Awareness Lifecycle (named in the syllabus)
**1. Assess (where are we weak?) → 2. Plan / Design → 3. Develop (material) → 4. Implement / Deliver (training, a fake phishing test = **Phishing simulation**) → 5. Measure → 6. Improve → again 1**
- Based on: NIST SP 800-50. **Awareness** (drawing attention — everyone) → **Training** (skill — by role) → **Education** (deep knowledge — experts). October = **Cyber Security Awareness Month**; first Wednesday of each month = **Cyber Jaagrookta Diwas**.

### 7. Security KPI

| KPI | Calculation | Good |
|---|---|---|
| **MTTD** | Total time to detect ÷ incidents | Low |
| **MTTR** | Total time to repair ÷ incidents | Low |
| **Patch compliance** | Patched ÷ total | ≥ 95% |
| **Phishing click rate** | Clicks ÷ sent | < 5% |
| **MFA coverage** | With MFA ÷ total accounts | 100% |
| **Training completion** | | 100% |

- **KPI** = how the work went; **KRI (Key Risk Indicator)** = a warning that risk **is rising**.

## Tricks
- **SPF = Server who, DKIM = Digital signature, DMARC = Decision (what to do).**
- **Long = strong:** 12 with only small letters → 26¹² ≈ 9.5 × 10¹⁶; 8 with all symbols → 94⁸ ≈ 6.1 × 10¹⁵. **The long one is 15 times stronger!**
- Lock 🔒 = **the path is safe**, not that **the other side is genuine**.

## Examples
**Example 1:** Fake phishing sent to 300, 45 clicked. After training 12. Rate? → 15% → **4%**

**Example 2:** Patches in 184 of 200 servers. Compliance? → **92%** (below the target of 95%)

**Example 3:** Someone sends fake emails in the name of your domain; to reject them directly. → **DMARC `p=reject`**

**Example 4:** An officer's office phone was stolen. To save the data? → **MDM — Remote wipe**
