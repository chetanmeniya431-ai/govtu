---
title_gu: પ્રોગ્રામિંગના પાયા (Fundamentals)
title_en: Programming Fundamentals
section: ta-programming
order: 1
marks_weight: 4
---

## આ શું છે?
- **પ્રોગ્રામ (Program)** = કમ્પ્યુટરને આપેલી **ક્રમવાર સૂચનાઓ** — રસોઈની રેસિપી જેવી.
- **અલ્ગોરિધમ (Algorithm)** = કામ કરવાનાં **મર્યાદિત, સ્પષ્ટ પગલાં** (ભાષા વગર). **ફ્લોચાર્ટ (Flowchart)** = તે જ પગલાં **ચિત્રમાં**. **સ્યુડોકોડ (Pseudocode)** = સાદા શબ્દોમાં કોડ જેવું લખાણ.
- **ચલ (Variable)** = નામવાળું ખાનું જેમાં કિંમત બદલી શકાય. **અચળ (Constant)** = કિંમત ન બદલાય.
- કમ્પ્યુટર ફક્ત **0 અને 1 (Machine language)** સમજે. તેથી આપણા કોડનું **ભાષાંતર (Translation)** જરૂરી.

## નિયમ
### 1. ભાષાના સ્તર

| સ્તર | ભાષા | ભાષાંતર કરનાર |
|---|---|---|
| **1GL — Machine** | 0/1 | કોઈ નહીં (સીધી ચાલે, સૌથી ઝડપી) |
| **2GL — Assembly** | MOV, ADD | **Assembler** |
| **3GL — High level** | C, Java, Python | **Compiler / Interpreter** |
| **4GL** | SQL, MATLAB | "શું જોઈએ" લખો, "કેવી રીતે" નહીં |
| 5GL | Prolog | નિયમ / તર્ક આધારિત |

### 2. Compiler vs Interpreter (સૌથી વધુ પૂછાય)

| | **Compiler** | **Interpreter** |
|---|---|---|
| ભાષાંતર | **આખો પ્રોગ્રામ એકસાથે** | **એક-એક લાઇન** |
| ભૂલ | બધી ભૂલ એકસાથે બતાવે | પહેલી ભૂલે **અટકે** |
| ઝડપ | ચાલવામાં **ઝડપી** | **ધીમો** |
| આઉટપુટ | અલગ **object / exe** ફાઇલ | અલગ ફાઇલ નહીં |
| ઉદાહરણ | C, C++, Go, Rust | Python, JavaScript, PHP, Ruby |

- **Java = બંને:** `javac` → **bytecode (.class)** → **JVM** ચલાવે (JIT સાથે). તેથી "**Write Once, Run Anywhere**".

