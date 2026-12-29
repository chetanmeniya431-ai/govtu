---
title_en: Software Testing
---

## What is it?
- **Testing** = running the software to **find errors**. Like a test drive before buying a new car.
- **Error** — made by a person → **Defect / Bug** — stays in the code → **Failure** — seen when it runs.
- "Testing can show that errors **are present**; it cannot prove that they are **absent**." — **Dijkstra**.

## Rules
### 1. Levels of testing — in this order

| Level | What it checks | Who |
|---|---|---|
| **Unit** | One function / class | Developer (JUnit, PyTest) |
| **Integration** | Modules **after joining** | Developer / Tester |
| **System** | The whole system | Tester |
| **Acceptance (UAT)** | Is it what the customer needs? | **Customer** |

- **Alpha** = inside the company · **Beta** = a few outside users, on their own machines.
- **Ways of Integration:** **Top-down** → a **Stub** for the unfinished lower part (gives a fake answer) · **Bottom-up** → a **Driver** for the upper part (calls it) · Sandwich · **Big bang** (all together).

### 2. Black box vs White box (asked most often)

| | **Black box** | **White box (Glass / Clear box)** |
|---|---|---|
| Sees the code? | **No** — only input-output | **Yes** — the inner code |
| Who | Tester | Developer |
| Based on | SRS | Structure of the code |
| Techniques | **Equivalence Partitioning, Boundary Value Analysis, Decision table, State transition** | **Statement, Branch, Condition, Path coverage** |

- **Grey box** = knowing a little (API, database).
- **BVA:** age 18–60 → test **17, 18, 19, 59, 60, 61** (errors are mostly **at the boundary**).
- **EP:** 3 classes — <18 (invalid), 18–60 (valid), >60 (invalid); one from each.
- **Strength of coverage:** Path > Condition/Branch > Statement. **100% branch → 100% statement** (not the other way).

### 3. Other types

| Type | One line |
|---|---|
| **Regression** | Did a change break the **old** things? |
| **Smoke** | Does the build run? (the main things) |
| **Sanity** | Is this error fixed? (small, specific) |
| **Load / Stress / Soak / Spike** | Expected load / beyond the limit / for a long time / sudden |
| **Security / Penetration** | Can it be hacked? |
| **Usability, Compatibility** | Easy? In all browsers? |
| **Retesting** | Testing the same error again |
| **Exploratory** | Without written test cases, testing while learning |
| **Mutation** | Put small errors in the code **on purpose** — do the tests catch them? |

- **Test plan** = what, who and when to test · **Test case** = input + steps + **expected result** · **Test suite** = a group of test cases.

### 4. Bug Life Cycle
**New → Assigned → Open → Fixed → Retest → Verified → Closed** (if not fixed → **Reopen**; others: Rejected, Duplicate, Deferred).
- **Severity** = **effect** on the system · **Priority** = **how soon** to fix it. The department's name is wrong on the home page → **Low severity, High priority**.

### 5. Automation and TDD
- Tools: **Selenium, Cypress** (web), **JUnit** (Java), **Postman** (API), **JMeter** (load), Appium (mobile).
- **TDD (Test-Driven Development):** **Red (test fails) → Green (write code) → Refactor**. **BDD:** Given–When–Then.

### 6. The 7 principles (worth remembering)
Testing shows presence of errors, not absence · **Testing everything is impossible (Exhaustive)** · **Test early** · **Errors come in clusters (Defect clustering, 80-20)** · **Pesticide paradox** (the same test finds no new errors) · Depends on context · "No errors" ≠ "useful".

## Tricks
- **S-T-ub = Top-down (T), D-river = Bottom-up** → "Stub below, Driver above".
- **Black = from outside, White = from inside.**
- Smoke = wide and shallow · Sanity = narrow and deep.
- "After a change" → **Regression** (almost every time).

## Examples
**Example 1:** A form takes marks from 1 to 100. BVA values? → **0, 1, 2, 99, 100, 101**

**Example 2:** The payment module is not ready, but the module above it must be tested. What will you make? → **Stub**

**Example 3:** After changing the GST rate, all old reports were tested again. → **Regression testing**

**Example 4:** Both the yes and no sides of every `if` in the code were tested. Which coverage? → **Branch (Decision) coverage**

**Example 5:** The very last testing, done by the customer? → **Acceptance (UAT)**
