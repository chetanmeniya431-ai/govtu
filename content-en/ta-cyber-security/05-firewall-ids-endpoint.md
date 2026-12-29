---
title_en: Firewalls, IDS/IPS, VPN and Endpoint Security (EDR)
---

## What is it?
- **Firewall** = the network's **watchman** — by a list, who may come and go.
- **IDS** = **CCTV + alarm** — **warns** if a thief is seen. **IPS** = **stops** the thief too.
- **VPN** = a **private tunnel** in a public road.
- **Endpoint** = a device at the end of the network (laptop, phone, server). **EDR** = a **detective + doctor** sitting on each endpoint.

## Rules
### 1. Types of Firewall

| Type | What it looks at | OSI |
|---|---|---|
| **Packet filtering** (Stateless) | IP, port — each packet separately | 3–4 |
| **Stateful inspection** | **Remembers** running connections | 3–4 |
| **Proxy / Application gateway** | Sits in between and sees the content | 7 |
| **NGFW** (Next-Gen) | Stateful + **knows apps + IPS + TLS check** | 3–7 |
| **WAF** | **Only web** — SQL injection, XSS | 7 |
| **Host-based** | On one machine (Windows Defender Firewall) | |
| **Cloud / FWaaS** | In the cloud (Security Group) | |

- **Rules are read from the top**, the first match applies; the last is **Default Deny / Implicit deny** (what is not written is closed).
- **DMZ** = the area **between** inside and outside — web/mail servers are there. **Bastion host / Jump server** = one strong door for admins.

### 2. IDS vs IPS

| | **IDS** | **IPS** |
|---|---|---|
| Job | **Finds, warns** | **Finds and stops** |
| Where | At the side (**Out-of-band**, SPAN port) | **On the path (Inline)** |
| If it is wrong | False warning | **Genuine traffic is stopped** |

- **HIDS** (one machine) / **NIDS** (the whole network). Tools: **Snort, Suricata**, OSSEC.
- **Ways of finding:** **Signature-based** (known print — does not catch the new) · **Anomaly-based** (different from normal — catches zero-days, but **more false warnings**).

| | There is an attack | No attack |
|---|---|---|
| **Warned** | True Positive ✔ | **False Positive** (false alarm) |
| **Did not warn** | **False Negative** (most dangerous) | True Negative ✔ |

- **Honeypot** = a **fake** server to trap attackers · **Sandbox** = running a doubtful file in a separate box · **NAC** = checking a device before it joins the network · **DLP** = stops data from going out · **UTM** = everything in one box.

### 3. VPN

| | **Remote Access VPN** | **Site-to-Site VPN** |
|---|---|---|
| Who | One employee → office | office ↔ office |

- Protocol: **IPsec** (AH = integrity; **ESP = secrecy + integrity**; IKE = keys; modes: **Transport** (only payload), **Tunnel** (whole packet)), **SSL/TLS VPN**, **WireGuard** (fast, new), OpenVPN, L2TP; **PPTP — not secure**.
- **Split tunnel** = only office traffic by VPN, the rest direct. Weakness: once inside → the whole network → so **Zero Trust (ZTNA)**.

### 4. Endpoint Security

| | What it does |
|---|---|
| **Antivirus (AV)** | Known signatures |
| **NGAV** | AI, behaviour |
| **EDR** (Endpoint Detection & Response) | Constant record, **find + investigate + isolate** |
| **XDR** | Endpoint + network + email + cloud **together** |
| **MDR** | An outside company looks after it 24×7 |
| **MDM / UEM** | Policy for phones and devices |
| **Disk encryption** | BitLocker, FileVault |
| **Patch management** | Updates in time |
| **Application whitelisting** | Only approved apps |

## Tricks
- **IDS = D for Detect; IPS = P for Prevent.**
- **WAF = only Web; NGFW = everything.**
- **False Negative = the thief came and the alarm did not ring** → the worst.
- **EDR = "one device", XDR = "eXtended — everything".**
- The last line of a firewall is always **Deny all**.

## Examples
**Example 1:** Which one stops SQL injection? → **WAF**

**Example 2:** Rules: (1) Allow 443 any; (2) Deny 10.0.0.5 any; (3) Deny all. From 10.0.0.5 to port 443? → the first rule → **Allow** (wrong order; Deny must be above)

**Example 3:** An IDS gave 200 warnings, 150 were false. False positives? → **150** (75%)

**Example 4:** Malware in a laptop; the SOC cut it off from the network remotely. → **EDR**

**Example 5:** Which method catches a new, never-seen attack? → **Anomaly-based**
