---
title_en: Exception Handling and Programming Best Practices
---

## What is it?
- **Exception** = an **unexpected error** while a program is running — file not found, division by 0, internet down.
- **Exception Handling** = **catching and handling** the error so that the program does not stop suddenly. Like the spare tyre of a car.
- **Best Practices** = habits for good code, so that another person can also understand and improve it.

## Rules
### 1. try – catch – finally

```java
try {
    int x = 10 / 0;  // code that may cause an error
    System.out.print("A");  // will not run
} catch (ArithmeticException e) {
    System.out.print("B");  // error caught
} finally {
    System.out.print("C");  // always runs
}
// Output: BC
```

| Word | What it does |
|---|---|
| **try** | Risky code |
| **catch / except** | Catches the error; **smaller (child) first, bigger (Exception) last** |
| **finally** | Runs **always**, error or not → to close a file / connection |
| **throw** | To **throw** an exception by hand |
| **throws** | The method declares "I may raise this error" (Java) |

- Python: `try` – `except` – `else` (if no error) – `finally` · to throw, `raise`.
- Even if `try` has a `return`, **`finally` still runs**. It does not run only if `System.exit()` is called.

### 2. Checked vs Unchecked (Java)

| | **Checked** | **Unchecked (Runtime)** | **Error** |
|---|---|---|---|
| When checked | At compile time | At run time | Not meant to be handled |
| Examples | `IOException`, `SQLException` | `NullPointerException`, `ArithmeticException`, `ArrayIndexOutOfBounds` | `OutOfMemoryError`, `StackOverflowError` |

- The root of all in Java: **Throwable → Exception / Error**.

### 3. Good Exception habits
- **Do not swallow the error** (an empty `catch (e) {}` = bad) → **log** it.
- Catch the specific exception, not everything together.
- Give the user a **simple message**; keep inner details (stack trace, SQL) **only in the log** — otherwise **information leaks** (OWASP A10:2025 — Mishandling of Exceptional Conditions).
- On an error, **close safely (Fail securely / Fail closed)** — never "there was an error, so let them in".

### 4. Programming Best Practices

| Principle | Meaning |
|---|---|
| **DRY** — Don't Repeat Yourself | Do not write the same code in two places → make a function |
| **KISS** — Keep It Simple | Keep it simple |
| **YAGNI** — You Aren't Gonna Need It | Build it only when it is needed |
| **SRP** | One function, one job |

- **Meaningful names:** `totalMarks` ✔, `x1` ✗. Styles: **camelCase** (Java), **snake_case** (Python), **PascalCase** (class), `UPPER_CASE` (constant).
- **Avoid Magic numbers:** `if (age > 18)` → `MIN_AGE = 18`. · **Indentation**, small functions, comments that explain **"why"**.
- **Input validation** (do not trust the user) · **Version control (Git)** · **Code review** · **Unit test** · **Linter** (ESLint, SonarQube) · do not write passwords in code (**No hard-coded secrets**).
- **Refactoring** = improving code without changing its outside behaviour · **Code smell** = long function, duplicate code · **Technical debt** = the future "debt" of hurried code.

### 5. Debugging — how to find errors
- **Breakpoint** = "stop at this line" · **Step over** = next line (do not go inside the function) · **Step into** = go **inside** the function.
- **Watch** = keep an eye on a variable's value · **Call stack** = who called whom · **`assert`** = stop right there if the condition is false (a check during development).

### 6. File handling (C)
| Mode | What it does | If the file does not exist |
|---|---|---|
| `"r"` | Read | Returns **NULL** |
| `"w"` | Write — **old content is erased** | A new one is made |
| `"a"` | **Add at the end** (Append) | A new one is made |

- Order: `fopen()` → **is it NULL? check** → `fscanf / fgets / fprintf` → **`fclose()`**. Python: `with open("a.txt") as f:` — closes automatically.

## Tricks
- **finally = "no matter what"**. In output questions, **always** add the text printed in finally.
- **throw = throw it (once, inside)**, **throws = a warning (in the method signature)**.
- Order of catch: child → parent. The reverse gives a **compile error** in Java.
- The opposite of DRY = **WET** ("Write Everything Twice").

## Examples
**Example 1 (Python):**
```python
try:
    n = int("12a")
    print("P")
except ValueError:
    print("Q")
else:
    print("R")
finally:
    print("S")
```
- `int("12a")` is an error → **Q, S** (else does not run)

**Example 2:** Where should the code to close a database connection go? → **finally** (or try-with-resources / `with`)

**Example 3:** The same 10 lines of code are in 5 places. Which principle is broken? → **DRY** → make a function

**Example 4:** What type is `NullPointerException`? → **Unchecked (Runtime)**
