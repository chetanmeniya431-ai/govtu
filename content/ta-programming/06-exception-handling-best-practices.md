---
title_gu: ઍક્સેપ્શન હેન્ડલિંગ અને સારી કોડિંગ પદ્ધતિ
title_en: Exception Handling and Programming Best Practices
section: ta-programming
order: 6
marks_weight: 4
---

## આ શું છે?
- **ઍક્સેપ્શન (Exception)** = પ્રોગ્રામ ચાલતાં આવતી **અણધારી ભૂલ** — ફાઇલ ન મળે, 0 વડે ભાગાકાર, નેટ બંધ.
- **Exception Handling** = ભૂલને **પકડીને સંભાળવી**, જેથી પ્રોગ્રામ અચાનક બંધ ન થાય. ગાડીનો સ્પેર ટાયર.
- **Best Practices** = સારા કોડ માટેની આદતો, જેથી બીજો માણસ પણ સમજી અને સુધારી શકે.

## નિયમ
### 1. try – catch – finally

```java
try {
    int x = 10 / 0;  // ભૂલ થઈ શકે એવો કોડ
    System.out.print("A");  // નહીં ચાલે
} catch (ArithmeticException e) {
    System.out.print("B");  // ભૂલ પકડી
} finally {
    System.out.print("C");  // હંમેશા ચાલે
}
// આઉટપુટ: BC
```

| શબ્દ | કામ |
|---|---|
| **try** | જોખમી કોડ |
| **catch / except** | ભૂલ પકડે; **નાનો (child) પહેલાં, મોટો (Exception) છેલ્લે** |
| **finally** | ભૂલ થાય કે ન થાય, **હંમેશા** ચાલે → ફાઇલ / કનેક્શન બંધ કરવા |
| **throw** | હાથે exception **ફેંકવું** |
| **throws** | method જાહેર કરે "મારાથી આ ભૂલ આવી શકે" (Java) |

- Python: `try` – `except` – `else` (ભૂલ ન આવે તો) – `finally` · ફેંકવા `raise`.
- `try` માં `return` હોય તો પણ **`finally` ચાલે**. `System.exit()` થાય તો જ ન ચાલે.

### 2. Checked vs Unchecked (Java)

| | **Checked** | **Unchecked (Runtime)** | **Error** |
|---|---|---|---|
| ક્યારે તપાસાય | કમ્પાઇલ વખતે | ચાલતી વખતે | સંભાળવાનું નહીં |
| ઉદાહરણ | `IOException`, `SQLException` | `NullPointerException`, `ArithmeticException`, `ArrayIndexOutOfBounds` | `OutOfMemoryError`, `StackOverflowError` |

- Java માં બધાનો મૂળ: **Throwable → Exception / Error**.

### 3. સારી Exception આદતો
- **ભૂલ ગળી ન જાઓ** (`catch (e) {}` ખાલી = ખરાબ) → **log** કરો.
- ચોક્કસ (specific) exception પકડો, બધું એકસાથે નહીં.
- વપરાશકર્તાને **સાદો સંદેશ**, અંદરની વિગત (stack trace, SQL) **ફક્ત log** માં — નહીં તો **માહિતી લીક** (OWASP A10:2025 — Mishandling of Exceptional Conditions).
- ભૂલ વખતે **સુરક્ષિત રીતે બંધ (Fail securely / Fail closed)** — "ભૂલ થઈ એટલે પ્રવેશ આપી દો" નહીં.

### 4. Programming Best Practices

| સિદ્ધાંત | અર્થ |
|---|---|
| **DRY** — Don't Repeat Yourself | એક જ કોડ બે જગ્યાએ ન લખો → ફંક્શન બનાવો |
| **KISS** — Keep It Simple | સરળ રાખો |
| **YAGNI** — You Aren't Gonna Need It | જરૂર પડે ત્યારે જ બનાવો |
| **SRP** | એક ફંક્શન, એક કામ |

- **અર્થપૂર્ણ નામ:** `totalMarks` ✔, `x1` ✗. શૈલી: **camelCase** (Java), **snake_case** (Python), **PascalCase** (class), `UPPER_CASE` (constant).
- **Magic number ટાળો:** `if (age > 18)` → `MIN_AGE = 18`. · **Indentation**, નાનાં ફંક્શન, **"કેમ"** સમજાવતી કૉમેન્ટ.
- **Input validation** (વપરાશકર્તા પર ભરોસો નહીં) · **Version control (Git)** · **Code review** · **Unit test** · **Linter** (ESLint, SonarQube) · પાસવર્ડ કોડમાં ન લખો (**No hard-coded secrets**).
- **Refactoring** = બહારનું વર્તન બદલ્યા વગર કોડ સુધારવો · **Code smell** = લાંબું ફંક્શન, ડુપ્લિકેટ કોડ · **Technical debt** = ઉતાવળના કોડનું ભવિષ્યનું "દેવું".

### 5. Debugging — ભૂલ શોધવાની રીત
- **Breakpoint** = "આ લાઇન પર અટકો" · **Step over** = આગલી લાઇન (ફંક્શનની અંદર ન જાઓ) · **Step into** = ફંક્શનની **અંદર** જાઓ.
- **Watch** = ચલની કિંમત જોતા રહો · **Call stack** = કોણે કોને બોલાવ્યું · **`assert`** = શરત ખોટી હોય તો ત્યાં જ અટકો (વિકાસ વખતની તપાસ).

### 6. File handling (C)
| Mode | કામ | ફાઇલ ન હોય તો |
|---|---|---|
| `"r"` | વાંચો | **NULL** મળે |
| `"w"` | લખો — **જૂનું ભૂંસાઈ જાય** | નવી બને |
| `"a"` | **છેડે ઉમેરો** (Append) | નવી બને |

- ક્રમ: `fopen()` → **NULL છે? તપાસો** → `fscanf / fgets / fprintf` → **`fclose()`**. Python: `with open("a.txt") as f:` — આપમેળે બંધ.

## ટ્રિક
- **finally = "ભલે જે થાય"**. આઉટપુટના પ્રશ્નમાં finally નું લખાણ **હંમેશા** ઉમેરો.
- **throw = ફેંકો (એક વાર, અંદર)**, **throws = ચેતવણી (method ની સહીમાં)**.
- Catch નો ક્રમ: child → parent. ઊલટો લખો તો Java માં **compile error**.
- DRY નું ઊલટું = **WET** ("Write Everything Twice").

## ઉદાહરણ
**ઉદાહરણ 1 (Python):**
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
- `int("12a")` ભૂલ → **Q, S** (else ન ચાલે)

**ઉદાહરણ 2:** ડેટાબેઝ કનેક્શન બંધ કરવાનો કોડ ક્યાં લખવો? → **finally** (કે try-with-resources / `with`)

**ઉદાહરણ 3:** એક જ 10 લાઇન કોડ 5 જગ્યાએ છે. કયો સિદ્ધાંત તૂટ્યો? → **DRY** → ફંક્શન બનાવો

**ઉદાહરણ 4:** `NullPointerException` કયો પ્રકાર? → **Unchecked (Runtime)**