**C પ્રોગ્રામની સફર:**
`source (.c)` → **Preprocessor** (#include, #define) → **Compiler** → `assembly` → **Assembler** → `object (.o)` → **Linker** (લાઇબ્રેરી જોડે) → `executable` → **Loader** (RAM માં લાવે) → ચાલે

### 3. ભૂલના 4 પ્રકાર (Errors)

| ભૂલ | ક્યારે | ઉદાહરણ |
|---|---|---|
| **Syntax error** | કમ્પાઇલ સમયે — વ્યાકરણની ભૂલ | `;` ભૂલી ગયા |
| **Linker error** | લિંક સમયે | ફંક્શનની વ્યાખ્યા મળે નહીં |
| **Runtime error** | ચાલતાં-ચાલતાં | 0 વડે ભાગાકાર, null pointer |
| **Logical error** | ચાલે છે પણ **જવાબ ખોટો** | `+` ને બદલે `-` — સૌથી અઘરી શોધવી |

### 4. ડેટા પ્રકાર (Data types)

| પ્રકાર | શું | સામાન્ય કદ (C, 64-bit) |
|---|---|---|
| **int** | પૂર્ણાંક | 4 byte |
| **char** | એક અક્ષર | 1 byte |
| **float / double** | દશાંશ | 4 / 8 byte |
| **boolean** | true / false | 1 byte (Java માં JVM પર આધાર) |
| pointer | સરનામું | 8 byte |

- **n બિટ signed** ની મર્યાદા: −2ⁿ⁻¹ થી 2ⁿ⁻¹ − 1 → 8 બિટ: **−128 થી 127**; unsigned: 0 થી 255.
- **Static typing:** પ્રકાર કમ્પાઇલ વખતે નક્કી (C, Java) · **Dynamic typing:** ચાલતી વખતે (Python, JS).
- **Type conversion:** **Implicit (Widening):** int → float આપમેળે · **Explicit (Casting):** `(int) 3.9 → 3` (કપાય, રાઉન્ડ નહીં).

### 5. ઓપરેટર અને અગ્રતા (Precedence) — ઉપરથી નીચે

| ક્રમ | ઓપરેટર |
|---|---|
| 1 | `()` `[]` `.` |
| 2 | `++` `--` `!` `~` (unary) |
| 3 | `*` `/` `%` |
| 4 | `+` `-` |
| 5 | `<<` `>>` |
| 6 | `<` `<=` `>` `>=` |
| 7 | `==` `!=` |
| 8 | `&` → `^` → `\|` (bitwise) |
| 9 | `&&` → `\|\|` |
| 10 | `? :` → `=` `+=` |

- **પૂર્ણાંક ભાગાકાર (C / Java):** `7 / 2 = 3`, `7 % 2 = 1`, `7 / 2.0 = 3.5`. Python 3 માં `7 / 2 = 3.5`, `7 // 2 = 3`.
- **સરખી અગ્રતા હોય ત્યારે (Associativity):** મોટે ભાગે **ડાબેથી જમણે** — `10 - 4 - 3 = 3`, `8 / 4 * 2 = 4` · ફક્ત `=`, unary અને `? :` **જમણેથી ડાબે** — `a = b = 5`.
- **`i++` (post):** પહેલાં વાપરો, પછી વધારો · **`++i` (pre):** પહેલાં વધારો, પછી વાપરો.
- **Bitwise:** `5 & 3 = 1`, `5 | 3 = 7`, `5 ^ 3 = 6`, `5 << 1 = 10` (×2), `5 >> 1 = 2` (÷2).

### 6. ફ્લોચાર્ટનાં ચિહ્ન

| આકાર | અર્થ |
|---|---|
| લંબગોળ (Oval) | શરૂઆત / અંત |
| લંબચોરસ (Rectangle) | પ્રક્રિયા |
| **હીરો (Diamond)** | **નિર્ણય (Decision)** |
| સમાંતરબાજુ (Parallelogram) | ઇનપુટ / આઉટપુટ |

### 7. પ્રોગ્રામિંગ શૈલી (Paradigms)
**Procedural** (C) · **Object-oriented** (Java, C++) · **Functional** (Haskell, Lisp) · **Logic** (Prolog) · **Scripting** (Python, Bash) · Python, JS = **Multi-paradigm**.

### 8. નામ (Identifier), Keyword અને Comment
- **Identifier** = આપણે આપેલું નામ (ચલ, ફંક્શન). નિયમ: અક્ષર, અંક, `_` ચાલે · **અંકથી શરૂ ન થાય** · જગ્યા કે `-` નહીં · **Keyword** (`int`, `if`, `for`) ન વપરાય.
- C, C++, Java, Python **case-sensitive**: `Total` અને `total` **જુદાં**.
- સાચું: `total_1`, `_sum` ✔ · ખોટું: `1total`, `my-name`, `for` ✗
- **Comment** = માણસ માટેની નોંધ, ચાલે નહીં: `//` અને `/* */` (C, Java), `#` (Python).

## ટ્રિક
- **"Compiler = કવિતા આખી વાંચે, Interpreter = ઇન્ટરપ્રિટર (દુભાષિયો) વાક્ય-વાક્ય બોલે".**
- **2 ની ઘાત ચકાસવા:** `(n & (n-1)) == 0` → n બેનો ઘાત. `n & 1` → 1 હોય તો એકી.
- `x ^ x = 0`, `x ^ 0 = x` → XOR થી "એક જ વાર આવતી સંખ્યા" મળે.
- C માં `printf("%d", 10 == 10)` → **1** (true = 1).

## ઉદાહરણ
**ઉદાહરણ 1:** `int a = 5; int b = a++ + ++a;` ના જેવા પ્રશ્ન C માં **Undefined behaviour** છે — "Compiler પર આધાર" વિકલ્પ હોય તો તે સાચો.

**ઉદાહરણ 2:** `x = 7; y = x / 2 * 2;` C માં y? → 7 / 2 = 3 → 3 × 2 = **6** (ડાબેથી જમણે)

**ઉદાહરણ 3:** `2 + 3 * 4 % 5` = ? → 3 × 4 = 12 → 12 % 5 = 2 → 2 + 2 = **4**

**ઉદાહરણ 4:** Java ને "platform independent" કોણ બનાવે? → **bytecode + JVM** (JVM પોતે platform dependent છે!)
