---
title_en: Privacy, Data Protection, Accessibility and Inclusive Digital Services
---

## What is it?
- **Privacy** = **your control** over your information — who sees it, for what.
- **Data Protection** = the **ways and rules to keep** that information **safe**.
- **Security** = the lock; **Privacy** = the **right** to decide who gets the key. (Even with a lock, if the keeper reads it → no privacy.)
- **Accessibility** = **persons with disabilities** can also use the website — a screen reader reads it out for a blind person.
- **Inclusive** = village, elderly, less educated, different language — for **everyone**.

## Rules
### 1. Principles of privacy

| Principle | Meaning |
|---|---|
| **Lawfulness, Consent** | Consent / a lawful reason |
| **Purpose Limitation** | **Only for** the work it was taken for |
| **Data Minimisation** | Take **only what is needed** |
| **Accuracy** | Correct, can be corrected |
| **Storage Limitation** | Work over → erase |
| **Security** | Encryption, rights |
| **Accountability** | Who is responsible |

- **PII** (Personally Identifiable Information) = name, Aadhaar, phone. **Sensitive** = health, biometric, money.
- **Privacy by Design** (Ann Cavoukian) = privacy from the very start; **by Default** = the basic setting itself is private.
- **PIA / DPIA** = check the effect on privacy before making a system.

| | **Anonymisation** | **Pseudonymisation** | **Masking** |
|---|---|---|---|
| What | Remove identity **for ever** | A **code** in place of the name, key kept apart | Hide a part (XXXX-XXXX-1234) |
| Can we go back? | **No** | **Yes** | A part is seen |

- Law: **DPDP Act, 2023**, Puttaswamy (2017) — Article 21. (Full details: the DPDP page in Cyber Security.)

### 2. Accessibility — GIGW and WCAG (important)

| Point | Details |
|---|---|
| **GIGW** | **Guidelines for Indian Government Websites (and apps)** — **NIC**, 2009; version **3.0 (2023)** — with CERT-In, STQC |
| **WCAG** | **Web Content Accessibility Guidelines — W3C**; GIGW 3.0 = **WCAG 2.1 AA** |
| Checking | **STQC** — "Certified Quality Website" certificate |
| Law | **RPwD Act, 2016** (21 types of disability) |
| Campaign | **Sugamya Bharat (Accessible India), 3 December 2015** |
| Court | **Pragya Prasun case, 30 April 2025** — digital access is part of **Article 21**; make e-KYC easy for persons with disabilities |

**The 4 principles of WCAG — POUR:**

| | Meaning | Example |
|---|---|---|
| **P**erceivable | Can be **seen/heard** | **alt text** in photos, captions in videos |
| **O**perable | Can be **operated** | By **keyboard only** |
| **U**nderstandable | Can be **understood** | Simple language, clear error messages |
| **R**obust | On **all devices** | With a screen reader, correct HTML |

- **Levels: A < AA < AAA.** In AA the **contrast** of letters and background is **at least 4.5 : 1** (large letters 3 : 1).

```html
<img src="cm.jpg" alt="The Chief Minister opens a school">
<label for="mob">Mobile number</label> <input id="mob" type="tel">
```

- **Assistive tools:** Screen reader (**NVDA** — free, JAWS, TalkBack), Braille display, Magnifier, Voice typing.

### 3. Inclusive service — how?
**Language** (BHASHINI — 22 languages) · works on **little data** · **Offline / IVRS / SMS** · **Assisted** (the VLE of a CSC) · large letters, icons, voice · not only one way (OTP **or** finger **or** face) · women, elderly, tribal areas.
- **Universal Design** = for **everyone** from the start (not repairs later).

## Tricks
- **POUR = "to pour": see – operate – understand – works.**
- **GIGW = India (NIC), WCAG = world (W3C).**
- **Anonymise = no way back; Pseudonymise = back with the key.**
- 3 December = **International Day of Persons with Disabilities** → Accessible India began on that day.

## Examples
**Example 1:** Colour `#777777` on white — contrast 4.48 : 1. Does it pass AA? → **No** (needs 4.5); `#767676` = 4.54 → **Yes**

**Example 2:** A school app asks for a student's location, though not needed. Which principle is broken? → **Data Minimisation**

**Example 3:** No alt text in a photo. Which of POUR? → **Perceivable**

**Example 4:** "P-1024" in place of the name, the list in a separate locker. → **Pseudonymisation**
