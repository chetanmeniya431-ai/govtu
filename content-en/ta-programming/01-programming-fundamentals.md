---
title_en: Programming Fundamentals
---

## What is it?
- **Program** = **step-by-step instructions** given to a computer, like a cooking recipe.
- **Algorithm** = a **finite set of clear steps** to do a job (no programming language). **Flowchart** = the same steps **as a picture**. **Pseudocode** = code-like writing in plain words.
- **Variable** = a named box whose value can change. **Constant** = its value does not change.
- A computer understands only **0 and 1 (Machine language)**. So our code needs **translation**.

## Rules
### 1. Levels of language

| Level | Language | Translated by |
|---|---|---|
| **1GL — Machine** | 0/1 | Nobody (runs directly, fastest) |
| **2GL — Assembly** | MOV, ADD | **Assembler** |
| **3GL — High level** | C, Java, Python | **Compiler / Interpreter** |
| **4GL** | SQL, MATLAB | Write "what you want", not "how" |
| 5GL | Prolog | Based on rules / logic |

### 2. Compiler vs Interpreter (asked most often)

| | **Compiler** | **Interpreter** |
|---|---|---|
| Translation | **Whole program at once** | **One line at a time** |
| Errors | Shows all errors together | **Stops** at the first error |
| Speed | Runs **fast** | **Slow** |
| Output | A separate **object / exe** file | No separate file |
| Examples | C, C++, Go, Rust | Python, JavaScript, PHP, Ruby |

- **Java = both:** `javac` → **bytecode (.class)** → run by the **JVM** (with JIT). Hence "**Write Once, Run Anywhere**".

**Journey of a C program:**
`source (.c)` → **Preprocessor** (#include, #define) → **Compiler** → `assembly` → **Assembler** → `object (.o)` → **Linker** (joins libraries) → `executable` → **Loader** (brings it into RAM) → runs

### 3. 4 types of errors

| Error | When | Example |
|---|---|---|
| **Syntax error** | At compile time — a grammar mistake | Forgot a `;` |
| **Linker error** | At link time | Function definition not found |
| **Runtime error** | While running | Division by 0, null pointer |
| **Logical error** | It runs, but the **answer is wrong** | `-` instead of `+` — hardest to find |

### 4. Data types

| Type | What | Usual size (C, 64-bit) |
|---|---|---|
| **int** | Whole number | 4 byte |
| **char** | One character | 1 byte |
| **float / double** | Decimal number | 4 / 8 byte |
| **boolean** | true / false | 1 byte (depends on the JVM in Java) |
| pointer | Address | 8 byte |

- Range of **n-bit signed**: −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1 → 8 bits: **−128 to 127**; unsigned: 0 to 255.
- **Static typing:** type fixed at compile time (C, Java) · **Dynamic typing:** at run time (Python, JS).
- **Type conversion:** **Implicit (Widening):** int → float automatically · **Explicit (Casting):** `(int) 3.9 → 3` (cut off, not rounded).

### 5. Operators and precedence — top to bottom

| Order | Operator |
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

- **Integer division (C / Java):** `7 / 2 = 3`, `7 % 2 = 1`, `7 / 2.0 = 3.5`. In Python 3, `7 / 2 = 3.5`, `7 // 2 = 3`.
- **When precedence is equal (Associativity):** mostly **left to right** — `10 - 4 - 3 = 3`, `8 / 4 * 2 = 4` · only `=`, unary and `? :` go **right to left** — `a = b = 5`.
- **`i++` (post):** use first, then increase · **`++i` (pre):** increase first, then use.
- **Bitwise:** `5 & 3 = 1`, `5 | 3 = 7`, `5 ^ 3 = 6`, `5 << 1 = 10` (×2), `5 >> 1 = 2` (÷2).

### 6. Flowchart symbols

| Shape | Meaning |
|---|---|
| Oval | Start / End |
| Rectangle | Process |
| **Diamond** | **Decision** |
| Parallelogram | Input / Output |

### 7. Programming paradigms
**Procedural** (C) · **Object-oriented** (Java, C++) · **Functional** (Haskell, Lisp) · **Logic** (Prolog) · **Scripting** (Python, Bash) · Python, JS = **Multi-paradigm**.

### 8. Identifier, Keyword and Comment
- **Identifier** = a name we give (variable, function). Rules: letters, digits and `_` are allowed · **cannot start with a digit** · no space or `-` · a **Keyword** (`int`, `if`, `for`) cannot be used.
- C, C++, Java, Python are **case-sensitive**: `Total` and `total` are **different**.
- Valid: `total_1`, `_sum` ✔ · Invalid: `1total`, `my-name`, `for` ✗
- **Comment** = a note for humans, it does not run: `//` and `/* */` (C, Java), `#` (Python).

## Tricks
- **"A Compiler reads the whole poem; an Interpreter, like a human interpreter, speaks one sentence at a time."**
- **To check a power of 2:** `(n & (n-1)) == 0` → n is a power of two. `n & 1` → if 1, n is odd.
- `x ^ x = 0`, `x ^ 0 = x` → XOR finds the "number that appears only once".
- In C, `printf("%d", 10 == 10)` → **1** (true = 1).

## Examples
**Example 1:** Questions like `int a = 5; int b = a++ + ++a;` are **Undefined behaviour** in C — if there is an option "Depends on the compiler", it is the right one.

**Example 2:** `x = 7; y = x / 2 * 2;` What is y in C? → 7 / 2 = 3 → 3 × 2 = **6** (left to right)

**Example 3:** `2 + 3 * 4 % 5` = ? → 3 × 4 = 12 → 12 % 5 = 2 → 2 + 2 = **4**

**Example 4:** What makes Java "platform independent"? → **bytecode + JVM** (the JVM itself is platform dependent!)
