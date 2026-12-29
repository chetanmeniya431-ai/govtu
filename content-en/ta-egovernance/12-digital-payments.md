---
title_en: "Digital Payments: UPI, AePS, NETC/FASTag, IMPS, NEFT, RTGS, CBDC"
---

## What is it?
- **Digital Payment** = money without cash: phone, card, finger.
- **NPCI (National Payments Corporation of India)** = the body that runs the country's payment systems (**2008**; RBI + banks, non-profit).
- **UPI** = **instantly** from one bank account to another by phone. **AePS** = money in the village itself by **finger + Aadhaar**. **NETC / FASTag** = paying toll **without stopping**.

## Rules
### 1. UPI (very important)

| Point | Details |
|---|---|
| Full name | **Unified Payments Interface** |
| Began | **11 April 2016**, NPCI; app **BHIM** (30 Dec 2016) |
| Base | Built on **IMPS**; 24×7 |
| Identity | **VPA / UPI ID** (`name@bank`), mobile, QR |
| Security | Phone + **UPI PIN** (2FA) |
| Limit | Normally **₹1 lakh**; ₹5 lakh for verified merchants such as tax, insurance, stock market |
| Nov 2026 | **24.72 billion** transactions, **₹31.13 lakh crore** |

- **UPI Lite** = small payments without PIN (up to ₹1,000) · **UPI 123PAY** = for **simple phones** · **UPI Circle** = letting someone else pay from your account · **\*99#** = without internet.
- **2026:** approval by face/finger up to ₹10,000 (from 7 August); the **true name** registered with the bank is shown before paying.
- **Abroad:** Bhutan, Nepal, Singapore, UAE, Sri Lanka, Mauritius, France, Qatar.

### 2. AePS (Aadhaar enabled Payment System)
- Needed: **Aadhaar number + name of the bank (IIN) + biometric**. No card or PIN.
- Where: on the **MicroATM** of the village **Bank Mitra (Business Correspondent)**.
- Services: cash **withdrawal**, deposit, **balance**, mini statement, Aadhaar to Aadhaar transfer.
- Safety: **Biometric Lock** in the Aadhaar app.

### 3. NETC — FASTag (important)

| Point | Details |
|---|---|
| Full name | **National Electronic Toll Collection** — NPCI |
| Technology | **RFID** tag (on the windscreen) |
| Compulsory | From midnight of **15 February 2021** |
| **Annual pass** | From 15 August 2025; now **₹3,075** (1 April 2026), 1 year **or 200** trips; private car/jeep/van |
| **MLFF** (Multi-Lane Free Flow) | Toll **without barriers**: ANPR camera + FASTag. **India's first: Choryasi (Surat), NH-48 — 1 May 2026** |

### 4. Bank transfer — comparison

| | **NEFT** | **RTGS** | **IMPS** |
|---|---|---|---|
| Who | RBI | RBI | NPCI (2010) |
| How | **In half-hourly groups (Batch)** | **At once, one by one (Real-time Gross)** | **At once** |
| Minimum | ₹1 | **₹2 lakh** | ₹1 |
| Maximum | No limit | No limit | **₹5 lakh** |
| 24×7 | Since 16 Dec **2019** | Since 14 Dec **2020** | Yes |

### 5. Others

| Point | Details |
|---|---|
| **RuPay** (2012) | India's **card** |
| **Bharat Connect (BBPS)** | Paying **bills** |
| **NACH** | Salary, EMI, DBT — **in bulk** |
| **CTS** | Clearing a **cheque** by sending its photo |
| **e-RUPI** (2 Aug 2021) | A **voucher** for one purpose only (SMS/QR) |
| **CBDC — e₹** (2022) | **RBI's digital money**; in Gujarat **ration subsidy** by programmable e₹ (a trial) |

| | **e₹ (CBDC)** | **UPI** | **Crypto** |
|---|---|---|---|
| What | **Money itself** (RBI) | A **way to move** money | Private |
| Legal tender | **Yes** | — | **No** |

- **DBT** = subsidy straight to the account. **Payment gateway** = between website and bank. **PCI DSS** = card security; **Tokenisation** = a token in place of the card number (Oct 2022).
- **PFMS** (Public Financial Management System) = a system that sees **where** government money **reached**, and pays DBT too; run by **CGA** (Ministry of Finance); old name CPSMS.

## Tricks
- **RTGS = Real Time, large amount (₹2 lakh+); NEFT = in groups; IMPS = Immediate.**
- **AePS = finger; UPI = PIN; FASTag = RFID.**
- In UPI the PIN is **only for sending money** — **if a PIN is asked for receiving = fraud!**
- NPCI: UPI, IMPS, RuPay, AePS, NETC, BBPS, NACH. **RBI: NEFT, RTGS, e₹.**

## Examples
**Example 1:** To send ₹5 lakh at once, by an RBI system. → **RTGS**

**Example 2:** Toll ₹120 each time, 80 trips a year. Is the pass (₹3,075) worth it? → 9,600 > 3,075 → **Yes, saves ₹6,525**

**Example 3:** To withdraw money in a village without a smartphone or card. → **AePS**

**Example 4:** Someone says "enter your PIN to receive ₹500". → **Fraud** → 1930
