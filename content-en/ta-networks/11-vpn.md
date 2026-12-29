---
title_en: "VPN: Introduction"
---

## What is it?
- **VPN (Virtual Private Network)** = a **private tunnel** made over the public internet. An outsider sees that "something is passing" but **not what is inside**.
- Like a **government car with closed windows** on a public road.
- Uses: using the office network from home, joining offices of two cities, safety on public Wi-Fi.

## Rules
### 1. What does a VPN do? — 3 jobs
1. **Tunneling** = putting a packet **inside** another packet (Encapsulation).
2. **Encryption** = nobody can read it (**AES-256**).
3. **Authentication** = both ends are genuine.
- Also: your **IP is hidden**, the VPN server's IP is seen.

### 2. Types (important)

| | **Remote Access VPN** | **Site-to-Site VPN** |
|---|---|---|
| Who is joined | **One person** ↔ office | **Two offices** (whole networks) |
| Software | A **VPN client** in each PC | Only in both **routers/firewalls** |
| Example | Work from home | Gandhinagar ↔ Surat office |
| When on | When needed | **Always** |

- Site-to-Site: **Intranet-based** (own branches) / **Extranet-based** (partners). **MPLS VPN** = through an ISP.

### 3. VPN Protocol

| Protocol | Layer | Feature |
|---|---|---|
| **PPTP** | 2 | **Oldest, not secure** — do not use (port 1723) |
| **L2TP / IPsec** | 2 + 3 | L2TP itself does **not** encrypt → with IPsec |
| **IPsec** | **3** | Most used site-to-site |
| **SSL/TLS VPN** | 4–7 | Works even **from a browser** (443) |
| **OpenVPN** | | open-source, TLS |
| **WireGuard** | 3 | **New, light, fast** (only UDP) |
| **IKEv2** | | Good for mobiles (works even if the network changes) |

### 4. Parts of IPsec

| Part | What it does |
|---|---|
| **AH** (Authentication Header) | Genuine + not changed; **no encryption** |
| **ESP** (Encapsulating Security Payload) | **encryption** + authentication |
| **IKE** | Exchange of keys |

| **Transport mode** | **Tunnel mode** |
|---|---|
| Encrypts only the **payload** | Encrypts the **whole packet** + new header |
| Host ↔ Host | **Site ↔ Site (VPN)** |

### 5. Benefits, drawbacks and India
- **Benefits:** security, privacy, **cheaper** than a leased line. **Drawbacks:** a little slower, trust in the VPN company, once inside → everything open (→ the idea of **ZTNA / Zero Trust**).
- **CERT-In (28 April 2022):** VPN providers must keep users' names, IPs and contacts for **5 years**. (This does not apply to a company's VPN for its **own** employees.)
- **Using a VPN is not illegal**, but committing a crime with it is a crime.
- **VPN ≠ complete anonymity**; **VPN ≠ antivirus**. **Split tunneling** = only office traffic goes through the VPN.

## Tricks
- **V-P-N = "a Very Private pipe in the Network"** — tunnel + lock + identity.
- **AH = "A for Authentic" (only genuine), ESP = "E for Encrypt".**
- **Transport = cover the goods; Tunnel = cover the whole vehicle.**
- PPTP → "old, not secure"; WireGuard → "new, fast".

## Examples
**Example 1:** An officer sees office files from home. Which VPN? → **Remote Access**

**Example 2:** To join 33 district offices permanently to Gandhinagar. → **Site-to-Site (IPsec Tunnel mode)**

**Example 3:** In IPsec, who gives encryption? → **ESP** (not AH)

**Example 4:** Bank work on an airport's free Wi-Fi. Best? → your own mobile data, otherwise **VPN + HTTPS**
