---
title_en: "Cyber Attacks: Malware, Ransomware, Phishing, Social Engineering, DDoS"
---

## What is it?
- **Malware** = **Mal**icious Soft**ware** — a program made to do harm.
- **Phishing** = taking a password by **cheating** with a fake email/website — a hook to catch fish.
- **Social Engineering** = cheating the **person**, not the machine — "I am calling from the bank, give the OTP".
- **Botnet** = a crowd of thousands of computers under a hacker's control (the owners do not know).

## Rules
### 1. Types of Malware (important)

| Name | How to recognise |
|---|---|
| **Virus** | **Sticks to another file**; spreads when a person opens it |
| **Worm** | Spreads in the network **by itself**, needs no file (how WannaCry spread) |
| **Trojan** | **Disguised as a good program**; does not spread by itself |
| **Ransomware** | **Encrypts** files and asks for **ransom** (WannaCry 2017, LockBit) |
| **Spyware** | Secret **spying** |
| **Keylogger** | Records everything **typed** |
| **Adware** | Advertisements |
| **Rootkit** | **Hides deep** in the OS, with admin rights |
| **Backdoor** | A secret back door |
| **Logic bomb** | Goes off on a **particular date/condition** |
| **Fileless** | No file on disk, only in RAM |
| **Cryptojacking** | Earns crypto with your CPU |

- **Ransomware — Double extortion:** encrypts + "I will publish the data". **Protection: offline backup, patches, MFA; do not pay the ransom; inform CERT-In.** **RaaS** = Ransomware as a Service.

### 2. Phishing and Social Engineering

| Name | Method |
|---|---|
| **Phishing** | The same email to everyone |
| **Spear phishing** | A **particular person**, with their details |
| **Whaling** | A **big officer** (CEO, secretary) |
| **Vishing** | **V**oice — phone |
| **Smishing** | **S**MS |
| **Quishing** | **Q**R code |
| **Pharming** | A **fake site** even when you type the right address (by changing DNS) |
| **BEC** | "Send money at once" in an officer's name |
| **Pretexting** | A false story |
| **Baiting** | Temptation — a **USB** lying around |
| **Tailgating / Piggybacking** | Entering a door behind someone |
| **Shoulder surfing** | Looking over the shoulder |
| **Dumpster diving** | Papers from the dustbin |
| **Deepfake** | Fake voice/video by AI |

- In India: **Digital Arrest** — fake police on a video call. **There is nothing like "digital arrest" in law** → call **1930**.

### 3. Network and web attacks

| | What |
|---|---|
| **DoS** | Heavy requests from **one** machine → service stops |
| **DDoS** | From **many** machines (**Botnet**) — Volumetric (UDP flood), Protocol (**SYN flood**), Application (HTTP flood) |
| **MITM** (Man in the Middle) | Sits between two and listens/changes |
| **Spoofing** | False identity (IP, email, ARP, DNS) |
| **Replay** | **Sending again** a genuine message that was caught → remedy: OTP, timestamp, nonce |
| **DNS cache poisoning** | Putting a wrong IP in the DNS list → remedy: **DNSSEC** |
| **Amplification** | Small request, **large answer** on the victim (DNS, NTP) |
| **Buffer overflow** | **More data** than the space → nearby memory is spoiled and the attacker's code runs |
| **Watering hole** | Infecting the very site the target **often visits** |
| **Insider threat** | A person **inside** (careless or on purpose) → remedy: Least privilege, log |
| **Sniffing** | Reading packets |
| **Session hijacking** | Stealing the cookie of a running login |
| **SQL Injection / XSS** | Putting in database commands / a script in the browser |
| **Supply chain attack** | In the update of trusted software (SolarWinds 2020) |
| **Zero-day**, **APT** | A flaw without a patch; long, hidden, often state-sponsored |

- Protection from DDoS: CDN, rate limiting, scrubbing centre, WAF.

### 4. Password attacks (named in the syllabus)

| Name | Method | Protection |
|---|---|---|
| **Brute Force** | **Every possible** combination | Long password, **account lockout** |
| **Dictionary** | A list of **known words** | No common words |
| **Credential stuffing** | A **leaked** password of another site | Different everywhere, **MFA** |
| **Password spraying** | **One** password, **many** accounts (to avoid lockout) | MFA |
| **Rainbow table** | A ready table of hashes | **Salt** |
| **Keylogging** | Stolen while typing | Antivirus |

## Tricks
- **Virus = needs a Host, Worm = by itself, Trojan = disguise.**
- **Smi = SMS, Vi = Voice, Qui = QR, Whale = a big fish.**
- **Spraying: 1 password × many accounts; Brute: 1 account × many passwords.**
- **Pharming = Phishing + DNS** — even without clicking a link.
- The extra **D** of DoS → DDoS **= Distributed (many machines)**.

## Examples
**Example 1:** Files do not open, with the message "send Bitcoin". → **Ransomware**

**Example 2:** A fake email to the Chief Secretary with their name and post. → **Whaling**

**Example 3:** At most how many tries to break a 4-digit PIN by brute force? → 10⁴ = **10,000**; 6 digits → 10,00,000. Protection: lock after 3 mistakes

**Example 4:** Requests from 50,000 computers together, the site is down. → **DDoS (Botnet)**; broken: **Availability**
